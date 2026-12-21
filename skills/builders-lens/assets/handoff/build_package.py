"""Build a portable, fictional fair handoff; no production data or external calls."""
import argparse, json, shutil
from html import escape
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1]
PACKAGED = (HERE / 'support').is_dir()
SECTIONS = ['Executive Summary','Original Objectives','Scope of Work','Final Product','How It Works','Common Procedures','Standard Operating Procedures','Technical Documentation','Security and Risk Assessment','Access and Ownership Register','System Administration and Maintenance','Deployment and Environment Records','Proof of Completion','Support and Recovery','Strategic Assessment','Customer Acceptance']
READER_PATHS = {
    'owner': [1, 2, 3, 9, 10, 13, 15, 16],
    'employee': [4, 5, 6, 7, 14],
    'maintainer': [8, 9, 10, 11, 12, 13, 14],
}
READER_INTRO = {
    'owner': 'Review the outcome, obligations, exceptions and the acceptance decision.',
    'employee': 'Find the screens, everyday procedures and help for a failed step.',
    'maintainer': 'Find the design, editable files, environments and recovery.',
}
REGISTER_TITLES = {'decision_register': 'Decision Register', 'deliverables': 'Deliverables and Assets Register'}
REGISTER_LINKS = {
    'Scope of Work': 'deliverables',
    'Technical Documentation': 'decision_register',
    'Access and Ownership Register': 'deliverables',
    'Strategic Assessment': 'decision_register',
}
CONTENT = [
 ['Fictional local fair desk. Status: partial / held. Customer acceptance is pending.', 'Next: an independent reviewer rehearses takeover; owner: project lead.', 'No production release or transfer is authorized by this example.'],
 ['REQ-01: volunteers identify the receiving shift. Success requires a named recipient.', 'REQ-02: the organizer reports a missed handoff. Current fix and check remain open.'],
 ['Includes the local desk fixture, illustrated procedure, recovery guidance and editable sources.', 'Excludes real customer systems, live account transfer and production deployment.', 'See source/registers.json for owners, locations, restrictions and transfer status.'],
 ['Revision REV-02 is an illustrative correction record, not an accepted release.', 'Open source/support/fair-checkin.html locally. The following pages show the recorded states.', 'The named-shift correction is proposed; these existing captures have not been refreshed.'],
 ['Enter a guest, check in, attempt an upload and retry after the simulated failure.', 'Check-in remains visible after the retry. No server or customer data is involved.', 'For a build sequence, open source/visual/hours.html or booking.html.'],
 ['Editable steps and image coordinates are in source/support/fair-procedure.json.', 'A separate reader has not rehearsed these procedures.'],
 ['Use source/support/fair-recovery.md for starting state, stop rules and expected results.', 'To practice safely copy the package to a scratch folder; open the local fixture there.', 'Reload resets the simulated session. A restore exercise remains unverified.'],
 ['Repository: local Builder’s Lens candidate; exact commit must be recorded at delivery.', 'Editable files and the fixture are under source/. Open HTML directly in a browser.', 'See source/registers.json for the Decision Register; costs and real infrastructure are unknown.'],
 ['Fixture runs locally with invented data. Production permissions and controls are unknown.', 'Security review and independent review are pending; owner: project lead.', 'Do not put passwords, tokens or recovery codes into this package.'],
 ['Customer owns any real accounts; no production account is transferred here.', 'Use a customer-approved secure channel for access. Recovery owner and proof remain open.', 'See source/registers.json for asset locations and transfer status.'],
 ['Uploads and retry are simulated; patch, monitoring, backups and restore owners are unassigned.', 'Hold maintenance and transfer until owners and checks are agreed.', 'Renewal, licensing and operating costs remain unknown.'],
 ['Local HTML is the only demonstrated environment; no live deployment is included.', 'A future authorized deployment needs its own revision, verification and reversal record.', 'Do not infer deployment authority or a release from this package.'],
 ['Trace: REQ-01 -> DEC-01 -> TASK-01 -> REV-01 -> CHECK-01 -> EVID-01.', 'REV-01 proof and capture are stale following REQ-02. REV-02 retest is pending.', 'See source/record.json for the page map, check owners, history and proof limits.', 'QA, security, screen correction and independent takeover remain open.'],
 ['For the simulated upload failure use source/support/fair-recovery.md.', 'Stop if the stated result is absent; preserve the message and contact the assigned maintainer.', 'Escalation and actual support contacts for a real project remain to be assigned.'],
 ['The package makes the local fixture and known gaps reviewable; business benefit is not measured.', 'Recommendation: keep release held pending the receiving-shift check, security review and independent takeover.', 'See the Decision Register in source/registers.json for the proposed receiving-shift decision.', 'Costs, actual account ownership and ongoing support remain customer decisions.'],
 ['Decision: pending customer decision. Authorized signer and date: not supplied.', 'An authorized customer may accept, accept with permitted named exceptions, or return for correction.', 'A mandatory unresolved check cannot be waived by signature. Keep signed snapshots unchanged.']]

