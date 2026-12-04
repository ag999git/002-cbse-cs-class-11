"""Chapter 14 homework sheets and their answer key (4 Dec 2026; online plan ch14-online-plan-v4-1.md, O21), as Chapters
9 to 13: three sheets without answers (A short answers; B what Python gives: values and short programs; C write the
program), and the key on its own page, so that a teacher can give the sheets and keep the key. The tuples are new
(none is on the question pages or in print); every value, screen and message is made by Python, and every model program
is run.
Run from the repository root:  py -3.12 tools/ch14_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch14_common import D, PYV, checks, evals, ok  # noqa: E402
from ch14_typed_questions import screen  # noqa: E402

SHORT = [
    ('How many items has `("Tea", ("Milk", "Sugar"), ())`? Explain.',
     'Three: the string `"Tea"`, the inner tuple (one item) and the empty tuple.', '14.1'),
    ('What is the type of `("Tea")`, and of `("Tea",)`? Why are they different?',
     '`str` and `tuple`: brackets alone only group; the comma makes the tuple.', '14.2'),
    ('For `t = ("N", "E", "S", "W")`, give the forward and the backward position of `"E"`.', 'Forward 1, backward −3 (1 − 4).', '14.3'),
    ('Why does `t[0] = "X"` fail for a tuple `t`? Write one line that gives `t` a new first item.',
     'A tuple is immutable (`TypeError: \'tuple\' object does not support item assignment`); `t = ("X",) + t[1:]` makes a new tuple.', '14.4'),
    ('Why does a tuple have `count()` and `index()` but no `sort()`?',
     'The two methods only read the tuple; `sort()` would change it, which a tuple does not allow. Use `sorted()`, which gives a list.', '14.5'),
    ('Write the swap of `a` and `b` in one line and say why no third name is needed.',
     '`a, b = b, a`: the right side is packed into a tuple of the two old values first, then unpacked into the names.', '14.6'),
    ('For `R = (("Mon", 6), ("Tue", 8))`, write expressions for `"Tue"` and for 6.', '`R[1][0]` and `R[0][1]`.', '14.7'),
    ('Differentiate between `"a=b=c".partition("=")` and `"a=b=c".split("=")`.',
     "`partition()` gives the tuple `('a', '=', 'b=c')` (cut at the first `=` only); `split()` gives the list `['a', 'b', 'c']`.", '14.8'),
]

# (expression, setup)
W = 'w = (6, 2, 9, 4, 7, 1)'
VALUES = [
    ('w[1:4]', W), ('w[-3:]', W), ('w[::2]', W), ('w[5:2:-1]', W), ('w[7:]', W), ('w.index(9) + w.count(7)', W),
    ('tuple(sorted(w))[-2]', W), ('("Hi",) * 2 + ("!",)', ''), ('"pa" in ("pan", "map")', ''),
    ('"10:45".partition(":")[2]', ''), ('divmod(100, 7)', ''), ('len(((1, 2), (3,), ()))', ''),
]

PROGRAMS = [
    ('t = (4, 5)\nu = t\nt = t + (6,)\nprint(t, u, t is u)', ()),
    ('a, b, c = 2, 5, 9\na, b, c = c, a, b\nprint(a, b, c)', ()),
    ('T = (("Asha", 7), ("Ravi", 9))\ntotal = 0\nfor name, n in T:\n    total = total + n\n    print(name[0], total)', ()),
]

# (task, model program, typed)
WRITE = [
    ('Read numbers typed on one line into a tuple and print the smallest number and its first position.',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nsmall = min(T)\nprint(small, T.index(small))',
     ('8 3 6 3 9',)),
    ('Read a time as hours:minutes (for example 7:45) and print how many minutes have passed since midnight.',
     'h, sep, m = input("Time: ").partition(":")\nprint(int(h) * 60 + int(m))', ('7:45',)),
    ('Read numbers typed on one line into a tuple and print a new tuple of the numbers greater than their average.',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\navg = sum(T) / len(T)\nbig = ()\nfor x in T:\n'
     '    if x > avg:\n        big = big + (x,)\nprint(big)', ('4 10 6 12 3',)),
    ('A nested tuple holds (name, age) records. Read an age and print the names of everyone older.',
     'people = (("Asha", 15), ("Ravi", 17), ("Neha", 16))\nage = int(input("Age: "))\nfor name, a in people:\n'
     '    if a > age:\n        print(name)', ('15',)),
]


def indent(s, k=3):
    return '\n'.join(' ' * k + ln for ln in s.split('\n'))


def main():
    hw = ('# Homework sheets: Chapter 14\n\n*Chapter 14 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 14\n\n*Chapter 14 · Practice. Every value and every screen was '
           f'made by running Python {PYV}; every model program was run.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    rs = evals('', ['len(("Tea", ("Milk", "Sugar"), ()))', 'type(("Tea")).__name__', 'type(("Tea",)).__name__',
                    '("N", "E", "S", "W").index("E")', '(("Mon", 6), ("Tue", 8))[1][0]', '(("Mon", 6), ("Tue", 8))[0][1]',
                    '"a=b=c".partition("=")', '"a=b=c".split("=")', 'hasattr((), "sort")'])
    ok([r[1] for r in rs] == ['3', "'str'", "'tuple'", '1', "'Tue'", '6', "('a', '=', 'b=c')", "['a', 'b', 'c']", 'False'], rs)
    ok(screen('t = ("N", "E")\nt[0] = "X"')[1] == "TypeError: 'tuple' object does not support item assignment")
    ok(screen('t = ("N", "E")\nt = ("X",) + t[1:]\nprint(t)')[0] == "('X', 'E')")
    hw += ('\n## Sheet B: what does Python give? (1 mark each, 2 for a program)\n\nWrite the value of each expression, '
           'then what each program prints.\n\n')
    key += '\n## Sheet B\n\n'
    groups = {}
    for e, setup in VALUES:
        groups.setdefault(setup, []).append(e)
    n = 0
    key_rows = []
    for setup, exprs in groups.items():
        if setup:
            hw += f'With `{setup}`:\n\n'
        for e, r in zip(exprs, evals(setup, exprs)):
            ok(r[0] == 'value', (e, r))
            n += 1
            hw += f'{n}. `{e}`\n'
            key_rows.append(f'{n}. `{r[1]}`')
        hw += '\n'
    key += '\n'.join(key_rows) + '\n\n'
    for src, typed in PROGRAMS:
        n += 1
        out, msg = screen(src, typed)
        ok(msg == '', (src, msg))
        hw += f'{n}. What does this program print?\n\n   ```python\n{indent(src)}\n   ```\n\n'
        key += f'{n}. The screen:\n\n   ```text\n{indent(out)}\n   ```\n\n'
    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += '\n## Sheet C\n\nEach is one possible program; each was run.\n\n'
    for i, (task, src, typed) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (task, msg))
        hw += f'{i}. {task}\n'
        key += (f'{i}. A program:\n\n   ```python\n{indent(src)}\n   ```\n\n   *A run:*\n\n   ```text\n{indent(out)}\n   ```\n\n')
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {n} + {len(WRITE)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
