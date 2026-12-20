"""Chapter 14 cheat sheet (4 Dec 2026; online plan ch14-online-plan-v4-1.md, O22): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 to 13. Every code example is
RUN here and its real output printed beside it; every error is Python's own message.
Writes:  book/assets/cheatsheets/ch14-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/014-ch14-tuples/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  py -3.12 tools/ch14_cheatsheet.py"""
import html
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '014-ch14-tuples'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV


def err_of(src):
    """The last line of Python's error for a program (run by ch14_common)."""
    from ch14_common import last_line, run_file
    return last_line(run_file(src + '\n', ())[1])


def values(setup, exprs):
    """Rows of a two-column table: each expression and its value (or Python's error), run by ch14_common."""
    import html
    from ch14_common import evals
    rows = []
    for e, r in zip(exprs, evals(setup, exprs)):
        rows.append((f'<code>{html.escape(e)}</code>', f'<code>{html.escape(r[1])}</code>'))
    return rows


BOXES = [
    ('Tuples (14.1) and making them (14.2)', [
        ('t', 'A <b>tuple</b> = items in round brackets, any types, <b>never changed</b>: <code>("Cap", 499, True)</code>. '
              'The <b>comma</b> makes it: <code>t = 1, 2</code> is a tuple; <code>(7)</code> is an int.'),
        ('tab', values('', ['(7,)', 'type((7))', '()', 'tuple("SML")', 'tuple([1, 2])', 'tuple(range(3))'])),
    ]),
    ('Positions, slices, operations (14.3)', [
        ('t', 'With <code>s = (12, 7, 15, 9)</code>:'),
        ('tab', values('s = (12, 7, 15, 9)', ['s[0]', 's[-1]', 's[1:3]', 's[::-1]', 's[2:9]', 's + (1,)', 's[:2] * 2',
                                                '15 in s'])),
        ('t', 'A slice is a <b>new tuple</b>, never an error. <code>s + 1</code>: <code>TypeError</code>; write '
              '<code>s + (1,)</code>.'),
    ]),
    ('Cannot change (14.4)', [
        ('t', 'After <code>t = (10, 20)</code>, <code>t[0] = 5</code> stops with <code>'
              + html.escape(err_of('t = (10, 20)\nt[0] = 5')) + '</code>.'),
        ('t', 'No <code>append()</code>, no <code>del t[i]</code>. A "change" makes a <b>new</b> tuple: '
              '<code>t = (5,) + t[1:]</code>, or <code>list()</code> → change → <code>tuple()</code>. A list <b>inside</b> '
              'a tuple can change.'),
    ]),
    ('Functions and methods (14.5)', [
        ('t', 'With <code>m = (4, 9, 4, 1)</code>:'),
        ('tab', values('m = (4, 9, 4, 1)', ['len(m)', 'max(m)', 'sum(m)', 'm.count(4)', 'm.index(4)', 'sorted(m)',
                                              'tuple(sorted(m))'])),
        ('t', 'Only <b>two methods</b>: <code>count()</code>, <code>index()</code> (<code>ValueError</code> if absent). '
              '<code>sorted()</code> gives a <b>list</b>.'),
    ]),
    ('Tuple assignment (14.6)', [
        ('t', 'After <code>p = 28.6, 77.2</code>, <code>lat, lon = p</code>, <code>a, b = 3, 8</code>, <code>a, b = b, a</code> '
              'and <code>q, r = divmod(29, 6)</code>:'),
        ('tab', values('p = 28.6, 77.2\nlat, lon = p\na, b = 3, 8\na, b = b, a\nq, r = divmod(29, 6)', ['p', 'lon', 'a, b', 'q, r'])),
        ('t', '<b>Packing</b>, <b>unpacking</b>, the <b>swap</b>. Names ≠ items: <code>ValueError</code> (too many / '
              'not enough values to unpack).'),
        ('t', 'Brackets on the left change nothing; the right side is worked out <b>first</b>: after <code>a = 5</code>, '
              '<code>(x, y) = (a + 1, a * 2)</code> gives <code>x, y</code> = <code>'
              + html.escape(values('a = 5\n(x, y) = (a + 1, a * 2)', ['(x, y)'])[0][1][6:-7]) + '</code>.'),
    ]),
    ('Nested tuples (14.7) and partition() (14.8)', [
        ('t', 'With <code>T = (("Riya", 78), ("Aman", 85))</code>:'),
        ('tab', values('T = (("Riya", 78), ("Aman", 85))', ['T[1]', 'T[1][0]', 'len(T)', '"u@v".partition("@")',
                                                              '"uv".partition("@")[0]',
                                                              '"Noida, UP".partition(",")'])),
        ('t', '<code>for name, m in T:</code> unpacks each record. <code>partition()</code>: always <b>3 strings</b>, '
              'cut at the first separator.'),
    ]),
    ('List or tuple? (14.10)', [
        ('tab', [('List', 'changes: a cart, a playlist, readings to add'),
                 ('Tuple', 'fixed: a date, a point, a placed order, days of the week'),
                 ('Tuple only', 'a dictionary key (Ch 15); a little less memory, made faster')]),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 14 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 5; }} .code pre.out {{ flex: 2; }}</style></head><body>'
         '<h1>Chapter 14 · Tuples · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch14-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch14-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch14-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch14-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    def md(x):
        """C11.md, and the quotes html.escape wrote turned back (Chapter 13's page shows &#x27;)."""
        return C11.md(x).replace('&#x27;', "'").replace('&quot;', '"').replace('&amp;', '&')

    t = ('# Revise: Chapter 14 cheat sheet\n\n*Chapter 14 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch14-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
    for title, parts in BOXES:
        t += f'## {title}\n\n'
        for kind, p in parts:
            if kind == 't':
                t += md(p) + '\n\n'
            elif kind == 'c':
                src, o = p
                said = '*Python says:*' if 'Error' in o else '*Output:*'
                t += f'```python\n{src}\n```\n\n{said}\n\n```text\n{o.rstrip()}\n```\n\n'
            elif kind == 'tab':
                t += '| | |\n|---|---|\n' + ''.join(f'| {md(a)} | {md(b)} |\n' for a, b in p) + '\n'
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page; {C6.checks} checks (Python {PYV})')