def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')

def draw_lines(c, lines, y=716, *, font='Helvetica'):
    c.setFont(font, 10.5)
    for line in lines:
        words=line.split(); row=''
        for word in words:
            candidate=(row+' '+word).strip()
            if stringWidth(candidate,font,10.5)>490:
                c.drawString(54,y,row); y-=16; row=word
            else: row=candidate
        if row: c.drawString(54,y,row); y-=19
    return y

def draw_link(c, label, destination, x, y):
    size = 10.5
    width = stringWidth(label, 'Helvetica', size)
    c.setFont('Helvetica', size)
    c.setFillColorRGB(0.09, 0.29, 0.48)
    c.drawString(x, y, label)
    c.line(x, y-2, x+width, y-2)
    c.setFillGray(0)
    c.linkRect('', destination, (x, y-3, x+width, y+12), relative=0, thickness=0)

def draw_reader_paths(c, paths, page_map):
    c.bookmarkPage('reader-paths')
    c.setFont('Helvetica-Bold', 18)
    c.drawString(54, 745, 'Reader paths')
    y = 710
    for role in READER_PATHS:
        c.setFont('Helvetica-Bold', 13)
        c.drawString(54, y, f'{role.title()} path')
        y = draw_lines(c, [READER_INTRO[role]], y-20) - 3
        steps = paths[role]
        rows = (len(steps)+1)//2
        for index, step in enumerate(steps):
            column, row = divmod(index, rows)
            title = SECTIONS[step-1]
            x = 65 + 247*column
            draw_link(c, title, f'section-{step-1}', x, y-18*row)
            c.setFont('Helvetica', 9)
            c.drawRightString(x+232, y-18*row, str(page_map[title]))
        y -= 18*rows+36
    draw_link(c, 'Back to contents', 'contents', 54, 35)
    c.showPage()

def draw_register(c, key, rows):
    title = REGISTER_TITLES[key]
    first_page = c.getPageNumber()
    c.bookmarkPage(key)
    c.setFont('Helvetica-Bold', 18)
    c.drawString(54, 745, title)
    y = draw_lines(c, ['Editable register: source/registers.json'], 722) - 6
    label_key = 'id' if key == 'decision_register' else 'asset'
    for row in rows:
        lines = [row[label_key]]
        for field, value in row.items():
            if field == label_key:
                continue
            text = ', '.join(value) if isinstance(value, list) else str(value)
            lines.append(f"{field.title()}: {text}")
        for line in lines:
            for wrapped in simpleSplit(line, 'Helvetica', 10.5, 490):
                if y < 58:
                    draw_link(c, 'Back to contents', 'contents', 54, 35)
                    c.showPage()
                    c.setFont('Helvetica-Bold', 16)
                    c.drawString(54, 745, f'{title} (continued)')
                    y = 715
                c.setFont('Helvetica', 10.5)
                c.drawString(54, y, wrapped)
                y -= 15
        y -= 13
    draw_link(c, 'Back to contents', 'contents', 54, 35)
    c.showPage()
    return first_page

def proof_entries(record):
    entries = [
        (name, check['result'], check['evidence'], check['evidence_scope'])
        for name, check in record['requirements'].items()
    ]
    if 'screen_correction' in record:
        check = record['screen_correction']
        note = f"{check['gap']}. Earlier captures: {check['prior']}."
        entries.append((check['id'], check['result'], check['evidence'], note))
    prior = record['trace']['old']
    entries.append((
        prior['check'], f"{prior['revision']} / {prior['evidence']} is {prior['status']}.",
        prior['evidence_file'], 'Illustrative prior evidence stays available. The current retest is pending.',
    ))
    return entries

