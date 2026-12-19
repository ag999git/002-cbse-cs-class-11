"""Chapter 8 online pages for section 8.8, complete programs (moved from Chapter 7 on 1 Dec 2026: the book's section 7.10
became 8.8 of Chapter 8 v3; Anurag "54 Ch8-4" option 1; this file was tools/ch07_programs.py).
  practice-ten-more-programs.md   QR 0711 "Ten more programs" (online plan ch07-online-plan-v9-1.md, O3; benchmark BM6)
  more-8-8-programs.md            QR 0720 (the section page): the flowcharts of Programs 2 to 5 of 8.8, drawn, tested
                                  and run; two programs that were printed in Chapter 7 (commission, petrol); Chapter
                                  7's Q14 (the total cost, with its trace); links to the programs notebook
Earlier text of this docstring:
Ten input-process-output programs in modern settings, each as numbered steps and a flowchart with the same numbers
(50-tools/flow_layout + algo_lib: drawn, checked for crossings, run), the program as a student writes it (with
prompts), and a run made by Python with the typed values echoed after the prompts, as IDLE shows them.
For every program the values printed by the flowchart are asserted to be the values printed by the program.
Run from the repository root:  python tools/ch08_programs.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
sys.path.insert(0, str(PROJECT / '50-tools'))
from flow_layout import make  # noqa: E402

D = ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch08'
IMG.mkdir(parents=True, exist_ok=True)
REL = '../../assets/images/ch08'
PYV = sys.version.split()[0]
checks = 0

ECHO = ('import builtins\n_vals = iter({vals!r})\n'
        'def _inp(prompt=""):\n    v = next(_vals)\n    print(prompt + v)\n    return v\n'
        'builtins.input = _inp\n')


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def run_echo(src, vals):
    r = subprocess.run([sys.executable, '-I', '-c', ECHO.format(vals=list(vals)) + src], capture_output=True, text=True,
                       encoding='utf-8')
    ok(r.returncode == 0, r.stderr)
    return r.stdout


# (file name, title, the setting, steps text, flowchart steps, types, the program, typed values, a line of explanation)
P = [
    ('gst-bill', 'A bill with GST',
     'A clothing store adds GST to the price of what you buy. Read the price of one item, how many you buy and the GST '
     'rate in per cent; show the total to the paisa.',
     [('in', ['price', 'qty', 'gst'], {'text': 'Input price,\nqty, gst'}),
      ('do', 'total = price * qty * (1 + gst / 100)', {'text': 'total = price × qty\n× (1 + gst ÷ 100)'}),
      ('out', 'round(total, 2)', {'text': 'Print total,\nto the paisa'})],
     {'price': 'float', 'qty': 'int', 'gst': 'float'},
     'price = float(input("Price of one item (Rs): "))\nqty = int(input("How many: "))\n'
     'gst = float(input("GST (%): "))\ntotal = price * qty * (1 + gst / 100)\nprint("Total: Rs", round(total, 2))',
     ['499', '2', '18'],
     'The price and the GST rate may have a point, so `float()`; a number of items is whole, so `int()`. '
     '1 + gst ÷ 100 turns 18% into 1.18.'),
    ('data-pack', 'A mobile data pack',
     'A data pack gives a fixed amount of data every day. Read the data per day (GB) and the number of days; show the '
     'total data of the pack.',
     [('in', ['per_day', 'days'], {'text': 'Input per_day,\ndays'}),
      ('do', 'total = per_day * days', {'text': 'total = per_day\n× days'}),
      ('out', 'total', {'text': 'Print total'})],
     {'per_day': 'float', 'days': 'int'},
     'per_day = float(input("Data per day (GB): "))\ndays = int(input("Days: "))\ntotal = per_day * days\n'
     'print("Total data:", total, "GB")',
     ['1.5', '28'],
     'A float times an int gives a float, so the total shows a point: 42.0.'),
    ('cab-fare', 'A cab fare',
     'A cab app charges a fixed base fare and then a rate for every kilometre. Read the base fare, the rate and the '
     'distance; show the fare.',
     [('in', ['base', 'rate', 'km'], {'text': 'Input base,\nrate, km'}),
      ('do', 'fare = base + rate * km', {'text': 'fare = base\n+ rate × km'}),
      ('out', 'round(fare, 2)', {'text': 'Print fare'})],
     {'base': 'float', 'rate': 'float', 'km': 'float'},
     'base = float(input("Base fare (Rs): "))\nrate = float(input("Rate per km (Rs): "))\n'
     'km = float(input("Distance (km): "))\nfare = base + rate * km\nprint("Fare: Rs", round(fare, 2))',
     ['50', '12.5', '14.2'],
     'Python multiplies before it adds (Chapter 8), so `base + rate * km` adds the base fare to the cost of the '
     'kilometres.'),
    ('km-to-miles', 'Kilometres to miles',
     'A running app shows distance in kilometres; a friend abroad asks for miles. One kilometre is 0.621371 mile.',
     [('in', ['km'], {'text': 'Input km'}),
      ('do', 'miles = km * 0.621371', {'text': 'miles = km\n× 0.621371'}),
      ('out', 'round(miles, 2)', {'text': 'Print miles'})],
     {'km': 'float'},
     'km = float(input("Distance (km): "))\nmiles = km * 0.621371\nprint("Miles:", round(miles, 2))',
     ['21.1'],
     'A half marathon is 21.1 km; rounded to two places, it is 13.11 miles.'),
    ('phone-storage', "A phone's storage",
     'Read how much of a phone\'s storage is used and how much it has in all (both in GB); show the free space and the '
     'percentage used.',
     [('in', ['used', 'size'], {'text': 'Input used,\nsize'}),
      ('do', 'free = size - used; pct = used / size * 100', {'text': 'free = size − used\npct = used ÷ size × 100'}),
      ('out', 'round(free, 1)', {'text': 'Print free'}),
      ('out', 'round(pct, 1)', {'text': 'Print pct'})],
     {'used': 'float', 'size': 'float'},
     'used = float(input("Used (GB): "))\nsize = float(input("Storage (GB): "))\nfree = size - used\n'
     'pct = used / size * 100\nprint("Free:", round(free, 1), "GB")\nprint("Used:", round(pct, 1), "%")',
     ['97.4', '128'],
     'One process box may hold two steps; the program writes them on two lines.'),
    ('recipe', 'A recipe for more people',
     'A recipe app gives the grams of an ingredient for 4 people. Read the grams and the number of people you are '
     'cooking for; show the grams you need.',
     [('in', ['grams', 'people'], {'text': 'Input grams,\npeople'}),
      ('do', 'need = grams * people / 4', {'text': 'need = grams\n× people ÷ 4'}),
      ('out', 'round(need)', {'text': 'Print need'})],
     {'grams': 'float', 'people': 'int'},
     'grams = float(input("Grams for 4 people: "))\npeople = int(input("People: "))\nneed = grams * people / 4\n'
     'print("You need", round(need), "g")',
     ['250', '6'],
     '`round()` with one argument gives a whole number of grams (section 7.1).'),
    ('split-bill', 'A fuel bill split among friends',
     'Friends share the petrol bill of a trip equally. Read the bill and the number of friends; show each share to the '
     'paisa.',
     [('in', ['bill', 'friends'], {'text': 'Input bill,\nfriends'}),
      ('do', 'share = bill / friends', {'text': 'share = bill\n÷ friends'}),
      ('out', 'round(share, 2)', {'text': 'Print share'})],
     {'bill': 'float', 'friends': 'int'},
     'bill = float(input("Petrol bill (Rs): "))\nfriends = int(input("Friends: "))\nshare = bill / friends\n'
     'print("Each pays Rs", round(share, 2))',
     ['2612.5', '3'],
     '2612.5 ÷ 3 never ends (870.8333…), so the share is rounded to the paisa: 870.83.'),
    ('swap', 'Swap two values',
     'Read two names; swap them, so that the first name now holds the second value and the second name the first; '
     'show both before and after.',
     [('in', ['a', 'b'], 'str', {'text': 'Input a, b'}),
      ('out', 'a + " " + b', {'text': 'Print a, b'}),
      ('do', 'a, b = b, a', {'text': 'a, b = b, a'}),
      ('out', 'a + " " + b', {'text': 'Print a, b'})],
     {'a': 'str', 'b': 'str'},
     'a = input("First: ")\nb = input("Second: ")\nprint("Before:", a, b)\na, b = b, a\nprint("After:", a, b)',
     ['Alice', 'Bob'],
     '`a, b = b, a` works out the right side first, both values, and only then ties the names (section 6.7).'),
    ('average', 'The average of three tests',
     'Read the marks of three unit tests; show their average to two places.',
     [('in', ['t1', 't2', 't3'], {'text': 'Input t1,\nt2, t3'}),
      ('do', 'avg = (t1 + t2 + t3) / 3', {'text': 'avg = (t1 + t2\n+ t3) ÷ 3'}),
      ('out', 'round(avg, 2)', {'text': 'Print avg'})],
     {'t1': 'float', 't2': 'float', 't3': 'float'},
     't1 = float(input("Test 1: "))\nt2 = float(input("Test 2: "))\nt3 = float(input("Test 3: "))\n'
     'avg = (t1 + t2 + t3) / 3\nprint("Average:", round(avg, 2))',
     ['18', '22.5', '20'],
     'The brackets make Python add the three marks before it divides (section 8.7).'),
    ('download', 'Time to download a file',
     'A file of a given size (MB, megabytes) downloads at a given speed (Mbps, megabits per second). One byte is 8 bits '
     '(Chapter 1). Show the time in seconds.',
     [('in', ['size', 'speed'], {'text': 'Input size,\nspeed'}),
      ('do', 'secs = size * 8 / speed', {'text': 'secs = size × 8\n÷ speed'}),
      ('out', 'round(secs, 1)', {'text': 'Print secs'})],
     {'size': 'float', 'speed': 'float'},
     'size = float(input("File size (MB): "))\nspeed = float(input("Speed (Mbps): "))\nsecs = size * 8 / speed\n'
     'print("Time:", round(secs, 1), "seconds")',
     ['750', '40'],
     'The size is in bytes and the speed in bits, so the size is multiplied by 8 first.'),
]


def numbered(a):
    out = []
    for nd in sorted(a.nodes, key=lambda n: n.num):
        t = nd.text.replace('\n', ' ')
        out.append(f'{nd.num}. {t}' + ('' if t.endswith('.') else '.'))
    return '\n'.join(out)


def conv(v, t):
    return {'float': float, 'int': int, 'str': str}[t](v)


def main():
    t = ('# Practice: ten more programs\n\n*Chapter 8 · Practice. Section 8.8 shows six complete programs. Here are ten '
         'more, in the same three parts: input, process, output. Each is shown as numbered steps, as a flowchart with '
         'the same numbers (section 5.4), as a program, and as a run. Cover the run, predict it, then check.*\n\n')
    t += '| No. | Program | Reads | Shows |\n|:-:|---|---|---|\n'
    rows, body = [], ''
    for i, (name, title, setting, steps, types, prog, vals, note) in enumerate(P, 1):
        typed = [conv(v, types[k]) for k, v in zip([x for s in steps if s[0] == 'in' for x in s[1]], vals)]
        a = make(f'c08-prog-{name}', title, steps, types=types)
        got, _ = a.run(typed)
        ok(a.run_python(typed) == got, name)
        img, w, h = a.draw(IMG)
        run = run_echo(prog, vals)
        shown = run.strip().split('\n')[len(vals):]
        for g in got:
            ok(any(g in line.split() or g == ' '.join(line.split()[1:]) for line in shown), (name, g, shown))
        reads = ', '.join(x for s in steps if s[0] == 'in' for x in s[1])
        shows = [s[-1]['text'].replace('\n', ' ').replace('Print ', '') for s in steps if s[0] == 'out']
        shows = f'{shows[0]} (before and after)' if len(shows) > 1 and len(set(shows)) == 1 else '; '.join(shows)
        rows.append(f'| {i} | [{title}](#{i}-{title.lower().replace(" ", "-").replace(chr(39), "")}) | {reads} | {shows} |')
        width = min(560, int(w * 96 * 1.3))
        body += (f'## {i}. {title}\n\n{setting}\n\n<div class="grid" markdown>\n\n{numbered(a)}\n\n'
                 f'![{title}: the flowchart]({REL}/{img.name}){{ width="{width}" }}\n\n</div>\n\n'
                 f'```python\n{prog}\n```\n\n*A run (the typed values are shown after the prompts):*\n\n'
                 f'```text\n{run.rstrip()}\n```\n\n{note}\n\n')
    t += '\n'.join(rows) + '\n\n' + body
    t += f'---\n\n*Every flowchart was drawn and run by program, and every run made by Python {PYV}.*\n'
    (D / 'practice-ten-more-programs.md').write_text(t, encoding='utf-8')
    print(f'wrote practice-ten-more-programs.md; {checks} checks')
    section_page()


# ---------------------------------------------------------------- the section page of 8.8 (QR 0720)
# The flowcharts of Programs 2 to 5 of the printed section 8.8: the boxes have the numbers of the printed steps
# (1 Start, 2 Input, 3 Process, 4 Output, 5 Stop); each is tested with the values of the printed run.
FLOWS = [
    ('interest', 'Program 2: simple and compound interest',
     [('in', ['p', 'r', 't'], {'text': 'Input p, r, t'}),
      ('do', 'si = p * r * t / 100; a = p * (1 + r / 100) ** t', {'text': 'si = p × r × t\n÷ 100\na = p × (1 + r\n÷ 100) ** t'}),
      ('out', 'str(round(si, 2)) + " " + str(round(a - p, 2))', {'text': 'Print si and a − p,\nto the paisa'})],
     {'p': 'float', 'r': 'float', 't': 'int'}, [10000.0, 8.0, 3], ['2400.0 2597.12']),
    ('celsius', 'Program 3: Celsius to Fahrenheit',
     [('in', ['c'], {'text': 'Input c'}),
      ('do', 'f = c * 9 / 5 + 32', {'text': 'f = c × 9 ÷ 5 + 32'}),
      ('out', 'f', {'text': 'Print f'})],
     {'c': 'float'}, [37.0], ['98.6']),
    ('overs', 'Program 4: balls into overs',
     [('in', ['total_balls'], {'text': 'Input\ntotal_balls'}),
      ('do', 'overs = total_balls // 6; left_balls = total_balls % 6', {'text': 'overs =\ntotal_balls // 6\nleft_balls =\ntotal_balls % 6'}),
      ('out', 'str(overs) + " " + str(left_balls)', {'text': 'Print overs,\nleft_balls'})],
     {'total_balls': 'int'}, [125], ['20 5']),
    ('digits', 'Program 5: the digits of a three-digit number',
     [('in', ['n'], {'text': 'Input n'}),
      ('do', 'h = n // 100; t = n // 10 % 10; u = n % 10; total = h + t + u',
       {'text': 'h = n // 100\nt = n // 10 % 10\nu = n % 10\ntotal = h + t + u'}),
      ('out', 'str(h) + " " + str(t) + " " + str(u) + " " + str(total)', {'text': 'Print h, t, u\nand total'})],
     {'n': 'int'}, [472], ['4 7 2 13']),
]

# Two programs that Chapter 7 printed until v15 (section 7.10); the text is the book's, the runs are Python's.
MORE = [
    ('commission', "A staff member's commission",
     "The store's owner pays each member of her sales staff a **commission** of 3% of their sales amount. Read a name "
     'and a sales amount; show the commission, to the paisa.',
     [('in', ['name', 'amount'], {'text': 'Input name,\namount'}),
      ('do', 'commission = amount * 3 / 100', {'text': 'commission =\namount × 3 ÷ 100'}),
      ('out', 'round(commission, 2)', {'text': 'Print name and\ncommission'})],
     {'name': 'str', 'amount': 'float'},
     'name = input("Name: ")\namount = float(input("Sales amount (Rs): "))\ncommission = amount * 3 / 100\n'
     'print(name, "earns Rs", round(commission, 2))',
     ['Alice', '48250.75'],
     'The name is text, so it stays a string; the amount may have paise, so `float()`. 48250.75 × 3 ÷ 100 is 1447.5225, '
     'rounded to the paisa: 1447.52. Why round? A float result may carry tiny errors in its last digits (section 7.3), and '
     'nobody is paid in fractions of a paisa.'),
    ('petrol', 'The cost of petrol for a trip',
     "A maps app knows the distance; you know your car's mileage (kilometres per litre) and today's price of petrol. How "
     'much will the trip cost?',
     [('in', ['d', 'm', 'price'], {'text': 'Input d, m,\nprice'}),
      ('do', 'litres = d / m; cost = litres * price', {'text': 'litres = d ÷ m\ncost = litres × price'}),
      ('out', 'round(cost, 2)', {'text': 'Print litres\nand cost'})],
     {'d': 'float', 'm': 'float', 'price': 'float'},
     'd = float(input("Distance (km): "))\nm = float(input("Mileage (km/litre): "))\nprice = float(input("Price (Rs/litre): "))\n'
     'litres = d / m\ncost = litres * price\nprint("Petrol needed:", litres, "litres")\nprint("Cost: Rs", round(cost, 2))',
     ['450', '18', '104.5'],
     '450 ÷ 18 is 25.0 litres, and 25.0 × 104.5 is 2612.5 rupees.'),
]

Q14 = """## A question with answer: the total cost

