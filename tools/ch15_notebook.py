"""Chapter 15: the dictionaries notebook (5 Dec 2026; online plan ch15-online-plan-v4-1.md, O24), built as Chapters 13
and 14 (tools/ch13_notebook.py: the same helper cell and runner).
Part 1: "Predict, then check": the reader writes what an expression gives; check_answer(n, answer) works the value out
        in Colab itself and says Right or not; show(n) prints it.
Part 2: "Write it": a read, an addition, a removal, a loop or a count goes in place of None (or False, or pass); the
        check under each cell says Correct only when the value is right.
Part 3: "Fix it": one cell for each common mistake of the chapter; each check tests a value that exists only after the
        fix (the Chapter 6 lesson: the first lines of a buggy cell still run).
The notebook is RUN here, each cell on its own as Colab runs it (an error in one cell does not stop the next): with the
blanks and bugs as published (no "Right!" and no "Correct" may appear) and with the model answers (every check must
say so). Writes notebooks/ch15-dictionaries.ipynb and book/unit-2/015-ch15-dictionaries/practice-colab-notebook.md.
Run from the repository root:  py -3.12 tools/ch15_notebook.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_notebook import HELPER, cell, predict_cell, run_cells  # noqa: E402  (the same helper cell and runner)
from ch15_common import D, ROOT, checks, ok  # noqa: E402

NB = ROOT / 'notebooks' / 'ch15-dictionaries.ipynb'
PAGE = D / 'practice-colab-notebook.md'

SIZES = 'stock = {"S": 12, "M": 30, "L": 9}'
# Part 1: (setup, expression, the model answer as the reader would type it)
PREDICT = [
    (SIZES, 'stock["M"]', '30'),
    (SIZES, 'len(stock)', '3'),
    (SIZES, '"XL" in stock', 'False'),
    (SIZES, '30 in stock', 'False'),
    (SIZES, 'stock.get("XL", 0)', '0'),
    (SIZES, 'list(stock)', "['S', 'M', 'L']"),
    (SIZES, 'sum(stock.values())', '51'),
    (SIZES, 'max(stock)', 'S'),
    ('', "{'a': 1, 'a': 5}", "{'a': 5}"),
    ('', 'dict([(1, "one"), (2, "two")])[2]', 'two'),
    ('d = {"x": 1}\nd["y"] = 2\nd["x"] = 7', 'd', "{'x': 7, 'y': 2}"),
    ('d = {"x": 1, "y": 2}\nv = d.pop("x")', 'v + len(d)', '2'),
]

# Part 2: (task, cell as published, model answer cell)
WRITE = [
    ('The number of size M shirts, read with a key.',
     SIZES + '\nm = None   # read it with a key\ncheck("m", m, 30)',
     SIZES + '\nm = stock["M"]\ncheck("m", m, 30)'),
    ('The number of size XL shirts, or 0 if there is no such key (no error).',
     SIZES + '\nxl = None\ncheck("xl", xl, 0)',
     SIZES + '\nxl = stock.get("XL", 0)\ncheck("xl", xl, 0)'),
    ('Add the size XL with 5 shirts (one line).',
     SIZES + '\n# your line here\ncheck("stock", stock, {"S": 12, "M": 30, "L": 9, "XL": 5})',
     SIZES + '\nstock["XL"] = 5\ncheck("stock", stock, {"S": 12, "M": 30, "L": 9, "XL": 5})'),
    ('Two size S shirts were sold: take 2 from its count (one line).',
     SIZES + '\n# your line here\ncheck("stock", stock, {"S": 10, "M": 30, "L": 9})',
     SIZES + '\nstock["S"] = stock["S"] - 2\ncheck("stock", stock, {"S": 10, "M": 30, "L": 9})'),
    ('Size L is no longer made: remove it, keeping the number removed in `gone` (one line).',
     SIZES + '\ngone = None\ncheck("gone", gone, 9)\ncheck("stock", stock, {"S": 12, "M": 30})',
     SIZES + '\ngone = stock.pop("L")\ncheck("gone", gone, 9)\ncheck("stock", stock, {"S": 12, "M": 30})'),
    ('A dictionary made with `dict()` and keyword arguments: `a` maps to 1, `b` to 2.',
     'd = None\ncheck("d", d, {"a": 1, "b": 2})',
     'd = dict(a=1, b=2)\ncheck("d", d, {"a": 1, "b": 2})'),
    ('The total of all the shirts, with a loop over the keys.',
     SIZES + '\ntotal = 0\nfor size in stock:\n    pass   # add this size\'s count\ncheck("total", total, 51)',
     SIZES + '\ntotal = 0\nfor size in stock:\n    total = total + stock[size]\ncheck("total", total, 51)'),
    ('The sizes with fewer than 10 shirts, in a list: replace `False` by a test.',
     SIZES + '\nlow = []\nfor size, n in stock.items():\n    if False:   # fewer than 10?\n        low.append(size)\ncheck("low", low, ["L"])',
     SIZES + '\nlow = []\nfor size, n in stock.items():\n    if n < 10:\n        low.append(size)\ncheck("low", low, ["L"])'),
    ('Count each letter of "banana" in a dictionary, with `get()`.',
     'counts = {}\nfor ch in "banana":\n    pass   # count ch\ncheck("counts", counts, {"b": 1, "a": 3, "n": 2})',
     'counts = {}\nfor ch in "banana":\n    counts[ch] = counts.get(ch, 0) + 1\ncheck("counts", counts, {"b": 1, "a": 3, "n": 2})'),
    ('The size with the most shirts: loop and keep the best key.',
     SIZES + '\nbest = None\n# your loop here\ncheck("best", best, "M")',
     SIZES + '\nbest = None\nfor size in stock:\n    if best is None or stock[size] > stock[best]:\n        best = size\ncheck("best", best, "M")'),
    ('A copy of `stock` that does not change when `stock` changes.',
     SIZES + '\nsaved = None\nstock["S"] = 0\ncheck("saved", saved, {"S": 12, "M": 30, "L": 9})',
     SIZES + '\nsaved = stock.copy()\nstock["S"] = 0\ncheck("saved", saved, {"S": 12, "M": 30, "L": 9})'),
    ('The marks of Ravi in a list of records.',
     'R = [{"name": "Asha", "marks": 81}, {"name": "Ravi", "marks": 64}]\nmarks = None\ncheck("marks", marks, 64)',
     'R = [{"name": "Asha", "marks": 81}, {"name": "Ravi", "marks": 64}]\nmarks = R[1]["marks"]\ncheck("marks", marks, 64)'),
]

# Part 3: (the mistake, buggy cell, corrected cell, hint)
FIX = [
    ('Thinking that a missing key gives `None` with square brackets.',
     SIZES + '\nxl = stock["XL"]\ncheck("xl", xl, None)', SIZES + '\nxl = stock.get("XL")\ncheck("xl", xl, None)',
     'Which way of reading never stops the program?'),
    ('Thinking that `in` looks at the values.',
     SIZES + '\nfound = 30 in stock\ncheck("found", found, True)',
     SIZES + '\nfound = 30 in stock.values()\ncheck("found", found, True)', '`in` looks at the keys only.'),
    ('Thinking that a list can be a key.',
     'seats = {[3, 4]: "Asha"}\ncheck("who", seats[(3, 4)], "Asha")',
     'seats = {(3, 4): "Asha"}\ncheck("who", seats[(3, 4)], "Asha")', 'A key must be immutable.'),
    ('Thinking that a dictionary has positions.',
     SIZES + '\nfirst = stock[0]\ncheck("first", first, "S")',
     SIZES + '\nfirst = list(stock)[0]\ncheck("first", first, "S")', 'Make a list of the keys first.'),
    ('Thinking that keys can be removed while a loop goes over the dictionary.',
     SIZES + '\nfor size in stock:\n    if stock[size] < 10:\n        del stock[size]\ncheck("stock", stock, {"S": 12, "M": 30})',
     SIZES + '\nfor size in list(stock):\n    if stock[size] < 10:\n        del stock[size]\ncheck("stock", stock, {"S": 12, "M": 30})',
     'Loop over a list of the keys.'),
    ('Thinking that `b = a` makes a copy.',
     'a = {"x": 1}\nb = a\nb["x"] = 99\ncheck("a", a, {"x": 1})',
     'a = {"x": 1}\nb = a.copy()\nb["x"] = 99\ncheck("a", a, {"x": 1})', '`copy()` makes a new dictionary.'),
    ('Thinking that `count + 1` works for a key not yet in the dictionary.',
     'count = {}\nfor ch in "aab":\n    count[ch] = count[ch] + 1\ncheck("count", count, {"a": 2, "b": 1})',
     'count = {}\nfor ch in "aab":\n    count[ch] = count.get(ch, 0) + 1\ncheck("count", count, {"a": 2, "b": 1})',
     'Use `get()` with a default of 0.'),
    ('Thinking that `pop()` with no argument removes the last pair.',
     SIZES + '\nx = stock.pop()\ncheck("x", x, ("L", 9))',
     SIZES + '\nx = stock.popitem()\ncheck("x", x, ("L", 9))', 'Which method removes the last pair added?'),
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
    for err in ('KeyError', 'TypeError', 'RuntimeError'):
        ok(f'CELL-ERROR {err}' in o, (err, o))
    model = ([helper] + [predict_cell(i, a) for i, (_, _, a) in enumerate(PREDICT, 1)] + [f for _, _, f in WRITE]
             + [f for _, _, f, _ in FIX])
    o = run_cells(model)
    n_checks = sum(f.count('check(') for _, _, f in WRITE) + sum(f.count('check(') for _, _, f, _ in FIX)
    ok(o.count('Right!') == len(PREDICT) and o.count('Correct') == n_checks and 'CELL-ERROR' not in o, o)
    o = run_cells([helper, 'show(1)', 'show(11)'])
    ok('stock["M"] -> 30' in o and "d -> {'x': 7, 'y': 2}" in o, o)
    cells = [cell('markdown', '# Notebook 15: Dictionaries\n\n*Computer Science with Python, CBSE Class XI · Chapter 15.* '
                              'Run each cell with **Shift + Enter**. Part 1: predict what an expression gives, then '
                              'check. Part 2: read, add, change, remove, loop and count; the check under each cell says '
                              '**Correct** only when the value is right. Part 3: correct the common mistakes of the '
                              'chapter. Use **File → Save a copy in Drive** to keep your work.'),
             cell('code', helper),
             cell('markdown', '## Part 1: predict, then check\n\nWrite what Python gives between the quotes, as the shell '
                              "shows it (`S` for a string; `['S', 'M', 'L']` for a list and `{'a': 5}` for a dictionary, "
                              'with their single quotes), and run the cell. Then run `show(n)`.')]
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
        '# Practice: dictionaries notebook\n\n*Chapter 15 · Practice. Reading, adding, removing, loops and counting in '
        'your browser. The notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy in '
        'Drive** to keep your work. Every cell was run before the notebook was published: with the blanks and the '
        'mistakes (nothing is praised) and with the model answers (every check passes).*\n\n'
        '**[Open "Notebook 15: Dictionaries" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch15-dictionaries.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **Predict, then check:** {len(PREDICT)} expressions; write what '
        'Python gives, then see it |\n'
        f'| 2 | **Write it:** {len(WRITE)} tasks: reading with a key and with `get()`, adding, changing, removing with '
        '`pop()`, `dict()`, a total, a test in a loop, counting, the largest, a copy, a list of records |\n'
        f'| 3 | **Fix it:** {len(FIX)} cells, one for each common mistake of the chapter |\n\n'
        'To try dictionaries with buttons, use the [Dictionary lab](see-it-mapping-explorer.md) and '
        '[Count as you go](see-it-count-as-you-go.md).\n',
        encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks[0]} checks')


if __name__ == '__main__':
    main()
