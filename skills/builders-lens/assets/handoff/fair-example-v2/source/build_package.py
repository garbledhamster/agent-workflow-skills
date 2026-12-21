"""Build a portable, fictional fair handoff; no production data or external calls."""
import argparse, json, shutil
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth

HERE = Path(__file__).resolve().parent
SKILL = HERE.parents[1]
PACKAGED = (HERE / 'support').is_dir()
SECTIONS = ['Executive Summary','Original Objectives','Scope of Work','Final Product','How It Works','Common Procedures','Standard Operating Procedures','Technical Documentation','Security and Risk Assessment','Access and Ownership Register','System Administration and Maintenance','Deployment and Environment Records','Proof of Completion','Support and Recovery','Strategic Assessment','Customer Acceptance']
CONTENT = [
 ['Fictional local fair desk. Status: partial / held. Customer acceptance is pending.', 'Next: an independent reviewer rehearses takeover; owner: project lead.', 'No production release or transfer is authorized by this example.'],
 ['REQ-01: volunteers identify the receiving shift. Success requires a named recipient.', 'REQ-02: the organizer reports a missed handoff. Current fix and check remain open.'],
 ['Includes the local desk fixture, illustrated procedure, recovery guidance and editable sources.', 'Excludes real customer systems, live account transfer and production deployment.', 'See source/registers.json for owners, locations, restrictions and transfer status.'],
 ['Revision REV-02 is an illustrative correction record, not an accepted release.', 'Open source/support/fair-checkin.html locally. The following pages show five captured states.', 'The named-shift correction is proposed; these existing captures have not been refreshed.'],
 ['Enter a guest, check in, attempt an upload and retry after the simulated failure.', 'Check-in remains visible after the retry. No server or customer data is involved.', 'For a build sequence, open source/visual/hours.html or booking.html.'],
 ['Open source/support/fair-procedure.pdf for five numbered full-screen procedures.', 'Editable steps and image coordinates are in source/support/fair-procedure.json.', 'A separate reader has not rehearsed these procedures.'],
 ['Use source/support/fair-recovery.md for starting state, stop rules and expected results.', 'To practice safely copy the package to a scratch folder; open the local fixture there.', 'Reload resets the simulated session. A restore exercise remains unverified.'],
 ['Repository: local Builder’s Lens candidate; exact commit must be recorded at delivery.', 'Editable files and the fixture are under source/. Open HTML directly in a browser.', 'See source/registers.json for the Decision Register; costs and real infrastructure are unknown.'],
 ['Fixture runs locally with invented data. Production permissions and controls are unknown.', 'Security review and independent review are pending; owner: project lead.', 'Do not put passwords, tokens or recovery codes into this package.'],
 ['Customer owns any real accounts; no production account is transferred here.', 'Use a customer-approved secure channel for access. Recovery owner and proof remain open.', 'See source/registers.json for asset locations and transfer status.'],
 ['Uploads and retry are simulated; patch, monitoring, backups and restore owners are unassigned.', 'Hold maintenance and transfer until owners and checks are agreed.', 'Renewal, licensing and operating costs remain unknown.'],
 ['Local HTML is the only demonstrated environment; no live deployment is included.', 'A future authorized deployment needs its own revision, verification and reversal record.', 'Do not infer deployment authority or a release from this package.'],
 ['Trace: REQ-01 -> DEC-01 -> TASK-01 -> REV-01 -> CHECK-01 -> EVID-01.', 'REV-01 proof and capture are stale following REQ-02. REV-02 retest is pending.', 'See source/record.json for the page map, check owners, history and proof limits.', 'QA, security, screen correction and independent takeover remain open.'],
 ['For the simulated upload failure use source/support/fair-recovery.md.', 'Stop if the stated result is absent; preserve the message and contact the assigned maintainer.', 'Escalation and actual support contacts for a real project remain to be assigned.'],
 ['The package makes the local fixture and known gaps reviewable; business benefit is not measured.', 'Recommendation: hold release until the corrected journey, security and independent takeover pass.', 'Costs, actual account ownership and ongoing support remain customer decisions.'],
 ['Decision: pending customer decision. Authorized signer and date: not supplied.', 'An authorized customer may accept, accept with permitted named exceptions, or return for correction.', 'A mandatory unresolved check cannot be waived by signature. Keep signed snapshots unchanged.']]

def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')

