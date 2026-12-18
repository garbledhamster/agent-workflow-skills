#!/usr/bin/env python3
"""Create a local 50-page layout atlas and a redistributable sample character."""
import argparse
import pathlib
import tempfile
from PIL import Image, ImageDraw
import pymupdf
from render import render, LAYOUTS
ROOT = pathlib.Path(__file__).resolve().parents[1]

def make_art(path, variant=0):
    im = Image.new('RGBA', (480, 600), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((65, 140, 415, 510), fill='#CF6D4A', outline='#253C45', width=8)
    d.ellipse((92, 25, 388, 330), fill='#EDBD80', outline='#253C45', width=8)
    d.polygon([(95, 125), (125, 42), (215, 22), (170, 94)], fill='#436E66', outline='#253C45', width=7)
    d.polygon([(385, 125), (355, 42), (265, 22), (310, 94)], fill='#436E66', outline='#253C45', width=7)
    if variant == 1:
        d.arc((150, 135, 190, 170), 190, 350, fill='#253C45', width=6)
    else:
        d.ellipse((159, 139, 183, 170), fill='#253C45')
    d.ellipse((297, 139, 321, 170), fill='#253C45')
    d.ellipse((217, 188, 263, 215), fill='#253C45')
    if variant == 2:
        d.ellipse((224, 218, 256, 251), fill='#253C45')
    elif variant == 3:
        d.line((205, 237, 275, 237), fill='#253C45', width=5)
    else:
        d.arc((190, 182, 290, 260), 5, 175, fill='#253C45', width=5)
    d.ellipse((110, 375, 205, 465), fill='#F2D69D')
    d.ellipse((275, 375, 370, 465), fill='#F2D69D')
    if variant == 4:
        d.ellipse((330, 285, 415, 375), fill='#F2D69D', outline='#253C45', width=7)
    elif variant == 3:
        d.ellipse((65, 285, 150, 375), fill='#F2D69D', outline='#253C45', width=7)
    d.rounded_rectangle((135, 490, 345, 570), 20, fill='#436E66', outline='#253C45', width=7)
    im.save(path)

def main():
    assets = ROOT / 'assets'
    assets.mkdir(exist_ok=True)
    art = assets / 'sample-character.png'
    art_paths = [art] + [assets / f'sample-character-{i}.png' for i in range(1, 5)]
    for i, path in enumerate(art_paths):
        make_art(path, i)
    atlas = pymupdf.open()
    with tempfile.TemporaryDirectory() as tmp:
        for layout in LAYOUTS:
            geometry = {'hero': {'x': 0.2, 'y': 0.19, 'width': 0.6, 'height': 0.55, 'z': 1}, 'detail': {'x': 0.36, 'y': 0.77, 'width': 0.28, 'height': 0.14, 'z': 2}}
            import render as renderer
            names = (geometry if layout == 'custom' else renderer.presets(layout)).keys()
            spec = {'title': layout.replace('-', ' ').upper(), 'layout': layout, 'geometry': geometry, 'page': {'width': 8.5, 'height': 11, 'unit': 'in'}, 'slots': {name: {'image': str(art_paths[i % len(art_paths)]), 'fit': 'contain'} for i, name in enumerate(names)}}
            for view in ('wireframe', 'guide', 'anatomy', 'populated', 'clean'):
                stem = pathlib.Path(tmp) / (layout + '-' + view)
                render(spec, stem, view, dpi=72)
                page = pymupdf.open(str(stem) + '.pdf')
                atlas.insert_pdf(page)
                page.close()
    atlas.save(str(assets / 'layout-atlas.pdf'), garbage=4, deflate=True, no_new_id=True)
    atlas.close()
    print('Created sample-character.png and layout-atlas.pdf (50 pages).')
if __name__ == '__main__':
    argparse.ArgumentParser(description=__doc__).parse_args()
    main()
