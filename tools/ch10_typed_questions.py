"""Chapter 10 questions by type, online (3 Dec 2026; online plan ch10-online-plan-v4-1.md, O14). About 300 questions on
14 pages in book/unit-2/010-ch10-loops/questions/. Every output, error message, count and value is made here by Python (a
fresh interpreter for each program, or Python's line tracer); every flowchart answer is made from its program by
tools/ch10_flow.py and run against it. None repeats a printed question of Chapter 10 v4. Nothing about map, reduce or
filter (N4). Run from the repository root:  python tools/ch10_typed_questions.py"""
import contextlib
import io
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F  # noqa: E402
from ch10_common import D, PYV, checks, code, ok, run_script  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)


def run(src, typed=()):
    bare = re.sub(r'input\("[^"]*"\)', 'input()', src)
    return run_script(bare, ''.join(f'{t}\n' for t in typed))


def outlines(src, typed=()):
    o, e = run(src, typed)
    ok(e == '', (src, typed, e))
    return [ln for ln in o.split('\n') if ln != '']


def shown(lines):
    return ' / '.join(f'`{x}`' for x in lines) if lines else 'Nothing is printed.'


def page(name, title, intro, body, n):
    head = (f'# Chapter 10: Loops: {title} ({n})\n\n*Chapter 10 · Questions (online). {intro} The difficulty (E easy, M '
            f'medium, H hard) and the section of the book are given in brackets. Every output, count and error message on '
            f'this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


def body_runs(src, line_of_body):
    """How many times line `line_of_body` (1-based) runs, by Python's line tracer."""
    hits = []

    def tr(frame, event, arg):
        if frame.f_code.co_filename == '<q>' and event == 'line' and frame.f_lineno == line_of_body:
            hits.append(1)
        return tr
    buf = io.StringIO()
    sys.settrace(tr)
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, '<q>', 'exec'), {})
    finally:
        sys.settrace(None)
    return len(hits), buf.getvalue()


# the screen each multiple-choice program must give (lines joined by spaces), or the name of its error
EXPECT = {'n = 5\nwhile n < 5:\n    print("Hi")\n    n = n + 1\n': '', 'print(list(range(6)))\n': '[0, 1, 2, 3, 4, 5]',
          'print(list(range(2, 8, 2)))\n': '[2, 4, 6]', 'print(list(range(9, 2, -3)))\n': '[9, 6, 3]',
          'print(list(range(4, 4)))\n': '[]', 'range(1, 10, 0)\n': 'ValueError', 'range(2.5)\n': 'TypeError',
          'print(list(range(10, 51, 10)))\n': '[10, 20, 30, 40, 50]', 'print(list(range(3)))\n': '[0, 1, 2]',
          'print(range(4))\n': 'range(0, 4)', 'for i in range(4):\n    pass\nprint(i)\n': '3',
          'print(len(range(0, 20, 5)))\n': '4', 'print("a", "b", sep="")\n': 'ab', 'print("*", end="")\nprint("*")\n': '**'}


