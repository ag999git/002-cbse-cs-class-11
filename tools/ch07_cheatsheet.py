"""Chapter 7 cheat sheet (QR 0714; online plan ch07-online-plan-v9-1.md, O6): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers are used here).
Every code example is RUN here and its real output printed beside it.
Writes:  book/assets/cheatsheets/ch07-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/007-ch07-data-types-input-output/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch07_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV

BOXES = [
    ('Functions (7.1)', [
        ('t', 'A <b>call</b>: name + brackets + <b>arguments</b>; the <b>return value</b> takes the place of the call. '
              'Three kinds: built-in (always ready), in modules (Ch 16), your own with <code>def</code> (Class XII).'),
        ('c', ex('print(type(7.65), abs(-7.5), round(7.65), round(2.5))')),
        ('t', 'Exact halves go to the <b>even</b> neighbour: <code>round(2.5)</code> is 2.'),
    ]),
    ('The types (7.2–7.5)', [
        ('tab', [('<code>int</code>', '<code>45</code> <code>-7</code> <code>1_000</code>: whole, any size'),
                 ('<code>float</code>', '<code>48250.75</code> <code>7.0</code> <code>1e3</code>: a point or an e'),
                 ('<code>complex</code>', '<code>3 + 4j</code>: two parts'),
                 ('<code>bool</code>', '<code>True</code> <code>False</code> (capitals; a kind of int)'),
                 ('<code>NoneType</code>', '<code>None</code>: no value exists'),
                 ('<code>str</code>', '<code>"Alice"</code> <code>""</code>: text, a sequence'),
                 ('<code>list</code>', '<code>["Alice", 45]</code>: a sequence, mutable'),
                 ('<code>tuple</code>', '<code>(28.61, 77.21)</code>: a sequence, immutable'),
                 ('<code>dict</code>', '<code>{"sales": 45}</code>: a mapping, by key, mutable')]),
        ('t', 'The look does not decide the type: <code>"42"</code> is a str, <code>42</code> an int.'),
    ]),
    ('Numbers (7.3)', [
        ('c', ex('print(0.1 + 0.2, round(0.1 + 0.2, 2))')),
        ('c', ex('print(10 / 5, type(10 / 5))')),
        ('t', 'A float keeps about 15–17 significant digits in binary: usually an approximation. An int never overflows. '
              'Keep money in paise.'),
    ]),
    ('None is not 0 (7.4)', [
        ('tab', [('<code>None</code>', 'no value exists (NoneType)'), ('<code>0</code>', 'a real number'),
                 ('<code>""</code>', 'a real, empty string'), ('<code>False</code>', 'a real answer: no')]),
        ('t', 'Which type? Ask in order: text? yes or no? a point? a whole number?'),
    ]),
    ('Collections (7.5)', [
        ('c', ex('row = ["Alice", 45, 48250.75, True]\nprint(row[0], row[1], len(row))')),
        ('c', ex('d = {"name": "Alice", "sales": 45}\nprint(d["sales"])')),
        ('t', 'Positions start at <b>0</b>. A dictionary has keys, not positions: <code>d[0]</code> is a KeyError.'),
    ]),
    ('Mutable or immutable (7.6)', [
        ('c', ex('L = [45, 52]\ni = id(L)\nL[0] = 50\nprint(L, id(L) == i)')),
        ('c', ex('x = 45\ni = id(x)\nx = 50\nprint(x, id(x) == i)')),
        ('t', 'Mutable: <b>list, dict</b>. Immutable: int, float, complex, bool, <b>str, tuple</b>. '
              '<code>name[0] = "a"</code> is a TypeError. Two names, one list: after <code>b = a</code>, a change through '
              '<code>b</code> shows through <code>a</code>; a new value for <code>b</code> moves only <code>b</code>.'),
    ]),
    ('print() and input() (7.7, 7.8)', [
        ('c', ex('result = print("Hi")\nprint(result)')),
        ('t', '<code>print()</code>: a space between values, a new line at the end; returns <code>None</code>. '
              '<code>input(prompt)</code>: shows the prompt, waits for Enter, returns a <b>str</b>, always. '
              '<code>raw_input()</code> was Python 2; in Python 3 it is a NameError.'),
    ]),
    ('Conversion (7.9)', [
        ('c', ex('print(int(7.9), int("16"), float("12.5"), str(2.5))')),
        ('c', ex('print(bool("0"), bool(""), bool([]), bool(None))')),
        ('err', [er('int("12.5")'), er('int(None)'), er('"Total: " + 50')]),
        ('t', '<code>int()</code> cuts off (it can lose information). Read numbers: <code>int(input("Age: "))</code>, '
              'worked from the inside out. Implicit conversion (coercion): <code>3 + 2.5</code> → 5.5.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 7 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 7 · Data Types, Input and Output · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch07-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch07-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch07-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch07-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(l.split()[-1] for l in info.splitlines() if l.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    t = ('# Revise: Chapter 7 cheat sheet\n\n*Chapter 7 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch07-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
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
