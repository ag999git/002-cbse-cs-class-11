"""Chapter 17 cheat sheet (6 Dec 2026; online plan ch17-online-plan-v4-1.md, O21): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 to 16. The chapter has no
programs, so the boxes hold definitions, tables and rules taken from the printed chapter's words.
Writes:  book/assets/cheatsheets/ch17-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-3/017-ch17-digital-footprints-and-netiquette/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch17_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402
from ch17_common import D, chapter_md, ok, page_check  # noqa: E402

CS = C6.CS
BOXES = [
    ('Your digital footprint (17.1)', [
        ('t', 'A <b>digital footprint</b> = the trail of data you leave whenever you use the internet, knowingly or not. '
              'Also called a <b>digital tattoo</b>. Kept on your <b>device</b> and on <b>servers</b>.'),
        ('tab', [('1 You connect', 'the ISP gives your connection an IP address'),
                 ('2 Name → number', 'the DNS turns www.weather.example into 203.0.113.25'),
                 ('3 Packed', 'packet: destination IP (server), source IP (you), data'),
                 ('4 It travels', 'through the ISP and other networks'),
                 ('5 Written down', 'the server\'s log: time, your IP address, what you asked'),
                 ('6 Reply', 'the two addresses swapped')]),
        ('t', 'An <b>IP address</b> identifies a <b>connection</b>, not a person; only the ISP\'s records, with the time, '
              'say which customer had it.'),
    ]),
    ('Active and passive (17.2)', [
        ('t', '<b>Test:</b> did you mean to share it?'),
        ('tab', [('<b>Active</b>: shared on purpose', 'a post, a review, a form, an email, a like, a typed search'),
                 ('<b>Passive</b>: recorded as you go', 'pages visited, time spent, location, IP address, phone model, '
                  'cookies, a photo\'s place')]),
        ('t', '<b>Cookie</b> = a small file a website keeps in your browser to recognise you. <b>First-party</b>: the '
              'site you use. <b>Third-party</b>: an advertiser on many sites, to follow you.'),
        ('t', '<b>How websites track you:</b> the IP address in every log line; cookies; the pages, searches and time '
              'spent; the location, device and browser. The same third-party cookie comes back from every site with the '
              'advertiser\'s box, so your visits are joined (Figure 17.3).'),
    ]),
    ('Why it matters (17.3)', [
        ('t', 'It <b>cannot be fully erased</b> (servers, backups, screenshots, others\' phones); it is <b>used</b> '
              '(targeted advertising); <b>judged</b> (online reputation); can be <b>misused</b> (fraud); can <b>trace</b> '
              'a person (logs + ISP records).'),
        ('t', '<b>Manage it:</b> think before you post; set privacy yourself; only needed app permissions; sign out on '
              'shared computers; search your own name; share less in public.'),
        ('t', '<b>Private browsing</b> keeps no history or cookies on <i>your device</i>; sites, the network and the ISP '
              'still see your visits.'),
        ('t', '<b>Fraud?</b> No "digital arrest" exists in Indian law. Suspicious call: <b>Chakshu</b> '
              '(sancharsaathi.gov.in). Money lost: <b>1930</b> and <b>cybercrime.gov.in</b>, at once.'),
    ]),
    ('Netizen (17.4)', [
        ('t', 'A <b>netizen</b> (digital citizen) = anyone who uses the internet. A good netizen is <b>safe, ethical, '
              'legal</b>. <b>Netiquette</b> = rules of good behaviour online. Every right (privacy, free expression, '
              'safety, your own work) is also a duty.'),
    ]),
    ('The three etiquettes (17.5–17.7)', [
        ('tab', [('<b>Net</b>', '<b>Be ethical</b>: no copyright violation; share the expertise. <b>Be respectful</b>: '
                  'respect privacy; respect diversity. <b>Be responsible</b>: avoid cyber bullying; don\'t feed the '
                  'troll.'),
                 ('<b>Communication</b>', '<b>Be precise</b>: respect time; respect data limits. <b>Be polite</b>: no ALL '
                  'CAPS, even in disagreement. <b>Be credible</b>: say only what you can stand by.'),
                 ('<b>Social media</b>', '<b>Be secure</b>: choose your password wisely; know who you befriend; beware '
                  'of fake information. <b>Be reliable</b>: think before you upload; never meet an online-only friend '
                  'alone.')]),
    ]),
    ('Words to know', [
        ('tab', [('Synchronous', 'real time: a call, a live chat'), ('Asynchronous', 'reply later: an email, a comment'),
                 ('Spam', 'unwanted bulk messages: wastes time and data, often a fraud; do not reply or click, mark '
                  'as spam'),
                 ('Troll', 'posts to provoke, for fun: ignore, report, block'),
                 ('Cyber bullying', 'repeatedly targeting one person online')]),
        ('t', '<b>Before forwarding:</b> who wrote it? when? does anyone reliable report it? <b>Before posting:</b> is '
              'it true? is it kind? is it necessary?'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 17 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 17 · Digital Footprints and Netiquette · Cheat sheet</h1>'
         '<p class="sub">Computer Science with Python, CBSE Class XI. Example addresses only; no company or app named.</p>'
         '<div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch17-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch17-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch17-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch17-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    t = ('# Revise: Chapter 17 cheat sheet\n\n*Chapter 17 · Revise. The whole chapter on one A4 page, to print and keep.*'
         '\n\n[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch17-cheat-sheet.pdf){ .md-button '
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


# the sheet's key words must be the printed chapter's
CH = chapter_md()
for w in ['digital tattoo', 'third-party cookies', 'first-party cookies', 'How websites track you', 'Spam', 'Be ethical', 'Be credible', 'Be reliable',
          'Chakshu', '1930', 'cybercrime.gov.in', 'Is it true? Is it kind? Is it necessary?']:
    ok(w in CH, f'not in the printed chapter: {w}')

if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page')
