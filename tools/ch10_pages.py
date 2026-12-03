"""Chapter 10 online pages (3 Dec 2026; online plan ch10-online-plan-v4-1.md, O1-O19, approved "76 Ch10-6": yes to
O-A to O-G; O-H: the loop-faults table and the NCERT exercises page now).
  index.md                         O1  every page (QR 1001); for teachers: NCERT's order
  more-10-2-10-3-while.md          O3  flowcharts of 10.2-10.3; infinite loops and how to stop them; the safety limit;
                                       ask until valid; even and odd sums (BM9); the second largest (BM7) (QR 1003)
  more-10-4-range.md               O4  range() in full (P5); the square-bracket notation; every kind of range; drills (1004)
  more-10-5-for.md                 O5  for over a range, a string, a list; iterables (BM2, BM3); counting iterations (1005)
  more-10-6-rewrite.md             O6  ten rewrite pairs, each run both ways (1006)
  more-10-7-break-continue.md      O7  drills; dead code after break (B10); where the test stands; guess the number (1007)
  more-10-8-patterns.md            O8  every pattern of the papers with its row and column table; NCERT's two (BM8);
                                       the print() playground: sep and end (register A1) (1008)
  more-10-9-programs.md            O9  the practical-list programs with flowcharts; primes between (BM6); Y7-Y11; B9 (1009)
  beyond-loop-else.md              O12 else on a loop (BM5, B7)
  practice-loop-faults.md          O-H the table of loop faults: never stops, never runs, one too many, one too few
  practice-ncert-exercises.md      O-H NCERT chapter 6's loop exercises, rewritten and answered, every answer run
  practise-and-revise.md           O19 the end page (1012)
Every output and error is made by running Python here (a fresh interpreter for each program); every flowchart is made
from its program and checked (tools/ch10_flow.py). Run from the repository root:  python tools/ch10_pages.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F  # noqa: E402
from ch10_common import (D, PYV, checks, code, error_of, head, links, ok, program, run_script, shell,  # noqa: E402
                         write)
from ch10_qflow import render  # noqa: E402


def runs(src, inputs):
    """'input → what it prints' for several inputs (prompts removed)."""
    bare = re.sub(r'input\("[^"]*"\)', 'input()', src)
    out = []
    for typed in inputs:
        o, e = run_script(bare, ''.join(t + '\n' for t in typed))
        ok(e == '', (src, typed, e))
        lines = [ln for ln in o.split('\n') if ln.strip()]
        out.append(f'{", ".join(typed)} → ' + (' / '.join(f'`{ln}`' for ln in lines) if lines else 'nothing printed'))
    return '; '.join(out)


def out_of(src, stdin=''):
    o, e = run_script(src, stdin)
    ok(e == '', (src, e))
    return o


def flows(keys, intro=''):
    """The flowcharts of the chapter's programs of this section, each as a block."""
    items = F.build()
    t = '## The flowcharts of this section\'s programs\n\n' + intro + (
        'Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is '
        'which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section '
        '10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).\n\n')
    for k in keys:
        it = items[k]
        t += render(it, f'In the book: {it.where}', PROBLEMS.get(k, 'The program as printed in the book.'),
                    ANSWERS.get(k, it.hint or 'See the book for the explanation.'), level='###')
    return t


def more(keys):
    items = F.build()
    t = ''
    for k in keys:
        it = items[k]
        t += render(it, 'Online program', PROBLEMS[k], ANSWERS.get(k, it.hint), level='###')
    return t


