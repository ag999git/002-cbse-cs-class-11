"""Chapter 16 questions by type, online (5 Dec 2026; online plan ch16-online-plan-v8-1.md, O19; benchmark BM2, BM5).
About 250 questions on 12 pages in book/unit-2/016-ch16-python-modules/questions/.
Every value, every output and every error message is made here by running Python (a fresh interpreter, ch16_common):
an option, a blank or a true/false claim that names a value is checked against what Python gives. The possible-outputs
questions are decided by tools/ch16_outputs.py (every value of every random call run, then 400 seeded real runs): each
option's stated verdict is checked. None repeats a printed question of Chapter 16 v8 (rule 6.37): the data are new
(cities, teams, marks, steps walked, battery levels), not the book's sizes, prices, orders or week's sales.
Run from the repository root:  python tools/ch16_typed_questions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch16_outputs as O  # noqa: E402
from ch16_common import D, PYV, checks, evals, last_line, ok, run_file  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
TOTAL = [0]
SET = 'import math, random, statistics'


def page(name, title, intro, body, n):
    head = (f'# Chapter 16: Python Modules: {title} ({n})\n\n*Chapter 16 · Questions (online). {intro} The difficulty '
            f'(E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and '
            f'error message on this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    TOTAL[0] += n
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


def value(expr, setup=SET):
    """('value', repr) or ('error', 'Name: message')."""
    return evals(setup, [expr])[0]


def screen(src, typed=()):
    """The screen (prompts and typed values) and the error's last line, as one text block. No hidden seed."""
    src = src if src.endswith('\n') else src + '\n'
    out, err = run_file(src, typed, seed=None)
    msg = last_line(err)
    return (out + (msg + '\n' if msg else '')).rstrip('\n') or '(nothing is printed)', msg


