"""Chapter 13 online pages (4 Dec 2026; online plan ch13-online-plan-v4-1.md, approved "all approved": O-A to O-H).
  more-13-1-lists.md                    O3  why a list, items of any type, list(), a typed string gives characters (BM16),
                                            an empty list counts as False (BM10) (QR 1302)
  more-13-2-positions-and-slices.md     O4  positions both ways, the position checked first (flowcharts), slices incl.
                                            NCERT's list1[7:2] and list1[2:20], sequences (QR 1303)
  more-13-3-changing-a-list.md          O5  new values and del, del with a step (NCERT), del of the name (BM5); Sometimes
                                            box: changing a slice (BM4) (QR 1304)
  more-13-4-names-and-copies.md         O6  two names against a copy; Sometimes box: how a list is kept in memory (BM9);
                                            a * 3 and [a, a, a] (BM11); three ways to copy, copy.copy() in one line (BM8)
                                            (QR 1305)
  more-13-5-operations.md               O8  +, *, in with every operand, each error; += ; Sometimes box: comparing lists
                                            (BM3, Y10) (QR 1306)
  more-13-6-traversing.md               O9  the flowcharts of 13.6, the removing trace, the cures (QR 1307)
  more-13-7-functions-and-methods.md    O10 every function and method on more lists; insert() at every position; the traps
                                            L1 == L1.reverse() (BM12) and a.sort() + [10] (R5) (QR 1308)
  more-13-8-nested-lists.md             O12 the flowcharts of 13.8, rows of different lengths, a student's record (QR 1309)
  more-13-9-string-to-list.md           O13 the flowcharts of 13.9, split() and join() on more strings, no eval() (BM15)
                                            (QR 1310)
  more-13-10-programs.md                O14 the five programs' flowcharts, more programs (BM14, BM6, Y5), NCERT's problems
                                            (QR 1311)
  sometimes-asked-more-on-lists.md      O16 prefixes and suffixes (B19), the menu program (Y9), NCERT's exercises
  beyond-more-about-lists.md            O17 enumerate() and reversed() (B20), list comprehensions, a list passed to a
                                            function (BM7)
  challenge-lists.md                    O18 the sum of the cubes of the digits (BM14), the longest rise of sales
  index.md                              O1  every page in three groups, NCERT's order, the cart picture (QR 1301)
  practise-and-revise.md                O25 the end page (QR 1313)
Every value, output and message is made by a fresh Python 3.12 (ch13_common.evals, screen, message_of, run).
Run from the repository root:  python tools/ch13_pages.py"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch13_flow as F  # noqa: E402
from ch13_common import (D, PYV, c, checks, code, evals, further_box, head, links, message_of, numbered, ok,  # noqa: E402
                         run, screen, shown, sometimes_box, table, val, write)
from ch13_qflow import render  # noqa: E402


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


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def flows(keys, intro, heading="## The flowcharts of this section's programs"):
    items = F.items()
    t = heading + '\n\n' + intro + (
        'Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the '
        'screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.\n\n')
    for k in keys:
        it = items[k]
        t += render(it, f'In the book: {it.where}' if it.where.startswith('section') else it.where.capitalize(),
                    PROBLEMS[k], it.hint or ANSWERS.get(k, ''), level='###')
    return t


PROBLEMS = {
    'position3': 'Print the item at position 3 of `cart = ["T-shirt", "Jeans", "Cap"]`.',
    'check-position': 'Read a position and print the item of `cart = ["T-shirt", "Jeans", "Cap"]` at that position, or '
                      'say that there is no item there (positions counted from the start).',
    'by-item': 'Print each item of `cart = ["T-shirt", "Jeans", "Cap"]` on its own line.',
    'by-position': 'Add a delivery charge of 50 to every price in `prices = [499, 1299, 299]`, in the list itself.',
    'with-while': 'Print each position of `cart` with its item, using a `while` loop.',
    'read-count': 'Read how many items there are, then read each item and keep them in a list.',
    'read-until-empty': 'Read items until the user presses Enter on an empty line, and keep them in a list.',
    'removing': 'Remove every 0 from `stock = [5, 0, 0, 7]` **while looping over the same list** (the common mistake).',
    'row-totals': 'For each row of `marks` (a name and two marks), print the name and the total of the two marks.',
    'print-table': 'Change row 1, item 1 of `scores` to 95, then print the table row by row.',
    'sales-line': 'Read a week\'s sales typed on one line; keep them in a list of numbers and print the total.',
    'longest': 'Read a sentence and print its longest word (the first of them, if two are equally long) and its length.',
    'stats': 'Find the largest, the smallest and the mean of `sales = [12, 7, 15, 9, 15, 4, 11]` with one loop, and '
             'check them with `max()`, `min()` and `sum()`.',
    'search': 'Read a number and find the position where it first appears in `sales`, or say it is not there '
              '(a linear search).',
    'frequency': 'Print each size of `sizes = ["M", "L", "M", "S", "M", "L"]` once, with how many times it was sold.',
    'common': 'Make a list of the items that are both in the cart and in the wishlist.',
    'two-lists': 'Put the positive numbers of `change = [5, -2, 0, 7, -3]` in one list and the negative ones in another '
                 '(0 goes in neither).',
    'second': 'Read numbers typed on one line (at least two) and print the largest and the second largest, with one loop.',
    'second-wrong': 'The second largest, **with the common mistake**: `big` and `second` both start at the first number.',
    'repeated': 'Read items typed on one line and print the list with every repeated item removed (the first copy kept).',
    'remove-all': 'Read items typed on one line and a value; print the list without any copy of that value.',
    'swap': 'Read items typed on one line and swap each pair of neighbours: items 0 and 1, items 2 and 3, and so on '
            '(an odd last item stays).',
    'even': 'Read items typed on one line and print the items at the even positions 0, 2, 4 …',
    'zeros': 'Read numbers typed on one line and move every 0 to the end, keeping the order of the other numbers.',
    'divisible': 'Read numbers typed on one line, then M and N; print the numbers divisible by both M and N.',
    'smallest-pos': 'Read numbers typed on one line and print the smallest with its position (the first, if it appears '
                    'more than once).',
    'by-sorting': 'Read numbers typed on one line and print the smallest and the largest, by sorting the list.',
    'median': 'Read numbers typed on one line and print their median: the middle number when they are sorted, or the '
              'mean of the two middle numbers when there is an even count.',
    'ncert-1': 'Read items typed on one line and an item; print how many times the item occurs in the list.',
    'ncert-3': 'Read numbers typed on one line and print the largest, without `max()`.',
    'ncert-7': 'Read items typed on one line, a new item and a position; insert the item at that position.',
    'ncert-8a': 'Read items typed on one line and a position; delete the item at that position, if there is one.',
    'ncert-8b': 'Read items typed on one line and a value; delete the first item equal to it, if there is one.',
    'ncert-9': 'Read items typed on one line and reverse the list in place, without `reverse()` or a slice.',
    'prefixes': 'Read items typed on one line and print every prefix of the list: the first item, the first two, and so '
                'on up to the whole list.',
    'suffixes': 'Read items typed on one line and print every suffix: the whole list, then without the first item, and '
                'so on down to the last item alone.',
    'menu-print': 'Keep a list and offer a menu of four choices (add, remove, show, exit) until the user chooses to exit.',
    'ncert-menu': 'Keep a list of numbers and offer a menu of ten choices: append a number, insert one at a position, '
                  'append a list typed on one line, change the number at a position, delete by position, delete by '
                  'value, sort up, sort down, show the list, and exit.',
    'cubes': 'Read numbers typed on one line and print those that are equal to the sum of the cubes of their digits.',
    'rise': 'Read a week\'s sales typed on one line and print the length of the longest run of days on which the sales '
            'went up, day after day.',
}
ANSWERS = {
    'stats': '`big` and `small` start at the **first item** (not at 0), so the program also works for numbers that are all '
             'negative. One loop does the three jobs.',
    'search': '`break` stops the loop at the first match; `pos = -1` before the loop means "not found yet".',
    'frequency': '`seen` remembers the sizes already printed, so each size is printed once, in the order first met: '
                 'start empty, loop, append only what is not yet there.',
    'common': 'Start empty, loop over one list, append the items that are `in` the other.',
    'two-lists': 'Two lists built in one loop; `elif` leaves 0 out of both.',
    'second': '`big` and `second` start from the first **two** numbers, the larger in `big`. For 9, 3, 5 the second '
              'largest is 5.',
    'second-wrong': 'For 9, 3, 5 it prints 9: `second` starts at 9, and no later number is greater than 9, so it never '
                    'changes. A second largest equal to the largest is wrong whenever the largest comes first.',
    'repeated': 'The same pattern as Program 3: start empty, loop, append only what is not yet in `seen`.',
    'remove-all': 'A new list of the items to keep: never remove items from the list you are looping over (13.6).',
    'swap': '`range(0, len(items) - 1, 2)` gives 0, 2, 4 …; the `- 1` keeps `i + 1` inside the list when the count is '
            'odd. `a, b = b, a` swaps two items in one line (Chapter 8).',
    'even': '`range(0, len(items), 2)` would give the even positions directly; the program shows the test `i % 2 == 0`.',
    'zeros': 'The other numbers keep their order in `others`; `[0] * zeros` makes the zeros, which `+` puts at the end.',
    'divisible': 'Both tests in one decision with `and` (Chapter 8).',
    'smallest-pos': 'The loop runs over the positions from 1, because the position must be remembered; `<` keeps the '
                    'first of two equal smallest numbers.',
    'by-sorting': 'After `sort()`, the smallest is at position 0 and the largest at −1. Sorting changes the list; '
                  '`sorted(nums)` would keep it as typed.',
    'median': 'Sort first. With an odd count k, the middle position is `k // 2`; with an even count, the two middle '
              'positions are `k // 2 - 1` and `k // 2`. The mean of two numbers is a float, such as 10.5.',
    'ncert-1': 'The same count that `items.count(x)` gives, worked out with a loop.',
    'ncert-3': '"The largest so far", starting at the first number.',
    'ncert-7': '`insert()` never gives an error: a position past the end adds the item at the end.',
    'ncert-8a': 'The position is checked first (13.2); `pop()` gives back the item it removed.',
    'ncert-8b': '`in` is checked first, because `remove()` of a value that is not there is a `ValueError`.',
    'ncert-9': 'Two positions move towards each other, swapping as they go; the loop stops when they meet, so a list '
               'of odd length keeps its middle item.',
    'prefixes': 'A prefix of length i is `items[:i]`, for i from 1 to the length.',
    'suffixes': 'A suffix from position i is `items[i:]`.',
    'ncert-menu': 'One `if` or `elif` for each choice, and `break` for choice 10. Choices 4 and 5 check the position '
                  'first (13.2), choice 6 checks the value with `in` (13.5), because `remove()` of a value that is not '
                  'there is a `ValueError`. The `else` catches any other choice, and the menu comes again.',
    'cubes': 'The inner `while` takes the digits of `x` one by one: `d % 10` is the last digit, `d // 10` removes it '
             '(Chapter 10). 153 = 1 + 125 + 27.',
    'rise': '`run` counts the days of the current rise and goes back to 1 when the sales do not go up; `best` keeps the '
            'longest run so far.',
}


# ================================================================ O3: 13.1
def page_131():
    t = head('Online for 13.1: lists', 'section 13.1',
             'Why one list beats many names, items of every type, `list()` from a string and a `range()`, what a typed '
             'string gives, and when a list counts as `False`.')
    t += ('## Explained: One name instead of many\n\nThe book\'s cart had three items. Here are two more lists of the store, and what '
          'one name with `len()` and a loop does for each, however long the list is.\n\n')
    src = ('sizes = ["S", "M", "L", "XL"]\nprices = [499, 1299, 299, 349, 799]\nprint(len(sizes), len(prices))\n'
           'for p in prices:\n    print(p, end=" ")\nprint()\nprint("Total:", sum(prices))\n')
    ok(run(src) == '4 5\n499 1299 299 349 799 \nTotal: 3245\n')
    t += prog(src) + ('With separate names, `price1` to `price5`, the total would need all five names in one long line, '
                      'and a sixth price would need a new name and a changed program. The list needs no change.\n\n')
    tb, rs = table('', ['["Alice", 45, 48250.75, True]', 'len(["Alice", 45, 48250.75, True])', '[None, None]',
                        '["Cap", ["S", "M", "L"], 499][1]', 'len(["Cap", ["S", "M", "L"], 499])',
                        'type(["Cap", ["S", "M", "L"], 499][1])', '[1, 2, 3] == [3, 2, 1]', 'len([[]])'])
    ok(rs[4][1] == '3' and rs[6][1] == 'False' and rs[7][1] == '1')
    t += ('## Explained: Items of any type\n\nThe items of one list may be of different types, even lists and `None`. A list inside '
          'a list counts as one item. **The order matters**: two lists with the same items in another order are not '
          'equal. And `[[]]` is not empty: it holds one item, the empty list.\n\n' + tb)
    tb, rs = table('', ['list("Cap")', 'list("12 5")', 'list("")', 'list(range(5))', 'list(range(2, 11, 2))',
                        'list(range(5, 0, -1))', 'list([4, 5])', 'list()', 'list(499)'])
    ok(rs[1] == ('value', "['1', '2', ' ', '5']") and rs[8][0] == 'error')
    t += ('## Explained: `list()` from a string and from a `range()`\n\n`list()` goes through what it is given, one piece at a time, '
          'and makes each piece an item. A string gives its **characters**; a `range()` gives its numbers; a list gives a '
          'new list with the same items (a copy, section 13.4). A number cannot be gone through, so `list(499)` is a '
          '`TypeError`.\n\n' + tb)
    src = 'line = input("Sizes: ")\nprint(list(line))\nprint(line.split())\n'
    out, _ = screen(src, ['S M L'])
    ok("['S', ' ', 'M', ' ', 'L']" in out and "['S', 'M', 'L']" in out)
    t += ('### A typed string gives characters, not numbers\n\n`input()` always gives a string. `list()` of it gives every '
          'character, spaces included; to get the words, use `split()` (section 13.9); to get numbers, `int()` of each '
          'word.\n\n' + prog(src, ['S M L']))
    tb, rs = table('', ['bool([])', 'bool([0])', 'bool([[]])', 'bool([None])', 'bool([""])', 'len([0])'])
    ok([r[1] for r in rs] == ['False', 'True', 'True', 'True', 'True', '1'])
    src = 'cart = []\nif cart:\n    print("Items:", len(cart))\nelse:\n    print("The cart is empty")\n'
    ok(run(src) == 'The cart is empty\n')
    t += further_box('## Beyond the syllabus: An empty list counts as `False`\n\nChapter 9 showed that `0`, `""` and '
                     '`None` count as `False` in a condition. So does the **empty list**. Every other list counts as '
                     '`True`, even one whose only item is 0, the empty string or the empty list: it has an item.\n\n'
                     + tb + prog(src) + '`if cart:` asks "does the cart have any item?". `if len(cart) > 0:` asks the '
                     'same, in more words, and is easier to read for a beginner; both are right.')
    t += ('## Compare: Lists in other languages\n\nA Java or C **array** has a fixed size, given when it is made, and one type for '
          'every item. The [Compare page](compare-lists-and-arrays.md) runs the same task in Python and Java.\n\n')
    write('more-13-1-lists.md', t)


# ================================================================ O4: 13.2
def positions_table(L):
    n = len(L)
    return ('| Item | ' + ' | '.join(c(repr(x)) for x in L) + ' |\n|---' + '|:-:' * n + '|\n'
            + '| Forward position | ' + ' | '.join(str(i) for i in range(n)) + ' |\n'
            + '| Backward position | ' + ' | '.join(str(i - n) for i in range(n)) + ' |\n\n')


def page_132():
    t = head('Online for 13.2: positions and slices', 'section 13.2',
             'Positions both ways on three more lists, the flowcharts of checking a position, slices with every kind of '
             'start, stop and step (NCERT\'s too), and why lists, strings and tuples behave alike.')
    lists = [('sizes', ['S', 'M', 'L', 'XL']), ('sales', [12, 7, 15, 9, 15, 4, 11]), ('wish', ['Cap', 'Belt', 'Jeans'])]
    t += '## Practice: Positions both ways\n\n'
    for name, L in lists:
        t += f'`{name} = {L!r}`\n\n' + positions_table(L)
    tb, rs = table('sizes = ["S", "M", "L", "XL"]',
                   ['sizes[0]', 'sizes[3]', 'sizes[-1]', 'sizes[-4]', 'sizes[len(sizes) - 1]', 'sizes[1 + 1]',
                    'sizes[4]', 'sizes[-5]', 'sizes[1.0]', 'sizes["1"]', '[][0]'])
    ok(rs[6] == ('error', 'IndexError: list index out of range'))
    ok(rs[8] == ('error', 'TypeError: list indices must be integers or slices, not float'))
    t += ('## Explained: Positions that work and positions that do not\n\nA position may be any expression that gives a whole '
          'number. The positions of a list of n items are 0 to n − 1 and −1 to −n; any other whole number is an '
          '`IndexError`, and anything that is not a whole number (a float, a string) is a `TypeError`.\n\n' + tb)
    t += flows(['position3', 'check-position'], '', heading='## Flowcharts: the two programs of this section')
    L = ['Red', 'Green', 'Blue', 'Cyan', 'Magenta', 'Yellow', 'Black']
    tb, rs = table(f'list1 = {L!r}', ['list1[2:6]', 'list1[2:20]', 'list1[7:2]', 'list1[:5]', 'list1[0:6:2]',
                                     'list1[-6:-2]', 'list1[::2]', 'list1[::-1]', 'list1[-1:-4:-1]', 'list1[5:2:-1]'])
    ok(rs[1][1] == "['Blue', 'Cyan', 'Magenta', 'Yellow', 'Black']" and rs[2][1] == '[]')
    t += ('## Practice: Slices on more lists\n\nNCERT\'s list of colours (section 9.2.4 of its book), with every kind of slice. '
          'Read each as: start at `start`, take items **up to but not including** `stop`, moving by `step`.\n\n'
          f'`list1 = {L!r}`\n\n' + positions_table(L) + tb +
          '`list1[2:20]`: a stop past the end is no error; the slice ends at the end. `list1[7:2]`: with a step of +1 the '
          'slice moves right, and position 2 is to the left of 7, so nothing is taken: the **empty list**, no error. '
          'With a negative step the slice moves left, so the start must be to the right of the stop (`list1[5:2:-1]`).\n\n')
    tb, rs = table('sales = [12, 7, 15, 9, 15, 4, 11]', ['sales[3]', 'sales[3:4]', 'type(sales[3])', 'type(sales[3:4])',
                                                         'sales[100:]', 'sales[2:2]'])
    ok(rs[1][1] == '[9]' and rs[4][1] == '[]')
    t += ('### A position gives an item; a slice gives a list\n\nEven a slice of one item is a list, and a slice that takes '
          'nothing is the empty list. A slice never gives an `IndexError`.\n\n' + tb)
    tb, rs = table('', ['"Cap"[0]', '["Cap"][0]', '"Cap"[1:]', '["C", "a", "p"][1:]', 'len("Cap")', 'len(["Cap"])',
                        '"a" in "Cap"', '"a" in ["Cap"]'])
    ok(rs[7][1] == 'False')
    L = list(range(10, 101, 10))
    tn, rs = table(f'L = {L!r}', ['L[7::-2]', 'L[8:2:-2]', 'L[::-2]', 'L[::-1]', 'L[2:8:-2]', 'L[-1:-4:-1]'])
    ok([r[1] for r in rs[:3]] == ['[80, 60, 40, 20]', '[90, 70, 50]', '[100, 80, 60, 40, 20]'] and rs[4][1] == '[]')
    t += ('## Explained: Negative steps on a list\n\nWith a negative step a slice moves **left**: it starts at `start` '
          'and takes every step-th item going backwards, up to but not including `stop`. Without a start it begins at '
          'the **last** item; without a stop it goes on to the **first**. The figure of section 13.2, in colour: each '
          'slice has its own colour, the boxes are the items it takes, and the dotted box is the stop, which is never '
          'taken.\n\n'
          '![The list L of ten numbers with its forward and backward positions; under it the items taken by L[7::-2], '
          'L[8:2:-2] and L[::-2], each in its own colour, with arrows going left](../../assets/images/ch13/'
          'c13-col-negstep.png){ width="720" }\n\n' + tn +
          '`L[2:8:-2]` is the empty list: moving left from position 2, position 8 is never reached. With a negative step '
          'the start must be to the right of the stop.\n\n')
    t += ('## Explained: Strings and lists, the same tools\n\nLists, strings and tuples (Chapter 14) are all **sequences**: '
          'positions, slices, `len()`, `in`, `+`, `*` and the `for` loop work on each in the same way. The differences '
          'come from what the items are: a string\'s items are characters, a list\'s items are whole values.\n\n' + tb)
    write('more-13-2-positions-and-slices.md', t)


# ================================================================ O5: 13.3
def page_133():
    t = head('Online for 13.3: a list can change', 'section 13.3',
             'New values and `del` on more lists, step by step; `del` with a step and `del` of the whole name; and, '
             'sometimes asked, changing a whole slice.')
    src = 'sizes = ["S", "M", "L"]\nsizes[0] = "XS"\nsizes[-1] = "XL"\nsizes[1] = sizes[1] + "+"\nsizes[3] = "XXL"\n'
    tb, rows, err = state_table(src, ['sizes'])
    ok(err == 'IndexError: list assignment index out of range')
    t += ('## Practice: New values, line by line\n\n`L[i] = value` changes the item at position `i`; the list keeps its length. A '
          'position that does not exist cannot be given a value: to add an item, use `append()` or `insert()` (section '
          '13.7).\n\n' + tb + f'Note the message: `{err}`. Reading a missing position says "list index out of range"; '
          'assigning to one says "list **assignment** index out of range".\n\n')
    src = ('stock = [5, 0, 8, 0, 7, 3]\ndel stock[0]\ndel stock[-1]\ndel stock[1:3]\ndel stock[:]\n')
    tb, rows, err = state_table(src, ['stock'])
    ok(rows[-1][1][0] == '[]' and not err)
    t += ('## Practice: `del`, line by line\n\nAfter each delete, the later items move one place left. `del stock[:]` removes every '
          'item: the list is still there, empty (as `clear()` does, section 13.7).\n\n' + tb)
    my = list(range(1, 11))
    src = f'myList = {my!r}\ndel myList[::2]\n'
    tb, rows, err = state_table(src, ['myList'])
    ok(rows[-1][1][0] == '[2, 4, 6, 8, 10]')
    t += ('## Explained: `del` with a step\n\n*NCERT exercise 4(c), in our words.* `myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`. What '
          'is `myList` after `del myList[::2]`?\n\n' + tb +
          '**Answer.** `[2, 4, 6, 8, 10]`. The slice `myList[::2]` is the items at positions 0, 2, 4, 6, 8: the numbers 1, '
          '3, 5, 7, 9. `del` removes exactly those, and the even numbers stay.\n\n')
    src = 'cart = ["Cap"]\ndel cart\nprint(cart)\n'
    out, err = screen(src)
    ok(err == "NameError: name 'cart' is not defined")
    t += ('## Explained: `del` of the whole name\n\n`del cart[0]` removes an item; `del cart` removes the **name** `cart`. After it, '
          'the name does not exist, and using it is a `NameError`, as for a name never given a value (Chapter 11).\n\n'
          + prog(src) + '`del cart[:]` and `cart.clear()` leave an empty list named `cart`; `del cart` leaves no name at '
          'all.\n\n')
    box = ('## Sometimes asked: Changing a slice\n\nA slice can stand on the left of `=`. The items of that slice are **replaced** by the '
           'items on the right, which may be more or fewer: the list grows or shrinks. The right side must be something '
           'that can be gone through item by item, such as a list or a string.\n\n')
    for setup, line in [('m = [10, 20, 30, 40]', 'm[2:3] = []'), ('a = [1, 2, 3]', 'a[1:1] = [4]'),
                        ('a = [1, 2, 3]', 'a[0:2] = [7, 8, 9]'), ('L = [1, 2]', 'L[10:20] = "ab"'),
                        ('a = [1, 2, 3]', 'a[1:2] = 4')]:
        name = setup.split()[0]
        tb2, rows, err = state_table(setup + '\n' + line + '\n', [name])
        box += tb2
    msg = states('a = [1, 2, 3]\na[1:2] = 4\n', ['a'])[1]
    ok(msg.startswith('TypeError'))
    box += ('Reading the tables: `m[2:3] = []` replaces one item by none, so it removes the 30 (as `del m[2]` would). '
            '`a[1:1]` is an empty slice just before position 1, so `a[1:1] = [4]` inserts 4 there and removes nothing. '
            '`a[0:2] = [7, 8, 9]` replaces two items by three. `L[10:20]` starts past the end, so the characters of '
            f'`"ab"` are added at the end. `a[1:2] = 4`: a number cannot be gone through; Python 3.12 says `{msg}`.\n\n'
            '*A question from older school papers:* `my_lst = [3, 6, 9, 12]`, then `my_lst[2:3] = []`; what is '
            f'`my_lst`? **Answer.** `{val("[3, 6, 9, 12][:2] + [3, 6, 9, 12][3:]")}`: the item at position 2 is '
            'removed.\n\n')
    ok(val('[3, 6, 9, 12][:2] + [3, 6, 9, 12][3:]') == '[3, 6, 12]')
    ok(run('my_lst = [3, 6, 9, 12]\nmy_lst[2:3] = []\nprint(my_lst)\n') == '[3, 6, 12]\n')
    t += sometimes_box(box)
    write('more-13-3-changing-a-list.md', t)


# ================================================================ O6: 13.4
def page_134():
    t = head('Online for 13.4: two names and copies', 'section 13.4',
             'One list with two names against a copy, on more programs; how a list is kept in memory; `a * 3` against '
             '`[a, a, a]`; and every way to copy.')
    t += ('## See it: Two names or a copy?\n\nThe interactive page [Two names or a copy?](see-it-two-names-or-a-copy.md) '
          'steps through short programs and draws the names and the lists after every line.\n\n')
    src = ('prices = [499, 1299]\nsale = prices\nsale[0] = 449\nkept = prices[:]\nkept[1] = 999\nprices.append(299)\n')
    tb, rows, err = state_table(src, ['prices', 'sale', 'kept'])
    ok(rows[-1][1] == ['[449, 1299, 299]', '[449, 1299, 299]', '[449, 999]'])
    t += ('## Practice: Two names and a copy, line by line\n\n`sale = prices` gives the list a second name; `kept = prices[:]` '
          'makes a new list. Watch which names show each change.\n\n' + tb +
          'Line 3 changes the one list through the name `sale`, so `prices` shows 449 too. Line 5 changes only the copy. '
          'Line 6 changes the list that `prices` and `sale` both name; the copy, made at line 4, does not get the 299.\n\n')
    tb, rs = table('cart = ["T-shirt", "Jeans"]\nwish = cart\ncopy1 = cart[:]\ncopy2 = list(cart)\ncopy3 = cart.copy()',
                   ['wish is cart', 'copy1 is cart', 'copy2 is cart', 'copy3 is cart', 'copy1 == cart',
                    'copy1 is copy2'])
    ok([r[1] for r in rs] == ['True', 'False', 'False', 'False', 'True', 'False'])
    t += ('## Explained: Three ways to copy, and one that is not a copy\n\n`cart[:]`, `list(cart)` and `cart.copy()` each make a '
          '**new** list with the same items; `wish = cart` makes none.\n\n' + tb +
          'NCERT shows a fourth way, `copy.copy(cart)`, which needs the module `copy` (`import copy`); modules come in '
          'Chapter 16, and the three ways above do the same job without one.\n\n')
    box = ('## Beyond the syllabus: How a list is kept in memory\n\nA list does not hold its items inside itself as boxes of values. Each '
           'position of the list holds a **reference**: an arrow to a value kept elsewhere in memory. The list '
           '`[499, "Cap"]` is two arrows: position 0 to the number 499, position 1 to the string `"Cap"`.\n\n'
           '![A list of two positions, each an arrow to its value; two names tied to the same list; a copy with its own '
           'positions pointing to the same values](../../assets/images/ch13/c13-col-memory.png){ width="640" }\n\n'
           '*The names `cart` and `wish` are tied to one list. The copy `cart[:]` is a new list with its own positions; '
           'its arrows point to the same values, which is safe, because a number or a string cannot change.*\n\n'
           'This explains two facts of the chapter. **A list can hold any type**: an arrow can point to any value. And '
           '**`L[i] = x` changes the list but not the old value**: it turns the arrow at position `i` to point to `x`. '
           'Some books ask "what does a list store?": the answer is "references to its items (objects)".\n\n')
    memory = further_box(box)
    src = ('a = [1, 2, 3]\nb = a * 3\nc = [a, a, a]\nprint(len(b), len(c))\na[0] = 9\nprint(b)\nprint(c)\n')
    out = run(src)
    ok(out == '9 3\n[1, 2, 3, 1, 2, 3, 1, 2, 3]\n[[9, 2, 3], [9, 2, 3], [9, 2, 3]]\n')
    t += ('## Explained: One list three times, or three lists?\n\n`a * 3` and `[a, a, a]` look alike and are not. `a * 3` is a **new** list of the **items** of `a`, '
          'three times over: 9 items. `[a, a, a]` is a list of 3 items, and each item is **the list `a` itself**: the '
          'same list three times. A change to `a` shows three times in `c`, and not at all in `b`.\n\n' + prog(src) +
          '*Predict first.* With `a = ["S"]`, what do `a * 2` and `[a] * 2` give, and what does each show after '
          f'`a.append("M")`? **Answer.** `a * 2` is `{val(chr(91) + chr(34) + "S" + chr(34) + "] * 2")}`, a new list of '
          'strings, and stays so. `[a] * 2` is `[[\'S\'], [\'S\']]`, the same list twice, and after the append it shows '
          f'`{run("a = [chr(83)]" + chr(10) + "x = [a] * 2" + chr(10) + "a.append(chr(77))" + chr(10) + "print(x)" + chr(10)).strip()}`.\n\n')
    ok(run('a = ["S"]\nx = [a] * 2\na.append("M")\nprint(x)\n') == "[['S', 'M'], ['S', 'M']]\n")
    src = 'grid = [[0] * 3] * 2\ngrid[0][0] = 5\nprint(grid)\n'
    ok(run(src) == '[[5, 0, 0], [5, 0, 0]]\n')
    src2 = 'grid = []\nfor r in range(2):\n    grid.append([0] * 3)\ngrid[0][0] = 5\nprint(grid)\n'
    ok(run(src2) == '[[5, 0, 0], [0, 0, 0]]\n')
    t += three_parts('thinking that `[[0] * 3] * 2` makes a table of two rows',
                     '`grid = [[0] * 3] * 2` makes two separate rows of three zeros.',
                     '`* 2` repeats the **item**, which is one list: both rows are the same row. Changing `grid[0][0]` '
                     'changes "both":',
                     'build each row on its own, in a loop: `grid.append([0] * 3)` makes a new row every time.')
    t += prog(src) + prog(src2, label='The right form')
    t += memory
    write('more-13-4-names-and-copies.md', t)


# ================================================================ O8: 13.5
def page_135():
    t = head('Online for 13.5: operations on lists', 'section 13.5',
             '`+`, `*`, `in` and `not in` with every kind of value, and the message of each error; `+=` with a string, '
             'a range and a number; and, sometimes asked, comparing two lists.')
    tb, rs = table('cart = ["Jeans"]', ['cart + ["Cap"]', 'cart + ["Cap", "Belt"]', 'cart + []', 'cart + [["Cap"]]',
                                        'cart + "Cap"', 'cart + ("Cap",)', '[1] + [2] + [3]', 'cart + 5'])
    ok(rs[4] == ('error', 'TypeError: can only concatenate list (not "str") to list'))
    t += ('## Practice: Concatenation, only a list joins a list\n\n`+` makes a **new** list: the items of the left list, then those of the '
          'right. Both sides must be lists.\n\n' + tb)
    tb, rs = table('', ['[0] * 4', '["S", "M"] * 3', '[1, 2] * 0', '[1, 2] * -1', '3 * [7]', '[1] * 2.5',
                        '[1] * [2]', 'len([[1, 2]] * 3)'])
    ok(rs[5] == ('error', "TypeError: can't multiply sequence by non-int of type 'float'"))
    t += ('## Practice: Repetition, a list and a whole number\n\nThe number may be on either side. 0 or a negative number gives the empty '
          'list; a float or a list is a `TypeError`.\n\n' + tb)
    tb, rs = table('cart = ["Jeans", "Cap"]\nmarks = [["Riya", 78], ["Aman", 85]]',
                   ['"Cap" in cart', '"cap" in cart', '"Ca" in cart', '["Cap"] in cart', '"Riya" in marks',
                    '["Riya", 78] in marks', '"Riya" in marks[0]', '78 not in marks[0]', '"" in cart'])
    ok(rs[4][1] == 'False' and rs[5][1] == 'True')
    t += ('## Practice: `in` and `not in`, whole items\n\n`in` compares the value with each **item** using `==`. Inside a nested '
          'list, the items are the rows: a name is not an item of `marks`, but it is an item of `marks[0]`.\n\n' + tb)
    src = 'cart = ["Jeans"]\ncart += ["Cap"]\ncart += "Ab"\ncart += range(2)\ncart += 5\n'
    tb, rows, err = state_table(src, ['cart'])
    ok(err == "TypeError: 'int' object is not iterable")
    t += ('## Explained: `+=` on a list\n\n`L += x` is the same as `L.extend(x)`: it goes through `x` item by item and adds each '
          'item, in place. So it takes a list, a string (each character) or a range (each number), but not a single '
          'number. (`L = L + x` is stricter: `x` must be a list.)\n\n' + tb)
    box = ('## Sometimes asked: Comparing two lists\n\nWith `==`, `<` and `>`. Two lists are **equal** when they have the same items in the same '
           'order. For `<` and `>`, Python compares them **item by item from the start**, as it compares two strings '
           'character by character (section 12.5): the **first** pair of items that differ decides. If one list runs '
           'out first, with all its items equal so far, the shorter list is the smaller.\n\n')
    tb, rs = table('', ['[1, 2] == [1, 2]', '[1, 2] == [2, 1]', '[1, 2] == [1.0, 2.0]', '[1, 2, 9] < [1, 3]',
                        '[1, 2] < [1, 2, 0]', '[] < [0]', '["Cap", 5] > ["Belt", 99]', '[2] > [1, 100, 100]',
                        '[1, "a"] < [1, 2]', '[1, "a"] == [1, 2]'])
    ok(rs[3][1] == 'True' and rs[4][1] == 'True' and rs[8][0] == 'error' and rs[9][1] == 'False')
    box += tb + ('`[1, 2, 9] < [1, 3]`: the first items are equal; the second items, 2 and 3, differ, and 2 < 3 decides; '
                 'the 9 is never looked at. `[1, 2] == [1.0, 2.0]` is `True`, because `1 == 1.0`. '
                 '`[1, "a"] < [1, 2]` is a `TypeError`: the first different pair is a string and a number, which cannot '
                 'be ordered; but `==` between them is simply `False`.\n\n')
    t += sometimes_box(box)
    write('more-13-5-operations.md', t)


# ================================================================ O9: 13.6
def page_136():
    t = head('Online for 13.6: traversing a list', 'section 13.6',
             'The flowcharts of the section\'s programs, the removing-while-looping mistake line by line, and two right '
             'ways.')
    rows = '| Position the loop is at | `x` | `stock` after this iteration |\n|:-:|:-:|---|\n'
    p = ('stock = [5, 0, 0, 7]\n_i = 0\nfor x in stock:\n    if x == 0:\n        stock.remove(x)\n'
         '    print(_i, x, stock)\n    _i = _i + 1\n')
    out = run(p).strip().split('\n')
    for ln in out:
        i, x, rest = ln.split(' ', 2)
        rows += f'| {i} | {x} | `{rest}` |\n'
    ok(len(out) == 3 and out[-1].endswith('[5, 0, 7]'))
    t += ('## Explained: The removing mistake, iteration by iteration\n\nA `for` loop over a list keeps a hidden position: 0, then 1, '
          'then 2, and so on, until the position reaches the length of the list, **as the list is now**. Removing an '
          'item moves the later ones left, under the loop\'s feet.\n\n' + rows + '\n'
          'The loop runs only three times on a list that had four items: at position 1 the first 0 is removed, the second '
          '0 moves to position 1, and the loop goes on to position 2, the 7. Then position 3 is past the end of the '
          'three-item list, and the loop ends.\n\n')
    r1 = 'stock = [5, 0, 0, 7]\nfor x in stock[:]:\n    if x == 0:\n        stock.remove(x)\nprint(stock)\n'
    r2 = 'stock = [5, 0, 0, 7]\nkept = []\nfor x in stock:\n    if x != 0:\n        kept.append(x)\nstock = kept\nprint(stock)\n'
    r3 = 'stock = [5, 0, 0, 7]\nwhile 0 in stock:\n    stock.remove(0)\nprint(stock)\n'
    for r in (r1, r2, r3):
        ok(run(r) == '[5, 7]\n')
    t += ('## Explained: Three right ways\n\n**Loop over a copy.** `stock[:]` is a new list; the loop walks through the copy while '
          '`remove()` changes the original.\n\n' + prog(r1) +
          '**Build a new list of the items to keep** (start empty, loop, append; section 13.10). This never changes the '
          'list being walked through.\n\n' + prog(r2) +
          '**Remove while there is something to remove.** `0 in stock` is asked again before each removal.\n\n' + prog(r3))
    t += flows(['by-item', 'by-position', 'with-while', 'read-count', 'read-until-empty', 'removing'], '',
               heading='## Flowcharts: the six programs of this section')
    write('more-13-6-traversing.md', t)


# ================================================================ O10: 13.7
def page_137():
    t = head('Online for 13.7: functions and methods for lists', 'section 13.7',
             'Every function and method of the syllabus on more lists, with what each gives back; `insert()` at every '
             'kind of position; sorting strings; and two traps.')
    t += ('## See it: List lab\n\nThe interactive [List lab](see-it-list-lab.md) applies any method to a list of your '
          'choice and shows the list before and after, what came back, and any error.\n\n')
    tb, rs = table('wish = ["Cap", "Belt", "Jeans"]\nnums = [3, -2, 8.5, 0]',
                   ['len(wish)', 'max(wish)', 'min(wish)', 'sorted(wish)', 'sorted(wish, reverse=True)', 'len(nums)',
                    'max(nums)', 'min(nums)', 'sum(nums)', 'sorted(nums)', 'sum(wish)', 'max([])', 'sum([])', 'max([7])'])
    ok(rs[10][0] == 'error' and rs[11] == ('error', 'ValueError: max() iterable argument is empty') and rs[12][1] == '0')
    t += ('## Practice: The functions on more lists\n\nNone of them changes the list. `sum()` adds numbers only (and gives 0 for '
          'the empty list); `max()` and `min()` need at least one item.\n\n' + tb)
    t += ('## Explained: Each method, step by step\n\nEach table starts from the list in its first line and shows the list '
          'after every line, and what the line gave back. The two figures of section 13.7 come first, larger.\n\n'
          '![pop(2), remove(2) and del L[2] on the list [5, 2, 9, 2]: by position or by value, and what each gives '
          'back](../../assets/images/ch13/c13-pop-remove-del-v5-2.png){ width="720" }\n\n'
          '*By position or by value: `pop(2)` and `del L[2]` remove the item at position 2 (the 9); `remove(2)` removes '
          'the first item equal to 2. Only `pop()` gives the item back.*\n\n'
          '![r = s.sort() and t = sorted(s): one list sorted in place and None given back, against a new sorted list '
          'with s unchanged](../../assets/images/ch13/c13-sort-sorted-v5-2.png){ width="720" }\n\n'
          '*`s.sort()` sorts the one list in place and gives back `None`; `sorted(s)` leaves `s` as it was and gives '
          'back a new sorted list.*\n\n')
    for src in ['c = ["T-shirt", "Jeans"]\nr = c.append("Cap")\nr = c.append(["Belt", "Socks"])\nr = c.extend(["Belt"])\nr = c.extend("ab")',
                'c = ["T-shirt", "Jeans", "Cap", "Jeans"]\nr = c.remove("Jeans")\nr = c.pop(0)\nr = c.pop()\nr = c.pop(5)',
                's = [12, 7, 15, 9, 15]\nr = s.count(15)\nr = s.index(15)\nr = s.index(15, 3)\nr = s.reverse()\nr = s.sort()\nr = s.sort(reverse=True)\nr = s.clear()']:
        tb, rows, err = state_table(src, [src[0], 'r'])
        t += tb
    ok(states('c = [1]\nr = c.pop(5)\n', ['c'])[1] == 'IndexError: pop index out of range')
    t += ('`s.index(15, 3)` starts looking at position 3, so it finds the second 15, at position 4 (a second argument '
          'is sometimes asked). `pop(5)` on a two-item list is an `IndexError`.\n\n')
    rows = '| Call | `L` after it |\n|---|---|\n'
    for call in ['L.insert(0, "x")', 'L.insert(2, "x")', 'L.insert(3, "x")', 'L.insert(99, "x")', 'L.insert(-1, "x")',
                 'L.insert(-3, "x")', 'L.insert(-99, "x")']:
        r = run(f'L = ["a", "b", "c"]\n{call}\nprint(L)\n').strip()
        rows += f'| {c(call)} | {c(r)} |\n'
    ok(run('L = ["a", "b", "c"]\nL.insert(-1, "x")\nprint(L)\n') == "['a', 'b', 'x', 'c']\n")
    t += ('## Explained: `insert()` at every kind of position\n\nEach row starts from `L = ["a", "b", "c"]`. The new item goes **before** '
          'the item now at that position; a position past the end adds it at the end, and one before the start puts it '
          'first. `insert()` never gives an error for its position.\n\n' + rows + '\n')
    tb, rs = table('', ['sorted(["cap", "Belt", "jeans", "Apron"])', 'sorted(["10", "9", "100"])', 'sorted([10, 9, 100])',
                        'sorted(["b", "a"], reverse=True)', 'sorted("Lists")', 'sorted([True, False, 1, 0])'])
    ok(rs[1][1] == "['10', '100', '9']")
    t += ('## Explained: Sorting strings\n\nStrings are sorted character by character by their codes (section 12.5): capitals '
          'before small letters, and digits before both. So the strings `"10"`, `"100"` and `"9"` sort as words, not as '
          'numbers: `"1"` comes before `"9"`. Turn them into numbers first to sort them as numbers.\n\n' + tb)
    t += ('## Common mistakes: two traps of methods that give back `None`\n\nA method that changes the list in place '
          '(`append()`, `sort()`, `reverse()` and the others of section 13.7) gives back `None`. Using what it gives back '
          'as if it were the list is the trap in both programs below.\n\n')
    src = 'L1 = [1, 3, 5]\nprint(L1 == L1.reverse())\nprint(L1)\n'
    out = run(src)
    ok(out == 'False\n[5, 3, 1]\n')
    t += three_parts('thinking that `L1 == L1.reverse()` compares a list with its reverse',
                     '`print(L1 == L1.reverse())` prints whether `L1` reads the same backwards.',
                     '`L1.reverse()` reverses `L1` in place and gives back `None`, so the comparison is `L1 == None`: '
                     'always `False`. And `L1` has been reversed on the way.',
                     '`L1 == L1[::-1]` compares the list with a reversed **copy** and leaves `L1` as it was.')
    t += ('*Based on a question of an older school paper.*\n\n' + prog(src) +
          f'With the right form: `[1, 3, 1] == [1, 3, 1][::-1]` is `{val("[1, 3, 1] == [1, 3, 1][::-1]")}`.\n\n')
    src = 'a = [3, 1, 2]\nb = a.sort() + [10]\n'
    out, err = screen(src)
    ok(err == "TypeError: unsupported operand type(s) for +: 'NoneType' and 'list'")
    t += three_parts('thinking that a method that changes the list can be used in an expression',
                     '`a.sort() + [10]` gives the sorted list with 10 at the end.',
                     '`a.sort()` gives back `None`, and `None + [10]` cannot be worked out:',
                     'sort first, then use the list: `a.sort()` on its own line, then `b = a + [10]`; or in one line '
                     '`b = sorted(a) + [10]`, because `sorted()` gives back a list.')
    t += code(numbered(src), 'text') + f'\n*What Python says:* `{err}` (on line 2).\n\n'
    write('more-13-7-functions-and-methods.md', t)


# ================================================================ O12: 13.8
def page_138():
    t = head('Online for 13.8: nested lists', 'section 13.8',
             'The flowcharts of the section\'s programs, rows of different lengths on more lists, and a student\'s '
             'record, every position worked out.')
    marks = [['Riya', 78, 91], ['Aman', 85, 67], ['Sara', 92, 88]]
    tb, rs = table(f'marks = {marks!r}', ['marks[0]', 'marks[0][0]', 'marks[-1][-1]', 'marks[1][1:]', 'marks[2][0][0]',
                                         'len(marks[1])', 'marks[1][0] + "!"',
                                         'marks[3][0]', 'marks[0][3]'])
    ok(rs[4][1] == "'S'" and rs[7][0] == 'error')
    t += ('## Practice: Positions in a table\n\nThe first position picks the row, the second the item in that row. A third position '
          'goes on into the item, if it is a string or a list: `marks[2][0][0]` is the first character of the name in '
          'row 2.\n\n' + tb)
    sizes = [['S', 'M'], ['S', 'M', 'L', 'XL'], ['M']]
    src = f'sizes = {sizes!r}\nfor row in sizes:\n    print(len(row), row)\n'
    ok(run(src) == "2 ['S', 'M']\n4 ['S', 'M', 'L', 'XL']\n1 ['M']\n")
    t += ('## Explained: Rows of different lengths\n\nA loop `for x in row` takes each row\'s own length, so it works on any '
          'table.\n\n' + prog(src))
    bad = f'sizes = {sizes!r}\nfor row in sizes:\n    for j in range(4):\n        print(row[j], end=" ")\n    print()\n'
    out, err = screen(bad)
    ok(err == 'IndexError: list index out of range')
    good = f'sizes = {sizes!r}\nfor row in sizes:\n    for j in range(len(row)):\n        print(row[j], end=" ")\n    print()\n'
    t += ('A loop over a fixed `range(4)` assumes every row has 4 items, and stops at the first shorter row:\n\n' + prog(bad) +
          'With `range(len(row))`, each row uses its own length:\n\n' + prog(good))
    rec = ['Raman', 'A-36', [56, 98, 99, 72, 69], 78.8]
    tb, rs = table(f'stRecord = {rec!r}', ['stRecord[0]', 'stRecord[2]', 'stRecord[2][4]', 'stRecord[2][-1]',
                                          'max(stRecord[2])', 'sum(stRecord[2]) / len(stRecord[2])', 'len(stRecord)',
                                          'stRecord[1][2:]'])
    ok(rs[2][1] == '69' and rs[4][1] == '99' and rs[6][1] == '4')
    t += ('## Practice: A student\'s record\n\nNCERT\'s record of a student (its exercise 7, in our words): the name, the roll '
          'number, the marks of five subjects as a list, and the percentage.\n\n' + tb +
          '`stRecord[0] = "Raghav"` changes the name in place; `stRecord[2][0] = 60` changes the first mark, inside the '
          'inner list.\n\n')
    t += flows(['row-totals', 'print-table'], 'A loop inside a loop is drawn as one loop inside the other: the inner '
               'loop\'s arrow back stays inside the outer one. ', heading='## Flowcharts: the two programs of this section')
    write('more-13-8-nested-lists.md', t)


# ================================================================ O13: 13.9
def page_139():
    t = head('Online for 13.9: from a string to a list and back', 'section 13.9',
             'The flowcharts of the section\'s programs, `split()` and `join()` on more strings, and why this book does '
             'not read lists with `eval()`.')
    tb, rs = table('', ['"TSH BLU M".split()', '"  TSH\\tBLU\\nM  ".split()', '"TSH-BLU-M".split("-")', '"a--b".split("-")',
                        '"-a-".split("-")', '"".split()', '"".split("-")', '"12,7,15".split(",")', '"12, 7, 15".split(",")',
                        '"one".split()'])
    ok(rs[5][1] == '[]' and rs[6][1] == "['']" and rs[8][1] == "['12', ' 7', ' 15']")
    t += ('## Practice: `split()` on more strings\n\nWith nothing in the brackets, `split()` cuts at any white space (spaces, tabs, '
          'new lines) and never gives empty pieces. With a separator, it cuts at **each** separator, so two separators '
          'in a row, or one at an end, give an empty piece `\'\'`. The spaces after the commas of `"12, 7, 15"` stay in '
          'the pieces; `int(" 7")` still works, because `int()` ignores spaces at the ends.\n\n' + tb)
    tb, rs = table('parts = ["TSH", "BLU", "M"]', ['"-".join(parts)', '"".join(parts)', '", ".join(parts)',
                                                  '"-".join(["TSH"])', '"-".join([])', '"-".join("ABC")',
                                                  '"-".join([1, 2])', '"-".join(["1", "2"])'])
    ok(rs[3][1] == "'TSH'" and rs[4][1] == "''" and rs[6][0] == 'error')
    t += ('## Practice: `join()` on more lists\n\nThe glue goes **between** the pieces: one piece gives no glue at all, and the empty '
          'list gives the empty string. A string can be joined too, character by character. Every piece must be a '
          'string.\n\n' + tb)
    src = 'nums = [2026, 12, 4]\nparts = []\nfor n in nums:\n    parts.append(str(n))\nprint("-".join(parts))\n'
    ok(run(src) == '2026-12-4\n')
    t += '### Joining numbers\n\nTurn each number into a string first, with `str()` in a loop:\n\n' + prog(src)
    t += ('## Explained: Why this book never uses `eval(input())`\n\nSome books read a whole list in one line with '
          '`eval(input())`: the user types `[12, 7, 15]` and gets a list. But `eval()` **runs whatever is typed** as '
          'Python, so a user could type a command instead of a list, and the program would carry it out. This book reads '
          'a list the safe way of section 13.9: `split()` the line, then `int()` of each word.\n\n')
    t += flows(['sales-line', 'longest'], '', heading='## Flowcharts: the two programs of this section')
    write('more-13-9-string-to-list.md', t)


# ================================================================ O14: 13.10 (book v8, plan v7-1 O-A, O-D)
NOW_PRINTED = [  # online programs of v5 that book v8 prints as questions: a pointer, not a second copy (rule 6.37)
    ('The second largest number (and the trap of starting both at the first number)', 18),
    ('The median of a list (NCERT problem 5)', 19), ('Remove the repeated items of a list (NCERT problem 6)', 20),
    ('The items at even positions', 17), ('NCERT problem 7: insert an item at a position', 21),
    ('NCERT problem 8: delete an item by its position and by its value', 22),
    ('NCERT problem 9: reverse a list in place', 23)]


def second_largest_trace(nums):
    """W4 of the book: the trace of second_largest.py, made by running its steps."""
    big, second = (nums[0], nums[1]) if nums[0] > nums[1] else (nums[1], nums[0])
    rows = [('Start', '–', big, second, 'The larger of the first two is `big`, the other `second`')]
    for k, n in enumerate(nums[2:], 1):
        if n > big:
            second, big, what = big, n, f'`{n} > big`: the old `big` becomes `second`, {n} becomes `big`'
        elif n > second:
            second, what = n, f'`{n} > second`: `second` becomes {n}'
        else:
            what = 'Neither: nothing changes'
        rows.append((f'Turn {k}', n, big, second, what))
    return rows


def page_1310():
    t = head('Online for 13.10: programs with lists', 'section 13.10',
             'The flowcharts of the five programs of the section and of the menu program; NCERT\'s menu-driven program '
             'in full; more programs, each with its flowchart and runs; and how Java and C keep arrays.')
    t += ('**How the programs read a list.** The programs below that read numbers start with the four lines of '
          '`sales_line.py` (section 13.9): read the line, start an empty list, and for each word of the line append its '
          '`int()`. Programs that read words use `input(...).split()` alone.\n\n')
    t += flows(['stats', 'search', 'frequency', 'common', 'two-lists', 'menu-print'], '',
               heading='## Flowcharts: the five programs of this section and the menu program')
    items = F.items()
    t += ('## In NCERT: The full menu-driven program\n\nNCERT\'s chapter on lists ends with its Program 9-3: a menu of '
          '**ten choices**, nine operations on one list and *Exit*. Here it is in this book\'s way: the choice is kept as '
          'a string (`"1"`), a number is read with `int(input())`, a list of numbers typed on one line is read with '
          '`split()` (section 13.9; NCERT uses `eval()`, which this book never does), and a position is checked before it '
          'is used. The shape is the one of `menu.py`: `while True`, one `if` or `elif` for each choice, and `break` for '
          '*Exit*.\n\n')
    wide = render(items['ncert-menu'], 'In NCERT, Program 9-3 in this book\'s way', PROBLEMS['ncert-menu'],
                  ANSWERS['ncert-menu'], level='###')
    ok(wide.count('c13-web-ncert-menu-path.png){ width="480" }') == 1)
    t += wide.replace('c13-web-ncert-menu-path.png){ width="480" }', 'c13-web-ncert-menu-path.png){ width="800" }')  # twice as wide as the others
    ok(F.run_py(items['ncert-menu'].program, ['9', '10'])[0].endswith('[10, 20, 30]\n' + F.run_py(
        items['ncert-menu'].program, ['10'])[0]))
    t += ('## Practice: More programs\n\nEach is a pattern of the chapter: "the largest so far", "start empty, loop, '
          'append", or a loop over the positions; each with its flowchart, the path of one input in orange, and other '
          'inputs.\n\n**Now in the book.** These programs are printed as questions in Chapter 13, so they are not repeated '
          'here; each link opens its flowchart on the page of the program flowcharts.\n\n'
          '| Program | In the book |\n|---|---|\n'
          + ''.join(f'| [{n}](practice-flowcharts-of-the-programs.md#q{q}) | Q{q} |\n' for n, q in sorted(NOW_PRINTED, key=lambda r: r[1])) + '\n')
    rows = second_largest_trace([15, 7, 12, 9])
    ok([r[2:4] for r in rows] == [(15, 7), (15, 12), (15, 12)])
    ok(F.run_py(items['q18'].program, [])[0] == f'Second largest: {rows[-1][3]}\n')
    t += ('*The trace of Q18 (`second_largest.py`) for `[15, 7, 12, 9]`, made by running its steps:*\n\n'
          '| Step | `n` | `big` | `second` | What happens |\n|---|:-:|:-:|:-:|---|\n'
          + ''.join(f'| {a} | {b} | {c_} | {d} | {e} |\n' for a, b, c_, d, e in rows) + '\n')
    for k in ('swap', 'zeros', 'smallest-pos', 'divisible', 'remove-all', 'by-sorting'):
        t += render(items[k], 'Online', PROBLEMS[k], ANSWERS.get(k, ''), level='###')
    t += ('### NCERT\'s programming problems 1 and 3\n\nNCERT\'s problems ask for user-defined functions, which are in the '
          'Class XII syllabus; here each is a program, in our words. Its problem 2 is Program 5 of the book (there with a '
          'list written in the program); problems 4 to 9 are printed in the book (the table above).\n\n')
    for k in ('ncert-1', 'ncert-3'):
        t += render(items[k], items[k].where.capitalize(), PROBLEMS[k], ANSWERS.get(k, ''), level='####')
    t += ('## Compare: How Java and C keep arrays\n\nA Java or C **array** has a fixed size and one type for every item; '
          'Java\'s `ArrayList` grows like a list. The [Compare page](compare-lists-and-arrays.md) runs the same tasks in '
          'Python and Java (and says how C does them), side by side.\n\n')
    write('more-13-10-programs.md', t)


# ================================================================ O16: sometimes asked (book v8)
def page_sometimes():
    t = head('More on lists: sometimes asked', 'sections 13.2, 13.7 and 13.10',
             'Every prefix and suffix of a list, and NCERT\'s exercises 2 and 3 answered.')
    t += flows(['prefixes', 'suffixes'], 'A **prefix** is a slice from the start, a **suffix** a slice to the end. ',
               heading='## Prefixes and suffixes')
    t += ('## The menu program\n\nThe menu-driven program is in the book (section 13.10, `menu.py`); NCERT\'s own, with all '
          'ten choices, is on the [13.10 page](more-13-10-programs.md#ncert-menu), with its flowchart.\n\n')
    t += ("## NCERT's exercises answered\n\nThe output questions of NCERT's chapter 9, each run in Python 3.12. Its "
          'exercise 1 is Q11 of the book and its exercise 4 is Q14 (both with their answers there); exercise 5 '
          '(`append()` against `extend()`) is answered in section 13.7, exercise 6 in the Exam Corner of section 13.4, '
          'exercise 7 on the [13.8 page](more-13-8-nested-lists.md), and the programming problems on the '
          '[13.10 page](more-13-10-programs.md) and in the book.\n\n')
    parts = [('myList = [10, 20, 30, 40]\nmyList.append([50, 60])\nprint(myList)\nmyList.extend([80, 90])\nprint(myList)', '2'),
             ('myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]\nfor i in range(0, len(myList)):\n    if i % 2 == 0:\n        print(myList[i])', '3')]
    for src, no in parts:
        t += f'### Exercise {no}\n\n' + prog(src + '\n')
    ok(run('myList = [10, 20, 30, 40]\nmyList.append([50, 60])\nmyList.extend([80, 90])\nprint(myList)\n')
       == '[10, 20, 30, 40, [50, 60], 80, 90]\n')
    t += ('Exercise 2: `append()` adds `[50, 60]` as **one** item (a list inside the list); `extend()` adds 80 and 90 as '
          'two items. Exercise 3 goes through every position and prints the item only when the position is even: the '
          'items at positions 0, 2, 4, 6 and 8. (Q17 of the book gets the even positions another way, with a step of 2 '
          'in `range()`.)\n\n')
    write('sometimes-asked-more-on-lists.md', t)


# ================================================================ O17: further study
def page_beyond():
    t = head('More about lists: further study', 'sections 13.6, 13.7 and 13.4',
             'Not in the syllabus: `enumerate()` and `reversed()`, list comprehensions (with the loop each one '
             'replaces), and a list given to a function.')
    src = 'cart = ["T-shirt", "Jeans", "Cap"]\nfor i, item in enumerate(cart):\n    print(i, item)\n'
    ok(run(src) == '0 T-shirt\n1 Jeans\n2 Cap\n')
    src2 = 'cart = ["T-shirt", "Jeans", "Cap"]\nfor i, item in enumerate(cart, 1):\n    print(i, item)\n'
    t += ('## `enumerate()`: the position and the item together\n\n`for i, item in enumerate(cart):` gives both at once, '
          'instead of `for i in range(len(cart)):` and `cart[i]`. A second argument starts the count elsewhere.\n\n'
          + prog(src) + prog(src2, label='Counting from 1'))
    src = 'cart = ["T-shirt", "Jeans", "Cap"]\nfor item in reversed(cart):\n    print(item)\nprint(cart)\n'
    ok(run(src) == "Cap\nJeans\nT-shirt\n['T-shirt', 'Jeans', 'Cap']\n")
    t += ('## `reversed()`: backward, without changing the list\n\n`reversed(cart)` goes through the items from the last to '
          'the first and leaves `cart` as it was (unlike `cart.reverse()`).\n\n' + prog(src))
    t += ('## List comprehensions\n\nA **list comprehension** builds a list in one line: the loop and the `if` of "start '
          'empty, loop, append" are written inside the brackets. Each comprehension below makes the same list as the '
          'loop beside it. This book uses loops, which the syllabus asks for; comprehensions are shown so that you can '
          'read them in other books.\n\n| The loop | The comprehension | Gives |\n|---|---|---|\n')
    pairs = [('prices = [499, 1299, 299]\nnew = []\nfor p in prices:\n    new.append(p + 50)', 'prices = [499, 1299, 299]\nnew = [p + 50 for p in prices]'),
             ('change = [5, -2, 0, 7, -3]\npos = []\nfor n in change:\n    if n > 0:\n        pos.append(n)', 'change = [5, -2, 0, 7, -3]\npos = [n for n in change if n > 0]'),
             ('words = "Fresh stock arrives".split()\nlens = []\nfor w in words:\n    lens.append(len(w))', 'words = "Fresh stock arrives".split()\nlens = [len(w) for w in words]'),
             ('sq = []\nfor i in range(1, 6):\n    sq.append(i * i)', 'sq = [i * i for i in range(1, 6)]')]
    for loop, comp in pairs:
        name = comp.split('\n')[-1].split(' =')[0]
        a = run(loop + f'\nprint({name})\n')
        b = run(comp + f'\nprint({name})\n')
        ok(a == b, (a, b))
        t += (f'| {c(loop.replace(chr(10), " ⏎ "))} | {c(comp.split(chr(10))[-1])} | {c(a.strip())} |\n')
    t += '\n(⏎ marks a new line of the loop.)\n\n'
    src = ('def add_charge(L):\n    for i in range(len(L)):\n        L[i] = L[i] + 50\n\n'
           'def new_list(L):\n    L = [0, 0, 0]\n\nprices = [499, 1299, 299]\nsame = prices\nadd_charge(prices)\n'
           'print(prices)\nnew_list(prices)\nprint(prices)\nprint(prices is same)\n')
    out = run(src)
    ok(out == '[549, 1349, 349]\n[549, 1349, 349]\nTrue\n')
    t += ('## A list given to a function\n\nUser-defined functions, written with `def`, are in the Class XII syllabus; this '
          'is a first look. When a list is given to a function, the function\'s name for it (here `L`) is **a second name '
          'for the same list**, as in section 13.4. So a change made **in place** inside the function is seen by the '
          'caller; but giving `L` a new list only moves the function\'s own name, and the caller\'s list is untouched.\n\n'
          + prog(src) + '`add_charge()` changes the items through `L`: the caller sees the new prices. `new_list()` ties its '
          'own `L` to a new list, and nothing happens to `prices`. `prices is same` is still `True`: it is the same list '
          'all along.\n\n')
    write('beyond-more-about-lists.md', t)


# ================================================================ O18: challenge
def page_challenge():
    items = F.items()
    t = head('Challenge: lists', 'section 13.10',
             'Two harder programs: the numbers equal to the sum of the cubes of their digits, and the longest rise of '
             'sales.')
    ok(F.run_py(items['cubes'].program, ['67 153 311 96 370 4050 371 955 407'])[0] == '[153, 370, 371, 407]\n')
    t += ('## The sum of the cubes of the digits\n\n153 = 1³ + 5³ + 3³ = 1 + 125 + 27. Among the numbers of three digits, '
          'only four have this property: 153, 370, 371 and 407. The program checks each number of a list with a loop '
          'inside the loop over the list.\n\n')
    t += render(items['cubes'], 'Challenge', PROBLEMS['cubes'], ANSWERS['cubes'], level='###')
    ok(F.run_py(items['rise'].program, ['12 7 9 15 4 11 13 14'])[0] == 'Longest rise: 4 days\n')
    t += '## The longest rise of sales\n\n'
    t += render(items['rise'], 'Challenge', PROBLEMS['rise'],
                ANSWERS['rise'] + ' In 12, 7, 9, 15, 4, 11, 13, 14, the rise 7, 9, 15 lasts 3 days and 4, 11, 13, 14 '
                'lasts 4.', level='###')
    write('challenge-lists.md', t)


# ================================================================ O-I of plan v7-1: Exam Bytes
def exam_bytes():
    """The twelve Exam Bytes of book v8, in the order of the book, each fact checked by Python (Chapter 12's page is the
    model). Each byte is found by its first words, not by its position."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(13)
    t = ('# Revise: Exam Bytes of Chapter 13\n\n*Chapter 13 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all twelve of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', F.MD, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 12, len(blocks))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt, b[:40])
        where = (f'Section {sec.split()[0]}' if re.match(r'13\.\d+ ', sec) else 'Questions')
        title, body = mt.group(1).rstrip('.:,?'), mt.group(2).strip()
        if mt.group(1).endswith('?'):
            title += '?'
        if body[:1].islower() or body[:1] in ',;':
            body = f'**{mt.group(1)}**' + ('' if body[:1] in ',;' else ' ') + body
        t += f'## {where}: {title}\n\n{body}\n\n'
    B = [b for _, b in blocks]

    def by(start):
        hit = [b for b in B if b.startswith('**' + start)]
        ok(len(hit) == 1, start)
        return hit[0] if hit else ''

    cart = 'cart = ["T-shirt", "Jeans", "Cap"]\n'
    ok(run(cart + 'print(cart[2] == cart[-3 + 2], cart[-3])\n') == 'True T-shirt\n'
       and message_of(cart + 'cart[len(cart)]') == 'IndexError: list index out of range' and 'IndexError' in by('`L[len(L)]`'))
    ok(val('[0] * 5') == '[0, 0, 0, 0, 0]' and val('len([0, 1] * 2)') == '4' and 'four' in by('A list of zeros'))
    ok('i = i + 1' in by('A `while` loop'))
    ok(message_of('L = [1]\nL.len()') == "AttributeError: 'list' object has no attribute 'len'"
       and message_of('L = [1]\nL.len()') in by('`len()` is a function'))
    ok(message_of('[1, 2].index(5)') == 'ValueError: 5 is not in list' and 'ValueError: 5 is not in list' in by('A list has no'))
    ok(message_of('L = [1]\nx = del L[0]').startswith('SyntaxError: invalid syntax') and 'invalid syntax' in by('`del` is a statement'))
    ok(val('[[1, 2, 3], [4, 5, 6]][1][2]') == '6' and 'never column 1' in by('Rows first'))
    s7 = [12, 7, 15, 9, 15, 4, 11]
    ok(s7.index(15) == 2 and [i for i, x in enumerate(s7) if x == 15] == [2, 4] and '(2 and 4)' in by('A search that stops'))
    ok(val('max(["S", "M", "L"])') == "'S'" and message_of('max([3, "a"])').startswith('TypeError')
       and message_of('sum(["S", "M"])').startswith('TypeError') and "`'S'`" in by('`max()`, `min()` and `sum()`'))
    ok(val('list(range(0, 7, 2))') == '[0, 2, 4, 6]' and val('[5, 6, 7, 8][::2]') == '[5, 7]' and 'L[1::2]' in by('Even and odd'))
    ok(val('list(range(4 - 1, -1, -1))') == '[3, 2, 1, 0]' and val('list(range(3, 0, -1))') == '[3, 2, 1]'
       and 'stops at 1' in by('Positions backwards'))
    ok(val('"a  b".split()') == "['a', 'b']" and val('"a  b".split(" ")') == "['a', '', 'b']"
       and "`['a', '', 'b']`" in by('`split()` or'))
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-J of plan v7-1): every "Online for 13.x" paragraph of book v8 names labelled items; each is a
    labelled heading of its page, in the printed order, and the page has no other labelled heading. A count in words that
    differs from the items named is reported, not stopped on (13.1 of v8 says "Six" and names five: a print slip)."""
    pages = {'13.1': 'more-13-1-lists.md', '13.2': 'more-13-2-positions-and-slices.md',
             '13.3': 'more-13-3-changing-a-list.md', '13.4': 'more-13-4-names-and-copies.md',
             '13.5': 'more-13-5-operations.md', '13.6': 'more-13-6-traversing.md',
             '13.7': 'more-13-7-functions-and-methods.md', '13.8': 'more-13-8-nested-lists.md',
             '13.9': 'more-13-9-string-to-list.md', '13.10': 'more-13-10-programs.md'}
    words = {'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6}
    lab = (r'(Explained|Practice|See it|Flowcharts|Beyond the syllabus|Sometimes asked|Compare|Common mistakes|'
           r'In NCERT)')
    slips = []
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* (\w+) items?[,.] (.*)', F.MD)
        ok(m, sec)
        heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*?)(?: \{#[^}]*\})?$', (D / f).read_text(encoding='utf-8'))]
        labelled = [h for h in heads if re.match(lab + ':', h)]
        named = [seg.replace('`', '').rstrip(':., ') for seg in re.findall(r'\*([^*]+)\*', m.group(2)) if re.match(lab + ':', seg)]
        if len(named) != words.get(m.group(1), 0):
            slips.append(f'{sec}: the book says "{m.group(1)} items" and names {len(named)}')
        want = []
        for item in named:
            if item in ('Flowcharts', 'Compare', 'Common mistakes'):
                hit = [h for h in labelled if h.startswith(item + ':')]
            else:
                k = ' '.join(item.split()[:4]).lower().rstrip(',:')
                hit = [h for h in labelled if h.lower().startswith(k)]
            ok(hit, f'{sec}: "{item}" is not a heading of {f}')
            want += hit[:1]
        ok(want == labelled, (sec, want, labelled))
    print(f'promises: {len(pages)} paragraphs match their pages' + ''.join(f'\n  print slip: {x}' for x in slips))


# ================================================================ O1 index and O25
PAGES = [  # file, title, group, section
    ('revise-chapter-map.md', 'The whole chapter map', 'syllabus', 'the whole chapter'),
    ('more-13-1-lists.md', 'Online for 13.1: items of any type, `list()`, an empty list is `False`', 'syllabus', '13.1'),
    ('more-13-2-positions-and-slices.md', 'Online for 13.2: positions both ways, NCERT\'s slices', 'syllabus', '13.2'),
    ('more-13-3-changing-a-list.md', 'Online for 13.3: new values and `del`, step by step', 'syllabus', '13.3'),
    ('more-13-4-names-and-copies.md', 'Online for 13.4: two names, copies, `a * 3` and `[a, a, a]`', 'syllabus', '13.4'),
    ('see-it-two-names-or-a-copy.md', 'Two names or a copy?', 'syllabus', '13.4'),
    ('more-13-5-operations.md', 'Online for 13.5: `+`, `*`, `in` and `+=` with every operand', 'syllabus', '13.5'),
    ('more-13-6-traversing.md', 'Online for 13.6: the flowcharts, the removing mistake line by line', 'syllabus', '13.6'),
    ('more-13-7-functions-and-methods.md', 'Online for 13.7: every method step by step, `insert()`, two traps', 'syllabus', '13.7'),
    ('see-it-list-lab.md', 'List lab', 'syllabus', '13.7'),
    ('more-13-8-nested-lists.md', 'Online for 13.8: the flowcharts, rows of different lengths', 'syllabus', '13.8'),
    ('more-13-9-string-to-list.md', 'Online for 13.9: the flowcharts, `split()` and `join()`, no `eval()`', 'syllabus', '13.9'),
    ('more-13-10-programs.md', 'Online for 13.10: the flowcharts, NCERT\'s menu in full, more programs, arrays', 'syllabus', '13.10'),
    ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs: the sections\' and the questions\'', 'syllabus', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 15 exam tips of the chapter', 'syllabus', 'the whole chapter'),
    ('questions/index.md', 'About 250 questions with answers, by type', 'syllabus', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'syllabus', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'syllabus', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 13 cheat sheet (printable A4)', 'syllabus', 'the whole chapter'),
    ('practice-colab-notebook.md', 'Lists notebook', 'syllabus', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'syllabus', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'syllabus', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'syllabus', 'end of the chapter'),
    ('sometimes-asked-more-on-lists.md', 'Prefixes and suffixes, NCERT\'s exercises 2 and 3', 'sometimes', '13.2, 13.7, 13.10'),
    ('beyond-more-about-lists.md', '`enumerate()`, `reversed()`, list comprehensions, a list given to a function', 'further', '13.4, 13.6, 13.7'),
    ('challenge-lists.md', 'Challenge: the cubes of the digits, the longest rise', 'further', '13.10'),
    ('compare-lists-and-arrays.md', 'Lists in Python, arrays in Java and C', 'further', '13.1'),
]
GROUPS = [('syllabus', 'For the exam', 'In syllabus'), ('sometimes', 'Sometimes asked', 'Sometimes asked'),
          ('further', 'Further study (not in syllabus)', 'Not in syllabus')]
NCERT = [('9.1 Introduction to lists', '13.1'), ('9.1.1 Accessing elements in a list', '13.2'),
         ('9.1.2 Lists are mutable', '13.3'), ('9.2 List operations: concatenation, repetition, membership', '13.5'),
         ('9.2.4 Slicing', '13.2'), ('9.3 Traversing a list', '13.6'),
         ('9.4 List methods and built-in functions', '13.7'), ('9.5 Nested lists', '13.8'),
         ('9.6 Copying lists', '13.4 (and the online 13.4 page)'),
         ('9.7 List as argument to a function', 'Further study page (user-defined functions are Class XII)'),
         ('9.8 List manipulation (Program 9-3, the menu)', '13.10 (in print with the ten choices; in full on the online 13.10 page)'),
         ('`split()` and `join()` (not in NCERT\'s list chapter)', '13.9')]


def index():
    t = ('# Chapter 13: Lists\n\nThe online pages of Chapter 13 of *Computer Science with Python, CBSE Class XI*, in three '
         'groups. The tag says whether a page is for the exam.\n\n'
         '![The cart of a shopping app on a phone: each button labelled with the list method it calls, and the list '
         'after it](../../assets/images/ch13/c13-col-cart.png){ width="680" }\n\n'
         '*Riya\'s cart of section 13.1 on a phone. Each button of the app is labelled with the list operation it '
         'carries out (`append()`, `remove()`, `insert()`, `sort()`, `len()`, `sum()`), and with what Python gives.*\n\n')
    for g, title, tag in GROUPS:
        rows = [(f, ti, s) for f, ti, gg, s in PAGES if gg == g]
        t += f'## <span class="syl-head syl-head--{g}"></span>{title}\n\n'
        t += '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, ti, s in rows:
            t += f'| [{ti}]({f}) | <span class="syl-tag syl-tag--{g}">{tag}</span> | {s} |\n'
        t += '\n'
    t += ("## For teachers: this chapter in NCERT's order\n\nNCERT teaches lists in its chapter 9. This book adds "
          '`split()` and `join()` (asked in school papers), shows copies with `is` instead of `id()` numbers, writes '
          'NCERT\'s function programs without `def` (user-defined functions are in the Class XII syllabus), and reads '
          'lists without `eval()`.\n\n| NCERT Class XI | This book |\n|---|---|\n' + ''.join(f'| {a} | {b} |\n' for a, b in NCERT))
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 13', 'the end of the chapter',
             'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'About 250 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, case studies, predict the output, find the error, write the program'),
                ('see-it-list-lab.md', 'List lab', 'Choose a list and an operation: see the list before and after, and what came back'),
                ('see-it-two-names-or-a-copy.md', 'Two names or a copy?', 'Step through short programs and see the names and the lists after every line'),
                ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs', 'Every program of the sections and of the questions: flowchart, program matched to the boxes, screen, answer'),
                ('more-13-10-programs.md', 'More programs and NCERT\'s menu', 'With their flowcharts, and NCERT\'s programming problems'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 15 exam tips printed in the chapter, in one place'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
                ('practice-colab-notebook.md', 'Lists notebook', 'Positions, slices, methods, copies; fix-it cells with self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


if __name__ == '__main__':
    page_131()
    page_132()
    page_133()
    page_134()
    page_135()
    page_136()
    page_137()
    page_138()
    page_139()
    page_1310()
    page_sometimes()
    page_beyond()
    page_challenge()
    exam_bytes()
    index()
    promises()
    print(f'{checks[0]} checks (Python {PYV})')
