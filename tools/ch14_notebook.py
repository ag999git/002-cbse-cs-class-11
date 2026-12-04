"""Chapter 14: the tuples notebook (4 Dec 2026; online plan ch14-online-plan-v4-1.md, O24), built as Chapter 13's
(tools/ch13_notebook.py).
Part 1: "Predict, then check": the reader writes what an expression gives; check_answer(n, answer) works the value out
        in Colab itself and says Right or not; show(n) prints it.
Part 2: "Write it": a position, a slice, a tuple assignment or a short loop goes in place of None (or False); the check
        under each cell says Correct only when the value is right.
Part 3: "Fix it": one cell for each common mistake of the chapter; each check tests a value that exists only after the
        fix (the Chapter 6 lesson: the first lines of a buggy cell still run).
The notebook is RUN here, each cell on its own as Colab runs it (an error in one cell does not stop the next): with the
blanks and bugs as published (no "Right!" and no "Correct" may appear) and with the model answers (every check must
say so). Writes notebooks/ch14-tuples.ipynb and book/unit-2/014-ch14-tuples/practice-colab-notebook.md.
Run from the repository root:  py -3.12 tools/ch14_notebook.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_notebook import HELPER, cell, predict_cell, run_cells  # noqa: E402  (the same helper cell and runner)
from ch14_common import D, ROOT, checks, ok  # noqa: E402

NB = ROOT / 'notebooks' / 'ch14-tuples.ipynb'
PAGE = D / 'practice-colab-notebook.md'

WEEK = 'week = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")'
# Part 1: (setup, expression, the model answer as the reader would type it)
PREDICT = [
    (WEEK, 'week[2]', 'Wed'),
    (WEEK, 'week[-1]', 'Sun'),
    (WEEK, 'len(week)', '7'),
    (WEEK, 'week[5:]', "('Sat', 'Sun')"),
    (WEEK, 'week[1:6:2]', "('Tue', 'Thu', 'Sat')"),
    ('', 'type((7)) is tuple', 'False'),
    ('', '(1, 2) * 2 + (3,)', '(1, 2, 1, 2, 3)'),
    ('', 'tuple("abc")', "('a', 'b', 'c')"),
    ('m = (4, 9, 4, 1)', 'm.count(4) + m.index(9)', '3'),
    ('m = (4, 9, 4, 1)', 'sorted(m)', '[1, 4, 4, 9]'),
    ('a, b = 5, 8\na, b = b, a', 'a', '8'),
    ('', '"name=Riya".partition("=")', "('name', '=', 'Riya')"),
]

# Part 2: (task, cell as published, model answer cell)
WRITE = [
    ('The last day of the week, with a negative position.',
     WEEK + '\nlast = None   # a position of week\ncheck("last", last, "Sun")',
     WEEK + '\nlast = week[-1]\ncheck("last", last, "Sun")'),
    ('The five working days (Mon to Fri), with one slice.',
     WEEK + '\nwork = None\ncheck("work", work, ("Mon", "Tue", "Wed", "Thu", "Fri"))',
     WEEK + '\nwork = week[:5]\ncheck("work", work, ("Mon", "Tue", "Wed", "Thu", "Fri"))'),
    ('A tuple of one item, the number 10.',
     'one = None\ncheck("one", one, (10,))',
     'one = (10,)\ncheck("one", one, (10,))'),
    ('"Change" the second item of `p` to 0: make a new tuple and tie `p` to it (one line).',
     'p = (3, 7, 5)\n# your line here\ncheck("p", p, (3, 0, 5))',
     'p = (3, 7, 5)\np = p[:1] + (0,) + p[2:]\ncheck("p", p, (3, 0, 5))'),
    ('Unpack the point into `lat` and `lon` (one line).',
     'point = (28.6, 77.2)\nlat = None\nlon = None\ncheck("lat", lat, 28.6)\ncheck("lon", lon, 77.2)',
     'point = (28.6, 77.2)\nlat, lon = point\ncheck("lat", lat, 28.6)\ncheck("lon", lon, 77.2)'),
    ('Swap `x` and `y` in one line.',
     'x = "left"\ny = "right"\n# your line here\ncheck("x", x, "right")\ncheck("y", y, "left")',
     'x = "left"\ny = "right"\nx, y = y, x\ncheck("x", x, "right")\ncheck("y", y, "left")'),
    ('Turn 135 minutes into hours and minutes with `divmod()` (one line).',
     'h = None\nm = None\ncheck("h", h, 2)\ncheck("m", m, 15)',
     'h, m = divmod(135, 60)\ncheck("h", h, 2)\ncheck("m", m, 15)'),
    ('A sorted tuple of the marks (two functions).',
     'marks = (78, 91, 65)\nordered = None\ncheck("ordered", ordered, (65, 78, 91))',
     'marks = (78, 91, 65)\nordered = tuple(sorted(marks))\ncheck("ordered", ordered, (65, 78, 91))'),
    ('Read the numbers in a line of text into a tuple, joining a one-item tuple at each step.',
     'line = "12 7 15 9"\nnums = ()\nfor w in line.split():\n    pass   # join a one-item tuple to nums\ncheck("nums", nums, (12, 7, 15, 9))',
     'line = "12 7 15 9"\nnums = ()\nfor w in line.split():\n    nums = nums + (int(w),)\ncheck("nums", nums, (12, 7, 15, 9))'),
    ('Count the days with more than 30 mm of rain: replace `False` by a test.',
     'rain = (12, 45, 0, 31, 30, 52)\nn = 0\nfor r in rain:\n    if False:   # more than 30?\n        n = n + 1\ncheck("n", n, 3)',
     'rain = (12, 45, 0, 31, 30, 52)\nn = 0\nfor r in rain:\n    if r > 30:\n        n = n + 1\ncheck("n", n, 3)'),
    ('The marks of the second student in the nested tuple.',
     'T = (("Riya", 78), ("Aman", 85), ("Neha", 91))\nmarks = None\ncheck("marks", marks, 85)',
     'T = (("Riya", 78), ("Aman", 85), ("Neha", 91))\nmarks = T[1][1]\ncheck("marks", marks, 85)'),
    ('The domain of an e-mail ID with `partition()`.',
     'mail = "riya@school.in"\ndomain = None\ncheck("domain", domain, "school.in")',
     'mail = "riya@school.in"\ndomain = mail.partition("@")[2]\ncheck("domain", domain, "school.in")'),
]

# Part 3: (the mistake, buggy cell, corrected cell, hint)
FIX = [
    ('Thinking that brackets make a tuple of one item.',
     't = (5)\ncheck("t", t, (5,))', 't = (5,)\ncheck("t", t, (5,))', 'What makes a tuple?'),
    ('Thinking that an item of a tuple can be replaced.',
     'size = ("S", "M", "L")\nsize[0] = "XS"\ncheck("size", size, ("XS", "M", "L"))',
     'size = ("S", "M", "L")\nsize = ("XS",) + size[1:]\ncheck("size", size, ("XS", "M", "L"))', 'Make a new tuple.'),
    ('Thinking that a tuple has `append()`.',
     't = (1, 2)\nt.append(3)\ncheck("t", t, (1, 2, 3))', 't = (1, 2)\nt = t + (3,)\ncheck("t", t, (1, 2, 3))',
     'Join a one-item tuple.'),
    ('Thinking that `+` joins a number to a tuple.',
     't = (1, 2)\nt = t + 3\ncheck("t", t, (1, 2, 3))', 't = (1, 2)\nt = t + (3,)\ncheck("t", t, (1, 2, 3))',
     'A tuple joins only a tuple.'),
    ('Thinking that a tuple has `sort()`.',
     't = (3, 1, 2)\nt.sort()\ncheck("t", t, (1, 2, 3))', 't = (3, 1, 2)\nt = tuple(sorted(t))\ncheck("t", t, (1, 2, 3))',
     '`sorted()` gives a list.'),
    ('Thinking that unpacking may leave items over.',
     'a, b = (1, 2, 3)\ncheck("b", b, 2)', 'a, b, c = (1, 2, 3)\ncheck("b", b, 2)', 'One name for every item.'),
    ('Thinking that `tuple()` makes a one-item tuple of a number.',
     't = tuple(5)\ncheck("t", t, (5,))', 't = (5,)\ncheck("t", t, (5,))', '`tuple()` needs a sequence.'),
    ('Thinking that `divmod()` takes a tuple.',
     'q, r = divmod((29, 6))\ncheck("q", q, 4)', 'q, r = divmod(29, 6)\ncheck("q", q, 4)', 'Give it two numbers.'),
]


def main():
    pred = '{\n' + ''.join(f'    {i}: ({s!r}, {e!r}),\n' for i, (s, e, _) in enumerate(PREDICT, 1)) + '}'
    helper = HELPER.format(predict=pred)
    for setup, expr, ans in PREDICT:
        ns = {}
        exec(setup, ns)
        ok(str(eval(expr, ns)) == ans, (expr, ans))
        ok('"' not in ans, ans)   # the answer goes between double quotes in the cell
    published = ([helper] + [predict_cell(i) for i in range(1, len(PREDICT) + 1)] + [b for _, b, _ in WRITE]
                 + [b for _, b, _, _ in FIX])
    o = run_cells(published)
    ok('Right!' not in o and 'Correct' not in o, o)
    ok(o.count('Write your answer') == len(PREDICT), o)
    for err in ('AttributeError', 'TypeError', 'ValueError'):
        ok(f'CELL-ERROR {err}' in o, (err, o))
    model = ([helper] + [predict_cell(i, a) for i, (_, _, a) in enumerate(PREDICT, 1)] + [f for _, _, f in WRITE]
             + [f for _, _, f, _ in FIX])
    o = run_cells(model)
    n_checks = sum(f.count('check(') for _, _, f in WRITE) + sum(f.count('check(') for _, _, f, _ in FIX)
    ok(o.count('Right!') == len(PREDICT) and o.count('Correct') == n_checks and 'CELL-ERROR' not in o, o)
    o = run_cells([helper, 'show(1)', 'show(11)'])
    ok("week[2] -> 'Wed'" in o and 'a -> 8' in o, o)
    cells = [cell('markdown', '# Notebook 14: Tuples\n\n*Computer Science with Python, CBSE Class XI · Chapter 14.* Run '
                              'each cell with **Shift + Enter**. Part 1: predict what an expression gives, then check. '
                              'Part 2: write a position, a slice, a tuple assignment or a short loop; the check under each '
                              'cell says **Correct** only when the value is right. Part 3: correct the common mistakes of '
                              'the chapter. Use **File → Save a copy in Drive** to keep your work.'),
             cell('code', helper),
             cell('markdown', '## Part 1: predict, then check\n\nWrite what Python gives between the quotes, as the shell '
                              "shows it (`Wed` for a string item; `('Sat', 'Sun')` for a tuple, with its single quotes), "
                              'and run the cell. Then run `show(n)`.')]
    for i, (setup, expr, _) in enumerate(PREDICT, 1):
        q = (f'With `{setup}`: what is `{expr}`?' if '\n' not in setup else
             f'After\n\n```python\n{setup}\n```\n\nwhat is `{expr}`?') if setup else f'What is `{expr}`?'
        cells.append(cell('markdown', f'**{i}.** ' + q))
        cells.append(cell('code', predict_cell(i)))
        cells.append(cell('code', f'show({i})'))
    cells.append(cell('markdown', '## Part 2: write it\n\nPut your code in place of `None`, `False`, `pass` or the comment '
                                  'and run the cell until the check says **Correct**.'))
    for i, (task, src, _) in enumerate(WRITE, 1):
        cells.append(cell('markdown', f'**{i}.** {task}'))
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
        '# Practice: tuples notebook\n\n*Chapter 14 · Practice. Positions, slices, tuple assignment and loops in your '
        'browser. The notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** '
        'to keep your work. Every cell was run before the notebook was published: with the blanks and the mistakes '
        '(nothing is praised) and with the model answers (every check passes).*\n\n'
        '**[Open "Notebook 14: Tuples" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch14-tuples.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **Predict, then check:** {len(PREDICT)} expressions; write what '
        'Python gives, then see it |\n'
        f'| 2 | **Write it:** {len(WRITE)} tasks: positions, slices, a one-item tuple, a "changed" tuple, unpacking, '
        'the swap, `divmod()`, sorting, reading numbers into a tuple, counting, a nested tuple, `partition()` |\n'
        f'| 3 | **Fix it:** {len(FIX)} cells, one for each common mistake of the chapter |\n\n'
        'To try tuples with buttons, use [Changed or new?](see-it-changed-or-new.md), '
        '[Pack and unpack](see-it-pack-and-unpack.md) and [Choose a row and a column](see-it-row-and-column.md).\n',
        encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks[0]} checks')


if __name__ == '__main__':
    main()