def fence(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


# ------------------------------------------------------------------ 1. multiple choice
# (question, expression or None, setup, options, the right option if not decided by Python, why, d, section)
MCQ = [
    ('Which of these needs no `import`?', None, '', ['`sqrt()`', '`randint()`', '`len()`', '`mean()`'], 2,
     '`len()` is built in; the others are in `math`, `random` and `statistics`.', 'E', '16.1'),
    ('Which of these is a module, not a built-in function?', None, '', ['`len`', '`statistics`', '`input`', '`print`'], 1,
     '`statistics` must be imported; `len()`, `input()` and `print()` are built in.', 'E', '16.1'),
    ('A folder of modules that belong together is a:', None, '', ['function', 'statement', 'package', 'keyword'], 2,
     'A package is a folder of modules; a library is a collection for one kind of work.', 'E', '16.1'),
    ('The modules that come with Python are called the:', None, '', ['standard library', 'built-in functions',
                                                                     'packages', 'interpreter'], 0,
     'Nothing has to be installed to use them.', 'E', '16.1'),
    ('After `import math`, which is correct?', None, '', ['`sqrt(25)`', '`math.sqrt(25)`', '`math(sqrt(25))`',
                                                          '`math->sqrt(25)`'], 1,
     '`import math` adds the name `math`; the dot reaches inside.', 'E', '16.2'),
    ('After `import statistics as st`, which is correct?', None, '', ['`statistics.mean(L)`', '`st.mean(L)`',
                                                                      '`mean(L)`', '`st(mean(L))`'], 1,
     'Only the alias `st` is known.', 'E', '16.2'),
    ('After `from math import floor`, which line gives an error?', None, '', ['`floor(2.5)`', '`print(floor(-2.5))`',
                                                                              '`math.floor(2.5)`', '`x = floor(9.9)`'], 2,
     'The name `math` was not added, only `floor`.', 'M', '16.2'),
    ('Which statement imports both `math` and `random`?', None, '', ['`import math random`', '`import math, random`',
                                                                     '`import (math, random)`', '`import math + random`'],
     1, 'Module names are separated by commas.', 'E', '16.2'),
    ('`import maths` stops with:', None, '', ['`NameError`', '`SyntaxError`', '`ModuleNotFoundError`', '`ValueError`'],
     2, 'No module named `maths` exists.', 'E', '16.2'),
    ('`from math import Pi` stops with:', None, '', ['`ImportError`', '`NameError`', '`ModuleNotFoundError`', '`TypeError`'],
     0, 'The module exists but has no name `Pi` (it is `pi`).', 'M', '16.2'),
    ('`import math` then `math.Pi` stops with:', 'math.Pi', 'import math',
     ['`AttributeError`', '`NameError`', '`ImportError`', '`KeyError`'], None,
     'The module is known, but has no name `Pi`.', 'M', '16.2'),
    ('`math.sqrt("16")` stops with:', 'math.sqrt("16")', 'import math', ['`TypeError`', '`NameError`', '`ValueError`',
     '`AttributeError`'], None, '`sqrt()` works on numbers; a string is the wrong type.', 'E', '16.4'),
    ('`math.sqrt(81)` gives:', 'math.sqrt(81)', SET, ['`9`', '`9.0`', '`81.0`', '`3.0`'], None,
     '`sqrt()` always gives a float.', 'E', '16.4'),
    ('`math.ceil(-3.2)` gives:', 'math.ceil(-3.2)', SET, ['`-4`', '`-3`', '`-3.0`', '`3`'], None,
     'Up from −3.2 is −3, an int.', 'M', '16.4'),
    ('`math.floor(-3.2)` gives:', 'math.floor(-3.2)', SET, ['`-4`', '`-3`', '`-4.0`', '`-3.2`'], None,
     'Down from −3.2 is −4.', 'M', '16.4'),
    ('`math.ceil(12)` gives:', 'math.ceil(12)', SET, ['`12`', '`13`', '`12.0`', '`11`'], None,
     'A whole number is its own ceiling.', 'E', '16.4'),
    ('`math.pow(10, 2)` gives:', 'math.pow(10, 2)', SET, ['`100`', '`100.0`', '`20`', '`1e2`'], None,
     '`math.pow()` always gives a float.', 'E', '16.4'),
    ('`pow(10, 2)` (no `math.`) gives:', 'pow(10, 2)', '', ['`100`', '`100.0`', '`20`', '`NameError`'], None,
     'The built-in `pow()` keeps whole numbers whole.', 'M', '16.4'),
    ('`math.fabs(-12)` gives:', 'math.fabs(-12)', SET, ['`12`', '`-12`', '`12.0`', '`-12.0`'], None,
     '`fabs()` drops the sign and gives a float.', 'E', '16.4'),
    ('`abs(-12)` gives:', 'abs(-12)', '', ['`12`', '`12.0`', '`-12`', '`NameError`'], None,
     'The built-in `abs()` keeps an int an int.', 'E', '16.4'),
    ('`math.cos(0)` gives:', 'math.cos(0)', SET, ['`0`', '`1`', '`0.0`', '`1.0`'], None,
     'cos 0 = 1, as a float.', 'E', '16.4'),
    ('`round(math.sin(math.radians(30)), 2)` gives:', 'round(math.sin(math.radians(30)), 2)', SET,
     ['`0.5`', '`0.49`', '`-0.99`', '`30.0`'], None, 'sin 30° = 0.5; `radians()` changes the degrees first.', 'M', '16.4'),
    ('`math.sqrt(-9)` stops with:', 'math.sqrt(-9)', SET, ['`ValueError`', '`TypeError`', '`NameError`', '`ZeroDivisionError`'],
     None, 'A negative number has no real square root: "math domain error".', 'M', '16.4'),
    ('`type(math.floor(7.9))` is:', 'type(math.floor(7.9))', SET, ["`<class 'int'>`", "`<class 'float'>`",
                                                                   "`<class 'str'>`", "`<class 'math'>`"], None,
     '`floor()` and `ceil()` give an int.', 'E', '16.4'),
    ('`math.ceil(2.000001)` gives:', 'math.ceil(2.000001)', SET, ['`2`', '`3`', '`2.0`', '`3.0`'], None,
     'Any fraction above 2 goes up to 3.', 'M', '16.4'),
    ('`round(math.pi, 3)` gives:', 'round(math.pi, 3)', SET, ['`3.142`', '`3.141`', '`3.14`', '`3.1416`'], None,
     'π is 3.14159…; three places round to 3.142.', 'E', '16.4'),
    ('`random.random()` can give:', None, '', ['`1.0`', '`0.0`', '`1`', '`-0.5`'], 1,
     'From 0.0 (included) up to 1.0 (not included).', 'M', '16.5'),
    ('Which call can give 10?', None, '', ['`random.randrange(10)`', '`random.randint(1, 10)`', '`random.randrange(1, 10)`',
                                           '`int(random.random() * 10)`'], 1,
     'Only `randint()` includes its end.', 'M', '16.5'),
    ('`random.randrange(5)` can give:', None, '', ['`5`', '`0`', '`-1`', '`5.0`'], 1,
     'Like `range(5)`: 0 to 4.', 'E', '16.5'),
    ('How many different values can `random.randint(10, 20)` give?', 'len(range(10, 21))', '', ['`10`', '`11`', '`20`', '`9`'],
     None, '10 to 20 with both ends: 11 numbers.', 'M', '16.5'),
    ('How many different values can `random.randrange(0, 30, 5)` give?', 'len(range(0, 30, 5))', '',
     ['`5`', '`6`', '`7`', '`30`'], None, '0, 5, 10, 15, 20, 25.', 'M', '16.5'),
    ('Which gives a whole number from 1 to 6, like a dice?', None, '', ['`random.randrange(1, 6)`',
                                                                       '`int(random.random() * 6)`',
                                                                       '`random.randrange(1, 7)`', '`random.randint(0, 6)`'],
     2, '`range(1, 7)` is 1 to 6; the others give 1–5, 0–5 and 0–6.', 'M', '16.5'),
    ('`random.randint(1, 1)` gives:', 'random.randint(1, 1)', SET, ['`1`', '`0`', '`2`', '`ValueError`'], None,
     'The range holds only 1.', 'H', '16.5'),
    ('`random.randrange(4, 4)` stops with:', 'random.randrange(4, 4)', SET,
     ['`ValueError`', '`TypeError`', '`IndexError`', '`4`'], None, '`range(4, 4)` is empty: nothing to choose.', 'H', '16.5'),
    ('With the same seed, `random.randint(1, 100)` gives:', None, '', ['a new number every run', 'the same number every run',
                                                                      'always 1', 'an error'], 1,
     'The same seed starts the formula at the same place.', 'M', '16.5'),
    ('Numbers made by the `random` module are called:', None, '', ['true random', 'pseudo-random', 'constants', 'literals'],
     1, 'They are made by a formula, so they only look random.', 'E', '16.5'),
    ('`statistics.mean([10, 20, 30, 40])` gives:', 'statistics.mean([10, 20, 30, 40])', SET,
     ['`25`', '`25.0`', '`20`', '`100`'], None, 'The mean 100 / 4 is whole, so it is the int 25.', 'M', '16.7'),
    ('`statistics.mean([1, 2, 4])` gives:', 'statistics.mean([1, 2, 4])', SET,
     ['`2.3333333333333335`', '`2`', '`2.33`', '`7`'], None, '7 / 3 is not whole: a float.', 'M', '16.7'),
    ('`statistics.median([9, 2, 7])` gives:', 'statistics.median([9, 2, 7])', SET, ['`7`', '`2`', '`9`', '`6`'], None,
     'Sorted: 2, 7, 9; the middle is 7.', 'E', '16.7'),
    ('`statistics.median([3, 9, 5, 1])` gives:', 'statistics.median([3, 9, 5, 1])', SET,
     ['`4.0`', '`7.0`', '`5`', '`4`'], None, 'Sorted 1, 3, 5, 9: the mean of 3 and 5 is 4.0.', 'M', '16.7'),
    ('`statistics.mode([4, 1, 4, 2, 1, 4])` gives:', 'statistics.mode([4, 1, 4, 2, 1, 4])', SET,
     ['`4`', '`1`', '`3`', '`2`'], None, '4 comes three times.', 'E', '16.7'),
    ('`statistics.mode([7, 3, 3, 7])` gives (Python 3.8 or later):', 'statistics.mode([7, 3, 3, 7])', SET,
     ['`7`', '`3`', '`5`', '`StatisticsError`'], None, 'A tie: the value met first, 7.', 'H', '16.7'),
    ('`statistics.mode("level")` gives:', 'statistics.mode("level")', SET, ["`'l'`", "`'e'`", "`'v'`", '`TypeError`'],
     None, '`l` and `e` both come twice; `l` comes first.', 'H', '16.7'),
    ('`statistics.median([])` stops with:', 'statistics.median([])', SET,
     ['`StatisticsError`', '`IndexError`', '`ValueError`', '`ZeroDivisionError`'], None,
     'An empty list has no median.', 'M', '16.7'),
    ('Which function is in `statistics`?', None, '', ['`ceil()`', '`randint()`', '`median()`', '`fabs()`'], 2,
     'The other three are in `math`, `random`, `math`.', 'E', '16.7'),
]


def mcq():
    body, n = '', 0
    for i, (qtext, expr, setup, opts, right, why, d, sec) in enumerate(MCQ, 1):
        if expr is not None:
            r = value(expr, setup)
            want = r[1] if r[0] == 'value' else r[1].split(':')[0]
            hits = [k for k, o in enumerate(opts) if o.strip('`') == want]
            ok(len(hits) == 1, (qtext, r, opts))
            right = hits[0]
        shift = (i * 3) % 4
        opts = opts[shift:] + opts[:shift]
        right = (right - shift) % 4
        letters = 'abcd'
        o = ' '.join(f'({letters[k]}) {x}' for k, x in enumerate(opts))
        body += f'**Q{i}.** {qtext} {o}{tag(d, sec)}\n\n**Answer.** ({letters[right]}) {opts[right]}. *Why:* {why}\n\n'
        n += 1
    # the options decided by hand, checked here
    ok(screen('import maths')[1].startswith('ModuleNotFoundError'))
    ok(screen('from math import Pi')[1].startswith('ImportError'))
    ok(screen('from math import floor\nmath.floor(2.5)')[1].startswith('NameError'))
    ok(screen('import statistics as st\nstatistics.mean([1])')[1].startswith('NameError'))
    ok(value('sorted(set(range(1, 7)))') == ('value', '[1, 2, 3, 4, 5, 6]'))
    ok(value('(random.seed(3), random.randint(1, 100))[1] == (random.seed(3), random.randint(1, 100))[1]') == ('value', 'True'))
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ------------------------------------------------------------------ 2. fill in the blanks
# (sentence, answer, expression or None, setup, d, section)
FILL = [
    ('`math.ceil(7.01)` gives ______.', '8', 'math.ceil(7.01)', SET, 'E', '16.4'),
    ('`math.floor(-0.1)` gives ______.', '-1', 'math.floor(-0.1)', SET, 'M', '16.4'),
    ('`math.sqrt(2.25)` gives ______.', '1.5', 'math.sqrt(2.25)', SET, 'E', '16.4'),
    ('`math.pow(2, -2)` gives ______.', '0.25', 'math.pow(2, -2)', SET, 'M', '16.4'),
    ('`math.fabs(3 - 10)` gives ______.', '7.0', 'math.fabs(3 - 10)', SET, 'E', '16.4'),
    ('`math.ceil(9 / 4)` gives ______.', '3', 'math.ceil(9 / 4)', SET, 'M', '16.4'),
    ('`round(math.e, 2)` gives ______.', '2.72', 'round(math.e, 2)', SET, 'E', '16.4'),
    ('`math.radians(180)` is the value of ______ (write the name in `math`).', '`math.pi`', 'math.radians(180) == math.pi',
     SET, 'H', '16.4'),
    ('The three trigonometric functions of the syllabus take their angle in ______.', 'radians', None, '', 'E', '16.4'),
    ('To take only `mean()` out of `statistics`, write `from statistics ______ mean`.', '`import`', None, '', 'E', '16.2'),
    ('`import random as r` gives the module the ______ `r`.', 'alias', None, '', 'E', '16.2'),
    ('Writing `math.sqrt` to reach a name inside a module is called ______ notation.', 'dot', None, '', 'E', '16.2'),
    ('The names a program knows make up its ______.', 'namespace', None, '', 'M', '16.2'),
    ('A module of your own is imported by its file name without ______.', '`.py`', None, '', 'E', '16.3'),
    ('However often a program imports a module, its code runs ______.', 'once', None, '', 'M', '16.3'),
    ('`random.randint(0, 9)` gives a whole number from 0 to ______.', '9', 'max(range(0, 10))', '', 'E', '16.5'),
    ('`random.randrange(0, 9)` gives a whole number from 0 to ______.', '8', 'max(range(0, 9))', '', 'E', '16.5'),
    ('The largest value `random.randrange(3, 30, 6)` can give is ______.', '27', 'max(range(3, 30, 6))', '', 'M', '16.5'),
    ('The number a pseudo-random formula starts from is its ______.', 'seed', None, '', 'E', '16.5'),
    ('`int(random.random() * 10)` gives a whole number from 0 to ______.', '9', None, '', 'M', '16.5'),
    ('`statistics.mean([5, 5, 8])` gives ______.', '6', 'statistics.mean([5, 5, 8])', SET, 'E', '16.7'),
    ('`statistics.median([8, 1, 6, 3])` gives ______.', '4.5', 'statistics.median([8, 1, 6, 3])', SET, 'M', '16.7'),
    ('`statistics.mode([2, 9, 9, 2, 2])` gives ______.', '2', 'statistics.mode([2, 9, 9, 2, 2])', SET, 'E', '16.7'),
    ('The value that appears most often in a list is its ______.', 'mode', None, '', 'E', '16.7'),
    ('`median()` first ______ the values, then takes the middle one.', 'sorts', None, '', 'E', '16.7'),
]


def fill_in():
    body, n = '', 0
    for i, (sent, ans, expr, setup, d, sec) in enumerate(FILL, 1):
        if expr is not None:
            r = value(expr, setup)
            want = 'True' if ans == '`math.pi`' else ans
            ok(r == ('value', want), (sent, r, ans))
        a = ans if ans.startswith('`') or not expr else f'`{ans}`'
        body += f'**Q{i}.** {sent}{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    ok(max(int(x * 10) for x in (0.0, 0.5, 0.9999999999999999)) == 9)
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, n)


