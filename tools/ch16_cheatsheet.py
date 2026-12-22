"""Chapter 16 cheat sheet (6 Dec 2026; online plan ch16-online-plan-v8-1.md, O22): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 to 15. Every value is made
by running Python; every error is Python's own message; random calls are described by their ranges (found by
ch16_outputs), never by one run.
Writes:  book/assets/cheatsheets/ch16-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/016-ch16-python-modules/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch16_cheatsheet.py"""
import html
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402
import ch16_outputs as O  # noqa: E402
from ch16_common import D, evals, message_of  # noqa: E402

CS = C6.CS
PYV = C6.PYV


def err(src):
    return html.escape(message_of(src))


def values(setup, exprs):
    rows = []
    for e, r in zip(exprs, evals(setup, exprs)):
        C6.ok(r[0] == 'value', (e, r))
        rows.append((f'<code>{html.escape(e)}</code>', f'<code>{html.escape(r[1])}</code>'))
    return rows


def rng(call):
    """The values a random call can give, found by the engine (every value of the call)."""
    outs = sorted(int(o) for o in O.outputs(f'import random\nprint({call})'))
    return outs


R1 = rng('random.randint(1, 6)')
R2 = rng('random.randrange(1, 6)')
R3 = rng('random.randrange(0, 20, 5)')
C6.ok(R1 == [1, 2, 3, 4, 5, 6] and R2 == [1, 2, 3, 4, 5] and R3 == [0, 5, 10, 15], (R1, R2, R3))


def seq(ns):
    return ', '.join(map(str, ns))


L = 'L = [7, 3, 9, 3, 8]'
BOXES = [
    ('Modules (16.1) and importing (16.2)', [
        ('t', 'A <b>module</b> = a file of Python code (functions, values) that a program <b>imports</b>. The syllabus: '
              '<code>math</code>, <code>random</code>, <code>statistics</code>.'),
        ('tab', [('<code>import math</code>', 'adds <code>math</code>; call <code>math.sqrt(x)</code>'),
                 ('<code>import math as m</code>', 'adds the alias <code>m</code>; call <code>m.sqrt(x)</code>'),
                 ('<code>from math import sqrt</code>', 'adds <code>sqrt</code>; call <code>sqrt(x)</code>'),
                 ('<code>from math import *</code>', 'adds every public name (not a good habit)')]),
        ('t', 'A name not imported: <code>' + err('print(math.sqrt(9))') + '</code>'),
    ]),
    ('Your own module (16.3)', [
        ('t', 'A file <code>store_info.py</code> beside the program: <code>import store_info</code>, then '
              '<code>store_info.name</code>. Python searches the program\'s <b>own folder first</b>: never name a file '
              '<code>random.py</code> or <code>math.py</code>.'),
    ]),
    ('math (16.4)', [
        ('tab', values('import math', ['math.sqrt(49)', 'math.pow(2, 5)', 'math.ceil(3.2)', 'math.floor(3.8)',
                                        'math.ceil(-3.2)', 'math.floor(-3.8)', 'math.fabs(-4)', 'round(math.pi, 4)',
                                        'round(math.e, 4)', 'round(math.sin(math.pi / 2), 1)'])),
        ('t', '<code>sqrt()</code>, <code>pow()</code>, <code>fabs()</code> give a <b>float</b>; <code>ceil()</code>, '
              '<code>floor()</code> an <b>int</b>. Angles in <b>radians</b>. <code>math.sqrt(-1)</code>: <code>'
              + err('import math\nmath.sqrt(-1)') + '</code>'),
        ('t', '<i>In NCERT:</i> ' + ', '.join('<code>%s</code> %r' % (x, eval(x, {'math': __import__('math')}))
              for x in ['math.factorial(5)', 'math.gcd(10, 2)', 'math.fmod(4, 4.9)', 'math.trunc(625.7)'])
              + '; a call inside another is <b>composition</b>.'),
    ]),
    ('random (16.5)', [
        ('tab', [('<code>random.random()</code>', 'a float, 0.0 up to (not incl.) 1.0'),
                 ('<code>random.randint(1, 6)</code>', seq(R1) + ' (both ends)'),
                 ('<code>random.randrange(1, 6)</code>', seq(R2) + ' (stop not incl.)'),
                 ('<code>random.randrange(0, 20, 5)</code>', seq(R3)),
                 ('<code>random.seed(16)</code>', 'the same numbers in every run')]),
    ]),
    ('What possible outputs? (16.6)', [
        ('t', '1. Find each random call\'s <b>smallest</b> and <b>largest</b> value. 2. Put them into the program '
              '(positions, loop limits). 3. An option is <b>possible</b> only if every part fits; one part out of range '
              'makes it <b>impossible</b>. Check loops and <code>end=</code>.'),
    ]),
    ('statistics (16.7)', [
        ('t', 'With <code>' + html.escape(L) + '</code>:'),
        ('tab', values('import statistics\n' + L, ['statistics.mean(L)', 'statistics.median(L)', 'statistics.mode(L)',
                                                   'statistics.median([4, 1, 6, 3])'])),
        ('t', '<b>Mean</b> = total ÷ count; <b>median</b> = middle of the sorted list (even count: mean of the two '
              'middle values); <b>mode</b> = most frequent (a tie: the first met). Empty list: <code>'
              + err('import statistics\nstatistics.mean([])') + '</code>'),
    ]),
    ('Common mistakes: Python\'s own messages', [
        ('t', '<br>'.join(f'<code>{a}</code> → <code>{m}</code>' for a, m in [
            ('import Math', err('import Math')),
            ('math.pi()', err('import math\nmath.pi()')),
            ('math.sqrt("16")', err('import math\nmath.sqrt("16")')),
            ('random.randint(9, 1)', err('import random\nrandom.randint(9, 1)')),
            ('import random as r; random.random()', err('import random as r\nrandom.random()').split('. Did')[0])])),
        ('t', 'Convert typed numbers first: <code>math.sqrt(float(input()))</code>.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 16 cheat sheet</title>'
         f'<style>{C6.CSS}</style></head><body>'
         '<h1>Chapter 16 · Python Modules · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every value was made by running Python {PYV}.</p>'
         '<div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch16-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch16-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch16-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch16-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    def md(x):
        return (C11.md(x).replace('&#x27;', "'").replace('&quot;', '"').replace('&lt;', '<').replace('&gt;', '>')
                .replace('&amp;', '&'))

    t = ('# Revise: Chapter 16 cheat sheet\n\n*Chapter 16 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every value on it was made by running Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch16-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
    for title, parts in BOXES:
        t += f'## {title}\n\n'
        for kind, p in parts:
            if kind == 't':
                t += md(p) + '\n\n'
            elif kind == 'tab':
                t += '| | |\n|---|---|\n' + ''.join(f'| {md(a)} | {md(b)} |\n' for a, b in p) + '\n'
    C6.ok('&#x27;' not in t and '&quot;' not in t, 'escaped quotes on the page')
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page; {C6.checks} checks (Python {PYV})')
