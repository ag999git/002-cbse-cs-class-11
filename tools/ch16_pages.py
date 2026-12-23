"""Chapter 16 online pages (5 Dec 2026; online plan ch16-online-plan-v8-1.md, approved "O-A to O-H approved, build the
online pages").
  more-16-1-why-modules.md             O3  built in or in a module, counted by Python; module, package, library; the
                                           three kinds; names kept apart (QR 1602)
  more-16-2-importing.md               O4  every form run; the names a program knows, traced; `*` both ways round (BM3);
                                           the errors with modules; namespaces in assertion and reason (QR 1603)
  more-16-3-your-own-module.md         O6  store_info.py with two programs; runs once (idea 4); the file-name trap with
                                           random.py, statistics.py and copy.py (QR 1604)
  more-16-4-math.md                    O7  the ten names on more values; domain errors; formulas as expressions (BM5);
                                           the flowcharts of roots.py, bags.py and three more programs (BM6); the ramp
                                           (QR 1605)
  more-16-5-random.md                  O8  the three functions on more calls, each range checked on 20,000 calls;
                                           scaling random(); the flowcharts of draw.py, guess.py and four more (BM6)
                                           (QR 1606)
  more-16-6-possible-outputs.md        O10 the method; the position strip; every shape of the papers (BM2) with its
                                           flowchart and every output (QR 1607)
  more-16-7-statistics.md              O12 mean, median, mode on more lists; a tie (idea 3); the flowcharts (QR 1608)
  sometimes-asked-more-on-modules.md   O15 help(), dir(), __doc__, __name__, the Lib folder (BM7); other math functions
                                           (BM4); choice, shuffle, sample, uniform (BM8); seed(); multimode; composition
  beyond-more-about-modules.md         O16 how import finds a module; packages, libraries, pip; datetime (A7); Counter
                                           (A22); math.pow and big numbers; the end of a scaled range (BM11)
  bridge-to-class-xii.md               O17 a module of your own with functions
  index.md                             O1  every page in three groups, NCERT's order, the lucky-draw picture (QR 1601)
  practise-and-revise.md               O24 the end page (QR 1610)
Every value, output and message is made by a fresh Python 3.12; every run of a program that uses random is made with
the seed 16, as in print. Run from the repository root (after ch16_pictures.py):  python tools/ch16_pages.py"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch16_flow as F  # noqa: E402
import ch16_outputs as O  # noqa: E402
from ch16_common import (D, IMG, PYV, SEED, _tidy, c, checks, code, further_box, head, links, message_of,  # noqa: E402
                         numbered, ok, run, screen, sometimes_box, table, val, write)
from ch16_qflow import render  # noqa: E402

REL = '../../assets/images/ch16'


def pic(name, alt, width=680):
    ok((IMG / name).exists(), f'missing picture {name}: run tools/ch16_pictures.py first')
    return f'![{alt}]({REL}/{name}){{ width="{width}" }}\n\n'


def prog(src, typed=(), label='The screen', extra=None, seed=SEED):
    """A program and what the screen shows (prompts and typed values; the error's last line if it stops)."""
    out, err = screen(src, typed, seed=seed, extra=extra)
    return (code(numbered(src), 'text') + f'\n*{label}' + (f' for {", ".join(repr(t) for t in typed)}' if typed else '')
            + ':*\n\n' + code(out + (err + '\n' if err else '') or '(nothing printed)', 'text') + '\n')


def run_named(name, src, extra=None):
    """Run a program saved under its own file name (for the file-name trap): (stdout, tidy stderr)."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / name).write_text(src, encoding='utf-8')
        for n, t in (extra or {}).items():
            (Path(d) / n).write_text(t, encoding='utf-8')
        r = subprocess.run([sys.executable, '-E', '-s', '-X', 'utf8', name], cwd=d, capture_output=True, text=True,
                           encoding='utf-8', timeout=20)
    err = re.sub(r'File "[^"]*[\\/]([a-z_]+\.py)"', r'File "\1"', r.stderr)
    return r.stdout, err


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def answer_box(md, title='The answer (try first)'):
    return f'??? success "{title}"\n\n' + ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n')) + '\n'


def messages(setup, lines, cures):
    t = '| Line | The last line of Python\'s message | The cure |\n|---|---|---|\n'
    out = []
    for ln, cure in zip(lines, cures):
        m = message_of((setup + '\n' if setup else '') + ln + '\n')
        out.append(m)
        t += f'| {c(ln)} | {c(m)} | {cure} |\n'
    return t + '\n', out


PROBLEMS = {
    'roots': 'Read a, b and c of the quadratic equation ax² + bx + c = 0 (a is not 0) and print its real roots, '
             '(−b + √d) / (2a) and (−b − √d) / (2a), where d = b² − 4ac; if d is negative, print that there are no real '
             'roots.',
    'bags': '27 items are packed in bags that hold 6 each. Print the number of bags needed, the number of full bags, and '
            'the same number of full bags with `//`.',
    'circle': 'Read the radius of a circle and print its area (πr²) and circumference (2πr), each rounded to 2 places.',
    'sphere': 'Read the radius of a sphere and print its surface area (4πr²) and volume (4⁄3 πr³), each rounded to 2 '
              'places.',
    'energy': 'Read a mass in kilograms and print the energy it is equal to by Einstein\'s E = mc², where c, the speed of '
              'light, is 3 × 10⁸ metres per second.',
    'draw': 'Choose the order that wins today\'s lucky draw, one of the orders numbered 1001 to 1600, and make a 6-digit '
            'OTP (a number from 100000 to 999999).',
    'guess': 'The app hides a number from 1 to 100. The customer guesses until the guess is right; after each wrong guess '
             'the program says "Too high" or "Too low". At the end it prints the number of tries.',
    'by-five': 'Print three random numbers from 100 to 999 that are divisible by 5.',
    'six-stats': 'Put six random whole numbers from 1 to 10 in a list, print the list, and print its mean, median and '
                 'mode.',
    'until-six': 'Throw a dice until a 6 comes; print every throw, and at the end the number of throws.',
    'quiz': 'Ask three questions in a random order, each once; read each answer, and at the end print the score out of 3.',
    'week': 'The items sold on the seven days of last week were 12, 7, 15, 9, 15, 4 and 11. Print their mean, median and '
            'mode.',
    'no-module': 'The same three values for the same week, without the module `statistics`: the mean with `sum()` and '
                 '`len()`, the median from the sorted list, the mode with a counting dictionary (Chapter 15).',
}
ANSWERS = {
    'roots': 'The decision in box 5 comes before any square root, because `math.sqrt()` of a negative d would stop the '
             'program with `ValueError: math domain error`.',
    'bags': 'A program without a loop or a decision is one straight column. `ceil(4.5)` is 5 bags needed; `floor(4.5)` '
            'and `27 // 6` are both 4 full bags.',
    'circle': '`math.pi` is a value (no brackets). `round(…, 2)` only changes what is printed; the area itself keeps all '
              'its digits.',
    'sphere': '`4 / 3` is 1.333…, a float (Chapter 8), and `math.pow(r, 3)` is r³ as a float; `r ** 3` gives the same '
              'value here.',
    'energy': '`math.pow(10, 8)` is the float 100000000.0, so c and e are floats, and Python prints a very large float '
              'with `e+16`: 4.5e+16 means 4.5 × 10¹⁶.',
    'draw': '`randint()` includes both ends, so order 1600 can win and 999999 is a 6-digit OTP. The run shown is the '
            'printed one (seed 16).',
    'guess': 'The number is drawn once, in box 2, before the loop. The loop has no test of its own (`while True`): the '
             'only way out is the `break` of the last branch.',
    'by-five': '`range(100, 1000, 5)` holds 100, 105, …, 995: every number from 100 to 999 divisible by 5, and nothing '
               'else, so no test is needed.',
    'six-stats': 'The list is made by the loop, then the module works out the three values. In a tie for the mode, '
                 '`mode()` gives the value met first.',
    'until-six': 'The loop\'s test reads `n` before the first throw, so `n` starts at 0, a value that is not 6. The '
                 'number of throws cannot be known before the run.',
    'quiz': 'A question asked is removed from both lists (`pop(i)`), so the positions of a question and its answer stay '
            'the same, and no question comes twice. This is NCERT\'s quiz written without functions.',
    'week': 'One call each; the mean is 73 / 7. Sorted, the week is 4, 7, 9, 11, 12, 15, 15: the fourth value, 11, is '
            'the median.',
    'no-module': 'For an odd count, the middle position of the sorted list is `len(s) // 2`. The second loop keeps the '
                 'key with the largest count; starting from `sales[0]`, a tie keeps the value met first, as `mode()` '
                 'does.',
}


def flows(keys, intro, heading="## The flowcharts of this section's programs"):
    items = F.items()
    t = heading + '\n\n' + intro + (
        'Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the '
        'screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python, '
        'with the same seed.\n\n')
    for k in keys:
        it = items[k]
        lab = f'In the book: {it.where}' if it.where.startswith('section') else 'A program for this page'
        t += render(it, lab, PROBLEMS[k], ANSWERS.get(k, ''), level='###')
    return t


# ================================================================ O3: 16.1
def page_161():
    t = head('Online for 16.1: why modules?', 'section 16.1',
             'Built in or kept in a module, on more functions; how many modules and names Python 3.12 really has, '
             'counted by Python; module, package and library on real examples; and two functions with the same name '
             'kept apart.')
    t += ('## Explained: Built in, or kept in a module?\n\nA **built-in** function can be called in any program at any time. A '
          'function kept in a **module** can be called only after the program imports its module. Each line below was '
          'run in a fresh program **with no `import` at all**:\n\n')
    tb, rs = table('', ['len("Cap")', 'round(4.6)', 'abs(-3)', 'max(3, 7, 5)', 'sum([12, 7, 15])', 'sqrt(16)',
                        'randint(1, 6)', 'mean([2, 4])', 'math.sqrt(16)'],
                   head=('Line (no `import`)', 'Python gives'))
    t += tb
    ok(rs[0] == ('value', '3') and rs[5] == ('error', "NameError: name 'sqrt' is not defined"))
    ok(rs[8] == ('error', "NameError: name 'math' is not defined"))
    t += ('The first five are built in. `sqrt()`, `randint()` and `mean()` exist, but in the modules `math`, `random` '
          'and `statistics`, so a program that has not imported them does not know their names; and before `import '
          'math`, not even the name `math` is known.\n\n')
    t += pic('c16-which-module.png', 'Which module? import math: pi, e, sqrt(), ceil(), floor(), pow(), fabs(), sin(), '
             'cos(), tan(); import random: random(), randint(), randrange(); import statistics: mean(), median(), mode(); '
             'no import, built in: abs(), pow(), round(), len(), max(), min(), sum(); also in math: math.pow()', 720)
    t += ('*The book\'s Figure 16.1, larger: the names of the syllabus in their three modules, and the functions that '
          'need no `import`. `pow()` is in both: built in, `pow(3, 2)` is 9; `math.pow(3, 2)` is 9.0.*\n\n')
    ok(val('pow(3, 2)', setup='') == '9' and val('math.pow(3, 2)', setup='import math') == '9.0')
    counts = json.loads(run('import sys, math, random, statistics, builtins, json\n'
                            'mods = [m for m in sys.stdlib_module_names if not m.startswith("_")]\n'
                            'def pub(x):\n    return len([n for n in dir(x) if not n.startswith("_")])\n'
                            'bi = [n for n in dir(builtins) if n[0].islower() and callable(getattr(builtins, n))]\n'
                            'print(json.dumps([len(mods), pub(math), pub(random), pub(statistics), len(bi)]))\n', seed=None))
    nmods, nmath, nrand, nstat, nbuilt = counts
    ok(nmath == 61, nmath)  # the book's "all 61 public names of math"
    ok(nmods > 200, nmods)  # the book's "over 200"
    t += (f'## Explained: How many? Counted by Python {PYV}\n\nThe book says the standard library has "over 200" modules. Python '
          'can count them itself (the program that counted is not shown: it uses things beyond this chapter):\n\n'
          '| What was counted | Python 3.12 has |\n|---|:-:|\n'
          f'| Modules in the standard library (names not starting with `_`) | {nmods} |\n'
          f'| Built-in functions you can call with no `import` (such as `len`, `print`, `round`) | {nbuilt} |\n'
          f'| Public names in `math` (the syllabus uses 10 of them) | {nmath} |\n'
          f'| Public names in `random` (the syllabus uses 3) | {nrand} |\n'
          f'| Public names in `statistics` (the syllabus uses 3) | {nstat} |\n\n'
          'So the syllabus uses 16 of more than a hundred names in three modules, out of about three hundred modules. '
          'Keeping them all in modules is what lets a program start fast and keep its own names apart.\n\n')
    t += ('## Explained: Module, package, library: on real examples\n\n'
          '| Word | What it is | Examples from Python 3.12 |\n|---|---|---|\n'
          '| **Module** | One file of Python code (or a part of Python built in C that behaves the same) | `math`, `random`, '
          '`statistics`, `copy`, and your own `store_info.py` |\n'
          '| **Package** | A folder of modules that belong together, imported with the folder\'s name | `json` (reading and '
          'writing JSON text), `email` |\n'
          '| **Library** | A collection of modules and packages for one kind of work | The **standard library** (everything '
          'that comes with Python); data libraries installed later (Class XII) |\n\n')
    tb, rs = table('import math, random, json', ['type(math)', 'hasattr(json, "__path__")', 'hasattr(random, "__path__")'],
                   head=('Expression (after `import math, random, json`)', 'Python gives'))
    ok(rs[0][1] == "<class 'module'>" and rs[1][1] == 'True' and rs[2][1] == 'False')
    t += ('A module and a package are both of the type `module` once imported. A package also has a `__path__`, the '
          'folder its modules come from; a plain module has none:\n\n' + tb)
    t += ('## Explained: Two functions called `sqrt()`, kept apart\n\nThe book says that a module keeps its names apart from other '
          'modules\'. The module `cmath` works with complex numbers (Chapter 7), and it has its own `sqrt()`, which can '
          'find the square root of a negative number:\n\n')
    tb, rs = table('import math, cmath', ['math.sqrt(16)', 'cmath.sqrt(16)', 'math.sqrt(-1)', 'cmath.sqrt(-1)'],
                   head=('Expression (after `import math, cmath`)', 'Python gives'))
    ok(rs[2] == ('error', 'ValueError: math domain error') and rs[3][1] == '1j')
    t += tb + ('Each `sqrt()` is reached through its module\'s name, so the two never clash. (`1j` is the complex number '
               '*i*; complex numbers are not in the syllabus.)\n\n')
    t += ('## Explained: The three kinds of module\n\n| Kind | Where it comes from | Install? | In this book |\n|---|---|:-:|---|\n'
          '| Standard library | Comes with Python | No | `math`, `random`, `statistics` (16.4 to 16.7), `copy` (16.2) |\n'
          '| Installed by you | Written by others, installed with `pip` | Yes | Class XII: modules for data and graphs |\n'
          '| Your own | Any `.py` file of yours in the program\'s folder | No | `store_info.py` (16.3) |\n\n')
    write('more-16-1-why-modules.md', t)


# ================================================================ O4: 16.2
def names_known(lines):
    """The names a program knows (not starting with _) after each line, made by running the lines one by one."""
    p = 'import json as _j\n_o = []\n'
    for ln in lines:
        p += ('try:\n    ' + ln + '\nexcept Exception as _x:\n'
              '    _o.append("stops: " + type(_x).__name__ + ": " + str(_x))\nelse:\n'
              '    _o.append(sorted(_n for _n in dir() if not _n.startswith("_")))\n')
    p += 'print(_j.dumps(_o))\n'
    return json.loads(run(p, seed=None))


def page_162():
    t = head('Online for 16.2: importing a module', 'section 16.2',
             'Every form of `import` run on more examples; the names a program knows after each line, traced; `from … '
             'import *` both ways round; the errors that come with modules; and namespaces in assertion and reason.')
    t += ('**See it:** the [Import visualiser](see-it-import-visualiser.md) lets you choose an `import` line and try '
          'names after it.\n\n')
    t += '## Explained: Every form, on more examples\n\n'
    forms = [
        ('`import random as r`', 'import random as r\nr.seed(16)\nprint(r.randint(1, 6))\nprint(r.randrange(10, 20))\n',
         'The alias `r` stands for the module everywhere (line 2 sets the seed so that this run can be checked).'),
        ('`import statistics as st`', 'import statistics as st\nsales = [12, 7, 15, 9, 15, 4, 11]\n'
         'print(st.mean(sales))\nprint(st.median(sales))\n',
         '`st` is the alias many programmers use for `statistics`: a long name, used often.'),
        ('`from statistics import mean, median`', 'from statistics import mean, median\nprint(mean([2, 4, 9]))\n'
         'print(median([2, 4, 9, 11]))\n', 'Two names are taken out of the module and written without the dot.'),
        ('`import math, random`', 'import math, random\nrandom.seed(16)\nside = random.randint(1, 10)\n'
         'print(side, math.sqrt(side * side))\n',
         'Two modules in one statement: two names, `math` and `random`, are added.'),
        ('`from math import pi as PI`', 'from math import pi as PI\nprint(round(PI, 4))\n',
         'A name taken out of a module can be given an alias too.'),
    ]
    for title, src, why in forms:
        t += f'### {title}\n\n' + prog(src, seed=None) + why + '\n\n'
    t += ('## Explained: The names a program knows, traced\n\nAfter each line, the table lists the names the program knows (its '
          '**namespace**): each `import` line adds only the names it says. The lines were run one after another in one '
          'program.\n\n')
    lines = ['x = 5', 'import math', 'import random as r', 'from statistics import mean, median', 'from math import pi']
    res = names_known(lines)
    t += '| Line | The names the program now knows |\n|---|---|\n' + ''.join(
        f'| {c(ln)} | ' + ', '.join(c(n) for n in r) + ' |\n' for ln, r in zip(lines, res)) + '\n'
    ok(res[1] == ['math', 'x'] and res[2] == ['math', 'r', 'x'] and res[3] == ['math', 'mean', 'median', 'r', 'x'])
    ok('random' not in res[2] and 'pi' in res[4])
    t += ('After `import random as r`, the program knows `r` and **not** `random`; after `from statistics import mean, '
          'median`, it knows `mean` and `median` and **not** `statistics`. Line 5 adds `pi`, although `math` is already '
          'known: from then on both `pi` and `math.pi` work.\n\n')
    # BM3: * both ways round
    a = 'e = 5\nfrom math import *\nprint(e)\n'
    b = 'from math import *\ne = 5\nprint(e)\n'
    ok(run(a, seed=None) == '2.718281828459045\n' and run(b, seed=None) == '5\n')
    t += ('## Explained: Importing everything, both ways round: `from math import *`\n\nThe book shows our `e` replaced by the module\'s. The other way '
          'round, the module\'s `e` is replaced by ours. **The later line wins**: a name is tied to whatever the last '
          'line that set it gave it.\n\n')
    t += '**Our name first:**\n\n' + prog(a, seed=None) + '**The module first:**\n\n' + prog(b, seed=None)
    t += ('Either way, one of the two values of `e` is lost without a word: that is the risk of `*`. With `import math`, '
          'our `e` and `math.e` live side by side.\n\n')
    # errors
    t += ('## Sometimes asked: More errors that come with modules\n\nEach line was run as a short program on its own (after '
          'the `import` line given, if any). Every message is Python\'s own.\n\n')
    rows = [('', 'import maths', 'The module is `math`'),
            ('', 'import Math', 'Module names are in small letters'),
            ('', 'from math import Sqrt', 'Names in a module are in small letters too: `sqrt`'),
            ('', 'import math.sqrt', '`import` takes a module: `from math import sqrt`'),
            ('', 'print(math.pi)', 'Import the module first: `import math`'),
            ('import math', 'print(math.PI)', 'The name is `pi`, in small letters'),
            ('import math', 'print(math.pi())', '`pi` is a value: no brackets'),
            ('from math import sqrt', 'print(math.sqrt(9))', 'Write `sqrt(9)`, or `import math`'),
            ('import random as r', 'print(random.randint(1, 6))', 'After `as`, only the alias is known: `r.randint(1, 6)`'),
            ('from random import randint', 'print(randint(6))', '`randint()` needs both ends: `randint(1, 6)`'),
            ('import statistics', 'print(statistics.mean())', '`mean()` needs a list: `statistics.mean([2, 4])`')]
    t += '| Program | The last line of Python\'s message | The cure |\n|---|---|---|\n'
    got = []
    for setup, ln, cure in rows:
        src = (setup + '\n' if setup else '') + ln
        m = message_of(src + '\n')
        got.append(m)
        t += f'| {c(src.replace(chr(10), " / "))} | {c(m)} | {cure} |\n'
    t += '\n'
    ok(got[2].startswith("ImportError: cannot import name 'Sqrt' from 'math'"), got[2])
    ok(got[5] == "AttributeError: module 'math' has no attribute 'PI'. Did you mean: 'pi'?", got[5])
    ok(got[6] == "TypeError: 'float' object is not callable" and got[8].startswith("NameError: name 'random' is not defined"))
    t += ('Three kinds appear. **`ModuleNotFoundError`** and **`ImportError`**: the `import` line itself fails (no such '
          'module; no such name in it). **`NameError`**: the program uses a name it does not know (it was never imported, '
          'or a different name was). **`AttributeError`**: the module is known, but has no such name inside it. All are '
          'run-time errors (Chapter 11): each line is correct Python, and fails only when it runs.\n\n')
    # assertion and reason on namespaces
    ar = [('After `import math`, `sqrt(16)` gives `NameError`.',
           '`import math` adds only the name `math` to the program\'s names.',
           '(a) Both are true, and the reason explains the assertion.'),
          ('`from math import sqrt` loads only `sqrt()` and so saves memory.',
           'With every form of `import`, Python runs the whole module once.',
           '(d) The assertion is false, the reason is true: every form loads the whole module; the forms differ only in '
           'which names the program gets.'),
          ('After `import random as r`, `random.randint(1, 6)` gives `NameError`.',
           'An alias replaces the module\'s name in the program\'s names.',
           '(a) Both are true, and the reason explains the assertion: the program knows `r`, not `random`.'),
          ('`from math import *` is the best form for a long program.',
           'After `*`, a name of the module silently replaces a name of the program that is the same.',
           '(d) The assertion is false, the reason is true: the reason is exactly why `*` is kept for quick tries.')]
    t += ('## Practice: Namespaces in assertion and reason\n\nChoose: (a) both true, and the reason explains the assertion; (b) '
          'both true, but the reason does not explain it; (c) the assertion true, the reason false; (d) the assertion '
          'false, the reason true.\n\n')
    for i, (a_, r_, ans) in enumerate(ar, 1):
        t += f'**{i}.** *Assertion:* {a_} *Reason:* {r_}\n\n' + answer_box(ans, 'Answer')
    write('more-16-2-importing.md', t)


# ================================================================ O6: 16.3
STORE_INFO = F.block('store_info.py')
BILL = F.block('bill.py')


def page_163():
    t = head('Online for 16.3: a module of your own', 'section 16.3',
             '`store_info.py` with a second program that uses it; a module runs once in each run, and once in each IDLE '
             'shell session; and the file-name trap with `random.py`, `statistics.py` and `copy.py`, each run.')
    extra = {'store_info.py': STORE_INFO}
    out, err = screen(BILL, extra=extra)
    ok(out == 'store_info is loading\nCap 348\n' and err == '')
    t += ('## Explained: The module and the book\'s program\n\nBoth files are in the same folder. `store_info.py`:\n\n'
          + code(numbered(STORE_INFO), 'text') + '\n`bill.py`, which imports it:\n\n' + prog(BILL, extra=extra))
    deliv = ('import math\nimport store_info\nitems = 27\nbags = math.ceil(items / store_info.BAG_SIZE)\n'
             'print("Bags:", bags)\nprint("Delivery:", store_info.DELIVERY_CHARGE)\n')
    out, err = screen(deliv, extra=extra)
    ok(out == 'store_info is loading\nBags: 5\nDelivery: 49\n', out)
    t += ('## Explained: A second program using the same module\n\nThe packing program of section 16.4 can read the bag size from '
          'the store\'s settings instead of writing 6 into the program. If the store changes to bags of 9, only '
          '`store_info.py` changes, and every program that imports it follows:\n\n' + prog(deliv, extra=extra)
          + 'A program may import a module of the standard library and one of its own, in any order.\n\n')
    extra6 = {'store_info.py': STORE_INFO.replace('BAG_SIZE = 6', 'BAG_SIZE = 9')}
    out6, _ = screen(deliv, extra=extra6)
    ok(out6 == 'store_info is loading\nBags: 3\nDelivery: 49\n', out6)
    t += (f'With `BAG_SIZE = 9` in `store_info.py`, the same program prints `Bags: 3` ({c("math.ceil(27 / 9)")} is 3), '
          'without one change to the program itself.\n\n')
    # runs once
    thrice = 'import store_info\nimport store_info\nimport store_info\nprint(store_info.BAG_SIZE)\n'
    out, _ = screen(thrice, extra=extra)
    ok(out == 'store_info is loading\n6\n')   # v50: BAG_SIZE = 6 (Anurag, 23 Dec)
    t += ('## Explained: A module runs once in each run\n\nHowever often a program imports a module, the module\'s code runs only the '
          'first time; after that Python finds the module already loaded and only ties the name again:\n\n'
          + prog(thrice, extra=extra) +
          '**In the IDLE shell, a module runs once in each session.** Suppose you import `store_info` in the shell, then '
          'change `DELIVERY_CHARGE` to 59 in the file and save it, then type `import store_info` again: the shell still '
          'shows 49. The module was loaded the first time, and the second `import` does nothing. Choose **Shell → '
          'Restart Shell** (or press Ctrl+F6): the shell starts again with no modules loaded, and the next import reads '
          'the changed file. Running a program with F5 restarts the shell first, so a program run with F5 always reads '
          'the file as it is now.\n\n')
    # the trap, three files
    t += ('## Explained: The file-name trap, three times\n\nWhen Python imports a module, it looks **first in the program\'s own '
          'folder**. Each program below was saved under the name shown and run, so each imports itself instead of the '
          'real module.\n\n')
    traps = [('random.py', 'import random\nprint(random.randint(1, 6))\n'),
             ('statistics.py', 'import statistics\nprint(statistics.mean([2, 4]))\n'),
             ('copy.py', 'import copy\ncart = ["Cap"]\nprint(copy.copy(cart))\n')]
    lasts = []
    for name, src in traps:
        out, err = run_named(name, src)
        last = err.strip().split('\n')[-1]
        lasts.append(last)
        t += f'### A file saved as `{name}`\n\n' + code(numbered(src), 'text') + '\n*The screen:*\n\n' + code(err.strip(), 'text') + '\n'
        if name == 'copy.py':
            t += ('This message is different, but the cause is the same. Inside the file, `import copy` ties the name '
                  '`copy` to the file itself, so `copy.copy` is again the file, a module, and a module cannot be called '
                  'like a function. The fix is the same: rename the file.\n\n')
        else:
            t += (f'"Partially initialized module" means that the `{name[:-3]}` Python found is this file, still being '
                  'loaded, which has no such function.\n\n')
    ok(lasts[0].startswith("AttributeError: partially initialized module 'random' has no attribute 'randint'"))
    ok(lasts[1].startswith("AttributeError: partially initialized module 'statistics' has no attribute 'mean'"))
    ok(lasts[2] == "TypeError: 'module' object is not callable", lasts[2])
    out, err = run_named('dice.py', traps[0][1].replace('import random\n', 'import random\nrandom.seed(16)\n'))
    ok(err == '' and out.strip().isdigit())
    t += ('**The cure** is to rename the file (`dice.py`, `average.py`, `cart_copy.py`) and to delete any file '
          '`random.pyc` or folder `__pycache__` that the failed run left beside it. Names to avoid for your own files: '
          '`math.py`, `random.py`, `statistics.py`, `copy.py`, `string.py`, and the name of any module you import.\n\n')
    write('more-16-3-your-own-module.md', t)


# ================================================================ O7: 16.4
FORMULAS = [
    ('The area of a circle of radius r = 5: πr²', 'r = 5', 'math.pi * r ** 2', 'round(math.pi * r ** 2, 2)'),
    ('The hypotenuse of a right triangle with sides a = 5 and b = 12: √(a² + b²)', 'a, b = 5, 12',
     'math.sqrt(a ** 2 + b ** 2)', 'math.sqrt(a ** 2 + b ** 2)'),
    ('The distance between the points (1, 2) and (4, 6): √((x₂ − x₁)² + (y₂ − y₁)²)', 'x1, y1, x2, y2 = 1, 2, 4, 6',
     'math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2))', 'math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2))'),
    ('The amount after n = 3 years at r = 8% compound interest on p = 10000: p(1 + r/100)ⁿ', 'p, r, n = 10000, 8, 3',
     'p * math.pow(1 + r / 100, n)', 'round(p * math.pow(1 + r / 100, n), 2)'),
    ('The volume of a sphere of radius r = 3: 4⁄3 πr³', 'r = 3', '4 / 3 * math.pi * math.pow(r, 3)',
     'round(4 / 3 * math.pi * math.pow(r, 3), 2)'),
    ('The difference between two marks a = 42 and b = 57, without a sign: |a − b|', 'a, b = 42, 57', 'math.fabs(a - b)',
     'math.fabs(a - b)'),
    ('The pages needed for n = 130 photos, 12 to a page: ⌈n / 12⌉', 'n = 130', 'math.ceil(n / 12)', 'math.ceil(n / 12)'),
    ('sin²θ + cos²θ for θ = 30°', 't = math.radians(30)', 'math.pow(math.sin(t), 2) + math.pow(math.cos(t), 2)',
     'math.pow(math.sin(t), 2) + math.pow(math.cos(t), 2)'),
    ('e² (the number e squared)', '', 'math.pow(math.e, 2)', 'math.pow(math.e, 2)'),
    ('The larger root of x² − 5x + 6 = 0: (−b + √(b² − 4ac)) / 2a', 'a, b, c = 1, -5, 6',
     '(-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)', '(-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)'),
]


def ncert_math():
    """O-C of plan v11-1: the last item of the 16.4 page, *In NCERT: Its table of `math`*: the four functions of
    NCERT's table that the syllabus does not name, on more values (book v12 prints one value of each), and composition,
    moved here from the Sometimes page (the book prints it in Q8 and item 16). Every result made by Python."""
    t = ('## In NCERT: Its table of `math`\n\nNCERT\'s table of the module `math` has four functions that the syllabus '
         'does not name. The book gives one value of each; here they are on more values, each run after `import '
         'math`.\n\n')
    exprs = ['math.factorial(0)', 'math.factorial(6)', 'math.gcd(36, 48)', 'math.gcd(17, 5)', 'math.gcd(0, 9)',
             'math.fmod(17, 5)', 'math.fmod(-17, 5)', '-17 % 5', 'math.fmod(7.5, 2)', 'math.trunc(8.99)',
             'math.trunc(-8.99)', 'math.floor(-8.99)', 'int(-8.99)', 'math.factorial(-1)', 'math.factorial(2.5)']
    tb, rs = table('import math', exprs)
    t += tb
    ok(rs[0][1] == '1' and rs[1][1] == '720' and rs[2][1] == '12' and rs[3][1] == '1' and rs[4][1] == '9')
    ok(rs[5][1] == '2.0' and rs[6][1] == '-2.0' and rs[7][1] == '3' and rs[8][1] == '1.5', rs[5:9])
    ok(rs[9][1] == '8' and rs[10][1] == '-8' and rs[11][1] == '-9' and rs[12][1] == '-8')
    ok(rs[13] == ('error', 'ValueError: factorial() not defined for negative values'), rs[13])
    ok(rs[14][0] == 'error' and rs[14][1].startswith('TypeError'), rs[14])
    t += ('**What the table shows.**\n\n'
          '- **`factorial(n)`** is n × (n − 1) × … × 1, and `factorial(0)` is 1. It takes only a whole number that is not '
          'negative: a negative number is a `ValueError`, a float a `TypeError`.\n'
          '- **`gcd(a, b)`** is the greatest common divisor, the largest whole number that divides both (Chapter 5\'s '
          'Euclid). Two numbers with no common divisor but 1, such as 17 and 5, give 1.\n'
          '- **`fmod(a, b)`** is the remainder of a divided by b, always as a float. With a negative number it keeps the '
          'sign of a, so `math.fmod(-17, 5)` is -2.0, while `-17 % 5` (Chapter 8) is 3: the two are not the same.\n'
          '- **`trunc(x)`** cuts off the fraction, towards 0, as `int()` does: `trunc(-8.99)` is -8, but `floor(-8.99)` '
          'is -9.\n\n')
    v = val('math.sqrt(math.pow(3, 2) + math.pow(4, 2))', setup='import math')
    ok(v == '5.0')
    v2 = val('math.ceil(math.sqrt(50))', setup='import math')
    v3 = val('math.floor(math.fabs(-7.6))', setup='import math')
    ok(v2 == '8' and v3 == '7', (v2, v3))
    t += ('### Composition\n\n**Composition** is NCERT\'s word for using the result of one function call as the argument '
          'of another, so that calls are written inside calls. Python works out the innermost call first:\n\n'
          f'- `math.sqrt(math.pow(3, 2) + math.pow(4, 2))`: `math.pow(3, 2)` is 9.0 and `math.pow(4, 2)` is 16.0; their '
          f'sum is 25.0; `math.sqrt(25.0)` is `{v}`.\n'
          f'- `math.ceil(math.sqrt(50))`: `math.sqrt(50)` is 7.0710678118654755; its ceiling is `{v2}`.\n'
          f'- `math.floor(math.fabs(-7.6))`: `math.fabs(-7.6)` is 7.6; its floor is `{v3}`.\n\n'
          'The book\'s Q8 has two such lines: `math.sqrt(math.ceil(63.01))` and `math.pow(9, math.sqrt(4))`.\n\n')
    return t


def page_164():
    t = head('Online for 16.4: the `math` module', 'section 16.4',
             'The ten syllabus names on more values, with the type of each result; the domain errors; formulas written '
             'as Python expressions, a practice set; the flowcharts of `roots.py` and `bags.py`, and two more programs; '
             'the ramp at other angles; and NCERT\'s table of `math`, with composition.')
    t += '## Explained: The ten names on more values\n\nEach expression was run after `import math`.\n\n'
    exprs = ['math.sqrt(2)', 'math.sqrt(0)', 'math.sqrt(10 ** 2)', 'math.ceil(-0.5)', 'math.floor(-0.5)',
             'math.ceil(7)', 'math.ceil(7.0)', 'math.floor(-7)', 'math.pow(2, 0.5)', 'math.pow(2, -1)', 'math.pow(0, 0)',
             'math.fabs(-0.25)', 'math.fabs(5)', 'math.sin(math.pi)', 'math.cos(math.pi)', 'math.tan(math.pi / 4)',
             'math.sin(math.radians(30))', 'round(math.e, 3)', 'type(math.floor(2.5))', 'type(math.sqrt(4))']
    tb, rs = table('import math', exprs)
    t += tb
    ok(rs[3][1] == '0' and rs[4][1] == '-1' and rs[13][1] == '1.2246467991473532e-16', rs[13])
    ok(rs[15][1] == '0.9999999999999999' and rs[18][1] == "<class 'int'>" and rs[19][1] == "<class 'float'>")
    t += ('**Read these with care.** `math.ceil(-0.5)` is `0` (up from −0.5); `floor(-0.5)` is `-1`. `math.ceil(7)` of a '
          'whole number is the number itself. `math.sin(math.pi)` should be 0, but `math.pi` is only π to the precision '
          'of a float, so the sine is a tiny number, about 1.2 × 10⁻¹⁶, printed with `e-16` (Chapter 7). For the same '
          'reason `tan(π/4)` prints 0.9999999999999999: round such results before you print them.\n\n')
    t += '## Explained: The domain errors\n\nA function given a value outside its **domain** (the values it accepts) stops the program:\n\n'
    tb, rs = table('import math', ['math.sqrt(-4)', 'math.pow(0, -1)', 'math.pow(-8, 1 / 3)', 'math.sqrt("16")',
                                   'math.ceil("4.3")'])
    t += tb
    ok(rs[0] == ('error', 'ValueError: math domain error') and rs[1] == ('error', 'ValueError: math domain error'))
    ok(rs[3][1].startswith('TypeError'))
    t += ('A **`ValueError`** means the type is right but the value is not allowed: a negative number has no real square '
          'root, 0 to a negative power would divide by 0, and a negative number to a fractional power has no real '
          'value. A **`TypeError`** means the type itself is wrong: `math` works on numbers, not strings, so a value '
          'read with `input()` must be converted first.\n\n')
    t += ('## Practice: Formulas as Python expressions\n\nWrite each formula as a Python expression using only the ten '
          'names of the syllabus (and `radians()` for angles). Try it first; then open the answer, which was run.\n\n')
    for i, (q, setup, expr, shown_expr) in enumerate(FORMULAS, 1):
        v = val(shown_expr, setup='import math\n' + setup)
        t += f'**{i}.** {q}\n\n' + answer_box((f'```python\nimport math\n{setup}\nprint({shown_expr})\n```\n' if setup else
                                               f'```python\nimport math\nprint({shown_expr})\n```\n')
                                              + f'\nPython prints `{v}`.', 'Answer')
        if i == 2:
            ok(v == '13.0')
        if i == 7:
            ok(v == '11')
    t += flows(['roots', 'bags'], 'The section\'s two programs.\n\n',
               heading='## Explained: The flowcharts of `roots.py` and `bags.py`')
    t += flows(['sphere', 'energy'], 'Two more programs, each a formula worked out with `math`. (The area and '
               'circumference of a circle is printed in the book as Q16; its flowchart is on the [page of the flowcharts '
               'of the programs](practice-flowcharts-of-the-programs.md#q16).)\n\n',
               heading='## Explained: More programs with `math`, with their flowcharts')
    rows = []
    for ang in (3, 5, 8, 10, 15):
        v = val(f'round(3.6 * math.sin(math.radians({ang})), 3)', setup='import math')
        rows.append((ang, v))
    ok(rows[1][1] == '0.314')
    t += ('## Explained: The ramp at other angles\n\nThe book\'s ramp is 3.6 m long at 5°. Its rise is `3.6 * math.sin(math.radians'
          '(angle))`; for other angles:\n\n| Angle | `round(3.6 * math.sin(math.radians(angle)), 3)` |\n|:-:|:-:|\n'
          + ''.join(f'| {a}° | {v} m |\n' for a, v in rows) +
          '\nWithout `radians()`, `math.sin(5)` would take 5 **radians** (about 286°) and give a negative number.\n\n')
    ok(val('math.sin(5) < 0', setup='import math') == 'True')
    t += ncert_math()
    write('more-16-4-math.md', t)


# ================================================================ O8: 16.5
def page_165():
    t = head('Online for 16.5: the `random` module', 'section 16.5',
             'The three functions on more calls, every range checked on 20,000 calls; scaling `random()`; the flowcharts '
             'of `draw.py` and `guess.py`, and three more programs, each with a seeded run.')
    t += ('**See it:** the [Random lab](see-it-random-lab.md) throws a dice 600 times with each of three functions, and '
          'draws the counts.\n\n')
    calls = ['random.randint(1, 6)', 'random.randint(0, 1)', 'random.randint(-3, 3)', 'random.randrange(6)',
             'random.randrange(1, 7)', 'random.randrange(0, 101, 10)', 'random.randrange(10, 0, -3)',
             'random.randrange(5, 25, 5)', 'int(random.random() * 6) + 1', 'random.randint(1, 6) * 2']
    res = json.loads(run('import random, json\nrandom.seed(16)\nout = []\nfor e in ' + repr(calls) + ':\n'
                         '    s = set()\n    for _ in range(20000):\n        s.add(eval(e))\n    out.append(sorted(s))\n'
                         'print(json.dumps(out))\n', seed=None))
    expected = [list(range(1, 7)), [0, 1], list(range(-3, 4)), list(range(6)), list(range(1, 7)), list(range(0, 101, 10)),
                [10, 7, 4, 1], [5, 10, 15, 20], list(range(1, 7)), [2, 4, 6, 8, 10, 12]]
    for got, exp in zip(res, expected):
        ok(got == sorted(exp), (got, exp))
    t += ('## Explained: Which values can each call give?\n\nEach call was made **20,000 times**, and every different value seen was '
          'kept. The table lists them: exactly the values the rule of the book predicts, none missing and none extra.\n\n'
          '| Call | Every value seen in 20,000 calls | How many |\n|---|---|:-:|\n'
          + ''.join(f'| {c(e)} | {", ".join(map(str, g))} | {len(g)} |\n' for e, g in zip(calls, res)) + '\n'
          '`randint(a, b)` gives a to b, both ends included; `randrange()` gives the numbers `range()` would (a step '
          'may even be negative: `range(10, 0, -3)` is 10, 7, 4, 1). `int(random.random() * 6) + 1` gives the same '
          'values as `randint(1, 6)`, in one more step. `randint(1, 6) * 2` gives only even numbers: a random number '
          'can be worked on like any other.\n\n')
    # scaling random()
    rng = json.loads(run('import random, json\nrandom.seed(16)\nv = [random.random() for _ in range(100000)]\n'
                         'a = [x * 10 for x in v]\nb = [x * (35 - 15) + 15 for x in v]\n'
                         'print(json.dumps([min(v), max(v), min(a), max(a), min(b), max(b)]))\n', seed=None))
    ok(0 <= rng[0] < 0.001 and 0.999 < rng[1] < 1 and 15 <= rng[4] < 15.1 and 34.9 < rng[5] < 35)
    t += ('## Explained: Scaling `random()`\n\n`random()` gives a float from 0.0 up to, not including, 1.0. Multiplying stretches '
          'that range, and adding moves it:\n\n| Expression | Gives a float from | up to, not including |\n|---|:-:|:-:|\n'
          '| `random.random()` | 0.0 | 1.0 |\n| `random.random() * 10` | 0.0 | 10.0 |\n'
          '| `random.random() * (35 - 15) + 15` | 15.0 | 35.0 |\n| `random.random() * 6 + 20` | 20.0 | 26.0 |\n\n'
          f'In 100,000 calls of `random()` (seed 16), the smallest value was {rng[0]:.6f} and the largest {rng[1]:.6f}; '
          f'scaled to 15 to 35 they were {rng[4]:.4f} and {rng[5]:.4f}. The very end of such a range has a surprise, on '
          'the [Further study page](beyond-more-about-modules.md#the-end-of-a-scaled-range).\n\n')
    t += flows(['draw', 'guess'], 'The section\'s two programs, each with the printed run (seed 16).\n\n',
               heading='## Explained: The flowcharts of `draw.py` and `guess.py`')
    t += flows(['six-stats', 'until-six', 'quiz'],
               'Three more programs. Each run shown was made with the seed 16, so it can be checked; yours will differ. '
               '(Three random 3-digit multiples of 5 are printed in the book as Q18; the flowchart is on the [page of the '
               'flowcharts of the programs](practice-flowcharts-of-the-programs.md#q18).)\n\n',
               heading='## Explained: More programs with `random`, with their flowcharts')
    write('more-16-5-random.md', t)


# ================================================================ O10: 16.6
def shape_section(key, level='###', flow=True):
    sh = O.SHAPES[key]
    a = O.analyse(key)
    items = F.items()
    src = a['src']
    names = [n for n, _ in sh['names']]
    t = f'{level} {sh["title"]} {{#{key}}}\n\n' if key != 'sizes' else f'{level} {sh["title"]}\n\n'
    t += (f'*The shape:* {sh["paper"]}. *Question:* what possible outputs are expected from the program below? Also '
          f'give the minimum and maximum values of ' + ', '.join(f'`{n}`' for n in dict.fromkeys(names)) + '. '
          + ' '.join(f'({lt}) `{tx}`' for lt, tx, _ in sh['options']) + '\n\n')
    it = items[key]
    if flow:
        _, p = F.draw(it)
        t += f'![Flowchart of {sh["title"].replace("`", "")}]({REL}/{p.name}){{ width="420" }}\n\n'
    t += code(numbered(src), 'text') + '\n'
    # the table of every value
    if len(a['runs']) <= 30:
        t += ('| ' + ' | '.join(f'`{n}`' for n in names) + ' | Output |\n|' + ':-:|' * len(names) + '---|\n')
        for vals, out, _ in a['runs']:
            t += '| ' + ' | '.join(str(v) for _, v in vals) + f' | {c(out) if not out.startswith("(") else out} |\n'
        t += '\n'
    else:
        t += (f'This program has **{len(a["outputs"])} different outputs**, too many for one table. Each number is '
              'chosen on its own, so any value of its range can stand in any place: the three numbers may be equal, '
              'and may come in any order.\n\n')
    poss = [lt for lt, _, p in sh['options'] if p]
    t += '**Answer.** ' + ' and '.join(f'({x})' for x in poss) + ' are possible.'
    for lt, tx, p in sh['options']:
        if not p:
            t += f' ({lt}) is impossible: {sh["why"][lt]}'
    t += f' Minimum and maximum: {sh["minmax"]}\n\n'
    return t, a


def page_166():
    t = head('Online for 16.6: "What possible outputs?"', 'section 16.6',
             'The method again, on `sizes.py` with its flowchart and the position strip in colour; every shape the papers '
             'use, each with its flowchart and the output for every value; and what each shape teaches. Every output was made by running the program for every value '
             'the random calls can give, and checked against 400 real runs.')
    t += ('**See it:** the [Possible outputs explorer](see-it-possible-outputs-explorer.md) lets you tick the options you '
          'think possible, then shows every output.\n\n')
    t += ('## Explained: The method, in four steps\n\n1. Write each random variable\'s **smallest and largest** value '
          '(`randint(a, b)`: a to b; `randrange()`: as `range()`).\n2. Work out what the program prints for the '
          'smallest values and for the largest, and, if needed, for every combination.\n3. For each option, find the '
          'values it **needs**, and check that they are within the ranges of step 1 (and that the items printed can '
          'come in that order).\n4. Answer the maximum and minimum from step 1.\n\n')
    t += pic('c16-col-position-strip.png', 'sizes.py: six sizes with positions 0 to 5; low can be 1, 2 or 3; high can be '
             '2, 3 or 4; XS and XXL can never be printed; one run with low 1 and high 3 prints S#M#L#', 720)
    t += ('*The book\'s `sizes.py` as a strip. `low` (blue) can start the output only at positions 1 to 3; `high` (green) '
          'can end it only at positions 2 to 4; so `"XS"` and `"XXL"` are never printed. Every output is a run of '
          'neighbours from `sizes[low]` to `sizes[high]`.*\n\n')
    it = F.items()['sizes']
    _, fp = F.draw(it)
    t += ('### The flowchart of `sizes.py` {#sizes}\n\nStep 2 of the method follows the flowchart: boxes 2 and 3 choose '
          '`low` and `high` once; the loop then prints the sizes from position `low` to position `high`. The orange path '
          'is one real run (seed 16).\n\n'
          f'![Flowchart of sizes.py, one run in orange]({REL}/{fp.name}){{ width="420" }}\n\n')
    t += ('## How the outputs below were made\n\nA program that uses `random` cannot be run once to find every output. '
          'So each program here was run once **for every value** each random call can give (a call to `randint(1, 3)` '
          'was made to give 1, then 2, then 3, and so on for every combination), and every output was kept. Then the '
          'program was run 400 times with the real `random` module (seeds 0 to 399): every output seen was in the '
          'list, and for every program with 30 outputs or fewer, every output in the list was seen.\n\n')
    t += '## Practice: Every shape the papers use\n\n'
    for key in ('sizes', 'q10', 'shape-loop', 'shape-count', 'shape-while', 'shape-prints', 'shape-step', 'shape-scaled'):
        s, a = shape_section(key, flow=key != 'sizes')
        if key == 'sizes':
            s = s.replace('*The shape:*', '*Its flowchart is [above](#sizes), with the method.* *The shape:*', 1)
        if key == 'q10':
            s = s.replace('*The shape:*', '*In the book: Q10, with the table of its options, given here before the '
                          'table of every output.* *The shape:*', 1)
            w2 = re.search(r'(?m)^Table: (The question above, position by position[^\n]*)\n\n((?:\|[^\n]*\n)+)', F.MD)
            ok(w2, 'W2')
            s = s.replace('**Answer.**', f'**{w2.group(1)}.**\n\n{w2.group(2)}\nEach column is checked on its own, '
                          'because each position is picked on its own: one cross makes the option impossible.\n\n'
                          '**Answer.**', 1)
        t += s
    t += ('## Explained: What the shapes teach\n\n| Shape | What to look for |\n|---|---|\n'
          '| A loop over a range of positions | The output is a run of neighbours; its first and last items give the two '
          'variables |\n| Positions picked separately | Each item may be any of its range: the items may repeat or go '
          'backwards |\n| A random count of turns | The count is chosen once: every item is printed the same number of '
          'times |\n| A while loop over a string | Find when the loop stops: that gives the number of parts |\n'
          '| Several `print()` lines | Each number is chosen on its own: check each against its range |\n'
          '| `randrange()` with a step | Only the numbers of the `range()`; the stop is never one of them |\n'
          '| `int()` of a scaled `random()` | From the start up to one less than start + scale |\n\n')
    write('more-16-6-possible-outputs.md', t)


# ================================================================ O12: 16.7
def page_167():
    t = head('Online for 16.7: the `statistics` module', 'section 16.7',
             '`mean()`, `median()` and `mode()` on more lists; a tie in `mode()`, and how it changed in Python 3.8; '
             'an int or a float from `mean()`; an even count; strings; the errors; the flowcharts of `week.py` and of '
             'the same three values without the module.')
    t += ('**See it:** the [Mean, median, mode](see-it-mean-median-mode.md) page works out the three values of any list '
          'of whole numbers you type.\n\n')
    exprs = ['statistics.mean([2, 4])', 'statistics.mean([1, 2])', 'statistics.mean([2.0, 4.0])',
             'statistics.mean([1, 2, 3, 4])', 'statistics.median([5, 1, 3])', 'statistics.median([1, 2, 3, 4])',
             'statistics.median([2, 4])', 'statistics.median([1, 3, 5, 7])', 'statistics.mode([3, 1, 3, 2])',
             'statistics.mode([1, 1, 2, 2])', 'statistics.mode([2, 2, 1, 1])', 'statistics.mode([5, 6, 7])',
             'statistics.mode("banana")', 'statistics.mode(["M", "L", "M", "S"])', 'statistics.median(["a", "c", "b"])']
    tb, rs = table('import statistics', exprs)
    t += ('## Explained: More lists\n\n'
          + pic('c16-col-mean-median.png', 'The week\'s sales 12, 7, 15, 9, 15, 4, 11 as dots on a number line: mean '
                '10.43, median 11. Below, the third day\'s 15 replaced by 200: the mean moves to 36.86, the median stays 11',
                720)
          + '*The book\'s figure in 16.7, in colour: one value far from the others pulls the mean (green) a long way; the '
            'median (orange), the middle of the sorted values, does not move.*\n\n'
          + pic('c16-mean-median.png', 'The same figure as printed in the book, in its line style', 600)
          + 'Each line below was run after `import statistics`.\n\n' + tb)
    ok(rs[0][1] == '3' and rs[1][1] == '1.5' and rs[2][1] == '3.0' and rs[5][1] == '2.5' and rs[6][1] == '3.0')
    ok(rs[9][1] == '1' and rs[10][1] == '2' and rs[11][1] == '5' and rs[12][1] == "'a'" and rs[14][1] == "'b'")
    t += ('**What the table shows.**\n\n- **`mean()` keeps whole numbers whole when it can.** The mean of 2 and 4 is the '
          'int 3; of 1 and 2, the float 1.5; of the floats 2.0 and 4.0, the float 3.0. (`sum([2, 4]) / 2` would give 3.0: '
          '`/` always gives a float.)\n- **The median of an even count is the mean of the middle two**, and it is a float '
          'even when the middle two are whole: the median of 2 and 4 is 3.0.\n- **A tie in `mode()` gives the value met '
          'first**: `[1, 1, 2, 2]` gives 1, but `[2, 2, 1, 1]` gives 2. With no repeat at all (`[5, 6, 7]`), every value '
          'is "most common" once, so the first, 5, is given.\n- **`mode()` works on anything that can be counted**: '
          'the letters of `"banana"`, sizes. `median()` of strings works for an odd count (the middle string in '
          'alphabetical order).\n\n')
    t += ('## Explained: A tie in `mode()`: the Python version matters\n\nUp to Python 3.7, `mode()` stopped with `StatisticsError: '
          'no unique mode` when two values were equally common. **From Python 3.8, it gives the first one met** (Python\'s '
          f'own documentation, "Changed in version 3.8"). This page was made with Python {PYV}. An older book or an old '
          'answer key may still say "error": in the exam, write the Python 3.8 answer and, if you like, add one line '
          'saying that older versions stopped with an error. `multimode()`, on the [Sometimes asked page]'
          '(sometimes-asked-more-on-modules.md), gives every value of a tie.\n\n')
    tb, rs = table('import statistics', ['statistics.mean([])', 'statistics.median([])', 'statistics.mode([])',
                                         'statistics.mean(["a", "b"])', 'statistics.median(["a", "b"])'])
    t += '## Explained: The errors\n\n' + tb
    ok(rs[0] == ('error', 'StatisticsError: mean requires at least one data point'))
    ok(rs[1] == ('error', 'StatisticsError: no median for empty data') and rs[2] == ('error', 'StatisticsError: no mode for empty data'))
    ok(rs[4][1].startswith('TypeError'), rs[4])
    t += ('An empty list has no mean, median or mode: `StatisticsError` is the module\'s own error. The mean of strings is '
          'a `TypeError`: they cannot be added. The median of an **even** count of strings is a `TypeError` too, because '
          'the two middle strings would have to be averaged.\n\n')
    t += flows(['week', 'no-module'], 'The section\'s program, and the same three values found without the module, as '
               'the table of section 16.7 describes.\n\n',
               heading='## Explained: The flowcharts of `week.py` and of the same three without the module')
    write('more-16-7-statistics.md', t)


# ================================================================ O15: Sometimes asked
def page_sometimes():
    t = head('Sometimes asked: more on modules', 'sections 16.2, 16.4, 16.5, 16.7',
             'Not named in the syllabus, but asked in some papers or found in the books: `help()`, `dir()`, docstrings, '
             '`__name__`, the Lib folder; other `math` functions; `choice()`, `shuffle()`, `sample()`, `uniform()`; '
             '`seed()` in full; `multimode()`.')
    hp = run('import math\nhelp(math.sqrt)\n', seed=None)
    ok(hp.startswith('Help on built-in function sqrt in module math:'), hp)
    t += ('## `help()`: what a function does, from Python itself\n\n`help()` prints the description that comes with a '
          'function or module. In the shell, `help(math.sqrt)` (after `import math`) gives:\n\n' + code(hp.strip(), 'text')
          + '\n`sqrt(x, /)` means: one argument; the `/` says it must be given by position. `help("math")` prints the '
          'whole module\'s description, every function with its line (press Q to leave a long one in a terminal).\n\n')
    d = run('import math\nnames = dir(math)\nprint(names[-8:])\n', seed=None)
    ok(d.startswith('[') and "'trunc'" in d, d)
    t += ('## `dir()`: every name inside a module\n\n`dir(math)` gives the list of the names in the module, in '
          'alphabetical order (names starting with `_` first); the last eight are:\n\n'
          + prog('import math\nnames = dir(math)\nprint(names[-8:])\n', seed=None) +
          '`dir()` with nothing inside the brackets gives the names the program itself knows: the namespace of '
          'section 16.2.\n\n')
    doc = val('math.floor.__doc__', setup='import math')
    t += ('## A docstring and `__doc__`\n\nThe description `help()` prints is the function\'s **docstring**, kept in '
          f'`__doc__`:\n\n| Expression | Python gives |\n|---|---|\n| `math.floor.__doc__` | {c(doc)} |\n\n'
          'A module of your own can have one too: a string in triple quotes as its first line (Chapter 6) becomes the '
          'module\'s `__doc__`.\n\n')
    names = run('import math, random\nprint(math.__name__, random.__name__)\nprint(__name__)\n', seed=None)
    ok(names == 'math random\n__main__\n')
    t += ('## A module\'s `__name__`\n\nEvery module knows its own name, in `__name__`. The program you run is given the '
          'name `"__main__"`:\n\n' + prog('import math, random\nprint(math.__name__, random.__name__)\nprint(__name__)\n',
                                          seed=None) +
          'Class XII uses this to write `if __name__ == "__main__":` in a module, for lines that should run only when '
          'the file itself is run, not when it is imported.\n\n')
    f = val('random.__file__.split("\\\\")[-2:]', setup='import random')
    ok(f == "['Lib', 'random.py']", f)
    t += ('## The Lib folder\n\nThe modules of the standard library written in Python are ordinary `.py` files, in the '
          'folder **Lib** of the folder where Python is installed. `random.__file__` gives the file\'s full path; its last '
          f'two parts are `{f}`. You may open `random.py` in IDLE (File → Open) and read how `randint()` is written; '
          'do not change it. Some modules, such as `math`, are built into Python in the language C, and have no `.py` '
          'file.\n\n')
    exprs = ['math.log(math.e)', 'math.log10(1000)', 'math.log(8, 2)', 'math.exp(1)', 'math.degrees(math.pi)',
             'math.radians(180)', 'math.hypot(3, 4)', 'math.isqrt(20)']
    tb, rs = table('import math', exprs)
    ok(rs[6][1] == '5.0' and rs[7][1] == '4')
    t += ('## Other functions of `math`\n\nSome books and papers use these. Each was run after `import math`. (The four '
          'more of NCERT\'s table, `factorial()`, `gcd()`, `fmod()` and `trunc()`, are on the [16.4 page]'
          '(more-16-4-math.md#in-ncert-its-table-of-math), with composition.)\n\n' + tb +
          '`log()` is the natural logarithm (base e) unless a base is given; `log10()` is the logarithm to base 10; '
          '`exp(x)` is eˣ; `degrees()` and `radians()` change an angle from one unit to the other; `hypot(3, 4)` is '
          '√(3² + 4²); `isqrt()` is the whole part of a square root.\n\n')
    src = ('import random\nrandom.seed(16)\nsizes = ["S", "M", "L", "XL"]\nprint(random.choice(sizes))\n'
           'cards = [1, 2, 3, 4, 5]\nrandom.shuffle(cards)\nprint(cards)\nprint(random.sample(range(1, 50), 6))\n'
           'print(random.uniform(1.5, 2.5))\n')
    out = run(src, seed=None)
    t += ('## `choice()`, `shuffle()`, `sample()` and `uniform()`\n\n' + prog(src, seed=None) +
          '| Function | What it does |\n|---|---|\n'
          '| `choice(seq)` | One item of a list, string or tuple, chosen at random |\n'
          '| `shuffle(lst)` | Puts the items of a **list** in a random order; changes the list, gives back `None` |\n'
          '| `sample(seq, k)` | k **different** items, without replacement: no item twice |\n'
          '| `uniform(a, b)` | A float from a to b |\n\n')
    rep = run('import random\nrandom.seed(16)\nprint(random.sample([1, 2, 3], 3))\nprint(random.choices([1, 2, 3], k=3))\n',
              seed=None)
    t += ('**With and without replacement.** `sample()` never repeats an item, as a draw from a bag where a ball taken out '
          'is not put back (**without replacement**). `choices(seq, k=n)` may repeat, as if each ball were put back '
          '(**with replacement**):\n\n' + prog('import random\nrandom.seed(16)\nprint(random.sample([1, 2, 3], 3))\n'
                                               'print(random.choices([1, 2, 3], k=3))\n', seed=None))
    ok(len(set(eval(rep.split('\n')[0]))) == 3)
    t += ('Book Q19 drew three **different** tokens with a loop; `random.sample(range(1, 601), 3)` does it in one '
          'line.\n\n')
    s = run('import random\nrandom.seed("Annual Day")\nprint(random.randint(1, 600))\nrandom.seed("Annual Day")\n'
            'print(random.randint(1, 600))\n', seed=None)
    a_, b_ = s.split()
    ok(a_ == b_)
    t += ('## `seed()` in full\n\n`random.seed(x)` starts the formula from x: the same x gives the same numbers in every run '
          'and on every computer with the same Python. x may be a whole number or a string. `random.seed()` with nothing '
          'takes a new start from the computer, as at the start of every program.\n\n'
          + prog('import random\nrandom.seed("Annual Day")\nprint(random.randint(1, 600))\nrandom.seed("Annual Day")\n'
                 'print(random.randint(1, 600))\n', seed=None) +
          'A seed is used to **test** a program that uses random numbers (as this book does) and to repeat a '
          'simulation; never for anything that must be secret, such as a real OTP.\n\n')
    tb, rs = table('import statistics', ['statistics.multimode([1, 1, 2, 2, 3])', 'statistics.multimode([4, 5, 4])',
                                         'statistics.mode([1, 1, 2, 2, 3])'])
    ok(rs[0][1] == '[1, 2]' and rs[1][1] == '[4]')
    t += ('## `multimode()`\n\n`multimode()` gives a **list** of every most-common value; `mode()` gives only the first '
          'one:\n\n' + tb)
    write('sometimes-asked-more-on-modules.md', t)


# ================================================================ O16: Beyond
def page_beyond():
    t = head('Further study: more about modules', 'sections 16.2, 16.3, 16.5',
             'Not in the syllabus: how `import` finds a module; packages, libraries and `pip`; `datetime`; '
             '`collections.Counter`; `math.pow()` and very large numbers; and the end of a scaled float range.')
    extra = {'store_info.py': STORE_INFO}
    src = 'import sys\nimport store_info\nprint(sys.path[0] == "" or store_info.__file__.startswith(sys.path[0]))\n'
    out, err = screen(src, extra=extra)
    ok(out.endswith('True\n') and err == '', (out, err))
    t += ('## How `import` finds a module\n\nWhen Python meets `import store_info`, it first looks among the modules '
          'already loaded (that is why a module runs only once). If it is not there, Python looks through a list of '
          'folders, in order, and takes the **first** file of that name it finds:\n\n'
          '1. **The folder of the program being run** (or, in the shell, the current folder).\n'
          '2. The folders named in the setting `PYTHONPATH`, if there is one.\n'
          '3. The standard library (the **Lib** folder and the modules built into Python).\n'
          '4. The folder of installed modules, **site-packages**.\n\n'
          'The list is `sys.path` (module `sys`). Because the program\'s own folder comes first, a file `random.py` '
          'beside your program is found before the real `random`: the file-name trap of section 16.3. A module that is '
          'found nowhere gives `ModuleNotFoundError`.\n\n')
    t += ('## Packages, libraries and `pip`\n\nA **package** is a folder of modules; a module inside it is named with a '
          'dot, the folder first: `json.decoder` is the module `decoder` of the package `json`. (`os.path` looks the same, '
          'but `os` is a module, not a package: `os` itself sets up the name `os.path`.) A **library** is a collection of modules and packages for one kind of work. '
          'Thousands of libraries written by others are kept on PyPI, the Python Package Index; the program **`pip`** '
          'installs one into site-packages with one command typed in the terminal (not in Python): `pip install '
          '<name>`. Class XII uses libraries installed this way (for data and graphs).\n\n')
    src = ('import datetime\nsale = datetime.date(2026, 12, 25)\ntoday = datetime.date(2026, 12, 5)\n'
           'print(sale - today)\nprint((sale - today).days, "days to the sale")\nprint(sale.strftime("%d %B %Y"))\n')
    out = run(src, seed=None)
    ok(out == '20 days, 0:00:00\n20 days to the sale\n25 December 2026\n', out)
    t += ('## `datetime`: dates and times\n\nThe module `datetime` works with dates. A date minus a date is a length of '
          'time, whose `.days` is the number of days (Chapter 7 left dates for this chapter):\n\n' + prog(src, seed=None)
          + '`datetime.date.today()` gives today\'s date when the program runs (not shown here: it changes every '
          'day).\n\n')
    src = ('from collections import Counter\nsizes = ["M", "L", "M", "S", "M", "XL", "L", "M"]\ncount = Counter(sizes)\n'
           'print(count)\nprint(count["M"], count["XXL"])\nprint(count.most_common(2))\n')
    out = run(src, seed=None)
    ok(out == "Counter({'M': 4, 'L': 2, 'S': 1, 'XL': 1})\n4 0\n[('M', 4), ('L', 2)]\n", out)
    src2 = ('sizes = ["M", "L", "M", "S", "M", "XL", "L", "M"]\ncount = {}\nfor s in sizes:\n'
            '    count[s] = count.get(s, 0) + 1\nprint(count)\n')
    out2 = run(src2, seed=None)
    ok(out2 == "{'M': 4, 'L': 2, 'S': 1, 'XL': 1}\n")
    t += ('## `collections.Counter`: Chapter 15\'s counting dictionary, ready-made\n\nChapter 15 counted with a '
          'dictionary and `get()`:\n\n' + prog(src2, seed=None) + 'The module `collections` has `Counter`, which does the '
          'counting in one call. A `Counter` is a dictionary that gives 0 for a missing key (no `KeyError`), and '
          '`most_common(n)` gives the n commonest items, commonest first:\n\n' + prog(src, seed=None))
    tb, rs = table('import math', ['2 ** 100', 'math.pow(2, 100)', 'len(str(2 ** 1000))', 'math.pow(2, 1000)',
                                   'math.pow(10, 400)', 'len(str(10 ** 400))'])
    ok(rs[4] == ('error', 'OverflowError: math range error') and rs[5][1] == '401')
    t += ('## `math.pow()` and very large numbers\n\nAn int in Python can be as long as memory allows (Chapter 7); a '
          'float cannot be larger than about 1.8 × 10³⁰⁸. `**` with whole numbers keeps an int; `math.pow()` always '
          'gives a float:\n\n' + tb +
          '`2 ** 1000` has 302 digits, all exact; `math.pow(2, 1000)` keeps only about 16 of them. `10 ** 400` is a '
          'whole number of 401 digits, but as a float it is too large: `OverflowError`.\n\n')
    v1 = val('0.9999999999999999 * 20 + 15', setup='')
    v2 = val('int(0.9999999999999999 * 20 + 15)', setup='')
    v3 = val('0.9999999999999999 < 1', setup='')
    ok(v1 == '35.0' and v2 == '35' and v3 == 'True')
    t += ('## The end of a scaled range\n\nThe book says that `random.random() * (35 - 15) + 15` is a float from 15.0 up '
          'to, **not including**, 35.0. That is true of the exact numbers. But floats are rounded (Chapter 7), and the '
          'largest value `random()` can give, 0.9999999999999999, scaled this way, is rounded to 35.0:\n\n'
          f'| Expression | Python gives |\n|---|---|\n| `0.9999999999999999 < 1` | `{v3}` |\n'
          f'| `0.9999999999999999 * 20 + 15` | `{v1}` |\n| `int(0.9999999999999999 * 20 + 15)` | `{v2}` |\n\n'
          'So, very rarely (about once in 10¹⁶ calls), `int(random.random() * 20 + 15)` could give 35, which the '
          '"up to, not including" rule says it never gives. For whole numbers, use `randint(15, 34)` or `randrange(15, '
          '35)`, which work with whole numbers and never meet this. **In the exam**, answer by the rule: up to, not '
          'including, 35.\n\n')
    write('beyond-more-about-modules.md', t)


# ================================================================ O17: bridge
def page_bridge():
    t = head('Bridge to Class XII: a module of your own with functions', 'section 16.3',
             'Not in the Class XI syllabus: the store\'s `store_info.py` grown into a module with functions, as Class XII '
             'writes it; and two modules Class XII uses for files.')
    mod = ('# The store\'s settings and its rules\nimport math\nBAG_SIZE = 6\nDELIVERY_CHARGE = 49\n'
           'prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299}\n\ndef bags_needed(items):\n'
           '    return math.ceil(items / BAG_SIZE)\n\ndef bill(item, qty):\n    return prices[item] * qty + DELIVERY_CHARGE\n')
    use = 'import store_info\nprint(store_info.bags_needed(27))\nprint(store_info.bill("Cap", 2))\n'
    out, err = screen(use, extra={'store_info.py': mod})
    ok(out == '5\n647\n' and err == '', (out, err))
    t += ('## The module with two functions\n\nIn Class XI, `store_info.py` holds **values**. In Class XII, a module also '
          'holds **functions of your own**, written with `def` (define). `store_info.py`:\n\n' + code(numbered(mod), 'text')
          + '\n- **Line 2.** A module may import other modules.\n'
          '- **Line 7.** `def bags_needed(items):` begins a function named `bags_needed`; `items` is its **parameter**, '
          'the name its argument is tied to when it is called.\n'
          '- **Line 8.** `return` gives back the value of the call: the ceiling of the items divided by the bag size.\n'
          '- **Lines 10 and 11.** A second function, with two parameters: the bill for `qty` items of one kind, with '
          'the delivery charge.\n\nA program in the same folder imports the module and calls its functions with the dot, '
          'exactly as it calls `math.ceil()`:\n\n' + prog(use, extra={'store_info.py': mod}) +
          '`bags_needed(27)` gives 5, as `bags.py` did; `bill("Cap", 2)` gives 299 × 2 + 49 = 647.\n\n')
    t += ('## Two modules Class XII uses for files\n\n| Module | What Class XII uses it for |\n|---|---|\n'
          '| `pickle` | Saving Python values (lists, dictionaries) in a **binary file** and reading them back |\n'
          '| `csv` | Reading and writing **CSV files**, the comma-separated tables a spreadsheet opens |\n\n'
          'Both come with Python, like `math`: `import pickle`, `import csv`.\n\n')
    write('bridge-to-class-xii.md', '---\nsyllabus: further\n---\n\n' + t)


# ================================================================ O-I: the Exam Bytes of book v12
def exam_bytes():
    """O-I of plan v11-1: the 7 Exam Bytes of book v12, in the order of the book, each fact checked by Python (Chapter
    15's page is the model). Each byte is found by its first words, not by its position."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(16)
    t = ('# Revise: Exam Bytes of Chapter 16\n\n*Chapter 16 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all 7 of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', F.MD, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 7, len(blocks))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt, b[:40])
        where = (f'Section {sec.split()[0]}' if re.match(r'16\.\d+ ', sec) else
                 'Questions' if sec.startswith(('Questions', 'Quick practice')) else 'End of the chapter')
        title, body = mt.group(1).rstrip('.:,?'), mt.group(2).strip()
        if body[:1].islower() or body[:1] in ',;':
            body = f'**{mt.group(1)}**' + ('' if body[:1] in ',;' else ' ') + body
        t += f'## {where}: {title}\n\n{body}\n\n'
    B = [b for _, b in blocks]

    def by(start):
        hit = [b for b in B if b.startswith('**' + start)]
        ok(len(hit) == 1, start)
        return hit[0] if hit else ''

    ok(run('import math\nprint(math.ceil(4.2), math.floor(4.7), math.sqrt(16), math.pow(2, 3), math.fabs(-4))\n',
           seed=None) == '5 4 4.0 8.0 4.0\n' and 'the floats 4.0, 8.0 and 4.0' in by('An int or a float?'))
    ok(val('statistics.median([12, 7, 15])') == '12' and 'is 12, not 7' in by('`median()` sorts first'))
    ok(val('(round(2.5), round(3.5))', setup='') == '(2, 4)' and '`round(3.5)` is 4' in by('`round(2.5)` is 2'))
    ok(message_of('import random\nrandom.randint(5, 3)\n') == 'ValueError: empty range in randrange(5, 4)'
       and '`ValueError: empty range in randrange(5, 4)`' in by('An empty range'))
    ok(message_of('import math\nmath.sqrt(-1)\n') == 'ValueError: math domain error'
       and '`ValueError: math domain error`' in by('No square root'))
    ok(val('statistics.mode([1, 1, 2, 2])') == '1' and 'is 1' in by('A tie in `mode()`'))
    ok(message_of('from math import sqrt\nmath.sqrt(4)\n').startswith("NameError: name 'math' is not defined")
       and '`NameError`' in by('`from` adds no module name'))
    t += ('Each Exam Byte is also a card on the [flashcards page](flashcards.md). Every value on this page was checked by '
          'running Python.\n\n')
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-A and O-J of plan v11-1): every "Online for 16.x" paragraph of the newest book version names labelled
    items; each is a labelled heading of its page, in the printed order, and the page has no other labelled heading. The
    count in words ("Four items") must equal the items named. Code spans are masked before the *...* labels are read."""
    pages = {'16.1': 'more-16-1-why-modules.md', '16.2': 'more-16-2-importing.md', '16.3': 'more-16-3-your-own-module.md',
             '16.4': 'more-16-4-math.md', '16.5': 'more-16-5-random.md', '16.6': 'more-16-6-possible-outputs.md',
             '16.7': 'more-16-7-statistics.md'}
    words = {'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8}
    lab = r'(Explained|Practice|See it|Try it|Flowcharts|Sometimes asked|Beyond the syllabus|Compare|Common mistakes|In NCERT)'
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* (\w+) (?:items?|parts?)[,.] (.*)', F.MD)
        ok(m, sec)
        body = re.sub(r'`[^`]*`', lambda x: x.group(0).replace('*', '\x01'), m.group(2))
        named = [seg.replace('\x01', '*').replace('`', '').rstrip(':., ') for seg in re.findall(r'\*([^*]+)\*', body)
                 if re.match(lab + ':', seg)]
        ok(len(named) == words.get(m.group(1), 0), f'{sec}: the book says "{m.group(1)}" and names {len(named)}')
        heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*?)(?: \{#[^}]*\})?$', (D / f).read_text(encoding='utf-8'))]
        labelled = [h for h in heads if re.match(lab + ':', h)]
        want = []
        for item in named:
            k = ' '.join(item.split()[:4]).lower().rstrip(',:')
            hit = [h for h in labelled if h.lower().startswith(k)]
            ok(hit, f'{sec}: "{item}" is not a heading of {f}')
            want += hit[:1]
        ok(want == labelled, (sec, want, labelled))
    print(f'promises: {len(pages)} paragraphs match their pages')


# ================================================================ O1 index and O24
PAGES = [  # file, title, group, section
    ('more-16-1-why-modules.md', 'Online for 16.1: built in or in a module, counted; module, package, library', 'syllabus', '16.1'),
    ('more-16-2-importing.md', 'Online for 16.2: every form run, the names traced, `*` both ways, the errors', 'syllabus', '16.2'),
    ('see-it-import-visualiser.md', 'Import visualiser', 'syllabus', '16.2'),
    ('more-16-3-your-own-module.md', 'Online for 16.3: two programs, runs once, the file-name trap', 'syllabus', '16.3'),
    ('more-16-4-math.md', 'Online for 16.4: more values, formulas as expressions, four flowcharts, NCERT\'s table', 'syllabus', '16.4'),
    ('more-16-5-random.md', 'Online for 16.5: every range checked, scaling, five flowcharts', 'syllabus', '16.5'),
    ('see-it-random-lab.md', 'Random lab: throw a dice 600 times', 'syllabus', '16.5'),
    ('more-16-6-possible-outputs.md', 'Online for 16.6: every shape of the papers, every output', 'syllabus', '16.6'),
    ('see-it-possible-outputs-explorer.md', 'Possible outputs explorer', 'syllabus', '16.6'),
    ('more-16-7-statistics.md', 'Online for 16.7: more lists, a tie, the errors, two flowcharts', 'syllabus', '16.7'),
    ('see-it-mean-median-mode.md', 'Mean, median, mode of any list', 'syllabus', '16.7'),
    ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'syllabus', 'every section and the questions'),
    ('revise-chapter-map.md', 'The whole chapter map', 'syllabus', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 11 exam tips of the chapter', 'syllabus', 'the whole chapter'),
    ('questions/index.md', 'Questions with answers, by type', 'syllabus', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'syllabus', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'syllabus', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 16 cheat sheet (printable A4)', 'syllabus', 'the whole chapter'),
    ('practice-colab-notebook.md', 'Python modules notebook', 'syllabus', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'syllabus', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'syllabus', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'syllabus', 'end of the chapter'),
    ('sometimes-asked-more-on-modules.md', '`help()`, `dir()`, other `math` functions, `choice()`, `shuffle()`, `sample()`, `seed()`', 'sometimes', '16.2, 16.4, 16.5, 16.7'),
    ('beyond-more-about-modules.md', 'How `import` finds a module, `pip`, `datetime`, `Counter`, big numbers', 'further', '16.2, 16.3, 16.5'),
    ('bridge-to-class-xii.md', 'Bridge to Class XII: a module with functions', 'further', '16.3'),
    ('compare-modules-in-java-and-c.md', 'Modules in Python, Java and C', 'further', '16.2'),
]
GROUPS = [('syllabus', 'For the exam', 'In syllabus'), ('sometimes', 'Sometimes asked', 'Sometimes asked'),
          ('further', 'Further study (not in syllabus)', 'Not in syllabus')]
NCERT = [('7.5.1 Built-in functions; modules', '16.1'), ('7.6 Python standard library: modules', '16.1'),
         ('7.6.1 Importing a module: import, from', '16.2'), ('Module math (table of functions)', '16.4'),
         ('Module random (table of functions)', '16.5'), ('Module statistics (table of functions)', '16.7'),
         ('7.6.2 Creating a user-defined module (with functions)', '16.3 (values); functions: Bridge to Class XII'),
         ('"What possible outputs?" (not a section of NCERT; the papers\' favourite question)', '16.6')]


def index():
    t = ('# Chapter 16: Python Modules\n\nThe online pages of Chapter 16 of *Computer Science with Python, CBSE Class '
         'XI*, in three groups. The tag says whether a page is for the exam.\n\n'
         + pic('c16-col-lucky-draw.png', 'The store app\'s lucky-draw screen: orders 1001 to 1600, the winning order '
               '1371 drawn by random.randint(1001, 1600), with the code beside it') +
         '*The store\'s lucky draw on a phone. One line, `random.randint(1001, 1600)`, chooses the winning order; every '
         'order from 1001 to 1600, both ends included, has the same chance. The run shown is the book\'s (made with a '
         'seed).*\n\n')
    for g, title, tag in GROUPS:
        rows = [(f, ti, s) for f, ti, gg, s in PAGES if gg == g]
        t += f'## <span class="syl-head syl-head--{g}"></span>{title}\n\n'
        t += '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, ti, s in rows:
            t += f'| [{ti}]({f}) | <span class="syl-tag syl-tag--{g}">{tag}</span> | {s} |\n'
        t += '\n'
    t += ("## For teachers: this chapter in NCERT's order\n\nNCERT teaches modules at the end of its chapter 7 "
          '(Functions), sections 7.5 and 7.6, after user-defined functions, which are Class XII in the syllabus. This '
          'book teaches modules without functions of your own (a module of values in 16.3; functions on the Bridge '
          'page), gives each import form with the names it adds, and gives "What possible outputs?" a section of its '
          'own, because the papers ask it most.\n\n| NCERT Class XI | This book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT))
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 16', 'the end of the chapter',
             'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter, and the four See-it '
             'pages.')
    p += links([('questions/index.md', 'Questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, case studies, predict the output, possible outputs, find the error, write the program, formulas as expressions'),
                ('see-it-possible-outputs-explorer.md', 'Possible outputs explorer', 'Tick the options you think possible; see every output and why'),
                ('see-it-import-visualiser.md', 'Import visualiser', 'Choose an import line; see the names the program knows, and what each name gives'),
                ('see-it-random-lab.md', 'Random lab', 'A dice thrown 600 times with each of three functions, drawn as bars'),
                ('see-it-mean-median-mode.md', 'Mean, median, mode', 'Type a list of whole numbers; see the three values and how each was found'),
                ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Every program of the chapter, in the sections and in the questions: flowchart, program matched to the boxes, screen'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 11 exam tips printed in the chapter, in one place'),
                ('more-16-6-possible-outputs.md', 'Every shape of "possible outputs"', 'Eight programs with every output listed'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
                ('practice-colab-notebook.md', 'Python modules notebook', 'Import forms, math, random with a seed, possible outputs, statistics; fix-it cells with self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


if __name__ == '__main__':
    page_161()
    page_162()
    page_163()
    page_164()
    page_165()
    page_166()
    page_167()
    page_sometimes()
    page_beyond()
    page_bridge()
    exam_bytes()
    index()
    promises()
    print(f'{checks[0]} checks (Python {PYV})')