def draw_proof_index(c, entries):
    y = 716
    for key, result, path, _ in entries:
        draw_link(c, f'{key} evidence', f'proof-{key}', 54, y)
        y = draw_lines(c, [result, f'Editable evidence: {path}'], y-18) - 6
    draw_lines(c, [
        'DEC-01 / TASK-01 / CHECK-02, REV-02. Operations owns the fictional handoff recheck.',
        'See source/record.json for check owners, history and proof limits.',
        'Security review and independent takeover remain open.',
    ], y)

def draw_proof_evidence(c, entries):
    page = c.getPageNumber()
    c.setFont('Helvetica-Bold', 18)
    c.drawString(54, 745, 'Proof evidence')
    y = 706
    for key, result, path, note in entries:
        c.bookmarkHorizontalAbsolute(f'proof-{key}', y+18, left=54)
        c.setFont('Helvetica-Bold', 13)
        c.drawString(54, y, key)
        y = draw_lines(c, [result, note, f'Editable evidence: {path}'], y-20) - 14
    proof_index = SECTIONS.index('Proof of Completion')
    draw_link(c, 'Back to Proof of Completion', f'section-{proof_index}', 54, 35)
    c.showPage()
    return page


def procedure_captures(support):
    manifest = json.loads((support/'fair-procedure.json').read_text(encoding='utf-8'))
    captures = [(support/screen['image'], screen['title'], screen['steps']) for screen in manifest['pages']]
    if not captures or len({image.name for image, _, _ in captures}) != len(captures):
        raise ValueError('Every procedure needs its own capture.')
    for image, _, steps in captures:
        if image.parent != support or image.suffix.lower() != '.png' or not image.is_file() or not steps:
            raise ValueError(f'Expected a local procedure capture and steps for {image.name}.')
    return captures


def draw_capture_gallery(c, captures, corrected):
    revision_label = 'corrected capture' if corrected else 'prior capture, stale for correction'
    step_number = 1
    for screen_number, (image, _, steps) in enumerate(captures, 1):
        c.setFont('Helvetica-Bold', 13)
        c.drawString(54, 750, f'Screen {screen_number}: {image.stem} - {revision_label}')
        c.drawImage(ImageReader(str(image)), 54, 270, width=504, height=430, preserveAspectRatio=True, anchor='c')
        y = 239
        for step in steps:
            y = draw_lines(c, [f'{step_number}. {step["heading"]}'], y, font='Helvetica-Bold')
            y = draw_lines(c, step['sentences'], y)
            step_number += 1
        if y < 54:
            raise ValueError(f'Procedure text does not fit below {image.name}.')
        draw_lines(c, ['See numbered procedure and editable manifest in source/support/.'], y)
        c.showPage()


def section_lines(index, capture_count, corrected):
    if corrected and index == 3:
        return ['Corrected local heading: Register a guest. The refreshed captures follow.',
                'The illustrated procedure PDF was regenerated; independent walkthrough is pending.']
    if SECTIONS[index] == 'Common Procedures':
        return [f'Open source/support/fair-procedure.pdf for {capture_count} numbered full-screen procedures.',
                *CONTENT[index]]
    return CONTENT[index]


def reader_link(label, href):
    return f'<a href="{escape(href)}">{escape(label)}</a>'


def reader_details(fields):
    lines = ['<dl>']
    for name, value in fields.items():
        label = name.replace('_', ' ').capitalize()
        text = ', '.join(map(str, value)) if isinstance(value, list) else str(value)
        lines.append(f'<dt>{escape(label)}</dt><dd>{escape(text)}</dd>')
    return '\n'.join([*lines, '</dl>'])