# ------------------------------------------------------------------ 3. true or false
# (statement, truth, expression or None, setup, why, d, section)
TF = [
    ('`print()` and `len()` need `import` before they can be used.', False, None, '',
     'They are built in.', 'E', '16.1'),
    ('`import math` adds the name `sqrt` to the program.', False, None, '',
     'It adds only `math`; `sqrt` is reached as `math.sqrt`.', 'E', '16.2'),
    ('After `from math import *`, `sqrt(49)` works without `math.`', True, 'sqrt(49) == 7.0', 'from math import *',
     '`*` adds every public name of the module.', 'E', '16.2'),
    ('After `from math import *`, `math.sqrt(49)` also works.', False, None, '',
     'The name `math` itself is not added: `NameError`.', 'M', '16.2'),
    ('`import random as rnd` and then `random.random()` works.', False, None, '',
     'Only the alias `rnd` is known.', 'M', '16.2'),
    ('`import math.sqrt` is a correct way to import one function.', False, None, '',
     '`import` takes a module: `ModuleNotFoundError`. Write `from math import sqrt`.', 'M', '16.2'),
    ('`from math import pi` and then `pi = 3` replaces the module\'s value in the program.', True, 'pi', 'from math import pi\npi = 3',
     'The later line wins: the name `pi` is now tied to 3.', 'H', '16.2'),
    ('A file named `random.py` beside your program can stop `import random` from working.', True, None, '',
     'Python looks in the program\'s own folder first.', 'M', '16.3'),
    ('`math.floor(5.0)` gives `5.0`.', False, 'repr(math.floor(5.0)) == "5.0"', SET,
     'It gives the int 5.', 'E', '16.4'),
    ('`math.sqrt(16) == 4` is `True`.', True, 'math.sqrt(16) == 4', SET,
     '4.0 and 4 are equal values, though of different types.', 'H', '16.4'),
    ('`math.ceil(-2.5)` and `int(-2.5)` give the same value.', True, 'math.ceil(-2.5) == int(-2.5)', SET,
     'Both give −2: up from −2.5, and towards 0.', 'H', '16.4'),
    ('`math.floor(-2.5)` and `int(-2.5)` give the same value.', False, 'math.floor(-2.5) == int(-2.5)', SET,
     '`floor()` gives −3, `int()` gives −2.', 'M', '16.4'),
    ('`math.pow(4, 0.5)` gives `2.0`.', True, 'math.pow(4, 0.5) == 2.0', SET, 'The power ½ is the square root.', 'M', '16.4'),
    ('`math.fabs(-0.5)` gives `0.5`.', True, 'math.fabs(-0.5) == 0.5', SET, '', 'E', '16.4'),
    ('`math.sin(math.pi / 2)` gives `1.0`.', True, 'math.sin(math.pi / 2) == 1.0', SET, 'π/2 radians is 90°.', 'M', '16.4'),
    ('`math.e` is a function.', False, 'callable(math.e)', SET, 'It is a float value, written without brackets.', 'E', '16.4'),
    ('`random.randint(5, 1)` gives a number from 1 to 5.', False, None, '',
     'The first number must not be larger: `ValueError: empty range`.', 'H', '16.5'),
    ('`random.randrange(1, 10, 2)` can give 10.', False, '10 in range(1, 10, 2)', '', 'Its values are 1, 3, 5, 7, 9.', 'E', '16.5'),
    ('`random.randrange(1, 10, 2)` gives only odd numbers.', True, 'all(n % 2 == 1 for n in range(1, 10, 2))', '',
     '1, 3, 5, 7, 9.', 'M', '16.5'),
    ('`random.random()` can give a negative number.', False, None, '', 'It is from 0.0 to 1.0.', 'E', '16.5'),
    ('`random.random() * 5` can be 5.0.', False, None, '',
     '`random()` is less than 1.0 (in exact arithmetic), so the product is less than 5.0.', 'M', '16.5'),
    ('Two programs that call `random.seed(9)` first get the same random numbers.', True, None, '',
     'The same seed gives the same numbers (same Python).', 'M', '16.5'),
    ('`statistics.median([4, 2])` gives `3`.', False, 'statistics.median([4, 2]) == 3 and type(statistics.median([4, 2])) is int',
     SET, 'It gives 3.0: the median of an even count is a float.', 'H', '16.7'),
    ('`statistics.mean([3, 3, 3])` gives `3`.', True, 'repr(statistics.mean([3, 3, 3])) == "3"', SET,
     'A whole mean of ints is an int.', 'M', '16.7'),
    ('`statistics.mode([1, 2, 3])` stops with an error in Python 3.12.', False, None, '',
     'With no repeat, it gives the first value, 1.', 'H', '16.7'),
    ('`median()` takes the middle item of the list as it is written.', False, 'statistics.median([9, 1, 5]) == 1', SET,
     'It sorts first: the median of 9, 1, 5 is 5.', 'E', '16.7'),
    ('`statistics.mean()` of an empty list gives 0.', False, None, '', 'It stops with `StatisticsError`.', 'M', '16.7'),
    ('`statistics.mode()` can be used on a list of strings.', True, 'statistics.mode(["a", "b", "a"]) == "a"', SET,
     'Strings can be counted.', 'E', '16.7'),
    ('The mean of a list is changed more by one very large value than its median is.', True,
     'statistics.mean([1, 2, 3, 100]) - statistics.mean([1, 2, 3, 4]) > statistics.median([1, 2, 3, 100]) - '
     'statistics.median([1, 2, 3, 4])', SET, 'Changing 4 to 100 moves the mean from 2.5 to 26.5; the median stays 2.5.',
     'M', '16.7'),
    ('`statistics` must be imported before `median()` can be used.', True, None, '',
     'It is a module of the standard library, not a built-in.', 'E', '16.7'),
]


def true_false():
    body, n = '', 0
    for i, (st, truth, expr, setup, why, d, sec) in enumerate(TF, 1):
        if expr is not None:
            r = value(expr, setup)
            if st.startswith('`from math import pi` and then'):
                ok(r == ('value', '3'))
            else:
                ok(r == ('value', str(truth)), (st, r))
        body += f'**Q{i}.** {st}{tag(d, sec)}\n\n**Answer.** {"True" if truth else "False"}.' + \
            (f' *Why:* {why}' if why else '') + '\n\n'
        n += 1
    ok(screen('from math import *\nmath.sqrt(49)')[1].startswith('NameError'))
    ok(screen('import random as rnd\nrandom.random()')[1].startswith('NameError'))
    ok(screen('import math.sqrt')[1].startswith('ModuleNotFoundError'))
    ok(screen('import random\nrandom.randint(5, 1)')[1].startswith('ValueError: empty range'))
    ok(screen('import statistics\nprint(statistics.mode([1, 2, 3]))')[0] == '1')
    ok('StatisticsError: mean requires' in screen('import statistics\nstatistics.mean([])')[1])
    return page('03-true-false.md', 'True or false', 'One mark each. Give the reason too.', body, n)


# ------------------------------------------------------------------ 4. assertion and reason
AR_KEY = ('*Choose: (a) both A and R are true, and R is the correct explanation of A; (b) both are true, but R is not the '
          'correct explanation; (c) A is true, R is false; (d) A is false, R is true.*\n\n')
# (A, R, key, why, d, section)
AR = [
    ('`sqrt(16)` gives `NameError` after `import math`.', '`import math` adds only the name `math` to the program.', 'a',
     '', 'E', '16.2'),
    ('`from math import sqrt` saves memory.', 'With every form of `import`, the whole module is loaded.', 'd',
     'Only the names the program gets differ.', 'M', '16.2'),
    ('`from math import *` can replace a name of the program without warning.', 'It adds every public name of the module.',
     'a', '', 'M', '16.2'),
    ('`import store_info` finds the module only in a file named `store_info.py`.', 'A module of your own is imported '
     'by its file name without `.py`.', 'a', '', 'M', '16.3'),
    ('A file named `statistics.py` of your own can break `import statistics`.', 'Python looks for a module in the '
     'program\'s own folder first.', 'a', '', 'M', '16.3'),
    ('`math.ceil(4.0001)` is 5.', '`ceil()` goes up to the nearest whole number.', 'a', '', 'E', '16.4'),
    ('`math.floor(-4.5)` is −5.', '`floor()` goes down the number line to the nearest whole number.', 'a', '', 'H',
     '16.4'),
    ('`math.sqrt(25)` gives `5.0`, not `5`.', '`math.sqrt()` always gives a float.', 'a', '', 'E', '16.4'),
    ('`math.pow(2, 3)` and `2 ** 3` give the same value.', '`math.pow()` gives a float and `**` keeps ints whole.', 'b',
     '8.0 == 8 is `True`, so A is true; R is true, but it is about the types, not why the values are equal.', 'H', '16.4'),
    ('`random.randint(1, 10)` can give 10.', '`randint()` includes both its ends.', 'a', '', 'E', '16.5'),
    ('`random.randrange(1, 10)` can give 10.', '`randrange()` works like `range()`.', 'd', '', 'E', '16.5'),
    ('The numbers of the `random` module can be repeated exactly.', 'They are pseudo-random: the same seed gives the same '
     'numbers.', 'a', '', 'M', '16.5'),
    ('`statistics.median([1, 2, 3, 4])` is 2.5.', 'For an even count, the median is the mean of the middle two values.',
     'a', '', 'E', '16.7'),
    ('`statistics.mode([5, 8, 8, 5])` is 5.', 'In a tie, `mode()` gives the value met first.', 'a', '', 'H', '16.7'),
    ('`statistics.mean([2, 4, 6])` is `4`, not `4.0`.', 'A whole mean of whole numbers is given as an int.', 'a', '',
     'H', '16.7'),
]


