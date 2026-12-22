"""Chapter 16: the modules notebook (6 Dec 2026; online plan ch16-online-plan-v8-1.md, O24), built as Chapters 13 to 15
(tools/ch13_notebook.py: the same helper cell).
Part 1: "Predict, then check": the reader writes what an expression of math or statistics gives; check_answer(n,
        answer) works the value out in Colab itself and says Right or not; show(n) prints it.
Part 2: "Write it": an import, a math function, a random number in its range, a seed, a statistic, and a module of
        your own (a %%writefile cell makes shop.py, as Colab does it); the check under each cell says Correct only when
        the value is right. Random values are checked by their range, never by one value.
Part 3: "Fix it": one cell for each common mistake of the chapter; each check tests a value that exists only after the
        fix.
The notebook is RUN here, each cell on its own in one shared namespace, in a folder of its own with that folder on
sys.path (as in Colab), and a cell starting with %%writefile writes its file (as Colab's magic does): with the blanks
and bugs as published (no "Right!" and no "Correct" may appear) and with the model answers (every check must say so).
Writes notebooks/ch16-python-modules.ipynb and book/unit-2/016-ch16-python-modules/practice-colab-notebook.md.
Run from the repository root:  python tools/ch16_notebook.py"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_notebook import HELPER, cell, predict_cell  # noqa: E402  (the same helper cell)
from ch16_common import D, ROOT, checks, ok  # noqa: E402

NB = ROOT / 'notebooks' / 'ch16-python-modules.ipynb'
PAGE = D / 'practice-colab-notebook.md'

RUNNER = '''import sys, json
sys.path.insert(0, "")
cells = json.loads(sys.stdin.read())
ns = {}
for src in cells:
    if src.startswith("%%writefile "):
        first, _, body = src.partition("\\n")
        open(first.split()[1], "w", encoding="utf-8").write(body + "\\n")
        print("Writing", first.split()[1])
        continue
    try:
        exec(compile(src, "<cell>", "exec"), ns)
    except BaseException as e:
        print("CELL-ERROR", type(e).__name__)
'''


def run_cells(cells):
    """Run each cell on its own, in one shared namespace, in a new folder, as Colab does; return everything printed."""
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8', '-c', RUNNER], input=json.dumps(cells), cwd=d,
                           capture_output=True, text=True, encoding='utf-8', timeout=120)
    ok(r.returncode == 0, r.stderr)
    return r.stdout


M = 'import math'
S = 'import statistics'
# Part 1: (setup, expression, the model answer as the reader would type it)
PREDICT = [
    (M, 'math.sqrt(64)', '8.0'),
    (M, 'math.ceil(9.1)', '10'),
    (M, 'math.floor(-9.1)', '-10'),
    (M, 'math.pow(10, 2)', '100.0'),
    (M, 'math.fabs(-7.5)', '7.5'),
    (M, 'round(math.pi, 2)', '3.14'),
    (M, 'math.sqrt(16) + math.ceil(0.2)', '5.0'),
    ('from math import floor', 'floor(7.9)', '7'),
    (S, 'statistics.mean([10, 20, 60])', '30'),
    (S, 'statistics.median([5, 1, 3])', '3'),
    (S, 'statistics.median([5, 1, 3, 9])', '4.0'),
    (S, 'statistics.mode([2, 7, 7, 2, 7])', '7'),
]

SHOP = '%%writefile shop.py\n# The store\'s settings\nBAG_SIZE = 5\nGST = 18'
# Part 2: (task, cell as published, model answer cell, a cell to run first or None)
WRITE = [
    ('The square root of 2025, with the module `math`.',
     'import math\nr = None\ncheck("r", r, 45.0)',
     'import math\nr = math.sqrt(2025)\ncheck("r", r, 45.0)', None),
    ('47 shirts are packed 6 to a bag. How many bags are needed? Use `math.ceil()`.',
     'import math\nbags = None\ncheck("bags", bags, 8)',
     'import math\nbags = math.ceil(47 / 6)\ncheck("bags", bags, 8)', None),
    ('A ramp runs 12 m and rises 5 m. Its sloping length is √(12² + 5²).',
     'import math\nlength = None\ncheck("length", length, 13.0)',
     'import math\nlength = math.sqrt(12 ** 2 + 5 ** 2)\ncheck("length", length, 13.0)', None),
    ('The volume of a cube of side 2.5 m (the side to the power 3), with `math.pow()`.',
     'import math\nv = None\ncheck("v", v, 15.625)',
     'import math\nv = math.pow(2.5, 3)\ncheck("v", v, 15.625)', None),
    ('Import `statistics` with the alias `st` (one line), so that the next line works.',
     '# your import line here\nm = st.mean([4, 8, 6])\ncheck("m", m, 6)',
     'import statistics as st\nm = st.mean([4, 8, 6])\ncheck("m", m, 6)', None),
    ('A dice throw: a random whole number from 1 to 6 (both included).',
     'import random\nd = None\ncheck("d is from 1 to 6", d is not None and 1 <= d <= 6, True)',
     'import random\nd = random.randint(1, 6)\ncheck("d is from 1 to 6", d is not None and 1 <= d <= 6, True)', None),
    ('A random even number from 2 to 10, with `randrange()` and a step.',
     'import random\nn = None\ncheck("n is even, 2 to 10", n in [2, 4, 6, 8, 10], True)',
     'import random\nn = random.randrange(2, 11, 2)\ncheck("n is even, 2 to 10", n in [2, 4, 6, 8, 10], True)', None),
    ('A six-digit OTP: a random whole number from 100000 to 999999.',
     'import random\notp = None\ncheck("otp has 6 digits", len(str(otp)) == 6, True)',
     'import random\notp = random.randint(100000, 999999)\ncheck("otp has 6 digits", len(str(otp)) == 6, True)', None),
    ('Add one line so that `b` is the same number as `a` (use the seed).',
     'import random\nrandom.seed(7)\na = random.randint(1, 100)\n# your line here\nb = random.randint(1, 100)\n'
     'check("a == b", a == b, True)',
     'import random\nrandom.seed(7)\na = random.randint(1, 100)\nrandom.seed(7)\nb = random.randint(1, 100)\n'
     'check("a == b", a == b, True)', None),
    ('The mean and the median of five days\' sales.',
     'import statistics\nsales = [20, 35, 15, 40, 30]\nmean = None\nmedian = None\ncheck("mean", mean, 28)\n'
     'check("median", median, 30)',
     'import statistics\nsales = [20, 35, 15, 40, 30]\nmean = statistics.mean(sales)\n'
     'median = statistics.median(sales)\ncheck("mean", mean, 28)\ncheck("median", median, 30)', None),
    ('The size sold most often.',
     'import statistics\nsold = ["M", "L", "M", "S", "M", "L"]\ntop = None\ncheck("top", top, "M")',
     'import statistics\nsold = ["M", "L", "M", "S", "M", "L"]\ntop = statistics.mode(sold)\ncheck("top", top, "M")',
     None),
    ('A module of your own. The cell above writes the file `shop.py` (run it first). Import `shop` and read its `GST`.',
     'rate = None   # import shop, then read its GST\ncheck("rate", rate, 18)',
     'import shop\nrate = shop.GST\ncheck("rate", rate, 18)', SHOP),
]

# Part 3: (the mistake, buggy cell, corrected cell, hint)
FIX = [
    ('Thinking that a module name can start with a capital.',
     'import Math\nr = Math.sqrt(81)\ncheck("r", r, 9.0)',
     'import math\nr = math.sqrt(81)\ncheck("r", r, 9.0)', 'Module names are in small letters.'),
    ('Thinking that an alias keeps the module\'s own name.',
     'import copy as cp\nsaved = copy.copy(["Cap", "Belt"])\ncheck("saved", saved, ["Cap", "Belt"])',
     'import copy as cp\nsaved = cp.copy(["Cap", "Belt"])\ncheck("saved", saved, ["Cap", "Belt"])',
     'After `as`, only the alias is known.'),
    ('Thinking that `statistics.mean()` takes the numbers one by one.',
     'import statistics\nm = statistics.mean(3, 9, 6)\ncheck("m", m, 6)',
     'import statistics\nm = statistics.mean([3, 9, 6])\ncheck("m", m, 6)', 'Give the values as one list.'),
    ('Thinking that `math.sqrt()` takes what `input()` gives.',
     'import math\nn = "16"   # as input() gives it\nr = math.sqrt(n)\ncheck("r", r, 4.0)',
     'import math\nn = "16"   # as input() gives it\nr = math.sqrt(float(n))\ncheck("r", r, 4.0)',
     '`input()` gives a string.'),
    ('Thinking that `randrange()` can take a step of 0.',
     'import random\nd = random.randrange(1, 10, 0)\ncheck("d is odd, 1 to 9", d in [1, 3, 5, 7, 9], True)',
     'import random\nd = random.randrange(1, 10, 2)\ncheck("d is odd, 1 to 9", d in [1, 3, 5, 7, 9], True)',
     'The step says how far apart the numbers are: 2 for odd numbers.'),
    ('Thinking that `randrange(1, 6)` can give 6. The cell throws 500 times and keeps each new value.',
     'import random\nseen = []\nfor i in range(500):\n    v = random.randrange(1, 6)\n    if v not in seen:\n'
     '        seen.append(v)\nseen.sort()\ncheck("seen", seen, [1, 2, 3, 4, 5, 6])',
     'import random\nseen = []\nfor i in range(500):\n    v = random.randrange(1, 7)\n    if v not in seen:\n'
     '        seen.append(v)\nseen.sort()\ncheck("seen", seen, [1, 2, 3, 4, 5, 6])', 'The stop is never given.'),
    ('Thinking that the median is the middle item of the list as written.',
     'import statistics\nmarks = [70, 40, 90]\nmid = marks[1]\ncheck("mid", mid, 70)',
     'import statistics\nmarks = [70, 40, 90]\nmid = statistics.median(marks)\ncheck("mid", mid, 70)',
     'The median is the middle of the sorted list.'),
    ('Thinking that `int()` and `math.floor()` are the same for a negative number.',
     'import math\nx = int(-2.5)\ncheck("x", x, -3)',
     'import math\nx = math.floor(-2.5)\ncheck("x", x, -3)', '`int()` drops the fraction; `floor()` goes down.'),
]


def main():
    pred = '{\n' + ''.join(f'    {i}: ({s!r}, {e!r}),\n' for i, (s, e, _) in enumerate(PREDICT, 1)) + '}'
    helper = HELPER.format(predict=pred)
    for setup, expr, ans in PREDICT:
        ns = {}
        exec(setup, ns)
        ok(str(eval(expr, ns)) == ans, (expr, ans))
        ok('"' not in ans, ans)
    pre = [w[3] for w in WRITE if w[3]]
    published = ([helper] + [predict_cell(i) for i in range(1, len(PREDICT) + 1)]
                 + [x for w in WRITE for x in ([w[3]] if w[3] else []) + [w[1]]] + [b for _, b, _, _ in FIX])
    o = run_cells(published)
    ok('Right!' not in o and 'Correct' not in o, o)
    ok(o.count('Write your answer') == len(PREDICT), o)
    for err in ('ModuleNotFoundError', 'NameError', 'TypeError', 'ValueError'):
        ok(f'CELL-ERROR {err}' in o, (err, o))
    ok(o.count('Writing shop.py') == len(pre), o)
    model = ([helper] + [predict_cell(i, a) for i, (_, _, a) in enumerate(PREDICT, 1)]
             + [x for w in WRITE for x in ([w[3]] if w[3] else []) + [w[2]]] + [f for _, _, f, _ in FIX])
    o = run_cells(model)
    n_checks = sum(w[2].count('check(') for w in WRITE) + sum(f.count('check(') for _, _, f, _ in FIX)
    ok(o.count('Right!') == len(PREDICT) and o.count('Correct') == n_checks and 'CELL-ERROR' not in o, o)
    # the random checks hold in many runs, not only one
    for _ in range(20):
        o = run_cells([helper] + [w[2] for w in WRITE[5:9]] + [FIX[4][2], FIX[5][2]])
        ok(o.count('Correct') == 6 and 'Not yet' not in o, o)
    o = run_cells([helper, 'show(1)', 'show(11)'])
    ok('math.sqrt(64) -> 8.0' in o and 'statistics.median([5, 1, 3, 9]) -> 4.0' in o, o)
    cells = [cell('markdown', '# Notebook 16: Python modules\n\n*Computer Science with Python, CBSE Class XI · Chapter 16.* '
                              'Run each cell with **Shift + Enter**. Part 1: predict what an expression of `math` or '
                              '`statistics` gives, then check. Part 2: import, use `math`, `random` and `statistics`, '
                              'and make a module of your own; the check under each cell says **Correct** only when the '
                              'value is right (a random value is checked by its range). Part 3: correct the common '
                              'mistakes of the chapter. Use **File → Save a copy in Drive** to keep your work.'),
             cell('code', helper),
             cell('markdown', '## Part 1: predict, then check\n\nWrite what Python gives between the quotes, as the shell '
                              'shows it (`8.0` for a float, `10` for an int), and run the cell. Then run `show(n)`.')]
    for i, (setup, expr, _) in enumerate(PREDICT, 1):
        cells.append(cell('markdown', f'**{i}.** After `{setup}`: what is `{expr}`?'))
        cells.append(cell('code', predict_cell(i)))
        cells.append(cell('code', f'show({i})'))
    cells.append(cell('markdown', '## Part 2: write it\n\nPut your code in place of `None` or the comment and run the cell '
                                  'until the check says **Correct**. A cell with random numbers gives other numbers in '
                                  'every run: its check looks at the range.'))
    for i, (task, src, _, first) in enumerate(WRITE, 1):
        cells.append(cell('markdown', f'**{i}.** {task}'))
        if first:
            cells.append(cell('code', first))
        cells.append(cell('code', src))
    cells.append(cell('markdown', '## Part 3: fix it\n\nEach cell has one of the common mistakes of the chapter. Run it, '
                                  'read what happens, correct the cell and run it again until the check says '
                                  '**Correct**.'))
    for i, (what, bug, _, hint) in enumerate(FIX, 1):
        cells.append(cell('markdown', f'**{i}.** {what}'))
        cells.append(cell('code', bug))
        cells.append(cell('markdown', f'*Hint, if you need it:* {hint}'))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    PAGE.write_text(
        '# Practice: modules notebook\n\n*Chapter 16 · Practice. `math`, `random`, `statistics` and a module of your own, '
        'in your browser. The notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy '
        'in Drive** to keep your work. Every cell was run before the notebook was published: with the blanks and the '
        'mistakes (nothing is praised) and with the model answers (every check passes; the random ones in 20 runs).*\n\n'
        '**[Open "Notebook 16: Python modules" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch16-python-modules.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **Predict, then check:** {len(PREDICT)} expressions of `math` and '
        '`statistics`; write what Python gives, then see it |\n'
        f'| 2 | **Write it:** {len(WRITE)} tasks: a square root, bags with `ceil()`, a ramp, a circle, an alias, a dice '
        'throw, an even number with a step, an OTP, a seed, mean and median, mode, and a module of your own '
        '(`shop.py`, written by a `%%writefile` cell) |\n'
        f'| 3 | **Fix it:** {len(FIX)} cells, one for each common mistake of the chapter |\n\n'
        'In Colab, a cell that starts with `%%writefile shop.py` saves the rest of the cell as the file `shop.py` beside '
        'the notebook, so that `import shop` finds it (section 16.3).\n\n'
        'To try modules with buttons, use the [Import visualiser](see-it-import-visualiser.md), the '
        '[Random lab](see-it-random-lab.md), the [Possible outputs explorer](see-it-possible-outputs-explorer.md) and '
        '[Mean, median, mode](see-it-mean-median-mode.md).\n',
        encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks[0]} checks')


if __name__ == '__main__':
    main()
