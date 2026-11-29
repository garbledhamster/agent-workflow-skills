#!/usr/bin/env python3
"""Refill a local chapter template, print it, or inventory a rendered PDF."""
import argparse
from collections import Counter
import hashlib
import html
import json
import os
from pathlib import Path
import shutil
from string import Template
import subprocess
import tempfile


DEFAULT_TEMPLATE = Path(__file__).resolve().parents[1] / "examples/book/template.html"


def load_chapter(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    fields = ("book", "label", "title", "running")
    if not isinstance(data, dict) or any(
        not isinstance(data.get(field), str) or not data[field].strip() for field in fields
    ):
        raise ValueError("Chapter needs nonempty book, label, title and running text.")
    blocks = data.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        raise ValueError("Supply one or more chapter blocks.")
    for i, block in enumerate(blocks, 1):
        if (not isinstance(block, list) or len(block) != 2 or block[0] not in ("h2", "p")
                or not isinstance(block[1], str) or not block[1].strip()):
            raise ValueError(f"Block {i} needs a 'p' or 'h2' tag and nonempty text.")
    return data


def css_string(value):
    # Hex escapes keep even quotes, line breaks and </style> inside the CSS string.
    return '"' + "".join(f"\\{ord(char):x} " for char in value) + '"'


def browser_executable(choice):
    if choice:
        resolved = shutil.which(choice)
        if resolved:
            return resolved
        raise ValueError(f"Could not find browser executable {choice}")
    names = ("chromium", "chromium-browser", "google-chrome", "microsoft-edge", "chrome", "msedge")
    paths = [shutil.which(name) for name in names]
    for root in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
        if os.environ.get(root):
            for suffix in ("Microsoft/Edge/Application/msedge.exe", "Google/Chrome/Application/chrome.exe"):
                paths.append(Path(os.environ[root]) / suffix)
    for root in (Path("/Applications"), Path.home() / "Applications"):
        for name in ("Google Chrome", "Microsoft Edge", "Chromium"):
            paths.append(root / f"{name}.app/Contents/MacOS/{name}")
    for candidate in paths:
        if candidate and Path(candidate).is_file():
            return str(candidate)
    raise ValueError("Printing needs Chromium, Chrome or Edge. Supply its path with --browser.")


def render(args):
    files = [args.chapter, args.template, args.html]
    if args.pdf:
        files.append(args.pdf)
    if len({file.resolve() for file in files}) != len(files):
        raise ValueError("Give the template, input chapter and outputs distinct paths.")
    data = load_chapter(args.chapter)
    template = Template(args.template.read_text(encoding="utf-8-sig"))
    content = "\n".join(f"<{tag}>{html.escape(value)}</{tag}>" for tag, value in data["blocks"])
    document = template.substitute(
        **{field: html.escape(data[field]) for field in ("book", "label", "title")},
        book_css=css_string(data["book"]), running_css=css_string(data["running"]), content=content,
    )
    args.html.parent.mkdir(parents=True, exist_ok=True)
    args.html.write_text(document, encoding="utf-8")
    if args.pdf:
        exe = browser_executable(args.browser)
        args.pdf.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=args.pdf.parent) as work:
            out = Path(work).resolve() / "proof.pdf"
            run = subprocess.run([
                exe, "--headless", "--disable-extensions", "--disable-gpu",
                "--no-first-run", "--no-pdf-header-footer", f"--user-data-dir={out.parent / 'profile'}",
                f"--print-to-pdf={out}", args.html.resolve().as_uri()
            ], capture_output=True, timeout=90)
            if run.returncode or not out.exists() or out.stat().st_size < 50:
                raise ValueError("Browser did not print a PDF. " + run.stderr.decode(errors="replace")[-500:])
            out.replace(args.pdf)


def page_selection(spec, count):
    if not spec:
        return set(range(1, count + 1))
    selected = set()
    for span in spec.split(","):
        first, _, last = span.partition("-")
        low, high = int(first), int(last or first)
        if not 1 <= low <= high <= count:
            raise ValueError(f"Page range {span} is outside this {count}-page PDF.")
        selected.update(range(low, high + 1))
    return selected


def box(lines):
    if lines:
        return [round(fn(line[key] for line in lines), 2) for key, fn in
                (("x0", min), ("top", min), ("x1", max), ("bottom", max))]
    return None