# ================================================================ 01 multiple choice
def mcq():
    items = [
        ('A loop is used to:', ['make a decision', 'repeat statements', 'end a program', 'define a function'], 1,
         'A loop runs a group of statements again and again.', 'E', '10.1', None),
        ('One run of the body of a loop is called:', ['a block', 'an iteration', 'a condition', 'a jump'], 1,
         'Each run is one iteration.', 'E', '10.1', None),
        ('Which is a conditional loop in Python?', ['`for`', '`while`', '`if`', '`range`'], 1,
         '`while` runs as long as its condition is true.', 'E', '10.1', None),
        ('Which loop suits "print the table of 7 from × 1 to × 10"?', ['`while` only', '`for`', '`if`–`else`', 'no loop'], 1,
         'Ten iterations, known before the loop starts: a counting loop, `for`.', 'E', '10.1', None),
        ('Which loop suits "read marks until −1 is typed"?', ['`for` over `range(10)`', '`while`', '`if`', '`range()`'], 1,
         'The number of inputs is not known in advance.', 'E', '10.1', None),
        ('Which is NOT one of the four parts of a `while` loop?', ['initialise', 'test', 'update', 'import'], 3,
         'Initialise, test, body, update.', 'E', '10.2', None),
        ('The test of a `while` loop is asked:', ['once', 'after the body', 'before every iteration', 'only at the end'], 2,
         'Before every iteration: an entry-controlled loop.', 'E', '10.2', None),
        ('`while` is called entry-controlled because:', ['it has a `break`', 'its test comes before the body', 'it always runs once', 'it uses `range()`'], 1,
         'If the test is false at the start, the body never runs.', 'M', '10.2', None),
        ('How many times does this print "Hi"? `n = 5` / `while n < 5:` / `print("Hi")` / `n = n + 1`', ['0', '1', '5', 'for ever'], 0,
         '5 < 5 is false at the start.', 'E', '10.2', 'n = 5\nwhile n < 5:\n    print("Hi")\n    n = n + 1\n'),
        ('An accumulator for a product should start at:', ['0', '1', '−1', 'the first value only'], 1,
         'Starting at 0 makes every product 0.', 'E', '10.3', None),
        ('An accumulator for a sum should start at:', ['0', '1', 'None', '10'], 0, '0 changes nothing in a sum.', 'E', '10.3', None),
        ('A loop that never stops is called:', ['a nested loop', 'an infinite loop', 'a counting loop', 'an empty loop'], 1,
         'Its test never becomes false.', 'E', '10.3', None),
        ('Which makes a `while` loop infinite?', ['a missing update', 'a colon', 'a `print()`', 'an `else`'], 0,
         'Without an update the test never changes.', 'E', '10.3', None),
        ('In IDLE, a program stuck in an infinite loop is stopped with:', ['Ctrl+Z', 'Ctrl+C', 'F5', 'Alt+F4 only'], 1,
         'Ctrl+C stops it with `KeyboardInterrupt`.', 'E', '10.3', None),
        ('`range(6)` gives:', ['1 to 6', '0 to 6', '0 to 5', '1 to 5'], 2, 'The start is 0 and the stop is left out.', 'E', '10.4', 'print(list(range(6)))\n'),
        ('`range(2, 8, 2)` gives:', ['2, 4, 6, 8', '2, 4, 6', '4, 6, 8', '2, 8'], 1, 'The stop 8 is left out.', 'E', '10.4', 'print(list(range(2, 8, 2)))\n'),
        ('`range(9, 2, -3)` gives:', ['9, 6, 3', '9, 6', '9, 6, 3, 0', '3, 6, 9'], 0, 'Down by 3 while above 2.', 'M', '10.4', 'print(list(range(9, 2, -3)))\n'),
        ('`range(4, 4)` gives:', ['4', 'nothing (empty)', 'an error', '0 to 4'], 1, 'Start equals stop: no values.', 'M', '10.4', 'print(list(range(4, 4)))\n'),
        ('`range(1, 10, 0)` gives:', ['1 to 9', 'an endless range', 'a `ValueError`', 'empty'], 2, 'The step cannot be 0.', 'M', '10.4', 'range(1, 10, 0)\n'),
        ('`range(2.5)` gives:', ['0, 1, 2', 'a `TypeError`', '0, 1, 2, 2.5', '2.5'], 1, 'The arguments must be whole numbers.', 'M', '10.4', 'range(2.5)\n'),
        ('Which range gives 10, 20, 30, 40, 50?', ['`range(10, 50, 10)`', '`range(10, 51, 10)`', '`range(1, 6) * 10`', '`range(50, 10, -10)`'], 1,
         'The stop must be past 50.', 'M', '10.4', 'print(list(range(10, 51, 10)))\n'),
        ('`range(5)` is the same as:', ['`range(1, 5)`', '`range(0, 5, 1)`', '`range(0, 6)`', '`range(5, 0)`'], 1,
         'The start is 0 and the step 1 when not given.', 'E', '10.4', None),
        ('`range(3)` will yield an iterable sequence like:', ['[1, 2, 3]', '[0, 1, 2]', '[0, 1, 2, 3]', '[3]'], 1,
         'From 0, leaving 3 out.', 'E', '10.4', 'print(list(range(3)))\n'),
        ('What does `print(range(4))` print?', ['[0, 1, 2, 3]', '0 1 2 3', 'range(0, 4)', '4'], 2, 'A range is not a list.', 'M', '10.4', 'print(range(4))\n'),
        ('In `for i in range(3):`, `i` is called the:', ['loop variable', 'accumulator', 'iterable', 'step'], 0, 'It takes each value in turn.', 'E', '10.5', None),
        ('After `for i in range(4): pass`, `i` is:', ['0', '3', '4', 'not defined'], 1, 'The last value it was given.', 'M', '10.5',
         'for i in range(4):\n    pass\nprint(i)\n'),
        ('`for ch in "LOOP":` runs how many times?', ['1', '3', '4', 'an error'], 2, 'Once per character.', 'E', '10.5', None),
        ('Which of these is NOT iterable?', ['`range(3)`', '`"abc"`', '`[1, 2]`', '`5`'], 3, 'A number cannot give values one by one.', 'M', '10.5', None),
        ('How many iterations does `for k in range(0, 20, 5):` make?', ['3', '4', '5', '20'], 1, '0, 5, 10, 15.', 'E', '10.5', 'print(len(range(0, 20, 5)))\n'),
        ('`for i in range(5): i = i + 2` changes the next value of `i`?', ['yes, by 2', 'no', 'only once', 'it is an error'], 1,
         'The `for` gives `i` its next value anyway.', 'M', '10.5', None),
        ('`for i in range(1, 7, 2)` rewritten with `while` starts with:', ['`i = 1`', '`i = 7`', '`i = 2`', '`i = 0`'], 0,
         'The start becomes the first assignment.', 'E', '10.6', None),
        ('A `while` loop that should become `for i in range(10, 0, -1)` has the test:', ['`i < 0`', '`i > 0`', '`i >= 10`', '`i != 10`'], 1,
         'A negative step: values stay above the stop.', 'M', '10.6', None),
        ('Which loop cannot be a `for` over a range?', ['print 1 to 100', 'a table of 9', 'read until 0 is typed', 'sum of 1 to n'], 2,
         'The number of iterations is not known when it starts.', 'E', '10.6', None),
        ('`break` inside a loop:', ['skips one iteration', 'leaves the loop at once', 'stops the whole program', 'does nothing'], 1,
         'The program goes on after the loop.', 'E', '10.7', None),
        ('`continue` inside a loop:', ['leaves the loop', 'ends only the current iteration', 'restarts the program', 'is an error'], 1,
         'The loop goes on with the next iteration.', 'E', '10.7', None),
        ('`break` and `continue` together are called:', ['jump statements', 'loop variables', 'keywords of `if`', 'accumulators'], 0,
         'They send the program to another place.', 'E', '10.7', None),
        ('Which does nothing at all?', ['`break`', '`continue`', '`pass`', '`return`'], 2, '`pass` only fills a block.', 'E', '10.7', None),
        ('Python has no:', ['`while` loop', '`for` loop', '`do … while` loop', '`break`'], 2,
         'Write `while True:` with `break` at the end instead.', 'M', '10.7', None),
        ('A `break` in an inner loop:', ['ends both loops', 'ends only the inner loop', 'ends only the outer loop', 'is not allowed'], 1,
         'It leaves the loop it is written in.', 'M', '10.8', None),
        ('If the outer loop makes 4 iterations and the inner loop 5 for each, the inner body runs:', ['9 times', '20 times', '5 times', '4 times'], 1,
         '4 × 5 = 20.', 'E', '10.8', None),
        ('`print("a", "b", sep="")` prints:', ['a b', 'ab', 'a,b', '"a""b"'], 1, '`sep=""` puts nothing between.', 'E', '10.8', 'print("a", "b", sep="")\n'),
        ('`print("*", end="")` then `print("*")` prints:', ['* on two lines', '**', '* *', '*\\n*'], 1, '`end=""` keeps the line open.', 'E', '10.8',
         'print("*", end="")\nprint("*")\n'),
        ('`sep` and `end` are given to `print()` as:', ['keyword arguments', 'loop variables', 'operators', 'modules'], 0,
         'By name, after the values.', 'M', '10.8', None),
        ('The sum of the digits of 507 found with `% 10` and `// 10` is:', ['12', '57', '5', '7'], 0, '7 + 0 + 5.', 'E', '10.9', None),
        ('A number equal to the sum of its factors below it is:', ['prime', 'perfect', 'Armstrong', 'palindrome'], 1, '6 = 1 + 2 + 3.', 'E', '10.9', None),
    ]
    body, n = '', 0
    for q, opts, k, why, d, s, src in items:
        ok(len(opts) == 4 and 0 <= k < 4)
        if src:                                   # the exact screen (lines joined by spaces) or the error's name
            o, e = run_script(src)
            want = EXPECT[src]
            if want.endswith('Error'):
                ok(e.startswith(want), (q, e))
            else:
                ok(e == '' and o.replace('\n', ' ').strip() == want, (q, o, e))
        n += 1
        body += (f'**Q{n}.** {q} ' + ' '.join(f'({"abcd"[i]}) {o}' for i, o in enumerate(opts)) + tag(d, s) + '\n\n'
                 f'**Answer.** ({"abcd"[k]}) {opts[k]}. *Why:* {why}\n\n')
    ok(sum(int(c) for c in '507') == 12 and sum(i for i in range(1, 6) if 6 % i == 0) == 6)
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ================================================================ 02 fill in
def fill_in():
    items = [
        ('Python\'s two looping statements are `for` and ____.', '`while`', 'E', '10.1'),
        ('One run of a loop\'s body is one ____.', 'iteration', 'E', '10.1'),
        ('A loop that runs a known number of times is a ____ loop.', 'counting', 'E', '10.1'),
        ('A loop that runs as long as a condition is true is a ____ loop.', 'conditional', 'E', '10.1'),
        ('A `while` loop asks its test before the body, so it is called a ____-test loop.', 'pre', 'E', '10.2'),
        ('A loop whose test comes before the body is an ____-controlled loop.', 'entry', 'E', '10.2'),
        ('The loop `for i in range(10, 1):` makes ____ iterations.', '0', 'E', '10.4'),
        ('A variable that goes up by 1 each time something happens is a ____.', 'counter', 'E', '10.3'),
        ('A variable that collects a running total is an ____.', 'accumulator', 'E', '10.3'),
        ('To find the largest of many numbers, start the largest so far at the ____ number.', 'first', 'M', '10.3'),
        ('A loop that makes one iteration too many or too few has an ____-by-one error.', 'off', 'E', '10.3'),
        ('`range(start, stop, step)`: the ____ is never one of the values.', 'stop', 'E', '10.4'),
        ('When only one argument is given to `range()`, the start is taken as ____.', '0', 'E', '10.4'),
        ('When no step is given to `range()`, the step is taken as ____.', '1', 'E', '10.4'),
        ('For the values 1 to n, write `range(1, ____)`.', '`n + 1`', 'E', '10.4'),
        ('A step of 0 in `range()` gives a ____.', '`ValueError`', 'M', '10.4'),
        ('`range(8, 0, -2)` gives 8, 6, 4 and ____.', '2', 'E', '10.4'),
        ('`len(range(1, 20, 3))` is ____.', str(len(range(1, 20, 3))), 'M', '10.5'),
        ('Anything a `for` can take values from, one by one, is called an ____.', 'iterable', 'E', '10.5'),
        ('In `for size in ["S", "M"]:`, `size` is the loop ____.', 'variable', 'E', '10.5'),
        ('To rewrite `for i in range(a, b, c)` with `while`, the test is `i < ____` (for a positive step).', '`b`', 'M', '10.6'),
        ('The statement that leaves a loop at once is ____.', '`break`', 'E', '10.7'),
        ('The statement that ends only the current iteration is ____.', '`continue`', 'E', '10.7'),
        ('A loop with the test at the end is written in Python as `while ____:` with `break`.', '`True`', 'M', '10.7'),
        ('In `for ch in "loop":`, the name `ch` is called the loop ____.', 'variable', 'E', '10.5'),
        ('`print(1, 2, sep="+")` prints ____.', '`1+2`', 'E', '10.8'),
        ('The keyword argument that decides what `print()` puts after the last value is ____.', '`end`', 'E', '10.8'),
        ('`n % 10` gives the ____ digit of a whole number n.', 'last', 'E', '10.9'),
        ('`n // 10` removes the ____ digit of n.', 'last', 'E', '10.9'),
        ('A number that reads the same backwards, such as 1221, is a ____.', 'palindrome', 'E', '10.9'),
    ]
    ok(len(range(1, 20, 3)) == 7 and list(range(8, 0, -2))[-1] == 2)
    ok(outlines('print(1, 2, sep="+")') == ['1+2'])
    body = ''
    for i, (q, a, d, s) in enumerate(items, 1):
        body += f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, len(items))


