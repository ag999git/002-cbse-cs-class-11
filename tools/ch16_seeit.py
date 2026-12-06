"""Chapter 16: the four "See it" pages (5 Dec 2026; online plan ch16-online-plan-v8-1.md, O5, O9, O11, O13; O-B and O-H
approved):
  see-it-import-visualiser.md          five import lines x twelve names to try: the names the program knows, and what
                                       each try gives (value or Python's error), all made by Python
  see-it-random-lab.md                 a dice thrown 600 times with randint(1, 6), randrange(1, 6) and
                                       int(random.random() * 6), for eight seeds: every count made by Python
  see-it-possible-outputs-explorer.md  the eight programs of the 16.6 page: tick options, check, see every output and why
                                       (every output made by running the program for every value; ch16_outputs.py)
  see-it-mean-median-mode.md           a typed list of whole numbers: the page works out the three values itself; its
                                       rule is tested here against Python's statistics on thousands of random lists
Then node runs tools/ch16_page_test.js, which presses every choice of the first three pages and compares what the page
shows with the results made by Python, and runs the fourth page's rule on the random lists.
Run from the repository root:  python tools/ch16_seeit.py"""
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch16_outputs as O  # noqa: E402
from ch16_common import ROOT, checks, head, ok, run, write  # noqa: E402


def script_block(prefix, data, call, controls, cls='ch12-lab'):
    return (f'<div class="{cls}" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':')) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch16Modules.{call}(JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n</script>\n\n')


# ------------------------------------------------------------------ Import visualiser
FORMS = ['import math', 'import math as m', 'from math import sqrt, pi', 'from math import *', 'import math.sqrt']
TRIES = ['math.sqrt(16)', 'm.sqrt(16)', 'sqrt(16)', 'math.pi', 'pi', 'e', 'math.floor(2.5)', 'floor(2.5)',
         'pow(2, 3)', 'math.pow(2, 3)', 'm.pi', 'math']
VIS = r'''
import json
FORMS = %r
TRIES = %r
out = []
for form in FORMS:
    ns = {}
    rec = {'form': form}
    try:
        exec(form, ns)
        rec['error'] = ''
    except Exception as x:
        rec['error'] = type(x).__name__ + ': ' + str(x)
    rec['names'] = sorted(n for n in ns if not n.startswith('_'))
    res = []
    for t in TRIES:
        if rec['error']:
            res.append(['skip', ''])
            continue
        try:
            v = eval(t, dict(ns))
            res.append(['value', repr(v), type(v).__name__])
        except Exception as x:
            res.append(['error', type(x).__name__ + ': ' + str(x)])
    rec['tries'] = res
    out.append(rec)
print(json.dumps(out))
'''
WHY = {
    'import math': 'adds one name, `math`, tied to the module: every name inside is reached with the dot, `math.…`.',
    'import math as m': 'adds one name, `m`, the alias, tied to the module: `m.…` works, and `math` is not known.',
    'from math import sqrt, pi': 'adds the two names `sqrt` and `pi`, written without a dot; `math` itself is not known.',
    'from math import *': 'adds every public name of `math` at once: no dot is needed, and `math` itself is not known. A '
                          'name of the module (`pow`) now hides Python\'s built-in function of the same name.',
    'import math.sqrt': 'is not correct: `import` takes a module, and `sqrt` is a function inside one. The line stops '
                        'the program, so nothing else can be tried.',
}


