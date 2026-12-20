"""Chapter 13 cheat sheet (4 Dec 2026; online plan ch13-online-plan-v4-1.md, O22): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 to 12. Every code example is
RUN here and its real output printed beside it; every error is Python's own message.
Writes:  book/assets/cheatsheets/ch13-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/013-ch13-lists/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch13_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '013-ch13-lists'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV


def values(setup, exprs):
    """Rows of a two-column table: each expression and its value, as Python's shell shows it (run by ch13_common)."""
    import html
    from ch13_common import evals
    rows = []
    for e, r in zip(exprs, evals(setup, exprs)):
        C6.ok(r[0] == 'value', (e, r))
        rows.append((f'<code>{html.escape(e)}</code>', f'<code>{html.escape(r[1])}</code>'))
    return rows


BOXES = [
    ('Lists (13.1)', [
        ('t', 'A <b>list</b> = items in square brackets, any types: <code>["Cap", 499, True]</code>. <code>[]</code> '
              'is the <b>empty list</b> (counts as <code>False</code>). <code>len()</code> counts the items; a list inside '
              'counts as one.'),
        ('tab', values('', ['len(["Cap", [1, 2], 499])', 'list("SML")', 'list(range(3))', 'bool([])'])),
    ]),
    ('Positions and slices (13.2)', [
        ('t', 'With <code>s = [12, 7, 15, 9, 4]</code>:'),
        ('tab', values('s = [12, 7, 15, 9, 4]', ['s[0]', 's[-1]', 's[1:3]', 's[:2]', 's[::2]', 's[::-1]', 's[3:99]'])),
        ('t', 'Positions 0 to len − 1, −1 to −len; others: <code>IndexError</code>. A slice is a <b>new list</b>, stop '
              'left out, never an error.'),
    ]),
    ('Mutable (13.3)', [
        ('c', ex('L = [10, 20, 30]\nL[0] = 5\ndel L[1]\nprint(L)')),
        ('t', 'After <code>del</code>, later items move one place left.'),
    ]),
    ('Two names and copies (13.4)', [
        ('t', 'After <code>a = [1, 2]</code>, <code>b = a</code>, <code>c = a[:]</code>, <code>b.append(3)</code>:'),
        ('tab', values('a = [1, 2]\nb = a\nc = a[:]\nb.append(3)', ['a', 'c', 'a is b', 'a == c', 'a is c'])),
        ('t', '<code>b = a</code>: one list, two names (<b>alias</b>). Copies: <code>a[:]</code>, <code>list(a)</code>, '
              '<code>a.copy()</code>. <code>a += [x]</code> changes the list; <code>a = a + [x]</code> makes a new one.'),
    ]),
    ('Operations (13.5)', [
        ('tab', values('', ['[1, 2] + [3]', '[0] * 3', '"Cap" in ["Cap"]', '"Ca" in ["Cap"]'])),
        ('t', '<code>L + 5</code>: <code>TypeError</code>; write <code>L + [5]</code>.'),
    ]),
    ('Traversing (13.6)', [
        ('tab', [('<code>for x in L:</code>', 'each item'),
                 ('<code>for i in range(len(L)):</code>', 'each position: to change <code>L[i]</code>'),
                 ('<code>range(len(L) - 1, -1, -1)</code>', 'positions backward')]),
        ('t', 'Never remove from the list you loop over: loop over <code>L[:]</code> or build a new list (start empty, '
              'loop, append).'),
    ]),
    ('Functions and methods (13.7)', [
        ('tab', [('Functions (never change)', '<code>len()</code> <code>list()</code> <code>max()</code> <code>min()</code> '
                                             '<code>sum()</code> <code>sorted()</code>'),
                 ('Add (give <code>None</code>)', '<code>append(x)</code> <code>extend(L)</code> <code>insert(i, x)</code>'),
                 ('Remove', '<code>remove(x)</code> (value) <code>pop(i)</code> (gives the item) <code>clear()</code> '
                            '<code>del L[i]</code>'),
                 ('Order (give <code>None</code>)', '<code>sort()</code> <code>sort(reverse=True)</code> <code>reverse()</code>'),
                 ('Tell', '<code>count(x)</code> <code>index(x)</code> (ValueError if absent)')]),
        ('t', 'With <code>m = [4, 9, 4, 1]</code>:'),
        ('tab', values('m = [4, 9, 4, 1]', ['m.count(4)', 'm.index(4)', 'sorted(m)', 'max(m) + min(m)', 'm.pop()'])),
        ('tab', [('<code>L.pop(i)</code>', 'by position; gives back the item'),
                 ('<code>L.remove(x)</code>', 'by value (the first); gives back <code>None</code>'),
                 ('<code>del L[i]</code>', 'a statement: by position or slice; gives nothing')]),
        ('t', '<code>L.sort()</code> changes <code>L</code> and gives <code>None</code>; <code>sorted(L)</code> gives a '
              'new list and leaves <code>L</code> as it was. So <code>s = s.sort()</code> makes <code>s</code> '
              '<code>None</code>: write <code>s.sort()</code> alone.'),
    ]),
    ('Nested lists (13.8) and split/join (13.9)', [
        ('t', 'With <code>T = [["Riya", 78], ["Aman", 85]]</code>:'),
        ('tab', values('T = [["Riya", 78], ["Aman", 85]]', ['T[1]', 'T[1][0]', '"S-M-L".split("-")', '"+".join(["a", "b"])'])),
        ('t', 'Read numbers: <code>for w in input().split(): nums.append(int(w))</code>. <code>join()</code> needs strings.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 13 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 5; }} .code pre.out {{ flex: 2; }}</style></head><body>'
         '<h1>Chapter 13 · Lists · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch13-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch13-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch13-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch13-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    md = C11.md
    t = ('# Revise: Chapter 13 cheat sheet\n\n*Chapter 13 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch13-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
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