# ================================================================ 03 true or false
def true_false():
    items = [
        ('A `while` loop always runs at least once.', False, 'Its test comes first; it may run 0 times.', 'E', '10.2'),
        ('A `for` loop over a range needs no update written by you.', True, '`for` and `range()` give the next value.', 'E', '10.5'),
        ('`range(1, 5)` includes 5.', False, 'The stop is left out: 1 to 4.', 'E', '10.4'),
        ('`range(5, 1, -1)` gives 5, 4, 3, 2.', True, 'Down by 1 while above 1.', 'E', '10.4'),
        ('`range(1, 5, -1)` gives 1, 2, 3, 4.', False, 'It is empty: a negative step from below the stop.', 'M', '10.4'),
        ('`range()` makes a list of all its values at once.', False, 'It makes each value when it is asked; `print(range(3))` shows `range(0, 3)`.', 'M', '10.4'),
        ('The arguments of `range()` may be floats.', False, '`range(2.5)` is a `TypeError`.', 'M', '10.4'),
        ('An accumulator for a product starts at 1.', True, 'Starting at 0 makes every product 0.', 'E', '10.3'),
        ('A loop adding 0.1 to 0.0 reaches exactly 1.0 after ten iterations.', False, '0.1 is not stored exactly: the sum is 0.9999999999999999.', 'H', '10.3'),
        ('`while True:` without `break` never stops by itself.', True, 'True never becomes false.', 'E', '10.3'),
        ('Changing the loop variable inside a `for` body changes its next value.', False, 'The `for` gives the next value of the range anyway.', 'M', '10.5'),
        ('After a loop, the loop variable keeps the last value it was given.', True, 'After `for i in range(5)`, `i` is 4.', 'M', '10.5'),
        ('`for ch in "abc":` takes the characters one by one.', True, 'A string is iterable.', 'E', '10.5'),
        ('Every `while` loop can be rewritten as a `for` over a range.', False, 'Not when the number of iterations is unknown (read until 0).', 'M', '10.6'),
        ('Every `for` over a range can be rewritten as a `while` loop.', True, 'Start, test, update.', 'E', '10.6'),
        ('`continue` ends the loop.', False, 'It ends only the current iteration.', 'E', '10.7'),
        ('`break` in an inner loop also ends the outer loop.', False, 'It leaves only the loop it is written in.', 'M', '10.8'),
        ('Python has a `do … while` loop.', False, 'It writes it with `while True:` and `break`.', 'M', '10.7'),
        ('`pass` and `continue` do the same thing.', False, '`pass` does nothing; `continue` jumps to the next iteration.', 'M', '10.7'),
        ('A line written straight after `break` in the same block never runs.', True, '`break` has already left the loop.', 'M', '10.7'),
        ('In a nested loop, the inner loop makes all its iterations for every iteration of the outer loop.', True, 'Like minutes for every hour.', 'E', '10.8'),
        ('`print("x", end="")` moves to a new line after x.', False, '`end=""` keeps the line open.', 'E', '10.8'),
        ('`sep` can be given before the values in `print()`.', False, 'Keyword arguments come after the values (a `SyntaxError` otherwise).', 'M', '10.8'),
        ('0 has one digit, and a digit counter with `while m > 0:` says so.', False, 'For 0 the loop runs 0 times and the counter says 0.', 'H', '10.9'),
        ('1 is a prime number.', False, 'A prime has exactly two factors; 1 has one.', 'E', '10.9'),
        ('153 is an Armstrong number.', True, '1³ + 5³ + 3³ = 153.', 'M', '10.9'),
        ('28 is a perfect number.', True, '1 + 2 + 4 + 7 + 14 = 28.', 'E', '10.9'),
        ('`for i in range(0):` runs its body once.', False, 'The range is empty: 0 times.', 'E', '10.5'),
        ('A counter usually starts at 0.', True, 'Nothing has been counted yet.', 'E', '10.3'),
        ('`range(-3, 3)` gives six values.', True, '−3, −2, −1, 0, 1, 2.', 'M', '10.4'),
    ]
    x = 0.0
    for _ in range(10):
        x = x + 0.1
    ok(x != 1.0 and list(range(5, 1, -1)) == [5, 4, 3, 2] and list(range(1, 5, -1)) == [] and len(range(-3, 3)) == 6)
    ok(1 ** 3 + 5 ** 3 + 3 ** 3 == 153 and sum(d for d in range(1, 28) if 28 % d == 0) == 28)
    body = ''
    for i, (q, a, why, d, s) in enumerate(items, 1):
        body += f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n'
    return page('03-true-false.md', 'True or false', 'One mark each.', body, len(items))


# ================================================================ 04 assertion and reason
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct '
          'explanation. (c) A is true, R is false. (d) A is false, R is true.')


def assertion_reason():
    items = [
        ('A `while` loop may not run even once.', 'Its test is asked before the body.', 'a', 'E', '10.2'),
        ('`range(1, 10)` gives nine values.', 'The stop of a range is never included.', 'a', 'E', '10.4'),
        ('A product accumulator starts at 1.', '1 is the smallest whole number.', 'c', 'M', '10.3'),
        ('`for i in range(3): i = 10` still makes three iterations.', 'At every iteration the `for` gives `i` the next value of the range.', 'a', 'M', '10.5'),
        ('`while x != 1.0:` adding 0.1 to `x` from 0.0 never stops.', '0.1 cannot be stored exactly in binary.', 'a', 'H', '10.3'),
        ('`break` ends only the current iteration.', '`continue` skips the rest of the current iteration.', 'd', 'E', '10.7'),
        ('Python needs `while True:` and `break` for a loop that runs at least once.', 'Python has no `do … while` loop.', 'a', 'M', '10.7'),
        ('`range(5, 1)` is empty.', 'With the default step of 1, the values must stay below the stop.', 'a', 'M', '10.4'),
        ('`while True:` with no `break` in its body never ends.', 'The test `True` never becomes false.', 'a', 'M', '10.7'),
        ('The day\'s bills (read until 0) cannot be a `for` over a range.', '`for` cannot contain an `if`.', 'c', 'M', '10.6'),
        ('In a nested loop, a `break` in the inner loop ends the outer loop too.', '`break` leaves the loop it is written in.', 'd', 'M', '10.8'),
        ('`print("a", end="")` followed by `print("b")` prints `ab`.', '`end=""` puts nothing after the value.', 'a', 'E', '10.8'),
        ('`range(2.0, 6)` gives 2, 3, 4, 5.', 'The arguments of `range()` must be whole numbers.', 'd', 'M', '10.4'),
        ('Starting the largest so far at 0 can give a wrong answer.', 'All the numbers may be negative.', 'a', 'M', '10.3'),
        ('`for ch in 25:` runs twice.', 'A number is not iterable.', 'd', 'M', '10.5'),
    ]
    ok(run_script('range(2.0, 6)\n')[1].startswith('TypeError') and run_script('for ch in 25:\n    pass\n')[1].startswith('TypeError'))
    ok(outlines('for i in range(3):\n    i = 10\n    print(i)\n') == ['10', '10', '10'])
    body = f'*Choose:* {AR_KEY}\n\n'
    for i, (a, r, k, d, s) in enumerate(items, 1):
        body += f'**Q{i}.** **Assertion (A):** {a} **Reason (R):** {r}{tag(d, s)}\n\n**Answer.** ({k})\n\n'
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(items))