def ar_check():
    for e, want in [('math.ceil(4.0001)', '5'), ('math.floor(-4.5)', '-5'), ('math.sqrt(25)', '5.0'),
                    ('math.pow(2, 3) == 2 ** 3', 'True'), ('10 in range(1, 11)', 'True'), ('10 in range(1, 10)', 'False'),
                    ('statistics.median([1, 2, 3, 4])', '2.5'), ('statistics.mode([5, 8, 8, 5])', '5'),
                    ('statistics.mean([2, 4, 6])', '4')]:
        ok(value(e) == ('value', want), e)
    ok(screen('import math\nsqrt(16)')[1].startswith('NameError'))


def assertion_reason():
    ar_check()
    body, n = AR_KEY, 0
    for i, item in enumerate(AR, 1):
        a, r, k, why, d, sec = item
        body += f'**Q{i}.** **A:** {a} **R:** {r}{tag(d, sec)}\n\n**Answer.** ({k}).' + (f' *Why:* {why}' if why else '') + '\n\n'
        n += 1
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, n)


# ------------------------------------------------------------------ 5. short answer
SHORT = [
    ('Give two reasons why Python keeps most functions in modules instead of making them all built in.',
     'A program loads only the modules it asks for, so it does not carry thousands of unused functions; and the names '
     'stay apart: two modules may each have a function `sqrt()` (`math` and `cmath`) without a clash.', 'E', '16.1'),
    ('Name the three kinds of module, with an example of each.',
     'The standard library, which comes with Python (`math`); modules installed by you, written by others (data '
     'libraries in Class XII); and modules of your own (`store_info.py`).', 'E', '16.1'),
    ('What three things does Python do when it meets `import random`?',
     'It finds the module `random`; it runs the module\'s code once, which makes its functions; and it ties the name '
     '`random`, in the program, to the module.', 'M', '16.2'),
    ('Write the line that imports `ceil()` and `floor()` only, and one line that uses both.',
     '`from math import ceil, floor`, then `print(ceil(2.5), floor(2.5))`, which prints `3 2`.', 'E', '16.2'),
    ('Why is `from math import *` risky in a long program?',
     'It adds every public name of `math`; a name of the module that is the same as one of the program\'s (such as `e` or '
     '`pow`) silently replaces it, and a reader cannot tell where a name comes from.', 'M', '16.2'),
    ('After `import math as m`, a student writes `math.floor(7.5)`. What happens, and what are two ways to correct it?',
     '`NameError: name \'math\' is not defined. Did you forget to import \'math\'?`: only the alias `m` is known. Write `m.floor(7.5)`, or change the first '
     'line to `import math`.', 'M', '16.2'),
    ('A student saves a practice program as `statistics.py` and writes `import statistics` in it. What may go wrong, and '
     'how is it cured?',
     'Python finds the student\'s own `statistics.py` first (the program\'s folder is searched first), so the program '
     'imports itself and has no real `mean()`. Rename the file, for example to `practice.py`. (A file named `math.py` '
     'does not do this on Windows: there `math` is built into Python and is found before any file.)', 'M', '16.3'),
    ('Differentiate `math.ceil()` and `math.floor()` with the values for 6.2 and −6.2.',
     '`ceil()` goes up, `floor()` goes down; both give an int. `ceil(6.2)` is 7 and `floor(6.2)` is 6; `ceil(-6.2)` is −6 '
     'and `floor(-6.2)` is −7.', 'E', '16.4'),
    ('Differentiate `math.fabs()` and `abs()`.',
     '`math.fabs()` needs `import math` and always gives a float: `math.fabs(-3)` is 3.0. The built-in `abs()` needs no '
     'import and keeps an int an int: `abs(-3)` is 3.', 'E', '16.4'),
    ('Why does `math.sin(30)` not give 0.5? Write the correct expression.',
     '`sin()` takes radians, and 30 radians is not 30°. `math.sin(math.radians(30))` gives 0.49999999999999994, which '
     '`round(…, 2)` shows as 0.5.', 'M', '16.4'),
    ('A hall has 250 guests and tables of 8. Write the expression for the number of tables needed, and its value.',
     '`math.ceil(250 / 8)`, which is 32: 31 full tables and one more for the 2 left over.', 'M', '16.4'),
    ('Write `math.pow()` and `**` versions of 5³, and give the value of each.',
     '`math.pow(5, 3)` is 125.0, a float; `5 ** 3` is 125, an int.', 'E', '16.4'),
    ('Write the expression for a random whole number from 10 to 50, both included, in two ways.',
     '`random.randint(10, 50)` and `random.randrange(10, 51)`.', 'E', '16.5'),
    ('Write the expression for a random even number from 2 to 100, both included.',
     '`random.randrange(2, 101, 2)`: the numbers of `range(2, 101, 2)`, 2 to 100.', 'M', '16.5'),
    ('Write the expression for a random float from 5.0 up to, not including, 8.0.',
     '`random.random() * 3 + 5`: `random() * 3` is 0.0 to 3.0, and 5 moves the range to start at 5.0.', 'M', '16.5'),
    ('What is a seed? Why does this book print every random run with one?',
     'The number the pseudo-random formula starts from; the same seed gives the same numbers. With a seed, every printed '
     'run can be checked by running it again.', 'M', '16.5'),
    ('For `n = random.randint(3, 7) * 2`, give the minimum and maximum values of `n`, and say whether it can be odd.',
     'Minimum 6, maximum 14; never odd, because every value is twice a whole number.', 'M', '16.6'),
    ('Differentiate mean, median and mode, with the values for 4, 9, 4, 7, 6.',
     'Mean: the total divided by the count, 30 / 5 = 6. Median: the middle of the sorted values 4, 4, 6, 7, 9, that is 6. '
     'Mode: the most common, 4.', 'E', '16.7'),
    ('The steps walked in four days were 8000, 7500, 9100, 30000. Which of mean and median describes a usual day better, '
     'and why?',
     'The median, 8550.0: the one very large day (30000) pulls the mean up to 13650, which is far from a usual day.',
     'H', '16.7'),
    ('What does `statistics.mode()` give when two values are equally common, and what did older Python do?',
     'From Python 3.8, the value met first; up to 3.7 it stopped with `StatisticsError: no unique mode`.', 'M', '16.7'),
]


def short_answer():
    for e, want in [('(math.ceil(2.5), math.floor(2.5))', '(3, 2)'), ('(math.ceil(6.2), math.floor(6.2), math.ceil(-6.2), '
                     'math.floor(-6.2))', '(7, 6, -6, -7)'), ('(math.fabs(-3), abs(-3))', '(3.0, 3)'),
                    ('math.sin(math.radians(30))', '0.49999999999999994'), ('round(math.sin(math.radians(30)), 2)', '0.5'),
                    ('math.ceil(250 / 8)', '32'), ('(math.pow(5, 3), 5 ** 3)', '(125.0, 125)'),
                    ('(min(range(2, 101, 2)), max(range(2, 101, 2)))', '(2, 100)'),
                    ('(statistics.mean([4, 9, 4, 7, 6]), statistics.median([4, 9, 4, 7, 6]), statistics.mode([4, 9, 4, 7, 6]))',
                     '(6, 6, 4)'),
                    ('(statistics.mean([8000, 7500, 9100, 30000]), statistics.median([8000, 7500, 9100, 30000]))',
                     '(13650, 8550.0)'), ('(min(range(3, 8)) * 2, max(range(3, 8)) * 2)', '(6, 14)')]:
        ok(value(e) == ('value', want), (e, value(e)))
    ok(screen('import math as m\nmath.floor(7.5)')[1] == "NameError: name 'math' is not defined. Did you forget to import 'math'?")
    body, n = '', 0
    for i, (q, a, d, sec) in enumerate(SHORT, 1):
        body += f'**Q{i}.** {q} [2]{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 6. long answer (programs)
