"""Chapter 12 cheat sheet (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O21): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 to 11. Every code example is
RUN here and its real output printed beside it; every error is Python's own message.
Writes:  book/assets/cheatsheets/ch12-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/012-ch12-strings/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch12_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402
import ch11_cheatsheet as C11  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '012-ch12-strings'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV


def values(setup, exprs):
    """Rows of a two-column table: each expression and its value, as Python's shell shows it (run by ch12_common)."""
    import html
    from ch12_common import evals
    rows = []
    for e, r in zip(exprs, evals(setup, exprs)):
        C6.ok(r[0] == 'value', (e, r))
        rows.append((f'<code>{html.escape(e)}</code>', f'<code>{html.escape(r[1])}</code>'))
    return rows


BOXES = [
    ('Strings (12.1)', [
        ('t', 'A <b>string</b> = a row of characters between quotes: <code>"Riya"</code> = <code>\'Riya\'</code>. '
              '<code>len()</code> counts them, spaces too; <code>""</code> is the <b>empty string</b> (length 0).'),
        ('c', ex('print(len("Riya"))\nprint(len(" "), len(""))')),
        ('t', 'Codes: <code>"A"</code> 65, <code>"a"</code> 97, <code>"0"</code> 48, space 32.'),
    ]),
    ('Positions (12.2)', [
        ('c', ex('s = "COTTON"\nprint(s[0], s[5])\nprint(s[-1], s[-6])')),
        ('t', 'Forward 0 to len − 1; backward −1 to −len. Any other position: <code>IndexError</code>. Last: '
              '<code>s[-1]</code> = <code>s[len(s) - 1]</code>.'),
    ]),
    ('Immutable (12.3)', [
        ('c', er('s = "TSH"\ns[0] = "P"')),
        ('t', 'Make a new string: <code>s = "P" + s[1:]</code>. The name moves; the old string is unchanged.'),
    ]),
    ('Escape sequences (12.4)', [
        ('tab', [('<code>\\n</code> new line', '<code>\\t</code> tab'), ('<code>\\\\</code> backslash',
                 '<code>\\\'</code> <code>\\"</code> quotes')]),
        ('t', 'Two characters in the program, <b>one</b> in the string: <code>len("A\\nB")</code> is 3.'),
    ]),
    ('Operations (12.5)', [
        ('c', ex('print("Ab" + "cd")\nprint("Ab" * 3)\nprint("U" in "BLU")\nprint("u" in "BLU")\n'
                 'print("Z" < "a")\nprint("10" < "9")\nprint(ord("a"))\nprint(chr(66))')),
        ('t', '<code>"Rs " + 499</code> is a <code>TypeError</code>: use <code>str(499)</code>. Compared by codes, '
              'from the left; capitals first.'),
    ]),
    ('Slicing (12.6)', [
        ('t', 'With <code>s = "TSH-BLU-M-0499"</code>:'),
        ('tab', values('s = "TSH-BLU-M-0499"', ['s[4:7]', 's[:3]', 's[-4:]', 's[0:7:2]', 's[::-1]', 's[10:100]'])),
        ('t', '<code>s[start:stop:step]</code>: the <b>stop is left out</b> (stop − start characters). A slice '
              '<b>never</b> gives <code>IndexError</code>.'),
    ]),
    ('Traversing (12.7)', [
        ('tab', [('<code>for ch in s:</code>', 'each character'),
                 ('<code>for i in range(len(s)):</code>', 'each position, <code>s[i]</code>'),
                 ('<code>while i &lt; len(s):</code>', 'a counter you move')]),
        ('t', 'Count while you go (counter = 0 <b>before</b> the loop); stop at the first found (<code>break</code>). '
              'Build a string: <code>r = r + ch</code>; reverse: <code>r = ch + r</code>.'),
    ]),
    ('Methods (12.8): what each gives back', [
        ('tab', [('A new string', '<code>capitalize()</code> <code>title()</code> <code>lower()</code> <code>upper()</code> '
                                  '<code>swapcase()</code>† <code>strip()</code> <code>lstrip()</code> <code>rstrip()</code> '
                                  '<code>replace(a, b)</code>'),
                 ('A number', '<code>count()</code> <code>find()</code> (−1) <code>rfind()</code> '
                              '<code>index()</code> (ValueError)'),
                 ('True or False', '<code>startswith()</code> <code>endswith()</code> <code>isdigit()</code> '
                                   '<code>isalpha()</code> <code>isalnum()</code> <code>islower()</code> '
                                   '<code>isupper()</code> <code>isspace()</code> <code>istitle()</code>†')]),
        ('t', '† In NCERT, not named in the syllabus. Also named: <code>len()</code> (a function); <code>split()</code>, '
              '<code>join()</code> (Chapter 13), <code>partition()</code> (Chapter 14).'),
        ('t', 'With <code>n = "riya SHARMA"</code> and <code>c = "TSH-BLU"</code>:'),
        ('tab', values('n = "riya SHARMA"\nc = "TSH-BLU"', ['n.capitalize()', 'n.title()', 'c.find("BLU")',
                                                         'c.find("RED")', 'c.isalpha()', '"-5".isdigit()',
                                                         '"123".islower()'])),
        ('t', '<code>s.upper()</code> alone changes nothing: <code>s = s.upper()</code>.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 12 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 5; }} .code pre.out {{ flex: 2; }}</style></head><body>'
         '<h1>Chapter 12 · Strings · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch12-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch12-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch12-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch12-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(l.split()[-1] for l in info.splitlines() if l.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def build_page():
    md = C11.md
    t = ('# Revise: Chapter 12 cheat sheet\n\n*Chapter 12 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch12-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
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