# ================================================================ 05 short answer
def short_answer():
    items = [
        ('What is a loop? Name Python\'s two loops.', 'A loop runs a group of statements again and again. Python has `while` (a conditional loop) and `for` (a counting loop).', 'E', '10.1'),
        ('What is an iteration?', 'One run of the body of a loop. A loop that prints 1 to 5 makes five iterations.', 'E', '10.1'),
        ('Name the four parts of a correct `while` loop, with an example of each.', 'Initialise (`i = 1`), test (`while i <= 5:`), body (`print(i)`), update (`i = i + 1`).', 'E', '10.2'),
        ('Why is `while` called an entry-controlled loop?', 'Its test is asked when the loop is entered, before every iteration; if it is false at the start, the body never runs.', 'E', '10.2'),
        ('What is the difference between a counter and an accumulator?', 'A counter adds 1 each time something happens (`count = count + 1`); an accumulator adds a value (`total = total + bill`).', 'E', '10.3'),
        ('Why does an accumulator for a product start at 1 and one for a sum at 0?', '1 changes nothing in a product and 0 changes nothing in a sum; a product starting at 0 would stay 0.', 'E', '10.3'),
        ('What is an infinite loop? Give two ways one happens by mistake.', 'A loop that never stops because its test never becomes false: the update is missing, or it goes the wrong way (`i = i + 1` in a loop counting down).', 'E', '10.3'),
        ('Why should a loop not test a float with `!=`?', 'Floats such as 0.1 are not stored exactly, so the value may jump past the number tested and `!=` stays true for ever. Use `<` or count with whole numbers.', 'M', '10.3'),
        ('What are the three arguments of `range()`, and their defaults?', '`range(start, stop, step)`: start 0 and step 1 when not given; the stop is always needed and never included.', 'E', '10.4'),
        ('When is a range empty? Give two examples.', 'When the start is on the wrong side of the stop for the step, or equal to it: `range(5, 1)` and `range(1, 5, -1)`; also `range(3, 3)`.', 'M', '10.4'),
        ('Write the range for the odd numbers from 1 to 19.', '`range(1, 20, 2)`.', 'E', '10.4'),
        ('Write the range for 50, 45, 40, …, 5.', '`range(50, 4, -5)` (or any stop from 0 to 4).', 'M', '10.4'),
        ('What is an iterable? Give three examples.', 'Anything a `for` can take values from, one by one: a range, a string, a list.', 'E', '10.5'),
        ('What is the value of the loop variable after `for k in range(2, 11, 3):`?', f'{[k for k in range(2, 11, 3)][-1]}: the last value it was given (2, 5, 8).', 'M', '10.5'),
        ('Rewrite `for n in range(4, 13, 4): print(n)` with `while`.', '`n = 4`, `while n < 13:`, `print(n)`, `n = n + 4`.', 'E', '10.6'),
        ('When must a loop be a `while` and not a `for`?', 'When the number of iterations is not known when the loop starts: until 0 is typed, until a PIN is right, the digits of a number.', 'E', '10.6'),
        ('Which of `break` and `continue` lets the loop go on with its next iteration? What does the other one do?', '`continue`: it skips the rest of the current iteration and the loop goes on. `break` leaves the whole loop at once.', 'E', '10.7'),
        ('What are jump statements? Name two.', 'Statements that send the program to another place: `break` and `continue`.', 'E', '10.7'),
        ('How does Python write a loop that must run at least once?', '`while True:` with the work first and `if condition: break` at the end of the body.', 'M', '10.7'),
        ('In `for r in range(5):` with `for c in range(2):` inside it, how many times does the inner body run? Which loop finishes first in each round?', '5 × 2 = 10 times; the inner loop makes both its iterations before the outer loop moves on.', 'E', '10.8'),
        ('What do `sep` and `end` do in `print()`?', '`sep` is put between the values (a space unless given); `end` is put after the last value (a new line unless given).', 'E', '10.8'),
        ('What is a keyword argument? Give an example.', 'A value given to a function by its name, after the plain values: `end=""` in `print("*", end="")`.', 'M', '10.8'),
        ('How do you take the digits of a number one by one?', '`d = n % 10` gives the last digit, `n = n // 10` removes it; repeat while `n > 0`.', 'E', '10.9'),
        ('What is a perfect number? Give one.', 'A number equal to the sum of its factors below it: 6 = 1 + 2 + 3.', 'E', '10.9'),
        ('Why does a prime test stop the loop with `break` as soon as a divisor is found?', 'One divisor is enough to know the number is composite; trying more wastes time.', 'E', '10.9'),
    ]
    ok([k for k in range(2, 11, 3)] == [2, 5, 8] and list(range(50, 4, -5))[-1] == 5 and list(range(1, 20, 2))[-1] == 19)
    ok(outlines('n = 4\nwhile n < 13:\n    print(n)\n    n = n + 4\n') == outlines('for n in range(4, 13, 4):\n    print(n)\n'))
    body = ''
    for i, (q, a, d, s) in enumerate(items, 1):
        body += f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, len(items))