LONG = [
    ('Read the length and breadth of a rectangular plot and print its diagonal, rounded to 2 places, using `math`.', 'E',
     '16.4', 'import math\nl = float(input("Length: "))\nb = float(input("Breadth: "))\nd = math.sqrt(l * l + b * b)\n'
     'print("Diagonal:", round(d, 2))', [('30', '40'), ('12.5', '7')],
     'By Pythagoras, the diagonal is √(l² + b²).'),
    ('Read the number of students going on a trip and print how many 40-seat buses are needed and how many seats are '
     'empty in the last bus.', 'M', '16.4',
     'import math\nn = int(input("Students: "))\nbuses = math.ceil(n / 40)\nempty = buses * 40 - n\n'
     'print("Buses:", buses)\nprint("Empty seats:", empty)', [('130',), ('160',)],
     'A ceiling: 130 students need 4 buses (3 full ones hold only 120).'),
    ('Read an angle in degrees and print its sine, cosine and tangent, each rounded to 4 places.', 'M', '16.4',
     'import math\nd = float(input("Angle in degrees: "))\nr = math.radians(d)\nprint("sin:", round(math.sin(r), 4))\n'
     'print("cos:", round(math.cos(r), 4))\nprint("tan:", round(math.tan(r), 4))', [('45',), ('60',)],
     'The degrees are changed to radians once, in line 3, and used three times.'),
    ('Simulate tossing a coin 10 times and print the number of heads and tails (use `randint(0, 1)`: 1 for heads).', 'M',
     '16.5', 'import random\nheads = 0\nfor i in range(10):\n    if random.randint(0, 1) == 1:\n        heads = heads + 1\n'
     'print("Heads:", heads)\nprint("Tails:", 10 - heads)', [()],
     'Each pass tosses once; the tails are the throws that were not heads. Every run differs.'),
    ('Make a 4-digit PIN from four random digits (each 0 to 9) and print it as one string, such as `0472`.', 'M', '16.5',
     'import random\npin = ""\nfor i in range(4):\n    pin = pin + str(random.randint(0, 9))\nprint("PIN:", pin)', [()],
     'Joining strings keeps a first 0, which a number would lose.'),
    ('Read the marks of 5 students into a list and print the highest, the lowest, the mean and the median.', 'E', '16.7',
     'import statistics\nmarks = []\nfor i in range(5):\n    marks.append(int(input("Marks: ")))\n'
     'print("Highest:", max(marks))\nprint("Lowest:", min(marks))\nprint("Mean:", statistics.mean(marks))\n'
     'print("Median:", statistics.median(marks))', [('72', '88', '65', '91', '79')],
     '`max()` and `min()` are built in; `mean()` and `median()` come from `statistics`.'),
    ('Roll two dice 5 times; print each roll and say "Double!" when both dice show the same number.', 'M', '16.5',
     'import random\nfor i in range(5):\n    a = random.randint(1, 6)\n    b = random.randint(1, 6)\n'
     '    if a == b:\n        print(a, b, "Double!")\n    else:\n        print(a, b)', [()],
     'Two separate calls give two separate dice.'),
    ('Read a number and print whether it is a perfect square, using `math.sqrt()` and `math.floor()`.', 'H', '16.4',
     'import math\nn = int(input("Number: "))\nr = math.floor(math.sqrt(n))\nif r * r == n:\n'
     '    print(n, "is a perfect square of", r)\nelse:\n    print(n, "is not a perfect square")', [('144',), ('150',)],
     'The floor of the square root is the whole part; only a perfect square equals that whole number squared.'),
]


def long_answer():
    body, n = '', 0
    for i, (q, d, sec, src, runs, why) in enumerate(LONG, 1):
        body += f'**Q{i}.** {q} [3]{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n'
        for typed in runs:
            src_run = src
            if 'random' in src:  # a seeded run, said so
                src_run = src.replace('import random\n', 'import random\nrandom.seed(16)\n', 1)
            out, msg = screen(src_run, typed)
            ok(msg == '', (q, msg))
            body += ('*A run (made with the seed 16; yours will differ):*\n\n' if 'random' in src else '*A run:*\n\n') + fence(out, 'text') + '\n'
        body += f'*How it works:* {why}\n\n'
        n += 1
    ok(screen(LONG[0][3], ('30', '40'))[0].endswith('Diagonal: 50.0'))
    ok(screen(LONG[1][3], ('130',))[0].endswith('Buses: 4\nEmpty seats: 30'))
    ok(screen(LONG[7][3], ('144',))[0].endswith('144 is a perfect square of 12'))
    ok(screen(LONG[5][3], ('72', '88', '65', '91', '79'))[0].endswith('Mean: 79\nMedian: 79'))
    return page('06-long-answer.md', 'Long-answer questions', 'Three marks each. Each program was run.', body, n)


# ------------------------------------------------------------------ 7. case studies
CASES = [
    ('The fitness app', 'A fitness app keeps the steps a user walked on six days. The developer imports two modules.',
     'import math, statistics\nsteps = [6400, 8200, 7100, 12500, 8200, 5900]',
     [('What is the mean number of steps?', 'statistics.mean(steps)', ''),
      ('What is the median?', 'statistics.median(steps)', 'An even count: the mean of 7100 and 8200.'),
      ('Which number of steps came most often?', 'statistics.mode(steps)', ''),
      ('What was the most steps walked in a day?', 'max(steps)', '`max()` is built in: no module needed.'),
      ('The app shows the mean in thousands, rounded **up**. Write the expression.', 'math.ceil(statistics.mean(steps) / 1000)',
       '')]),
    ('The phone battery', 'A phone shows the battery left as a percentage. Each video uses 7.5% of the battery.',
     'import math\nbattery = 62',
     [('How many whole videos can be watched before the battery runs out?', 'math.floor(battery / 7.5)', ''),
      ('How many videos does it take to empty the battery completely (a part of a video counts)?',
       'math.ceil(battery / 7.5)', ''),
      ('What percentage is left after the whole videos?', 'battery - math.floor(battery / 7.5) * 7.5', '')]),
    ('The class lottery', 'A teacher picks a student with roll number from 1 to 40 to read aloud each day, using '
     '`random`.', 'import random\nrolls = range(1, 41)',
     [('Write the call that picks a roll number, and give its smallest value.', 'min(rolls)', '`random.randint(1, 40)` '
       'or `random.randrange(1, 41)`.'),
      ('Give the largest value it can pick.', 'max(rolls)', ''),
      ('How many different roll numbers can it pick?', 'len(rolls)', ''),
      ('The teacher wrongly writes `random.randrange(1, 40)`. Which roll number can never be picked?', '40', 'The stop of '
       '`randrange()` is not included.')]),
]


def case_study():
    body, n = '', 0
    for i, (title, story, setup, parts) in enumerate(CASES, 1):
        rs = evals(setup, [e for _, e, _ in parts])
        body += f'## Case {i}: {title}\n\n{story}\n\n' + fence(setup) + '\n'
        for k, ((q, e, why), r) in enumerate(zip(parts, rs), 1):
            ok(r[0] == 'value', (q, r))
            if i == 3:
                body += f'**{i}.{k}** {q} *(M · 16.5)*\n\n**Answer.** `{r[1]}`.' + (f' {why}' if why else '') + '\n\n'
            else:
                body += (f'**{i}.{k}** {q} Write the expression and its value. *(M · 16.4–16.7)*\n\n**Answer.** `{e}` gives '
                         f'`{r[1]}`.' + (f' *Why:* {why}' if why else '') + '\n\n')
            n += 1
    ok(evals(CASES[0][2], ['statistics.median(steps)'])[0] == ('value', '7650.0'))
    ok(evals(CASES[1][2], ['math.floor(battery / 7.5)', 'math.ceil(battery / 7.5)']) == [('value', '8'), ('value', '9')])
    return page('07-case-study.md', 'Case studies', 'One mark each part. Read the story, then answer each part.', body, n)