PROBLEMS = {
    'squares': 'Print the squares of 1 to 4, then "done".',
    'day': 'At closing time, read the bills one by one until 0 is typed; print the number of bills, the total and the '
           'average bill.',
    'factorial': 'Read n and print n!, the product 1 × 2 × 3 × … × n (0! is 1).',
    'series': 'Read x and n and print the sum of the series 1 + x + x² + … + xⁿ.',
    'extremes': 'Read the number of bills and then the bills; print the largest and the smallest bill of the day.',
    'count': 'Read n and print the numbers 1 to n, one per line.',
    'receipt': 'Read the number of items, then each item\'s price, and print the total.',
    'break': 'Print 1, 2, 3, … but leave the loop at once when the number is 4; then print "after".',
    'continue': 'Print 1 to 5 except 3.',
    'middle': 'Read bills until 0 is typed and print the total, with the test in the middle of the loop.',
    'last': 'Keep asking for a quantity until it is between 1 and 10, asking at least once (the test at the end).',
    'calculator': 'Show the menu 1 Add 2 Sub 3 Mul 4 Div 5 Exit again and again; for 1 to 4 read two numbers and print '
                  'the answer (refusing division by 0); for any other number say it is not on the menu; stop at 5.',
    'twoloops': 'Print every pair i, j for i from 0 to 2 and j from 0 to 1.',
    'pattern1': 'Print a triangle of stars: one star in the first row, two in the second, up to five.',
    'pattern2': 'Print 12345, 1234, 123, 12, 1, one row per line.',
    'pattern3': 'Print A, AB, ABC, ABCD, ABCDE, taking the letters from the string "ABCDE" and leaving its loop with break.',
    'series2': 'Read x and n and print the sums of the two series 1 − x + x² − … (n + 1 terms) and x + x²/2! + … + xⁿ/n!.',
    'fibonacci': 'Read n and print the first n terms of 0, 1, 1, 2, 3, 5, 8, …, where each term is the sum of the two before it.',
    'prime': 'Read a whole number and say whether it is prime, composite or neither (0 and 1).',
    'digits': 'Read a positive whole number; print the sum of its digits, the number reversed, and whether it is a palindrome.',
    'armstrong': 'Read a number and print True if it is an Armstrong number (equal to the sum of its digits, each raised to '
                 'the number of digits).',
    'perfect': 'Read a number and print True if it is a perfect number (equal to the sum of its factors below it).',
}
PROBLEMS.update({k: v[0] + '.' for k, v in F.MORE.items()})
PROBLEMS.update({
    'm-safety': 'A loop whose update was forgotten, stopped by a safety counter after 10 iterations.',
    'm-valid': 'Read marks; while they are below 0 or above 100, say so and ask again.',
    'm-evenodd': 'Read n and print the sum of the even numbers and the sum of the odd numbers from 1 to n.',
    'm-second': 'Read how many numbers (2 or more), then the numbers; print the largest and the second largest.',
    'm-gcd': 'Read two positive whole numbers and print their GCD (by Euclid\'s method, as in Chapter 5) and their LCM.',
    'm-primes': 'Read two numbers and print every prime between them (both included).',
    'm-fizzbuzz': 'For 1 to 15 print "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for multiples of '
                  'both, and the number otherwise.',
    'm-handshakes': 'Each of n people shakes hands once with every other person. Count the handshakes with two loops.',
    'm-buy8': 'The store gives every ninth item free ("buy 8, get 1 free"). Read the number of items and the price of one; '
              'print the free items and the amount to pay.',
    'm-fracsum': 'Read n and print 1/2 + 2/3 + 3/4 + … + n/(n + 1).',
    'm-mult35': 'Read n and print the sum of the numbers from 1 to n that are multiples of 3 or of 5.',
    'm-hailstone': 'Read a whole number. While it is not 1: halve it if it is even, otherwise make it 3 × n + 1; print every '
                   'number and count the steps.',
})
ANSWERS = {
    'squares': '`n` starts at 1; the test `n <= 4` is asked five times and is true four times; each iteration prints '
               '`n * n` and adds 1 to `n`.',
    'day': 'The first bill is read before the loop, so that the first test has something to look at; the last line of the '
           'body reads the next bill. The `if` after the loop stops a division by 0 when the first bill is 0.',
    'factorial': '`fact` is the accumulator of a product, so it starts at 1; `i` counts 1, 2, …, n. For 0 the body runs 0 '
                 'times and `fact` stays 1.',
    'series': 'Each term is the one before it times x: line 7 adds the current term and line 8 makes the next one.',
    'extremes': '`big` and `small` start at the first bill (not at 0), and each later bill replaces one of them only when '
                'it is larger or smaller.',
    'middle': '`while True:` has no test at the top: the arrow back goes to the input box, and the `break` in the middle '
              'is the only way out.',
    'last': 'The body runs at least once and the test comes at its end: Python\'s way of writing a "do … while" loop.',
    'calculator': 'The menu is inside `while True:`, so it comes back after every choice. 5 leaves with `break`; a number '
                  'not on the menu goes back to the menu with `continue`.',
    'pattern3': 'Two loops: the outer one counts the rows, the inner one takes the letters of "ABCDE"; the `break` leaves '
                'only the inner loop, after `r` letters.',
    'prime': 'The `while` tries the divisors 2, 3, … while d × d ≤ n; the `break` leaves at the first divisor found.',
    'digits': '`m % 10` is the last digit and `m // 10` drops it; three accumulators grow at each iteration.',
}


# ================================================================ O3: 10.2 and 10.3
def page_102_103():
    t = head('Online for 10.2 and 10.3: the while loop, counting and adding up', 'sections 10.2 and 10.3',
             'The flowcharts of the programs of both sections; infinite loops and how to stop them; the safety limit; '
             'asking again until an input is possible; even and odd sums; the second largest.')
    t += ('## A loop that never stops, and how to stop it\n\nIf the update is missing or wrong, the test never becomes '
          'false and the program runs for ever (section 10.3). It is not an error: Python does not know you meant it to '
          'stop. To stop it:\n\n| Where the program runs | How to stop it |\n|---|---|\n'
          '| IDLE (the shell window) | Press **Ctrl+C**: Python stops with `KeyboardInterrupt` |\n'
          '| VS Code (the terminal) | Click in the terminal and press **Ctrl+C**, or click the bin icon to close it |\n'
          '| Google Colab or Jupyter | Click the **stop** button (■) beside the cell, or Runtime → Interrupt execution |\n'
          '| A command prompt | **Ctrl+C** |\n\n'
          'While you are testing a new loop, a **safety limit** helps: a second counter that ends the loop after, say, '
          '10 iterations, however wrong the update is. Remove it when the loop is right.\n\n')
    t += more(['m-safety', 'm-valid'])
    t += ('## Two more counting and adding programs\n\n')
    t += more(['m-evenodd', 'm-second'])
    t += flows(['squares', 'day', 'factorial', 'series', 'extremes'])
    write('more-10-2-10-3-while.md', t)