def write_reader(source, record, registers, entries, captures, corrected):
    lines = ['''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Fictional fair handoff</title>
<style>
body { max-width: 72ch; margin: 0 auto; padding: 1.25rem; color: #17252e; background: #fff; font: 1.125rem/1.6 system-ui, sans-serif; }
a { color: #174778; text-underline-offset: .15em; }
:focus-visible { outline: .18rem solid #174778; outline-offset: .18rem; }
p, dd { overflow-wrap: anywhere; }
img { max-width: 100%; height: auto; }
figure { margin: 1.5rem 0; }
dt { font-weight: 650; }
dd { margin-inline-start: 1rem; }
section { scroll-margin-top: 1rem; }
</style>
</head>
<body>
<a href="#handoff">Skip to handoff sections</a>
<header>
<h1>Fictional fair handoff</h1>
<p>The local example is partial. Customer acceptance and independent takeover are pending.</p>
<p><a href="../handoff.pdf">Open the searchable handoff PDF</a></p>
</header>
<nav aria-labelledby="reader-paths-heading">
<h2 id="reader-paths-heading">Reader paths</h2>''']
    for role in READER_PATHS:
        lines.append(f'<section id="{escape(role)}-path"><h3>{escape(role.title())} path</h3>')
        lines.append(f'<p>{escape(READER_INTRO[role])}</p><ol>')
        for step in record['reader_paths'][role]:
            lines.append(f'<li>{reader_link(SECTIONS[step-1], f"#section-{step}")}</li>')
        lines.append('</ol></section>')
    lines.append('</nav><nav aria-label="Contents"><h2>Contents</h2><ol>')
    for number, name in enumerate(SECTIONS, 1):
        lines.append(f'<li>{reader_link(name, f"#section-{number}")}</li>')
    lines.append('</ol></nav><main id="handoff" tabindex="-1">')

    resources = {
        4: [('Open the local check-in fixture', 'support/fair-checkin.html')],
        5: [('Hours build sequence', 'visual/hours.html'), ('Booking build sequence', 'visual/booking.html')],
        6: [('Numbered procedure manifest', 'support/fair-procedure.json'), ('Capture descriptions', '#captures')],
        7: [('Recovery procedure', 'support/fair-recovery.md'), ('Takeover walkthrough', 'takeover.md')],
        8: [('Editable builder', 'build_package.py')],
        13: [('Editable proof record', 'record.json')],
        14: [('Upload recovery and stop conditions', 'support/fair-recovery.md')],
    }
    prior = record['trace']['old']
    proof = {**record['requirements'], prior['check']: prior}
    if 'screen_correction' in record:
        correction = record['screen_correction']
        proof[correction['id']] = correction
    for number, name in enumerate(SECTIONS, 1):
        lines.append(f'<section id="section-{number}"><h2>{number}. {escape(name)}</h2>')
        for text in section_lines(number-1, len(captures), corrected):
            lines.append(f'<p>{escape(text)}</p>')
        for label, path in resources.get(number, []):
            lines.append(f'<p>{reader_link(label, path)}</p>')
        if name in REGISTER_LINKS:
            key = REGISTER_LINKS[name]
            lines.append(f'<p>{reader_link(REGISTER_TITLES[key], "#" + key)}</p>')
        if number == 4:
            lines.append('<h3 id="captures">Screen captures and procedures</h3>')
            lines.append('<p>Corrected local captures.</p>' if corrected else '<p>Prior captures, stale for the correction.</p>')
            step_number = 1
            for image, title, steps in captures:
                lines.append(f'<figure><img src="support/{escape(image.name)}" alt="{escape(title)} screen" />')
                lines.append(f'<figcaption><h4>{escape(title)}</h4><ol start="{step_number}">')
                for step in steps:
                    lines.append(f'<li><strong>{escape(step["heading"])}</strong>')
                    lines.extend(f'<p>{escape(sentence)}</p>' for sentence in step['sentences'])
                    lines.append('</li>')
                    step_number += 1
                lines.append('</ol></figcaption></figure>')
        if number == 13:
            lines.append('<ul id="proof-links" aria-label="Proof entries">')
            for key, _, _, _ in entries:
                lines.append(f'<li>{reader_link(f"{key} evidence", f"#proof-{key}")}</li>')
            lines.append('</ul>')
            for key, result, path, scope in entries:
                target = path.removeprefix('source/')
                lines.append(f'<section id="proof-{escape(key)}"><h3>{escape(key)}</h3>')
                lines.append(f'<p>{escape(result)}</p><p>{escape(scope)}</p>')
                fields = {label: value for label, value in proof[key].items()
                          if label not in {'id', 'result', 'evidence', 'evidence_file', 'evidence_scope'}}
                lines.append(reader_details(fields))
                lines.append(f'<p>{reader_link(f"{key} editable evidence", target)}</p></section>')
        lines.append('</section>')

    for key, title in REGISTER_TITLES.items():
        lines.append(f'<section id="{key}"><h2>{title}</h2>')
        for row in registers[key]:
            label = 'id' if key == 'decision_register' else 'asset'
            lines.append(f'<h3>{escape(row[label])}</h3>')
            lines.append(reader_details({name: value for name, value in row.items() if name != label}))
        lines.append('</section>')
    lines.append('</main></body></html>')
    (source/'reader.html').write_text('\n'.join(lines)+'\n', encoding='utf-8')