# ------------------------------------------------------------------ 8. predict the output (no random: one answer each)
PREDICT = [
    ('import math\nprint(math.ceil(5.5), math.floor(5.5))', 'E', '16.4', ''),
    ('import math\nprint(math.floor(-5.5) + math.ceil(-5.5))', 'M', '16.4', '−6 + (−5) is −11.'),
    ('import math\nx = 17\nprint(math.sqrt(x - 1) + 1)', 'E', '16.4', '`sqrt(16)` is 4.0; adding 1 keeps a float.'),
    ('import math\nprint(math.pow(3, 2) == 3 ** 2)\nprint(type(math.pow(3, 2)))', 'M', '16.4', ''),
    ('import math\nprint(math.fabs(-7) + abs(-7))', 'M', '16.4', 'A float plus an int is a float.'),
    ('import math\nprint(int(math.pi * 100) / 100)', 'M', '16.4', '`int()` cuts 314.159… to 314.'),
    ('from math import sqrt, ceil\nprint(ceil(sqrt(50)))', 'M', '16.4', '√50 is about 7.07, which goes up to 8.'),
    ('import math as m\nprint(m.floor(m.e), m.ceil(m.pi))', 'E', '16.4', ''),
    ('import math\nprint(round(math.cos(math.radians(180))))', 'M', '16.4', 'cos 180° = −1.'),
    ('import math\nprint(math.ceil(10 / 3) * math.floor(10 / 3))', 'M', '16.4', '4 × 3.'),
    ('pi = 3\nfrom math import pi\nprint(pi)', 'M', '16.2', 'The later line wins.'),
    ('from math import pi\npi = 3\nprint(pi)', 'M', '16.2', 'The later line wins: our 3 replaces the module\'s value.'),
    ('import math\nprint(math.sqrt(16), sqrt(16))', 'M', '16.2', 'The first value is printed only if the whole line runs: '
     'Python stops at `sqrt` before printing anything.'),
    ('import math\nimport math\nprint(math.floor(9.99))', 'E', '16.2', 'The second `import` does nothing.'),
    ('import statistics as s\nprint(s.mean([4, 6]), s.median([4, 6]))', 'M', '16.7', ''),
    ('import statistics\nL = [5, 3, 5, 1, 3]\nprint(statistics.mode(L), statistics.median(L))', 'M', '16.7', ''),
    ('import statistics\nprint(statistics.mean([0.5, 1.5]))', 'E', '16.7', ''),
    ('import statistics\nprint(statistics.median([10, 40, 20, 30, 50, 60]))', 'M', '16.7', ''),
    ('import statistics\nL = [2, 8, 8, 2]\nprint(statistics.mode(L))\nL.sort()\nprint(statistics.mode(L))', 'H', '16.7',
     'A tie: the value met first. Unsorted and sorted, 2 comes first.'),
    ('import statistics\nprint(statistics.mode(["dog", "cat", "cat", "dog", "cow"]))', 'H', '16.7', ''),
    ('import statistics\nprint(statistics.mean([]))', 'M', '16.7', ''),
    ('import random\nprint(random.randint(4, 4) * 10)', 'M', '16.5', 'The only value is 4.'),
    ('import random\nprint(random.randrange(7, 8) + random.randint(2, 2))', 'M', '16.5', '`range(7, 8)` holds only 7.'),
    ('import random\nx = random.random()\nprint(0 <= x < 1)', 'M', '16.5', 'True for every value `random()` gives.'),
    ('import random\nprint(random.randint(1, 6) in range(1, 7))', 'M', '16.5', ''),
    ('import random\nrandom.randint(2.0, 5)', 'H', '16.5', ''),
    ('import math\nprint(math.floor("7.5"))', 'M', '16.4', ''),
    ('import math\nprint(math.sqrt(-0.0), math.fabs(-0.0))', 'H', '16.4', '−0.0 is allowed; its square root is −0.0.'),
    ('import math\nn = 25\nprint(n ** 0.5 == math.sqrt(n))', 'M', '16.4', ''),
    ('import math\nprint(math.ceil(-0.4), math.floor(0.4))', 'H', '16.4', 'Up from −0.4 is 0 (printed `0`, an int).'),
]


def predict():
    body, n = ('Write exactly what the screen shows. If the program stops with an error, write the lines printed before '
               'it and the last line of the message.\n\n'), 0
    for i, (src, d, sec, why) in enumerate(PREDICT, 1):
        out, msg = screen(src)
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(src)}\n**Answer.**\n\n{fence(out, "text")}\n'
                 + (f'*Why:* {why}\n\n' if why else '\n'))
        n += 1
    ok(screen(PREDICT[1][0])[0] == '-11')
    ok(screen(PREDICT[10][0])[0] == '3.141592653589793' and screen(PREDICT[11][0])[0] == '3')
    ok(screen(PREDICT[12][0])[0] == "NameError: name 'sqrt' is not defined")
    ok(screen(PREDICT[18][0])[0] == '2\n2')
    ok(screen(PREDICT[19][0])[0] == 'dog')
    ok(screen(PREDICT[25][0])[0].startswith('TypeError'))
    ok(screen(PREDICT[27][0])[0] == '-0.0 0.0')
    ok(screen(PREDICT[29][0])[0] == '0 0')
    return page('08-predict-the-output.md', 'Predict the output or the error', 'One or two marks each.', body, n)


# ------------------------------------------------------------------ 9. possible outputs (BM2), decided by ch16_outputs
POSSIBLE = [
    ('import random\ncities = ["Agra", "Pune", "Delhi", "Goa", "Kochi"]\ns = random.randint(0, 2)\n'
     'e = random.randint(2, 3)\nfor i in range(s, e + 1):\n    print(cities[i], end="-")',
     [('s', 'v'), ('e', 'v')],
     [('Agra-Pune-Delhi-', True), ('Pune-Delhi-Goa-', True), ('Delhi-Goa-Kochi-', False), ('Goa-', False)],
     {'c': 'it ends at `"Kochi"`, position 4, so it needs `e` = 4; `e` is at most 3.',
      'd': 'it starts at `"Goa"`, position 3, so it needs `s` = 3; `s` is at most 2.'}, '`s`: 0 and 2; `e`: 2 and 3.', 'E'),
    ('import random\ndays = ["Mon", "Tue", "Wed", "Thu", "Fri"]\na = random.randint(1, 3)\nb = random.randint(0, 2)\n'
     'print(days[a], days[b])',
     [('a', 'v'), ('b', 'v')],
     [('Tue Mon', True), ('Mon Tue', False), ('Thu Wed', True), ('Fri Wed', False)],
     {'b': 'the first day is `days[a]`, and `a` is at least 1, so `"Mon"` cannot come first.',
      'd': '`"Fri"` is position 4; `a` is at most 3.'}, '`a`: 1 and 3; `b`: 0 and 2.', 'E'),
    ('import random\nn = random.randrange(2, 20, 4)\nprint(n, n + 1)',
     [('n', 'v')], [('6 7', True), ('4 5', False), ('18 19', True), ('20 21', False)],
     {'b': '`range(2, 20, 4)` is 2, 6, 10, 14, 18: 4 is not one of them.', 'd': '20 is the stop, never given.'},
     '`n`: 2 and 18.', 'M'),
    ('import random\nk = random.randint(1, 3)\nwhile k <= 3:\n    print(k * 10, end=" ")\n    k = k + 1',
     [('k', 'v')], [('10 20 30', True), ('20 30', True), ('10 20', False), ('30 40', False)],
     {'c': 'the loop always goes on up to `k` = 3, so every output ends with 30.',
      'd': '40 needs `k` = 4 inside the loop, but the loop stops when `k` is more than 3.'}, '`k` (as picked): 1 and 3.', 'M'),
    ('import random\nword = "PYTHON"\na = random.randint(1, 3)\nb = random.randint(3, 5)\nprint(word[a:b])',
     [('a', 'v'), ('b', 'v')], [('YTH', True), ('PYT', False), ('HO', True), ('THON', False)],
     {'b': '`"P"` is position 0; `a` is at least 1.', 'd': '`"THON"` is `word[2:6]`, which needs `b` = 6; `b` is at most 5.'},
     '`a`: 1 and 3; `b`: 3 and 5 (with `a` = 3 and `b` = 3 the slice is empty).', 'M'),
    ('import random\nx = int(random.random() * 4) + 2\nprint(x, x * x)',
     [('x', 'int(v * 4) + 2')], [('2 4', True), ('1 1', False), ('5 25', True), ('6 36', False)],
     {'b': '`int(random() * 4)` is at least 0, so `x` is at least 2.', 'd': '`random() * 4` is less than 4, so `x` is at '
      'most 3 + 2 = 5.'}, '`x`: 2 and 5.', 'M'),
    ('import random\nfor i in range(3):\n    print(random.randint(1, 2), end="")',
     [('1st', 'v'), ('2nd', 'v'), ('3rd', 'v')], [('121', True), ('212', True), ('123', False), ('22', False)],
     {'c': 'each digit is `randint(1, 2)`: 3 is impossible.', 'd': 'the loop always prints three digits.'},
     'each digit: 1 and 2.', 'E'),
    ('import random\nmarks = [35, 48, 62, 77, 90]\np = random.randint(1, 3)\nprint(marks[p - 1], marks[p + 1])',
     [('p', 'v')], [('35 62', True), ('48 62', False), ('62 90', True), ('77 90', False)],
     {'b': 'the two marks are two places apart in the list (positions `p − 1` and `p + 1`); 48 and 62 are neighbours.',
      'd': '77 and 90 are neighbours too.'}, '`p`: 1 and 3.', 'M'),
    ('import random\nn = random.randint(1, 3)\nfor i in range(1, n + 1):\n    print("*" * i)',
     [('n', 'v')], [('*', True), ('* / ** / ***', True), ('**', False), ('* / ** / *** / ****', False)],
     {'c': 'the first line always has one star.', 'd': 'four lines need `n` = 4; `n` is at most 3.'},
     '`n`: 1 and 3. (A / in an option separates the lines.)', 'E'),
    ('import random\ncolours = ["red", "green", "blue", "pink"]\nc = random.randrange(3)\nprint(colours[c].upper())',
     [('c', 'v')], [('RED', True), ('PINK', False), ('BLUE', True), ('red', False)],
     {'b': '`randrange(3)` is 0 to 2; `"pink"` is position 3.', 'd': '`upper()` prints capitals.'}, '`c`: 0 and 2.', 'E'),
    ('import random\nplaces = ["Shimla", "Ooty", "Munnar", "Leh"]\nv = random.randint(0, 3)\n'
     'for i in range(3, v, -1):\n    print(places[i], end=":")',
     [('v', 'v')], [('Leh:Munnar:', True), ('Leh:Munnar:Ooty:Shimla:', False), ('Ooty:Munnar:Leh:', False), ('Leh:', True)],
     {'b': '`range(3, v, -1)` stops before `v`, and `v` is at least 0, so position 0, `"Shimla"`, is never printed.',
      'c': 'the loop counts down from 3, so `"Leh"` comes first.'}, '`v`: 0 and 3 (with 3, nothing is printed).', 'H'),
    ('import random\na = random.randint(1, 3)\nb = random.randint(1, 3)\nprint(a + b)',
     [('a', 'v'), ('b', 'v')], [('2', True), ('7', False), ('1', False), ('6', True)],
     {'b': 'the largest sum is 3 + 3 = 6.', 'c': 'the smallest sum is 1 + 1 = 2.'}, '`a` and `b`: 1 and 3; the sum 2 and 6.',
     'E'),
    ('import random\nstart = random.randint(1, 2)\nfor n in range(start, 10, 3):\n    print(n, end=",")',
     [('start', 'v')], [('1,4,7,', True), ('2,5,8,', True), ('3,6,9,', False), ('1,4,7,10,', False)],
     {'c': 'it needs `start` = 3; `start` is at most 2.', 'd': '10 is the stop of the range, never printed.'},
     '`start`: 1 and 2.', 'M'),
    ('import random\ns = "MANGO"\ni = random.randint(2, 4)\nwhile i >= 0:\n    print(s[i], end="")\n    i = i - 2',
     [('i', 'v')], [('NM', True), ('GA', True), ('ONM', True), ('OGA', False)],
     {'d': '`i` goes down by 2, so after `"O"` (position 4) comes position 2, `"N"`, not `"G"`.'},
     '`i` (as picked): 2 and 4.', 'H'),
    ('import random\nr = random.random()\nif r < 0.5:\n    print("Heads")\nelse:\n    print("Tails")',
     [('r', 'v')], [('Heads', True), ('Tails', True), ('Heads / Tails', False), ('Edge', False)],
     {'c': 'one run prints one line: the `if` and the `else` never both run.', 'd': 'only the two strings can be printed.'},
     '`r`: from 0.0 up to, not including, 1.0.', 'E'),
    ('import math, random\nx = random.randint(1, 4) * 2.5\nprint(math.ceil(x), math.floor(x))',
     [('x', 'v * 2.5')], [('3 2', True), ('5 4', False), ('8 7', True), ('10 9', False)],
     {'b': '`x` = 5.0 is whole: its ceiling and floor are both 5.', 'd': '`x` = 10.0 is whole: both are 10.'},
     '`x`: 2.5 and 10.0.', 'H'),
    ('import random\nteams = ["CSK", "MI", "RCB", "KKR", "SRH", "DC"]\nfor i in range(2):\n'
     '    k = random.randrange(0, 6, 2)\n    print(teams[k], end=" ")',
     [('1st k', 'v'), ('2nd k', 'v')], [('CSK SRH', True), ('MI KKR', False), ('RCB RCB', True), ('DC CSK', False)],
     {'b': '`k` is 0, 2 or 4: `"MI"` (1) and `"KKR"` (3) are never picked.', 'd': '`"DC"` is position 5.'},
     'each `k`: 0 and 4.', 'M'),
    ('import random\nL = [4, 8, 15, 16, 23, 42]\nn = random.randint(2, len(L) - 2)\nprint(L[:n])',
     [('n', 'v')], [('[4, 8]', True), ('[4]', False), ('[4, 8, 15, 16]', True), ('[4, 8, 15, 16, 23]', False)],
     {'b': 'it needs `n` = 1; `n` is at least 2.', 'd': 'it needs `n` = 5; `n` is at most `len(L) - 2`, 4.'},
     '`n`: 2 and 4.', 'M'),
    ('import random\nsize = {1: "S", 2: "M", 3: "L"}\nk = random.randint(1, 3)\nprint(size[k] * k)',
     [('k', 'v')], [('MM', True), ('LL', False), ('S', True), ('SSS', False)],
     {'b': '`"L"` is the value of key 3, so it is printed 3 times.', 'd': '`"S"` is the value of key 1: printed once.'},
     '`k`: 1 and 3.', 'M'),
    ('import random, statistics\na = random.randint(1, 2)\nb = random.randint(3, 4)\nprint(statistics.mean([a, b, 6]))',
     [('a', 'v'), ('b', 'v')], [('4', True), ('4.0', False), ('3.6666666666666665', True), ('5', False)],
     {'b': 'a whole mean of ints is printed as an int, 4.', 'd': 'the largest total is 2 + 4 + 6 = 12, a mean of 4.'},
     '`a`: 1 and 2; `b`: 3 and 4.', 'H'),
]


