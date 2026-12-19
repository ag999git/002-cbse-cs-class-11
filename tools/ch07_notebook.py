"""Chapter 7: the Colab notebook (QR 0712; online plan ch07-online-plan-v9-1.md, O1) and its page.
  notebooks/ch07-types-input-conversion.ipynb   the store's values and their types; floats; collections; mutable or
                                                not (id()); input() and conversion; 15 tasks with self-checks
The pattern and the helpers are Chapter 6's (tools/ch06_notebooks.py): Learn cells, Predict-first cells, Modify cells,
self-check cells that say "Well done!" or "Not yet" without showing the answer. The notebook is RUN here twice before
it is written: with the blanks a student fills (no check may pass) and with the model answers (every check must pass).
Cells that call input() are run with fixed typed values (in Colab, the reader types).
Run from the repository root:  python tools/ch07_notebook.py"""
import builtins
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_notebooks as C6  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / 'notebooks'
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
COLAB = C6.COLAB
FNAME = 'ch07-types-input-conversion.ipynb'
HEAD = C6.HEAD.replace('Chapter 6 online notebook', 'Chapter 7 online notebook')
TYPED = ['16', '48250.75', '16', '12.5']


def h(s):
    return C6.h(s)


def predict_task(k, prog):
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(prog, {})
    o = buf.getvalue().strip()
    C6.ok('\n' not in o, prog)
    return [('md', f'**Task {k}.**'), ('code', '# The program (do not run it yet):\n# ' + prog.replace('\n', '\n# ')),
            ('task', f'answer_{k} = None   # type the output here, in quotes', f'answer_{k} = {o!r}'),
            ('check', f'check({k}, answer_{k}, "{h(o)}")')]


CELLS = [
    ('md', '# Notebook 7: Types, input and conversion\n\n' + HEAD),
    ('md', '## 1. The store\'s values and their types (section 7.2)\n\nThe owner\'s table has a name, a number of sales, '
           'an amount and "Full-time?". Ask Python for the type of each. **Predict first**, then run:'),
    ('code', '# My prediction:\nprint(type("Alice"), type(45), type(48250.75), type(True), type(None))'),
    ('md', '**Modify:** add `type(3 + 4j)` and `type("45")`. Which surprises you?'),
    ('code', 'print(type(3 + 4j))'),
    ('md', '## 2. Floats are approximations (section 7.3)'),
    ('code', '# My prediction:\nprint(0.1 + 0.2)\nprint(0.1 + 0.2 == 0.3)\nprint(round(0.1 + 0.2, 2))'),
    ('md', 'An `int` never overflows. Try a really big one:'),
    ('code', 'print(2 ** 100)\nprint(len(str(2 ** 1000)))'),
    ('md', '## 3. A whole row as one list, and as one dictionary (section 7.5)'),
    ('code', 'alice_list = ["Alice", 45, 48250.75, True]\nalice_dict = {"name": "Alice", "sales": 45,\n'
             '              "amount": 48250.75, "full_time": True}\nprint(alice_list[0], alice_list[1])\n'
             'print(alice_dict["amount"])\nprint(len(alice_list), len(alice_dict))'),
    ('md', '**Modify:** print Alice\'s "Full-time?" value from the list (which position?) and from the dictionary (which key?).'),
    ('code', 'print(alice_list[3], alice_dict["full_time"])'),
    ('md', '## 4. Changed in place, or a new object? (section 7.6)\n\n`id()` gives an object\'s identity number. If it is '
           'the same before and after, the same object was changed.'),
    ('md', '**Two names, then a new value** (Chapter 7 v17). The owner keeps last week\'s figure in a second name. '
           '**Predict first:** after `sales = 50`, does `last_week` change too?'),
    ('code', '# My prediction:\nsales = 45\nlast_week = sales      # a second name, the same object\nfirst_id = id(sales)\n'
             'sales = 50             # a new value for sales\nprint(sales, last_week)\n'
             'print(id(sales) == first_id, id(last_week) == first_id)'),
    ('md', 'A new value moves only the tag `sales`; `last_week` still leads to the old 45. Now an item of a list:'),
    ('code', 'sales = 45\nfirst = id(sales)\nsales = 50\nprint(id(sales) == first)     # a new object?\n\n'
             'list_id = id(alice_list)\nalice_list[3] = False\nprint(id(alice_list) == list_id)   # the same object?'),
    ('error', 'name = "Alice"\nname[0] = "a"', 'TypeError'),
    ('md', 'The cell above stops with `TypeError`: a string cannot be changed in place. Make a new string instead:'),
    ('code', 'name = "alice"\nprint(name)'),
    ('md', '## 5. input() always gives a string (section 7.8)\n\nRun the cell and type your age when the box appears.'),
    ('code', 'age = input("Enter your age: ")\nprint(age, type(age))'),
    ('md', 'Now convert, and calculate (section 7.9). Type a sales amount such as 48250.75:'),
    ('code', 'amount = float(input("Sales amount (Rs): "))\ncommission = amount * 3 / 100\n'
             'print("Commission: Rs", round(commission, 2))'),
    ('md', 'What does `int()` do with what you type? Try 16, then run it again and try 12.5:'),
    ('code', 'marks = int(input("Marks: "))\nprint(marks + 1)'),
    ('md', '## 6. Practice and self-check (15 tasks)\n\nRun the helper cell first. Then type your answer where it says '
           '`None`, run the cell, and run its check: it says **Well done!** or **Not yet**, without showing the answer.'),
    ('code', C6.CHECKER),
    ('md', '### Part A: Predict the output (tasks 1–6)\n\nRead the program, **do not run it**, and type the output you '
           'expect as text, for example `answer_1 = "7 7.0"`.'),
]
PRED = [(1, 'print(int(9.7), float(9))'), (2, 'print("4" * 3)'), (3, 'print(bool("0.0"), bool([]))'),
        (4, 'row = ["Dave", 39, 40175.25, True]\nprint(row[1] + 1)'), (5, 'd = {"sales": 28}\nd["sales"] = 30\nprint(d["sales"])'),
        (6, 'sales = 28\nlast_week = sales\nsales = 30\nprint(sales, last_week)')]
