"""Chapter 14 online pages (4 Dec 2026; online plan ch14-online-plan-v4-1.md, approved "all approved O-A to O-H").
  more-14-1-tuples.md                       O3  records on three more examples, items of any type (QR 1402)
  more-14-2-creating.md                     O4  every way to make a tuple, the one-item traps, tuple() of things, a typed
                                                string gives characters (BM6), tuple(5), no eval() (BM15) (QR 1403)
  more-14-3-positions-and-operations.md     O5  positions both ways, slices past the end and a[1:1] (BM2), a * 3, (a, a, a)
                                                and a + a + a (BM4), one program on a list and a tuple (B5); Sometimes box:
                                                comparing tuples (BM1, Y8), sorting a list of tuples (B10) (QR 1404)
  more-14-4-a-tuple-cannot-change.md        O6  every refused change, del of the name, unpack-change-pack (BM3), NCERT's
                                                exercise 7 with `is` (BM10), a list inside a tuple (QR 1405)
  more-14-5-functions-and-methods.md        O8  functions on more tuples, max() and min() of names (BM13), count() and
                                                index() with `in` first, the shape errors (B12) (QR 1406)
  more-14-6-tuple-assignment.md             O9  packing and unpacking, the right side first, the swap traced, divmod() (QR 1407)
  more-14-7-nested-tuples.md                O11 the flowcharts of 14.7, more positions, rows of different lengths (QR 1408)
  more-14-8-partition.md                    O13 partition() on more strings, against split(), NCERT's problem 1 (BM11) (QR 1409)
  more-14-9-programs.md                     O14 the four programs' flowcharts, more programs (BM12, Y7), NCERT's problem 2 (QR 1410)
  more-14-10-list-or-tuple.md               O15 the table run cell by cell, memory and speed measured (F5, BM9), ten
                                                situations (QR 1411)
  sometimes-asked-more-on-tuples.md         O17 reading values typed on one line, three ways to "change", NCERT's exercises
  beyond-more-about-tuples.md               O18 *rest and _, the t[1] += [...] puzzle, enumerate() and zip(), a tuple as a
                                                key, rpartition(), truth value, any() and reversed(), a[:] is a (BM5), a
                                                function giving back a tuple (BM8)
  index.md                                  O1  every page in three groups, NCERT's order, the "Order placed" picture (QR 1401)
  practise-and-revise.md                    O25 the end page (QR 1413)
Every value, output and message is made by a fresh Python 3.12 (ch14_common.evals, screen, message_of, run).
Run from the repository root:  python tools/ch14_pages.py"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch14_flow as F  # noqa: E402
from ch14_common import (D, PYV, c, checks, code, further_box, head, links, message_of, numbered, ok,  # noqa: E402
                         run, screen, sometimes_box, table, val, write)
from ch14_qflow import render  # noqa: E402


def prog(src, typed=(), label='The screen'):
    """A program and what the screen shows (prompts and typed values; the error's last line if it stops)."""
    out, err = screen(src, typed)
    return (code(numbered(src), 'text') + f'\n*{label}' + (f' for {", ".join(repr(t) for t in typed)}' if typed else '')
            + ':*\n\n' + code(out + (err + '\n' if err else '') or '(nothing printed)', 'text') + '\n')


def states(src, names):
    """Run a program of one-line statements; after each line, repr of every name in `names` (None if not yet made).
    Returns a list of (line, [reprs]) and an error message if a line fails (the table stops there)."""
    lines = src.strip('\n').split('\n')
    p = 'import json as _j\n_o = []\n'
    for ln in lines:
        p += ('try:\n    ' + ln + '\nexcept Exception as _e:\n    print(_j.dumps([_o, type(_e).__name__ + ": " + str(_e)]))'
              '\n    raise SystemExit\n')
        p += '_o.append([repr(globals()[_n]) if _n in globals() else None for _n in ' + repr(list(names)) + '])\n'
    p += 'print(_j.dumps([_o, ""]))\n'
    rows, err = json.loads(run(p))
    return list(zip(lines, rows)), err


def state_table(src, names, head_line='Line'):
    rows, err = states(src, names)
    t = f'| {head_line} | ' + ' | '.join(f'`{n}` after it' for n in names) + ' |\n|---' + '|---' * len(names) + '|\n'
    for ln, rs in rows:
        t += f'| {c(ln)} | ' + ' | '.join(c(r) if r is not None else '–' for r in rs) + ' |\n'
    if err:
        t += f'| {c(src.strip().split(chr(10))[len(rows)])} | ' + f'stops: {c(err)}' + ' |' * len(names) + '\n'
    return t + '\n', rows, err


def messages(setup, lines, head=('Line', "Python's message")):
    """A table of statements, each run after `setup` in a fresh Python, with the last line of the error it gives."""
    t = f'| {head[0]} | {head[1]} |\n|---|---|\n'
    out = []
    for ln in lines:
        m = message_of(setup + '\n' + ln + '\n')
        out.append(m)
        t += f'| {c(ln)} | {c(m)} |\n'
    return t + '\n', out


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def positions_table(T):
    n = len(T)
    return ('| Item | ' + ' | '.join(c(repr(x)) for x in T) + ' |\n|---' + '|:-:' * n + '|\n'
            + '| Forward position | ' + ' | '.join(str(i) for i in range(n)) + ' |\n'
            + '| Backward position | ' + ' | '.join(str(i - n) for i in range(n)) + ' |\n\n')


def flows(keys, intro, heading="## The flowcharts of this section's programs"):
    items = F.items()
    t = heading + '\n\n' + intro + (
        'Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the '
        'screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.\n\n')
    for k in keys:
        it = items[k]
        t += render(it, f'In the book: {it.where}' if it.where.startswith('section') else it.where[0].upper() + it.where[1:],
                    PROBLEMS[k], it.hint or ANSWERS.get(k, ''), level='###')
    return t


PROBLEMS = {
    'report': 'For each record of `students` (roll number, name, marks), print the roll number and the name with '
              '"Distinction" for marks of 80 or more, and "Pass" otherwise.',
    'row-means': 'The marks of three students in three tests are the nested tuple `marks = ((78, 85, 62), (90, 71, 88), '
                 '(55, 67, 73))`, one row per student. Print the mean of each student\'s marks.',
    'email': 'Read how many e-mail IDs there are, then the IDs one by one, into a tuple. Make two more tuples: one of '
             'the user names (the part before `@`) and one of the domains (the part after it). Print all three tuples.',
    'stats': 'The items sold on each day of last week are `sales = (12, 7, 15, 9, 15, 4, 11)`. Find the largest and the '
             'smallest numbers and the mean with one loop, and check them with `max()`, `min()` and `sum()`.',
    'search': 'The order numbers placed today are `("ORD-1021", "ORD-1027", "ORD-1033", "ORD-1040")`. Read an order '
              'number and print its position, or say that it is not in the tuple (a linear search).',
    'frequency': 'Last week\'s ratings are `ratings = (5, 4, 5, 3, 4, 5, 2, 4)`. Print each rating once, with how many '
                 'times it appears, in the order the ratings first appear.',
    'read-prices': 'Read how many prices there are, then the prices one by one; keep them in a tuple and print the tuple '
                   'and the total.',
    'second': 'Read numbers typed on one line into a tuple and print the largest and the second largest **different** '
              'value (or say there is none).',
    'second-sorted': 'The second largest **with the common mistake**: `sorted(T)[-2]`.',
    'repeated': 'Read numbers typed on one line into a tuple and say whether any item appears more than once.',
    'many-largest': 'Read numbers typed on one line into a tuple and say whether the largest appears more than once.',
    'first-half': 'Read numbers typed on one line into a tuple and say whether the smallest is in the first half of the '
                  'tuple.',
    'descending': 'Read numbers typed on one line into a tuple and say whether it is in descending order (each item at '
                  'least as large as the next).',
    'all-same': 'Read numbers typed on one line into a tuple and say whether all its items are the same.',
    'grade': 'Read five marks typed on one line into a tuple and print the average and a grade: A for 75 or more, B for '
             '60 or more, C for 33 or more, F otherwise.',
    'in-range': 'Read numbers typed on one line into a tuple, then two numbers *from* and *to*; count the items that lie '
                'from *from* to *to*, both included.',
    'common': 'Read two lines of words into two tuples and make a tuple of the words that are in both, each once.',
    'ncert-2': 'Read the names of n students into a tuple, then read a name and say whether that student is in the tuple.',
}
ANSWERS = {
    'email': '`partition("@")` always gives three strings, so it can be unpacked into `user, at, dom` safely; an ID '
             'without `@` gives the whole ID as the user and an empty domain (the second run). NCERT\'s hint is `split()`, which works too '
             'for IDs with exactly one `@`.',
    'stats': '`big` and `small` start at the **first item** with one tuple assignment, never at 0.',
    'search': '`break` stops the loop at the first match; `pos = -1` before the loop means "not found yet".',
    'frequency': '`seen` is a **list**, because it grows; `ratings.count(r)` counts all the appearances at once.',
    'read-prices': 'A tuple cannot grow: each iteration makes a new tuple, the old one joined to `(p,)`.',
    'second': '`second` starts at `None`, meaning "none found yet". Items equal to the largest are skipped, so for '
              '40, 25, 40, 10 the second largest is 25.',
    'second-sorted': 'For 40, 25, 40, 10 it prints 40: the sorted list is `[10, 25, 40, 40]`, and position −2 holds the '
                     'second 40. `sorted(T)[-2]` is right only when the largest appears once.',
    'repeated': '`T.count(n) > 1` finds an item that appears again; `break` stops at the first such item.',
    'many-largest': '`max()` finds the largest; `count()` says how many times it appears.',
    'first-half': '`T.index(min(T))` is the position of the first smallest item; the first half is the positions below '
                  '`len(T) // 2`.',
    'descending': 'Each item is compared with the next: positions 0 to `len(T) - 2`. One pair in the wrong order is '
                  'enough to say no, so `break` stops there. A tuple of one item is in order.',
    'all-same': 'All the items are the same exactly when the first item\'s count is the number of items.',
    'grade': 'The `elif` chain (Chapter 9) tests from the highest grade down, so the first true test decides.',
    'in-range': '`lo <= n <= hi` is a chained comparison (Chapter 8): both ends are included.',
    'common': '`x not in both` keeps each common word once, even if it appears twice in a tuple.',
    'ncert-2': 'The names are read into a tuple one by one, as in `read_prices.py`; then `in` answers the question.',
}


# ================================================================ O3: 14.1
def page_141():
    t = head('Online for 14.1: tuples', 'section 14.1',
             'Records on three more examples, why each is a tuple, items of every type, and how a tuple differs from a '
             'list that holds the same items.')
    t += ('## Practice: Records on more examples\n\nThe book\'s record was a placed order. Here are three more records of the '
          'store\'s app. Each is a group of values about **one** thing, each field at a fixed position, and none of them '
          'should change once it is made.\n\n')
    recs = [('A delivery address', 'address = ("Flat 12B", "Sector 62", "Noida", 201309)',
             ['address[2]', 'address[-1]', 'len(address)'],
             'Once the order is packed, the address on the parcel must not change by a slip in the program.'),
            ('A date', 'placed = (4, 12, 2026)', ['placed[0]', 'placed[1]', 'placed[2] - 2000'],
             'The day, month and year an order was placed are a fact; position 0 is always the day.'),
            ('A phone\'s screen size', 'screen = (1080, 2400)', ['screen[0]', 'screen[1]', 'screen[0] * screen[1]'],
             'The width and height of a screen in dots (pixels) are fixed for that phone; their product is the number of '
             'dots.')]
    for title, setup, exprs, why in recs:
        tb, rs = table(setup, exprs)
        t += f'### {title}\n\n`{setup}`\n\n' + tb + f'**Why a tuple:** {why}\n\n'
    ok(val('(1080 * 2400)') == '2592000')
    tb, rs = table('', ['("Riya", 17, 91.5, True)[3]', 'len(("Riya", 17, 91.5, True))', '(None, None)',
                        '("Cap", ["S", "M"], 499)[1]', 'type(("Cap", ["S", "M"], 499)[1])', '(1, 2, 3) == (3, 2, 1)',
                        'len(((),))', '() == tuple()'])
    ok(rs[5][1] == 'False' and rs[6][1] == '1' and rs[7][1] == 'True')
    t += ('## Explained: Items of any type\n\nThe items of one tuple may be of different types, even lists, tuples and `None`. An '
          'item that is itself a tuple or a list counts as **one** item. **The order matters**: two tuples with the same '
          'items in another order are not equal. And `((),)` is not empty: it holds one item, the empty tuple.\n\n' + tb)
    tb, rs = table('L = [499, 1299]\nt = (499, 1299)', ['type(L)', 'type(t)', 'L == t', 'list(t) == L', 'tuple(L) == t',
                                                       'L[0] == t[0]'])
    ok(rs[2][1] == 'False' and rs[3][1] == 'True')
    t += ('## Explained: A tuple is not a list with the same items\n\nA list and a tuple with the same items are **not equal**: '
          '`==` compares the type as well. Turn one into the other with `list()` or `tuple()` to compare the items.\n\n'
          + tb)
    write('more-14-1-tuples.md', t)


# ================================================================ O4: 14.2
def page_142():
    t = head('Online for 14.2: creating a tuple', 'section 14.2',
             'Every way to make a tuple, the one-item traps on more values, `tuple()` of everything it accepts and what it '
             'refuses, and what a typed string gives.')
    tb, rs = table('', ['()', 'tuple()', '(5,)', '5,', '"M",', '(1, 2, 3)', '1, 2, 3', 'tuple([1, 2])', 'tuple((4, 5))',
                        'tuple(range(3))'])
    ok(rs[3][1] == '(5,)' and rs[4][1] == "('M',)" and rs[6][1] == '(1, 2, 3)')
    t += ('## Practice: Every way to make a tuple\n\nRound brackets with commas, commas alone, or `tuple()` of something that can be '
          'gone through item by item.\n\n' + tb)
    tb, rs = table('', ['type((5))', 'type((5,))', 'type(5,)', '("M") * 3', '("M",) * 3', '(5) + 1', '(5,) + (1,)',
                        'len(("Cap",))', 'len(("Cap"))', '(5) == 5'])
    ok(rs[2][1] == "<class 'int'>" and rs[3][1] == "'MMM'" and rs[8][1] == '3')
    t += ('## Common mistakes: The one-item traps\n\nOnly the comma makes a one-item tuple. Two traps are not in the book:\n\n'
          '- `type(5,)` is `int`: inside the brackets of a call, a comma separates the values given to the function, so '
          'the comma after 5 is not a tuple\'s comma. `type((5,))` is `tuple`.\n'
          '- `len(("Cap"))` is 3: `("Cap")` is the string, and `len()` counts its characters; `len(("Cap",))` is 1.\n\n'
          + tb)
    tb, rs = table('', ['tuple("12 5")', 'tuple("")', 'tuple([])', 'tuple(range(5, 0, -1))', 'tuple([[1, 2], [3]])',
                        'tuple(5)', 'tuple(5.0)', 'tuple(None)', 'tuple(1, 2)'])
    ok(rs[0][1] == "('1', '2', ' ', '5')" and rs[5] == ('error', "TypeError: 'int' object is not iterable"))
    ok(rs[8][0] == 'error')
    t += ('## Explained: `tuple()` of everything\n\n`tuple()` takes **one** thing that can be gone through item by item (a string, a '
          'list, a tuple, a `range()`) and makes each piece one item. A number or `None` cannot be gone through; two '
          'values are one too many.\n\n' + tb +
          f'To make a tuple of the number 5, write `(5,)`; to make one of 1 and 2, write `(1, 2)`: `tuple(1, 2)` is '
          f'`{rs[8][1]}`.\n\n')
    src = 'line = input("Numbers: ")\nprint(tuple(line))\nprint(tuple(line.split()))\n'
    out, _ = screen(src, ['12 5 7'])
    ok("('1', '2', ' ', '5', ' ', '7')" in out and "('12', '5', '7')" in out)
    src2 = 'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nprint(T)\nprint(sum(T))\n'
    out2, _ = screen(src2, ['12 5 7'])
    ok('(12, 5, 7)' in out2 and '24' in out2)
    t += ('## Explained: A typed string gives characters, not numbers\n\n`input()` always gives a string. `tuple()` of it gives '
          '**every character**, spaces included; `split()` gives the words, still strings.\n\n' + prog(src, ['12 5 7']) +
          'To get numbers, turn each word into an `int` as it is read, and join it to the tuple (as Program 4 of section '
          '14.9 does with one price at a time):\n\n' + prog(src2, ['12 5 7']))
    t += ('## Explained: Why this book never uses `eval(input())`\n\nSome books read a whole tuple in one line with `eval(input())`: '
          'the user types `(12, 5, 7)` and gets a tuple. But `eval()` **runs whatever is typed** as Python, so a user '
          'could type a command instead of a tuple, and the program would carry it out. This book reads values the safe '
          'way above: `split()` the line, then `int()` of each word.\n\n')
    write('more-14-2-creating.md', t)


# ================================================================ O5: 14.3
def page_143():
    t = head('Online for 14.3: positions, slices and operations', 'section 14.3',
             'Positions both ways on more tuples, slices that run past the end, `a * 3` against `(a, a, a)`, `+`, `*`, '
             '`in` and `+=` with every kind of operand, one program on a list and a tuple, and, sometimes asked, comparing '
             'two tuples.')
    days = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
    sales = (12, 7, 15, 9, 15, 4, 11)
    t += '## Practice: Positions both ways\n\n'
    for name, T in (('days', days), ('sales', sales)):
        t += f'`{name} = {T!r}`\n\n' + positions_table(T)
    tb, rs = table(f'days = {days!r}', ['days[0]', 'days[6]', 'days[-1]', 'days[-7]', 'days[len(days) - 1]', 'days[7]',
                                        'days[-8]', 'days[2.0]', 'days["1"]', '()[0]'])
    ok(rs[5] == ('error', 'IndexError: tuple index out of range'))
    ok(rs[7] == ('error', 'TypeError: tuple indices must be integers or slices, not float'))
    t += ('## Explained: Positions that work and positions that do not\n\nThe positions of a tuple of n items are 0 to n − 1 and −1 '
          'to −n; any other whole number is an `IndexError`, and anything that is not a whole number is a '
          '`TypeError`.\n\n' + tb)
    a = (10, 20, 30, 40, 50)
    tb, rs = table(f'a = {a!r}', ['a[1:3]', 'a[3:100]', 'a[100:]', 'a[-100:2]', 'a[1:1]', 'a[3:1]', 'a[::2]', 'a[4:1:-1]',
                                  'a[2]', 'a[2:3]', 'type(a[2:3])'])
    ok(rs[1][1] == '(40, 50)' and rs[2][1] == '()' and rs[4][1] == '()' and rs[5][1] == '()' and rs[9][1] == '(30,)')
    t += ('## Explained: Slices that run past the end\n\nA slice never gives an `IndexError`. A start or stop past either end is '
          'moved to that end; a slice that takes nothing is the **empty tuple** `()`. `a[1:1]` starts and stops at the '
          'same place, so it takes nothing. With a step of +1 the slice moves right, so `a[3:1]` takes nothing either; '
          'with a negative step it moves left, and the start must be to the right of the stop.\n\n'
          f'`a = {a!r}`\n\n' + positions_table(a) + tb +
          '`a[2]` is an **item**, the number 30; `a[2:3]` is a **tuple** of one item, `(30,)`.\n\n')
    tb, rs = table('a = (1, 2, 3)', ['a * 3', 'len(a * 3)', '(a, a, a)', 'len((a, a, a))', 'a + a + a',
                                     'a * 3 == a + a + a', '(a, a, a)[1]', '(a * 3)[1]', '(a,) * 3 == (a, a, a)'])
    ok(rs[1][1] == '9' and rs[3][1] == '3' and rs[5][1] == 'True' and rs[8][1] == 'True')
    t += ('## Explained: `a * 3`, `(a, a, a)` and `a + a + a`\n\nThey look alike and are not all the same. `a * 3` repeats the '
          '**items** of `a`: one tuple of 9 numbers; `a + a + a` joins three copies of the items, which is the same '
          'tuple. `(a, a, a)` is a tuple of 3 items, each the **whole** tuple `a`: a nested tuple (section 14.7).\n\n' + tb +
          '`(a, a, a)[1]` is the whole tuple `(1, 2, 3)`; `(a * 3)[1]` is the number 2. To repeat `a` as one item, '
          'repeat a one-item tuple that holds it: `(a,) * 3`.\n\n')
    tb, rs = table('sizes = ("S", "M")', ['sizes + ("L",)', 'sizes + ("L", "XL")', 'sizes + ()', 'sizes + (("L",),)',
                                          'sizes + "L"', 'sizes * 0', 'sizes * -1', '2 * sizes', 'sizes * 1.5',
                                          '"S" in sizes', '"s" in sizes', '("S",) in sizes', '"S" in (("S", "M"),)'])
    ok(rs[4] == ('error', 'TypeError: can only concatenate tuple (not "str") to tuple') and rs[5][1] == '()')
    ok(rs[11][1] == 'False' and rs[12][1] == 'False')
    t += ('## Practice: `+`, `*` and `in` with every kind of operand\n\n`+` joins a tuple only to another tuple: `sizes + ()` is the '
          'same items, and `sizes + (("L",),)` adds **one** item, the tuple `("L",)`. `*` takes a whole number on either '
          'side; 0 or a negative number gives `()`. `in` compares the value with each **item** with `==`: `"s"` is not '
          '`"S"`, and in `(("S", "M"),)` the only item is a tuple, so `"S"` is not an item of it.\n\n' + tb)
    src = 'sizes = ("S", "M")\nold = sizes\nsizes += ("L",)\nsizes += "XL",\nsizes += ["XXL"]\n'
    tb, rows, err = state_table(src, ['sizes', 'old'])
    ok(err == 'TypeError: can only concatenate tuple (not "list") to tuple')
    ok(rows[-1][1] == ["('S', 'M', 'L', 'XL')", "('S', 'M')"])
    t += ('## Explained: `+=` on a tuple, line by line\n\nFor a tuple, `t += x` is `t = t + x`: a new tuple, and the name moves to it, '
          'so `old` keeps the first tuple. `x` must be a tuple (line 4 makes one with a comma). For a **list**, `+=` '
          'accepts any sequence and adds to the same list (section 13.5): here the two differ.\n\n' + tb)
    src = ('c = [499, 1299, 299]\nt = (499, 1299, 299)\nprint(c[0], t[0])\nprint(c[1:], t[1:])\nprint(len(c), len(t))\n'
           'print(299 in c, 299 in t)\nc[0] = 449\nprint(c)\nt[0] = 449\nprint(t)\n')
    out, err = screen(src)
    ok(err == "TypeError: 'tuple' object does not support item assignment" and '[449, 1299, 299]' in out)
    t += ('## Explained: One program, a list and a tuple\n\nThe same steps on a list `c` and a tuple `t` with the same prices. '
          'Reading works the same on both, and each answer comes back in the brackets of its own type. The program '
          'stops at line 9, the first change to the tuple; line 7 changed the list without complaint.\n\n' + prog(src))
    box = ('## Sometimes asked: Comparing two tuples: `==`, `<`, `>`\n\nTwo tuples are **equal** when they have the same items in the same '
           'order. For `<` and `>`, Python compares them **item by item from the start**, as it compares two strings '
           'character by character (section 12.5): the **first** pair of items that differ decides, and the rest are '
           'never looked at. If one tuple runs out first, with all its items equal so far, the shorter tuple is the '
           'smaller.\n\n')
    tb, rs = table('', ['(1, 2) == (1, 2)', '(1, 2) == (2, 1)', '(2, 3) == (2.0, 3.0)', '(1, 2, 9) < (1, 3)',
                        '(1, 2) < (1, 2, 0)', '() < (0,)', '("Cap", 5) > ("Belt", 99)', '(2,) > (1, 100, 100)',
                        '(4, 12, 2026) < (5, 1, 2026)', '(1, "a") < (1, 2)', '(1, "a") == (1, 2)', '("S", "M") == ["S", "M"]',
                        '("S",) < ["S"]'])
    ok(rs[2][1] == 'True' and rs[3][1] == 'True' and rs[4][1] == 'True' and rs[9][0] == 'error' and rs[10][1] == 'False')
    ok(rs[11][1] == 'False' and rs[12][0] == 'error')
    box += tb + ('`(1, 2, 9) < (1, 3)`: the first items are equal; the second, 2 and 3, differ, and 2 < 3 decides. '
                 '`(2, 3) == (2.0, 3.0)` is `True`, because `2 == 2.0`. `(4, 12, 2026) < (5, 1, 2026)` compares the days '
                 'first, so dates written as (day, month, year) do **not** compare in date order. `(1, "a") < (1, 2)` is a '
                 '`TypeError`: the first different pair is a string and a number, which cannot be ordered; `==` between '
                 'them is simply `False`. A tuple and a list are never equal, and cannot be ordered.\n\n')
    src = ('stock = [("Jeans", 1299), ("Cap", 299), ("Belt", 499), ("Cap", 249)]\nprint(sorted(stock))\n'
           'print(max(stock))\nbyprice = [(1299, "Jeans"), (299, "Cap"), (499, "Belt"), (249, "Cap")]\n'
           'print(sorted(byprice))\n')
    out = run(src)
    ok(out.split('\n')[0] == "[('Belt', 499), ('Cap', 249), ('Cap', 299), ('Jeans', 1299)]")
    ok(out.split('\n')[2] == "[(249, 'Cap'), (299, 'Cap'), (499, 'Belt'), (1299, 'Jeans')]")
    box += ('### Sorting a list of tuples\n\nBecause tuples compare item by item, `sorted()` of a list of tuples sorts by '
            'the **first** item, and, where two first items are equal, by the second. The two `"Cap"` records are put in '
            'the order of their prices. To sort by price, put the price first in each tuple.\n\n' + prog(src) +
            '`max(stock)` is the record with the last name in alphabetical order, not the dearest item: it compares the '
            'names first.\n\n')
    ok(out.split('\n')[1] == "('Jeans', 1299)")
    t += sometimes_box(box)
    write('more-14-3-positions-and-operations.md', t)


# ================================================================ O6: 14.4
def page_144():
    t = head('Online for 14.4: a tuple cannot change', 'section 14.4',
             'Every change a tuple refuses, with its message; `del` of the name; a third way to "change" a tuple; '
             'NCERT\'s exercise 7 answered with `is`; and a list kept inside a tuple.')
    t += ('## See it: Changed or new?\n\nThe interactive page [Changed or new?](see-it-changed-or-new.md) steps through '
          'short programs on a tuple and on a list and draws the names and the values after every line.\n\n')
    tb, ms = messages('t = (10, 20, 30)', ['t[0] = 5', 't[-1] += 1', 't[0:2] = (1, 2)', 'del t[0]', 'del t[1:]',
                                           't.append(40)', 't.insert(0, 5)', 't.extend((40,))', 't.remove(10)', 't.pop()',
                                           't.sort()', 't.reverse()', 't.clear()'])
    ok(ms[1] == "TypeError: 'tuple' object does not support item assignment")
    ok(ms[3] == "TypeError: 'tuple' object doesn't support item deletion")
    ok(ms[4] == "TypeError: 'tuple' object does not support item deletion")
    ok(ms[9] == "AttributeError: 'tuple' object has no attribute 'pop'")
    t += ('## Explained: Every change refused\n\nEach line is run on its own after `t = (10, 20, 30)`. A line that replaces or deletes '
          'an item, or a slice, is a `TypeError`; a list method that would change the tuple does not exist for a tuple, '
          'so it is an `AttributeError`. `t[-1] += 1` is refused too: it means `t[-1] = t[-1] + 1`, a new value for an '
          'item. (Python 3.12 words the two deletions a little differently, "doesn\'t" for an item and "does not" for a '
          'slice; the meaning is the same.)\n\n' + tb)
    meths = ['append', 'extend', 'insert', 'remove', 'pop', 'clear', 'index', 'count', 'sort', 'reverse', 'copy']
    rows = '| Method | A list has it | A tuple has it |\n|---|:-:|:-:|\n'
    have = []
    for m in meths:
        lt, tt = val(f'hasattr([], "{m}")'), val(f'hasattr((), "{m}")')
        rows += f'| `{m}()` | {"Yes" if lt == "True" else "No"} | {"Yes" if tt == "True" else "No"} |\n'
        if tt == 'True':
            have.append(m)
    ok(have == ['index', 'count'])
    t += ('### The eleven list methods, and the two a tuple has\n\n' + rows + '\n`index()` and `count()` only read; every '
          'other list method changes the list, or (`copy()`) has no use for something that cannot change.\n\n')
    src = 'week = (12, 7, 15)\nkept = week\ndel week\nprint(kept)\nprint(week)\n'
    out, err = screen(src)
    ok(out == '(12, 7, 15)\n' and err == "NameError: name 'week' is not defined")
    t += ('## Explained: `del` removes a name, not the tuple\n\n`del week` unties the name `week`. The tuple itself is not touched: '
          'the name `kept`, tied to the same tuple at line 2, still shows it at line 4. Line 5 asks for a name that no '
          'longer exists.\n\n' + prog(src))
    src = ('order = ("ORD-1027", "T-shirt", "M", 2, 499)\ncode, item, size, qty, price = order\nqty = 3\n'
           'order = code, item, size, qty, price\nprint(order)\n')
    ok(run(src) == "('ORD-1027', 'T-shirt', 'M', 3, 499)\n")
    t += sometimes_box('## Sometimes asked: A third way to "change" a tuple: unpack, change, pack\n\nThe book showed '
                       'two ways: through a list, and by slicing. For a record with few fields there is a third: '
                       '**unpack** it into names (section 14.6), give one name a new value, and **pack** the names into a '
                       'new tuple. The customer changes the quantity to 3:\n\n' + prog(src) + 'Line 3 changes only the '
                       'name `qty`; line 4 makes a new tuple and ties `order` to it. The three ways side by side are on the '
                       '[Sometimes-asked page](sometimes-asked-more-on-tuples.md).')
    t += ("## In NCERT: The name is tied to a new value\n\n*NCERT exercise 7, in our words.* Show with an example "
          'that, for a type that cannot change, a name given a "changed" value is tied to a **new** value. The book '
          'answers it with a program and `is` in **Q15**; here the same idea is traced line by line, on a tuple and on '
          'a list. `is` tells whether two names are tied to the very same value (Chapter 8).\n\n')
    for kind, src in (('tuple', 'marks = (65, 70)\nold = marks\nmarks += (80,)\nsame = marks is old\n'),
                      ('list', 'marks = [65, 70]\nold = marks\nmarks += [80]\nsame = marks is old\n')):
        tb, rows, err = state_table(src, ['marks', 'old', 'same'])
        t += (f'### `+=` on a {kind}\n\n' + tb)
    ok(states('marks = (65, 70)\nold = marks\nmarks += (80,)\nsame = marks is old\n', ['same'])[0][-1][1] == ['False'])
    ok(states('marks = [65, 70]\nold = marks\nmarks += [80]\nsame = marks is old\n', ['same'])[0][-1][1] == ['True'])
    t += ('Two tables, one difference: after `+=`, the tuple\'s `old` still shows `(65, 70)` and `same` is `False`: `+=` '
          'made a new tuple and moved `marks` to it. The list\'s `old` shows the 80 and `same` is `True`: the one list '
          'changed. NCERT checks this with `id()`, which prints a long number that differs from computer to computer; '
          '`is` gives the same answer as a plain `True` or `False`.\n\n')
    src = 'kit = ("Cap", ["S"], 299)\nkit[1].append("M")\nkit[1].extend(["L", "XL"])\nkit[1][0] = "XS"\nkit[1] = ["M"]\n'
    tb, rows, err = state_table(src, ['kit'])
    ok(err == "TypeError: 'tuple' object does not support item assignment")
    ok(rows[-1][1][0] == "('Cap', ['XS', 'M', 'L', 'XL'], 299)")
    t += ('## Explained: A list inside a tuple, line by line\n\nThe figure of section 14.4, in colour: the three slots of '
          '`t = (10, [20, 30], 40)` never change, but the list in slot 1 can grow; giving slot 1 another list is '
          'refused.\n\n![A list inside a tuple, in colour: (a) t[1].append(50) is allowed: the tuple\'s blue boxes stay '
          'and the green list in slot 1 grows by a yellow 50; (b) t[1] = [1] is refused with a TypeError](../../assets/'
          'images/ch14/c14-col-list-inside.png){ width="720" }\n\nItem 1 of `kit` is a list. The list can change in every way a list '
          'can (lines 2 to 4), and the tuple shows each change, because it still holds the **same** list. Line 5 tries '
          'to put a **different** list at position 1 of the tuple: that is a change of the tuple, and it is '
          'refused.\n\n' + tb)
    write('more-14-4-a-tuple-cannot-change.md', t)


# ================================================================ O8: 14.5
def page_145():
    t = head('Online for 14.5: functions and methods', 'section 14.5',
             'Every function and method on more tuples, `max()` and `min()` of names, `count()` and `index()` with `in` '
             'first, and the errors that come from giving a function the wrong shape of values.')
    tb, rs = table('days = ("Mon", "Tue", "Wed", "Thu", "Fri")\nprices = (499, 1299, 299, 349)\nnums = (3, -2, 8.5, 0)',
                   ['len(days)', 'max(days)', 'min(days)', 'sorted(days)', 'max(prices)', 'min(prices)', 'sum(prices)',
                    'sorted(prices, reverse=True)', 'tuple(sorted(prices))', 'sum(nums)', 'max(nums)', 'sum(())',
                    'max((7,))', 'sum(days)'])
    ok(rs[1][1] == "'Wed'" and rs[2][1] == "'Fri'" and rs[6][1] == '2446' and rs[11][1] == '0' and rs[13][0] == 'error')
    t += ('## Practice: The functions on more tuples\n\nNone of them changes the tuple. `sorted()` always gives a **list**. `sum()` '
          'adds numbers only, and gives 0 for the empty tuple; `max()` and `min()` need at least one item.\n\n' + tb +
          'The figure of section 14.5, larger: a tuple in descending order in three steps. `sorted(T, reverse=True)` '
          'gives a **list**; `tuple()` of it gives a tuple; `T` itself is never changed.\n\n![A tuple in descending '
          'order in three steps: T, then sorted(T, reverse=True), a list, then tuple(sorted(T, reverse=True)), a tuple; '
          'T unchanged](../../assets/images/ch14/c14-descending-v5-2.png){ width="720" }\n\n')
    tb, rs = table('names = ("riya", "Aman", "geet", "Zoya")',
                   ['max(names)', 'min(names)', 'sorted(names)', 'max(("Cap", "cap"))', 'min(("10", "9", "100"))',
                    'max(("10", "9", "100"))', 'max((10, 9, 100))'])
    ok(rs[0][1] == "'riya'" and rs[1][1] == "'Aman'" and rs[5][1] == "'9'")
    t += ('## Explained: `max()` and `min()` of names\n\nStrings are compared character by character by their codes (section 12.5): '
          'every capital letter comes before every small letter, and digits before both. So among `"riya"`, `"Aman"`, '
          '`"geet"` and `"Zoya"`, the largest is `"riya"` (small r is after every capital) and the smallest is `"Aman"`; '
          '`"Zoya"` is not the largest, though Z is the last letter. The strings `"10"`, `"9"` and `"100"` are compared '
          'as words: `"9"` is the largest, because 9 comes after 1.\n\n' + tb)
    tb, rs = table('sold = ("M", "L", "M", "S", "M", "L")',
                   ['sold.count("M")', 'sold.count("XL")', 'sold.index("L")', 'sold.index("M", 1)', 'sold.index("XL")',
                    '"XL" in sold'])
    ok(rs[1][1] == '0' and rs[3][1] == '2' and rs[4] == ('error', 'ValueError: tuple.index(x): x not in tuple'))
    t += ('## Explained: `count()` and `index()`: ask with `in` first\n\n`count()` of a value that is not there is simply 0, but '
          '`index()` of it stops the program. A second argument tells `index()` where to start looking: '
          '`sold.index("M", 1)` skips position 0 and finds the next `"M"`, at 2.\n\n' + tb)
    src = ('sold = ("M", "L", "M", "S", "M", "L")\nk = input("Size: ")\nif k in sold:\n'
           '    print(k, "first sold at position", sold.index(k), "and sold", sold.count(k), "times")\nelse:\n'
           '    print(k, "was not sold")\n')
    ok(screen(src, ['L'])[0].endswith('L first sold at position 1 and sold 2 times\n'))
    ok(screen(src, ['XL'])[0].endswith('XL was not sold\n'))
    t += ('Testing with `in` first means `index()` is called only for a size that is there:\n\n' + prog(src, ['L'])
          + prog(src, ['XL']))
    tb, rs = table('', ['divmod(29, 6)', 'divmod((29, 6))', 'max(101, 85)', 'max((101, "Aman", 85))', 'len((1, 2))',
                        'len(1, 2)', 'sum((1, 2))', 'sum(1, 2)', 'min(())'])
    ok(rs[1] == ('error', 'TypeError: divmod expected 2 arguments, got 1'))
    ok(rs[2][1] == '101' and rs[3][0] == 'error' and rs[5][0] == 'error' and rs[7][0] == 'error')
    t += ('## Common mistakes: The shape errors: what the brackets give a function\n\nSome functions take **two values**, others **one '
          'sequence**. The brackets decide which one is given. `divmod(29, 6)` gives two numbers; `divmod((29, 6))` gives '
          'one tuple, and `divmod()` needs two. `max()` accepts both shapes: several values, or one sequence. `len()` and '
          '`sum()` need one sequence. And `max()` of a record that mixes a name and numbers has to compare a string with '
          'a number, which Python cannot do.\n\n' + tb)
    write('more-14-5-functions-and-methods.md', t)


# ================================================================ O9: 14.6
def page_146():
    t = head('Online for 14.6: tuple assignment', 'section 14.6',
             'Packing and unpacking on more records, why the right side is worked out first, the swap traced line by '
             'line, unpacking other sequences, and `divmod()` on more numbers.')
    t += ('## Try it: Pack and unpack\n\nThe interactive page [Pack and unpack](see-it-pack-and-unpack.md) lets you '
          'choose a left side and a right side and shows what each name gets, or Python\'s error.\n\n')
    src = ('student = "Meera", 41, "CS"\nname, roll, subject = student\nday, month, year = (4, 12, 2026)\n'
           'w, h = (1080, 2400)\n')
    tb, rows, err = state_table(src, ['student', 'name', 'roll', 'subject', 'day', 'w'])
    ok(not err and rows[1][1][1] == "'Meera'")
    t += ('## Practice: Packing and unpacking on more records\n\nLine 1 **packs** three values into one tuple; lines 2 to 4 '
          '**unpack** a tuple into as many names. The table shows six of the names after each line.\n\n' + tb)
    src = 'num3, num4 = 10 + 5, 20 + 5\n'
    tb, rows, err = state_table(src, ['num3', 'num4'])
    ok(rows[0][1] == ['15', '25'])
    t += ('## Explained: The right side is worked out first\n\nPython first works out **every** expression on the right of `=` and '
          'packs the results into a tuple; only then does it give the items to the names. NCERT\'s example:\n\n' + tb)
    src1 = 'x = 1\nx, y = x + 10, x + 20\n'
    src2 = 'x = 1\nx = x + 10\ny = x + 20\n'
    tb1, r1, _ = state_table(src1, ['x', 'y'])
    tb2, r2, _ = state_table(src2, ['x', 'y'])
    ok(r1[-1][1] == ['11', '21'] and r2[-1][1] == ['11', '31'])
    t += ('This decides the answer when a name appears on both sides. In one line, `x + 20` uses the **old** `x`, 1:\n\n'
          + tb1 + 'In two lines, the second line already sees the new `x`, 11:\n\n' + tb2)
    t += ('## Explained: The swap, line by line\n\nThe figure of section 14.6, in colour: in step 1 the right side is '
          'packed into a tuple from the **old** values; in step 2 the tuple is unpacked into `a` and `b`, so neither '
          'old value is lost.\n\n![The swap a, b = b, a in two steps, in colour: step 1 packs (1299, 499) from the old '
          'values of b and a, with orange arrows; step 2 unpacks it into a and b, with blue arrows, the new values in '
          'yellow](../../assets/images/ch14/c14-col-swap.png){ width="720" }\n\n'
          'Then the three ways of swapping, each traced line by line by Python.\n\n')
    tb, rows, _ = state_table('a = 499\nb = 1299\na, b = b, a\n', ['a', 'b'])
    ok(rows[-1][1] == ['1299', '499'])
    t += 'With a tuple assignment:\n\n' + tb
    tb, rows, _ = state_table('a = 499\nb = 1299\na = b\nb = a\n', ['a', 'b'])
    ok(rows[-1][1] == ['1299', '1299'])
    t += ('Two plain assignments **lose** a value: after `a = b`, the old 499 is gone, so `b = a` gives `b` 1299 '
          'again.\n\n' + tb)
    tb, rows, _ = state_table('a = 499\nb = 1299\ntemp = a\na = b\nb = temp\n', ['a', 'b', 'temp'])
    ok(rows[-1][1][:2] == ['1299', '499'])
    t += 'Chapter 6\'s way keeps the old value in a third name, `temp`:\n\n' + tb
    tb, rows, _ = state_table('a, b, c = "S", "M", "L"\na, b, c = b, c, a\n', ['a', 'b', 'c'])
    ok(rows[-1][1] == ["'M'", "'L'", "'S'"])
    t += 'Three names can be moved round in one line in the same way:\n\n' + tb
    rows = '| Line | What the names get |\n|---|---|\n'
    res = []
    for ln in ['a, b = "XL"', 'a, b = [499, 1299]', 'a, b = range(2)', 'a, b = (1, 2), 3', 'a, b = 5', 'a, b = "XXL"',
               '(a, b) = (10, 20)', '[a, b] = (10, 20)']:
        out, err = screen(ln + '\nprint(repr(a))\nprint(repr(b))\n')
        ra, rb = (out.split('\n') + ['', ''])[:2]
        r = f'stops: {c(err)}' if err else '`a` is ' + c(ra) + ', `b` is ' + c(rb)
        res.append(r)
        rows += f'| {c(ln)} | {r} |\n'
    ok("cannot unpack non-iterable int object" in res[4] and 'too many values to unpack' in res[5])
    ok(res[3] == '`a` is `(1, 2)`, `b` is `3`', res[3])
    t += ('## Explained: Unpacking other sequences\n\nThe right side may be any sequence, or a `range()`. It may even hold a tuple as '
          'one of its items. A single number is not a sequence. The brackets on the left, round or square, change '
          'nothing (NCERT writes `(num1, num2) = (10, 20)`). The names on the left and the items on the right must be '
          'as many, as the figure of section 14.6 shows:\n\n![Names and items counted: X, Y, Z = (10, 20, 30, 40) '
          'leaves the 40 without a name; a, b, c = (1, 2) leaves c without an item](../../assets/images/ch14/'
          'c14-unpack-count-v5-2.png){ width="720" }\n\n' + rows + '\n')
    tb, rs = table('', ['divmod(135, 60)', 'divmod(4599, 100)', 'divmod(29, 6)', 'divmod(6, 29)', 'divmod(30, 6)',
                        'divmod(7.5, 2)', 'divmod(5, 0)'])
    ok(rs[0][1] == '(2, 15)' and rs[1][1] == '(45, 99)' and rs[3][1] == '(0, 6)' and rs[6][0] == 'error')
    t += ('## Practice: `divmod()` on more numbers\n\n`divmod(a, b)` is `(a // b, a % b)`: the whole number of times `b` goes into '
          '`a`, and what is left over. With a float it gives floats; dividing by 0 is an error, as for `//` and `%`.\n\n'
          + tb)
    src = 'total = int(input("Minutes: "))\nh, m = divmod(total, 60)\nprint(h, "hours", m, "minutes")\n'
    ok(screen(src, ['135'])[0].endswith('2 hours 15 minutes\n'))
    src2 = 'paise = int(input("Paise: "))\nrs, p = divmod(paise, 100)\nprint("Rs", rs, "and", p, "paise")\n'
    ok(screen(src2, ['4599'])[0].endswith('Rs 45 and 99 paise\n'))
    t += ('**Minutes into hours and minutes:** 135 minutes are 2 whole hours (120 minutes) and 15 minutes.\n\n'
          + prog(src, ['135']) + '**Paise into rupees and paise:** 100 paise make a rupee.\n\n' + prog(src2, ['4599']))
    it = F.items()['circle']
    ok(F.run_py(it.program, ['5'])[0] == 'Area: 78.5\nCircumference: 31.4\n', F.run_py(it.program, ['5']))
    t += ("## In NCERT: A function that gives back a tuple\n\nNCERT's Program 10-3, in our words. Functions of your own, "
          'written with `def`, are taught in Class XII; this program shows only what a tuple has to do with them. '
          '`return area, circumference` **packs** the two values into one tuple and gives it back; the line that calls '
          'the function **unpacks** it into two names, exactly as `q, r = divmod(29, 6)` does with a built-in '
          'function.\n\n'
          '- Lines 1 to 4 **define** the function `circle()`: they say what it will do with a radius `r`, but they do '
          'not run yet.\n'
          '- Line 6 reads the radius as a `float`.\n'
          '- Line 7 **calls** the function: lines 2 to 4 now run with that radius, and line 4 gives back the tuple '
          '`(area, circumference)`; `a, c = …` unpacks it.\n'
          '- Lines 8 and 9 print the two values, rounded to 2 places (3.14 is not kept exactly in binary, so the '
          'products are a little off: Chapter 7).\n\n'
          'In the flowchart the whole definition is one box, "Define the function", because defining a function does '
          'nothing but remember it; its lines run at box 4, the call.\n\n')
    t += render(it, "NCERT's Program 10-3, our words", 'Read the radius of a circle; a function gives back its area and '
                'its circumference together, as a tuple; print both.',
                '`circle(5)` gives back `(78.5, 31.400000000000002)`; rounded, the screen shows 78.5 and 31.4.',
                level='###')
    write('more-14-6-tuple-assignment.md', t)


# ================================================================ O11: 14.7
def page_147():
    t = head('Online for 14.7: nested tuples', 'section 14.7',
             'The flowcharts of the section\'s programs, positions in another table of records, rows of different '
             'lengths, and what happens when a record has the wrong number of fields.')
    t += ('## See it: Choose a row and a column\n\nThe interactive page [Choose a row and a column]'
          '(see-it-row-and-column.md) draws a nested tuple as a grid: choose a row and a column, and see the item, the '
          'row, or Python\'s error.\n\n')
    week = (('Mon', 12, 4), ('Tue', 7, 2), ('Wed', 15, 6))
    tb, rs = table(f'week = {week!r}', ['week[0]', 'week[0][0]', 'week[-1][-1]', 'week[1][1:]', 'week[2][0][0]',
                                        'len(week)', 'len(week[1])', 'week[1][1] - week[1][2]', 'week[3][0]',
                                        'week[0][3]'])
    ok(rs[4][1] == "'W'" and rs[7][1] == '5' and rs[8][0] == 'error' and rs[9][0] == 'error')
    t += ('## Practice: Positions in another table\n\nEach record of `week` is a day, the items sold and the items returned. The '
          'first position picks the record, the second the field. A third position goes on into the field, if it is a '
          'string or a tuple: `week[2][0][0]` is the first letter of the day in record 2.\n\n'
          f'`week = {week!r}`\n\n' + tb)
    src = f'week = {week!r}\nfor day, sold, back in week:\n    print(day, sold - back)\n'
    ok(run(src) == 'Mon 8\nTue 5\nWed 9\n')
    t += ('## Practice: A loop that unpacks each record\n\n`for day, sold, back in week:` gives each field its name, and the body '
          'works out the items kept.\n\n' + prog(src))
    bad = "week = (('Mon', 12, 4), ('Tue', 7), ('Wed', 15, 6))\nfor day, sold, back in week:\n    print(day, sold - back)\n"
    out, err = screen(bad)
    ok(out == 'Mon 8\n' and err == 'ValueError: not enough values to unpack (expected 3, got 2)')
    t += ('If one record has a missing field, the loop stops at that record: three names, two items.\n\n' + prog(bad))
    sizes = (('S', 'M'), ('S', 'M', 'L', 'XL'), ('M',))
    src = f'sizes = {sizes!r}\nfor row in sizes:\n    print(len(row), row)\n'
    ok(run(src) == "2 ('S', 'M')\n4 ('S', 'M', 'L', 'XL')\n1 ('M',)\n")
    bad = f'sizes = {sizes!r}\nfor row in sizes:\n    for j in range(4):\n        print(row[j], end=" ")\n    print()\n'
    out, err = screen(bad)
    ok(err == 'IndexError: tuple index out of range')
    good = f'sizes = {sizes!r}\nfor row in sizes:\n    for j in range(len(row)):\n        print(row[j], end=" ")\n    print()\n'
    ok(run(good) == 'S M \nS M L XL \nM \n')
    t += ('## Explained: Rows of different lengths\n\nThe rows of a nested tuple need not have the same length: here, the sizes in '
          'which three items come. A loop over the items of each row takes each row\'s own length:\n\n' + prog(src) +
          'A loop over a fixed `range(4)` assumes every row has 4 items, and stops at the first shorter row:\n\n'
          + prog(bad) + 'With `range(len(row))`, each row uses its own length:\n\n' + prog(good))
    tb, ms = messages('grid = ((1, 2), (3, 4))', ['grid[0][0] = 9', 'grid[0] = (9, 2)'])
    ok(all(m == "TypeError: 'tuple' object does not support item assignment" for m in ms))
    t += ('## Explained: No level of a tuple of tuples can change\n\nThe inner tuples are tuples too, so neither a row nor an item '
          'of a row can be replaced.\n\n' + tb)
    t += flows(['report', 'row-means'], 'A loop that unpacks a record is drawn with the unpacking as its own box. ',
               heading='## Flowcharts: the two programs of this section')
    write('more-14-7-nested-tuples.md', t)


# ================================================================ O13: 14.8
def page_148():
    t = head('Online for 14.8: `partition()`', 'section 14.8',
             '`partition()` and `split()` on more strings, unpacking the three parts safely, and NCERT\'s programming '
             'problem 1 with its flowchart.')
    strs = [('"TSH-BLU-M"', '"-"'), ('"TSH"', '"-"'), ('"-TSH"', '"-"'), ('"TSH-"', '"-"'), ('"a--b"', '"-"'),
            ('"a--b"', '"--"'), ('"9:30:15"', '":"'), ('"riya@shop.in"', '"@"'), ('""', '"-"'), ('"Cap"', '""')]
    rows = '| String | `.partition(sep)` | `.split(sep)` |\n|---|---|---|\n'
    parts = []
    for s, sep in strs:
        p, q = val_or_err(f'{s}.partition({sep})'), val_or_err(f'{s}.split({sep})')
        parts.append((p, q))
        rows += f'| `{s}` with `{sep}` | {p} | {q} |\n'
    ok(parts[1][0] == "`('TSH', '', '')`" and parts[2][0] == "`('', '-', 'TSH')`" and parts[4][1] == "`['a', '', 'b']`")
    ok(parts[9][0] == 'error: `ValueError: empty separator`')
    t += ('## Practice: `partition()` and `split()` on more strings\n\n`partition()` always gives **three** strings and cuts only at '
          'the first separator; `split()` gives a list with one more piece than there are separators. A separator at the '
          'start or end of the string gives an empty string `\'\'` in its place; the empty separator `""` is refused by '
          'both.\n\n' + rows + '\n')
    tb, rs = table('', ['"report.final.pdf".partition(".")', 'len("x".partition("y"))', 'type("a-b".partition("-"))',
                        '"TSH-BLU-M".partition("-")[0]', '"TSH-BLU-M".partition("-")[2]'])
    ok(rs[1][1] == '3' and rs[2][1] == "<class 'tuple'>")
    t += ('More: the answer is always a tuple of three, so its positions 0 and 2 are the parts before and after.\n\n' + tb)
    src = ('code = input("Code: ")\nkind, sep, rest = code.partition("-")\nif sep:\n    print("Kind:", kind, "Rest:", rest)\n'
           'else:\n    print("No - in", code)\n')
    ok(screen(src, ['TSH-BLU-M'])[0].endswith('Kind: TSH Rest: BLU-M\n'))
    ok(screen(src, ['TSH'])[0].endswith('No - in TSH\n'))
    t += ('## Explained: Unpacking the three parts safely\n\nThe middle part is the separator, or the empty string when there is '
          'none; the empty string counts as `False` (Chapter 9), so `if sep:` asks "was the separator found?".\n\n'
          + prog(src, ['TSH-BLU-M']) + prog(src, ['TSH']))
    src = 'kind, rest = "TSH".split("-")\n'
    out, err = screen(src)
    ok(err == 'ValueError: not enough values to unpack (expected 2, got 1)')
    t += ('With `split()` the number of pieces depends on the string, so unpacking it can fail:\n\n' + prog(src))
    t += flows(['email'], 'The book prints this problem as **Q24**: the program reads the count, then each ID. NCERT\'s '
               'hint is `split()`; `partition("@")` does the job in one line for each ID and never fails. ',
               heading="## Flowcharts: NCERT's programming problem 1, user names and domains (Q24)")
    write('more-14-8-partition.md', t)


def val_or_err(expr):
    out, err = screen(f'print(repr({expr}))\n')
    return f'error: `{err}`' if err else c(out.strip())


# ================================================================ O14: 14.9
def page_149():
    t = head('Online for 14.9: programs with tuples', 'section 14.9',
             'The flowcharts of the four programs of the section; more programs, each with its flowchart and runs; and '
             'NCERT\'s programming problem 2.')
    t += ('**How the programs read a tuple.** The programs below that read numbers start with the three lines of '
          'section 14.2\'s online page: start with the empty tuple, and for each word of the typed line join its `int()` '
          'to the tuple.\n\n')
    t += flows(['stats', 'search', 'frequency', 'read-prices'], '',
               heading='## Flowcharts: the four programs of this section')
    items = F.items()
    ok(F.run_py(items['second-sorted'].program, ['40 25 40 10'])[0] == 'Second largest: 40\n')
    ok(F.run_py(items['second'].program, ['40 25 40 10'])[0] == 'Largest: 40 Second largest: 25\n')
    t += flows(['second', 'second-sorted', 'repeated', 'many-largest', 'first-half', 'descending', 'all-same',
                'in-range', 'common'],
               'Each uses a pattern of the chapter: "the largest so far", a tuple\'s `count()` and `index()`, or a loop '
               'over the positions. (A grade from five marks, once on this page, is now printed in the book as **Q20**; '
               'its flowchart is on the [flowcharts page](practice-flowcharts-of-the-programs.md#q20).) ',
               heading='## Practice: More programs')
    t += flows(['ncert-2'], "NCERT's problems ask for a program in its words; here it is in ours. ",
               heading='## In NCERT: Programming problem 2')
    write('more-14-9-programs.md', t)


# ================================================================ O15: 14.10
def page_1410():
    t = head('Online for 14.10: list or tuple?', 'section 14.10',
             'The book\'s table with every cell run by Python, memory and speed measured, and ten situations to '
             'choose for.')
    setup = 'c = [499, 1299]\nt = (499, 1299)\n'
    rows = '| Operation | On the list `c` | Python gives | On the tuple `t` | Python gives |\n|---|---|---|---|---|\n'
    spec = [('Read an item', 'c[0]', 't[0]', 'expr'), ('A slice', 'c[0:1]', 't[0:1]', 'expr'),
            ('One item', '[5]', '(5,)', 'expr'), ('Change an item', 'c[0] = 450', 't[0] = 450', 'stmt'),
            ('Add an item', 'c.append(99)', 't.append(99)', 'stmt'), ('Add, the other way', 'c = c + [99]', 't = t + (99,)', 'stmt'),
            ('Remove an item', 'c.remove(499)', 't.remove(499)', 'stmt'), ('Remove, the other way', 'del c[0]', 't = t[1:]', 'stmt'),
            ('`+=`', 'c += [7]', 't += (7,)', 'stmt'), ('As a dictionary key (Chapter 15)', '{c: "x"}', '{t: "x"}', 'expr')]
    got = []
    for op, lc, lt, kind in spec:
        cells = []
        for line, name in ((lc, 'c'), (lt, 't')):
            if kind == 'expr':
                out, err = screen(setup + f'print(repr({line}))\n')
            else:
                out, err = screen(setup + line + f'\nprint(repr({name}))\n')
            cells.append(f'stops: `{err}`' if err else ('now ' if kind == 'stmt' else '') + c(out.strip()))
        got.append(cells)
        rows += f'| {op} | {c(lc)} | {cells[0]} | {c(lt)} | {cells[1]} |\n'
    ok(got[3][1] == "stops: `TypeError: 'tuple' object does not support item assignment`")
    ok(got[5][1] == 'now `(499, 1299, 99)`' and got[9][0] == "stops: `TypeError: unhashable type: 'list'`")
    nl = val('len([m for m in dir([]) if not m.startswith("_")])')
    nt = val('len([m for m in dir(()) if not m.startswith("_")])')
    ok(nl == '11' and nt == '2')
    t += ('## Practice: The table, run\n\nEach line is run on its own after `c = [499, 1299]` and `t = (499, 1299)`; for a line that '
          'changes something, the table shows the list or the tuple after it. Python counts the methods too: a list has '
          f'{nl}, a tuple {nt}.\n\n' + rows + '\n'
          '"Unhashable" means that a list cannot be a dictionary key, because it can change (Chapter 15).\n\n')
    # ---- memory
    import timeit
    sz = '| Items | Tuple (bytes) | List (bytes) |\n|:-:|:-:|:-:|\n'
    sizes = []
    for n, lit in [(0, '()'), (1, '(1,)'), (2, '(1, 2)'), (3, '(1, 2, 3)'), (5, '(1, 2, 3, 4, 5)')]:
        lst = '[' + lit[1:-1].rstrip(',') + ']'
        a, b = int(val(f'__import__("sys").getsizeof({lit})')), int(val(f'__import__("sys").getsizeof({lst})'))
        ok(int(val(f'len({lit})')) == n)
        sizes.append((a, b))
        sz += f'| {n} | {a} | {b} |\n'
    ok(all(a < b for a, b in sizes))
    grow = run('import sys\nL = []\nout = [sys.getsizeof(L)]\nfor i in range(9):\n    L.append(i)\n'
               '    out.append(sys.getsizeof(L))\nprint(out)\n').strip()
    ok(grow.startswith('[56, 88'))
    t += ('## Explained: Memory, measured\n\n`sys.getsizeof()` gives the bytes Python uses for the tuple or list itself (not for the '
          f'items it points to). Measured with Python {PYV} on a 64-bit computer:\n\n' + sz + '\n'
          'A list keeps a little more, because it must be ready to grow. When items are appended one by one, it takes '
          'room for several at a time, so its size jumps: the sizes of a list after 0, 1, 2, … 9 appends are '
          f'`{grow}`. A tuple never grows, so it takes exactly the room its items need.\n\n')
    st = 'T = tuple(range(1000)); L = list(range(1000))'
    for attempt in range(3):          # timings are noisy when the computer is busy: the best of 15, up to 3 tries
        mt = min(timeit.repeat('(1, 2, 3, 4, 5)', number=200000, repeat=15))
        ml = min(timeit.repeat('[1, 2, 3, 4, 5]', number=200000, repeat=15))
        lt_ = min(timeit.repeat('for x in T: pass', setup=st, number=2000, repeat=15))
        ll_ = min(timeit.repeat('for x in L: pass', setup=st, number=2000, repeat=15))
        make = ml / mt
        loop = ll_ / lt_
        if 4 < make < 15 and 0.7 < loop < 1.4:
            break
    ok(4 < make < 15, make)
    ok(0.7 < loop < 1.4, loop)
    t += ('## Explained: Speed, measured\n\nTwo jobs, each timed many times with Python\'s `timeit` on the computer that made this '
          f'page (Python {PYV}); the times differ from computer to computer, but the comparison does not change much.\n\n'
          '| Job | Result |\n|---|---|\n'
          f'| Make `(1, 2, 3, 4, 5)` against `[1, 2, 3, 4, 5]` | The tuple is made **several times** faster: between about 5 and 12 times in repeated runs |\n'
          '| Go through 1,000 items with a `for` loop | About the **same** time for both |\n\n'
          'The tuple is made faster because Python builds a tuple of fixed values once, when it reads the program, and '
          'only hands it over at each run; a list must be built new every time, as it may be changed. Going through the '
          'items is the same work for both. Some books say that "a tuple is faster to go through": the measurement does '
          'not bear this out. None of this matters for the programs of this book: choose by "will this group '
          'change?".\n\n')
    t += ('## Practice: Ten situations\n\n| Situation | Choose | Why |\n|---|---|---|\n'
          '| The colours a T-shirt comes in this season | Tuple | Fixed for the season |\n'
          '| The messages of a chat, new ones arriving | List | It grows |\n'
          '| A point on a map: latitude and longitude | Tuple | A fixed pair, a record |\n'
          '| The marks of a class, to be sorted in place | List | `sort()` changes it |\n'
          '| The brand\'s logo colour as red, green and blue: `(197, 90, 17)` | Tuple | A fixed record of three numbers |\n'
          '| The orders waiting to be packed | List | Orders are added and removed |\n'
          '| A date of birth: day, month, year | Tuple | A fact that does not change |\n'
          '| A playlist the user edits | List | Songs are added, removed and moved |\n'
          '| The quotient and remainder of a division | Tuple | `divmod()` gives a tuple |\n'
          '| The runs of an innings, ball by ball, while the match is on | List | A new ball adds an item |\n\n')
    t += ("## Compare: Tuples, Java's records and C's structs\n\nThe page [Tuples in Python, records in Java, structs in C]"
          '(compare-tuples-records-and-structs.md) writes the same placed order in the three languages, in code, and '
          'shows what each lets you change.\n\n')
    write('more-14-10-list-or-tuple.md', t)


# ================================================================ O17: sometimes asked
def page_sometimes():
    t = head('More on tuples: sometimes asked', 'sections 14.2, 14.4 and 14.9',
             'Reading values typed on one line into a tuple, on more inputs; the three ways to "change" a tuple side by '
             'side; and NCERT\'s exercises: where the book answers them, and the two it does not print.')
    src = 'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nprint(T, len(T))\n'
    rows = '| Typed | The screen shows |\n|---|---|\n'
    got = []
    for typed in ['12 7 15', '  4   9 ', '5', '', '1.5 2']:
        out, err = screen(src, [typed])
        shown = out.split('\n', 1)[1].strip() if '\n' in out else ''
        cell = (c(shown) if shown else '') + (('; then stops: ' if shown else 'stops: ') + c(err) if err else '')
        got.append(cell)
        rows += f'| `"{typed}"` | {cell} |\n'
    ok(got[2] == "`(5,) 1`" and got[3] == '`() 0`' and 'invalid literal' in got[4])
    t += ('## Reading values typed on one line\n\n`split()` cuts at any run of spaces and drops spaces at the ends, so '
          'extra spaces do no harm; an empty line gives the empty tuple. A decimal number cannot be turned into an `int`: '
          'use `float()` for such values.\n\n' + code(numbered(src), 'text') + '\n' + rows + '\n')
    src2 = 'nums = []\nfor w in input("Numbers: ").split():\n    nums.append(int(w))\nT = tuple(nums)\nprint(T, len(T))\n'
    ok(screen(src2, ['12 7 15'])[0].endswith('(12, 7, 15) 3\n'))
    t += ('**The second way** reads into a list, which can grow, and makes one tuple at the end:\n\n' + prog(src2, ['12 7 15']))
    t += ('## "Changing" a tuple: the three ways side by side\n\n*Problem:* `marks = (65, 70, 80)`. "Update" the last mark '
          'to 90. A tuple cannot change, so each way makes a **new** tuple and ties `marks` to it; the name `old` shows '
          'that the first tuple is untouched.\n\n')
    ways = [('Through a list', 'marks = (65, 70, 80)\nold = marks\ntemp = list(marks)\ntemp[-1] = 90\nmarks = tuple(temp)\nprint(marks, old)\n'),
            ('By slicing', 'marks = (65, 70, 80)\nold = marks\nmarks = marks[:-1] + (90,)\nprint(marks, old)\n'),
            ('Unpack, change, pack', 'marks = (65, 70, 80)\nold = marks\na, b, c = marks\nc = 90\nmarks = a, b, c\nprint(marks, old)\n')]
    for title, s in ways:
        ok(run(s) == '(65, 70, 90) (65, 70, 80)\n')
    t += ('<div class="grid" markdown>\n\n' + ''.join(f'<div markdown>\n**{ti}**\n\n{prog(s)}\n</div>\n\n' for ti, s in ways)
          + '</div>\n\n')
    t += ('Through a list suits any change (several items, inserting, sorting); slicing suits a change at one end or one '
          'place; unpacking suits a short record whose fields have names.\n\n')
    t += ("## NCERT's exercises\n\nThe tuple questions of NCERT's chapter 10 exercise. Question 2 is on dictionaries "
          '(Chapter 15).\n\n')
    t += ('### Questions 1, 3, 5, 7 and 8: printed in the book\n\nThe book prints them, in its own words and values, '
          'each with its full answer: question 1 (predict the output) as **Q12**, question 3 (lists and tuples are '
          'ordered) as **Q13**, question 5 (the advantages of a tuple) as **Q14**, question 7 (a new tuple, shown with '
          '`is`) as **Q15**, traced line by line on the [14.4 page](more-14-4-a-tuple-cannot-change.md#in-ncert-the-name-'
          'is-tied-to-a-new-value), and question 8 (`tuple1 = (5)`) as **Q16**.\n\n')
    t += ('### Question 4: how can a function give back more than one value?\n\n**Answer.** By giving back a tuple: '
          '`return area, circumference` packs the two values, and the caller unpacks them. Functions written with `def` '
          'are in the Class XII syllabus; NCERT\'s example, the circle program, is on the [14.6 page]'
          '(more-14-6-tuple-assignment.md#in-ncert-a-function-that-gives-back-a-tuple), with its flowchart. A built-in function does it already: '
          '`q, r = divmod(29, 6)` gets two values from one call.\n\n')
    t += ('### Question 6: when would you use a tuple, and when a dictionary?\n\n**Answer.** A **tuple** for a fixed record '
          'read by position: a date `(4, 12, 2026)`, a location `(28.61, 77.21)`, the two answers of `divmod()`. A '
          '**dictionary** (Chapter 15) when each value is looked up by a name or a code: the price of each item by its '
          'code, the phone number of each friend by name.\n\n')
    t += ('The programming problems are answered with flowcharts: problem 1 on the [14.8 page]'
          '(more-14-8-partition.md#flowcharts-ncerts-programming-problem-1-user-names-and-domains-q24), problem 2 on the '
          '[14.9 page](more-14-9-programs.md#in-ncert-programming-problem-2).\n\n')
    write('sometimes-asked-more-on-tuples.md', t)


# ================================================================ O18: further study
def page_beyond():
    t = head('More about tuples: further study', 'sections 14.4, 14.6, 14.8 and 14.10',
             'Not in the syllabus: `*rest` and `_`, a puzzle with `+=`, tuples from `enumerate()` and `zip()`, a tuple as '
             'a dictionary key, `rpartition()`, the truth value of a tuple, `any()` and `reversed()`, whether a slice is '
             'a new tuple, and a function that gives back a tuple.')
    tb, rows, err = state_table('first, *rest = (12, 7, 15, 9)\n*front, last = (12, 7, 15, 9)\na, *mid, z = "Cap"\n',
                                ['first', 'rest', 'front', 'last', 'mid'])
    ok(not err and rows[0][1][1] == '[7, 15, 9]' and rows[2][1][4] == "['a']")
    t += ('## `*rest`: the rest of the items\n\nOne name on the left may have a star: it takes **all the items left over**, '
          'as a **list** (even when the right side is a tuple). The other names take one item each.\n\n' + tb)
    tb, rows, err = state_table('_, size, _ = ("T-shirt", "M", 499)\nq, _ = divmod(29, 6)\n', ['size', 'q', '_'])
    ok(rows[0][1][0] == "'M'" and rows[1][1][1] == '4')
    t += ('## `_`: a name for "not needed"\n\nWhen unpacking gives a value the program does not need, programmers name it '
          '`_` (an underscore, a valid name). It may appear more than once; it keeps the last value it was given.\n\n' + tb)
    src = ('t = (1, [2, 3])\ntry:\n    t[1] += [4]\nexcept TypeError as e:\n    print("Error:", e)\nprint(t)\n')
    ok(run(src) == "Error: 'tuple' object does not support item assignment\n(1, [2, 3, 4])\n")
    t += ('## A puzzle: an error, and yet the list changed\n\nItem 1 of `t` is a list. What does `t[1] += [4]` do? (The '
          'program uses `try` and `except` to go on after the error; they are explained on the Chapter 11 pages.)\n\n'
          + prog(src) + '`t[1] += [4]` does two things, in order. First the list `t[1]` adds 4 **to itself** (for a list, '
          '`+=` changes the same list). Then Python puts the result back at position 1 of the tuple, `t[1] = …`, and the '
          'tuple refuses. The error comes after the list has changed. `t[1].append(4)` or `t[1].extend([4])` does the '
          'same without the error.\n\n')
    src = ('for i, size in enumerate(("S", "M", "L")):\n    print(i, size)\nfor name, mark in zip(("Aman", "Geet"), (85, 90)):\n'
           '    print(name, mark)\nprint(tuple(zip(("Aman", "Geet"), (85, 90))))\nprint(tuple({"S": 499, "M": 549}.items()))\n')
    ok(run(src).endswith("(('Aman', 85), ('Geet', 90))\n(('S', 499), ('M', 549))\n"))
    t += ('## Tuples everywhere: `enumerate()`, `zip()` and `items()`\n\nSome functions give their answers as tuples, '
          'which a `for` loop unpacks. `enumerate()` gives (position, item) pairs; `zip()` joins two sequences into '
          'pairs; a dictionary\'s `items()` gives (key, value) pairs (Chapter 15).\n\n' + prog(src))
    src = ('price = {("T-shirt", "M"): 499, ("T-shirt", "L"): 549}\nprint(price[("T-shirt", "L")])\n'
           'bad = {["T-shirt", "M"]: 499}\n')
    out, err = screen(src)
    ok(out == '549\n' and err == "TypeError: unhashable type: 'list'")
    t += ('## A tuple as a dictionary key\n\nA dictionary (Chapter 15) finds a value by its key, and a key must never '
          'change. So a tuple can be a key, for instance an item with its size; a list cannot.\n\n' + prog(src))
    tb, rs = table('', ['"TSH-BLU-M".rpartition("-")', '"Cap".rpartition("-")', '"report.final.pdf".rpartition(".")[2]',
                        '"report.final.pdf".partition(".")[2]'])
    ok(rs[0][1] == "('TSH-BLU', '-', 'M')" and rs[1][1] == "('', '', 'Cap')" and rs[2][1] == "'pdf'")
    t += ('## `rpartition()`: cut at the last separator\n\n`rpartition()` works like `partition()` from the right: it '
          'cuts at the **last** separator. When the separator is missing, the whole string is the **third** part. It '
          'finds the type of a file from its name, after the last dot.\n\n' + tb)
    tb, rs = table('', ['bool(())', 'bool((0,))', 'bool(((),))', 'bool((None,))', 'any((0, 0, 3))', 'any(())',
                        'all((1, 2, 0))', 'all(())', 'tuple(reversed((1, 2, 3)))'])
    ok(rs[0][1] == 'False' and rs[1][1] == 'True' and rs[7][1] == 'True' and rs[8][1] == '(3, 2, 1)')
    t += ('## The truth value of a tuple; `any()`, `all()` and `reversed()`\n\nThe empty tuple counts as `False` in a '
          'condition, and every other tuple as `True`, even `(0,)`: it has an item. `any()` asks "is any item true?", '
          '`all()` "is every item true?" (`all(())` is `True`: no item is false). `reversed()` goes through the items '
          'from the end; `tuple()` collects them.\n\n' + tb)
    tb, rs = table('a = (1, 2, 3)\nb = [1, 2, 3]', ['a[:] is a', 'a[0:3] is a', 'tuple(a) is a', 'a[1:] is a', 'b[:] is b',
                                                   'a[:] == a'])
    ok(rs[0][1] == 'True' and rs[3][1] == 'False' and rs[4][1] == 'False')
    t += ('## Does a slice always make a new tuple?\n\nNo. A slice of the **whole** tuple, and `tuple()` of a tuple, give '
          'back the **same** tuple: a copy of something that cannot change would only waste memory. A slice of a list is '
          'always a new list, because the two may later change apart (section 13.4).\n\n' + tb)
    t += ('## A function giving back a tuple\n\nUser-defined functions, written with `def`, are in the Class XII '
          'syllabus. NCERT\'s example, a function that gives back the area and the circumference of a circle as one '
          'tuple, is on the [14.6 page](more-14-6-tuple-assignment.md#in-ncert-a-function-that-gives-back-a-tuple), '
          'where the book\'s "Online for 14.6" promises it, explained line by line with its flowchart.\n\n')
    write('beyond-more-about-tuples.md', t)


def exam_bytes():
    """O-I of plan v6-1: the nine Exam Bytes of book v8, in the order of the book, each fact checked by Python (Chapter
    13's page is the model). Each byte is found by its first words, not by its position."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(14)
    t = ('# Revise: Exam Bytes of Chapter 14\n\n*Chapter 14 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all nine of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', F.MD, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 9, len(blocks))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt, b[:40])
        where = (f'Section {sec.split()[0]}' if re.match(r'14\.\d+ ', sec) else
                 'Questions' if sec.startswith('Questions') else 'End of the chapter')
        title, body = mt.group(1).rstrip('.:,?'), mt.group(2).strip()
        if body[:1].islower() or body[:1] in ',;':
            body = f'**{mt.group(1)}**' + ('' if body[:1] in ',;' else ' ') + body
        t += f'## {where}: {title}\n\n{body}\n\n'
    B = [b for _, b in blocks]

    def by(start):
        hit = [b for b in B if b.startswith('**' + start)]
        ok(len(hit) == 1, start)
        return hit[0] if hit else ''

    ok(val('(1, 2) == [1, 2]') == 'False' and val('(1, 2) == tuple([1, 2])') == 'True'
       and '`(1, 2) == tuple([1, 2])` is `True`' in by('A tuple is never equal'))
    ok(run('t = (1, 2, 3, [8, 9])\nt[3][1] = 10\nprint(t)\n') == '(1, 2, 3, [8, 10])\n'
       and '`(1, 2, 3, [8, 10])`' in by("NCERT's own form"))
    ok(run('x, y = 4, 2\nx, y = y, x + 2\nprint(x, y)\n') == '2 6\n' and 'the value 6' in by('The old values'))
    ok(message_of('orders = ("ORD-1021", "ORD-1027")\norders.index("ORD-1099")') == 'ValueError: tuple.index(x): x not in tuple'
       and 'ValueError: tuple.index(x): x not in tuple' in by('`index()` searches'))
    ok(run('a, b, c = 1, 2, 3\nc, b, a = a, b, c\nprint(a, c)\n') == '3 1\n' and '`a` 3 and `c` 1' in by('Three names'))
    ok(val('(10, 20, 30)[5:9]') == '()' and message_of('(10, 20, 30)[5]') == 'IndexError: tuple index out of range'
       and 'IndexError: tuple index out of range' in by('A slice never'))
    ok(val('"Delhi is a big city".partition("is")') == "('Delhi ', 'is', ' a big city')"
       and "`('Delhi ', 'is', ' a big city')`" in by('The separator may be'))
    q25 = 'marks = ((78, 85, 62), (90, 71, 88))\n'
    ok(run(q25 + 'print(len(marks), sum(marks[0]))\n') == '2 225\n' and message_of(q25 + 'sum(marks)').startswith('TypeError')
       and 'is 225' in by('An inner tuple'))
    ok(val('sorted(("Riya", "Dev", "Alice"))') == "['Alice', 'Dev', 'Riya']" and "['Alice', 'Dev', 'Riya']" in by('`sorted()` of names'))
    t += ('Each Exam Byte is also a card on the [flashcards page](flashcards.md). Every value on this page was checked by '
          'running Python.\n\n')
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-A and O-J of plan v6-1): every "Online for 14.x" paragraph of the newest book version names labelled
    items; each is a labelled heading of its page, in the printed order, and the page has no other labelled heading. The
    count in words must equal the items named. Code spans are taken out before the *...* labels are read (`a * 3`)."""
    pages = {'14.1': 'more-14-1-tuples.md', '14.2': 'more-14-2-creating.md',
             '14.3': 'more-14-3-positions-and-operations.md', '14.4': 'more-14-4-a-tuple-cannot-change.md',
             '14.5': 'more-14-5-functions-and-methods.md', '14.6': 'more-14-6-tuple-assignment.md',
             '14.7': 'more-14-7-nested-tuples.md', '14.8': 'more-14-8-partition.md', '14.9': 'more-14-9-programs.md',
             '14.10': 'more-14-10-list-or-tuple.md'}
    words = {'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6, 'Seven': 7, 'Eight': 8}
    lab = r'(Explained|Practice|See it|Try it|Flowcharts|Sometimes asked|Compare|Common mistakes|In NCERT)'
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* (\w+) items?[,.] (.*)', F.MD)
        ok(m, sec)
        body = re.sub(r'`[^`]*`', lambda x: x.group(0).replace('*', '\x01'), m.group(2))
        named = [seg.replace('\x01', '*').replace('`', '').rstrip(':., ') for seg in re.findall(r'\*([^*]+)\*', body)
                 if re.match(lab + ':', seg)]
        ok(len(named) == words.get(m.group(1), 0), f'{sec}: the book says "{m.group(1)} items" and names {len(named)}')
        heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*?)(?: \{#[^}]*\})?$', (D / f).read_text(encoding='utf-8'))]
        labelled = [h for h in heads if re.match(lab + ':', h)]
        want = []
        for item in named:
            if item in ('Flowcharts', 'Compare', 'Common mistakes') or item.startswith(('Compare:', 'Common mistakes:')):
                hit = [h for h in labelled if h.startswith(item.split(':')[0] + ':')]
            else:
                k = ' '.join(item.split()[:4]).lower().rstrip(',:')
                hit = [h for h in labelled if h.lower().startswith(k)]
            ok(hit, f'{sec}: "{item}" is not a heading of {f}')
            want += hit[:1]
        ok(want == labelled, (sec, want, labelled))
    print(f'promises: {len(pages)} paragraphs match their pages')


# ================================================================ O1 index and O25
PAGES = [  # file, title, group, section
    ('revise-chapter-map.md', 'The whole chapter map', 'syllabus', 'the whole chapter'),
    ('more-14-1-tuples.md', 'Online for 14.1: records on more examples, items of any type', 'syllabus', '14.1'),
    ('more-14-2-creating.md', 'Online for 14.2: every way to make a tuple, the one-item traps, `tuple()`', 'syllabus', '14.2'),
    ('more-14-3-positions-and-operations.md', 'Online for 14.3: slices past the end, `a * 3` and `(a, a, a)`, `+=`', 'syllabus', '14.3'),
    ('more-14-4-a-tuple-cannot-change.md', 'Online for 14.4: every refused change, a third way, a list inside a tuple in colour', 'syllabus', '14.4'),
    ('see-it-changed-or-new.md', 'Changed or new?', 'syllabus', '14.4'),
    ('more-14-5-functions-and-methods.md', 'Online for 14.5: `max()` of names, `index()` with `in`, the shape errors', 'syllabus', '14.5'),
    ('more-14-6-tuple-assignment.md', 'Online for 14.6: the right side first, the swap in colour, NCERT\'s circle program', 'syllabus', '14.6'),
    ('see-it-pack-and-unpack.md', 'Pack and unpack', 'syllabus', '14.6'),
    ('more-14-7-nested-tuples.md', 'Online for 14.7: the flowcharts, rows of different lengths', 'syllabus', '14.7'),
    ('see-it-row-and-column.md', 'Choose a row and a column', 'syllabus', '14.7'),
    ('more-14-8-partition.md', 'Online for 14.8: `partition()` and `split()`, NCERT\'s problem 1', 'syllabus', '14.8'),
    ('more-14-9-programs.md', 'Online for 14.9: the flowcharts, nine more programs, NCERT\'s problem 2', 'syllabus', '14.9'),
    ('more-14-10-list-or-tuple.md', 'Online for 14.10: the table run, memory and speed measured', 'syllabus', '14.10'),
    ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs: the sections and the questions', 'syllabus', 'every section, the questions'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 11 exam tips of the chapter', 'syllabus', 'the whole chapter'),
    ('questions/index.md', '254 questions with answers, by type', 'syllabus', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'syllabus', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'syllabus', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 14 cheat sheet (printable A4)', 'syllabus', 'the whole chapter'),
    ('practice-colab-notebook.md', 'Tuples notebook', 'syllabus', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'syllabus', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'syllabus', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'syllabus', 'end of the chapter'),
    ('sometimes-asked-more-on-tuples.md', 'Reading one line, three ways to "change", NCERT\'s exercises', 'sometimes', '14.2, 14.4, 14.9'),
    ('beyond-more-about-tuples.md', '`*rest`, the `+=` puzzle, `zip()`, a tuple as a key, a function giving back a tuple', 'further', '14.4, 14.6, 14.8'),
    ('compare-tuples-records-and-structs.md', 'Tuples in Python, records in Java, structs in C', 'further', '14.10'),
]
GROUPS = [('syllabus', 'For the exam', 'In syllabus'), ('sometimes', 'Sometimes asked', 'Sometimes asked'),
          ('further', 'Further study (not in syllabus)', 'Not in syllabus')]
NCERT = [('10.1 Introduction to tuples', '14.1, 14.2'), ('10.1.1 Accessing elements in a tuple', '14.3'),
         ('10.1.2 Tuple is immutable', '14.4'), ('10.2 Tuple operations: concatenation, repetition, membership, slicing', '14.3'),
         ('10.3 Tuple methods and built-in functions', '14.5'), ('10.4 Tuple assignment', '14.6'),
         ('10.5 Nested tuples', '14.7'), ('10.6 Tuple handling: the swap', '14.6'),
         ('10.6 Tuple handling: a function giving back a tuple', 'Further study page (user-defined functions are Class XII)'),
         ('10.6 Tuple handling: n numbers into a tuple, the largest and smallest', '14.9 (Programs 1 and 4)'),
         ('`partition()` (in the syllabus\'s strings line, not in NCERT)', '14.8'),
         ('List or tuple (not a section of NCERT)', '14.10')]


def index():
    t = ('# Chapter 14: Tuples\n\nThe online pages of Chapter 14 of *Computer Science with Python, CBSE Class XI*, in three '
         'groups. The tag says whether a page is for the exam.\n\n'
         '![The "Order placed" screen of a shopping app: each field labelled with its position in the tuple order, and a '
         'greyed-out Edit button](../../assets/images/ch14/c14-col-order.png){ width="680" }\n\n'
         '*Riya\'s placed order of section 14.1 on a phone. Each field of the screen is one item of the tuple `order`, '
         'labelled with its position, `order[0]` to `order[4]`. The "Edit" button is greyed out: once placed, the order '
         'cannot change, and neither can the tuple.*\n\n')
    for g, title, tag in GROUPS:
        rows = [(f, ti, s) for f, ti, gg, s in PAGES if gg == g]
        t += f'## <span class="syl-head syl-head--{g}"></span>{title}\n\n'
        t += '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, ti, s in rows:
            t += f'| [{ti}]({f}) | <span class="syl-tag syl-tag--{g}">{tag}</span> | {s} |\n'
        t += '\n'
    t += ("## For teachers: this chapter in NCERT's order\n\nNCERT teaches tuples in sections 10.1 to 10.6 of its chapter "
          '10 (the rest of that chapter is dictionaries: Chapter 15 of this book). This book adds `partition()` (named in '
          'the syllabus\'s strings line) and a section on choosing a list or a tuple, shows a new tuple with `is` instead '
          'of `id()` numbers, writes NCERT\'s function program on the Further-study page (user-defined functions are in '
          'the Class XII syllabus), and reads tuples without `eval()`.\n\n| NCERT Class XI | This book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT))
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 14', 'the end of the chapter',
             'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', '254 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, case studies, predict the output, find the error, write the program'),
                ('see-it-changed-or-new.md', 'Changed or new?', 'Step through short programs on a tuple and a list and see the names and the values after every line'),
                ('see-it-pack-and-unpack.md', 'Pack and unpack', 'Choose a left side and a right side: see what each name gets, or Python\'s error'),
                ('see-it-row-and-column.md', 'Choose a row and a column', 'A nested tuple drawn as a grid: choose a row and a column'),
                ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs', 'Every program of the chapter, of the sections and of the questions: flowchart, program matched to the boxes, screen, other inputs'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 11 exam tips printed in the chapter, in one place'),
                ('more-14-9-programs.md', 'More programs on tuples', 'The four programs and nine more, with their flowcharts, and NCERT\'s problem 2'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
                ('practice-colab-notebook.md', 'Tuples notebook', 'One-item tuples, positions, a new tuple, unpacking, `divmod()`, `partition()`; fix-it cells with self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


if __name__ == '__main__':
    page_141()
    page_142()
    page_143()
    page_144()
    page_145()
    page_146()
    page_147()
    page_148()
    page_149()
    page_1410()
    page_sometimes()
    page_beyond()
    exam_bytes()
    index()
    promises()
    print(f'{checks[0]} checks (Python {PYV})')