# ================================================================ 06 long answer
def long_answer():
    items = [
        ('Explain the `while` loop with its four parts, a flowchart in words, and a program that prints the even numbers from 2 to 20.',
         'n = 2\nwhile n <= 20:\n    print(n, end=" ")\n    n = n + 2\nprint()\n', [],
         'Initialise `n = 2`; the test `n <= 20` is asked before every iteration (Yes → body, No → leave the loop); the body prints `n`; the update adds 2. The flowchart: a box, a diamond, the body, and an arrow back to the diamond.', 'M', '10.2'),
        ('Explain `range()` with all three forms, the rule for a negative step and empty ranges, with an example of each.',
         'print(list(range(4)))\nprint(list(range(3, 8)))\nprint(list(range(1, 10, 3)))\nprint(list(range(10, 0, -4)))\nprint(list(range(8, 3)))\n', [],
         'One argument: from 0; two: from the start; three: with a step. A negative step goes down and must start above the stop. A start on the wrong side gives an empty range.', 'M', '10.4'),
        ('Compare `for` and `while` in a table (number of iterations, who writes the parts, risk of an infinite loop, typical use), and rewrite one loop each way.',
         'total = 0\nfor i in range(1, 6):\n    total = total + i\nprint(total)\ntotal = 0\ni = 1\nwhile i <= 5:\n    total = total + i\n    i = i + 1\nprint(total)\n', [],
         '`for`: the number of iterations is known, `for` and `range()` do the start, test and update, no risk over a range; `while`: depends on what happens, you write all four parts, an infinite loop if the update is wrong. Both loops print 15.', 'M', '10.6'),
        ('Explain `break` and `continue` with one program that uses both, and its output.',
         'for n in range(1, 12):\n    if n % 3 == 0:\n        continue\n    if n > 8:\n        break\n    print(n, end=" ")\nprint()\n', [],
         'Multiples of 3 are skipped by `continue`; at the first number above 8 that is not a multiple of 3 (10) the loop ends with `break`.', 'M', '10.7'),
        ('Write a program to print the pattern 5 4 3 2 1 / 5 4 3 2 / 5 4 3 / 5 4 / 5, and explain the two loops.',
         'for r in range(1, 6):\n    for c in range(5, r - 1, -1):\n        print(c, end=" ")\n    print()\n', [],
         'The outer loop counts the rows; row r prints from 5 down to r with the inner loop; `print()` ends the row.', 'H', '10.8'),
        ('Write a program to read n and print the sum of the series 1 + 1/2² + 1/3² + … + 1/n².',
         'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + 1 / i ** 2\nprint("Sum:", total)\n', ['5'],
         'An accumulator from 0; the i-th term is 1 / i².', 'M', '10.9'),
        ('Write a program to read a number and print its reverse and whether it is a palindrome.',
         'n = int(input("Number: "))\nrev = 0\nm = n\nwhile m > 0:\n    rev = rev * 10 + m % 10\n    m = m // 10\nprint("Reverse:", rev)\nprint("Palindrome:", rev == n)\n', ['1331'],
         '`m % 10` is the last digit; `rev * 10 + digit` adds it at the right of the reverse; `m // 10` drops it.', 'M', '10.9'),
        ('Write a program to read n and print the first n multiples of 7 on one line, then their sum.',
         'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    print(7 * i, end=" ")\n    total = total + 7 * i\nprint()\nprint("Sum:", total)\n', ['6'],
         'The i-th multiple is 7 × i; `end=" "` keeps them on one line.', 'E', '10.9'),
        ('Write a menu program that repeats until the user chooses 3: choice 1 prints the square of a number, choice 2 its cube.',
         'while True:\n    choice = int(input("1 Square 2 Cube 3 Exit: "))\n    if choice == 3:\n        break\n    x = int(input("Number: "))\n'
         '    if choice == 1:\n        print(x * x)\n    elif choice == 2:\n        print(x ** 3)\n    else:\n        print("Not on the menu")\n', ['1', '4', '2', '3', '7', '5', '3'],
         'The menu is inside `while True:`, so it comes back after every choice; 3 leaves with `break`.', 'M', '10.7'),
        ('Write a program to read 10 marks and print how many are 33 or more, and the average.',
         'passed = 0\ntotal = 0\nfor i in range(10):\n    m = float(input("Marks: "))\n    total = total + m\n    if m >= 33:\n        passed = passed + 1\nprint("Passed:", passed)\nprint("Average:", total / 10)\n',
         ['45', '30', '67', '89', '12', '33', '50', '78', '90', '25'],
         'A counter (passed) and an accumulator (total) in one loop of ten iterations.', 'M', '10.3'),
    ]
    body = ''
    for i, (q, src, typed, why, d, s) in enumerate(items, 1):
        o = outlines(src, typed)
        body += (f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.**\n\n' + code(src) + '\n*Output'
                 + (f' (typed: {", ".join(typed)})' if typed else '') + ':* ' + shown(o) + f'\n\n*Explanation:* {why}\n\n')
    ok([x.rstrip() for x in outlines(items[3][1])] == ['1 2 4 5 7 8'])
    return page('06-long-answer.md', 'Long-answer questions', 'Three to five marks each.', body, len(items))


# ================================================================ 07 case studies
def case_study():
    cases = [
        ('The store\'s loyalty points',
         'A customer gets 1 point for every ₹100 of a bill. The cashier types the bills of one customer for the month, '
         'ending with 0. (a) Which loop suits this, and why? (b) Write the program to print the total spent and the points. '
         '(c) What does it print for 450, 1200, 80, 0?',
         'total = 0\nbill = float(input("Bill: "))\nwhile bill != 0:\n    total = total + bill\n    bill = float(input("Bill: "))\nprint("Spent:", total)\nprint("Points:", int(total // 100))\n',
         ['450', '1200', '80', '0'], '(a) `while`: the number of bills is not known. (b) The program. (c) See the output.'),
        ('A school sports day',
         'The time of each of n runners (in seconds) is typed. (a) Print the fastest time. (b) How many runners took less '
         'than 15 seconds? (c) Why must the fastest time start at the first runner\'s time?',
         'n = int(input("Runners: "))\nbest = float(input("Time: "))\nfast = 0\nif best < 15:\n    fast = 1\nfor i in range(n - 1):\n'
         '    t = float(input("Time: "))\n    if t < best:\n        best = t\n    if t < 15:\n        fast = fast + 1\nprint("Fastest:", best)\nprint("Under 15 s:", fast)\n',
         ['4', '16.2', '14.8', '15.0', '13.9'], '(a), (b) The program; (c) starting at 0 would always say 0 seconds.'),
        ('A savings plan',
         'Riya saves ₹500 in the first month and ₹100 more every month than the month before. (a) In which month do her '
         'savings first reach ₹10,000? (b) Why is this a `while` loop?',
         'month = 1\nsave = 500\ntotal = 500\nwhile total < 10000:\n    month = month + 1\n    save = save + 100\n    total = total + save\nprint("Month:", month)\nprint("Total:", total)\n',
         [], '(b) The number of months is what we want to find: it is not known when the loop starts.'),
        ('Printing a receipt number pattern',
         'A printer prints the row numbers of a 4-row seating chart as 1 / 2 2 / 3 3 3 / 4 4 4 4. (a) Write it with two '
         'loops. (b) How many numbers are printed in all? (c) What changes for 6 rows?',
         'n = 4\ncount = 0\nfor r in range(1, n + 1):\n    for c in range(r):\n        print(r, end=" ")\n        count = count + 1\n    print()\nprint("Numbers printed:", count)\n',
         [], '(b) 1 + 2 + 3 + 4 = 10. (c) Only `n = 6`: then 21 numbers.'),
        ('A PIN with three tries',
         'An app asks for a 4-digit PIN (1234) at most three times. (a) Write the program with `while` and `break`. (b) What '
         'is printed for 1111, 1234? (c) What is printed for three wrong PINs?',
         'tries = 0\nwhile tries < 3:\n    pin = int(input("PIN: "))\n    tries = tries + 1\n    if pin == 1234:\n        print("Welcome")\n        break\n'
         'if pin != 1234:\n    print("Card blocked")\n', ['1111', '1234'], '(c) "Card blocked" after the third try.'),
    ]
    body = ''
    for i, (title, q, src, typed, ans) in enumerate(cases, 1):
        o = outlines(src, typed)
        body += (f'## Case {i}: {title}\n\n{q}{tag("M", "10.2–10.8")}\n\n**Answer.**\n\n' + code(src) + '\n*Output'
                 + (f' (typed: {", ".join(typed)})' if typed else '') + ':* ' + shown(o) + f'\n\n{ans}\n\n')
    ok(outlines(cases[4][2], ['1', '2', '3']) == ['Card blocked'])
    ok(outlines(cases[3][2])[-1] == 'Numbers printed: 10')
    return page('07-case-study.md', 'Case studies', 'Four to five marks each.', body, len(cases))


