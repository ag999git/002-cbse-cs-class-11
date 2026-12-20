"""Chapter 10: the loops notebook (3 Dec 2026; online plan ch10-online-plan-v4-1.md, O18: "predict the number of
iterations"), built as Chapter 9's (tools/ch09_notebook.py).
Part 1: "I predict": the reader writes how many iterations a loop makes; a counter inside the loop checks it.
Part 2: write the range: the reader writes a range() as text; a helper compares its values with the ones wanted.
Part 3: the chapter's programs, each with a Modify idea.
The notebook is RUN here twice before it is written: with the blanks as published (no "Right!" and no "Correct" may
appear) and with the model answers filled in (every check must say so). Program cells are run with typed values.
  notebooks/ch10-loops.ipynb
  book/unit-2/010-ch10-loops/practice-colab-notebook.md
Run from the repository root:  python tools/ch10_notebook.py"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / 'notebooks' / 'ch10-loops.ipynb'
PAGE = ROOT / 'book' / 'unit-2' / '010-ch10-loops' / 'practice-colab-notebook.md'

HELPER = '''# Run this cell first (Shift + Enter). It makes the checks below; you need not read it.
def check_count(guess, count):
    if guess is None:
        print("Write a number after my_guess =, then run the cell again.")
    elif guess == count:
        print("Right!", count, "iterations.")
    else:
        print("Not this time: the loop made", count, "iterations. Read the hint, then try the next one.")

def check_range(text, wanted):
    if text.strip() in ("", "____"):
        print("Write your range between the quotes, then run the cell again.")
        return
    got = list(eval(text))
    if got == wanted:
        print("Correct:", got)
    else:
        print("Your range gives", got, "but the values wanted are", wanted)'''

# (the loop, with `count = count + 1` in its body; hint)
PREDICT = [
    ('for i in range(7):\n    count = count + 1', '0 to 6: seven values.'),
    ('for i in range(3, 10):\n    count = count + 1', '3 to 9: seven values.'),
    ('for i in range(0, 20, 5):\n    count = count + 1', '0, 5, 10, 15.'),
    ('for i in range(10, 0, -2):\n    count = count + 1', '10, 8, 6, 4, 2.'),
    ('for i in range(5, 5):\n    count = count + 1', 'Start equals stop: an empty range.'),
    ('n = 1\nwhile n < 100:\n    n = n * 3\n    count = count + 1', '1 → 3 → 9 → 27 → 81 → 243: five multiplications.'),
    ('n = 4721\nwhile n > 0:\n    n = n // 10\n    count = count + 1', 'One iteration per digit.'),
    ('x = 50\nwhile x < 10:\n    x = x + 1\n    count = count + 1', 'The test is false at the start.'),
    ('for ch in "PYTHON":\n    count = count + 1', 'One per character.'),
    ('for i in range(4):\n    for j in range(3):\n        count = count + 1', '4 × 3.'),
    ('for i in range(1, 20):\n    if i % 6 == 0:\n        break\n    count = count + 1', 'The loop stops at 6, before counting it.'),
    ('for i in range(1, 11):\n    if i % 2 == 0:\n        continue\n    count = count + 1', 'Only the odd numbers are counted.'),
]

# (task, model answer, wanted values)
WRITE = [
    ('The numbers 0 to 9.', 'range(10)', list(range(10))),
    ('The numbers 1 to 10.', 'range(1, 11)', list(range(1, 11))),
    ('The odd numbers 1 to 15.', 'range(1, 16, 2)', list(range(1, 16, 2))),
    ('10, 20, 30, …, 100.', 'range(10, 101, 10)', list(range(10, 101, 10))),
    ('10, 9, 8, …, 1.', 'range(10, 0, -1)', list(range(10, 0, -1))),
    ('−5, −4, …, 5.', 'range(-5, 6)', list(range(-5, 6))),
    ('20, 15, 10, 5, 0.', 'range(20, -1, -5)', list(range(20, -1, -5))),
]

PROGS = [
    ('day.py (section 10.2)', 'total = 0\ncount = 0\nbill = float(input("Bill: "))\nwhile bill != 0:\n    total = total + bill\n'
     '    count = count + 1\n    bill = float(input("Bill: "))\nprint("Bills:", count, "Total:", total)\nif count > 0:\n'
     '    print("Average:", total / count)', ['450', '1200', '799.5', '0'], 'Average: 816.5',
     'Also print the largest bill: keep a `big` that starts at the first bill.'),
    ('factorial.py (section 10.3)', 'n = int(input("n: "))\nif n < 0:\n    print("Negative: no factorial")\nelse:\n    fact = 1\n    i = 1\n    while i <= n:\n        fact = fact * i\n        i = i + 1\n'
     '    print("Factorial:", fact)', ['5'], 'Factorial: 120', 'Rewrite the loop with `for i in range(1, n + 1):` and check -3, 0, 1 and 10.'),
    ('prime.py (section 10.9)', 'n = int(input("Number: "))\nif n < 2:\n    print(n, "is neither")\nelse:\n    prime = True\n'
     '    d = 2\n    while d * d <= n:\n        if n % d == 0:\n            prime = False\n            break\n        d = d + 1\n'
     '    if prime:\n        print(n, "is prime")\n    else:\n        print(n, "is composite")', ['91'], '91 is composite',
     'Count how many divisors are tried (add a counter) for 97 and for 91.'),
    ('Pattern 1 (section 10.8)', 'for r in range(1, 6):\n    for c in range(r):\n        print("*", end="")\n    print()', [], '*****',
     'Make it print the triangle upside down (5 stars first).'),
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


def predict_cell(loop, guess='None'):
    return f'my_guess = {guess}   # how many iterations? write a number here, then run\ncount = 0\n{loop}\ncheck_count(my_guess, count)'


def write_cell(wanted, answer='____'):
    return f'my_range = "{answer}"   # write the range between the quotes\ncheck_range(my_range, {wanted!r})'


def run(src):
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], capture_output=True, text=True, encoding='utf-8')
    assert r.returncode == 0, r.stderr
    return r.stdout


def count_of(loop):
    ns = {'count': 0}
    exec(loop, ns)
    return ns['count']


def main():
    checks = 0
    blank = HELPER + '\n' + '\n'.join(predict_cell(p) for p, _ in PREDICT) + '\n' + '\n'.join(write_cell(w) for _, _, w in WRITE)
    o = run(blank)
    assert 'Right!' not in o and 'Correct' not in o and o.count('Write') == len(PREDICT) + len(WRITE), o
    checks += 1
    model = HELPER + '\n' + '\n'.join(predict_cell(p, str(count_of(p))) for p, _ in PREDICT) + '\n' + \
        '\n'.join(write_cell(w, a) for _, a, w in WRITE)
    o = run(model)
    assert o.count('Right!') == len(PREDICT) and o.count('Correct') == len(WRITE), o
    checks += len(PREDICT) + len(WRITE)
    o = run(HELPER + '\n' + predict_cell(PREDICT[0][0], '6') + '\n' + write_cell(list(range(1, 11)), 'range(1, 10)'))
    assert 'Not this time' in o and 'but the values wanted are' in o, o
    checks += 1
    assert [count_of(p) for p, _ in PREDICT] == [7, 7, 4, 5, 0, 5, 4, 0, 6, 12, 5, 5]
    for head, prog, vals, want, _ in PROGS:
        o = run(ECHO.format(vals=vals) + prog)
        assert want in o, (head, o)
        checks += 1
    cells = [cell('markdown', '# Notebook 10: Loops\n\n*Computer Science with Python, CBSE Class XI · Chapter 10.* Run each '
                              'cell with **Shift + Enter**. Part 1: predict how many iterations a loop makes, then run. Part 2: '
                              'write a range and let the notebook check its values. Part 3: the chapter\'s programs, to change '
                              'and run again. Use **File → Save a copy in Drive** to keep your work.'),
             cell('code', HELPER),
             cell('markdown', '## Part 1: how many iterations?\n\nEach loop adds 1 to `count` in every iteration. Decide how many '
                              'iterations it makes, write the number after `my_guess =`, then run the cell. Do not run first!')]
    for k, (p, hint) in enumerate(PREDICT, 1):
        cells.append(cell('markdown', f'**{k}.**'))
        cells.append(cell('code', predict_cell(p)))
        cells.append(cell('markdown', f'*Hint, after you have run it:* {hint}'))
    cells.append(cell('markdown', '## Part 2: write the range\n\nWrite a `range(…)` **between the quotes** that gives exactly the '
                                  'values asked for, then run the cell.'))
    for k, (task, _, w) in enumerate(WRITE, 1):
        cells.append(cell('markdown', f'**{k}.** {task}'))
        cells.append(cell('code', write_cell(w)))
    cells.append(cell('markdown', '## Part 3: the chapter\'s programs\n\nRun each program, type the values the book uses, and '
                                  'compare. Then try the **Modify** idea under it.'))
    for head, prog, vals, want, modify in PROGS:
        cells.append(cell('markdown', f'### {head}\n\n' + ('The book types: ' + ', '.join(vals) + '.' if vals else 'It reads nothing.')))
        cells.append(cell('code', prog))
        cells.append(cell('markdown', f'**Modify:** {modify}'))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    PAGE.write_text(
        '# Practice: loops notebook\n\n*Chapter 10 · Practice. Predict, write and run loops in your browser. The notebook opens '
        'in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your work. Every cell was '
        'run before the notebook was published: with the blanks (nothing is praised) and with the model answers (every check '
        'passes).*\n\n'
        '**[Open "Notebook 10: Loops" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch10-loops.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **How many iterations?** {len(PREDICT)} loops; write the number, then run |\n'
        f'| 2 | **Write the range:** {len(WRITE)} tasks; the notebook checks the values of your range |\n'
        f'| 3 | **Programs:** {len(PROGS)} programs of the chapter, each with a Modify idea |\n\n'
        'To watch a program run box by box instead, use [Watch the loop](see-it-watch-the-loop.md).\n', encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks} checks')


if __name__ == '__main__':
    main()
