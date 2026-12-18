#!/usr/bin/env python3
"""Render a showcase spec into a print-sized PDF, PNG, and geometry proof."""
import argparse, json, math, pathlib, sys, tempfile, os, shutil
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from PIL import Image, ImageOps
import pymupdf
LAYOUTS = ('central-hero', 'radial', 'quadrant', 'editorial', 'contact-sheet', 'gallery', 'cinematic', 'technical', 'collage', 'custom')

def box(x, y, w, h, z=0):
    return {'x': x, 'y': y, 'width': w, 'height': h, 'z': z}

def presets(name):
    side = [box(0.05, 0.17, 0.23, 0.27), box(0.72, 0.17, 0.23, 0.27), box(0.05, 0.46, 0.23, 0.27), box(0.72, 0.46, 0.23, 0.27)]
    layouts = {'central-hero': [box(0.27, 0.18, 0.46, 0.53, 2)] + side + [box(0.08 + i * 0.17, 0.79, 0.15, 0.13) for i in range(5)], 'radial': [box(0.32, 0.31, 0.36, 0.36, 2)] + [box(0.38 + 0.3 * math.cos(i * math.pi / 3), 0.4 + 0.28 * math.sin(i * math.pi / 3), 0.18, 0.17) for i in range(6)], 'quadrant': [box(0.06 + i % 2 * 0.46, 0.17 + i // 2 * 0.34, 0.42, 0.3) for i in range(4)], 'editorial': [box(0.05, 0.16, 0.58, 0.61), box(0.68, 0.16, 0.27, 0.19), box(0.68, 0.38, 0.27, 0.19), box(0.68, 0.6, 0.27, 0.19)], 'contact-sheet': [box(0.06 + i % 3 * 0.3, 0.17 + i // 3 * 0.25, 0.27, 0.22) for i in range(9)], 'gallery': [box(0.08, 0.16, 0.84, 0.39), box(0.08, 0.6, 0.25, 0.23), box(0.375, 0.6, 0.25, 0.23), box(0.67, 0.6, 0.25, 0.23)], 'cinematic': [box(0.04, 0.18, 0.92, 0.44), box(0.04, 0.68, 0.28, 0.17), box(0.36, 0.68, 0.28, 0.17), box(0.68, 0.68, 0.28, 0.17)], 'technical': [box(0.06, 0.17, 0.42, 0.48), box(0.54, 0.17, 0.4, 0.23), box(0.54, 0.44, 0.4, 0.21), box(0.06, 0.72, 0.26, 0.16), box(0.37, 0.72, 0.26, 0.16), box(0.68, 0.72, 0.26, 0.16)], 'collage': [box(0.08, 0.17, 0.4, 0.33, 1), box(0.48, 0.15, 0.43, 0.31), box(0.12, 0.48, 0.35, 0.32), box(0.43, 0.42, 0.45, 0.38, 2), box(0.68, 0.72, 0.24, 0.17, 3)]}
    layouts['gallery'] = [box(.06, .16, .54, .49), box(.64, .16, .30, .28), box(.64, .48, .30, .34), box(.06, .70, .25, .17), box(.35, .70, .25, .17)]
    return {'hero' if i == 0 else f'slot-{i}': b for i, b in enumerate(layouts[name])}

def color(value):
    s = value.lstrip('#')
    if len(s) != 6:
        raise ValueError('Color must be #RRGGBB')
    return tuple((int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)))

def rect(b, W, H):
    return (b['x'] * W, (1 - b['y'] - b['height']) * H, b['width'] * W, b['height'] * H)

def draw_image(c, path, x, y, w, h, fit):
    im = Image.open(path).convert('RGBA')
    iw, ih = im.size
    scale = (max if fit == 'cover' else min)(w / iw, h / ih)
    dw, dh = (iw * scale, ih * scale)
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke=0, fill=0)
    c.drawImage(ImageReader(im), x + (w - dw) / 2, y + (h - dh) / 2, dw, dh, mask='auto')
    c.restoreState()

def reject_source_collisions(spec, specpath, targets):
    """Protect specification and referenced images from output promotion."""
    sources = [specpath]
    slots = spec.get('slots', {})
    if isinstance(slots, dict):
        for entry in slots.values():
            image = entry if isinstance(entry, str) else entry.get('image') if isinstance(entry, dict) else None
            if image:
                path = pathlib.Path(image)
                sources.append(path if path.is_absolute() else specpath.parent / path)
    style = spec.get('style', {})
    background = style.get('background_image') if isinstance(style, dict) else None
    if background:
        path = pathlib.Path(background)
        sources.append(path if path.is_absolute() else specpath.parent / path)
    for target in targets:
        for source in sources:
            same = target.resolve() == source.resolve()
            if not same and target.exists() and source.exists():
                same = os.path.samefile(target, source)
            if same:
                raise ValueError(f'Output target collides with source file: {target}')

def render(spec, out, view='populated', base=None, dpi=300):
    page = spec.get('page', {'width': 8.5, 'height': 11, 'unit': 'in'})
    unit = page.get('unit', 'in')
    if unit not in ('in', 'mm', 'pt'):
        raise ValueError('page.unit must be in, mm, or pt')
    factor = {'in': 72, 'mm': 72 / 25.4, 'pt': 1}[unit]
    W = float(page['width']) * factor
    H = float(page['height']) * factor
    if not all((math.isfinite(n) and n > 0 for n in (W, H))):
        raise ValueError('Page dimensions must be finite and positive')
    layout = spec.get('layout', 'central-hero')
    if layout not in LAYOUTS:
        raise ValueError('Unknown layout: ' + layout)
    geometry = spec.get('geometry') if layout == 'custom' else presets(layout)
    if not isinstance(geometry, dict) or not geometry:
        raise ValueError('custom layout requires geometry object')
    slots = spec.get('slots', {})
    if not isinstance(slots, dict):
        raise ValueError('slots must be an object')
    unknown = set(slots) - set(geometry)
    if unknown:
        raise ValueError('Unknown slot IDs: ' + ', '.join(sorted(unknown)))
    style = spec.get('style', {})
    background = style.get('background', '#F4F0E7')
    ink = style.get('ink', '#172B35')
    accent = style.get('accent', '#B45D3E')
    c = canvas.Canvas(str(out) + '.pdf', pagesize=(W, H), invariant=1)
    c.setTitle(spec.get('title', 'SHOWCASE'))
    c.setFillColorRGB(*color(background))
    c.rect(0, 0, W, H, stroke=0, fill=1)
    if style.get('background_image'):
        bg = pathlib.Path(style['background_image'])
        bg = bg if bg.is_absolute() else (base or pathlib.Path.cwd()) / bg
        draw_image(c, bg, 0, 0, W, H, 'cover')
    c.setFillColorRGB(*color(ink))
    font = style.get('title_font', 'Helvetica-Bold')
    if font not in ('Helvetica', 'Helvetica-Bold', 'Times-Bold', 'Courier-Bold'):
        raise ValueError('Use a built-in title_font')
    size = float(style.get('title_size', min(W * 0.065, 40)))
    title = str(spec.get('title', 'SHOWCASE'))
    if not math.isfinite(size) or size <= 0:
        raise ValueError('title_size must be finite and positive')
    while c.stringWidth(title, font, size) > W * 0.88 and size > 6:
        size -= 0.5
    c.setFont(font, size)
    c.drawCentredString(W / 2, H * 0.925, title)
    measured = []
    diagram = view in ('guide', 'anatomy')
    if diagram and len(geometry) > 12:
        raise ValueError('Guide and anatomy support up to 12 slots; use the JSON proof for larger layouts')
    for name, b in geometry.items():
        if not isinstance(b, dict) or not isinstance(b.get('z', 0), (int, float)) or (not math.isfinite(b.get('z', 0))):
            raise ValueError(f'{name}: invalid z or geometry')
    if diagram:
        c.saveState()
        c.translate(W * .275, H * .43)
        c.scale(.45, .45)
    for name, b in sorted(geometry.items(), key=lambda kv: (kv[1].get('z', 0), kv[0])):
        for k in ('x', 'y', 'width', 'height'):
            if k not in b or not isinstance(b[k], (int, float)) or (not math.isfinite(b[k])):
                raise ValueError(f'{name}: invalid {k}')
        if not isinstance(b.get('z', 0), (int, float)) or not math.isfinite(b.get('z', 0)):
            raise ValueError(f'{name}: invalid z')
        if b['width'] <= 0 or b['height'] <= 0 or b['x'] < 0 or (b['y'] < 0) or (b['x'] + b['width'] > 1.000001) or (b['y'] + b['height'] > 1.000001):
            raise ValueError(f'{name}: geometry outside page')
        x, y, w, h = rect(b, W, H)
        entry = slots.get(name, {})
        if isinstance(entry, str):
            entry = {'image': entry}
        fit = entry.get('fit', 'contain')
        if fit not in ('contain', 'cover'):
            raise ValueError(f'{name}: fit must be contain or cover')
        effective_dpi = None
        if view == 'populated' and entry.get('image'):
            path = pathlib.Path(entry['image'])
            path = path if path.is_absolute() else (base or pathlib.Path.cwd()) / path
            with Image.open(path) as source:
                iw, ih = source.size
            scale = (max if fit == 'cover' else min)(w / iw, h / ih)
            effective_dpi = round(72 / scale, 2)
            draw_image(c, path, x, y, w, h, fit)
        else:
            c.setFillColorRGB(*color('#E2E7E5' if view != 'clean' else '#FFFFFF'))
            c.rect(x, y, w, h, stroke=0, fill=1)
            c.setStrokeColorRGB(*color(accent))
            c.setLineWidth(0.8)
            c.rect(x, y, w, h, stroke=1, fill=0)
            if view == 'wireframe':
                c.setFont('Helvetica', max(5, min(9, w / 12)))
                c.setFillColorRGB(*color(ink))
                label = name if view != 'guide' else f'{name}: {w / 72:.2f} x {h / 72:.2f} in'
                if view == 'anatomy':
                    label = 'HERO / focal portrait' if name == 'hero' else ('DETAIL / expression' if b['y'] >= .72 else 'SUPPORT / pose or detail')
                c.drawString(x + 3, y + h - 12, label)
                if view == 'guide':
                    c.drawString(x + 3, y + h - 22, f"left {x / 72:.2f}, top {b['y'] * H / 72:.2f} in; z {b.get('z', 0)}")
                if view == 'wireframe':
                    c.line(x, y, x + w, y + h)
                    c.line(x + w, y, x, y + h)
        measured.append({'id': name, 'x': b['x'], 'y': b['y'], 'width': b['width'], 'height': b['height'], 'x_pt': round(x, 3), 'y_top_pt': round(b['y'] * H, 3), 'width_pt': round(w, 3), 'height_pt': round(h, 3), 'z': b.get('z', 0), 'fit': fit, 'image': entry.get('image'), 'effective_dpi': effective_dpi})
    if diagram:
        c.restoreState()
        # Markers are drawn last so a later overlapping slot cannot erase one.
        for i, s in enumerate(measured, 1):
            mx = W * .275 + .45 * (s['x_pt'] + 10)
            my = H * .43 + .45 * (H - s['y_top_pt'] - 10)
            c.setFillColorRGB(1, 1, 1)
            c.setStrokeColorRGB(*color(accent))
            c.circle(mx, my, 7, fill=1, stroke=1)
            c.setFillColorRGB(*color(ink))
            c.setFont('Helvetica-Bold', 8)
            c.drawCentredString(mx, my - 3, str(i))
        c.setFillColorRGB(*color(ink))
        c.setFont('Helvetica', 9)
        for i, s in enumerate(measured, 1):
            y = H * .38 - (i - 1) * 15
            if view == 'guide':
                label = f"{i}. {s['id']}  |  left {s['x_pt']/72:.2f}, top {s['y_top_pt']/72:.2f}  |  {s['width_pt']/72:.2f} x {s['height_pt']/72:.2f} in  |  z {s['z']}"
            else:
                role = 'HERO / focal portrait' if s['id'] == 'hero' else ('DETAIL / expression' if s['y'] >= .72 else 'SUPPORT / pose or detail')
                label = f"{i}. {s['id']}  |  {role}"
            c.drawString(W * .07, y, label)
    if view == 'guide':
        c.setFillColorRGB(*color(ink))
        c.setFont('Helvetica', 7)
        left = min(s['x_pt'] for s in measured) / 72
        right = min(W - s['x_pt'] - s['width_pt'] for s in measured) / 72
        top = min(s['y_top_pt'] for s in measured) / 72
        bottom = min(H - s['y_top_pt'] - s['height_pt'] for s in measured) / 72
        pairs = []
        for i, a in enumerate(measured):
            for b in measured[i + 1:]:
                if a['x_pt'] < b['x_pt'] + b['width_pt'] and b['x_pt'] < a['x_pt'] + a['width_pt'] and a['y_top_pt'] < b['y_top_pt'] + b['height_pt'] and b['y_top_pt'] < a['y_top_pt'] + a['height_pt']:
                    pairs.append(a['id'] + '/' + b['id'])
        c.drawString(W * .07, H * .075, f'Page {W/72:.2f} x {H/72:.2f} in | slot margins L {left:.2f} R {right:.2f} T {top:.2f} B {bottom:.2f} in')
        c.drawString(W * .07, H * .055, 'Overlaps: ' + (', '.join(pairs[:4]) + ('; see proof for all' if len(pairs) > 4 else '') if pairs else 'none') + ' | higher z in front')
    if view == 'anatomy':
        c.setFont('Helvetica', 8)
        c.setFillColorRGB(*color(ink))
        c.drawString(W * .07, H * .075, 'Title names the subject; space between groups provides breathing room.')
        c.drawString(W * .07, H * .055, 'Hero attracts attention; support shows range; details invite closer looking.')
    c.showPage()
    c.save()
    if not 36 <= dpi <= 1200:
        raise ValueError('dpi must be between 36 and 1200')
    doc = pymupdf.open(str(out) + '.pdf')
    pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(dpi / 72, dpi / 72), alpha=False)
    Image.frombytes('RGB', (pix.width, pix.height), pix.samples).save(str(out) + '.png', dpi=(dpi, dpi))
    doc.close()
    overlaps = []
    for i, a in enumerate(measured):
        for b in measured[i + 1:]:
            if a['x_pt'] < b['x_pt'] + b['width_pt'] and b['x_pt'] < a['x_pt'] + a['width_pt'] and (a['y_top_pt'] < b['y_top_pt'] + b['height_pt']) and (b['y_top_pt'] < a['y_top_pt'] + a['height_pt']):
                ow = min(a['x_pt'] + a['width_pt'], b['x_pt'] + b['width_pt']) - max(a['x_pt'], b['x_pt'])
                oh = min(a['y_top_pt'] + a['height_pt'], b['y_top_pt'] + b['height_pt']) - max(a['y_top_pt'], b['y_top_pt'])
                overlaps.append({'slots': [a['id'], b['id']], 'area_pt2': round(ow * oh, 2)})
    margins = {'left_pt': min((s['x_pt'] for s in measured)), 'right_pt': round(min((W - s['x_pt'] - s['width_pt'] for s in measured)), 3), 'top_pt': min((s['y_top_pt'] for s in measured)), 'bottom_pt': round(min((H - s['y_top_pt'] - s['height_pt'] for s in measured)), 3)}
    proof = {'page': {'width_pt': W, 'height_pt': H, 'width_in': W / 72, 'height_in': H / 72, 'raster_dpi': dpi, 'count': 1}, 'layout': layout, 'view': view, 'slots': measured, 'overlaps': overlaps, 'slot_margins': margins, 'title': title, 'notes': 'Coordinates from top left; artwork clipped to slot; higher z draws later. Effective DPI is source pixels per placed inch. Margins describe slots, not title or printer safe area.'}
    pathlib.Path(str(out) + '.json').write_text(json.dumps(proof, indent=2), encoding='utf-8')
    return proof

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('spec')
    p.add_argument('--output', required=True, help='output stem')
    p.add_argument('--view', choices=['wireframe', 'guide', 'anatomy', 'populated', 'clean'], default='populated')
    p.add_argument('--dpi', type=int, default=300, help='PNG resolution, default 300')
    args = p.parse_args()
    try:
        specpath = pathlib.Path(args.spec).resolve()
        spec = json.loads(specpath.read_text(encoding='utf-8-sig'))
        out = pathlib.Path(args.output)
        targets = [pathlib.Path(str(out) + ext) for ext in ('.pdf', '.png', '.json')]
        reject_source_collisions(spec, specpath, targets)
        out.parent.mkdir(parents=True, exist_ok=True)
        for target in targets:
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise ValueError(f'Output target must be a regular file or absent: {target}')
        with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
            staged = pathlib.Path(tmp) / 'render'
            render(spec, staged, args.view, specpath.parent, args.dpi)
            backups = {}
            for i, target in enumerate(targets):
                if target.exists():
                    backup = pathlib.Path(tmp) / f'backup-{i}'
                    shutil.copy2(target, backup)
                    backups[target] = backup
            promoted = []
            try:
                for ext, target in zip(('.pdf', '.png', '.json'), targets):
                    os.replace(str(staged) + ext, target)
                    promoted.append(target)
            except OSError:
                for target in reversed(promoted):
                    if target in backups:
                        os.replace(backups[target], target)
                    else:
                        target.unlink(missing_ok=True)
                raise
        print(f'Wrote {out}.pdf, {out}.png, {out}.json')
    except (ValueError, KeyError, OSError) as e:
        print(f'Error: {e}', file=sys.stderr)
        return 2
    return 0
if __name__ == '__main__':
    sys.exit(main())