# ================================================================ O4: 10.4
def page_104():
    t = head('Online for 10.4: range() in full', 'section 10.4',
             'Everything about range() for Class XI in one place: the three forms, the defaults, the formula, the negative '
             'step, empty ranges, the notation of the Python documentation, and drills.')
    t += ('## The three forms and their defaults\n\n`range()` can take up to three arguments, `range(start, stop, step)`; '
          'you may give one, two or all three. An argument you leave out is taken as a fixed value (a **default**): the '
          'start as 0 and the step as 1.\n\n| Form | start | stop | step | Example | Values |\n|---|:-:|:-:|:-:|---|---|\n')
    for form, ex in [('range(stop)', 'range(5)'), ('range(start, stop)', 'range(2, 6)'), ('range(start, stop, step)', 'range(1, 10, 2)')]:
        r = eval(ex)
        t += f'| `{form}` | {r.start} | {r.stop} | {r.step} | `{ex}` | {", ".join(map(str, r))} |\n'
    ok(range(5) == range(0, 5) == range(0, 5, 1))
    t += ('\nSo `range(5)`, `range(0, 5)` and `range(0, 5, 1)` are the same range:\n\n'
          + shell(['range(5) == range(0, 5) == range(0, 5, 1)', 'list(range(5))']) + '\n')
    t += ('## The notation of the Python documentation\n\nThe Python documentation, and some books, write the function as '
          '`range([start,] stop[, step])`. Here the **square brackets are not a list**: they mean "this part may be left '
          'out". So start and step are optional and stop is not. You never type these brackets in a program.\n\n')
    t += ('## How the values are made\n\nThe values are start, start + step, start + 2 × step, …, that is **start + step × i** '
          'for i = 0, 1, 2, …, for as long as they have not reached the stop:\n\n'
          '- with a **positive** step the values go up and must stay **below** the stop, so the start must be smaller than the stop;\n'
          '- with a **negative** step the values go down and must stay **above** the stop, so the start must be larger than the stop;\n'
          '- when the start is on the wrong side of the stop (or equal to it), there is no value at all: the range is **empty**.\n\n'
          'This is an **arithmetic progression** (Class XI Mathematics, sequences and series): every value differs from the '
          'one before it by the same amount, the step.\n\n')
    rows = [('range(10)', 'start 0, step 1'), ('range(2, 7)', 'step 1'), ('range(1, 10, 2)', 'odd numbers'),
            ('range(10, 0, -2)', 'down, stays above 0'), ('range(0, -9, -1)', 'down past zero'),
            ('range(-1, -7, -2)', 'negative numbers'), ('range(-2, -12, -2)', ''), ('range(5, 1)', 'empty: start above stop, step +1'),
            ('range(1, 5, -1)', 'empty: start below stop, step −1'), ('range(-6, 5, -2)', 'empty (asked in a recent paper)'),
            ('range(30, 20)', 'empty (asked in a recent paper)'), ('range(-5)', 'empty: from 0 up to −5'), ('range(3, 3)', 'empty: start equals stop')]
    t += '| Range | Values (run) | Note |\n|---|---|---|\n'
    for r, note in rows:
        vals = list(eval(r))
        t += f'| `{r}` | {", ".join(map(str, vals)) if vals else "(none)"} | {note} |\n'
    ok(list(range(-6, 5, -2)) == [] and list(range(30, 20)) == [] and list(range(-1, -7, -2)) == [-1, -3, -5])
    t += ('\n## Three rules Python enforces\n\nAll the arguments must be whole numbers, and the step cannot be 0. Each mistake '
          'below stops the program (run here):\n\n| What was written | What Python says |\n|---|---|\n')
    for src in ['print(list(range(1, 10, 0)))', 'print(list(range(2.5)))', 'print(list(range(1, 10.0)))', 'print(list(range("5")))']:
        t += f'| `{src}` | `{error_of(src)}` |\n'
    t += ('\n## A range is not a list\n\nA range keeps only three numbers, its start, stop and step, and makes each value '
          'when the loop asks for it. So even a range of a billion numbers takes almost no memory, while a list of the same '
          'numbers would need gigabytes:\n\n' + shell(['r = range(1000000000)', 'r', 'len(r)', 'r[999999999]', 'type(r)']) +
          '\n`list(r)` would try to build all billion values at once. Use `list()` only to look at small ranges, as on this page.\n\n')
    t += ('## Drills: write the range\n\n| Values wanted | Answer | Check (run) |\n|---|---|---|\n')
    for want, ans in [('0, 1, 2, …, 9', 'range(10)'), ('1, 2, …, 10', 'range(1, 11)'), ('5, 10, 15, …, 50', 'range(5, 51, 5)'),
                      ('10, 9, …, 1', 'range(10, 0, -1)'), ('100, 90, …, 0', 'range(100, -1, -10)'),
                      ('−10, −8, …, −2', 'range(-10, -1, 2)'), ('the even numbers 2 to 20', 'range(2, 21, 2)'),
                      ('1 to n (for any n)', 'range(1, n + 1)')]:
        if 'n' not in ans:
            vals = list(eval(ans))
            t += f'| {want} | `{ans}` | {", ".join(map(str, vals[:3]))} … {vals[-1]} ({len(vals)} values) |\n'
        else:
            t += f'| {want} | `{ans}` | n + 1 is left out, so n is the last value |\n'
    write('more-10-4-range.md', t)


# ================================================================ O5: 10.5
def page_105():
    t = head('Online for 10.5: the for loop', 'section 10.5',
             'for over a range, a string and a list; what an iterable is; the loop variable after the loop; counting the '
             'iterations; the flowcharts of the section\'s programs.')
    t += ('## Three things a for loop can take its values from\n\nAnything a `for` can take values from, one by one, is '
          'called an **iterable**. In Class XI you meet three: a range, a string (its characters) and a list (its items).\n\n')
    for src in ['for i in range(3):\n    print(i)\n', 'for ch in "SALE":\n    print(ch)\n',
                'for size in ["S", "M", "L"]:\n    print("Size", size)\n', 'for price in [499, 1299.5, 250]:\n    print(price * 2)\n']:
        t += code(src) + '\n' + code(out_of(src), 'text') + '\n'
    t += ('A number is **not** iterable: `for i in 5:` stops with an error. Write `range(5)`:\n\n'
          f'```text\n{error_of(chr(10).join(["for i in 5:", "    print(i)"]))}\n```\n\n')
    t += ('**Exam question:** "Function `range(3)` will yield an iterable sequence like ___ ." The answer is `[0, 1, 2]`: '
          'three values, from 0, leaving 3 out.\n\n')
    ok(list(range(3)) == [0, 1, 2])
    t += ('## The loop variable after the loop\n\nAfter the loop ends, the loop variable keeps the **last value it was '
          'given**. But if the range is empty, the variable is never given a value at all:\n\n')
    src = 'for i in range(5):\n    pass\nprint("i is", i)\n'
    t += code(src) + '\n' + code(out_of(src), 'text') + '\n'
    src2 = 'for j in range(0):\n    pass\nprint(j)\n'
    t += code(src2) + '\n' + f'```text\n{error_of(src2)}\n```\n\n'
    t += ('## Counting the iterations without running the loop\n\nFor `range(start, stop, step)` with a positive step, the '
          'number of values is the number of steps that fit before the stop. `len()` counts them:\n\n'
          + shell(['len(range(10))', 'len(range(3, 18, 4))', 'len(range(20, 30, 2))', 'len(range(10, 0, -3))', 'len(range(5, 1))'])
          + '\n')
    t += flows(['count', 'receipt'])
    write('more-10-5-for.md', t)


