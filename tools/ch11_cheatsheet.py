"""Chapter 11 cheat sheet (3 Dec 2026; online plan ch11-online-plan-v4-1.md, O17): one printable A4 page, made by program,
in Chapter 6's layout (tools/ch06_cheatsheet.py: its boxes, CSS and helpers), as Chapters 9 and 10. Every code example is RUN
here and its real output printed beside it; every error is Python's own message.
Writes:  book/assets/cheatsheets/ch11-cheat-sheet.html, .pdf (exactly 1 page, checked with pdfinfo)
         book/unit-2/011-ch11-errors-and-debugging/revise-cheat-sheet.md (the same content as a web page)
Run from the repository root:  python tools/ch11_cheatsheet.py"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '011-ch11-errors-and-debugging'
CS = C6.CS
ex, er = C6.ex, C6.er
PYV = C6.PYV

BOXES = [
    ('Three kinds (11.1)', [
        ('tab', [('<b>Syntax</b>', 'breaks a writing rule; found <b>before any line runs</b>; nothing runs'),
                 ('<b>Run-time</b>', 'a correct line cannot be carried out; the lines before it run, then it '
                                     '<b>crashes</b>'),
                 ('<b>Logical</b>', 'runs to the end, <b>wrong answer, no message</b>; found only by testing')]),
        ('t', '<b>Bug</b> = a mistake; <b>debugging</b> = finding where and why, and correcting it. <b>Testing</b> shows '
              '<i>that</i> something is wrong.'),
    ]),
    ('Syntax errors (11.2)', [
        ('c', er('print("Total"')),
        ('c', er('if x > 5\n    print(x)')),
        ('t', 'Also <code>IndentationError</code>. Some books: <b>compile-time error</b>. A misspelt <b>keyword</b> '
              '(<code>whlie</code>) is a syntax error.'),
    ]),
    ('Run-time errors (11.3)', [
        # book v6 (20 Dec 2026): in the order of Figure 11.3, the order in which Python meets the problems
        ('tab', [('<code>NameError</code>', '<code>Print("x")</code>, a name never given a value'),
                 ('<code>TypeError</code>', '<code>"Bill: " + 50</code>, <code>len(25)</code>'),
                 ('<code>ZeroDivisionError</code>', '<code>5 / 0</code>, <code>5 // 0</code>, <code>5 % 0</code>'),
                 ('<code>ValueError</code>', '<code>int("12a")</code>, <code>int("4.5")</code>'),
                 ('<code>IndexError</code>', '<code>[4, 8][2]</code>'),
                 ('<code>KeyError</code>', '<code>{"S": 4}["M"]</code>')]),
        ('t', 'Which one? Ask in this order (names, then types, then values). Python calls them <b>exceptions</b>. A '
              'misspelt <b>name</b> is a <code>NameError</code>, found only when its line runs.'),
    ]),
    ('Logical errors (11.4)', [
        ('c', ex('print(4 + 6 / 2)')),
        ('c', ex('print(list(range(1, 4)))')),
        ('t', 'Meant the average, <code>(4 + 6) / 2</code>, and 1 to 4. A division the wrong way round, '
              '<code>5 / 500</code> for <code>500 / 5</code>, is one too. Also called <b>semantic</b> errors. Test with '
              '<b>answers worked out by hand</b> (<b>test cases</b>).'),
    ]),
    ('Reading a message (11.5, 11.6)', [
        ('t', 'Nothing ran → <b>syntax</b>. Stopped with a message → <b>run-time</b>. Ended, wrong → <b>logical</b>.'),
        ('t', '<b>Traceback</b>: read the <b>last line</b> first (what), then the <b>line number</b> (where). The mistake '
              'may be <b>earlier</b>: look where the values came from. One error at a time.'),
    ]),
    ('Debugging (11.7)', [
        ('t', 'Reproduce → locate → understand → correct → <b>test again</b>.'),
        ('tab', [('Trace table', '<b>code tracing</b>: every value, line by line'),
                 ('<code>print(type(x), x)</code>', 'see values and types'),
                 ('Halve the search', 'one print near the middle'),
                 ('Explain aloud', '"rubber duck"'),
                 ('IDLE debugger', 'Debug → Debugger; <b>Step</b>, <b>Over</b>, <b>Go</b>, <b>Quit</b>; '
                                   '<b>breakpoint</b>; Locals'),
                 ('Never stops?', 'Ctrl+C')]),
        ('t', 'Test inputs: a normal value, <b>at the limit</b>, just below and above it, 0, the ends.'),
    ]),
    ('Correcting code in the exam (11.8)', [
        ('t', 'Check: small-letter keywords and <code>print</code>; colons on headers; brackets and quotes in pairs; '
              '<code>==</code> to compare; indentation; names spelt alike; <code>int()</code> round <code>input()</code>; '
              'the stop of <code>range()</code>. "Syntax errors" in a paper: correct <b>every</b> error. Underline only '
              'what you change.'),
    ]),
]


def build_html():
    t = ('<!doctype html><html><head><meta charset="utf-8"><title>Chapter 11 cheat sheet</title>'
         f'<style>{C6.CSS}.code pre {{ flex: 5; }} .code pre.out {{ flex: 2; }}</style></head><body>'
         '<h1>Chapter 11 · Errors and Debugging · Cheat sheet</h1>'
         f'<p class="sub">Computer Science with Python, CBSE Class XI. Every example was run in Python {PYV}; the output is '
         'shown on the right of each code box.</p><div class="cols">')
    t += ''.join(C6.html_box(a, b) for a, b in BOXES)
    t += ('</div><p class="foot">© 2026 Anurag Gupta · Online companion: ag999git.github.io/002-cbse-cs-class-11 · '
          'Print on one A4 sheet.</p></body></html>')
    (CS / 'ch11-cheat-sheet.html').write_text(t, encoding='utf-8')


def build_pdf():
    pdf = CS / 'ch11-cheat-sheet.pdf'
    prof = Path(tempfile.gettempdir()) / 'ch11-chrome-prof'
    r = subprocess.run([C6.CHROME, '--headless=new', f'--user-data-dir={prof}', '--no-first-run', '--disable-gpu',
                        '--no-pdf-header-footer', f'--print-to-pdf={pdf}', (CS / 'ch11-cheat-sheet.html').as_uri()],
                       capture_output=True, text=True, timeout=120)
    C6.ok(pdf.exists(), r.stderr[-300:])
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
    pages = int(next(l.split()[-1] for l in info.splitlines() if l.startswith('Pages:')))
    C6.ok(pages == 1, f'the cheat sheet has {pages} pages')
    return pages


def md(s):
    return (s.replace('<b>', '**').replace('</b>', '**').replace('<code>', '`').replace('</code>', '`')
            .replace('<i>', '*').replace('</i>', '*').replace('&gt;', '>').replace('&lt;', '<'))


def build_page():
    t = ('# Revise: Chapter 11 cheat sheet\n\n*Chapter 11 · Revise. The whole chapter on one A4 page, to print and keep. '
         'Every example on it was run in Python.*\n\n'
         '[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch11-cheat-sheet.pdf){ .md-button .md-button--primary }\n\n')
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
