"""Chapter 13: the lists notebook (4 Dec 2026; online plan ch13-online-plan-v4-1.md), built as Chapter 12's
(tools/ch12_notebook.py).
Part 1: "Predict, then check": the reader writes what an expression gives; check_answer(n, answer) works the value out
        in Colab itself and says Right or not; show(n) prints it.
Part 2: "Write it": a position, a slice, a method or a short loop goes in place of None (or False); the check under each
        cell says Correct only when the value is right.
Part 3: "Fix it": one cell for each common mistake of the chapter; each check tests a value that exists only after the
        fix (the Chapter 6 lesson: the first lines of a buggy cell still run).
The notebook is RUN here, each cell on its own as Colab runs it (an error in one cell does not stop the next): with the
blanks and bugs as published (no "Right!" and no "Correct" may appear) and with the model answers (every check must
say so). Writes notebooks/ch13-lists.ipynb and book/unit-2/013-ch13-lists/practice-colab-notebook.md.
Run from the repository root:  py -3.12 tools/ch13_notebook.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_common import D, ROOT, checks, ok  # noqa: E402

NB = ROOT / 'notebooks' / 'ch13-lists.ipynb'
PAGE = D / 'practice-colab-notebook.md'

CART = 'cart = ["Kurta", "Jeans", "Cap", "Belt", "Socks"]'
# Part 1: (setup, expression, the model answer as the reader would type it)
PREDICT = [
    (CART, 'cart[1]', 'Jeans'),
    (CART, 'cart[-2]', 'Belt'),
    (CART, 'len(cart)', '5'),
    (CART, 'cart[1:3]', "['Jeans', 'Cap']"),
    (CART, 'cart[::2]', "['Kurta', 'Cap', 'Socks']"),
    ('', 'len(["Cap", [499, 299], ""])', '3'),
    ('', '[0] * 3 + [1]', '[0, 0, 0, 1]'),
    ('', '"Cap" in ["Caps", "Belt"]', 'False'),
    ('m = [4, 9, 4, 1]', 'sorted(m)', '[1, 4, 4, 9]'),
    ('m = [4, 9, 4, 1]', 'm.index(4)', '0'),
    ('a = [1, 2]\nb = a\nb.append(3)', 'a', '[1, 2, 3]'),
    ('', '"S,M,L".split(",")', "['S', 'M', 'L']"),
]

HELPER = '''# Run this cell first (Shift + Enter). It makes the checks below; you need not read it.
PREDICT = {predict}

def _value(n):
    setup, expr = PREDICT[n]
    ns = {{}}
    exec(setup, ns)
    return eval(expr, ns)

def check_answer(n, answer):
    if answer.strip() in ("", "____"):
        print("Write your answer between the quotes, then run the cell again.")
    elif answer.strip() == str(_value(n)):
        print("Right!", PREDICT[n][1], "gives", repr(_value(n)))
    else:
        print("Not this time. Run show(" + str(n) + ") to see what Python gives, and work out why.")

def show(n):
    setup, expr = PREDICT[n]
    print((setup + "\\n" if setup else "") + expr, "->", repr(_value(n)))

def check(name, value, wanted):
    if value == wanted:
        print("Correct:", name, "is", repr(value))
    else:
        print("Not yet:", name, "is", repr(value), "- try again.")'''

# Part 2: (task, cell as published, model answer cell)
WRITE = [
    ('The last item of the cart, with a negative position.',
     CART + '\nlast = None   # a position of cart\ncheck("last", last, "Socks")',
     CART + '\nlast = cart[-1]\ncheck("last", last, "Socks")'),
    ('The first three items, with one slice.',
     CART + '\nfirst3 = None\ncheck("first3", first3, ["Kurta", "Jeans", "Cap"])',
     CART + '\nfirst3 = cart[:3]\ncheck("first3", first3, ["Kurta", "Jeans", "Cap"])'),
    ('Change "Cap" to "Hat" in the list itself (one line).',
     CART + '\n# your line here\ncheck("cart", cart, ["Kurta", "Jeans", "Hat", "Belt", "Socks"])',
     CART + '\ncart[2] = "Hat"\ncheck("cart", cart, ["Kurta", "Jeans", "Hat", "Belt", "Socks"])'),
    ('Add "Watch" at the end, then put "Shirt" at the front (two methods).',
     'cart = ["Jeans", "Cap"]\n# your two lines here\ncheck("cart", cart, ["Shirt", "Jeans", "Cap", "Watch"])',
     'cart = ["Jeans", "Cap"]\ncart.append("Watch")\ncart.insert(0, "Shirt")\ncheck("cart", cart, ["Shirt", "Jeans", "Cap", "Watch"])'),
    ('Make a real copy of `prices`, so that changing the copy leaves `prices` as it was.',
     'prices = [499, 1299, 299]\nsale = None   # a copy of prices\nsale[0] = 399\ncheck("prices", prices, [499, 1299, 299])',
     'prices = [499, 1299, 299]\nsale = prices[:]\nsale[0] = 399\ncheck("prices", prices, [499, 1299, 299])'),
    ('The total and the average of the prices (two functions).',
     'prices = [499, 1299, 299, 899]\ntotal = None\naverage = None\ncheck("total", total, 2996)\ncheck("average", average, 749.0)',
     'prices = [499, 1299, 299, 899]\ntotal = sum(prices)\naverage = total / len(prices)\ncheck("total", total, 2996)\n'
     'check("average", average, 749.0)'),
    ('Count the prices above 500 in a loop: replace `False` by a test.',
     'prices = [499, 1299, 299, 899, 650]\nn = 0\nfor p in prices:\n    if False:   # is p above 500?\n        n = n + 1\n'
     'check("n", n, 3)',
     'prices = [499, 1299, 299, 899, 650]\nn = 0\nfor p in prices:\n    if p > 500:\n        n = n + 1\ncheck("n", n, 3)'),
    ('Add Rs 50 to every price in the list itself: loop over the positions. One line is missing.',
     'prices = [500, 200, 1000]\nfor i in range(len(prices)):\n    pass   # change prices[i]\ncheck("prices", prices, [550, 250, 1050])',
     'prices = [500, 200, 1000]\nfor i in range(len(prices)):\n    prices[i] = prices[i] + 50\ncheck("prices", prices, [550, 250, 1050])'),
    ('Linear search: the position of "Belt", or −1 if it is not there. One test is missing.',
     CART + '\nwhere = -1\nfor i in range(len(cart)):\n    if False:   # is this the item?\n        where = i\n        break\n'
     'check("where", where, 3)',
     CART + '\nwhere = -1\nfor i in range(len(cart)):\n    if cart[i] == "Belt":\n        where = i\n        break\n'
     'check("where", where, 3)'),
    ('Read the numbers in a line of text into a list of whole numbers (split, then int).',
     'line = "12 7 15 9"\nnums = []\n# your loop here\ncheck("nums", nums, [12, 7, 15, 9])',
     'line = "12 7 15 9"\nnums = []\nfor w in line.split():\n    nums.append(int(w))\ncheck("nums", nums, [12, 7, 15, 9])'),
    ('The marks of the second student in the nested list.',
     'T = [["Riya", 78], ["Aman", 85], ["Neha", 91]]\nmarks = None\ncheck("marks", marks, 85)',
     'T = [["Riya", 78], ["Aman", 85], ["Neha", 91]]\nmarks = T[1][1]\ncheck("marks", marks, 85)'),
    ('Join the sizes into one string with " / " between them.',
     'sizes = ["S", "M", "L"]\nlabel = None\ncheck("label", label, "S / M / L")',
     'sizes = ["S", "M", "L"]\nlabel = " / ".join(sizes)\ncheck("label", label, "S / M / L")'),
]

# Part 3: (the mistake, buggy cell, corrected cell, hint)
FIX = [
    ('Thinking that `L[len(L)]` is the last item.',
     CART + '\nlast = cart[len(cart)]\ncheck("last", last, "Socks")',
     CART + '\nlast = cart[len(cart) - 1]\ncheck("last", last, "Socks")', 'Positions run from 0 to len − 1.'),
    ('Thinking that `b = a` makes a copy.',
     'a = [10, 20]\nb = a\nb.append(30)\ncheck("a", a, [10, 20])',
     'a = [10, 20]\nb = a[:]\nb.append(30)\ncheck("a", a, [10, 20])', 'Which list does `b` name?'),
    ('Thinking that `sort()` gives back the sorted list.',
     'marks = [78, 91, 65]\nmarks = marks.sort()\ncheck("marks", marks, [65, 78, 91])',
     'marks = [78, 91, 65]\nmarks.sort()\ncheck("marks", marks, [65, 78, 91])', 'What does `sort()` give back?'),
    ('Thinking that `+` adds a number to a list.',
     'cart = [499, 299]\ncart = cart + 899\ncheck("cart", cart, [499, 299, 899])',
     'cart = [499, 299]\ncart = cart + [899]\ncheck("cart", cart, [499, 299, 899])', '`+` joins a list to a list.'),
    ('Thinking that `append()` with a list adds its items one by one.',
     'cart = ["Cap"]\ncart.append(["Belt", "Socks"])\ncheck("cart", cart, ["Cap", "Belt", "Socks"])',
     'cart = ["Cap"]\ncart.extend(["Belt", "Socks"])\ncheck("cart", cart, ["Cap", "Belt", "Socks"])',
     'Which method adds each item of a list?'),
    ('Thinking that `remove()` takes a position.',
     CART + '\ncart.remove(0)\ncheck("cart", cart, ["Jeans", "Cap", "Belt", "Socks"])',
     CART + '\ncart.pop(0)\ncheck("cart", cart, ["Jeans", "Cap", "Belt", "Socks"])', '`remove()` takes a value.'),
    ('Thinking that the loop variable changes the list.',
     'prices = [100, 200]\nfor p in prices:\n    p = p * 2\ncheck("prices", prices, [200, 400])',
     'prices = [100, 200]\nfor i in range(len(prices)):\n    prices[i] = prices[i] * 2\ncheck("prices", prices, [200, 400])',
     'Loop over the positions.'),
    ('Thinking that `join()` works on numbers.',
     'nums = [1, 2, 3]\ntext = "-".join(nums)\ncheck("text", text, "1-2-3")',
     'nums = [1, 2, 3]\nwords = []\nfor n in nums:\n    words.append(str(n))\ntext = "-".join(words)\ncheck("text", text, "1-2-3")',
     'Make each number a string first.'),
]


def cell(kind, src):
    c = {'cell_type': kind, 'metadata': {}, 'source': src.splitlines(keepends=True)}
    if kind == 'code':
        c.update({'execution_count': None, 'outputs': []})
    return c


RUNNER = '''import sys, json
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


def predict_cell(n, answer='____'):
    return f'my_answer = "{answer}"   # what Python gives, as Python shows it\ncheck_answer({n}, my_answer)'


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
    for err in ('IndexError', 'TypeError', 'ValueError'):
        ok(f'CELL-ERROR {err}' in o, (err, o))
    model = ([helper] + [predict_cell(i, a) for i, (_, _, a) in enumerate(PREDICT, 1)] + [f for _, _, f in WRITE]
             + [f for _, _, f, _ in FIX])
    o = run_cells(model)
    n_checks = sum(f.count('check(') for _, _, f in WRITE) + sum(f.count('check(') for _, _, f, _ in FIX)
    ok(o.count('Right!') == len(PREDICT) and o.count('Correct') == n_checks and 'CELL-ERROR' not in o, o)
    o = run_cells([helper, 'show(1)', 'show(11)'])
    ok("cart[1] -> 'Jeans'" in o and 'a -> [1, 2, 3]' in o, o)
    cells = [cell('markdown', '# Notebook 13: Lists\n\n*Computer Science with Python, CBSE Class XI · Chapter 13.* Run '
                              'each cell with **Shift + Enter**. Part 1: predict what an expression gives, then check. '
                              'Part 2: write a position, a slice, a method or a short loop; the check under each cell '
                              'says **Correct** only when the value is right. Part 3: correct the common mistakes of the '
                              'chapter. Use **File → Save a copy in Drive** to keep your work.'),
             cell('code', helper),
             cell('markdown', '## Part 1: predict, then check\n\nWrite what Python gives between the quotes, as the shell '
                              "shows it (`Jeans` for a string item; `['Jeans', 'Cap']` for a list, with its single "
                              'quotes), and run the cell. Then run `show(n)`.')]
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
        '# Practice: lists notebook\n\n*Chapter 13 · Practice. Positions, slices, methods and loops in your browser. The '
        'notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your '
        'work. Every cell was run before the notebook was published: with the blanks and the mistakes (nothing is '
        'praised) and with the model answers (every check passes).*\n\n'
        '**[Open "Notebook 13: Lists" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch13-lists.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **Predict, then check:** {len(PREDICT)} expressions; write what '
        'Python gives, then see it |\n'
        f'| 2 | **Write it:** {len(WRITE)} tasks on a cart and a price list: positions, slices, methods, a real copy, '
        'counting, changing every item, a linear search, split and join |\n'
        f'| 3 | **Fix it:** {len(FIX)} cells, one for each common mistake of the chapter |\n\n'
        'To try list operations with buttons, use the [List lab](see-it-list-lab.md) and '
        '[Two names or a copy?](see-it-two-names-or-a-copy.md).\n',
        encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks[0]} checks')


if __name__ == '__main__':
    main()
