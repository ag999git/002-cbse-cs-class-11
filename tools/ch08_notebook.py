"""Chapter 8: the programs notebook (1 Dec 2026). Section 8.8 of the book (which until then was section 7.10 of Chapter 7)
says "a Colab notebook to run them". Chapter 7's notebook (QR 0712, notebooks/ch07-types-input-conversion.ipynb) is about
types, input and conversion and stays with Chapter 7; this notebook holds the six programs of 8.8 and the two programs
that Chapter 7 printed until v15 (commission, petrol), each followed by a "Modify" idea.
Every program is RUN here with the values of the book's run before the notebook is written (input() answered by those
values); the output must contain the values the book prints.
  notebooks/ch08-programs.ipynb
  book/unit-2/008-ch08-operators-and-expressions/practice-colab-notebook.md
Run from the repository root:  python tools/ch08_notebook.py"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NB = ROOT / 'notebooks' / 'ch08-programs.ipynb'
PAGE = ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions' / 'practice-colab-notebook.md'
ECHO = ('import builtins\n_vals = iter({vals!r})\n'
        'def _inp(prompt=""):\n    v = next(_vals)\n    print(prompt + v)\n    return v\n'
        'builtins.input = _inp\n')

# (heading, program, typed values, what the run must show, Modify idea)
PROGS = [
    ('Program 1: the bill (section 8.8)',
     'price = float(input("Price: "))\nqty = int(input("How many: "))\nd = float(input("Discount %: "))\n'
     'gst = float(input("GST %: "))\ntotal = price * qty * (1 - d / 100)\ntotal *= 1 + gst / 100\n'
     'print("Total:", round(total, 2))\nprint("Free delivery:", total > 999)',
     ['499', '2', '10', '18'], ['Total: 1059.88', 'Free delivery: True'],
     'Remove the brackets in line 5 and run it again. Why does the total change so much?'),
    ('Program 2: simple and compound interest',
     'p = float(input("Principal: "))\nr = float(input("Rate (% per year): "))\nt = int(input("Years: "))\n'
     'si = p * r * t / 100\na = p * (1 + r / 100) ** t\nprint("Simple interest:", round(si, 2))\n'
     'print("Compound interest:", round(a - p, 2))',
     ['10000', '8', '3'], ['Simple interest: 2400.0', 'Compound interest: 2597.12'],
     'Try 10 years instead of 3. How much larger is compound interest now?'),
    ('Program 3: Celsius to Fahrenheit',
     'c = float(input("Temperature in °C: "))\nf = c * 9 / 5 + 32\nprint(c, "°C is", f, "°F")',
     ['37'], ['37.0 °C is 98.6 °F'],
     'Try −40. What is special about the answer?'),
    ('Program 4: balls into overs',
     'total_balls = int(input("Balls: "))\novers = total_balls // 6  # whole overs\n'
     'left_balls = total_balls % 6  # balls left\nprint(overs, "overs and", left_balls, "balls")',
     ['125'], ['20 overs and 5 balls'],
     'Change it to turn minutes into hours and minutes (60 instead of 6).'),
    ('Program 5: the digits of a three-digit number',
     'n = int(input("Number: "))\nh = n // 100  # hundreds digit\nt = n // 10 % 10  # tens digit\n'
     'u = n % 10  # units digit\nprint(h, t, u, "sum:", h + t + u)',
     ['472'], ['4 7 2 sum: 13'],
     'Write the tens digit another way: n % 100 // 10. Do both give the same digit?'),
    ('Program 6: swapping two values',
     'a = input("First: ")\nb = input("Second: ")\nprint("Before:", a, b)\na, b = b, a\nprint("After:", a, b)',
     ['Alice', 'Bob'], ['Before: Alice Bob', 'After: Bob Alice'],
     'Swap them with a third name instead: temp = a, then a = b, then b = temp.'),
    ("More: a staff member's commission",
     'name = input("Name: ")\namount = float(input("Sales amount (Rs): "))\ncommission = amount * 3 / 100\n'
     'print(name, "earns Rs", round(commission, 2))',
     ['Alice', '48250.75'], ['Alice earns Rs 1447.52'],
     'Print the commission without round(). How many digits do you see?'),
    ('More: the cost of petrol for a trip',
     'd = float(input("Distance (km): "))\nm = float(input("Mileage (km/litre): "))\n'
     'price = float(input("Price (Rs/litre): "))\nlitres = d / m\ncost = litres * price\n'
     'print("Petrol needed:", litres, "litres")\nprint("Cost: Rs", round(cost, 2))',
     ['450', '18', '104.5'], ['Petrol needed: 25.0 litres', 'Cost: Rs 2612.5'],
     'Split the cost among 4 friends: add a line that divides it and rounds to the paisa.'),
]

checks = 0
for head, prog, vals, want, _ in PROGS:
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', ECHO.format(vals=vals) + prog], capture_output=True, text=True,
                       encoding='utf-8')
    assert r.returncode == 0, (head, r.stderr)
    for w in want:
        assert w in r.stdout, (head, w, r.stdout)
        checks += 1


def cell(kind, text):
    lines = text.split('\n')
    src = [l + '\n' for l in lines[:-1]] + [lines[-1]]
    c = {'cell_type': kind, 'metadata': {}, 'source': src}
    if kind == 'code':
        c.update({'execution_count': None, 'outputs': []})
    return c


cells = [cell('markdown', '# Notebook 8: Input, process, output\n\n*Computer Science with Python, CBSE Class XI · '
                          'Chapter 8, section 8.8.* Run each program with **Shift + Enter**, type the values when a box '
                          'appears, and compare with the run in the book. Then try the **Modify** idea under it: change '
                          'the program and run it again; nothing can break. Use **File → Save a copy in Drive** to keep '
                          'your work.')]
for head, prog, vals, want, modify in PROGS:
    cells.append(cell('markdown', f'## {head}\n\nThe book\'s run types: ' + ', '.join(vals) + '.'))
    cells.append(cell('code', prog))
    cells.append(cell('markdown', f'**Modify:** {modify}'))
nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                   'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

rows = '\n'.join(f'| {k} | {h} |' for k, (h, *_rest) in enumerate(PROGS, 1))
PAGE.write_text(
    '# Practice: programs notebook\n\n*Chapter 8 · Practice. Run the programs of section 8.8 in your browser. The notebook '
    'opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your work. Every '
    'program was run with the values of the book before the notebook was published.*\n\n'
    '**[Open "Notebook 8: Input, process, output" in Colab](https://colab.research.google.com/github/ag999git/'
    '002-cbse-cs-class-11/blob/main/notebooks/ch08-programs.ipynb)**\n\n'
    '| No. | Program |\n|:-:|---|\n' + rows + '\n\n'
    'Each program is followed by a **Modify** idea. For practice with types, `input()` and conversion, use '
    '[Chapter 7\'s notebook](../007-ch07-data-types-input-output/practice-colab-notebook.md).\n', encoding='utf-8')
print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks} checks')