def inspect_page(page, band):
    lines = page.extract_text_lines(return_chars=False)
    rows = {"top_band": [], "body": [], "bottom_band": []}
    for line in lines:
        center = (line["top"] + line["bottom"]) / 2
        zone = "top_band" if center < page.height * band else "body"
        if center > page.height * (1 - band):
            zone = "bottom_band"
        rows[zone].append({"text": line["text"], "box_pt": box([line])})
    body = rows["body"]
    margins = None
    if body:
        bounds = [line["box_pt"] for line in body]
        margins = {
            "left": min(b[0] for b in bounds), "top": min(b[1] for b in bounds),
            "right": round(page.width - max(b[2] for b in bounds), 2),
            "bottom": round(page.height - max(b[3] for b in bounds), 2),
        }
    fonts = Counter((ch["fontname"], round(ch["size"], 1)) for ch in page.chars)
    colors = Counter(str(ch.get("non_stroking_color")) for ch in page.chars)
    outside = sum(
        ch["x0"] < -.5 or ch["top"] < -.5 or ch["x1"] > page.width + .5 or ch["bottom"] > page.height + .5
        for ch in page.chars
    )
    return {
        "page": page.page_number, "size_pt": [round(page.width, 2), round(page.height, 2)],
        "fonts": [{"face": face, "pt": size, "characters": count} for (face, size), count in fonts.most_common()],
        "ink_colors": dict(colors), "body_ink_margins_pt": margins,
        "images": len(page.images), "vector_shapes": {kind: len(getattr(page, kind)) for kind in ("lines", "rects", "curves")},
        "outside_media_characters": outside,
        **rows,
    }


def normalized(text):
    return " ".join(text.casefold().split())


def compare_chapter(pages, data):
    lines = [line["text"] for page in pages for line in page["body"]]
    expected = [data["label"], data["title"]] + [text for _, text in data["blocks"]]
    observed = normalized(" ".join(lines))
    checks = []
    for page in pages:
        n = page["page"]
        head = [] if n == 1 else [data["book"] if n % 2 == 0 else data["running"]]
        headers = [line["text"] for line in page["top_band"]]
        folios = [line["text"] for line in page["bottom_band"]]
        checks.append({"page": n, "expected_header": head, "header_matches": headers == head,
                       "folio_matches": folios == [str(n)]})
    headings = []
    for tag, title in data["blocks"]:
        if tag == "h2":
            headings.append({"text": title, "pages": [
                page["page"] for page in pages
                if normalized(title) in normalized(" ".join(line["text"] for line in page["body"]))
            ]})
    return {
        "body_matches_source_in_order": normalized(" ".join(expected)) == observed,
        "heads_and_folios": checks, "section_locations": headings,
    }


def inventory(args):
    try:
        import pdfplumber
    except ImportError:
        raise ValueError("PDF inventory requires pdfplumber 0.11. Use a Python environment with it installed.")
    if not 0 < args.band < .5:
        raise ValueError("--band must be greater than 0 and less than 0.5.")
    if args.out.resolve() in {p.resolve() for p in (args.pdf, args.chapter) if p}:
        raise ValueError("Choose an inventory output separate from the inputs.")
    with pdfplumber.open(args.pdf) as pdf:
        count = len(pdf.pages)
        selected = page_selection(args.pages, count)
        pages = [inspect_page(page, args.band) for page in pdf.pages if page.page_number in selected]
    report = {
        "source_pdf": args.pdf.name, "sha256": hashlib.sha256(args.pdf.read_bytes()).hexdigest(),
        "page_count": count, "inspected": sorted(selected),
        "uninspected": sorted(set(range(1, count + 1)) - selected),
        "band_fraction": args.band, "coordinate_system": "points from page top left",
        "limits": "Bands are position candidates. Inspect actual pages for clipping, reading order, color and breaks.",
        "pages": pages,
    }
    if args.chapter:
        if len(selected) != count:
            raise ValueError("--chapter compares the entire Shelf Notes chapter. Inspect all pages for that check.")
        report["chapter_check"] = compare_chapter(pages, load_chapter(args.chapter))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    apply = sub.add_parser("render", help="Refill the template with local chapter JSON.")
    apply.add_argument("chapter", type=Path)
    apply.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    apply.add_argument("--html", type=Path, required=True)
    apply.add_argument("--pdf", type=Path)
    apply.add_argument("--browser", help="Chromium, Chrome or Edge executable")
    inspect = sub.add_parser("inventory", help="Measure rendered PDF pages, text hierarchy and running elements.")
    inspect.add_argument("pdf", type=Path)
    inspect.add_argument("--out", type=Path, required=True)
    inspect.add_argument("--pages", help="Optional 1-based subset, e.g. 1,3-5")
    inspect.add_argument("--band", type=float, default=.07, help="Header/footer zone as fraction of page height")
    inspect.add_argument("--chapter", type=Path, help="Compare a complete Shelf Notes proof with its chapter JSON")
    args = parser.parse_args()
    try:
        (render if args.command == "render" else inventory)(args)
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"book: {exc}\n")


if __name__ == "__main__":
    main()
