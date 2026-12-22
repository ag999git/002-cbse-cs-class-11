"""Chapter 18 cheat sheet (7 Dec 2026; online plan ch18-online-plan-v4-1.md, O17): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapter 17. The boxes hold definitions,
tables and rules taken from the printed chapter's words (the key words are checked against it).
Writes:  book/assets/cheatsheets/ch18-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-3/018-ch18-intellectual-property-and-open-source/revise-cheat-sheet.md
Run from the repository root:  python tools/ch18_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402
from ch18_common import D, chapter_md, ok, page_check  # noqa: E402

CS = C6.CS
BOXES = [
    ('Data and intellectual property (18.1)', [
        ('t', '<b>Data protection</b> = keeping data, above all personal data, safe from misuse. <b>Sensitive data</b>: '
              'biometric, health, financial, identity documents, private photos. <b>Two ways</b> to protect it online: '
              'strong passwords, two-factor <b>authentication</b>, <b>encryption</b>, a backup (Chapter 19).'),
        ('t', '<b>Intellectual property</b> = a creation of the mind. <b>IPR</b> = the rights the law gives its owner, '
              'for a time: the creator is rewarded; the work reaches everyone.'),
    ]),
    ('Copyright, patent, trademark (18.2–18.3)', [
        ('tab', [('<b>Copyright</b>', 'original works, code too · <b>automatic</b> · for a work published in the '
                  'author\'s lifetime, until 60 years after the year of death · ©'),
                 ('<b>Patent</b>', 'inventions · <b>apply</b>; published · <b>20 years</b> from filing, then free for '
                  'all · a program as such cannot be patented'),
                 ('<b>Trademark</b>', 'names, logos, slogans · <b>registered</b> · <b>10 years</b>, renewable · ™ '
                  'claimed, ® registered')]),
        ('t', 'Copyright protects the <b>expression</b>, not the idea. Owner alone may copy, adapt, distribute, show; '
              'others need a <b>licence</b>.'),
    ]),
    ('Violations (18.4)', [
        ('tab', [('<b>Plagiarism</b>', 'another\'s work or idea as your own (even free work: credit it)'),
                 ('<b>Copyright infringement</b>', 'use without permission, <b>even with credit</b>'),
                 ('<b>Trademark infringement</b>', 'another\'s mark, or a confusingly similar one'),
                 ('<b>Software piracy</b>', 'copying or using software without a licence')]),
        ('t', '<b>Credit</b> avoids plagiarism; only <b>permission</b> avoids infringement. Cite: author or site, '
              'title, address, date seen; quotation marks for copied words. <b>May I use it?</b> Made it yourself? '
              'Public domain or CC0? A CC licence that allows your use? All No: ask, buy a licence, or leave it.'),
    ]),
    ('Kinds of software (18.5)', [
        ('tab', [('Proprietary', 'code closed; used under the maker\'s licence'),
                 ('Freeware', 'free of cost; code closed (a free cake, no recipe)'),
                 ('Shareware', 'try free, then pay; code closed'),
                 ('Free software', 'four freedoms: run, study and change, share, share changes'),
                 ('Open source (FOSS)', 'code open; anyone may use, change, share: Python, Linux, LibreOffice')]),
        ('t', 'The program is the <b>cake</b>, its source code the <b>recipe</b>. "Free" and "open" are two '
              'questions: what does it cost? do I get the recipe, and may I change it?'),
    ]),
    ('Licences (18.6)', [
        ('tab', [('<b>Creative Commons</b>', 'creative works · BY credit, SA share alike, NC non-commercial, ND no '
                  'changes · six licences, CC BY (most open) to CC BY-NC-ND · CC0 = public domain'),
                 ('<b>GNU GPL</b>', 'software · <b>copyleft</b>: a shared changed version stays under the GPL, with '
                  'source code · may be sold'),
                 ('<b>Apache</b>', 'software · <b>permissive</b>: changed versions may be closed; keep the licence and '
                  'notices, mark changes; a patent licence too')]),
        ('t', 'GNU = GNU\'s Not Unix. IPR, GPL, OSS, FOSS, FLOSS, CC: know the full forms.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 18 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 18 · Intellectual Property and Open Source · Cheat sheet</h1>'
         '<p class="sub">Computer Science with Python, CBSE Class XI. Indian terms from the Acts; no company or brand named.</p>'
         '<div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch18-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch18-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch18-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch18-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    t = ('# Revise: Chapter 18 cheat sheet\n\n*Chapter 18 · Revise. The whole chapter on one A4 page, to print and keep.*'
         '\n\n[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch18-cheat-sheet.pdf){ .md-button '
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
for w in ['sensitive data', 'automatic', 'twenty years from the date of filing', 'renewed', 'confusingly similar',
          'Giving credit does not make it legal', 'free cake without its recipe', 'copyleft', 'permissive licence',
          'CC BY (the most open)', 'GNU\'s Not Unix', 'Python itself is open source']:
    ok(w in CH, f'not in the printed chapter: {w}')

if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page')
