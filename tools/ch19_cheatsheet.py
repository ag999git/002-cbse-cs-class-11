"""Chapter 19 cheat sheet (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O21; the "summary" the printed end matter
promises): one printable A4 page, made by program, in Chapter 6's layout (tools/ch06_cheatsheet.py), as Chapters 17 and
18. The boxes hold definitions, tables and rules taken from the printed chapter's words (key words checked against it).
No IT Act section numbers (F6); no company or brand names.
Writes:  book/assets/cheatsheets/ch19-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-3/019-ch19-cyber-crime-safety-and-it-act/revise-cheat-sheet.md
22 Dec 2026, book v7 (plan ch19-online-plan-v7-1.md, O-G): sniffing, PC intrusion, denial of service, the certificate
warning, compensation and the Certifying Authority added; still one page.
Run from the repository root:  python tools/ch19_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402
from ch19_common import D, chapter_md, ok, page_check  # noqa: E402

CS = C6.CS
BOXES = [
    ('Cyber crime and hacking (19.1)', [
        ('t', '<b>Cyber crime</b> = a crime in which a computer, phone or network is the <b>target or the tool</b>.'),
        ('tab', [('<b>Ethical hacking</b>', 'white hat · owner\'s <b>written permission</b> first · weaknesses reported'),
                 ('<b>Non-ethical</b>', 'black hat, cracker · no permission · to steal, damage, show off'),
                 ('<b>Eavesdropping</b>', 'listening in <b>while</b> data travels (open Wi-Fi) · defence: '
                  '<b>encryption</b>'),
                 ('<b>Sniffing</b>', 'eavesdropping on a network · <b>PC intrusion</b>: breaking into a personal '
                  'computer'),
                 ('<b>Denial of service</b>', 'a flood of requests: real users cannot reach the site')]),
    ]),
    ('Malware (19.2)', [
        ('tab', [('Virus', '<b>spreads</b>: needs a host file; opened, it infects others'),
                 ('Worm', '<b>crawls</b>: over the network by itself'),
                 ('Trojan', '<b>hides</b>: looks useful; installed by the user'),
                 ('Adware', '<b>shouts</b>: unwanted ads; bundled with free programs'),
                 ('Spyware', '<b>watches</b>: sends your activity away; keylogger')]),
        ('t', '<b>Antivirus</b>: finds malware by its signatures; <b>update</b> it. <b>Firewall</b>: checks traffic '
              'in and out; a program or a device (often in the router).'),
    ]),
    ('Phishing, identity theft, ransomware (19.3)', [
        ('t', '<b>Phishing</b>: a message pretending to be from a sender you trust + a link or a request for a '
              'password, PIN or OTP. SMS: smishing; calls: vishing; a false sender: <b>spoofing</b>. '
              '<b>Hurry + link + OTP = fraud.</b> Go to the app yourself.'),
        ('t', '<b>Identity theft</b>: your details used to pretend to be you (financial, criminal, medical). '
              '<b>Ransomware</b>: locks files for money; cure: a backup <b>kept disconnected</b>.'),
    ]),
    ('Trolls and bullying (19.4)', [
        ('tab', [('<b>Troll</b>', 'provokes anyone, for attention · do not reply'),
                 ('<b>Bully</b>', 'one target, again and again · evidence, block, report, tell an adult'),
                 ('<b>Bystander</b>', 'do not join in · save evidence · support · tell an adult')]),
        ('t', 'A troll wants an <b>audience</b>; a bully wants a <b>target</b>. Threats or private photos: police.'),
    ]),
    ('Cyber safety (19.5)', [
        ('t', 'Three parts: <b>safely browsing the web</b>, <b>identity protection</b>, <b>confidentiality</b>.'),
        ('tab', [('https lock', 'the line is private, not the site genuine (some browsers show a settings icon instead); certificate warning: <b>stop</b>'),
                 ('Private browsing', 'hides you from the next user of the device only'),
                 ('Proxy', 'hides your IP from the website, not from the proxy'),
                 ('VPN', 'also scrambles traffic to its server'),
                 ('Password', 'long: three unrelated words, then your own swaps'),
                 ('2FA', 'two <b>different</b> kinds: know, have, are')]),
    ]),
    ('The IT Act and reporting (19.6)', [
        ('t', '<b>Information Technology Act, 2000</b>, amended in 2008: legal recognition of <b>electronic '
              'records</b> and <b>digital signatures</b>; offences such as access without permission, using another\'s '
              'password, cheating by pretending, sharing private images, cyber terrorism; <b>compensation</b> for '
              'damage. Certificates from a licensed <b>Certifying Authority</b>.'),
        ('t', '<b>Stop, screenshot, 1930, portal, passwords.</b> Money lost: call <b>1930</b> and the bank at once; '
              'report on <b>cybercrime.gov.in</b> or at a police station or cyber cell.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 19 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 19 · Cyber Crime, Cyber Safety, Malware and the IT Act · Cheat sheet</h1>'
         '<p class="sub">Computer Science with Python, CBSE Class XI. No company or brand named; helpline and portal '
         'checked on 7 December 2026.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch19-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch19-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch19-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch19-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    t = ('# Revise: Chapter 19 cheat sheet\n\n*Chapter 19 · Revise. The whole chapter on one A4 page, to print and keep.*'
         '\n\n[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch19-cheat-sheet.pdf){ .md-button '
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
for w in ['target or the tool', 'written permission', 'malicious software', 'built into the home router',
          'pretends to come from a sender you trust', 'spoofing', 'kept disconnected', 'safely browsing the web',
          'two different kinds', 'Information Technology Act, 2000', 'cyber cell', 'cybercrime.gov.in',
          'hurry + link + OTP = fraud', 'Stop, screenshot, 1930, portal, passwords', 'a troll wants an **audience**',
          '**sniffing**', '**PC intrusion**', 'denial-of-service', 'Certifying Authority', 'compensation',
          'security certificate could not be verified']:
    ok(w.lower() in CH.lower(), f'not in the printed chapter: {w}')

if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page')
