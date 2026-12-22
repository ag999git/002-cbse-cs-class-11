"""Chapter 16 homework sheets and their answer key (6 Dec 2026; online plan ch16-online-plan-v8-1.md, O21), as Chapters
9 to 15: three sheets without answers (A short answers; B what Python gives: values, short programs and one "what
possible outputs?" question; C write the program), and the key on its own page, so that a teacher can give the sheets
and keep the key. The values are new (none is on the question pages or in print); every value, screen and message is
made by Python; the possible outputs are found by ch16_outputs (every value of every random call, checked against 400
real runs); every model program is run (random ones with the book's hidden seed 16, and the key says so).
Run from the repository root:  python tools/ch16_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch16_outputs as O  # noqa: E402
from ch16_common import D, PYV, SEED, checks, evals, message_of, ok, screen  # noqa: E402

SHORT = [
    ('What is the standard library? Name three of its modules and one function of each.',
     'The modules that come with Python, so nothing has to be installed to use them: for example `math` (`sqrt()`), '
     '`random` (`randint()`) and `statistics` (`mean()`).', '16.1'),
    ('Differentiate between `import statistics as st` and `from statistics import mean`. How is `mean()` called after '
     'each?',
     'After `import statistics as st`, only the alias `st` is added; the call is `st.mean(data)`, and the name '
     '`statistics` is not known. After `from statistics import mean`, only the name `mean` is added; the call is '
     '`mean(data)`.', '16.2'),
    ('Why is `from math import *` not a good habit in a long program?',
     'It adds every public name of `math` at once, without listing them: a reader cannot see where a name came from, '
     'and a name of the program (such as `e` or `pi`) can be replaced without warning.', '16.2'),
    ('A student saves her program as `random.py` and writes `import random` in it. What goes wrong, and why?',
     'Python finds her own file first (the folder of the program is searched before the library), so `import random` '
     'imports her program instead of the module, and `random.randint` is not found. Rename the file.', '16.3'),
    ('What do `math.ceil(-2.5)` and `math.floor(-2.5)` give? Why?',
     '`-2` and `-3`: `ceil()` gives the nearest whole number at or above, `floor()` the nearest at or below, and on the '
     'number line −2 is above −2.5, −3 below it.', '16.4'),
    ('Differentiate between `random.randint(1, 10)` and `random.randrange(1, 10)`.',
     'Both give a random whole number starting at 1. `randint()` includes the end (1 to 10); `randrange()` stops '
     'before it (1 to 9), like `range()`.', '16.5'),
    ('Why does a program with `random.seed(5)` print the same "random" numbers in every run?',
     'The numbers are pseudo-random: a formula makes each from the one before. The seed sets the starting point, so '
     'the same seed gives the same numbers in the same order.', '16.5'),
    ('For the list `[4, 9, 4, 1, 7]`, give the mean, median and mode, and say what each tells.',
     'Mean 5 (the total 25 shared equally among 5); median 4 (the middle value of the sorted list 1, 4, 4, 7, 9); '
     'mode 4 (the value seen most often).', '16.7'),
]

M = 'import math'
VALUES = [
    ('math.sqrt(81) + 1', M), ('math.pow(3, 2)', M), ('math.ceil(7.01)', M), ('math.floor(-0.5)', M),
    ('math.fabs(-12)', M), ('round(math.pi, 3)', M), ('math.sqrt(2) ** 2 == 2', M),
    ('statistics.mean([2, 4, 9])', 'import statistics'), ('statistics.median([8, 3, 6, 1])', 'import statistics'),
    ('statistics.mode(["S", "M", "M", "L"])', 'import statistics'),
]

PROGRAMS = [
    ('import math\nr = 3\narea = math.pi * r ** 2\nprint(round(area, 2), math.ceil(area))', ()),
    ('from statistics import mean, median\nruns = [45, 12, 78, 12, 33]\nprint(mean(runs), median(runs))', ()),
]

# A "what possible outputs?" question: options and the reason for each impossible one; checked by the engine.
POSS = ('import random\nsizes = ["XS", "S", "M", "L", "XL"]\na = random.randint(1, 2)\nb = random.randrange(2, 5, 2)\n'
        'print(sizes[a], sizes[b], sep="/")')
POSS_OPTS = [('S/M', True), ('M/XL', True), ('XS/M', False), ('M/L', False)]
POSS_WHY = {'c': '`"XS"` is position 0, and `a` is at least 1.',
            'd': '`"L"` is position 3, and `b` is 2 or 4 (`range(2, 5, 2)`), never 3.'}
POSS_MM = '`a`: 1 and 2; `b`: 2 and 4.'

WRITE = [
    ('Read the area of a square plot in square metres and print its side and the length of fence needed round it '
     '(4 × the side), each rounded up to the next whole metre with `math.ceil()`.',
     'import math\narea = float(input("Area: "))\nside = math.sqrt(area)\nprint("Side:", math.ceil(side))\n'
     'print("Fence:", math.ceil(4 * side))',
     ('200',), False),
    ('Read the three sides of a triangle and print its area by Heron\'s formula: s = (a + b + c) / 2, '
     'area = √(s(s − a)(s − b)(s − c)).',
     'import math\na = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\ns = (a + b + c) / 2\n'
     'print("Area:", math.sqrt(s * (s - a) * (s - b) * (s - c)))',
     ('5', '6', '7'), False),
    ('Throw two dice 5 times. Print each pair, and "Doubles!" when both dice show the same number.',
     'import random\nfor i in range(5):\n    d1 = random.randint(1, 6)\n    d2 = random.randint(1, 6)\n'
     '    print(d1, d2)\n    if d1 == d2:\n        print("Doubles!")',
     (), True),
    ('Throw a dice 20 times, keeping the throws in a list; print the list and the throw that came most often, using '
     'the module `statistics`.',
     'import random\nimport statistics\nthrows = []\nfor i in range(20):\n    throws.append(random.randint(1, 6))\n'
     'print(throws)\nprint("Most often:", statistics.mode(throws))',
     (), True),
]


def indent(s, k=3):
    return '\n'.join(' ' * k + ln for ln in s.split('\n'))


def main():
    hw = ('# Homework sheets: Chapter 16\n\n*Chapter 16 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 16\n\n*Chapter 16 · Practice. Every value and every screen was '
           f'made by running Python {PYV}; every model program was run.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    # Sheet A's facts, by Python
    rs = evals('import math', ['math.ceil(-2.5)', 'math.floor(-2.5)'])
    ok([r[1] for r in rs] == ['-2', '-3'], rs)
    rs = evals('import statistics as s\nL = [4, 9, 4, 1, 7]', ['s.mean(L)', 's.median(L)', 's.mode(L)', 'sorted(L)'])
    ok([r[1] for r in rs] == ['5', '4', '4', '[1, 4, 4, 7, 9]'], rs)
    ok(message_of('from math import sqrt\nprint(math.sqrt(4))').startswith("NameError: name 'math' is not defined"))
    ok(screen('import random\nrandom.seed(5)\nprint(random.randint(1, 99))', seed=None)[0]
       == screen('import random\nrandom.seed(5)\nprint(random.randint(1, 99))', seed=None)[0])
    out, msg = screen('import random\nprint(random.randint(1, 6))', seed=None, extra={'random.py': 'x = 1\n'})
    ok(msg.startswith('AttributeError') and 'randint' in msg, msg)
    ok(evals('import math', ['"pi" in dir(math)', '"e" in dir(math)'])[1][1] == 'True')

    hw += ('\n## Sheet B: what does Python give? (1 mark each, 2 for a program)\n\nWrite the value of each expression '
           '(or the error), then what each program prints. The module named before each group has been imported.\n\n')
    key += '\n## Sheet B\n\n'
    n = 0
    key_rows = []
    last = None
    for e, setup in VALUES:
        if setup != last:
            hw += f'\nAfter `{setup}`:\n\n'
            last = setup
        r = evals(setup, [e])[0]
        ok(r[0] == 'value', (e, r))
        n += 1
        hw += f'{n}. `{e}`\n'
        key_rows.append(f'{n}. `{r[1]}`')
    key += '\n'.join(key_rows) + '\n\n'
    hw += '\n'
    for src, typed in PROGRAMS:
        n += 1
        out, msg = screen(src, typed)
        ok(msg == '', (src, msg))
        hw += f'{n}. What does this program print?\n\n   ```python\n{indent(src)}\n   ```\n\n'
        key += f'{n}. The screen:\n\n   ```text\n{indent(out.rstrip())}\n   ```\n\n'
    # the possible-outputs question
    n += 1
    listed, real = O.check_against_python(POSS)
    outs = [O.shown(o) for o in listed]
    letters = 'abcd'
    for k, (tx, poss) in enumerate(POSS_OPTS):
        ok((tx in outs) == poss, (tx, outs))
        ok(poss or letters[k] in POSS_WHY)
    opts = ' '.join(f'({letters[k]}) `{tx}`' for k, (tx, _) in enumerate(POSS_OPTS))
    hw += (f'{n}. What possible outputs are expected? Give the minimum and maximum value of `a` and `b`. {opts} '
           f'*(2 marks)*\n\n   ```python\n{indent(POSS)}\n   ```\n\n')
    good = [f'({letters[k]})' for k, (_, p) in enumerate(POSS_OPTS) if p]
    key += f'{n}. ' + ' and '.join(good) + ' are possible.'
    for k, (_, p) in enumerate(POSS_OPTS):
        if not p:
            key += f' ({letters[k]}) is impossible: {POSS_WHY[letters[k]]}'
    key += f' Minimum and maximum: {POSS_MM} Every output: ' + '; '.join(f'`{x}`' for x in outs) + '.\n\n'
    ok(len(outs) == 4, outs)

    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += ('\n## Sheet C\n\nEach is one possible program; each was run. A program with random numbers gives other '
            f'numbers in every run; the run shown used the seed {SEED}.\n\n')
    for i, (task, src, typed, rnd) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (task, msg))
        hw += f'{i}. {task}\n'
        key += (f'{i}. A program:\n\n   ```python\n{indent(src)}\n   ```\n\n   *A run{" (seed " + str(SEED) + ")" if rnd else ""}:*'
                f'\n\n   ```text\n{indent(out.rstrip())}\n   ```\n\n')
    out, _ = screen(WRITE[0][1], WRITE[0][2])
    ok(out.endswith('Side: 15\nFence: 57\n'), out)      # the square root of 200 is 14.14...
    # Heron for 5, 6, 7 is 6 * sqrt(6)
    out, _ = screen(WRITE[1][1], WRITE[1][2])
    ok(abs(float(out.split('Area:')[1]) - 6 * 6 ** 0.5) < 1e-9, out)
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {n} + {len(WRITE)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
