"""Chapter 20 cheat sheet (8 Dec 2026; online plan ch20-online-plan-v3-1.md, P18; the "summary" the printed end matter
promises): one printable A4 page, made by program, in Chapter 6's layout (tools/ch06_cheatsheet.py), as Chapters 17-19.
The boxes hold definitions, tables and rules taken from the printed chapter's words (key words checked against it).
No company or brand names; people-first words.
Writes:  book/assets/cheatsheets/ch20-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-3/020-ch20-e-waste-technology-and-society/revise-cheat-sheet.md
22 Dec 2026, book v5 (online plan ch20-online-plan-v5-1.md, O-G): NCERT's measurements and
looking after the device added.
Run from the repository root:  python tools/ch20_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402
from ch20_common import D, chapter_md, ok, page_check  # noqa: E402

CS = C6.CS
BOXES = [
    ('E-waste and why it is harmful (20.1)', [
        ('t', '<b>E-waste</b> = electrical and electronic equipment thrown away, whole or in parts: broken, outdated '
              'or simply replaced. One of the fastest-growing kinds of solid waste.'),
        ('tab', [('<b>Valuable</b>', 'copper, gold, silver, platinum, aluminium: recovered and used again'),
                 ('<b>Toxic</b>', '<b>lead, mercury, cadmium</b>: harm the brain, kidneys and bones'),
                 ('<b>Landfill</b>', 'substances <b>leach</b> into soil and ground water'),
                 ('<b>Burning</b>', 'toxic fumes and dust into the air')]),
        ('t', 'Dumped gadgets poison <b>S</b>oil, <b>W</b>ater and <b>A</b>ir, then us; children are harmed most.'),
    ]),
    ('E-waste management (20.2)', [
        ('t', '<b>E-waste management</b>: handling e-waste with the least harm, from buying to final disposal. '
              'In order of preference:'),
        ('tab', [('1 <b>Reduce</b>', 'before buying: buy only what you need'),
                 ('2 <b>Reuse</b>', 'still working: give or sell, after backup, sign-out, reset'),
                 ('3 <b>Repair</b>', 'broken: battery, screen, port'),
                 ('4 <b>Recycle</b>', 'dead: only at a <b>registered recycler</b>')]),
        ('t', '<b>Recycling</b>, five steps: <b>C</b>ollection, <b>D</b>ismantling, <b>S</b>egregation, '
              '<b>R</b>ecovery, safe <b>D</b>isposal (Careful Doctors Save Real Diamonds). '
              '<b>Benefits:</b> people, planet, pocket. Refurbished = repaired and sold again.'),
    ]),
    ('Right and wrong ways (20.2)', [
        ('tab', [('Household dustbin', 'wrong: landfill, leaching'),
                 ('Unregistered scrap dealer', 'wrong: broken by hand, cables burnt'),
                 ('Drawer for years', 'no harm yet, no reuse either'),
                 ('Given or sold, data erased', 'right: used again'),
                 ('Registered recycler, take-back, school drive', 'right: least harm')]),
    ]),
    ('Gender issues (20.3)', [
        ('t', 'Fewer girls choose computing (<b>under-representation</b>), and the lab culture is not girl-friendly: '
              'a gap in <b>opportunity and encouragement</b>, not ability.'),
        ('tab', [('<b>R</b>ole models few', 'talks by women engineers'),
                 ('<b>A</b>ccess at home less', 'equal lab time'),
                 ('<b>I</b>nterest, confidence low', 'coding clubs, contests'),
                 ('<b>S</b>tereotypes', 'computing is for everyone'),
                 ('<b>E</b>ncouragement less', 'mixed pairs, <b>rotating roles</b>')]),
    ]),
    ('Disability issues (20.4)', [
        ('tab', [('Seeing', '<b>screen reader</b>'), ('Hearing', '<b>captions</b>'),
                 ('Moving the hands', '<b>voice typing</b>'), ('Reading, learning', '<b>text to speech</b>')]),
        ('t', '<b>Assistive technology</b> helps a person with a disability use a computer; <b>accessibility</b> makes '
              'it usable by everyone; <b>inclusive education</b>: learning together. Issues and solutions: '
              '<b>M</b>aterials (budget, assistive tools), <b>T</b>eachers (training), <b>C</b>urriculum (keyboard and '
              'screen reader), <b>I</b>nfrastructure (ramp, wide doors): Many Teachers Can Include.'),
    ]),
    ('Health and ergonomics (20.5)', [
        ('t', '<b>Ergonomics</b>: designing and arranging a workplace, its furniture and equipment so that it is '
              '<b>safe and comfortable</b>. Head to toe (NCERT): eyes about <b>30°</b> down, <b>19–24 inches</b> (an '
              'arm\'s length) away; neck upright; back supported at 90°; elbows 90°, wrists straight; knees 90°, seat '
              '<b>23–28 inches</b> high; feet flat.'),
        ('tab', [('Eye strain', 'breaks; look far away; less glare'),
                 ('Neck, back pain', 'screen height; supporting chair'),
                 ('Wrist pain', 'wrists straight; keyboard at elbow height'),
                 ('Addiction, stress, obesity', 'screen-free times; outdoor games')]),
        ('t', '<b>Looking after the device</b> (reduce): clean it regularly; wipe the screen with a microfibre cloth; '
              'away from direct heat and sunlight; no food or drink over the keyboard.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 20 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 20 · E-waste, Technology and Society · Cheat sheet</h1>'
         '<p class="sub">Computer Science with Python, CBSE Class XI. No company or brand named.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch20-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch20-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch20-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch20-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    t = ('# Revise: Chapter 20 cheat sheet\n\n*Chapter 20 · Revise. The whole chapter on one A4 page, to print and keep.*'
         '\n\n[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch20-cheat-sheet.pdf){ .md-button '
         '.md-button--primary }\n\n')
    for title, parts in BOXES:
        t += f'## {title}\n\n'
        for kind, p in parts:
            if kind == 't':
                t += C11.md(p) + '\n\n'
            elif kind == 'tab':
                t += '| | |\n|---|---|\n' + ''.join(f'| {C11.md(a)} | {C11.md(b)} |\n' for a, b in p) + '\n'
    page_check('revise-cheat-sheet.md', t)
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


CH = chapter_md()
for w in ['whole or in parts', 'fastest-growing kinds of solid waste', 'lead, mercury and cadmium', 'leach',
          'order of preference', 'registered recycler', 'Segregation', 'Careful Doctors Save Real Diamonds',
          'refurbished', 'under-representation', 'not girl-friendly', 'opportunity and encouragement', 'rotating roles',
          'Screen reader', 'Voice typing', 'Text to speech', 'inclusive education', 'Many Teachers Can Include',
          'safe and comfortable', 'arm\'s length away', 'Wrists straight']:
    ok(w.lower() in CH.lower(), f'not in the printed chapter: {w}')

if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page')