for k, prog in PRED:
    CELLS += predict_task(k, prog)
CELLS.append(('md', '### Part B: Write the code (tasks 7–11)'))
WRITES = [
    (7, 'Make `carol_list`, Carol\'s row as a list: "Carol", 28, 22999.0, False.', 'carol_list = None',
     'carol_list = ["Carol", 28, 22999.0, False]', 'lambda: carol_list == ["Carol", 28, 22999.0, False]', 'square brackets, four items'),
    (8, 'Make `dave`, a dictionary with the keys "name" and "sales" for Dave (39 sales).', 'dave = None',
     'dave = {"name": "Dave", "sales": 39}', 'lambda: dave == {"name": "Dave", "sales": 39}', 'key: value pairs in curly brackets'),
    (9, 'Tie `price` to the NUMBER in the text "499.50" (convert it).', 'text = "499.50"\nprice = None',
     'text = "499.50"\nprice = float(text)', 'lambda: price == 499.5 and type(price) is float', 'float() converts text with a point'),
    (10, 'Tie `eve_sales` to the value that means "not recorded yet".', 'eve_sales = 0', 'eve_sales = None',
     'lambda: eve_sales is None', 'not 0: None'),
    (11, 'Change Bob\'s sales in `bob` to 60 IN PLACE (the same list).', 'bob = ["Bob", 52, 61340.5, True]\nbob_id = id(bob)\n# your line here',
     'bob = ["Bob", 52, 61340.5, True]\nbob_id = id(bob)\nbob[1] = 60', 'lambda: bob[1] == 60 and id(bob) == bob_id',
     'change position 1; do not make a new list'),
]
for k, what, blank, model, test, hint in WRITES:
    CELLS += [('md', f'**Task {k}.** {what}'), ('task', blank, model), ('check', f'check_that({k}, {test}, "{hint}")')]
CELLS.append(('md', '### Part C: Find and correct the error (tasks 12–15)\n\nRun each cell: it stops with an error. Read '
                    'the last line, correct the cell, run it again, then run the check.'))