def visualiser_page():
    res = json.loads(run(VIS % (FORMS, TRIES), seed=None))
    by = {r['form']: r for r in res}
    ok(by['import math']['names'] == ['math'] and by['import math as m']['names'] == ['m'])
    ok(by['from math import sqrt, pi']['names'] == ['pi', 'sqrt'] and len(by['from math import *']['names']) == 61)
    ok(by['import math.sqrt']['error'] == "ModuleNotFoundError: No module named 'math.sqrt'; 'math' is not a package")
    ok(by['import math']['tries'][2] == ['error', "NameError: name 'sqrt' is not defined"])
    ok(by['from math import *']['tries'][8] == ['value', '8.0', 'float'])  # math's pow, not the built-in
    ok(by['import math']['tries'][8] == ['value', '8', 'int'])            # the built-in pow
    for r in res:
        r['why'] = WHY[r['form']]
        if r['form'] == 'from math import *':
            r['shown'] = ['every public name of `math`: ' + str(len(r['names'])) + ' names, such as `ceil`, `e`, `floor`, '
                          '`pi`, `pow`, `sqrt`']
    data = {'forms': res, 'tries': TRIES}
    n = sum(len(r['tries']) for r in res)
    t = head('See it: the Import visualiser', 'See it, section 16.2',
             'Choose an `import` line: see the names your program now knows, then try names after it')
    t += ('**How it works.** Choose one of five `import` lines. The page shows the names the program knows after that '
          'line, as Figure 16.1 draws them. Then press any of the twelve tries: each is what a program could write on '
          'its next line, and the page shows what Python gives, or its error.\n\n'
          f'*Every result here ({n} tries) was made by Python when this page was built: nothing runs in your '
          'browser.*\n\n')
    t += script_block('i16', data, 'importPage',
                      '<p><label><code>import</code> line: <select id="i16-form"></select></label></p>'
                      '<div id="i16-names"></div><p id="i16-tries"></p>')
    t += ('**Things to try.** `pow(2, 3)` after `import math` (Python\'s own `pow()`: 8) and after `from math import *` '
          '(`math`\'s, which always gives a float: 8.0); `e` after each line; `math` itself after `import math as m`. '
          'The rules are in section 16.2 of the book and on the [16.2 page](more-16-2-importing.md).\n')
    write('see-it-import-visualiser.md', t)
    return n


# ------------------------------------------------------------------ Random lab
SEEDS = [16, 1, 2, 3, 4, 5, 6, 7]
FUNCS = ['random.randint(1, 6)', 'random.randrange(1, 6)', 'int(random.random() * 6)']
LAB = r'''
import json, random
out = []
for s in %r:
    sets = []
    for f in %r:
        random.seed(s)
        throws = [eval(f) for _ in range(600)]
        sets.append({'first': throws[:20], 'counts': [throws.count(k) for k in range(7)]})
    out.append({'seed': s, 'sets': sets})
print(json.dumps(out))
'''


def lab_page():
    res = json.loads(run(LAB % (SEEDS, FUNCS), seed=None))
    for r in res:
        a, b, c = (x['counts'] for x in r['sets'])
        ok(sum(a) == sum(b) == sum(c) == 600)
        ok(a[0] == 0 and a[6] > 0 and b[0] == 0 and b[6] == 0 and c[6] == 0 and c[0] > 0, r['seed'])
        ok(all(60 < x < 140 for x in a[1:]) and all(60 < x < 180 for x in b[1:6]) and all(60 < x < 140 for x in c[:6]))
    data = {'funcs': FUNCS, 'runs': res,
            'notes': ['Gives 1 to 6: both ends included. The right function for a dice.',
                      'Gives 1 to 5: like `range(1, 6)`, it stops before 6. A dice that never shows a 6.',
                      'Gives 0 to 5: `random()` is less than 1.0, so `random() * 6` is less than 6, and `int()` cuts it '
                      'down. Add 1 for a dice: `int(random.random() * 6) + 1`.']}
    t = head('See it: Random lab, throw a dice 600 times', 'See it, section 16.5',
             'Three functions, 600 throws each, counted and drawn as bars')
    t += ('**How it works.** Each function below was called 600 times, as if a dice were thrown 600 times. The bars '
          'count how often each number from 0 to 6 came. Press **Throw 600 times again** for a new set (a new seed). '
          'Look for two things: **which numbers can come at all**, and **how even the counts are**. With 600 throws, '
          'each face of a fair dice comes about 100 times, never exactly: chance makes the counts wander a little.\n\n'
          f'*Every throw here was made by Python when this page was built, with the seeds {", ".join(map(str, SEEDS))} '
          '(seed 16 first, as in the book): nothing runs in your browser.*\n\n')
    t += script_block('r16', data, 'labPage',
                      '<p><button id="r16-again" class="md-button md-button--primary">Throw 600 times again</button> '
                      '<span id="r16-seed" class="ch12-note"></span></p>')
    t += ('**What the lab shows.** `randint(1, 6)` gives 1 to 6, `randrange(1, 6)` gives 1 to 5, and '
          '`int(random.random() * 6)` gives 0 to 5. All three spread their throws evenly over the numbers they can give. '
          'The rules are in section 16.5 of the book.\n')
    write('see-it-random-lab.md', t)
    return len(res) * 3 * 600


