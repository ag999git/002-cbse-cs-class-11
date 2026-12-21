"""Chapter 15 cheat sheet (5 Dec 2026; online plan ch15-online-plan-v4-1.md, O22): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 to 14. Every value is made
by running Python; every error is Python's own message. A table row that changes the dictionary has its own setup, so a
later row never shows a changed dictionary (lesson of Chapter 13).
Writes:  book/assets/cheatsheets/ch15-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/015-ch15-dictionaries/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  py -3.12 tools/ch15_cheatsheet.py"""
import html
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '015-ch15-dictionaries'
CS = C6.CS
PYV = C6.PYV


def err_of(src):
    """The last line of Python's error for a program (run by ch15_common)."""
    from ch15_common import last_line, run_file
    return last_line(run_file(src + '\n', ())[1])


def values(setup, exprs):
    """Rows of a two-column table: each expression and its value (or Python's error), run by ch15_common."""
    from ch15_common import evals
    rows = []
    for e, r in zip(exprs, evals(setup, exprs)):
        C6.ok(r[0] == 'value', (e, r))
        rows.append((f'<code>{html.escape(e)}</code>', f'<code>{html.escape(r[1])}</code>'))
    return rows


def after(setup, stmt, show):
    """One row: a statement that changes the dictionary, and the dictionary (or value) afterwards."""
    from ch15_common import run
    out = run(f'{setup}\n{stmt}\nprint(repr({show}))').strip()
    return (f'<code>{html.escape(stmt)}</code>', f'<code>{html.escape(out)}</code>')


P = 'p = {"Cap": 499, "Belt": 799}'
S = 's = {"S": 12, "M": 30}'
BOXES = [
    ('Dictionaries (15.1) and making them (15.2)', [
        ('t', 'A <b>dictionary</b> = <b>key: value</b> pairs in curly brackets; you reach a value by its <b>key</b>, not '
              'a position. Keys are <b>unique</b> and <b>immutable</b> (str, int, float, tuple); values any type.'),
        ('stk', values('', ['{}', 'dict(a=1, b=2)', 'dict([("x", 5)])', '{1: "a", 1.0: "b"}', '{"k": 1, "k": 2}'])),
        ('t', 'A list as a key: <code>' + html.escape(err_of('d = {[1]: 0}')) + '</code>.'),
    ]),
    ('Reading (15.3)', [
        ('t', 'With <code>' + html.escape(P) + '</code>:'),
        ('tab', values(P, ['p["Cap"]', 'p.get("Hat")', 'p.get("Hat", 0)', '"Belt" in p', '499 in p', 'len(p)'])),
        ('t', '<code>p["Hat"]</code> stops with <code>' + html.escape(err_of(P + '\np["Hat"]')) + '</code>. '
              '<code>in</code> looks at <b>keys</b> only.'),
    ]),
    ('Adding, changing, removing (15.4)', [
        ('t', 'Stock by size. Each row starts again from <code>' + html.escape(S) + '</code>; under it, <code>s</code> '
              'afterwards (or <code>x</code>, the value given back):'),
        ('stk', [after(S, 's["L"] = 9', 's'), after(S, 's["S"] = 10', 's'),
                 after(S, 's.update({"M": 25, "L": 4})', 's'), after(S, 'del s["S"]', 's'),
                 after(S, 'x = s.pop("M")', 'x'), after(S, 'x = s.pop("L", None)', 'x'),
                 after(S, 'x = s.popitem()', 'x'), after(S, 's.setdefault("L", 0)', 's'),
                 after(S, 's.clear()', 's')]),
        ('t', '<code>d[k] = v</code> <b>adds</b> a new key or <b>replaces</b> the value. <code>del</code> and '
              '<code>pop(k)</code>: <code>KeyError</code> if missing.'),
    ]),
    ('Traversing (15.5)', [
        ('t', '<code>for k in d:</code> gives the <b>keys</b>, in the order added. <code>for k, v in d.items():</code> '
              'gives each pair. Views:'),
        ('stk', values(P, ['list(p.keys())', 'list(p.values())', 'list(p.items())'])),
        ('t', 'Adding or removing a key inside <code>for k in d:</code>: <code>'
              + html.escape(err_of('d = {"a": 1}\nfor k in d:\n    d["b"] = 2')) + '</code>.'),
    ]),
    ('Functions (15.6) and copying (15.7)', [
        ('t', 'With <code>m = {"Ravi": 64, "Asha": 81}</code>, functions work on the <b>keys</b>:'),
        ('stk', values('m = {"Ravi": 64, "Asha": 81}', ['max(m)', 'sorted(m)', 'tuple(m)', 'max(m.values())', 'sum(m.values())'])),
        ('t', '<code>b = a</code>: a second name, the <b>same</b> dictionary. <code>c = a.copy()</code> or '
              '<code>dict(a)</code>: a <b>new</b> dictionary (a list inside is still shared).'),
    ]),
    ('Counting and records (15.8, 15.9)', [
        ('t', 'Count: <code>counts[ch] = counts.get(ch, 0) + 1</code> in a loop. After it on <code>"noon"</code>:'),
        ('stk', [after('counts = {}', 'for ch in "noon": counts[ch] = counts.get(ch, 0) + 1', 'counts')]),
        ('t', 'A record: <code>{"name": "Asha", "marks": 81}</code>; a <b>list of records</b> for many rows.'),
    ]),
    ('Dictionary or list? (15.10)', [
        ('tab', [('List', 'reach by position; order matters; items may repeat'),
                 ('Dictionary', 'reach by a name (key); fast lookup; keys unique'),
                 ('<code>==</code>', 'dictionaries equal if the same pairs, order ignored')]),
    ]),
]