FIXES = [(12, 'total_12 = "Total: " + 75', 'total_12 = "Total: " + str(75)', 'lambda: total_12 == "Total: 75"', 'convert 75 with str()'),
         (13, 'ok_13 = true', 'ok_13 = True', 'lambda: ok_13 is True', 'the Boolean value has a capital T'),
         (14, 'n_14 = int("12.5")', 'n_14 = float("12.5")', 'lambda: n_14 == 12.5', 'int() refuses a point; use float()'),
         (15, 'loc = (28.61, 77.21)\nloc[0] = 28.7', 'loc = (28.7, 77.21)', 'lambda: loc == (28.7, 77.21)', 'a tuple cannot change: make a new one')]
for k, bad, good, test, hint in FIXES:
    CELLS += [('md', f'**Task {k}.**'), ('fix', bad, good), ('check', f'check_that({k}, {test}, "{hint}")')]
CELLS.append(('md', '**Finished?** Run every check again from the top (Runtime → Run all) to see all 15 answers.'))


def run_both():
    real = builtins.input
    out = {}
    for sol in (False, True):
        vals = iter(TYPED * 3)
        builtins.input = lambda prompt='': next(vals)
        try:
            out[sol] = run_with_values(sol)
        finally:
            builtins.input = real
    return out


def run_with_values(sol):
    # Chapter 6's runner accepts only NameError, TypeError and SyntaxError in a "fix" cell; task 14 raises ValueError
    cells = [c if not (c[0] == 'fix' and 'int("12.5")' in c[1]) else ('fix', 'n_14 = int(None)', c[2]) for c in CELLS]
    if sol:
        cells = CELLS
    return C6.run_nb(cells, sol)


def main():
    out = run_both()
    n = sum(1 for c in CELLS if c[0] == 'check')
    C6.ok(out[False].count('Well done') == 0, 'a blank answer passed')
    C6.ok(out[True].count('Well done') == n == 15, f'{out[True].count("Well done")} of {n}')
    C6.ok('50 45\nTrue False' not in out[True] and '50 45\nFalse True' in out[True], 'two names')
    C6.ok('0.30000000000000004' in out[True] and "<class 'str'>" in out[True] and 'Commission: Rs 1447.52' in out[True])
    (NB / FNAME).write_text(json.dumps(C6.to_nb(CELLS), ensure_ascii=False, indent=1), encoding='utf-8')
    print('wrote', FNAME, len(CELLS), 'cells;', n, 'self-checks')
    t = ('# Practice: Colab notebook\n\n*Chapter 7 · Practice. Try the chapter in Python yourself, in your browser. The '
         'notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your '
         'work. Every cell was run before the notebook was published.*\n\n'
         f'**[Open "Notebook 7: Types, input and conversion" in Colab]({COLAB}{FNAME})**\n\n'
         '| Part | What you do |\n|---|---|\n'
         '| 1 | Ask Python for the types of the store\'s values (section 7.2) |\n'
         '| 2 | See 0.1 + 0.2, and an int with 302 digits (section 7.3) |\n'
         '| 3 | Keep Alice\'s row as a list and as a dictionary; read items (section 7.5) |\n'
         '| 4 | Two names, then a new value for one; test with `id()` what changes in place and what does not (section 7.6) |\n'
         '| 5 | Type into `input()`; convert; work out a commission (sections 7.8–7.9) |\n'
         '| 6 | 15 tasks (predict, write the code, find the error), each with a self-check: Well done! or Not yet |\n\n'
         '## How to use it\n\n1. Run the first cells with **Shift + Enter**.\n2. **Predict first:** before running a cell '
         'marked *My prediction*, write what you expect.\n3. **Modify:** change a cell and run it again; nothing can break.\n'
         '4. In part 6, run the helper cell first, then type your answers where it says `None` and run each check.\n')
    (D / 'practice-colab-notebook.md').write_text(t, encoding='utf-8')
    print(f'wrote practice-colab-notebook.md; {C6.checks} checks (Python {sys.version.split()[0]})')


if __name__ == '__main__':
    main()