def build(out):
    corrected = PACKAGED and (HERE/'correction.json').exists()
    out.mkdir(parents=True, exist_ok=False)
    source=out/'source'; source.mkdir()
    for name in ('support','operations'):
        shutil.copytree((HERE if PACKAGED else SKILL/'assets')/name, source/name)
    provenance = source/'support/method-provenance.json'
    metadata = json.loads(provenance.read_text(encoding='utf-8'))
    for item in metadata.get('sources', []):
        if '.agents/skills/' in item.get('path', ''):
            item['path'] = 'skill:' + item['path'].split('.agents/skills/', 1)[1]
    (source/'visual').mkdir()
    for f in ('hours.html','hours.json','booking.html','booking.json'):
        shutil.copy2((HERE/'visual' if PACKAGED else SKILL/'assets/build-sequence')/f, source/'visual'/f)
    shutil.copy2((HERE/'visual/18-3.svg' if PACKAGED else SKILL/'references/visual-thinking/assets/examples/18-3.svg'),source/'visual/18-3.svg')
    shutil.copy2(Path(__file__),source/'build_package.py')
    captures = procedure_captures(source/'support')
    for image, _, _ in captures:
        if image.name not in metadata['examples']:
            metadata['examples'].append(image.name)
    write_json(provenance, metadata)
    reader_paths_page = 2
    section_start = reader_paths_page + 1
    page_map = {name: section_start+i+(len(captures) if i >= 4 else 0) for i, name in enumerate(SECTIONS)}
    input_record = HERE/'record.json'
    reader_paths = READER_PATHS
    if PACKAGED and input_record.is_file():
        reader_paths = json.loads(input_record.read_text(encoding='utf-8'))['reader_paths']
    proof_page = page_map['Proof of Completion']
    work_record = 'source/operations/fair-work-record.json'
    trace={'requirement':'REQ-01','decision':'DEC-01','ticket':'TASK-01','author':'OP (fictional)','checker':'SU (fictional; no actual independent verification)',
           'old':{'revision':'REV-01','check':'CHECK-01','evidence':'EVID-01','evidence_file':'source/history/REV-01.json','status':'stale','guide_page':proof_page},
           'current':{'revision':'REV-02','check':'CHECK-02','evidence':'not yet available','status':'retest pending','guide_page':proof_page}}
    handoff_check = {
        'decision': 'DEC-01',
        'ticket': 'TASK-01',
        'check': 'CHECK-02',
        'revision': 'REV-02',
        'environment': 'Fictional local fair desk; check has not run',
        'performer': 'OP (assigned in example)',
        'checker': 'SU (assigned in example)',
        'owner': 'Operations (fictional)',
        'evidence': work_record,
        'evidence_scope': 'Reported problem and planned recheck',
        'guide_page': proof_page,
    }
    requirements = {
        'REQ-01': dict(handoff_check, result='Pending. A volunteer identifying the named receiving shift has not been observed.'),
        'REQ-02': dict(handoff_check, result='Pending. The organizer reported a missed handoff. Recovery has not been observed.'),
    }
    record={'fictional':True,'package':'Complete example; unfinished','reader_paths':reader_paths,
            'page_map':page_map,'trace':trace,'requirements':requirements,'takeover':{'status':'not independently rehearsed','owner':'project lead','next':'Give only package and authorized access to independent reviewer'},
            'acceptance':{'status':'pending customer decision','revision':'REV-02','signer':None,'date':None},'release':{'status':'held','authority':'not assigned','mandatory_checks':['receiving-shift check','security review','independent takeover']}}
    assembled_work_record = out / work_record
    operations = json.loads(assembled_work_record.read_text(encoding='utf-8'))
    operations['trace']['guide_page'] = proof_page
    operations['trace']['current_proof'] = 'source/record.json'
    write_json(assembled_work_record, operations)
    if corrected:
        shutil.copytree(HERE/'history',source/'history')
        shutil.copy2(HERE/'correction.json',source/'correction.json')
        observation = json.loads((source/'correction.json').read_text(encoding='utf-8'))
        record['screen_correction'] = {
            'id': 'CHG-01',
            'request': observation['request'],
            'revision': 'REV-02',
            'environment': observation['environment'],
            'performer': observation['author'],
            'checker': observation['checker'],
            'owner': 'example maintainer',
            'evidence': 'source/correction.json',
            'prior': 'source/history/REV-01',
            'result': 'Heading and check-in recovery observed in a self-check.',
            'gap': 'Independent walkthrough pending',
            'guide_page': proof_page,
        }
    else:
        (source/'history').mkdir(); write_json(source/'history/REV-01.json',{'fictional':True,'trace':trace['old'],'reason':'Illustrative prior result retained after REQ-02; not an observed failure.'})
    registers={'decision_register':[{'id':'DEC-01','question':'How is the next shift identified?','evidence':'REQ-01 and REQ-02, fictional reports','decision':'Propose named recipient','reason':'Reduce ambiguous handoff','alternatives':['verbal handoff'],'tradeoffs':'Roster ownership required','owner':'project lead','status':'proposed','reconsider':'After actual user check'}],
      'deliverables':[{'asset':'support/fair-checkin.html','owner':'example maintainer','version':'checkout candidate','location':'source/support/','access':'local browser','rights':'fictional fixture','transfer':'illustrative only'}, {'asset':'visual/hours.html and booking.html','owner':'example maintainer','version':'checkout candidate','location':'source/visual/','access':'local browser','rights':'local example','transfer':'illustrative only'}, {'asset':'operations/*.json','owner':'project lead','version':'checkout candidate','location':'source/operations/','access':'local file','rights':'fictional','transfer':'not transferred'}]}
    input_registers = HERE/'registers.json'
    if PACKAGED and input_registers.is_file():
        registers = json.loads(input_registers.read_text(encoding='utf-8'))
    write_json(source/'registers.json',registers)
    shutil.copy2(HERE/'takeover.md',source/'takeover.md')
    entries = proof_entries(record)
    c=canvas.Canvas(str(out/'handoff.pdf'),pagesize=letter)
    c.setTitle('Fictional fair handoff - incomplete example')
    c.bookmarkPage('contents')
    c.setFont('Helvetica-Bold',18); c.drawString(54,745,'Fictional fair handoff')
    c.setFont('Helvetica',10); c.drawString(54,726,'Contents - select a section. Partial; acceptance and independent takeover pending.')
    draw_link(c, 'Reader paths', 'reader-paths', 54, 703)
    c.setFont('Helvetica', 10)
    c.drawRightString(550, 703, str(reader_paths_page))
    for i,name in enumerate(SECTIONS):
        y=678-i*26
        c.setFont('Helvetica',10); c.drawString(65,y,f'{i+1:02}. {name}'); c.drawRightString(550,y,str(page_map[name]))
        c.linkRect('',f'section-{i}',(54,y-3,555,y+14),relative=0,thickness=0)
    for row, (key, title) in enumerate(REGISTER_TITLES.items()):
        draw_link(c, title, key, 54, 253-23*row)
    c.showPage()
    draw_reader_paths(c, reader_paths, page_map)
    for i,name in enumerate(SECTIONS):
        c.bookmarkPage(f'section-{i}'); c.addOutlineEntry(name,f'section-{i}',0,False)
        c.setFont('Helvetica-Bold',16); c.drawString(54,745,f'{i+1}. {name}')
        lines = section_lines(i, len(captures), corrected)
        if name == 'Proof of Completion':
            draw_proof_index(c, entries)
        else:
            y = draw_lines(c,lines)
            if name in REGISTER_LINKS:
                key = REGISTER_LINKS[name]
                draw_link(c, REGISTER_TITLES[key], key, 54, y-5)
        c.setFont('Helvetica',9); c.drawString(54,35,f'Fictional example - page {page_map[name]}')
        c.showPage()
        if i==3:
            draw_capture_gallery(c, captures, corrected)
    record['navigation'] = {'reader_paths_page': reader_paths_page, 'register_pages': {
        key: draw_register(c, key, registers[key]) for key in REGISTER_TITLES
    }}
    record['navigation']['proof_evidence_page'] = draw_proof_evidence(c, entries)
    c.save()
    write_json(source/'record.json',record)
    write_reader(source, record, registers, entries, captures, corrected)
    print(out/'handoff.pdf')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',type=Path,required=True); a=p.parse_args(); build(a.output)