def possible():
    body = ('For each program, say which outputs are possible, and give the minimum and maximum value of each random '
            'variable. A / in an option separates printed lines. Every output was found by running the program for '
            'every value its random calls can give, and checked against 400 real runs; the answer lists them.\n\n')
    n = 0
    for i, (src, names, opts, why, mm, d) in enumerate(POSSIBLE, 1):
        runs = O.enumerate_runs(src)
        listed, real = O.check_against_python(src)
        outs = [O.shown(o) for o in listed]
        letters = 'abcd'
        for k, (tx, poss) in enumerate(opts):
            ok((tx in outs) == poss, (i, tx, outs))
            ok(poss or letters[k] in why, (i, letters[k]))
        o = ' '.join(f'({letters[k]}) `{tx}`' for k, (tx, _) in enumerate(opts))
        body += f'**Q{i}.** What possible outputs are expected? {o} [2]{tag(d, "16.6")}\n\n{fence(src)}\n'
        poss = [f'({letters[k]})' for k, (_, p) in enumerate(opts) if p]
        body += '**Answer.** ' + ' and '.join(poss) + ' ' + ('is' if len(poss) == 1 else 'are') + ' possible.'
        for k, (tx, p) in enumerate(opts):
            if not p:
                body += f' ({letters[k]}) is impossible: {why[letters[k]]}'
        body += f' Minimum and maximum: {mm}\n\n'
        if len(outs) <= 12:
            body += '*Every output:* ' + '; '.join(f'`{x}`' if not x.startswith('(') else x for x in outs) + '.\n\n'
        else:
            body += f'*The program has {len(outs)} different outputs.*\n\n'
        n += 1
    return page('09-possible-outputs.md', 'What possible outputs?', 'Two marks each, as in the papers.', body, n)


# ------------------------------------------------------------------ 10. find the error
ERRORS = [
    ('import Math\nprint(Math.sqrt(36))', 'import math\nprint(math.sqrt(36))', 'Module names are in small letters.', 'E', '16.2'),
    ('import math\nprint(math.squareroot(36))', 'import math\nprint(math.sqrt(36))', 'The function is `sqrt()`.', 'E', '16.4'),
    ('import math\nprint(math.sqrt(16, 2))', 'import math\nprint(math.sqrt(16))',
     '`sqrt()` takes exactly one number.', 'E', '16.4'),
    ('import random as rd\nprint(random.randint(1, 6))', 'import random as rd\nprint(rd.randint(1, 6))',
     'After `as`, only the alias is known.', 'E', '16.2'),
    ('import math\nprint(math.ceil("4.5"))', 'import math\nprint(math.ceil(float("4.5")))',
     '`ceil()` works on numbers, not strings: convert the string first.', 'E', '16.4'),
    ('import math\nprint(math.pow(0, -2))', 'import math\nprint(math.pow(2, 0))',
     '0 to a negative power would mean dividing by 0: outside what `pow()` accepts.', 'M', '16.4'),
    ('import math\nn = input("Number: ")\nprint(math.sqrt(n))', 'import math\nn = float(input("Number: "))\nprint(math.sqrt(n))',
     '`input()` gives a string; `sqrt()` needs a number.', 'M', '16.4'),
    ('import random\nprint(random.randint(1))', 'import random\nprint(random.randint(1, 6))',
     '`randint()` needs both ends.', 'E', '16.5'),
    ('import random\nprint(random.randint(10, 1))', 'import random\nprint(random.randint(1, 10))',
     'The smaller number comes first.', 'M', '16.5'),
    ('import random\nprint(random.randrange(1.5, 6))', 'import random\nprint(random.randrange(1, 6))',
     '`randrange()` takes whole numbers.', 'M', '16.5'),
    ('import random\nprint(random.random(1, 10))', 'import random\nprint(random.random() * 9 + 1)',
     '`random()` takes no arguments; scale it instead.', 'M', '16.5'),
    ('import statistics\nprint(statistics.mean(4, 8, 6))', 'import statistics\nprint(statistics.mean([4, 8, 6]))',
     '`mean()` takes one list, not separate numbers.', 'M', '16.7'),
    ('import statistics\nprint(statistics.median([]))', 'import statistics\nprint(statistics.median([3, 1, 2]))',
     'An empty list has no median.', 'E', '16.7'),
    ('import statistics\nprint(statistics.average([2, 4]))', 'import statistics\nprint(statistics.mean([2, 4]))',
     'The function is `mean()`.', 'E', '16.7'),
    ('print(math.floor(3.7))\nimport math', 'import math\nprint(math.floor(3.7))',
     'A name is known only after its `import` line has run: imports go at the top.', 'M', '16.2'),
]