# ================================================================ 08 predict the output (generated)
def predict():
    R = random.Random(1010)
    body, n = '', 0

    def item(src, why, d, s):
        nonlocal body, n
        o = outlines(src)
        n += 1
        body += f'**Q{n}.**{tag(d, s)}\n\n' + code(src) + '\n**Answer.** ' + shown(o) + f' *Why:* {why}\n\n'

    body += '## while loops\n\n'
    for a, b, c in [(1, 10, 3), (2, 20, 5), (10, 0, -3), (5, 30, 7), (100, 10, -25)]:
        op = '<' if c > 0 else '>'
        upd = f'x = x + {c}' if c > 0 else f'x = x - {-c}'
        src = f'x = {a}\nwhile x {op} {b}:\n    print(x)\n    {upd}\n'
        item(src, f'x starts at {a} and goes {"up" if c > 0 else "down"} by {abs(c)}; the loop ends when `x {op} {b}` becomes false.', 'E', '10.2')
    for k in [1, 2, 3]:
        src = f'n = 1\nwhile n < 100:\n    n = n * {k + 1}\nprint(n)\n'
        item(src, 'The test is asked before each multiplication; the first value that is not below 100 is printed.', 'M', '10.2')
    body += '## Accumulators\n\n'
    for n_ in [3, 4, 6]:
        src = f'total = 0\nfor i in range(1, {n_ + 1}):\n    total = total + i * i\nprint(total)\n'
        item(src, f'1² + … + {n_}².', 'E', '10.3')
    for n_ in [4, 5]:
        src = f'p = 1\nfor i in range(2, {n_ + 1}):\n    p = p * i\nprint(p)\n'
        item(src, f'{n_}! (1 is left out, it changes nothing).', 'E', '10.3')
    src = 'p = 0\nfor i in range(1, 5):\n    p = p * i\nprint(p)\n'
    item(src, 'A product that starts at 0 stays 0.', 'M', '10.3')
    body += '## range and for\n\n'
    for args in [(4,), (3, 9), (2, 15, 4), (20, 5, -5), (-2, 3), (6, 2), (0, 10, 3)]:
        src = f'for i in range({", ".join(map(str, args))}):\n    print(i, end=" ")\nprint("|")\n'
        vals = list(range(*args))
        item(src, 'The values: ' + (', '.join(map(str, vals)) if vals else 'none (an empty range)') + '; then `|`.', 'E', '10.4')
    for word in ['CODE', 'Py']:
        src = f'for ch in "{word}":\n    print(ch * 2, end="-")\nprint()\n'
        item(src, 'Each character twice, each followed by `-`.', 'M', '10.5')
    src = 'for size in ["S", "M", "L"]:\n    print("Size", size)\n'
    item(src, 'The items of the list, one by one.', 'E', '10.5')
    src = 'for i in range(3):\n    i = i * 10\n    print(i, end=" ")\nprint(i)\n'
    item(src, 'The `for` gives `i` 0, 1, 2 whatever the body did; after the loop `i` is the last value the body made.', 'H', '10.5')
    body += '## break and continue\n\n'
    for stop in [3, 5]:
        src = f'for i in range(1, 8):\n    if i == {stop}:\n        break\n    print(i, end=" ")\nprint("end")\n'
        item(src, f'At {stop} the loop is left.', 'E', '10.7')
    for skip in [2, 4]:
        src = f'for i in range(1, 7):\n    if i % {skip} == 0:\n        continue\n    print(i, end=" ")\nprint("end")\n'
        item(src, f'Multiples of {skip} are skipped.', 'E', '10.7')
    src = 'n = 10\nwhile True:\n    n = n - 3\n    if n < 0:\n        break\n    print(n)\n'
    item(src, 'The test in the middle: −2 is not printed.', 'M', '10.7')
    src = 'i = 0\nwhile i < 5:\n    i = i + 1\n    if i == 3:\n        continue\n    print(i)\n'
    item(src, 'The update comes before `continue`, so the loop goes on.', 'M', '10.7')
    body += '## Nested loops and print\n\n'
    for a, b in [(2, 3), (3, 2)]:
        src = f'for i in range({a}):\n    for j in range({b}):\n        print(i, j)\n'
        item(src, f'{a} × {b} = {a * b} lines.', 'E', '10.8')
    for n_ in [3, 4]:
        src = f'for r in range(1, {n_ + 1}):\n    print("#" * r)\n'
        item(src, 'Row r has r `#`s.', 'E', '10.8')
    src = 'for r in range(3):\n    for c in range(3):\n        if c == r:\n            break\n        print(c, end="")\n    print("/")\n'
    item(src, 'The inner loop stops when c reaches r.', 'H', '10.8')
    for sep, end in [('-', '!'), ('', '.'), (', ', '\\n')]:
        src = f'print("a", "b", "c", sep="{sep}", end="{end}")\nprint("next")\n'
        item(src, '`sep` between the values, `end` after them.', 'M', '10.8')
    body += '## Programs with numbers\n\n'
    for v in [4721, 905, 7]:
        src = f'n = {v}\ns = 0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10\nprint(s)\n'
        item(src, 'The sum of the digits.', 'M', '10.9')
    for v in [12, 13]:
        src = f'n = {v}\ncount = 0\nfor d in range(1, n + 1):\n    if n % d == 0:\n        count = count + 1\nprint(count)\n'
        item(src, 'The number of factors.', 'M', '10.9')
    for _ in range(4):
        a, b = R.randint(2, 6), R.randint(2, 5)
        src = f'x = 0\nfor i in range({a}):\n    for j in range({b}):\n        x = x + 1\nprint(x)\n'
        item(src, f'The inner line runs {a} × {b} times.', 'M', '10.8')
    return page('08-predict-the-output.md', 'Predict the output', 'One or two marks each. Write the output, then check.', body, n)


# ================================================================ 09 find the error
def find_error():
    items = [
        ('n = 10\nwhile n > 0\n    print(n)\n    n = n - 3\n', 'The colon after the condition is missing: `while n > 0:`.', 'E'),
        ('for i in range(5)\n    print(i)\n', 'The colon is missing: `for i in range(5):`.', 'E'),
        ('i = 1\nwhile i <= 5:\nprint(i)\ni = i + 1\n', 'The body is not indented (and so the update would be outside the loop).', 'E'),
        ('For i in range(3):\n    print(i)\n', 'Keywords are in small letters: `for`.', 'E'),
        ('for i in range(1, 10, 0):\n    print(i)\n', 'The step cannot be 0 (`ValueError`).', 'M'),
        ('for i in range(2.5):\n    print(i)\n', 'The arguments of `range()` must be whole numbers (`TypeError`).', 'M'),
        ('for i in 10:\n    print(i)\n', 'A number is not iterable: write `range(10)`.', 'M'),
        ('for i in range(5):\nprint(i)\n', 'The body must be indented.', 'E'),
        ('while i < 5:\n    print(i)\n    i = i + 1\n', '`i` has no value before the loop (`NameError`): initialise `i = 0` first.', 'M'),
        ('i = 0\nwhile i < 3:\n    print(i)\n    i++\n', 'Python has no `++`: write `i = i + 1` (or `i += 1`).', 'M'),
        ('print("a", end="")\nprint(end="", "b")\n', 'A keyword argument must come after the values: `print("b", end="")`.', 'M'),
        ('for i in range(3):\n    if i == 1:\n        break\n    else\n        print(i)\n', 'The colon after `else` is missing.', 'E'),
        ('x = 5\nif x > 0:\n    break\n', '`break` is allowed only inside a loop.', 'M'),
        ('for i in range(3):\n    continue\n        print(i)\n', 'Line 3 is indented more than the line above, with no header: an unexpected indent.', 'M'),
        ('n = int(input("n: "))\nfor i in range(1, n + 1)\n    total = total + i\n', 'The colon is missing, and `total` needs `total = 0` before the loop.', 'M'),
        ('while True\n    print("again")\n', 'The colon after `True` is missing.', 'E'),
        ('for i in range(1, 5):\n    print(i)\n  print("in the loop")\n', 'Line 3 is two spaces in: a level that was never used.', 'M'),
        ('count = 0\nfor ch in "hello":\n    count = count + 1\nprint(Count)\n', 'Names are case-sensitive: `Count` is not `count` (`NameError`).', 'E'),
    ]
    body = ''
    n = 0
    for src, fix, d in items:
        o, e = run_script(src)
        ok(e != '', (src, o))
        n += 1
        body += f'**Q{n}.** Find the error(s) and correct them.{tag(d, "10.2–10.8")}\n\n' + code(src) + f'\n**Answer.** {fix} *Python says:* `{e}`\n\n'
    return page('09-find-the-error.md', 'Find the error', 'Two marks each. Each program was run: Python\'s message is given.', body, n)


