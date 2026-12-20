"""Chapter 10 cheat sheet (3 Dec 2026; online plan ch10-online-plan-v4-1.md, O16): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapter 9's. Every code example is RUN
here and its real output printed beside it; every error is Python's own message.
Writes:  book/assets/cheatsheets/ch10-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/010-ch10-loops/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch10_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '010-ch10-loops'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV

BOXES = [
    ('Why loops (10.1)', [
        ('tab', [('<code>while</code>', '<b>conditional</b> loop: as long as a condition is true'),
                 ('<code>for</code>', '<b>counting</b> loop: the values of a range, string, list')]),
        ('t', 'One run of the body = one <b>iteration</b>.'),
    ]),
    ('while (10.2)', [
        ('c', ex('n = 1\nwhile n <= 3:\n    print(n * n)\n    n = n + 1')),
        ('t', 'Four parts: <b>initialise, test, body, update</b>. The test comes first (<b>entry-controlled</b>): it may run '
              '<b>0 times</b>.'),
    ]),
    ('Counting and adding up (10.3)', [
        ('tab', [('Counter', '<code>c = 0</code> … <code>c = c + 1</code>'), ('Sum', 'starts at <b>0</b>'),
                 ('Product', 'starts at <b>1</b>; factorial: test <code>n &lt; 0</code> first, 0! = 1'), ('Largest so far', 'starts at the <b>first</b> value')]),
        ('t', '<b>Infinite loop</b>: the update is missing or wrong; Ctrl+C stops it. Never test a float with '
              '<code>!=</code>: use <code>&lt;</code>.'),
    ]),
    ('range() (10.4)', [
        ('tab', [(f'<code>{r}</code>', ', '.join(map(str, eval(r))) or '(empty)') for r in
                 ['range(5)', 'range(2, 9, 3)', 'range(10, 0, -4)', 'range(-1, -7, -2)', 'range(5, 1)']]),
        ('t', '<code>range(start, stop, step)</code>: start 0, step 1 if not given; the <b>stop is left out</b>. For 1 to n: '
              '<code>range(1, n + 1)</code>. Negative step: start above stop. Whole numbers only; step 0 is a ValueError.'),
    ]),
    ('for (10.5)', [
        ('c', ex('for ch in "SALE":\n    print(ch)\nfor i in range(3):\n    pass\nprint(i)')),
        ('t', '<b>Iterable</b>: range, string, list. The loop variable keeps its <b>last value</b>; changing it in the body '
              'does not change the next one.'),
    ]),
    ('for or while? (10.6)', [
        ('t', '<code>for i in range(a, b, c)</code> = <code>i = a</code>; <code>while i &lt; b:</code> … <code>i = i + c</code>. '
              'Unknown number of iterations (until 0 is typed): <code>while</code>. After the loops, <code>for</code> leaves 4, '
              '<code>while i &lt; 5</code> leaves 5.'),
    ]),
    ('break, continue (10.7)', [
        ('c', ex('for i in range(8):\n    if i == 3:\n        continue\n    if i == 6:\n        break\n    print(i)')),
        ('t', '<code>break</code>: leave the loop. <code>continue</code>: next iteration. No do…while: '
              '<code>while True:</code> … <code>if test: break</code>. Test before the body: <b>pre-test</b>; in the middle: '
              '<b>middle-test</b>; at the end: <b>post-test</b> (runs at least once).'),
    ]),
    ('Nested loops, sep, end (10.8)', [
        ('c', ex('for r in range(2):\n    for c in "ab":\n        print(r, c)')),
        ('c', ex('print(4, 5, sep="")\nprint("a", end="")\nprint("b")')),
        ('t', 'The inner loop runs fully for <b>every</b> outer iteration. <code>break</code> leaves only its own loop.'),
    ]),
    ('Programs (10.9)', [
        ('tab', [('Digits', '<code>d = n % 10</code>; <code>n = n // 10</code> while <code>n &gt; 0</code>'),
                 ('Reverse', '<code>rev = rev * 10 + d</code>'), ('Prime', 'try d while <code>d * d &lt;= n</code>; break at a divisor'),
                 ('Fibonacci', '<code>a, b = b, a + b</code>'), ('Test with', '0, 1 and a normal value')]),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 10 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 5; }} .code pre.out {{ flex: 2; }}</style></head><body>'
         '<h1>Chapter 10 · Loops · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch10-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch10-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch10-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch10-cheat-sheet.html').as_uri()],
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
    t = ('# Revise: Chapter 10 cheat sheet\n\n*Chapter 10 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch10-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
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
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page; {C6.checks} checks (Python {PYV})')