# ================================================================ O6: 10.6
PAIRS = [
    ('i = 1\nwhile i <= 5:\n    print(i)\n    i = i + 1\n', 'for i in range(1, 6):\n    print(i)\n'),
    ('n = 10\nwhile n > 0:\n    print(n)\n    n = n - 2\n', 'for n in range(10, 0, -2):\n    print(n)\n'),
    ('x = 20\nwhile x >= 5:\n    print(x)\n    x = x - 5\n', 'for x in range(20, 4, -5):\n    print(x)\n'),
    ('k = 0\nwhile k < 12:\n    print(k * k)\n    k = k + 3\n', 'for k in range(0, 12, 3):\n    print(k * k)\n'),
    ('total = 0\ni = 1\nwhile i <= 100:\n    total = total + i\n    i = i + 1\nprint(total)\n',
     'total = 0\nfor i in range(1, 101):\n    total = total + i\nprint(total)\n'),
    ('c = 65\nwhile c <= 69:\n    print(c, end=" ")\n    c = c + 1\nprint()\n', 'for c in range(65, 70):\n    print(c, end=" ")\nprint()\n'),
    ('i = 3\nwhile i < 16:\n    print(i)\n    i = i + 4\n', 'for i in range(3, 16, 4):\n    print(i)\n'),
    ('f = 1\nn = 1\nwhile n <= 6:\n    f = f * n\n    n = n + 1\nprint(f)\n', 'f = 1\nfor n in range(1, 7):\n    f = f * n\nprint(f)\n'),
    ('y = -3\nwhile y <= 3:\n    print(y, end=" ")\n    y = y + 1\nprint()\n', 'for y in range(-3, 4):\n    print(y, end=" ")\nprint()\n'),
    ('m = 7\nwhile m >= 1:\n    print(m, "x 3 =", m * 3)\n    m = m - 2\n', 'for m in range(7, 0, -2):\n    print(m, "x 3 =", m * 3)\n'),
]


def page_106():
    t = head('Online for 10.6: for or while? Ten rewrite pairs', 'section 10.6',
             'Ten loops written both ways, each run, with the same output; then the loops that cannot be a for.')
    t += ('Papers often ask to rewrite a loop (9 of the 20 recent papers). The rule of section 10.6: the **initial value** of '
          'the `while` is the start of `range()`, its **test** gives the stop, its **update** gives the step. With `<` the '
          'stop is the number in the test; with `<=` it is one more (going up) or one less (going down), because `range()` '
          'leaves the stop out.\n\n')
    for i, (w, f) in enumerate(PAIRS, 1):
        ow, of = out_of(w), out_of(f)
        ok(ow == of, (w, f))
        shown_out = ow.strip().replace('\n', ', ') if ow.count('\n') <= 12 else ow.strip().split('\n')[0] + ' … ' + ow.strip().split('\n')[-1]
        t += f'### Pair {i}\n\n<div class="grid" markdown>\n\n' + code(w) + '\n' + code(f) + f'\n</div>\n\nBoth print: {shown_out}\n\n'
    t += ('## Loops that cannot be a for over a range\n\nWhen the number of iterations is not known when the loop starts, '
          'there is no stop to give `range()`: bills typed until 0, a PIN until it is right, the digits of a number (the '
          'loop ends when the number reaches 0, however many digits it had), the hailstone sequence. These stay `while` '
          'loops. Converting a `for` into a `while` is always possible.\n')
    write('more-10-6-rewrite.md', t)


# ================================================================ O7: 10.7
def page_107():
    t = head('Online for 10.7: break and continue', 'section 10.7',
             'Drills with break and continue, dead code after break, where the test stands, the guess-the-number game, and '
             'the flowcharts of the section\'s programs.')
    t += '## Drills: predict, then check\n\n| Program | Output (run) |\n|---|---|\n'
    for src in ['for i in range(1, 10):\n    if i % 4 == 0:\n        break\n    print(i)\n',
                'for i in range(1, 10):\n    if i % 4 == 0:\n        continue\n    print(i)\n',
                'n = 0\nwhile n < 10:\n    n = n + 1\n    if n % 3 != 0:\n        continue\n    print(n)\n',
                'for ch in "LOOPS":\n    if ch == "P":\n        break\n    print(ch)\n',
                'total = 0\nfor x in [5, -2, 8, -1, 4]:\n    if x < 0:\n        continue\n    total = total + x\nprint(total)\n']:
        o = out_of(src).strip().replace('\n', ', ')
        t += f'| <pre>{src.rstrip().replace(chr(10), "<br>")}</pre> | {o} |\n'
    t += ('\n## Dead code after break\n\nA line written straight after `break` (in the same block) can never run: `break` '
          'has already left the loop. Python does not complain, but the line is useless. Here "found" is never printed:\n\n')
    src = 'for n in [3, 8, 12]:\n    if n > 5:\n        break\n        print("found", n)\nprint("done")\n'
    o = out_of(src)
    ok('found' not in o)
    t += code(src) + '\n' + code(o, 'text') + '\nThe cure: put the line **before** the `break`.\n\n'
    t += ('## Where the test stands\n\n| Where | How it is written | Runs at least once? | Example |\n|---|---|:-:|---|\n'
          '| At the top (pre-test) | `while test:` | No | day.py |\n'
          '| In the middle | `while True:` … `if test: break` … | The part before the test, yes | the middle-test program |\n'
          '| At the end (post-test) | `while True:` … `if test: break` as the last line | Yes | the test-last program |\n\n'
          'C, C++, Java and JavaScript have a `do … while` loop for the last kind; Python has none and writes it with '
          '`while True:` and `break` (see the [Compare page](compare-loops-in-c-java-javascript.md)).\n\n')
    t += ('## The guess-the-number game (uses `random`, Chapter 16)\n\nThe computer picks a whole number from 1 to 50 and '
          'the player has five guesses, with a hint after each. It needs the `random` module, which Chapter 16 teaches; '
          'here it is run with a fixed **seed** so that the same number is picked every time and the run can be printed.\n\n')
    src = ('import random\nrandom.seed(10)\nsecret = random.randint(1, 50)\ntries = 0\nwhile tries < 5:\n'
           '    guess = int(input("Guess (1-50): "))\n    tries = tries + 1\n    if guess == secret:\n        print("Right, in", tries, "tries")\n'
           '        break\n    if guess < secret:\n        print("Too low")\n    else:\n        print("Too high")\nif guess != secret:\n'
           '    print("The number was", secret)\n')
    b, o = program(src, ['25', '40', '37'])
    ok('Right, in 3 tries' in o, o)
    t += b + '\n'
    t += flows(['break', 'continue', 'middle', 'last', 'calculator'])
    write('more-10-7-break-continue.md', t)