def find_error():
    body, n = 'Each program stops with an error. Name the error, say why, and correct the program.\n\n', 0
    for i, (bad, good, why, d, sec) in enumerate(ERRORS, 1):
        typed = ('49',) if 'input(' in bad else ()
        out, msg = screen(bad, typed)
        ok(msg != '', ('no error', bad))
        gout, gmsg = screen(good if 'random()' not in good else good.replace('import random\n', 'import random\nrandom.seed(16)\n'), typed)
        ok(gmsg == '', ('the correction fails', good, gmsg))
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(bad)}\n**Answer.** Python stops with `{msg}`. *Why:* {why}\n\n'
                 f'*Corrected:*\n\n{fence(good)}\n')
        if 'random' not in good:
            body += f'*It prints' + (' (for 49)' if typed else '') + f':*\n\n{fence(gout, "text")}\n'
        n += 1
    return page('10-find-the-error.md', 'Find the error', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 11. write the program
WRITE = [
    ('Read the radius of a circular park and print the length of its boundary fence, rounded up to the next whole metre.',
     'E', '16.4', 'import math\nr = float(input("Radius: "))\nprint("Fence:", math.ceil(2 * math.pi * r), "m")', ('21',)),
    ('Read two whole numbers and print the larger of their square roots.', 'E', '16.4',
     'import math\na = int(input("a: "))\nb = int(input("b: "))\nprint(max(math.sqrt(a), math.sqrt(b)))', ('49', '81')),
    ('Read a price and print it rounded up and rounded down to the nearest 10 rupees.', 'M', '16.4',
     'import math\np = float(input("Price: "))\nprint("Up:", math.ceil(p / 10) * 10)\nprint("Down:", math.floor(p / 10) * 10)',
     ('347',)),
    ('Print a random 3-digit number and the sum of its digits.', 'M', '16.5',
     'import random\nn = random.randint(100, 999)\ntotal = n // 100 + n // 10 % 10 + n % 10\nprint(n, total)', ()),
    ('Print 5 random marks from 0 to 100 and their median.', 'E', '16.7',
     'import random\nimport statistics\nmarks = []\nfor i in range(5):\n    marks.append(random.randint(0, 100))\n'
     'print(marks)\nprint("Median:", statistics.median(marks))', ()),
    ('Ask the user to guess a number from 1 to 5, chosen at random, with only one try; print "Right" or the number.', 'E',
     '16.5', 'import random\nsecret = random.randint(1, 5)\ng = int(input("Guess: "))\nif g == secret:\n    print("Right")\n'
     'else:\n    print("No, it was", secret)', ('3',)),
    ('Read the side of a square and print the side of a square with double its area.', 'M', '16.4',
     'import math\ns = float(input("Side: "))\nprint(round(math.sqrt(2 * s * s), 2))', ('10',)),
    ('Throw a dice 60 times and print how many times 6 came.', 'M', '16.5',
     'import random\nsixes = 0\nfor i in range(60):\n    if random.randint(1, 6) == 6:\n        sixes = sixes + 1\n'
     'print("Sixes:", sixes)', ()),
    ('Read 6 whole numbers into a list and print the mode, and how many times it appears.', 'M', '16.7',
     'import statistics\nL = []\nfor i in range(6):\n    L.append(int(input("Number: ")))\nm = statistics.mode(L)\n'
     'print("Mode:", m, "appears", L.count(m), "times")', ('4', '7', '4', '2', '7', '4')),
    ('Print the hypotenuses of the right triangles with sides (3, 4), (5, 12) and (8, 15), using a list of tuples.', 'M',
     '16.4', 'import math\nsides = [(3, 4), (5, 12), (8, 15)]\nfor a, b in sides:\n    print(a, b, math.sqrt(a * a + b * b))',
     ()),
    ('Make a random 6-letter code from the capital letters A to Z (use `chr()` and `randint(65, 90)`).', 'H', '16.5',
     'import random\ncode = ""\nfor i in range(6):\n    code = code + chr(random.randint(65, 90))\nprint(code)', ()),
    ('Read the scores of 4 rounds and print the mean, rounded to 1 place, and whether it is above the median.', 'H', '16.7',
     'import statistics\nS = []\nfor i in range(4):\n    S.append(int(input("Score: ")))\nm = statistics.mean(S)\n'
     'print("Mean:", round(m, 1))\nprint("Above the median:", m > statistics.median(S))', ('12', '30', '15', '19')),
]


def write_program():
    body, n = 'Each answer is one possible program; each was run, and the run is shown.\n\n', 0
    for i, (q, d, sec, src, typed) in enumerate(WRITE, 1):
        rnd = 'import random' in src
        out, msg = screen(src.replace('import random\n', 'import random\nrandom.seed(16)\n', 1) if rnd else src, typed)
        ok(msg == '', (q, msg))
        body += (f'**Q{i}.** {q} [3]{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n'
                 + ('*A run (made with the seed 16; yours will differ):*' if rnd else '*A run:*') + f'\n\n{fence(out, "text")}\n')
        n += 1
    ok(screen(WRITE[0][3], ('21',))[0].endswith('Fence: 132 m'))
    ok(screen(WRITE[2][3], ('347',))[0].endswith('Up: 350\nDown: 340'))
    ok(screen(WRITE[8][3], WRITE[8][4])[0].endswith('Mode: 4 appears 3 times'))
    return page('11-write-the-program.md', 'Write the program', 'Three marks each.', body, n)


# ------------------------------------------------------------------ 12. formulas as Python expressions (BM5)
FORMULAS = [
    ('√(b² − 4ac)', 'math.sqrt(b * b - 4 * a * c)', 'a, b, c = 1, 7, 12'),
    ('πr²h (the volume of a cylinder)', 'math.pi * r * r * h', 'r, h = 3, 10'),
    ('|x − y|', 'math.fabs(x - y)', 'x, y = 4, 11'),
    ('xʸ', 'math.pow(x, y)', 'x, y = 2, 5'),
    ('⌈a / b⌉', 'math.ceil(a / b)', 'a, b = 17, 5'),
    ('⌊a / b⌋', 'math.floor(a / b)', 'a, b = 17, 5'),
    ('sin x + cos x, x in degrees', 'math.sin(math.radians(x)) + math.cos(math.radians(x))', 'x = 90'),
    ('2πr', '2 * math.pi * r', 'r = 0.5'),
    ('√(s(s − a)(s − b)(s − c)), s = (a + b + c) / 2 (Heron)', 'math.sqrt(s * (s - a) * (s - b) * (s - c))',
     'a, b, c = 3, 4, 5\ns = (a + b + c) / 2'),
    ('eˣ', 'math.pow(math.e, x)', 'x = 0'),
    ('(1 + r/100)ⁿ', 'math.pow(1 + r / 100, n)', 'r, n = 10, 2'),
    ('√x + √y', 'math.sqrt(x) + math.sqrt(y)', 'x, y = 9, 16'),
    ('tan 45°', 'math.tan(math.radians(45))', ''),
    ('the cube root of x', 'math.pow(x, 1 / 3)', 'x = 27'),
    ('⌈√n⌉', 'math.ceil(math.sqrt(n))', 'n = 10'),
]


def formulas():
    body = ('Write each formula as one Python expression, using the names of the syllabus (`radians()` for degrees). The '
            'values used for the answer are given; each answer was run after `import math`.\n\n')
    n = 0
    for i, (f, e, setup) in enumerate(FORMULAS, 1):
        r = value(e, 'import math\n' + setup)
        ok(r[0] == 'value', (f, r))
        body += (f'**Q{i}.** {f}' + (f' (for `{setup.replace(chr(10), "; ")}`)' if setup else '') + f'{tag("E" if i < 9 else "M", "16.4")}'
                 f'\n\n**Answer.** `{e}`, which gives `{r[1]}`.\n\n')
        n += 1
    ok(value('math.sqrt(s * (s - a) * (s - b) * (s - c))', 'import math\na, b, c = 3, 4, 5\ns = (a + b + c) / 2') == ('value', '6.0'))
    ok(value('math.pow(x, 1 / 3)', 'import math\nx = 27') == ('value', '3.0'))
    return page('12-formulas.md', 'Formulas as Python expressions', 'One mark each.', body, n)


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-predict-the-output.md', 'Predict the output or the error'),
            ('09-possible-outputs.md', 'What possible outputs?'), ('10-find-the-error.md', 'Find the error'),
            ('11-write-the-program.md', 'Write the program'), ('12-formulas.md', 'Formulas as Python expressions')]
    t = (f'# Chapter 16: Python Modules: questions\n\n*Chapter 16 · Questions (online). {sum(counts)} questions with '
         'answers, by type. None repeats a question printed in the book; the printed ones, with their flowcharts, are on '
         '[their own page](../practice-flowcharts-of-the-programs.md). Every value, output and error message was made by '
         f'running Python {PYV}.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n')
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              predict(), possible(), find_error(), write_program(), formulas()]
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
