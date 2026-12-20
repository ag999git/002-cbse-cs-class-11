"""Chapter 11: the errors and debugging notebook (3 Dec 2026; online plan ch11-online-plan-v4-1.md, O19), built as
Chapters 9 and 10 (tools/ch10_notebook.py).
Part 1: "Which kind?": the reader writes syntax, run-time, logical or none; `show(n)` then runs program n (compiled first,
        as Python does) and prints the screen and the error, so the reader sees what Python really does.
Part 2: "Find the bug": each cell holds a program with one bug and a check on a value that exists only after the bug is
        corrected (the Chapter 6 lesson: the first lines of a buggy cell still run).
Part 3: "Break it on purpose": the four programs of practice-break-it-on-purpose.md, with the changes to try.
The notebook is RUN here, each cell on its own as Colab runs it (an error in one cell does not stop the next): with the
blanks and bugs as published (no "Right!" and no "Correct" may appear) and with the model answers (every check must
say so). Writes notebooks/ch11-errors-and-debugging.ipynb and
book/unit-2/011-ch11-errors-and-debugging/practice-colab-notebook.md.
Run from the repository root:  py -3.12 tools/ch11_notebook.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch11_common import D, ROOT, checks, ok, outcome  # noqa: E402
from ch11_pages import BREAK  # noqa: E402

NB = ROOT / 'notebooks' / 'ch11-errors-and-debugging.ipynb'
PAGE = D / 'practice-colab-notebook.md'

# Part 1: (program, its kind) - programs that read nothing, so show(n) can run them in Colab
KIND = [
    ('print("Welcome"', 'syntax'),
    ('price = 450\nprint(price * 3)', 'none'),
    ('qty = 0\nprint(1200 / qty)', 'run-time'),
    ('print("5" * 3)', 'none'),
    ('marks = "45"\nprint(marks + 5)', 'run-time'),
    ('for i in range(3)\n    print(i)', 'syntax'),
    ('print("Start")\nprint(int("4.5"))', 'run-time'),
    ('total = 0\nfor i in range(1, 4):\n    total = total + i\nprint("1 + 2 + 3 + 4 =", total)', 'logical'),
    ('x = 7\nif x > 5:\n    print("big")\nelse:\n    prnt("small")', 'none'),
    ('print("Area of a 4 by 3 rectangle:", 4 + 3)', 'logical'),
]

HELPER_TOP = '''# Run this cell first (Shift + Enter). It makes the checks below; you need not read it.
PROGRAMS = {progs}
KINDS = {kinds}

def check_kind(n, answer):
    if answer.strip() in ("", "____"):
        print("Write syntax, run-time, logical or none between the quotes, then run the cell again.")
    elif answer.strip().lower() == KINDS[n]:
        print("Right!", "It is", KINDS[n] + ".", "Now run show(" + str(n) + ") to see what Python does.")
    else:
        print("Not this time. Run show(" + str(n) + ") to see what Python does, and think why.")

def show(n):
    """Run program n as Python runs a file: check the whole program first, then run it line by line."""
    src = PROGRAMS[n]
    try:
        code = compile(src, "program.py", "exec")
    except SyntaxError as e:
        print("Nothing runs.", type(e).__name__ + ":", e.msg, "(line " + str(e.lineno) + ")")
        return
    try:
        exec(code, {{}})
    except Exception as e:
        print(type(e).__name__ + ":", e)

def check(name, value, wanted):
    if value == wanted:
        print("Correct:", name, "is", repr(value))
    else:
        print("Not yet:", name, "is", repr(value), "- find the bug and run the cell again.")'''

# Part 2: (what it should do, program with one bug, the corrected program, hint)
BUGS = [
    # book v6 (20 Dec 2026): C1 of section 11.4, a division the wrong way round (replaces the `a + b / 2` bug, which
    # printed Q8 asks), and a range() stop (replaces `range(1, 10)`, which section 11.5 prints)
    ('5 items cost ₹500 together: one item costs 100.0.',
     'items = 5\ntotal = 500\none = items / total\ncheck("one", one, 100.0)',
     'items = 5\ntotal = 500\none = total / items\ncheck("one", one, 100.0)', 'Which number is divided by which?'),
    ('The multiples of 5 up to 50 add up to 275.',
     'total = 0\nfor m in range(5, 50, 5):\n    total = total + m\ncheck("total", total, 275)',
     'total = 0\nfor m in range(5, 51, 5):\n    total = total + m\ncheck("total", total, 275)', 'Is 50 one of the values?'),
    ('Two prices typed as text, added: 799 + 1499 = 2298.',
     'a = "799"\nb = "1499"\nbill = a + b\ncheck("bill", bill, 2298)',
     'a = "799"\nb = "1499"\nbill = int(a) + int(b)\ncheck("bill", bill, 2298)', 'What does `+` do to two strings?'),
    ('The price of ₹800 after 10% off is 720.0.',
     'price = 800\nprice = price * 10 / 100\ncheck("price", price, 720.0)',
     'price = 800\nprice = price - price * 10 / 100\ncheck("price", price, 720.0)',
     'Line 2 works out the discount. What is left to do?'),
    ('The count of multiples of 3 from 1 to 12 is 4.',
     'for i in range(1, 13):\n    count = 0\n    if i % 3 == 0:\n        count = count + 1\ncheck("count", count, 4)',
     'count = 0\nfor i in range(1, 13):\n    if i % 3 == 0:\n        count = count + 1\ncheck("count", count, 4)',
     'How often does `count = 0` run?'),
    ('The product of 1 to 5 is 120.',
     'product = 0\nfor i in range(1, 6):\n    product = product * i\ncheck("product", product, 120)',
     'product = 1\nfor i in range(1, 6):\n    product = product * i\ncheck("product", product, 120)',
     'What is 0 times anything?'),
    ('The pass mark is 33: for 33, result is "Pass".',
     'marks = 33\nif marks > 33:\n    result = "Pass"\nelse:\n    result = "Fail"\ncheck("result", result, "Pass")',
     'marks = 33\nif marks >= 33:\n    result = "Pass"\nelse:\n    result = "Fail"\ncheck("result", result, "Pass")',
     'Test the limit itself.'),
    ('The bill for 3 items (typed as text) at ₹250.0 each is 750.0.',
     'qty = "3"\nbill = qty * 250.0\ncheck("bill", bill, 750.0)',
     'qty = "3"\nbill = int(qty) * 250.0\ncheck("bill", bill, 750.0)', 'Read the last line of the message: what type is qty?'),
    ('The larger of 9 and 14 is 14.',
     'a = 9\nb = 14\nif a > b\n    big = a\nelse:\n    big = b\ncheck("big", big, 14)',
     'a = 9\nb = 14\nif a > b:\n    big = a\nelse:\n    big = b\ncheck("big", big, 14)', 'Nothing ran at all: why?'),
    ('The items of the list [5, 8, 2] add up to 15.',
     'items = [5, 8, 2]\ntotal = 0\nfor k in range(1, 4):\n    total = total + items[k]\ncheck("total", total, 15)',
     'items = [5, 8, 2]\ntotal = 0\nfor k in range(0, 3):\n    total = total + items[k]\ncheck("total", total, 15)',
     'Positions start at 0.'),
]


def cell(kind, src):
    c = {'cell_type': kind, 'metadata': {}, 'source': src.splitlines(keepends=True)}
    if kind == 'code':
        c.update({'execution_count': None, 'outputs': []})
    return c


RUNNER = '''import sys, json, traceback
cells = json.loads(sys.stdin.read())
ns = {}
for src in cells:
    try:
        exec(compile(src, "<cell>", "exec"), ns)
    except BaseException as e:
        print("CELL-ERROR", type(e).__name__)
'''


def run_cells(cells):
    """Run each cell on its own, in one shared namespace, as Colab does; return everything printed."""
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', RUNNER], input=json.dumps(cells), capture_output=True,
                       text=True, encoding='utf-8', timeout=60)
    ok(r.returncode == 0, r.stderr)
    return r.stdout


def kind_cell(n, answer='____'):
    return f'my_answer = "{answer}"\ncheck_kind({n}, my_answer)'


def main():
    for i, (src, k) in enumerate(KIND, 1):
        pk = outcome(src + '\n')[0]
        if k == 'logical':
            ok(pk == 'none', src)
        else:
            ok(pk == k, (src, pk))
    progs = '{\n' + ''.join(f'    {i}: {s!r},\n' for i, (s, _) in enumerate(KIND, 1)) + '}'
    helper = HELPER_TOP.format(progs=progs, kinds=repr({i: k for i, (_, k) in enumerate(KIND, 1)}))
    # the blanks and the bugs as published: nothing is praised
    o = run_cells([helper] + [kind_cell(i) for i in range(1, len(KIND) + 1)] + [b for _, b, _, _ in BUGS])
    ok('Right!' not in o and 'Correct' not in o, o)
    ok(o.count('Write syntax') == len(KIND), o)
    ok(o.count('CELL-ERROR SyntaxError') == 1 and 'CELL-ERROR TypeError' in o and 'CELL-ERROR IndexError' in o, o)
    # the model answers: every check passes
    o = run_cells([helper] + [kind_cell(i, k) for i, (_, k) in enumerate(KIND, 1)] + [f for _, _, f, _ in BUGS])
    ok(o.count('Right!') == len(KIND) and o.count('Correct') == len(BUGS) and 'CELL-ERROR' not in o, o)
    # show(n) prints what Python does: a syntax error before anything, run-time errors after the printed lines
    o = run_cells([helper, 'show(1)', 'show(3)', 'show(7)', 'show(9)'])
    ok("Nothing runs. SyntaxError: '(' was never closed (line 1)" in o, o)
    ok('ZeroDivisionError: division by zero' in o and 'Start\nValueError' in o and 'big' in o, o)
    cells = [cell('markdown', '# Notebook 11: Errors and debugging\n\n*Computer Science with Python, CBSE Class XI · '
                              'Chapter 11.* Run each cell with **Shift + Enter**. Part 1: decide which kind of error a '
                              'program has, then see what Python does. Part 2: find the bug; the check under each program '
                              'says **Correct** only when it is gone. Part 3: break working programs on purpose. Use '
                              '**File → Save a copy in Drive** to keep your work.'),
             cell('code', helper),
             cell('markdown', '## Part 1: which kind of error?\n\nRead the program, write `syntax`, `run-time`, `logical` '
                              'or `none` between the quotes, and run the cell. Then run `show(n)` to see what Python does. '
                              'A program is **logical** when it runs and its answer is not what it says it should be.')]
    for i, (src, _) in enumerate(KIND, 1):
        cells.append(cell('markdown', f'**{i}.**\n\n```python\n{src}\n```'))
        cells.append(cell('code', kind_cell(i)))
        cells.append(cell('code', f'show({i})'))
    cells.append(cell('markdown', '## Part 2: find the bug\n\nEach program has one bug. Run it, read what happens, correct '
                                  'the program **in the cell**, and run it again until the check says **Correct**.'))
    for i, (what, bug, _, hint) in enumerate(BUGS, 1):
        cells.append(cell('markdown', f'**{i}.** {what}'))
        cells.append(cell('code', bug))
        cells.append(cell('markdown', f'*Hint, if you need it:* {hint}'))
    cells.append(cell('markdown', '## Part 3: break it on purpose\n\nEach program works. Run it with the values given, then '
                                  'make one change at a time, predict what will happen, and run. Undo the change before '
                                  'the next one. The answers are on the page "Break it on purpose".'))
    for title, prog, typed, changes in BREAK:
        tries = '\n'.join(f'{j}. {w}' + (f' (type {", ".join(new)})' if old is None else '')
                          for j, (w, old, new) in enumerate(changes, 1))
        cells.append(cell('markdown', f'### {title}\n\nType: {", ".join(typed)}.\n\nChanges to try:\n\n{tries}'))
        cells.append(cell('code', prog.rstrip('\n')))
    for title, prog, typed, _ in BREAK:
        k = outcome(prog, typed)[0]
        ok(k == 'none', title)
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    PAGE.write_text(
        '# Practice: errors and debugging notebook\n\n*Chapter 11 · Practice. Find and correct bugs in your browser. The '
        'notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your '
        'work. Every cell was run before the notebook was published: with the blanks and the bugs (nothing is praised) and '
        'with the model answers (every check passes).*\n\n'
        '**[Open "Notebook 11: Errors and debugging" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch11-errors-and-debugging.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **Which kind?** {len(KIND)} programs; choose the kind, then see what '
        'Python does |\n'
        f'| 2 | **Find the bug:** {len(BUGS)} programs; the check says Correct only when the bug is gone |\n'
        f'| 3 | **Break it on purpose:** the {len(BREAK)} programs of [Break it on purpose](practice-break-it-on-purpose.md), '
        'with the changes to try |\n\n'
        'To practise the four kinds with buttons, use [Which kind of error?](see-it-which-kind-of-error.md).\n',
        encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks[0]} checks')


if __name__ == '__main__':
    main()
