"""Chapter 7 online page 0711 "Ten more programs" (30 Nov 2026; online plan ch07-online-plan-v9-1.md, O3; benchmark BM6).
Ten input-process-output programs in modern settings, each as numbered steps and a flowchart with the same numbers
(50-tools/flow_layout + algo_lib: drawn, checked for crossings, run), the program as a student writes it (with
prompts), and a run made by Python with the typed values echoed after the prompts, as IDLE shows them.
For every program the values printed by the flowchart are asserted to be the values printed by the program.
Run from the repository root:  python tools/ch07_programs.py"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
sys.path.insert(0, str(PROJECT / '50-tools'))
from flow_layout import make  # noqa: E402

D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07'
IMG.mkdir(parents=True, exist_ok=True)
REL = '../../assets/images/ch07'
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
     'The brackets make Python add the three marks before it divides (Chapter 8).'),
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
    t = ('# Practice: ten more programs\n\n*Chapter 7 · Practice. Section 7.10 shows four complete programs. Here are ten '
         'more, in the same three parts: input, process, output. Each is shown as numbered steps, as a flowchart with '
         'the same numbers (section 5.4), as a program, and as a run. Cover the run, predict it, then check.*\n\n')
    t += '| No. | Program | Reads | Shows |\n|:-:|---|---|---|\n'
    rows, body = [], ''
    for i, (name, title, setting, steps, types, prog, vals, note) in enumerate(P, 1):
        typed = [conv(v, types[k]) for k, v in zip([x for s in steps if s[0] == 'in' for x in s[1]], vals)]
        a = make(f'c07-prog-{name}', title, steps, types=types)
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


if __name__ == '__main__':
    main()