# ================================================================ 10 write the program
def write_code():
    items = [
        ('Print the numbers from 1 to 20 that are divisible by 3.', 'for i in range(3, 21, 3):\n    print(i, end=" ")\nprint()\n', []),
        ('Read n and print the squares of 1 to n.', 'n = int(input("n: "))\nfor i in range(1, n + 1):\n    print(i * i)\n', ['4']),
        ('Read n and print n, n − 1, …, 1 on one line.', 'n = int(input("n: "))\nfor i in range(n, 0, -1):\n    print(i, end=" ")\nprint()\n', ['6']),
        ('Read a number and print how many digits it has (0 has one digit).',
         'n = int(input("Number: "))\ncount = 1\nwhile n >= 10:\n    n = n // 10\n    count = count + 1\nprint("Digits:", count)\n', ['40521']),
        ('Read numbers until 0 is typed and print the largest.',
         'x = int(input("Number: "))\nbig = x\nwhile x != 0:\n    if x > big:\n        big = x\n    x = int(input("Number: "))\nprint("Largest:", big)\n', ['7', '-2', '19', '4', '0']),
        ('Print the sum of the even numbers from 2 to 100.', 'total = 0\nfor i in range(2, 101, 2):\n    total = total + i\nprint(total)\n', []),
        ('Read x and n and print x to the power n with a loop (no `**`).',
         'x = int(input("x: "))\nn = int(input("n: "))\np = 1\nfor i in range(n):\n    p = p * x\nprint(p)\n', ['3', '4']),
        ('Read a word and print it backwards with a loop.',
         'w = input("Word: ")\nback = ""\nfor ch in w:\n    back = ch + back\nprint(back)\n', ['LOOP']),
        ('Read a word and count its vowels.',
         'w = input("Word: ")\ncount = 0\nfor ch in w:\n    if ch in "aeiouAEIOU":\n        count = count + 1\nprint("Vowels:", count)\n', ['Education']),
        ('Print the first 8 terms of 1, 3, 6, 10, 15, … (each term adds one more than the last).',
         't = 0\nfor i in range(1, 9):\n    t = t + i\n    print(t, end=" ")\nprint()\n', []),
        ('Read a number and print its multiplication table backwards, from × 10 to × 1.',
         'n = int(input("Number: "))\nfor i in range(10, 0, -1):\n    print(n, "x", i, "=", n * i)\n', ['9']),
        ('Print a 4 × 4 square of stars using two loops.', 'for r in range(4):\n    for c in range(4):\n        print("*", end=" ")\n    print()\n', []),
        ('Read n and print the sum 1 − 2 + 3 − 4 + … ± n.',
         'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    if i % 2 == 1:\n        total = total + i\n    else:\n        total = total - i\nprint(total)\n', ['7']),
        ('Keep asking for a password until "open" is typed; then print how many tries it took.',
         'tries = 1\npw = input("Password: ")\nwhile pw != "open":\n    tries = tries + 1\n    pw = input("Password: ")\nprint("Tries:", tries)\n', ['abc', 'Open', 'open']),
        ('Print all the two-digit numbers whose digits add up to 10.',
         'for n in range(10, 100):\n    if n // 10 + n % 10 == 10:\n        print(n, end=" ")\nprint()\n', []),
    ]
    body = ''
    for i, (q, src, typed) in enumerate(items, 1):
        o = outlines(src, typed)
        body += (f'**Q{i}.** {q}{tag("M", "10.2–10.9")}\n\n**Answer.**\n\n' + code(src) + '\n*Output'
                 + (f' (typed: {", ".join(typed)})' if typed else '') + ':* ' + shown(o) + '\n\n')
    ok(outlines(items[3][1], ['0']) == ['Digits: 1'] and outlines(items[12][1], ['7']) == ['4'])
    return page('10-write-the-program.md', 'Write the program', 'Two to four marks each. One answer is shown; others are possible.', body, len(items))


# ================================================================ 11 how many times (counted by Python's line tracer)
def how_many():
    R = random.Random(11)
    body, n = ('For each loop: **how many times does the marked line run?** The answers were counted by Python\'s line '
               'tracer while the program ran.\n\n'), 0
    progs = []
    for a, b, c in [(0, 10, 1), (1, 10, 2), (5, 50, 5), (10, 0, -1), (3, 3, 1), (2, 30, 7), (20, 1, -4), (0, 1, 1)]:
        progs.append((f'for i in range({a}, {b}, {c}):\n    print(i)\n', 2))
    for start, lim, k in [(1, 100, 2), (1, 50, 3), (2, 1000, 10), (64, 1, 2)]:
        if start < lim:
            progs.append((f'k = {start}\nwhile k < {lim}:\n    k = k * {k}\n', 3))
        else:
            progs.append((f'k = {start}\nwhile k > {lim}:\n    k = k // {k}\n', 3))
    for v in [9045, 7, 100000]:
        progs.append((f'n = {v}\nwhile n > 0:\n    n = n // 10\n', 3))
    for _ in range(5):
        a, b = R.randint(2, 5), R.randint(2, 6)
        progs.append((f'for i in range({a}):\n    for j in range({b}):\n        x = i + j\n', 3))
    for r in [4, 5]:
        progs.append((f'for i in range(1, {r + 1}):\n    for j in range(i):\n        x = i * j\n', 3))
    progs.append(('for i in range(1, 20):\n    if i % 5 == 0:\n        break\n    x = i\n', 4))
    progs.append(('for i in range(1, 20):\n    if i % 5 == 0:\n        continue\n    x = i\n', 4))
    progs.append(('n = 10\nwhile n != 0:\n    n = n - 2\n', 3))
    progs.append(('x = 3\nwhile x > 10:\n    x = x + 1\n', 3))
    for src, line in progs:
        cnt, _ = body_runs(src, line)
        n += 1
        numbered = '\n'.join(f'{i:>2}{" ◀" if i == line else "  "} {ln}' for i, ln in enumerate(src.rstrip().split('\n'), 1))
        body += f'**Q{n}.** How many times does line {line} run?{tag("M", "10.2–10.8")}\n\n' + code(numbered, 'text') + f'\n**Answer.** {cnt}.\n\n'
    return page('11-how-many-times.md', 'How many times?', 'One mark each.', body, n)


# ================================================================ 12 rewrite using (each pair run both ways)
def rewrite():
    pairs = [
        ('for i in range(4, 20, 4):\n    print(i)\n', 'i = 4\nwhile i < 20:\n    print(i)\n    i = i + 4\n', 'while'),
        ('for k in range(9, 0, -3):\n    print(k)\n', 'k = 9\nwhile k > 0:\n    print(k)\n    k = k - 3\n', 'while'),
        ('for c in range(10):\n    print(c * c)\n', 'c = 0\nwhile c < 10:\n    print(c * c)\n    c = c + 1\n', 'while'),
        ('for n in range(-5, 6, 5):\n    print(n)\n', 'n = -5\nwhile n < 6:\n    print(n)\n    n = n + 5\n', 'while'),
        ('t = 0\nfor i in range(1, 11):\n    t = t + i\nprint(t)\n', 't = 0\ni = 1\nwhile i < 11:\n    t = t + i\n    i = i + 1\nprint(t)\n', 'while'),
        ('x = 1\nwhile x <= 9:\n    print(x)\n    x = x + 2\n', 'for x in range(1, 10, 2):\n    print(x)\n', 'for'),
        ('y = 30\nwhile y > 0:\n    print(y)\n    y = y - 10\n', 'for y in range(30, 0, -10):\n    print(y)\n', 'for'),
        ('a = 0\nwhile a < 5:\n    print("Hi", a)\n    a = a + 1\n', 'for a in range(5):\n    print("Hi", a)\n', 'for'),
        ('m = 2\nwhile m <= 64:\n    print(m)\n    m = m * 2\n', None, 'for'),
        ('n = 100\nwhile n >= 10:\n    print(n)\n    n = n - 15\n', 'for n in range(100, 9, -15):\n    print(n)\n', 'for'),
        ('s = 0\nj = 3\nwhile j <= 15:\n    s = s + j\n    j = j + 3\nprint(s)\n', 's = 0\nfor j in range(3, 16, 3):\n    s = s + j\nprint(s)\n', 'for'),
        ('for i in range(5, 0, -1):\n    print("*" * i)\n', 'i = 5\nwhile i > 0:\n    print("*" * i)\n    i = i - 1\n', 'while'),
    ]
    body, n = '', 0
    for a, b, to in pairs:
        n += 1
        body += f'**Q{n}.** Rewrite using a `{to}` loop.{tag("M", "10.6")}\n\n' + code(a) + '\n**Answer.**\n\n'
        if b is None:
            body += ('A `for` over a range cannot do it: `m` is **multiplied** by 2, so the values 2, 4, 8, … are not an equal '
                     'step apart. Keep the `while`, or use `for e in range(1, 7): print(2 ** e)`.\n\n')
            ok(outlines(a) == outlines('for e in range(1, 7):\n    print(2 ** e)\n'))
            continue
        ok(outlines(a) == outlines(b), (a, b))
        body += code(b) + '\nBoth print: ' + ', '.join(outlines(a)) + '.\n\n'
    return page('12-rewrite-using.md', 'Rewrite using for / while', 'Two marks each. Every pair was run: both print the same.', body, n)


