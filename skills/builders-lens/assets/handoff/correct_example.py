"""Rehearse one fictional screen correction on a disposable package."""
import argparse
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('initial', type=Path, help='Existing fictional handoff package')
parser.add_argument('output', type=Path, help='New directory for the corrected example')
parser.add_argument('--renderer', type=Path, required=True, help='Path to an authorized local Common Procedure renderer')
options = parser.parse_args()
old, out = options.initial.resolve(), options.output.resolve()
renderer = options.renderer.resolve()
if not renderer.is_file():
    parser.error('--renderer must point to an existing local renderer script')

from playwright.sync_api import sync_playwright

with tempfile.TemporaryDirectory() as d:
    source=Path(d)/'source'; shutil.copytree(old/'source',source)
    history=source/'history/REV-01'; history.mkdir()
    shutil.copy2(old/'handoff.pdf',history/'handoff.pdf')
    shutil.copy2(source/'support/fair-procedure.pdf',history/'fair-procedure.pdf')
    for image in (source/'support').glob('*.png'): shutil.copy2(image,history/image.name)
    app=source/'support/fair-checkin.html'
    text=app.read_text(encoding='utf-8')
    assert '<h1>Check in a guest</h1>' in text
    app.write_text(text.replace('<h1>Check in a guest</h1>','<h1>Register a guest</h1>'),encoding='utf-8')
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='msedge',headless=True)
        page=browser.new_page(viewport={'width':1280,'height':800},device_scale_factor=1)
        page.goto(app.as_uri())
        assert page.get_by_role('heading',name='Register a guest').is_visible()
        def snap(n): page.screenshot(path=str(next((source/'support').glob(f'{n:02}-*.png'))))
        snap(1); page.get_by_label('Guest name').fill('Example Guest'); snap(2)
        page.get_by_role('button',name='Check in').click(); snap(3)
        page.get_by_role('button',name='Upload ticket').click(); snap(4)
        page.get_by_role('button',name='Retry upload').click()
        assert page.get_by_text('Ticket uploaded.').is_visible()
        assert page.get_by_text('Example Guest is checked in.').is_visible()
        snap(5)
        page.reload()
        guest = page.get_by_label('Guest name')
        assert guest.input_value() == ''
        page.get_by_role('button', name='Check in').click()
        warning = page.get_by_text('Enter a guest name.')
        assert warning.is_visible()
        assert not page.get_by_role('heading', name='Ticket upload').is_visible()
        bounds = warning.bounding_box()
        x, y, width, height = (bounds[field] for field in ('x', 'y', 'width', 'height'))
        warning_box = [round(edge) for edge in (x - 4, y - 4, x + width + 4, y + height + 4)]
        page.screenshot(path=str(source/'support/06-blank-name.png'))
        guest.fill('Example Guest')
        page.get_by_role('button', name='Check in').click()
        assert page.get_by_text('Example Guest is checked in.').is_visible()
        assert page.get_by_role('heading', name='Ticket upload').is_visible()
        browser.close()
    manifest = source/'support/fair-procedure.json'
    procedure = json.loads(manifest.read_text(encoding='utf-8'))
    procedure['pages'][0]['steps'][0]['sentences'][1] = 'The field is below Register a guest.'
    procedure['pages'][2]['steps'][0]['sentences'][2] = 'The upload button is ready.'
    procedure['pages'].append({
        'title': 'Recover from a blank guest name',
        'image': '06-blank-name.png',
        'steps': [{
            'heading': 'Enter the missing name',
            'sentences': [
                'The status below the field reads “Enter a guest name.”',
                'Fill in Guest name and select Check in again.',
                'The confirmation and Ticket upload section appear.',
            ],
            'box': warning_box,
            'shape': 'rectangle',
        }],
    })
    manifest.write_text(json.dumps(procedure, indent=2)+'\n', encoding='utf-8')
    subprocess.run([sys.executable, str(renderer), str(manifest), str(source/'support/fair-procedure.pdf')], check=True)
    (source/'correction.json').write_text(json.dumps({'fictional':True,'request':'Change the heading to Register a guest','author':'package author','checker':'same author; self-check','environment':'local Windows, headless Microsoft Edge 1280x800','observed':'Heading, check-in, upload failure and retry observed','prior':'history/REV-01','pending':['independent reviewer','security review']},indent=2)+'\n',encoding='utf-8')
    shutil.copy2(Path(__file__).with_name('build_package.py'), source/'build_package.py')
    subprocess.run([sys.executable,str(source/'build_package.py'),'--output',str(out)],check=True)
