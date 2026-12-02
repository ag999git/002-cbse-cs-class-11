"""Chapter 9: the conditions notebook (2 Dec 2026; online plan ch09-online-plan-v7-1.md, O17; B12 "our own cells,
conditionals only", X7 the "I predict True / False" drill).
Part 1: "I predict": the reader writes True or False before running a condition; a helper says Right or shows the value.
Part 2: write the condition: the reader writes a condition as text; a helper tries it on several values.
Part 3: the chapter's programs, each with a Modify idea.
The notebook is RUN here twice before it is written: with the blanks as published (no "Right!" and no "All correct"
may appear) and with the model answers filled in (every check must say so). Program cells are run with typed values.
  notebooks/ch09-conditionals.ipynb
  book/unit-2/009-ch09-conditional-statements/practice-colab-notebook.md
Run from the repository root:  python tools/ch09_notebook.py"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / 'notebooks' / 'ch09-conditionals.ipynb'
PAGE = ROOT / 'book' / 'unit-2' / '009-ch09-conditional-statements' / 'practice-colab-notebook.md'

HELPER = '''# Run this cell first (Shift + Enter). It makes the checks below; you need not read it.
def check(guess, actual):
    truth = bool(actual)
    value = "It is " + str(actual) if actual is truth else "Its value is " + repr(actual) + ", which counts as " + str(truth)
    if guess is None:
        print("Write True or False after my_guess =, then run the cell again.")
    elif guess == truth:
        print("Right!", value)
    else:
        print("Not this time.", value, "- read the hint, then try the next one.")

def check_condition(condition, name, cases):
    if condition.strip() in ("", "____"):
        print("Write your condition between the quotes, then run the cell again.")
        return
    wrong = 0
    for value, want in cases:
        got = bool(eval(condition, {name: value}))
        if got != want:
            wrong += 1
            print("For", name, "=", repr(value), "your condition gives", got, "but it should be", want)
    if wrong == 0:
        print("All correct for", len(cases), "values!")'''

# (setup, condition, hint)
PREDICT = [
    ('x = -5', 'x > 0', '−5 is not above 0.'),
    ('x = 0', 'bool(x)', '0 counts as false.'),
    ('name = " "', 'bool(name)', 'A space is a character: the string is not empty.'),
    ('x = 7', 'x == 1 or 2', '`x == 1` is False, so `or` gives 2, which counts as true.'),
    ('x = 7', '5 < x < 10', 'A chain: 5 < 7 and 7 < 10.'),
    ('age, card = 19, False', 'age >= 18 and card', '`and` needs both; `card` is False.'),
    ('member, bill = False, 2500', 'member or bill > 2000', '`or` needs only one: the bill is above 2000.'),
    ('x = 20', 'not (x < 5 or x > 15)', '`x > 15` is True, so the bracket is True and `not` gives False.'),
    ('y = 1900', 'y % 4 == 0 and y % 100 != 0 or y % 400 == 0', '1900 is divisible by 100 and not by 400.'),
    ('ch = "g"', '"A" <= ch <= "Z"', 'Small letters have codes 97–122, after the capitals (65–90).'),
    ('score = None', 'score is None', 'Ask `is None` to tell "no score" from a score of 0.'),
    ('x = 12', 'x < 5 and x > 15', 'No number is both below 5 and above 15: always False.'),
]

# (task, name, model answer, cases)
WRITE = [
    ('True when `age` is 18 or more.', 'age', 'age >= 18', [(17, False), (18, True), (40, True)]),
    ('True when `n` is even.', 'n', 'n % 2 == 0', [(4, True), (7, False), (0, True), (-3, False)]),
    ('True when `marks` is from 33 to 100, both included.', 'marks', '33 <= marks <= 100',
     [(32, False), (33, True), (100, True), (101, False), (70, True)]),
    ('True when `x` is 1 or 2 (and for nothing else).', 'x', 'x == 1 or x == 2', [(1, True), (2, True), (3, False), (0, False)]),
    ('True when `ch` is a digit character.', 'ch', '"0" <= ch <= "9"', [('7', True), ('a', False), ('0', True), ('/', False)]),
    ('True when `y` is a leap year.', 'y', 'y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)',
     [(2024, True), (1900, False), (2000, True), (2026, False)]),
    ('True when `t` is outside the range 18 to 26 (below 18 or above 26).', 't', 't < 18 or t > 26',
     [(10, True), (18, False), (22, False), (26, False), (30, True)]),
]

PROGS = [
    ('grade.py (section 9.5)', 'per = float(input("Percentage: "))\nif per >= 90:\n    print("Grade A")\nelif per >= 75:\n'
     '    print("Grade B")\nelif per >= 60:\n    print("Grade C")\nelse:\n    print("Grade D")', ['80'], 'Grade B',
     'Add the range check of the book as the first condition: `if per < 0 or per > 100:` prints "Not a percentage".'),
    ('leap.py (section 9.8)', 'y = int(input("Year: "))\nif y % 400 == 0:\n    print(y, "is a leap year")\nelif y % 100 == 0:\n'
     '    print(y, "is not a leap year")\nelif y % 4 == 0:\n    print(y, "is a leap year")\nelse:\n    print(y, "is not a leap year")',
     ['1900'], '1900 is not a leap year', 'Move the `% 4` test to the top. Which years now get the wrong answer? Try 1900.'),
    ('largest.py (section 9.8)', 'a = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\nbig = a\n'
     'if b > big:\n    big = b\nif c > big:\n    big = c\nprint("Largest:", big)', ['12', '45.5', '30'], 'Largest: 45.5',
     'Start with `big = 0` instead of `big = a`, and try −4, −9, −1. What goes wrong?'),
    ('nested.py and flat.py (section 9.6)', 'a = int(input("First: "))\nb = int(input("Second: "))\n'
     'if a % 2 == 0 and b % 2 == 0:\n    print("both even")\nelif a % 2 == 0:\n    print("first even, second odd")\n'
     'elif b % 2 == 0:\n    print("first odd, second even")\nelse:\n    print("both odd")', ['7', '6'], 'first odd, second even',
     'Rewrite it with a nested `if`, as nested.py does, and check that it prints the same for 4 and 9.'),
]
ECHO = ('import builtins\n_vals = iter({vals!r})\n'
        'def _inp(prompt=""):\n    v = next(_vals)\n    print(prompt + v)\n    return v\n'
        'builtins.input = _inp\n')


def cell(kind, text):
    lines = text.split('\n')
    src = [l + '\n' for l in lines[:-1]] + [lines[-1]]
    c = {'cell_type': kind, 'metadata': {}, 'source': src}
    if kind == 'code':
        c.update({'execution_count': None, 'outputs': []})
    return c


def predict_cell(setup, cond, guess='None'):
    return f'{setup}\nmy_guess = {guess}   # write True or False here, then run\ncheck(my_guess, {cond})'


def write_cell(name, cases, answer='____'):
    return f'my_condition = "{answer}"   # write the condition between the quotes, using {name}\ncheck_condition(my_condition, "{name}", {cases!r})'


def run(src):
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], capture_output=True, text=True, encoding='utf-8')
    assert r.returncode == 0, r.stderr
    return r.stdout


def main():
    checks = 0
    # 1. the published notebook (blanks): no praise anywhere
    blank = HELPER + '\n' + '\n'.join(predict_cell(s, c) for s, c, _ in PREDICT) + '\n' + '\n'.join(write_cell(n, cs) for _, n, _, cs in WRITE)
    o = run(blank)
    assert 'Right!' not in o and 'All correct' not in o and o.count('Write') == len(PREDICT) + len(WRITE), o
    checks += 1
    # 2. the model answers: every check praises; and a wrong guess is caught
    model = HELPER + '\n'
    for s, c, _ in PREDICT:
        ns = {}
        exec(s, ns)
        model += predict_cell(s, c, repr(bool(eval(c, ns)))) + '\n'
    model += '\n'.join(write_cell(n, cs, a.replace('"', "'")) for _, n, a, cs in WRITE)
    o = run(model)
    assert o.count('Right!') == len(PREDICT) and o.count('All correct') == len(WRITE), o
    checks += len(PREDICT) + len(WRITE)
    o = run(HELPER + '\n' + predict_cell('x = -5', 'x > 0', 'True') + '\n' + write_cell('n', [(4, True), (7, False)], 'n % 2 == 1'))
    assert 'Not this time' in o and 'should be' in o, o
    checks += 1
    # the "x == 1 or 2" item: its value is 2, which counts as true; the guess True must be accepted as "Right"
    assert (7 == 1 or 2) == 2 and bool(7 == 1 or 2)
    for head, prog, vals, want, _ in PROGS:
        o = run(ECHO.format(vals=vals) + prog)
        assert want in o, (head, o)
        checks += 1
    cells = [cell('markdown', '# Notebook 9: Conditions\n\n*Computer Science with Python, CBSE Class XI · Chapter 9.* '
                              'Run each cell with **Shift + Enter**. Part 1: predict, then run. Part 2: write a condition '
                              'and let the notebook test it on several values. Part 3: the chapter\'s programs, to change '
                              'and run again. Use **File → Save a copy in Drive** to keep your work.'),
             cell('code', HELPER),
             cell('markdown', '## Part 1: I predict True or False\n\nRead the condition, decide **True** or **False**, write it '
                              'after `my_guess =`, then run the cell. Do not run first!')]
    for k, (s, c, hint) in enumerate(PREDICT, 1):
        cells.append(cell('markdown', f'**{k}.** Is `{c}` true when `{s}`?'))
        cells.append(cell('code', predict_cell(s, c)))
        cells.append(cell('markdown', f'*Hint, after you have run it:* {hint}'))
    cells.append(cell('markdown', '## Part 2: write the condition\n\nWrite the condition **between the quotes** (use single '
                                  'quotes `\'` for a character inside it, such as `\'0\' <= ch <= \'9\'`), then run the cell. '
                                  'The notebook tries it on several values and tells you which ones it gets wrong.'))
    for k, (task, name, _, cs) in enumerate(WRITE, 1):
        cells.append(cell('markdown', f'**{k}.** {task}'))
        cells.append(cell('code', write_cell(name, cs)))
    cells.append(cell('markdown', '## Part 3: the chapter\'s programs\n\nRun each program, type the values the book uses, and '
                                  'compare. Then try the **Modify** idea under it.'))
    for head, prog, vals, want, modify in PROGS:
        cells.append(cell('markdown', f'### {head}\n\nThe book types: ' + ', '.join(vals) + '.'))
        cells.append(cell('code', prog))
        cells.append(cell('markdown', f'**Modify:** {modify}'))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    PAGE.write_text(
        '# Practice: conditions notebook\n\n*Chapter 9 · Practice. Predict, write and run conditions in your browser. The '
        'notebook opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your '
        'work. Every cell was run before the notebook was published: with the blanks (nothing is praised) and with the '
        'model answers (every check passes).*\n\n'
        '**[Open "Notebook 9: Conditions" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch09-conditionals.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **I predict:** {len(PREDICT)} conditions; write True or False, then run |\n'
        f'| 2 | **Write the condition:** {len(WRITE)} tasks; the notebook tests your condition on several values |\n'
        f'| 3 | **Programs:** {len(PROGS)} programs of the chapter, each with a Modify idea |\n\n'
        'To watch a program run box by box instead, use [Which branch runs?](see-it-which-branch-runs.md).\n', encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks} checks')


if __name__ == '__main__':
    main()