**Write a program that reads a price in rupees with paise (such as 499.99) and the number of items bought, and prints
the total cost rounded to paise. Show a run and trace it.** *(4 marks · Write code)*

```python
{prog}
```

*A run (the typed values are shown after the prompts):*

```text
{run}
```

**Answer.** The price may have paise, so it is read with `float(input())`; a number of items is whole, so it is read with
`int(input())`. Line 3 multiplies them. The product is a float, and 499.99 cannot be stored exactly (section 7.3), so
line 4 rounds the total to two places, the paise, before showing it.

| After line | price | qty | total |
|:-:|:-:|:-:|:-:|
| 1 | 499.99 | – | – |
| 2 | 499.99 | 3 | – |
| 3 | 499.99 | 3 | {total} |
"""


def section_page():
    # 19 Dec 2026, book v11 (plan ch08-online-plan-v11-1.md, O-B, O-D, O-H): the page has the three items its printed
    # "Online for 8.8" paragraph names; the flowcharts of Programs 2-5 are printed in v11, and every program of the
    # chapter is drawn on practice-flowcharts-of-the-programs.md (tools/ch08_flow.py); W3 of the book, larger
    import shutil
    w3 = 'c08-w3-swap-third-v10-2.png'
    shutil.copy(ROOT.parent.parent / '01-all-chapters-of-cbse-11' / 'ch08-operators-and-expressions' / 'images' / w3, IMG / w3)
    t = ('# Online for 8.8: complete programs\n\n*Chapter 8 · section 8.8. Three items for the section on complete '
         'programs: more programs, the flowcharts of the programs, and the Colab notebook. (Until 1 Dec 2026 these '
         'programs were section 7.10 of Chapter 7.)*\n\n'
         '| Online page | What you will find |\n|---|---|\n'
         '| [Practice: More programs, below](#practice-more-programs) | A staff member\'s commission and the cost of petrol for a trip, each with its flowchart and a run |\n'
         '| [Practice: Ten more programs](practice-ten-more-programs.md) | Input, process, output: each with its steps, flowchart and run (kilometres to miles is number 4) |\n'
         '| [Practice: Flowcharts of the programs](practice-flowcharts-of-the-programs.md) | Every program of the chapter and of its questions as a flowchart with its line numbers, and what Python does line by line |\n'
         '| [Try it: the Colab notebook](practice-colab-notebook.md) | Run and change the programs of section 8.8 in your browser |\n\n'
         '*The book\'s picture of Program 6, larger:*\n\n'
         f'![The swap with a third name: the value that changes at each line is orange]({REL}/{w3}){{ width="720" }}\n\n')
    for name, title, steps, types, vals, want in FLOWS:      # the printed strips of Programs 2-5 are still tested here
        a = make(f'c08-flow-{name}', title, steps, tests=[(vals, want)], types=types)
        got, _ = a.run(vals)
        ok(got == want, (name, got, want))
        ok(a.run_python(vals) == got, name)
        ok(len(a.nodes) == 5, (name, 'five boxes, as the printed steps'))
    t += '## Practice: More programs\n\n'
    for name, title, setting, steps, types, prog, vals, note in MORE:
        typed = [conv(v, types[k]) for k, v in zip([x for s in steps if s[0] == 'in' for x in s[1]], vals)]
        a = make(f'c08-prog-{name}', title, steps, types=types)
        got, _ = a.run(typed)
        ok(a.run_python(typed) == got, name)
        img, w, h = a.draw(IMG)
        run = run_echo(prog, vals)
        shown = ' '.join(run.split())
        for g in got:
            ok(g in shown.split(), (name, g, shown))
        width = min(560, int(w * 96 * 1.3))
        t += (f'### {title}\n\n{setting}\n\n<div class="grid" markdown>\n\n{numbered(a)}\n\n'
              f'![{title}: the flowchart]({REL}/{img.name}){{ width="{width}" }}\n\n</div>\n\n'
              f'```python\n{prog}\n```\n\n*A run (the typed values are shown after the prompts):*\n\n'
              f'```text\n{run.rstrip()}\n```\n\n{note}\n\n')
    prog = ('price = float(input("Price of one item (Rs): "))\nqty = int(input("Number of items: "))\n'
            'total = price * qty\nprint("Total: Rs", round(total, 2))')
    run = run_echo(prog, ['499.99', '3'])
    ok('Total: Rs 1499.97' in run, run)
    total = 499.99 * 3
    ok(round(total, 2) == 1499.97, total)
    t += Q14.format(prog=prog, run=run.rstrip(), total=round(total, 2))
    t += ('\n## Before Chapter 10\n\nTo control what `print()` writes between its values and at the end, see '
          '[print() with sep and end](../007-ch07-data-types-input-output/before-chapter-10-sep-and-end.md).\n\n'
          f'---\n\n*Every flowchart was drawn, tested and run by program, and every run made by Python {PYV}.*\n')
    (D / 'more-8-8-programs.md').write_text(t, encoding='utf-8')
    print(f'wrote more-8-8-programs.md; {checks} checks in all')


if __name__ == '__main__':
    main()