def draw_lines(c, lines, y=716):
    c.setFont('Helvetica', 10.5)
    for line in lines:
        words=line.split(); row=''
        for word in words:
            candidate=(row+' '+word).strip()
            if stringWidth(candidate,'Helvetica',10.5)>490:
                c.drawString(54,y,row); y-=16; row=word
            else: row=candidate
        if row: c.drawString(54,y,row); y-=19
    return y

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
    write_json(provenance, metadata)
    (source/'visual').mkdir()
    for f in ('hours.html','hours.json','booking.html','booking.json'):
        shutil.copy2((HERE/'visual' if PACKAGED else SKILL/'assets/build-sequence')/f, source/'visual'/f)
    shutil.copy2((HERE/'visual/18-3.svg' if PACKAGED else SKILL/'references/visual-thinking/assets/examples/18-3.svg'),source/'visual/18-3.svg')
    shutil.copy2(Path(__file__),source/'build_package.py')
    page_map={name: (i+2 if i<4 else i+7) for i,name in enumerate(SECTIONS)}
    trace={'requirement':'REQ-01','decision':'DEC-01','ticket':'TASK-01','author':'OP (fictional)','checker':'SU (fictional; no actual independent verification)',
           'old':{'revision':'REV-01','check':'CHECK-01','evidence':'EVID-01','status':'stale','guide_page':page_map['Proof of Completion']},
           'current':{'revision':'REV-02','check':'CHECK-02','evidence':'not yet available','status':'retest pending','guide_page':page_map['Proof of Completion']}}
    record={'fictional':True,'package':'Complete example; unfinished','reader_paths':{'owner':[1,2,3,9,10,13,15,16],'employee':[4,5,6,7,14],'maintainer':[8,9,10,11,12,13,14]},
            'page_map':page_map,'trace':trace,'takeover':{'status':'not independently rehearsed','owner':'project lead','next':'Give only package and authorized access to independent reviewer'},
            'acceptance':{'status':'pending customer decision','revision':'REV-02','signer':None,'date':None},'release':{'status':'held','authority':'not assigned','mandatory_checks':['corrected journey','security review','independent takeover']}}
    write_json(source/'record.json',record)
    if corrected:
        trace['current']['status'] = 'tested locally; independent review pending'
        trace['current']['evidence'] = 'source/correction.json and refreshed captures; procedure PDF remains stale'
        shutil.copytree(HERE/'history',source/'history')
        shutil.copy2(HERE/'correction.json',source/'correction.json')
        write_json(source/'record.json',record)
    else:
        (source/'history').mkdir(); write_json(source/'history/REV-01.json',{'fictional':True,'trace':trace['old'],'reason':'Illustrative prior result retained after REQ-02; not an observed failure.'})
    registers={'decision_register':[{'id':'DEC-01','question':'How is the next shift identified?','evidence':'REQ-01 and REQ-02, fictional reports','decision':'Propose named recipient','reason':'Reduce ambiguous handoff','alternatives':['verbal handoff'],'tradeoffs':'Roster ownership required','owner':'project lead','status':'proposed','reconsider':'After actual user check'}],
      'deliverables':[{'asset':'support/fair-checkin.html','owner':'example maintainer','version':'checkout candidate','location':'source/support/','access':'local browser','rights':'fictional fixture','transfer':'illustrative only'}, {'asset':'visual/hours.html and booking.html','owner':'example maintainer','version':'checkout candidate','location':'source/visual/','access':'local browser','rights':'local example','transfer':'illustrative only'}, {'asset':'operations/*.json','owner':'project lead','version':'checkout candidate','location':'source/operations/','access':'local file','rights':'fictional','transfer':'not transferred'}]}
    write_json(source/'registers.json',registers)
    shutil.copy2(HERE/'takeover.md',source/'takeover.md')
    c=canvas.Canvas(str(out/'handoff.pdf'),pagesize=letter)
    c.setTitle('Fictional fair handoff - incomplete example')
    c.setFont('Helvetica-Bold',18); c.drawString(54,745,'Fictional fair handoff')
    c.setFont('Helvetica',10); c.drawString(54,726,'Contents - select a section. Partial; acceptance and independent takeover pending.')
    for i,name in enumerate(SECTIONS):
        y=703-i*26
        c.setFont('Helvetica',10); c.drawString(65,y,f'{i+1:02}. {name}'); c.drawRightString(550,y,str(page_map[name]))
        c.linkRect('',f'section-{i}',(54,y-3,555,y+14),relative=0,thickness=0)
    c.showPage()
    for i,(name,lines) in enumerate(zip(SECTIONS,CONTENT)):
        c.bookmarkPage(f'section-{i}'); c.addOutlineEntry(name,f'section-{i}',0,False)
        c.setFont('Helvetica-Bold',16); c.drawString(54,745,f'{i+1}. {name}')
        if corrected and i == 3:
            lines = ['Corrected local heading: Register a guest. The refreshed captures follow.', 'The illustrated procedure PDF remains stale and requires a separate update and check.']
        if corrected and i == 12:
            lines = ['REQ-02: heading corrected and checked locally in Edge; independent review pending.', 'Earlier screenshots are retained in source/history/REV-01 and marked stale.', 'Procedure PDF, security review and independent takeover remain open.']
        draw_lines(c,lines)
        c.setFont('Helvetica',9); c.drawString(54,35,f'Fictional example - page {page_map[name]}')
        c.showPage()
        if i==3:
            for n in range(1,6):
                image=next((source/'support').glob(f'{n:02}-*.png'))
                c.setFont('Helvetica-Bold',13); c.drawString(54,750,f'Screen {n}: {image.stem} - '+('corrected capture' if corrected else 'prior capture, stale for correction'))
                c.drawImage(ImageReader(str(image)),54,270,width=504,height=430,preserveAspectRatio=True,anchor='c')
                c.setFont('Helvetica',10); c.drawString(54,220,'See numbered procedure and editable manifest in source/support/.')
                c.showPage()
    c.save()
    print(out/'handoff.pdf')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',type=Path,required=True); a=p.parse_args(); build(a.output)