def html_box(title, parts):
    """C6.html_box, with one more kind: 'stk', a statement or expression on one line and Python's answer under it,
    indented after an arrow (a dictionary is too wide for the second column of a two-column table)."""
    out = []
    for kind, p in parts:
        if kind == 'stk':
            out.append(('raw', '<table class="stk">' + ''.join(
                f'<tr><td><b>{a}</b><br><span class="ans">→ {b}</span></td></tr>' for a, b in p) + '</table>'))
        else:
            out.append((kind, p))
    t = f'<div class="box"><h2>{html.escape(title)}</h2>'
    for kind, p in out:
        t += p if kind == 'raw' else C6.html_box('', [(kind, p)])[len('<div class="box"><h2></h2>'):-len('</div>')]
    return t + '</div>'


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 15 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 5; }} .code pre.out {{ flex: 2; }} .stk td {{ padding: 0.3mm 1mm; }} .stk .ans {{ padding-left: 3mm; }}</style></head><body>'
         '<h1>Chapter 15 · Dictionaries · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every value was made by running Python {PYV}.</p>'
         '<div class="cols">')
    t += ''.join(html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch15-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch15-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch15-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch15-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(ln.split()[-1] for ln in info.splitlines() if ln.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    def md(x):
        """C11.md, and the quotes html.escape wrote turned back."""
        return (C11.md(x).replace('&#x27;', "'").replace('&quot;', '"').replace('&lt;', '<').replace('&gt;', '>')
                .replace('&amp;', '&'))

    t = ('# Revise: Chapter 15 cheat sheet\n\n*Chapter 15 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every value on it was made by running Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch15-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
    for title, parts in BOXES:
        t += f'## {title}\n\n'
        for kind, p in parts:
            if kind == 't':
                t += md(p) + '\n\n'
            elif kind in ('tab', 'stk'):
                t += '| | |\n|---|---|\n' + ''.join(f'| {md(a)} | {md(b)} |\n' for a, b in p) + '\n'
    C6.ok('&#x27;' not in t and '&quot;' not in t, 'escaped quotes on the page')
    (D / 'revise-cheat-sheet.md').write_text(t, encoding='utf-8')


if __name__ == '__main__':
    build_html()
    build_page()
    n = build_pdf()
    print(f'cheat sheet: {n} page; {C6.checks} checks (Python {PYV})')