# ------------------------------------------------------------------ Possible outputs explorer
def explorer_page():
    progs = []
    total = 0
    for key, sh in O.SHAPES.items():
        a = O.analyse(key)
        names = [n for n, _ in sh['names']]
        rows = [[[v for _, v in vals], out] for vals, out, _ in a['runs']]
        if key == 'shape-scaled':  # 1000 tries of random() give 125 outputs: keep one row per output
            seen = {}
            for vals, out in rows:
                seen.setdefault(out, vals)
            rows = [[v, o] for o, v in seen.items()]
        ranges = []
        for i, n in enumerate(names):
            vs = sorted(set(r[0][i] for r in rows))
            ranges.append([n, vs[0], vs[-1]])
        opts = []
        for lt, tx, possible in sh['options']:
            if possible:
                makes = [r[0] for r in rows if r[1] == tx]
                ok(len(makes) >= 1)
                why = ('printed when ' + '; or when '.join(', '.join(f'`{n}` = {v}' for n, v in zip(names, m))
                                                         for m in makes[:3]) + ('; …' if len(makes) > 3 else '') + '.')
            else:
                why = sh['why'][lt]
            opts.append({'letter': lt, 'text': tx, 'possible': possible, 'why': why})
        total += len(a['runs'])
        progs.append({'key': key, 'title': sh['title'].replace('`', ''), 'src': a['src'], 'names': names,
                      'ranges': ranges, 'rows': rows, 'outputs': a['outputs'], 'options': opts, 'minmax': sh['minmax']})
    data = {'progs': progs}
    t = head('See it: the Possible outputs explorer', 'See it, section 16.6',
             'Tick the options you think possible, check, then see every output the program can give')
    t += ('**How it works.** Choose a program. Work out the range of each random variable (step 1 of the book\'s '
          'method), then tick the options you think **possible** and press **Check**. The page marks each option and '
          'says why: for a possible option, the values that print it; for an impossible one, the value it would need. '
          '**Show every output** lists what the program prints for every value of its variables.\n\n'
          f'*Every output here was made by running each program for every value its random calls can give ({total} runs), '
          'then checked against 400 runs with the real `random` module (see the [16.6 page](more-16-6-possible-outputs.md)'
          '). Nothing runs in your browser.*\n\n')
    t += script_block('p16', data, 'explorerPage',
                      '<p><label>Program: <select id="p16-prog"></select></label></p>'
                      '<pre id="p16-code"></pre><div id="p16-options"></div>'
                      '<p><button id="p16-check" class="md-button md-button--primary">Check</button> '
                      '<button id="p16-all" class="md-button">Show every output</button></p>')
    write('see-it-possible-outputs-explorer.md', t)
    return total


# ------------------------------------------------------------------ Mean, median, mode
WEEK = [12, 7, 15, 9, 15, 4, 11]
PRESETS = [('The week\'s sales (16.7)', WEEK), ('An even count', [9, 12, 4, 7, 15, 11]),
           ('A tie for the mode', [3, 5, 5, 3, 8]), ('Q11\'s numbers', [5, 8, 8, 3, 9, 8, 4]),
           ('No repeat', [6, 2, 9]), ('Negative numbers', [-4, 2, -4, 7])]
STATS = r'''
import json, statistics, sys
lists = json.load(open(sys.argv[1], encoding='utf-8'))
out = []
for L in lists:
    out.append([repr(statistics.mean(L)), repr(statistics.median(L)), repr(statistics.mode(L))])
print(json.dumps(out))
'''