# ================================================================ O8: 10.8
PATTERNS = [
    ('Right triangle of stars', 'n = 5\nfor r in range(1, n + 1):\n    print("*" * r)\n', 'row r has r stars'),
    ('Upside-down triangle', 'n = 5\nfor r in range(n, 0, -1):\n    print("*" * r)\n', 'row r has n − r + 1 stars'),
    ('Numbers 1 to r', 'n = 5\nfor r in range(1, n + 1):\n    for c in range(1, r + 1):\n        print(c, end=" ")\n    print()\n', 'row r: 1 to r'),
    ('The row number r times', 'n = 5\nfor r in range(1, n + 1):\n    for c in range(r):\n        print(r, end=" ")\n    print()\n', 'row r: r, r times'),
    ('Counting on (Floyd\'s triangle)', 'n = 4\nk = 1\nfor r in range(1, n + 1):\n    for c in range(r):\n        print(k, end=" ")\n        k = k + 1\n    print()\n', 'k never restarts'),
    ('Letters A, AB, ABC', 'n = 5\nfor r in range(1, n + 1):\n    for c in range(r):\n        print(chr(65 + c), end="")\n    print()\n', 'chr(65) is "A" (Chapter 12)'),
    ('A pyramid (spaces first)', 'n = 4\nfor r in range(1, n + 1):\n    print(" " * (n - r) + "*" * (2 * r - 1))\n', 'n − r spaces, 2r − 1 stars'),
    ('NCERT: 1 / 2 1 2 / 3 2 1 2 3', 'n = 4\nfor r in range(1, n + 1):\n    print("  " * (n - r), end="")\n    for c in range(r, 0, -1):\n'
     '        print(c, end=" ")\n    for c in range(2, r + 1):\n        print(c, end=" ")\n    print()\n', 'down from r to 1, then up from 2 to r'),
    ('NCERT: a hollow diamond', 'n = 3\nfor r in range(1, n + 1):\n    if r == 1:\n        print(" " * (n - 1) + "*")\n    else:\n'
     '        print(" " * (n - r) + "*" + " " * (2 * r - 3) + "*")\nfor r in range(n - 1, 0, -1):\n    if r == 1:\n        print(" " * (n - 1) + "*")\n'
     '    else:\n        print(" " * (n - r) + "*" + " " * (2 * r - 3) + "*")\n', 'two stars per row, except the tips'),
]


def page_108():
    t = head('Online for 10.8: nested loops, patterns, sep and end', 'section 10.8',
             'Every pattern the papers ask, each with its row and column rule; NCERT\'s two exercise patterns; the print() '
             'playground for sep and end; the flowcharts of the section\'s programs.')
    t += ('## How to plan any pattern\n\n1. Count the **rows**: that is the outer loop.\n2. For row `r`, write down what it '
          'holds: how many spaces, how many symbols, which numbers. Find the rule in terms of `r`.\n3. The inner loop (or a '
          'string repeated with `*`) prints one row; `print()` ends the row.\n\n'
          '`"*" * 3` is `"***"`: a string repeated (section 8.2) prints a row without an inner loop.\n\n')
    for name, src, rule in PATTERNS:
        o = out_of(src)
        t += f'### {name}\n\n*Rule:* {rule}.\n\n<div class="grid" markdown>\n\n' + code(src) + '\n' + code(o, 'text') + '\n</div>\n\n'
    t += ('## The print() playground: sep and end\n\n`print()` puts `sep` between the values (a space unless you say '
          'otherwise) and `end` after the last one (a new line unless you say otherwise). Both are **keyword arguments**: '
          'they are given by name, after the values. Chapter 7\'s page [print() before Chapter 10](../007-ch07-data-types-input-output/before-chapter-10-sep-and-end.md) '
          'shows them for school tests that come before this chapter.\n\n| Program | Output (run; · is a space, ⏎ a new line) |\n|---|---|\n')
    for src in ['print(1, 2, 3)', 'print(1, 2, 3, sep="")', 'print(1, 2, 3, sep="-")', 'print(1, 2, 3, sep=", ")',
                'print("A", end="")\nprint("B")', 'print("A", end=" ")\nprint("B")', 'print(1, 2, 3, sep="+", end="=6")',
                'print("x", "y", sep="\\n")', 'print()\nprint("after an empty line")']:
        o = out_of(src)
        t += f'| `{src.replace(chr(10), "` then `")}` | `{o.replace(" ", "·").replace(chr(10), "⏎")}` |\n'
    t += ('\n**Common mistake:** writing `end` before the values (`print(end="", "A")`) or without its name: '
          f'`{error_of("print(end=" + chr(34) + chr(34) + ", " + chr(34) + "A" + chr(34) + ")")}`.\n\n')
    t += flows(['twoloops', 'pattern1', 'pattern2', 'pattern3'])
    write('more-10-8-patterns.md', t)


