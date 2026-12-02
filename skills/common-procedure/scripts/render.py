"""Draw a screen-aware walkthrough. Usage: render.py procedure.json output.pdf"""
import argparse
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.sax.saxutils import escape

from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

W, H = landscape(letter)
M = 28
INK = HexColor("#162e38")
MUTED = HexColor("#425866")
ACCENT = HexColor("#086568")
MARK = HexColor("#9cfff0")
WHITE = HexColor("#ffffff")
BODY = ParagraphStyle("step", fontName="Helvetica", fontSize=10.5, leading=13.2, textColor=INK)
HEADING = ParagraphStyle("heading", fontName="Helvetica-Bold", fontSize=12, leading=14, textColor=INK)


def circle_badge(pdf, x, y, number, on_screen=False):
    pdf.setStrokeColor(INK if on_screen else ACCENT)
    pdf.setFillColor(MARK if on_screen else ACCENT)
    pdf.setLineWidth(1)
    pdf.circle(x, y, 9.4 if on_screen else 8.4, fill=1, stroke=1)
    pdf.setFont("Helvetica-Bold", 10)
    pdf.setFillColor(INK if on_screen else WHITE)
    pdf.drawCentredString(x, y - 3.4, str(number))


def screenshot(pdf, path, frame, steps, first):
    with Image.open(path) as source:
        iw, ih = source.size
    x, y, fw, fh = frame
    scale = min((fw - 18) / iw, (fh - 18) / ih)
    if scale <= 0:
        raise ValueError("Screenshot does not fit")
    left = x + (fw - iw * scale) / 2
    top = y + (fh + ih * scale) / 2
    pdf.setFillColor(HexColor("#e8efee"))
    pdf.roundRect(x, y, fw, fh, 6, fill=1, stroke=0)
    pdf.drawImage(str(path), left, top - ih * scale, iw * scale, ih * scale)
    for number, step in enumerate(steps, first):
        l, t, r, b = step["box"]
        if not (0 <= l < r <= iw and 0 <= t < b <= ih):
            raise ValueError(f"Target {number} is outside the screenshot")
        shape = step.get("shape", "rectangle")
        if shape not in ("rectangle", "circle", "ellipse") or (shape == "circle" and abs(r-l - (b-t)) > 1):
            raise ValueError(f"Invalid shape or circle dimensions at {number}")
        x1, x2 = left + l * scale, left + r * scale
        y1, y2 = top - b * scale, top - t * scale
        # A dark halo keeps the outline visible on light and dark screens.
        for color, width in [(INK, 3.3), (MARK, 1.65)]:
            pdf.setStrokeColor(color)
            pdf.setLineWidth(width)
            if shape in ("circle", "ellipse"):
                pdf.ellipse(x1, y1, x2, y2)
            else:
                pdf.roundRect(x1, y1, x2-x1, y2-y1, min(3, (x2-x1)/4, (y2-y1)/4))
        cx, cy = (x1+x2)/2, (y1+y2)/2
        # Straddle the outline, with a little more of the badge outside the target.
        outset = 1.5
        anchors = {"left": (x1-outset,cy), "right": (x2+outset,cy),
                   "top": (cx,y2+outset), "bottom": (cx,y1-outset)}
        edge = step.get("edge", "auto")
        if edge == "auto":
            middle = (l + r) / (2 * iw)
            edge = "right" if middle < 0.4 else "left" if middle > 0.6 else "top"
        if edge not in anchors:
            raise ValueError(f"Unknown badge edge at target {number}: {edge}")
        circle_badge(pdf, *anchors[edge], number, on_screen=True)


def page(pdf, directory, product, item, page_no, total, first):
    steps = item["steps"]
    if not steps:
        raise ValueError("Each page needs a visible step")
    pdf.setFont("Helvetica-Bold", 9)
    pdf.setFillColor(ACCENT)
    pdf.drawString(M, H-27, "COMMON PROCEDURE")
    pdf.setFont("Helvetica", 9)
    pdf.drawRightString(W-M, H-27, product)
    title = item["title"]
    if pdf.stringWidth(title, "Helvetica-Bold", 25) > W-2*M:
        raise ValueError("Shorten the task title")
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica-Bold", 25)
    pdf.drawString(M, H-58, title)
    top, bottom = H-72, 31
    layout = item.get("layout", "below")
    if layout not in ("below", "side"):
        raise ValueError("Choose below or side")
    side = layout == "side"
    cols = 1 if side or len(steps) == 1 else 2
    area = 250 if side else W-2*M
    colw = (area - (cols-1)*20)/cols
    rows = []
    for i, step in enumerate(steps):
        sentences = step["sentences"]
        if not isinstance(sentences, list) or len(sentences) != 3 or not all(isinstance(s,str) and s.strip() for s in sentences):
            raise ValueError("Supply three complete sentences for each step")
        heading = Paragraph(escape(step["heading"]), HEADING)
        body = Paragraph(escape(" ".join(sentences)), BODY)
        width = colw-26
        hh, bh = heading.wrap(width, H)[1], body.wrap(width, H)[1]
        if i % cols == 0:
            rows.append([])
        rows[-1].append((heading,body,hh,bh))
    heights = [max(hh+bh+4 for _,_,hh,bh in row) for row in rows]
    legend = sum(heights) + 12*(len(rows)-1)
    if side:
        frame = (M,bottom,W-2*M-area-18,top-bottom)
        lx, ly = W-M-area, top-4
        if ly-legend < bottom:
            raise ValueError("Split this page into two screen states")
    else:
        ly = bottom+legend
        frame = (M,ly+14,W-2*M,top-ly-14)
        lx = M
        if frame[3] < 185:
            raise ValueError("Insufficient room for screenshot. Split this page.")
    screenshot(pdf, directory/item["image"], frame, steps, first)
    number = first
    for row, height in zip(rows,heights):
        for col,(heading,body,hh,bh) in enumerate(row):
            x = lx + col*(colw+20)
            circle_badge(pdf,x+8.5,ly-7.5,number)
            heading.drawOn(pdf,x+24,ly-hh)
            body.drawOn(pdf,x+24,ly-hh-4-bh)
            number += 1
        ly -= height+12
    pdf.setFillColor(MUTED)
    pdf.setFont("Helvetica",8)
    pdf.drawRightString(W-M,12,f"{page_no} / {total}")
    pdf.showPage()
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    spec = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    pages = spec["pages"]
    if not pages:
        raise ValueError("Supply at least one page")
    with NamedTemporaryFile(dir=args.output.parent, suffix=".pdf", delete=False) as tmp:
        tmp_path = Path(tmp.name)
    try:
        pdf = Canvas(str(tmp_path), pagesize=(W,H), pageCompression=1)
        pdf.setTitle(pages[0]["title"])
        first = 1
        for idx, item in enumerate(pages,1):
            first = page(pdf,args.manifest.parent,spec["product"],item,idx,len(pages),first)
        pdf.save()
        os.replace(tmp_path,args.output)
    finally:
        tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