def python_stats(lists):
    with tempfile.TemporaryDirectory() as d:
        src, data = Path(d) / 'p.py', Path(d) / 'l.json'
        src.write_text(STATS, encoding='utf-8')
        data.write_text(json.dumps(lists), encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', str(src), str(data)], capture_output=True, text=True,
                           encoding='utf-8')
    ok(r.returncode == 0, r.stderr)
    return json.loads(r.stdout)


def stats_page():
    pres = python_stats([p for _, p in PRESETS])
    ok(pres[0] == ['10.428571428571429', '11', '15'] and pres[2][2] == '3' and pres[1][1] == '10.0')
    data = {'presets': [{'name': n, 'list': L, 'python': r} for (n, L), r in zip(PRESETS, pres)], 'maxCount': 200,
            'maxSize': 10 ** 12}
    t = head('See it: mean, median, mode', 'See it, section 16.7',
             'Type a list of whole numbers: see the sorted list with its middle marked, and the three values with how '
             'each was found')
    t += ('**How it works.** Type whole numbers separated by commas or spaces (up to 200 numbers, each up to a million '
          'million), or choose a list. The page shows the three values `statistics` gives, written as Python writes '
          'them, and how each was found: the **mean** from the total, the **median** from the sorted list, the **mode** '
          'from the counts.\n\n'
          '*The lists offered were worked out by Python when this page was made. For a list you type, the page follows '
          'the module\'s rules itself (an exact mean, written as an int when it is whole; the mean of the middle two for '
          'an even count; the first value met in a tie); this was tested against Python\'s `statistics` on thousands of '
          'random lists.*\n\n')
    t += script_block('s16', data, 'statsPage',
                      '<p><label>Choose: <select id="s16-preset"></select></label></p>'
                      '<p><label>or type: <input id="s16-typed" type="text" size="40" '
                      'placeholder="12, 7, 15, 9, 15, 4, 11"></label></p>')
    t += ('**Things to try.** An even count (the median becomes a float); a list whose mean is whole (the mean has no '
          '`.0`); two values equally common (the first one met wins); one number alone. The rules are in section 16.7 '
          'of the book and on the [16.7 page](more-16-7-statistics.md).\n')
    write('see-it-mean-median-mode.md', t)


def random_lists(k=6000):
    rnd = random.Random(16)
    lists = []
    for i in range(k):
        n = rnd.choice([1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 10, 13, 20, 50, 200])
        size = rnd.choice([3, 10, 100, 1000, 10 ** 6, 10 ** 12])
        lo = -size if rnd.random() < 0.3 else 0
        lists.append([rnd.randint(lo, size) for _ in range(n)])
    return lists


def random_floats(k=20000):
    """Floats of every size, with Python's repr (json carries a float exactly: it writes the shortest digits)."""
    rnd = random.Random(1616)
    xs = [0.0, -0.0, 1.0, 0.1, 1e16, 1e15, 9999999999999998.0, 1e-4, 1e-5, 0.0001234, 123456789012345.67, 1e300, 5e-324,
          2.5, -2.5, 10.428571428571429]
    for _ in range(k):
        e = rnd.randint(-30, 30)
        x = rnd.random() * 10 ** e * rnd.choice([1, -1])
        xs.append(x)
        xs.append(float(rnd.randint(-10 ** 18, 10 ** 18)))
        xs.append(rnd.randint(-10 ** 6, 10 ** 6) / rnd.choice([2, 3, 7, 8, 200, 1000]))
    return [[x, repr(x)] for x in xs]


def page_test():
    lists = random_lists()
    res = python_stats(lists)
    fl = random_floats()
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'lists.json'
        f.write_text(json.dumps({'lists': [[L, r] for L, r in zip(lists, res)], 'floats': fl}), encoding='utf-8')
        r = subprocess.run(['node', 'tools/ch16_page_test.js', str(f)], cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8')
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0, 'page test failed')
    return len(lists)


if __name__ == '__main__':
    a = visualiser_page()
    b = lab_page()
    c = explorer_page()
    stats_page()
    d = page_test()
    print(f'visualiser tries {a}, lab throws {b}, explorer runs {c}, random lists {d}; checks: {checks[0]}')