# ================================================================ O9: 10.9
def page_109():
    t = head('Online for 10.9: more programs, each with its flowchart', 'section 10.9',
             'The programs of the practical list, the primes between two numbers, FizzBuzz, handshakes, the store\'s offer, '
             'more series, and a challenge; then the flowcharts of the section\'s own programs.')
    t += ('## More programs\n\nEach is drawn box by box with the path of one input in orange. GCD and LCM come from Chapter '
          '5\'s Euclid (section 5.5), now in Python.\n\n')
    t += more(['m-gcd', 'm-primes', 'm-fizzbuzz', 'm-handshakes', 'm-buy8', 'm-fracsum', 'm-mult35', 'm-hailstone'])
    src = ('for n in range(1, 1000):\n    k = len(str(n))\n    total = 0\n    m = n\n    while m > 0:\n'
           '        total = total + (m % 10) ** k\n        m = m // 10\n    if total == n:\n        print(n, end=" ")\nprint()\n')
    o = out_of(src)
    ok(o.split() == ['1', '2', '3', '4', '5', '6', '7', '8', '9', '153', '370', '371', '407'])
    t += ('### All the Armstrong numbers below 1000\n\narmstrong.py tests one number; put it inside a `for` loop to test '
          'them all. Every one-digit number is an Armstrong number (n¹ = n).\n\n' + code(src) + '\n' + code(o, 'text') + '\n')
    t += flows(['series2', 'fibonacci', 'prime', 'digits', 'armstrong', 'perfect'])
    write('more-10-9-programs.md', t)


# ================================================================ O12: else on a loop
def page_else():
    t = head('Beyond the syllabus: else on a loop', 'Beyond syllabus, sections 10.7 and 10.9',
             'A loop can have an else part. It runs when the loop ends normally, and not when it is left by break. Not in '
             'the syllabus and not asked in the papers, but some books teach it.')
    t += ('## What it does\n\n`for` and `while` may end with an `else:` block. It runs **once, after the loop**, if the loop '
          'ended because its values ran out (`for`) or its test became false (`while`). If `break` ended the loop, the '
          '`else` is skipped. So the `else` means "no `break` happened".\n\n')
    src = 'for n in [3, 8, 12]:\n    if n > 10:\n        print("found", n)\n        break\nelse:\n    print("nothing above 10")\n'
    t += code(src) + '\n' + code(out_of(src), 'text') + '\n'
    src2 = src.replace('[3, 8, 12]', '[3, 8, 9]')
    t += 'With `[3, 8, 9]` no `break` happens, so the `else` runs:\n\n' + code(out_of(src2), 'text') + '\n'
    t += ('## The search with it: prime or not\n\nThe `else` of the inner loop replaces a flag such as `prime = True` in '
          'prime.py:\n\n')
    src3 = ('n = int(input("Number (2 or more): "))\nd = 2\nwhile d * d <= n:\n    if n % d == 0:\n        print(n, "is composite")\n'
            '        break\n    d = d + 1\nelse:\n    print(n, "is prime")\n')
    t += code(src3) + '\n*Runs:* ' + runs(src3, [['91'], ['97'], ['2'], ['4']]) + '.\n\n'
    t += ('**A trap of the `else`:** for 1 the loop runs 0 times, no `break` happens, and the `else` says "1 is prime", '
          'which is wrong: 1 is neither. That is why the program asks for 2 or more. ' + runs(src3, [['1']]) + '.\n\n')
    t += ('## Questions that books ask about it\n\n| Question | Answer (each run) |\n|---|---|\n')
    q = [('When does the `else` of a loop run?', 'When the loop ends without `break`.'),
         ('Does it run when the loop runs 0 times?', 'Yes: ' + out_of('for i in range(0):\n    print(i)\nelse:\n    print("else ran")\n').strip()),
         ('Does it run when `break` ends the loop?', 'No: ' + (out_of('for i in range(3):\n    break\nelse:\n    print("else ran")\nprint("after")\n').strip())),
         ('`while (6 + 2 > 8): print("Gotcha!")` with `else: print("Going out!")`: the output?',
          out_of('while (6 + 2 > 8):\n    print("Gotcha!")\nelse:\n    print("Going out!")\n').strip() + ' (the test is false at once)'),
         ('Can `else` follow `if`, `for` and `while`?', 'Yes, all three; but `elif` follows only `if`.')]
    for a, b in q:
        t += f'| {a} | {b} |\n'
    t += ('\n**Advice:** many programmers find the loop `else` confusing (it does not mean "if the loop did not run"). A flag '
          'variable, as in prime.py, says the same thing more plainly; in exams write the flag version unless the '
          'question asks for `else`.\n')
    write('beyond-loop-else.md', t)


# ================================================================ O-H: loop faults
def page_faults():
    t = head('Practice: the commonest loop faults', 'Practice, sections 10.2–10.8',
             'Six faults that make a loop run for ever, never, once too often or once too few; each with a program, what '
             'happens (run) and the cure.')
    rows = [
        ('Never stops: the update is missing', 'i = 1\nwhile i <= 3:\n    print(i)\n', 'Add `i = i + 1` inside the body.',
         'i = 1\nwhile i <= 3:\n    print(i)\n    i = i + 1\n'),
        ('Never stops: the update goes the wrong way', 'i = 5\nwhile i > 0:\n    print(i)\n    i = i + 1\n', 'Count down: `i = i - 1`.',
         'i = 5\nwhile i > 0:\n    print(i)\n    i = i - 1\n'),
        ('Never stops: the update is outside the body', 'i = 1\nwhile i <= 3:\n    print(i)\ni = i + 1\n', 'Indent the update into the body.',
         'i = 1\nwhile i <= 3:\n    print(i)\n    i = i + 1\n'),
        ('Never runs: the test is false at the start', 'i = 10\nwhile i < 5:\n    print(i)\n    i = i + 1\n',
         'Check the first value against the test.', 'i = 1\nwhile i < 5:\n    print(i)\n    i = i + 1\n'),
        ('One too few: the stop is left out', 'for i in range(1, 5):\n    print(i)\n', 'For 1 to 5 write `range(1, 6)`.',
         'for i in range(1, 6):\n    print(i)\n'),
        ('One too many: `<=` where `<` was meant (three values 0, 1, 2 wanted)', 'i = 0\nwhile i <= 3:\n    print(i)\n    i = i + 1\n',
         'Three values from 0: the test is `i < 3`.', 'i = 0\nwhile i < 3:\n    print(i)\n    i = i + 1\n'),
    ]
    t += '| Fault | What happens | The cure |\n|---|---|---|\n'
    detail = ''
    for name, src, cure, fixed in rows:
        if 'Never stops' in name:
            guarded = 'steps = 0\n' + src.replace('while ', 'while steps < 6 and ', 1).replace('    print(i)\n', '    print(i)\n    steps = steps + 1\n', 1)
            o = out_of(guarded)
            what = f'Runs for ever; the first lines: {", ".join(o.split()[:6])} …'
        else:
            o = out_of(src)
            what = 'Prints ' + (', '.join(o.split()) if o.strip() else 'nothing')
        t += f'| {name} | {what} | {cure} |\n'
        detail += f'### {name}\n\n' + code(src) + '\n'
        if fixed:
            detail += 'Corrected:\n\n' + code(fixed) + '\n' + code(out_of(fixed), 'text') + '\n'
    t += ('\n"Runs for ever" was checked here with a hidden safety counter that stops it after six iterations (the '
          'program as written would never stop; see [the safety limit](more-10-2-10-3-while.md)).\n\n'
          '**Test every loop with three inputs:** one for which it runs 0 times, one for which it runs once, and a normal '
          'one. Most loop faults show up in the first two.\n\n## The programs\n\n' + detail)
    write('practice-loop-faults.md', t)


