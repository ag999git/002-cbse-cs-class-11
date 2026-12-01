"""Chapter 8 cheat sheet (1 Dec 2026; online plan ch08-online-plan-v4-1.md, O12; made from tools/ch07_cheatsheet.py): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers are used here).
Every code example is RUN here and its real output printed beside it.
Writes:  book/assets/cheatsheets/ch08-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/008-ch08-operators-and-expressions/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch08_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
from ch08_cheat_boxes import BOXES8  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV

BOXES = BOXES8


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 8 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 8 · Operators and Expressions · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch08-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch08-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch08-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch08-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(l.split()[-1] for l in info.splitlines() if l.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    t = ('# Revise: Chapter 8 cheat sheet\n\n*Chapter 8 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch08-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
    for title, parts in BOXES:
        t += f'## {title}\n\n'
        for kind, p in parts:
            if kind == 't':
                txt = p.replace('<b>', '**').replace('</b>', '**').replace('<code>', '`').replace('</code>', '`')
                t += txt.replace('&gt;', '>').replace('&lt;', '<') + '\n\n'
            elif kind == 'c':
                src, o = p
                t += f'```python\n{src}\n```\n\n*Output:* `{o}`\n\n'
            elif kind == 'tab':
                t += '| | |\n|---|---|\n' + ''.join(
                    f'| {a.replace("<code>", "`").replace("</code>", "`")} | {b.replace("<code>", "`").replace("</code>", "`").replace("<b>", "**").replace("</b>", "**")} |\n'
                    for a, b in p) + '\n'
            elif kind == 'err':
                t += '| Program | Python says |\n|---|---|\n' + ''.join(f'| `{s}` | `{e}` |\n' for s, e in p) + '\n'
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page; {C6.checks} checks (Python {PYV})')
