"""Chapter 9 cheat sheet (2 Dec 2026; online plan ch09-online-plan-v7-1.md, O15; 19 Dec 2026: simple statement, else if, int() of a decimal from v9, plan v9-1 O-F): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers). Every code example is RUN here and its real
output printed beside it; every error is Python's own message.
Writes:  book/assets/cheatsheets/ch09-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/009-ch09-conditional-statements/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch09_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '009-ch09-conditional-statements'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV

BOXES = [
    ('Flow of control (9.1)', [
        ('tab', [('Sequential', 'top to bottom, each line once'), ('Conditional', '<code>if</code>: a condition chooses (selection)'),
                 ('Iterative', '<code>while</code>, <code>for</code>: a loop (Chapter 10)')]),
        ('t', '<b>Simple statement</b>: one line (<code>total = 2 * p</code>, <code>print(total)</code>). '
              '<b>Compound statement</b>: a header ending in a <b>colon</b> + its block.'),
    ]),
    ('Blocks (9.2)', [
        ('t', 'A <b>block</b> (suite, body): the lines under a header, <b>4 spaces</b> in; it ends at the first line back at '
              'the header\'s level. No brackets: indentation <b>is</b> the rule. Checked before line 1 runs.'),
        ('c', ex('b = 1200\nif b > 999:\n    pass  # later\nprint("Bill:", b)')),
        ('err', [er('if 1:\nprint(1)'), er('x = 1\n    print(x)')]),
        ('t', 'Tabs and spaces mixed in one block: <b>TabError</b>. Use 4 spaces everywhere.'),
    ]),
    ('if (9.3)', [
        ('c', ex('n = -7\nif n < 0:\n    n = -n\nprint(n)')),
        ('t', 'The block runs only when the condition is true; the next line at the header\'s level always runs.'),
    ]),
    ('if–else (9.4)', [
        ('c', ex('n = 7\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")')),
        ('t', '<b>Exactly one</b> block runs. <code>else</code> has <b>no condition</b>. <code>if member:</code>, not '
              '<code>if member == True:</code>.'),
    ]),
    ('if–elif–else (9.5)', [
        ('c', ex('per = 80\nif per >= 90:\n    print("A")\nelif per >= 75:\n    print("B")\nelif per >= 60:\n    print("C")\nelse:\n    print("D")')),
        ('t', 'Only the <b>first true</b> condition\'s block runs; the rest are not asked. <b>Narrowest condition first</b>. '
              'Many <code>elif</code>s, at most one <code>else</code>, last. Two <code>if</code>s: both can run. '
              '<code>else if</code> on one line: SyntaxError; write <code>elif</code>.'),
    ]),
    ('Nested if (9.6)', [
        ('c', ex('a, b = 5, -1\nif a > 0:\n    if b > 0:\n        print(1)\n    else:\n        print(2)')),
        ('t', 'An <code>else</code> belongs to the <code>if</code> it <b>lines up with</b>. Flat form: '
              '<code>if a &gt; 0 and b &gt; 0:</code> … <code>elif a &gt; 0:</code>'),
    ]),
    ('Conditions (9.7)', [
        ('tab', [('<code>0</code>, <code>None</code>, <code>""</code>, <code>[]</code>', 'count as <b>False</b>'),
                 ('<code>-5</code>, <code>" "</code>, <code>"0"</code>', 'count as <b>True</b>')]),
        ('c', ex('x = 7\nprint(x == 1 or 2)\nprint(x in (1, 2))\nprint(0 < x < 9)')),
        ('t', '<code>x == 1 or 2</code> is <b>always true</b>: write <code>x == 1 or x == 2</code>. '
              '<code>if x = 5:</code> is a SyntaxError. De Morgan: <code>not (a or b)</code> = <code>not a and not b</code>.'),
    ]),
    ('Programs (9.8)', [
        ('tab', [('Largest of 3', '<code>big = a</code>, then <code>if b &gt; big</code>, <code>if c &gt; big</code>'),
                 ('Divisible', 'test <code>d == 0</code> <b>first</b>, then <code>n % d == 0</code>'),
                 ('Leap year', '<code>y % 400</code>, then <code>% 100</code>, then <code>% 4</code>'),
                 ('Sort 3', 'swap if <code>a &gt; b</code>; <code>b &gt; c</code>; <code>a &gt; b</code> again'),
                 ('Menu', 'one chain on the choice; <code>else</code>: "Not a choice"'),
                 ('Typed decimals', '<code>float(input())</code>: <code>int("4.5")</code> is a ValueError')]),
        ('t', '<b>Five habits</b>: an <code>else</code> for the unexpected; nest ≤ 2 deep; name long conditions; decide a '
              'value, print once; test every branch and boundary.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 9 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 4; }} .code pre.out {{ flex: 2; }}</style></head><body>'
         '<h1>Chapter 9 · Conditional Statements · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch09-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch09-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch09-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch09-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(l.split()[-1] for l in info.splitlines() if l.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def md(s):
    return (s.replace('<b>', '**').replace('</b>', '**').replace('<code>', '`').replace('</code>', '`')
            .replace('&gt;', '>').replace('&lt;', '<'))


def build_page():
    t = ('# Revise: Chapter 9 cheat sheet\n\n*Chapter 9 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch09-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
    for title, parts in BOXES:
        t += f'## {title}\n\n'
        for kind, p in parts:
            if kind == 't':
                t += md(p) + '\n\n'
            elif kind == 'c':
                src, o = p
                t += f'```python\n{src}\n```\n\n*Output:*\n\n```text\n{o.rstrip()}\n```\n\n'
            elif kind == 'tab':
                t += '| | |\n|---|---|\n' + ''.join(f'| {md(a)} | {md(b)} |\n' for a, b in p) + '\n'
            elif kind == 'err':
                t += '| Program | Python says |\n|---|---|\n' + ''.join(
                    f'| `{s.replace(chr(10), " ⏎ ").replace(chr(9), "→")}` | `{e}` |\n' for s, e in p) + '\n'
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page; {C6.checks} checks (Python {PYV})')