# ================================================================ 13 draw the flowchart (answers made from the programs)
def draw_flow():
    qs = [('Draw a flowchart to print the even numbers from 2 to 10.', 'n = 2\nwhile n <= 10:\n    print(n)\n    n = n + 2\n', [[]]),
          ('Draw a flowchart to read n and print the sum of 1 to n.', 'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + i\nprint(total)\n', [['5'], ['0']]),
          ('Draw a flowchart to read numbers until a negative number is typed, and print how many were read (not counting it).',
           'count = 0\nx = int(input("Number: "))\nwhile x >= 0:\n    count = count + 1\n    x = int(input("Number: "))\nprint(count)\n', [['4', '0', '7', '-1'], ['-5']]),
          ('Draw a flowchart to read a number and print its factorial.', 'n = int(input("n: "))\nf = 1\nwhile n > 1:\n    f = f * n\n    n = n - 1\nprint(f)\n', [['5'], ['0']]),
          ('Draw a flowchart to print the numbers 1 to 20 that are multiples of 3 or 5.',
           'for i in range(1, 21):\n    if i % 3 == 0 or i % 5 == 0:\n        print(i)\n', [[]]),
          ('Draw a flowchart to read 5 numbers and print how many are positive.',
           'pos = 0\nfor i in range(5):\n    x = int(input("Number: "))\n    if x > 0:\n        pos = pos + 1\nprint(pos)\n', [['3', '-1', '0', '8', '2']])]
    body = ''
    for i, (q, src, ex) in enumerate(qs, 1):
        b = F.Builder(f'c10-qdraw-{i}', src)
        al = b.build()
        it = F.Item(f'qdraw-{i}', f'Q{i}', src, ex, 'questions page', 'Q', '', ex[0], al, b.lines, b.kinds)
        ok(F.verify(it) > 0)
        _, p = F.draw(it, path=True)
        body += (f'**Q{i}.** {q}{tag("M", "10.2–10.8")}\n\n**Answer.** The program below is drawn box by box (a `for` over a '
                 'range in its `while` form); the path of one run is in orange.\n\n'
                 f'![Flowchart answer to Q{i}](../../../assets/images/ch10/{p.name}){{ width="420" }}\n\n' + code(src) + '\n')
        o = outlines(src, ex[0])
        body += '*Output' + (f' (typed: {", ".join(ex[0])})' if ex[0] else '') + ':* ' + shown(o) + '\n\n'
    return page('13-draw-the-flowchart.md', 'Draw the flowchart', 'Two to three marks each. The answers are made from the programs and checked against them.', body, len(qs))


# ================================================================ 14 which lines run
def which_lines():
    body, n = ('For each program, list the **line numbers** that run, in order. Line 1 always runs. *Why this helps:* it is '
               'exactly what [Watch the loop](../see-it-watch-the-loop.md) shows.\n\n'), 0
    progs = ['i = 1\nwhile i < 3:\n    i = i + 1\nprint(i)\n',
             'for k in range(2):\n    print(k)\nprint("end")\n',
             'n = 5\nwhile n > 10:\n    n = n - 1\nprint(n)\n',
             'for i in range(3):\n    if i == 1:\n        continue\n    print(i)\n',
             'for i in range(3):\n    if i == 1:\n        break\n    print(i)\nprint("end")\n',
             'x = 0\nwhile True:\n    x = x + 1\n    if x == 2:\n        break\nprint(x)\n']
    for src in progs:
        seen = []

        def tr(frame, event, arg):
            if frame.f_code.co_filename == '<q>' and event == 'line':
                seen.append(frame.f_lineno)
            return tr
        buf = io.StringIO()
        sys.settrace(tr)
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(src, '<q>', 'exec'), {})
        finally:
            sys.settrace(None)
        ok(buf.getvalue() == run_script(src)[0])
        n += 1
        body += (f'**Q{n}.**{tag("M", "10.2–10.7")}\n\n' + code('\n'.join(f'{i:>2}  {ln}' for i, ln in enumerate(src.rstrip().split("\n"), 1)), 'text') +
                 f'\n**Answer.** Lines {", ".join(map(str, seen))}. *Output:* ' + shown([x for x in buf.getvalue().split('\n') if x]) + '\n\n')
    body += ('*How the answers were made:* each program was run with Python\'s line tracer, which reports every line as it runs. '
             'A loop\'s header line is reported each time its test is asked (or its next value is taken), including the last '
             'time, when the loop ends.\n')
    return page('14-which-lines-run.md', 'Which lines run?', 'One or two marks each.', body, n)


def main():
    for old in ('01-mcq.md', '02-fill-in.md', '03-true-false.md', '04-assertion-reason.md', '05-short-answer.md',
                '06-long-answer.md', '07-case-study.md'):
        pass                                     # placeholders are overwritten below
    counts = [('01-mcq.md', 'Multiple-choice questions', mcq()), ('02-fill-in.md', 'Fill in the blanks', fill_in()),
              ('03-true-false.md', 'True or false', true_false()), ('04-assertion-reason.md', 'Assertion and reason', assertion_reason()),
              ('05-short-answer.md', 'Short-answer questions', short_answer()), ('06-long-answer.md', 'Long-answer questions', long_answer()),
              ('07-case-study.md', 'Case studies', case_study()), ('08-predict-the-output.md', 'Predict the output', predict()),
              ('09-find-the-error.md', 'Find the error', find_error()), ('10-write-the-program.md', 'Write the program', write_code()),
              ('11-how-many-times.md', 'How many times?', how_many()), ('12-rewrite-using.md', 'Rewrite using for / while', rewrite()),
              ('13-draw-the-flowchart.md', 'Draw the flowchart', draw_flow()), ('14-which-lines-run.md', 'Which lines run?', which_lines())]
    total = sum(c for _, _, c in counts)
    idx = (f'# Chapter 10: Loops: questions ({total})\n\nThese questions are for **learning**: every answer is directly below '
           'its question, with the reason. None of them repeats a question printed in the chapter. Every output, count and '
           f'error was made by running Python {PYV}; every flowchart answer was made from its program and run against it.\n\n'
           '| Page | Questions |\n|---|:-:|\n' + ''.join(f'| [{t}]({f}) | {c} |\n' for f, t, c in counts) +
           '\nThe flowcharts of the **printed** programs and questions are on their own page: [Flowcharts of the programs](../practice-flowcharts-of-the-programs.md).\n')
    (Q / 'index.md').write_text(idx, encoding='utf-8')
    print('total', total, checks[0], 'checks')


if __name__ == '__main__':
    main()