# ================================================================ O-H: NCERT exercises
def page_ncert():
    t = head("Practice: NCERT's loop exercises, answered", 'Practice, for teachers and students',
             'The loop questions at the end of NCERT Class XI chapter 6 ("Flow of Control"), in our own words, each answered '
             'and every answer run in Python. The numbers are NCERT\'s.')
    t += ('## Questions\n\n**2. What is `range()` for? Give one example.** It gives the whole numbers a `for` loop takes, '
          'from a start, by a step, up to but not including a stop: `for i in range(1, 6):` takes 1 to 5 (section 10.4).\n\n'
          '**3. Show the difference between `break` and `continue` with examples.** `break` leaves the whole loop; `continue` '
          'ends only the current iteration (section 10.7):\n\n')
    a = 'for i in range(1, 6):\n    if i == 3:\n        break\n    print(i)\n'
    b = a.replace('break', 'continue')
    t += '<div class="grid" markdown>\n\n' + code(a) + '\n' + code(b) + '\n</div>\n\n'
    t += f'The first prints {", ".join(out_of(a).split())}; the second {", ".join(out_of(b).split())}.\n\n'
    t += ('**4. What is an infinite loop? Give one example.** A loop whose test never becomes false, so it never stops by '
          'itself: `while True: print("again")`, or a `while` whose update is missing (section 10.3).\n\n'
          '## 5. The output of six program segments (each run)\n\n')
    segs = [('(i)', 'a = 110\nwhile a > 100:\n    print(a)\n    a -= 2\n'), ('(ii)', 'for i in range(20, 30, 2):\n    print(i)\n'),
            ('(iii)', "country = 'INDIA'\nfor i in country:\n    print(i)\n"),
            ('(iv)', 'i = 0; sum = 0\nwhile i < 9:\n    if i % 4 == 0:\n        sum = sum + i\n    i = i + 2\nprint(sum)\n'),
            ('(v)', 'for x in range(1, 4):\n    for y in range(2, 5):\n        if x * y > 10:\n            break\n        print(x * y)\n'),
            ('(vi)', "var = 7\nwhile var > 0:\n    print('Current variable value: ', var)\n    var = var - 1\n    if var == 3:\n"
                     "        break\n    else:\n        if var == 6:\n            var = var - 1\n            continue\n    print(\"Good bye!\")\n")]
    for lab, src in segs:
        o = out_of(src)
        t += f'**{lab}**\n\n<div class="grid" markdown>\n\n' + code(src) + '\n' + code(o, 'text') + '\n</div>\n\n'
    t += ('In (iv), `sum` is used as a variable name; it works, but it hides Python\'s built-in function `sum()`: better a '
          'name such as `total`. In (vi), trace the value of `var` carefully: the `continue` after 6 skips "Good bye!".\n\n'
          '## Programming exercises (the loop ones)\n\n')
    progs = [
        ('2. Print the multiplication table of a number typed by the user.', 'n = int(input("Number: "))\nfor i in range(1, 11):\n    print(n, "x", i, "=", n * i)\n', ['6']),
        ('3. Print the smallest and the largest of five numbers typed by the user.',
         'big = small = float(input("Number: "))\nfor i in range(4):\n    x = float(input("Number: "))\n    if x > big:\n        big = x\n'
         '    if x < small:\n        small = x\nprint("Smallest:", small, "Largest:", big)\n', ['7', '-2', '15', '3', '8']),
        ('5. Print the sequence −5, 10, −15, 20, −25, … up to n terms (n typed by the user).',
         'n = int(input("Terms: "))\nsign = -1\nfor i in range(1, n + 1):\n    print(sign * 5 * i, end=" ")\n    sign = -sign\nprint()\n', ['6']),
        ('6. Print the sum 1 + 1/8 + 1/27 + … + 1/n³ (n typed by the user).',
         'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + 1 / i ** 3\nprint("Sum:", total)\n', ['4']),
        ('7. Print the sum of the digits of a whole number typed by the user.',
         'n = int(input("Number: "))\ntotal = 0\nwhile n > 0:\n    total = total + n % 10\n    n = n // 10\nprint("Sum of digits:", total)\n', ['4721']),
        ('8. Check whether a number typed by the user is a palindrome.',
         'n = int(input("Number: "))\nrev = 0\nm = n\nwhile m > 0:\n    rev = rev * 10 + m % 10\n    m = m // 10\nif rev == n:\n'
         '    print(n, "is a palindrome")\nelse:\n    print(n, "is not a palindrome")\n', ['12321']),
    ]
    for q, src, typed in progs:
        bl, o = program(src, typed)
        t += f'**{q}**\n\n' + bl + '\n'
    ok(out_of('n=6\nsign=-1\nfor i in range(1,n+1):\n    print(sign*5*i, end=" ")\n    sign=-sign\n').split() == ['-5', '10', '-15', '20', '-25', '30'])
    t += ('**9. The four patterns.** Two are NCERT\'s own shapes (the number pyramid 1 / 2 1 2 / 3 2 1 2 3 and the hollow '
          'diamond): both are worked, with their row rules, on [the patterns page](more-10-8-patterns.md); the star and '
          'number triangles are there too.\n\n'
          'Exercises 1, 4 and 10 of the same list (driving licence, leap year, grades) use `if`, not loops: they are on '
          "Chapter 9's pages.\n")
    write('practice-ncert-exercises.md', t)


# ================================================================ O1 index, O19 practise and revise
PAGES = [
    ('revise-chapter-map.md', 'The whole chapter map', 'Revise', 'the whole chapter'),
    ('more-10-2-10-3-while.md', 'Online for 10.2 and 10.3: flowcharts, infinite loops, the safety limit, even and odd sums, the second largest', 'More', '10.2, 10.3'),
    ('more-10-4-range.md', 'Online for 10.4: range() in full', 'More', '10.4'),
    ('more-10-5-for.md', 'Online for 10.5: for over a range, a string, a list; iterables', 'More', '10.5'),
    ('more-10-6-rewrite.md', 'Online for 10.6: ten rewrite pairs, run both ways', 'More', '10.6'),
    ('more-10-7-break-continue.md', 'Online for 10.7: drills, dead code, where the test stands, guess the number', 'More', '10.7'),
    ('more-10-8-patterns.md', 'Online for 10.8: every pattern, the print() playground', 'More', '10.8'),
    ('more-10-9-programs.md', 'Online for 10.9: more programs, each with its flowchart', 'More', '10.9'),
    ('see-it-watch-the-loop.md', 'Watch the loop', 'See it', '10.2–10.9'),
    ('beyond-loop-else.md', 'else on a loop', 'Beyond syllabus', '10.7, 10.9'),
    ('compare-loops-in-c-java-javascript.md', 'Loops in Python, C, Java and JavaScript', 'Compare', '10.2–10.7'),
    ('practice-question-flowcharts.md', 'The flowcharts of the questions', 'Practice', 'questions'),
    ('practice-loop-faults.md', 'The commonest loop faults', 'Practice', '10.2–10.8'),
    ('practice-ncert-exercises.md', "NCERT's loop exercises, answered", 'Practice', 'for teachers'),
    ('practice-colab-notebook.md', 'Loops notebook ("predict the number of iterations")', 'Practice', 'the whole chapter'),
    ('questions/index.md', 'About 300 questions with answers, by type', 'Practice', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'Practice', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'Practice', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 10 cheat sheet (printable A4)', 'Revise', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'Revise', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'Revise', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'Practice', 'end of the chapter'),
]
NCERT = [('6.4 Repetition', '10.1, 10.2'), ('6.4.1 The for loop and (B) the range() function', '10.4, 10.5'),
         ('6.4.2 The while loop', '10.2, 10.3'), ('6.5 break and continue', '10.7'), ('6.6 Nested loops', '10.8'),
         ('Programs 6-14, 6-18, 6-19 (prime, primes, factorial)', '10.3, 10.9')]
BUILT_LATER = {'revise-chapter-map.md', 'compare-loops-in-c-java-javascript.md', 'practice-colab-notebook.md',
               'questions/index.md', 'homework-sheets.md', 'homework-answer-key.md', 'revise-cheat-sheet.md',
               'flashcards.md', 'glossary.md', 'practise-and-revise.md'}


def index():
    t = ('# Chapter 10: Loops\n\nThe online pages of Chapter 10 of *Computer Science with Python, CBSE Class XI*. Each page '
         'is marked with what it is for: **More** (the section page that a QR code in the book opens), **See it**, **Beyond '
         'syllabus**, **Compare**, **Practice** and **Revise**.\n\n| Online page | Label | In the book |\n|---|---|---|\n')
    for f, title, label, sec in PAGES:
        ok((D / f).exists() or f in BUILT_LATER, f)
        t += f'| [{title}]({f}) | {label} | {sec} |\n'
    t += ('\nSection 10.1 (why loops) has no page of its own: its ideas are on the [whole chapter map](revise-chapter-map.md).\n\n'
          "## For teachers: this chapter in NCERT's order\n\n| NCERT Class XI, chapter 6 | This book |\n|---|---|\n"
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT)
          + '\nNCERT teaches the `for` loop first; this book teaches `while` first, because its four parts (initialise, test, '
          'body, update) are all visible, and then shows that `for` over a range does the same four jobs (10.5, 10.6).\n')
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 10', 'the end of the chapter', 'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'About 300 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, how many times, rewrite using, predict the output, find the error, write the program'),
                ('practice-question-flowcharts.md', 'The flowcharts of the questions', 'Every printed question with a program or a loop: flowchart, program matched to the boxes, answer'),
                ('see-it-watch-the-loop.md', 'Watch the loop', 'Choose a program, type the inputs, watch the trace table grow one iteration at a time'),
                ('practice-loop-faults.md', 'The commonest loop faults', 'Never stops, never runs, one too many, one too few'),
                ('practice-ncert-exercises.md', "NCERT's loop exercises, answered", 'Every answer run in Python'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page, every example run in Python'),
                ('practice-colab-notebook.md', 'Loops notebook', 'Predict the number of iterations, then run; self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


if __name__ == '__main__':
    page_102_103()
    page_104()
    page_105()
    page_106()
    page_107()
    page_108()
    page_109()
    page_else()
    page_faults()
    page_ncert()
    index()
    # the full-colour pictures (3 Dec): put back on the regenerated pages
    import ch09_ch10_pictures_place
    ch09_ch10_pictures_place.main()
    print(f'{checks[0]} checks (Python {PYV})')
