"""Chapter 15 online pages (5 Dec 2026; online plan ch15-online-plan-v4-1.md, approved "O-A to O-H approved, build the
online pages").
  more-15-1-why-a-dictionary.md        O3  the colour mapping picture, a list against a dictionary on three more
                                           examples, the flowcharts of 15.1 (searched, if-elif, dictionary), lookup times
                                           measured (QR 1502)
  more-15-2-creating.md                O5  every way to make a dictionary, what dict() refuses, equal keys are one key,
                                           an empty dictionary is false, values of any type (QR 1503)
  more-15-3-reading.md                 O6  d[k], get() and in on more dictionaries, a value 0, ten situations, case and
                                           quotes in keys (QR 1504)
  more-15-4-changing.md                O7  adding and modifying traced, update() in three forms, setdefault(), the "which
                                           one do I need?" chart, popitem() in a loop, a third dictionary from two, look
                                           up or add, a drill (QR 1505)
  more-15-5-traversing.md              O8  three loops on more dictionaries, views, the flowcharts of the reverse lookup
                                           and the cure, swapping keys and values (QR 1506)
  more-15-6-functions.md               O9  functions on keys and on values, sum() of a dictionary, sorting by value with
                                           tuples, the dearest item and the highest two (QR 1507)
  more-15-7-copying.md                 O10 two names and a copy traced, a shallow copy shares a list, the sale (QR 1508)
  more-15-8-records.md                 O11 records and lists as values; Sometimes box: a dictionary as a value (QR 1509)
  more-15-9-programs.md                O12 the four programs' flowcharts, five more programs (QR 1510)
  more-15-10-dictionary-or-list.md     O14 the table run, == on more pairs (two recent papers' questions), <, >, ordered
                                           or unordered, ten situations (QR 1511)
  sometimes-asked-more-on-dictionaries.md  O16 a list of dictionaries and a dictionary of lists, sorting by value,
                                           NCERT's exercises rewritten
  beyond-more-about-dictionaries.md    O17 hash(), fromkeys() with a list, zip(), a comprehension, a deep copy, json,
                                           Counter, tuple keys for a grid
  bridge-to-class-xii.md               O18 a stack from a dictionary
  index.md                             O1  every page in three groups, NCERT's order, the price-screen picture (QR 1501)
  practise-and-revise.md               O25 the end page (QR 1513)
Book v7 (21 Dec 2026, online plan ch15-online-plan-v6-1.md): O-A every section page's headings begin with the label
of its "Online for 15.x" paragraph, in the printed order, checked by promises(); O-B W2 in colour on the 15.8 page, W1,
W3, W4 as the printed line drawings (tools/ch15_v7_figures.py); O-C the 15.9 page with all five programs and NCERT's
SMIS; O-D the items v6 prints taken out or pointed to; O-I revise-exam-bytes.md, the 22 Exam Bytes.
Every value, output and message is made by a fresh Python 3.12 (ch15_common.evals, screen, message_of, run).
Run from the repository root:  python tools/ch15_pages.py"""
import json
import re
import sys
import timeit
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch15_flow as F  # noqa: E402
from ch15_common import (D, IMG, PYV, c, checks, code, further_box, head, links, message_of, numbered, ok,  # noqa: E402
                         run, screen, sometimes_box, table, val, write)
from ch15_qflow import render  # noqa: E402

REL = '../../assets/images/ch15'


def pic(name, alt, width=680):
    ok((IMG / name).exists(), f'missing picture {name}: run tools/ch15_pictures.py first')
    return f'![{alt}]({REL}/{name}){{ width="{width}" }}\n\n'


def prog(src, typed=(), label='The screen'):
    """A program and what the screen shows (prompts and typed values; the error's last line if it stops)."""
    out, err = screen(src, typed)
    return (code(numbered(src), 'text') + f'\n*{label}' + (f' for {", ".join(repr(t) for t in typed)}' if typed else '')
            + ':*\n\n' + code(out + (err + '\n' if err else '') or '(nothing printed)', 'text') + '\n')


def states(src, names):
    """Run one-line statements; after each, repr of every name in `names` (None if not made yet)."""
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


def answer_box(md, title='The answer (try first)'):
    return f'??? success "{title}"\n\n' + ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n')) + '\n'


PROBLEMS = {
    'searched': 'The prices are kept as a list of (item, price) tuples. Find the price of the cap by looking at the pairs '
                'one by one.',
    'with-elif': 'The size code is `"L"`. Print the full name of the size (Small, Medium or Large) with `if` and `elif`.',
    'with-dict': 'The same problem with a dictionary of size names: print the full name of the size `"L"`.',
    'third': 'The items sold in two weeks are `week1 = {"Cap": 3, "Socks": 5}` and `week2 = {"Socks": 2, "Belt": 4}`. '
             'Make a third dictionary `total` in which an item sold in both weeks has the two counts added, and print it.',
    'reverse': 'The prices are `{"Cap": 299, "Socks": 149}`. Print the item that costs 299 (a value is known; find its '
               'key).',
    'cure': 'Take every item under ₹300 off the price list `{"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` '
            'with a loop, without the `RuntimeError`.',
    'invert': 'Make a dictionary `by_price` that maps each price of `{"T-shirt": 499, "Cap": 299, "Belt": 299}` to its '
              'item (the keys and values swapped).',
    'dearest': 'Find the item with the highest price in `{"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`, '
               'and print it with its price.',
    'highest-two': 'The marks of four students are `{"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}`. Print the names '
                   'and marks of the two students with the highest marks, with one loop.',
    'sale': 'Take 10% off every price on a **copy** of the price list, so that the old prices stay; then show that an '
            'assignment `same = prices` is not a copy.',
    'records': 'The marks of a class are kept with the roll number as the key and (name, marks) as the value. Make a '
               'list of the names of the students with marks above 75.',
    'count': 'Count how many times each character appears in the review `"good fit good price"`, the space included.',
    'count2': 'The same count, with `get()` instead of a decision.',
    'salaries': 'Read the number of staff, then the name and salary of each, into a dictionary. Show every name with '
                'its salary, then read a name and show that person\'s salary, or say that the name is not on the list.',
    'above75': 'Read the roll number, name and marks of n students into a dictionary (roll number as the key, the record '
               '(name, marks) as the value). Display the names of the students with marks above 75.',
    'mode': 'The sizes of the T-shirts sold today are `["M", "L", "M", "S", "M", "XL", "L", "M"]`. Find the size sold '
            'most often.',
    'words': 'Read a number and print it in words, digit by digit: 876 is "Eight Seven Six" (Program 4).',
    'smis': 'NCERT\'s student-management case study, without functions: read the roll number, name and percentage of n '
            'students into a dictionary (the roll number as the key, the record (name, percentage) as the value); then '
            'read a roll number and show that student\'s record, or say there is none; then show the topper.',
    'votes': 'The votes for the class representative are typed on one line, one name (here a letter) for each vote. '
             'Count the votes of each candidate, and print the counts and the name of the candidate elected.',
    'group': 'The items sold are the list of (item, size) pairs `[("Cap", "M"), ("Jeans", "L"), ("Cap", "S"), '
             '("T-shirt", "M")]`. Make a dictionary with each size as a key and the list of the items sold in that size '
             'as its value.',
    'two-lists': 'The items are the list `["T-shirt", "Jeans", "Cap"]` and their prices the list `[499, 1299, 299]`, in '
                 'the same order. Make a dictionary of the prices from the two lists.',
}
ANSWERS = {
    'reverse': 'The loop takes each pair and tests the **value**; every key whose value matches is printed, so two items '
               'at 299 would both be printed.',
    'third': '`total` starts as a copy of `week1` (`dict(week1)` makes a new dictionary, as `copy()` does). For a key '
             'already in `total` the two counts are added; a new key is added with its count. `update()` alone would '
             'give the socks 2, not 7.',
    'dearest': '`dear` starts at the first key; the decision keeps a key whose price is higher than the price of `dear`.',
    'highest-two': '`first` and `second` start as `None`, meaning "none yet". A mark higher than the first moves the old '
                   'first to second place; a mark between the two becomes the second.',
    'sale': 'The loop runs over the copy `sale` and changes only its **values**, which is allowed in a loop: the size '
            'stays the same. `prices` keeps the old prices until the change made through `same`.',
    'records': 'Each record is unpacked into `name` and `m`; only marks above 75 are appended. Kabir\'s 75 is not above '
               '75.',
    'count': 'The decision asks whether the character is already a key: Yes adds 1 to its count, No adds the key with '
             'the count 1.',
    'count2': 'No decision: `counts.get(ch, 0)` is 0 for a new character, so one box does both jobs.',
    'salaries': 'The first loop adds one pair for each member of staff; `get()` with a default answers a name that is not '
                'a key without a `KeyError`.',
    'above75': 'The record (name, marks) is stored under the roll number; the second loop unpacks each record and tests '
               'the marks.',
    'mode': 'The first loop counts each size, as Program 1 counts characters; the second keeps the key with the largest '
            'count so far.',
    'words': 'Each digit of the typed string is a key of `names`: the key is the string `"8"`, not the number 8, which is '
             'why `input()` is not turned into an `int`. *In NCERT:* the same program (Program 10-8) is written as a '
             'function of its own, `convert(num)` (Class XII).',
    'votes': 'The counting is Program 1\'s; the second loop finds the key with the largest count, starting from the first '
             'vote. With a tie, the candidate who comes first in `count` is elected.',
    'group': 'A size seen for the first time gets an empty list; then the item is appended to the list of its size. Each '
             'value is a list that grows.',
    'smis': 'Each record is a tuple (name, percentage) under its roll number, as in section 15.8. `in` decides whether '
            'the roll number is a key before it is read. `top` starts as `None`, meaning "none yet"; the loop keeps the '
            'roll number whose percentage is the highest so far. NCERT writes the same steps as functions of its own '
            '(Class XII).',
    'two-lists': 'Position `i` of one list gives the key, and the same position of the other list gives the value.',
}


def flows(keys, intro, heading="## Explained: The flowcharts of this section's programs"):
    items = F.items()
    t = heading + '\n\n' + intro + (
        'Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the '
        'screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.\n\n')
    for k in keys:
        it = items[k]
        lab = (f'In the book: {it.where}' if it.where.startswith('section') else it.where[0].upper() + it.where[1:]
               if it.where.startswith("NCERT") else 'A program for this page')
        t += render(it, lab, PROBLEMS[k], it.hint or ANSWERS.get(k, ''), level='###')
    return t


PRICES = 'prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}'


# ================================================================ O3: 15.1
def page_151():
    t = head('Online for 15.1: why a dictionary?', 'section 15.1',
             'The mapping picture in colour, a list against a dictionary on three more examples, the flowcharts of the '
             'section\'s three programs, and lookup times measured.')
    t += pic('c15-col-mapping.png', 'A list reaches an item by its position; a dictionary reaches a value by its key: '
             'Cap and Belt both lead to 299, and Hat has no arrow')
    t += ('*The book\'s Figure in colour. On the left, the positions 0 to 4 are only the order of the boxes; on the right, '
          'each key has one arrow, two keys may share a value (299), and `"Hat"` has no arrow, so `prices["Hat"]` is a '
          '`KeyError`.*\n\n')
    t += ('## Practice: A list against a dictionary, on three more examples\n\nIn each example the same facts are kept twice: as a '
          'list, read by **position**, and as a dictionary, read by **key**. Look at which question each one answers '
          'easily.\n\n')
    ex = [('Size names', 'names_list = ["Small", "Medium", "Large"]\nnames = {"S": "Small", "M": "Medium", "L": "Large"}',
           ['names_list[2]', 'names["L"]', 'names["XL"]', 'names[2]'],
           'The list needs the reader to remember that position 2 is the large size; the dictionary is read by the code '
           'printed on the label.'),
          ('Salaries of the staff', 'pay_list = [32000, 28000, 30000, 26000]\n'
           'pay = {"Alice": 32000, "Bob": 28000, "Carol": 30000, "Dave": 26000}',
           ['pay_list[2]', 'pay["Carol"]', '"Eve" in pay', 'pay_list.index(30000)'],
           'In the list, nothing says that position 2 is Carol\'s; in the dictionary her name is the key.'),
          ('PIN codes of cities', 'pin = {"Noida": 201301, "Pune": 411001, "Kochi": 682001}',
           ['pin["Pune"]', 'len(pin)', 'pin["pune"]', 'pin.get("Agra", "not listed")'],
           'A city is found by its name; a city that is not there can be answered without an error by `get()`.')]
    for title, setup, exprs, why in ex:
        tb, rs = table(setup, exprs)
        t += f'### {title}\n\n' + code(setup) + '\n' + tb + f'{why}\n\n'
        if title == 'Size names':
            ok(rs[1][1] == "'Large'" and rs[2] == ('error', "KeyError: 'XL'") and rs[3] == ('error', 'KeyError: 2'))
        if title == 'PIN codes of cities':
            ok(rs[2] == ('error', "KeyError: 'pune'") and rs[3][1] == "'not listed'")
    t += flows(['searched', 'with-elif', 'with-dict'],
               'Section 15.1 compares a search through a list of pairs with a lookup, and a chain of `if`–`elif` with a '
               'dictionary of size names. Drawn as flowcharts, the difference shows at once: the search and the chain '
               'have decision boxes that grow with the data; the lookup has none.\n\n')
    # lookup times (B3)
    rows = []
    for n in (10, 1000, 100000):
        st = f'L = [str(i) for i in range({n})]\nD = dict.fromkeys(L, 0)\nk = str({n} - 1)'
        num_l = max(200, 2_000_000 // n)
        tl = min(timeit.repeat('k in L', setup=st, number=num_l, repeat=7)) / num_l
        td = min(timeit.repeat('k in D', setup=st, number=200000, repeat=7)) / 200000
        rows.append((n, tl, td))
    ok(rows[2][1] / rows[0][1] > 300, rows)
    ok(rows[2][2] / rows[0][2] < 5, rows)

    def ns(x):
        v = x * 1e9
        return f'{v:,.0f} ns' if v < 10000 else f'{v / 1000:,.0f} µs'
    t += ('## Beyond the syllabus: Lookup times, measured\n\nThe book says that a lookup takes about the same time in a dictionary of four '
          'pairs as in one of a million. Here it is measured. For each size n, a list of n strings `"0"`, `"1"`, … and a '
          'dictionary with the same strings as keys were made, and Python\'s `timeit` timed the question "is the **last** '
          'string there?" (`k in L` and `k in D`) many times; the table gives the time of one question. '
          f'Measured with Python {PYV} on the computer that made this page; another computer gives other times, but the '
          'same pattern.\n\n| n (items) | List: `k in L` | Dictionary: `k in D` |\n|:-:|:-:|:-:|\n'
          + ''.join(f'| {n:,} | {ns(a)} | {ns(b)} |\n' for n, a, b in rows) + '\n'
          '**What the table shows.** The list looks at its items one by one, so 10,000 times as many items take '
          'thousands of times as long. The dictionary works out where the key must be and looks only there, so its time '
          'hardly changes. (1 µs, a microsecond, is a millionth of a second; 1 ns, a nanosecond, a thousandth of a '
          'microsecond.)\n\n')
    write('more-15-1-why-a-dictionary.md', t)


# ================================================================ O5: 15.2
def page_152():
    t = head('Online for 15.2: creating a dictionary', 'section 15.2',
             'Every way to make a dictionary on more examples, what `dict()` refuses, why `1`, `1.0` and `True` are one '
             'key, how to test for an empty dictionary, and values of every type.')
    tb, rs = table('', ['{}', 'dict()', '{"S": 1, "M": 2}', 'dict([("S", 1), ("M", 2)])', 'dict((("S", 1), ("M", 2)))',
                        'dict(S=1, M=2)', 'dict({"S": 1})', 'dict(["ab", "cd"])', 'dict.fromkeys("SML", 0)',
                        'dict.fromkeys(["S", "M"])', 'dict.fromkeys(range(3), "")'])
    ok(rs[7][1] == "{'a': 'b', 'c': 'd'}" and rs[8][1] == "{'S': 0, 'M': 0, 'L': 0}" and rs[10][1] == "{0: '', 1: '', 2: ''}")
    t += ('## Explained: Every way to make a dictionary\n\n`dict()` takes a list (or tuple) of **pairs**: anything of exactly two '
          'items is a pair, so even the two-character string `"ab"` gives the key `"a"` and the value `"b"`. '
          '`fromkeys()` takes anything that can be gone through item by item: a string gives one key per character, '
          '`range(3)` the keys 0, 1, 2.\n\n' + tb)
    tb, ms = messages('', ['d = dict([1, 2])', 'd = dict([("S", 1, 2)])', 'd = dict(5)', 'd = dict("S", 1)',
                           'd = {["S"]: 1}', 'd = dict(1=2)'])
    ok(ms[0].startswith('TypeError: cannot convert dictionary update sequence element #0'))
    ok(ms[1] == 'ValueError: dictionary update sequence element #0 has length 3; 2 is required')
    ok(ms[5].startswith('SyntaxError'))
    t += ('## Explained: What `dict()` refuses\n\nEach item given to `dict()` must be a pair. A number is not a pair; a tuple of three '
          'is one item too many. `dict()` takes at most **one** thing to go through, and the names written with `=` must '
          'be valid names, so `1=2` is refused before the program runs.\n\n' + tb)
    tb, rs = table('', ['{1: "a", 1.0: "b"}', '{1.0: "a", 1: "b"}', '{1: "a", True: "b"}', '{0: "x", False: "y"}',
                        'len({1: "a", 1.0: "b", True: "c"})', '{"1": "a", 1: "b"}', '1 == 1.0 == True', '"1" == 1'])
    ok(rs[0][1] == "{1: 'b'}" and rs[1][1] == "{1.0: 'b'}" and rs[2][1] == "{1: 'b'}" and rs[4][1] == '1')
    ok(rs[5][1] == "{'1': 'a', 1: 'b'}" and rs[6][1] == 'True')
    t += ('## Sometimes asked: Equal keys are one key\n\nTwo keys are the **same key** when they are equal with `==`. `1`, `1.0` and '
          '`True` are equal (`True` counts as 1), so a dictionary keeps only **one** of them: the key **written first** '
          'stays, with the value **written last**. `"1"` is a string, not equal to the number 1, so it is another key.\n\n'
          + tb)
    # book v6 prints the school paper's question (1, "1" and 1.0) as Q10 (O-D): another one here, with 0
    src = 'd = {0: "zero"}\nd[False] = "no"\nd[0.0] = "nothing"\nd["0"] = "text"\nprint(d)\nprint(len(d))\n'
    out = run(src)
    ok(out == "{0: 'nothing', '0': 'text'}\n2\n")
    t += ('The book\'s **Q10** asks this about `1`, `"1"` and `1.0`. **Try the same with 0.** Predict the output, and '
          'justify it.\n\n' + code(numbered(src), 'text') + '\n' + answer_box(
              code(out, 'text') + '\n`False == 0` and `0.0 == 0`, so lines 2 and 3 change the value of the key 0 already '
              'there, and the key stays as it was first written, `0`. Line 4 adds a **new** key, the string `"0"`. Two '
              'keys remain.'))
    tb, rs = table('cart = {}\nfull = {"Cap": 1}', ['bool(cart)', 'bool(full)', 'not cart', 'len(cart) == 0', 'cart == {}',
                                                     'cart == dict()', 'bool({"Cap": 0})', 'bool({0: 0})'])
    ok(rs[0][1] == 'False' and rs[2][1] == 'True' and rs[6][1] == 'True' and rs[7][1] == 'True')
    src = 'cart = {}\nif not cart:\n    print("Your cart is empty")\ncart["Cap"] = 1\nif cart:\n    print(len(cart), "item in the cart")\n'
    t += ('## Explained: Is the dictionary empty?\n\nAn empty dictionary counts as `False` in a condition, and every other dictionary '
          'as `True`, even one whose only value is 0: it has a pair (truth values, Chapter 9). Three tests say the same: '
          '`not d`, `len(d) == 0` and `d == {}`.\n\n' + tb + prog(src))
    tb, rs = table('order = {"id": 1042, "sizes": ("S", "M"), "price": 499.0, "gift": None, "paid": True,\n'
                   '         "items": ["Cap", "Socks"], "stock": {"S": 3, "M": 0}}',
                   ['len(order)', 'type(order["price"])', 'order["sizes"][1]', 'order["items"][-1]', 'order["stock"]["S"]',
                    'order["gift"] is None', 'type(order["stock"])'])
    ok(rs[0][1] == '7' and rs[4][1] == '3' and rs[6][1] == "<class 'dict'>")
    t += ('## Explained: Values of every type\n\nOnly keys have rules; a value may be a number, a string, `None`, a truth value, a '
          'tuple, a list or another dictionary. A value that is a collection is read in two steps: first the key, then '
          'the position (or the key) inside the value.\n\n' + tb)
    write('more-15-2-creating.md', t)


# ================================================================ O6: 15.3
def page_153():
    t = head('Online for 15.3: reading a value', 'section 15.3',
             '`d[k]`, `get()` and `in` on more dictionaries, the trap of a value 0, ten situations to choose for, and '
             'keys that differ by a capital letter, a space or quotes.')
    stock = 'stock = {"S": 12, "M": 0, "L": 5}'
    tb, rs = table(stock, ['stock["S"]', 'stock["XL"]', 'stock.get("M")', 'stock.get("XL")', 'stock.get("XL", 0)',
                           '"XL" in stock', '0 in stock', '0 in stock.values()', '"M" not in stock', 'stock.get("S", 0) + 1'])
    ok(rs[1] == ('error', "KeyError: 'XL'") and rs[3][1] == 'None' and rs[6][1] == 'False' and rs[7][1] == 'True')
    t += '## Practice: Three ways to read, on the stock of each size\n\n' + code(stock) + '\n' + tb
    tb, rows, err = state_table(stock + '\nx = stock.get("XL")\ny = stock.get("XL", 0)\nn = len(stock)', ['x', 'y', 'n'])
    ok(rows[-1][1] == ['None', '0', '3'])
    t += ('`get()` only reads: after both calls the dictionary still has three pairs.\n\n' + tb)
    src = (stock + '\nsize = "M"\nif stock.get(size):\n    print(size, "in stock")\nelse:\n    print(size, "not in stock")\n'
           'if size in stock:\n    print(size, "is a size we sell")\n')
    out = run(src)
    ok(out == 'M not in stock\nM is a size we sell\n')
    t += ('## Explained: A value 0 is a value\n\n`stock.get("M")` gives 0: the key is there, with the value 0. In a condition 0 '
          'counts as `False`, so `if stock.get(size):` cannot tell "no stock" from "no such size". `in` asks only about '
          'the key.\n\n' + prog(src))
    sit = [('A customer types an item name; it may be one the store does not sell', '`get(item)` or `in` first'),
           ('The price of an item the program itself added a line earlier', '`d[item]`'),
           ('Show "not on the list" for a name that is missing', '`get(name, "not on the list")`'),
           ('Count a character: the count so far, or 0', '`get(ch, 0)`'),
           ('Decide whether to add a new key or change an old one', '`if key in d:`'),
           ('A missing key would mean the program has a mistake', '`d[key]`: the `KeyError` shows it at once'),
           ('Ask whether some item costs 299', '`299 in d.values()`'),
           ('Read the stock of a size, where a missing size means 0 in stock', '`get(size, 0)`'),
           ('Check a user name before reading its PIN', '`if user in users:`'),
           ('Read one field of a record kept under a roll number that exists', '`d[roll][0]`')]
    t += ('## Practice: Which to use? Ten situations\n\n| Situation | Use |\n|---|---|\n' + ''.join(f'| {a} | {b} |\n' for a, b in sit)
          + '\n')
    tb, rs = table(PRICES, ['prices["Cap"]', "prices['Cap']", 'prices["cap"]', 'prices["Cap "]', 'prices["CAP"]',
                            '"cap".capitalize()', 'prices["cap".capitalize()]', '"t-shirt".title()',
                            '"t-shirt".capitalize()'])
    ok(rs[1][1] == '299' and rs[2] == ('error', "KeyError: 'cap'") and rs[3] == ('error', "KeyError: 'Cap '"))
    ok(rs[7][1] == "'T-Shirt'" and rs[8][1] == "'T-shirt'")
    m = message_of(PRICES + '\nprint(prices[Socks])\n')
    ok(m == "NameError: name 'Socks' is not defined")
    t += ('## Explained: A key must match exactly\n\nSingle and double quotes make the same string. But a capital letter, a space, or '
          'missing quotes give another key, or no key at all: without quotes, `prices[Socks]` looks for a **name** `Socks` and '
          f'stops with `{m}`. To read an item a customer types, tidy the string first (Chapter 12): `strip()` removes '
          'the spaces and `capitalize()` makes the first letter a capital. Watch `title()`: it capitalises after the '
          'hyphen too.\n\n' + tb)
    src = PRICES + '\nitem = input("Item: ").strip().capitalize()\nprint(item, prices.get(item, "not sold here"))\n'
    t += prog(src, ['  cap ']) + prog(src, ['HAT'])
    out, _ = screen(src, ['  cap '])
    ok(out.endswith('Cap 299\n'))
    write('more-15-3-reading.md', t)


# ================================================================ O7: 15.4
def page_154():
    t = head('Online for 15.4: changing a dictionary', 'section 15.4',
             'Adding and modifying traced line by line, `update()` in three forms, `setdefault()` for groups, the "which '
             'one do I need?" chart for removing, `popitem()` in a loop, a third dictionary from two, look up or add, and '
             'a drill. To try every method on a dictionary of your choice, open the [Dictionary lab]'
             '(see-it-mapping-explorer.md).')
    src = 'stock = {"S": 12, "M": 0}\nstock["L"] = 5\nstock["M"] = 8\nstock["S"] = stock["S"] - 2\nstock["XL"] += 1'
    tb, rows, err = state_table(src, ['stock'])
    ok(rows[-1][1][0] == "{'S': 10, 'M': 8, 'L': 5}" and err == "KeyError: 'XL'")
    t += ('## Explained: Adding and modifying, line by line\n\nA new key is added at the end; a key that is there keeps its place and '
          'gets the new value. `stock["XL"] += 1` means `stock["XL"] = stock["XL"] + 1`: the right side reads a key that '
          'is not there, so it stops.\n\n' + tb +
          'The cure for the last line: `stock["XL"] = stock.get("XL", 0) + 1`.\n\n')
    src = ('d = {"S": 1, "M": 2}\nd.update({"M": 5, "L": 3})\nprint(d)\nd.update([("XL", 4), ("S", 0)])\nprint(d)\n'
           'd.update(XXL=1)\nprint(d)\n')
    out = run(src)
    ok(out == "{'S': 1, 'M': 5, 'L': 3}\n{'S': 0, 'M': 5, 'L': 3, 'XL': 4}\n{'S': 0, 'M': 5, 'L': 3, 'XL': 4, 'XXL': 1}\n")
    t += ('## Explained: `update()` in three forms\n\n`update()` accepts what `dict()` accepts: another dictionary, a list '
          'of pairs, or names with `=`. In every form, a new key is added at the end and a key that is there gets the new '
          'value.\n\n' + prog(src))
    t += ('**What each call gives back.** The book\'s figure of section 15.4: `update()` changes the dictionary and '
          'gives back `None`; `setdefault()` gives back the value (and adds the pair only when the key is missing); '
          '`get()` gives back the value and never changes the dictionary.\n\n'
          + pic('c15-gives-back-v5-2.png', 'What update(), setdefault() and get() give back, and what each does to the '
                'dictionary', 990))
    ok(run('p = {"Jeans": 1299, "Cap": 299}\nprint(p.update({"Cap": 249}), p.setdefault("Hat", 199), p.get("Belt"))\n')
       == 'None 199 None\n')
    src = ('sold = [("Cap", "M"), ("Jeans", "L"), ("Cap", "S")]\nby_size = {}\nfor item, size in sold:\n'
           '    by_size.setdefault(size, []).append(item)\nprint(by_size)\n')
    out = run(src)
    ok(out == "{'M': ['Cap'], 'L': ['Jeans'], 'S': ['Cap']}\n")
    t += ('## Explained: `setdefault()` to start a group\n\n`setdefault(size, [])` gives the list of a size that is there; for a new '
          'size it first adds an empty list and gives that. Either way, `append()` adds the item to the right list. '
          '(Section 15.9\'s online programs group the same way with `if size not in by_size`.)\n\n' + prog(src))
    t += ('## Explained: Which one do I need? Removing\n\n' + pic('c15-remove-choice.png', 'A chart of questions that leads to '
          'clear(), popitem(), pop(k, None), pop(k) or del', 600) +
          '*Answer the questions from the top: the first Yes gives the statement to use.*\n\n')
    src = PRICES + '\nwhile prices:\n    item, price = prices.popitem()\n    print(item, price)\nprint(prices)\n'
    out = run(src)
    ok(out == 'Socks 149\nCap 299\nJeans 1299\nT-shirt 499\n{}\n')
    t += ('## Sometimes asked: `popitem()` in a loop\n\nPredict the output first. `while prices:` goes on as long as the dictionary is not '
          'empty; each `popitem()` removes the pair added last and gives it back, so the pairs come out **newest '
          'first**.\n\n' + code(numbered(src), 'text') + '\n' + answer_box(code(out, 'text') + '\nThe loop stops when '
          '`prices` is empty: `{}` counts as `False`.'))
    t += flows(['third'], 'A recent school paper asked for a third dictionary made from two, with the values of the '
               'common keys added (the book\'s Q23 does the same with `get()`).\n\n',
               heading='## Sometimes asked: A third dictionary from two')
    src = (PRICES + '\nitem = input("Item: ")\nif item in prices:\n    print("Price:", prices[item])\nelse:\n'
           '    prices[item] = int(input("New item. Price: "))\n    print("Added:", item, prices[item])\nprint(len(prices), "items")\n')
    out, _ = screen(src, ['Scarf', '349'])
    ok(out.endswith('Added: Scarf 349\n5 items\n'))
    t += ('## Explained: Look up, or add\n\nThe owner types an item: a known item shows its price; a new one is added with the price '
          'she types.\n\n' + prog(src, ['Cap']) + prog(src, ['Scarf', '349']))
    steps = 'd = {"a": 1, "b": 2}\nd["c"] = 3\nd["a"] = 10\nd.pop("b")\nd.setdefault("d", 4)\nd.setdefault("a", 0)\n' \
            'd.update({"a": 0, "e": 5})\nd.popitem()\ndel d["c"]'
    tb, rows, err = state_table(steps, ['d'], head_line='Statement')
    ok(not err and rows[-1][1][0] == "{'a': 0, 'd': 4}")
    t += ('## Practice: The dictionary after each statement\n\nA drill. Each statement works on the dictionary the one before left. '
          'Write `d` after each, then open the answer.\n\n' + code(steps) + '\n' + answer_box(tb))
    write('more-15-4-changing.md', t)


# ================================================================ O8: 15.5
def page_155():
    t = head('Online for 15.5: traversing a dictionary', 'section 15.5',
             'The three loops on more dictionaries, views on more examples, the flowcharts of the reverse lookup and of '
             'the cure for deleting in a loop, and swapping keys and values.')
    src = ('stock = {"S": 12, "M": 0, "L": 5}\ntotal = 0\nfor size in stock:\n    total = total + stock[size]\n'
           'print("Pieces:", total)\nfor n in stock.values():\n    if n == 0:\n        print("A size is sold out")\n'
           'for size, n in stock.items():\n    print(size, "*" * n)\n')
    out = run(src)
    ok(out.startswith('Pieces: 17\nA size is sold out\nS ************\nM \nL *****\n'))
    t += ('## Practice: The three loops on the stock\n\nThe keys to add up the stock (reading each value by its key), the values to '
          'find a size sold out, and the pairs to draw a bar of stars for each size.\n\n' + prog(src))
    tb, rs = table('stock = {"S": 12, "M": 0, "L": 5}',
                   ['type(stock.keys())', 'list(stock.items())', 'len(stock.values())', '"S" in stock.keys()',
                    '12 in stock.values()', '("S", 12) in stock.items()', 'sorted(stock.items())', 'list(stock)[-1]',
                    'stock.items()[0]'])
    ok(rs[5][1] == 'True' and rs[6][1] == "[('L', 5), ('M', 0), ('S', 12)]" and rs[8][0] == 'error')
    t += ('## Explained: Views on more examples\n\nA view can be counted with `len()`, asked with `in`, turned into a list, and '
          'sorted (`sorted()` gives a list), but not read by position. `in` on `items()` asks about a whole pair.\n\n' + tb)
    tb, rs = table('stock = {"S": 12, "M": 0, "L": 5}',
                   ['tuple({1: "1", 2: "2"})', 'tuple(stock)', 'tuple(stock.values())', 'tuple(stock.items())'])
    ok(rs[0][1] == '(1, 2)' and rs[1][1] == "('S', 'M', 'L')" and rs[2][1] == '(12, 0, 5)'
       and rs[3][1] == "(('S', 12), ('M', 0), ('L', 5))")
    t += ('## Explained: `tuple()` and `list()` of a dictionary\n\nLike a loop, `tuple()` and `list()` go through a dictionary by '
          'its **keys**, so `tuple({1: "1", 2: "2"})` is `(1, 2)`, the keys only. To keep the values or the pairs, '
          'convert the view instead.\n\n' + tb)
    t += flows(['reverse', 'cure'],
               'Finding a key from a value needs a loop over the pairs; deleting needs a list of the keys made before the '
               'loop.\n\n')
    t += flows(['invert'], 'Swapping keys and values builds a **new** dictionary, with each value as a key.\n\n',
               heading='## Sometimes asked: Swapping keys and values')
    t += three_parts('thinking that swapping keys and values keeps every pair',
                     '`by_price` has as many pairs as `prices`.',
                     'two items with the same price give the same new key; keys are unique, so the later item replaces '
                     'the earlier one: 299 keeps only `"Belt"`.',
                     'swap only when the values are all different, or keep a **list** of items for each price, as the '
                     'grouping program of section 15.9\'s online page does.')
    src = PRICES + '\nfor item in prices:\n    prices[item] = prices[item] + 50\nprint(prices)\n'
    out = run(src)
    ok(out == "{'T-shirt': 549, 'Jeans': 1349, 'Cap': 349, 'Socks': 199}\n")
    t += ('## Explained: Changing the values in a loop is allowed\n\nOnly adding or removing keys disturbs the loop; changing a value '
          'keeps the size the same.\n\n' + prog(src))
    write('more-15-5-traversing.md', t)


# ================================================================ O9: 15.6
def page_156():
    t = head('Online for 15.6: functions on a dictionary', 'section 15.6',
             'The functions on the keys and on the values of more dictionaries, what `sum()` of a dictionary adds, '
             'sorting the keys by their values, and the flowcharts of the dearest item and the highest two marks.')
    marks = 'marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}'
    tb, rs = table(marks, ['len(marks)', 'max(marks)', 'min(marks)', 'sorted(marks)', 'sorted(marks, reverse=True)',
                           'max(marks.values())', 'min(marks.values())', 'sorted(marks.values())',
                           'sum(marks.values()) / len(marks)'])
    ok(rs[1][1] == "'Riya'" and rs[2][1] == "'Aman'" and rs[5][1] == '91' and rs[8][1] == '83.75')
    t += ('## Explained: Keys or values?\n\nOn a dictionary, `max()`, `min()` and `sorted()` work on the **keys**: here the names, '
          'in alphabetical order. On `marks.values()` they work on the marks.\n\n' + code(marks) + '\n' + tb)
    tb, rs = table('', ['sum({1: "a", 2: "b", 3: "c"})', 'sum({10: 1, 20: 1}.values())', 'sum({"a": 1, "b": 2})',
                        'max({"apple": 1, "Banana": 2})', 'max({2: "x", 10: "y"})', 'max({"2": "x", "10": "y"})'])
    ok(rs[0][1] == '6' and rs[1][1] == '2' and rs[2] == ('error', "TypeError: unsupported operand type(s) for +: 'int' and 'str'"))
    ok(rs[3][1] == "'apple'" and rs[4][1] == '10' and rs[5][1] == "'2'")
    t += ('## Explained: `sum()` of a dictionary adds its keys\n\n`sum()` goes through a dictionary as a loop does, so it adds the '
          '**keys**: 1 + 2 + 3 = 6. String keys cannot be added to the starting 0. To add the values, write '
          '`sum(d.values())`. The same rule makes `max()` compare the keys: as strings, small letters come after '
          'capitals (`"a"` after `"B"`), and `"2"` after `"10"`, because the first characters decide (Chapter 12).\n\n' + tb)
    src = (marks + '\npairs = []\nfor name, m in marks.items():\n    pairs.append((m, name))\npairs.sort(reverse=True)\n'
           'print(pairs)\nfor m, name in pairs:\n    print(name, m)\n')
    out = run(src)
    ok(out.split('\n')[0] == "[(91, 'Riya'), (88, 'Kabir'), (82, 'Aman'), (74, 'Geet')]")
    t += ('## Practice: The names in the order of their marks\n\n`sorted(marks)` sorts the names. To sort by the marks, make a list '
          'of (marks, name) tuples, with the marks **first**: tuples compare item by item (Chapter 14), so the list is '
          'sorted by the marks.\n\n' + prog(src))
    t += flows(['dearest', 'highest-two'],
               '`max(prices.values())` gives the highest price but not its item: a loop finds the key. NCERT\'s exercise '
               'asks for the highest **two** values in one loop; the book\'s **Q20** answers it with `sorted()`.\n\n')
    write('more-15-6-functions.md', t)


# ================================================================ O10: 15.7
def page_157():
    t = head('Online for 15.7: copying a dictionary', 'section 15.7',
             'Two names and a copy traced line by line, a shallow copy that shares a list kept as a value, and the '
             'flowchart of the sale program.')
    src = 'a = {"Cap": 299}\nb = a\nc = a.copy()\nb["Cap"] = 249\nc["Socks"] = 149\nd = dict(a)'
    tb, rows, err = state_table(src, ['a', 'b', 'c'])
    ok(rows[3][1] == ["{'Cap': 249}", "{'Cap': 249}", "{'Cap': 299}"])
    tb2, rs = table(src, ['a is b', 'a is c', 'a == b', 'a == c', 'd == a', 'd is a'])
    ok(rs[0][1] == 'True' and rs[1][1] == 'False' and rs[5][1] == 'False')
    t += ('## Explained: Two names and a copy, line by line\n\n`b = a` ties a second name to the same dictionary; `a.copy()` and '
          '`dict(a)` make new ones. A change through `b` shows in `a`; a change to `c` does not.\n\n' + tb +
          '`is` asks "the same dictionary?", `==` asks "the same pairs?" (Chapter 8):\n\n' + tb2)
    src = 'sizes = {"Cap": ["S", "M"]}\nnew = sizes.copy()\nnew["Cap"].append("L")\nnew["Belt"] = ["M"]\nnew["Cap"] = ["XL"]'
    tb, rows, err = state_table(src, ['sizes', 'new'])
    ok(rows[2][1] == ["{'Cap': ['S', 'M', 'L']}", "{'Cap': ['S', 'M', 'L']}"])
    ok(rows[4][1] == ["{'Cap': ['S', 'M', 'L']}", "{'Cap': ['XL'], 'Belt': ['M']}"])
    t += ('## Beyond the syllabus: A shallow copy shares a list\n\n`copy()` makes a new dictionary with the same keys and the **same values**. '
          'When a value is a list, both dictionaries hold that one list: an `append()` through the copy shows in the '
          'original (line 3). Giving a key a **new** value, as lines 4 and 5 do, changes only the copy. (A copy that '
          'copies the lists too, a deep copy, is on the Further-study page.)\n\n' + tb)
    t += flows(['sale'], '', heading='## Explained: The flowchart of the sale prices on a copy')
    write('more-15-7-copying.md', t)


# ================================================================ O11: 15.8
def page_158():
    t = head('Online for 15.8: records as values', 'section 15.8',
             'Records and lists as values on more examples, a dictionary as a value (beyond the syllabus) with the book\'s '
             'figure in colour, and the flowchart of the records program.')
    staff = 'staff = {"E1": ("Alice", 32000), "E2": ("Bob", 28000), "E3": ("Carol", 30000)}'
    tb, rs = table(staff, ['staff["E2"]', 'staff["E2"][0]', 'staff["E3"][1] + 1000', 'len(staff["E1"])',
                           'staff["E4"][0]'])
    ok(rs[1][1] == "'Bob'" and rs[2][1] == '31000' and rs[4] == ('error', "KeyError: 'E4'"))
    t += ('## Explained: A record under an employee code\n\nThe code is the key (no two members of staff share it); the value is the '
          'record (name, salary). Reading a field takes two steps: the key, then the position.\n\n' + code(staff) + '\n' + tb)
    src = (staff + '\nfor code, (name, salary) in staff.items():\n    if salary >= 30000:\n        print(code, name)\n')
    out = run(src)
    ok(out == 'E1 Alice\nE3 Carol\n')
    t += ('A loop over `items()` can unpack the record too, with brackets around its two names:\n\n' + prog(src))
    src = ('carts = {"Riya": ["Cap", "Socks"], "Aman": ["Jeans"]}\ncarts["Aman"].append("Belt")\ncarts["Geet"] = []\n'
           'for name, cart in carts.items():\n    print(name, len(cart), cart)\n')
    out = run(src)
    ok(out == "Riya 2 ['Cap', 'Socks']\nAman 2 ['Jeans', 'Belt']\nGeet 0 []\n")
    t += ('## Sometimes asked: A list as a value\n\nA record (a tuple) cannot change; a **list** as the value can grow. Each customer\'s cart '
          'is a list kept under the customer\'s name: line 2 appends to Aman\'s list in place.\n\n' + prog(src))
    box = ('## Beyond the syllabus: A dictionary as a value\n\nThe book\'s figure of section 15.8, in colour: '
           '`marks[103][1]` is read in two steps, the key first and then the position inside the record.\n\n'
           + pic('c15-col-record.png', 'The record dictionary marks: each roll number leads to a (name, marks) tuple; '
                 'marks[103][1] is read in two steps, the key 103 gives the record and the position 1 gives 91', 990) +
           'The value may itself be a dictionary: each member of staff\'s details under names. It is read in the same two '
           'steps: `staff["Bob"]` gives Bob\'s dictionary, and `["sales"]` the value in it.\n\n')
    setup = 'staff = {"Alice": {"sales": 45, "city": "Noida"}, "Bob": {"sales": 38, "city": "Pune"}}'
    tb, rs = table(setup, ['staff["Bob"]', 'staff["Bob"]["sales"]', 'staff["Alice"]["city"]', 'len(staff["Alice"])',
                           '"city" in staff', '"city" in staff["Bob"]', 'staff["Bob"]["age"]'])
    ok(rs[1][1] == '38' and rs[4][1] == 'False' and rs[6] == ('error', "KeyError: 'age'"))
    src = setup + '\nstaff["Bob"]["sales"] = staff["Bob"]["sales"] + 5\nfor name in staff:\n    print(name, staff[name]["sales"])\n'
    out = run(src)
    ok(out == 'Alice 45\nBob 43\n')
    box += code(setup) + '\n' + tb + '`"city" in staff` is `False`: `in` asks about the keys of `staff`, the names. A '\
        'value inside is changed in the same two steps:\n\n' + prog(src)
    t += further_box(box)
    t += flows(['records'], '', heading='## Explained: The flowchart of the names above 75')
    write('more-15-8-records.md', t)


# ================================================================ O12: 15.9
def page_159():
    t = head('Online for 15.9: programs with dictionaries', 'section 15.9',
             'The flowcharts of the five programs of the section, and four more programs, NCERT\'s case study SMIS among '
             'them, each with its flowchart and its runs.')
    t += ('**The counting pattern.** The book\'s figure of section 15.9: is the character already a key? Yes: add 1 to '
          'its count. No: start its count at 1. The one line with `get()` does both. To watch the dictionary grow '
          'character by character, open [Count as you go](see-it-count-as-you-go.md).\n\n'
          + pic('c15-count-flow-v5-2.png', 'The counting pattern: for each character, is it a key of counts? Yes: add 1; '
                'No: start at 1; boxes 2 to 4 in one line with get()', 990))
    t += flows(['count', 'count2', 'salaries', 'above75', 'mode', 'words'],
               'The printed input is drawn in orange; other inputs are given under each program.\n\n')
    t += flows(['votes', 'group', 'two-lists', 'smis'],
               'Four more problems that school papers and NCERT ask, rewritten for the store and the class. The menu of '
               'customers\' phone numbers is printed in the book as **Q25**: its flowchart is on the [Flowcharts of the '
               'programs page](practice-flowcharts-of-the-programs.md#q25).\n\n',
               heading='## Practice: More programs')
    write('more-15-9-programs.md', t)


# ================================================================ O14: 15.10
def page_1510():
    t = head('Online for 15.10: dictionary or list?', 'section 15.10',
             'The book\'s table with every cell run by Python, `==` on more pairs of dictionaries (two recent papers\' '
             'questions answered in full), `<` and `>` refused, ordered or unordered, and ten situations to choose for.')
    tb, rs = table('d = {"Cap": 299}\nL = [299, 149]',
                   ['d["Cap"]', 'L[0]', 'd[0]', 'L[0:1]', 'd[0:1]', '{"a": 1, "a": 2}', '[1, 1]', '299 in d',
                    '299 in L', 'd == {"Cap": 299}', '{"a": 1, "b": 2} == {"b": 2, "a": 1}', '[1, 2] == [2, 1]'])
    ok(rs[2] == ('error', 'KeyError: 0') and rs[4][0] == 'error' and rs[5][1] == "{'a': 2}")
    ok(rs[10][1] == 'True' and rs[11][1] == 'False')
    t += '## Explained: The table, run\n\n' + tb
    ok(rs[4][1] == 'KeyError: slice(0, 1, None)', rs[4])
    t += ('\nThe table was run by Python 3.12. Before Python 3.12, `d[0:1]` stops with `TypeError: unhashable type: '
          "'slice'` instead: older school computers and answer keys may show that form, and either is accepted.\n")
    src = ('d1 = {"alice": 32000, "bob": 28000}\nd2 = {"bob": 28000, "alice": 32000}\nd3 = {"alice": 32000}\n'
           'print("alice" in d1, 32000 in d1)\nprint(d1 == d2, d1 != d3)\nprint(d1 == d3)\n')
    out = run(src)
    ok(out == 'True False\nTrue True\nFalse\n')
    m = message_of(src + 'print(d1 > d2)\n')
    ok(m == "TypeError: '>' not supported between instances of 'dict' and 'dict'")
    t += ('## Practice: `==` on more pairs\n\nTwo dictionaries are equal when they hold the **same pairs**; the order in which the '
          'pairs were added does not matter. `!=` is the opposite. Two questions of recent school papers, rewritten:\n\n'
          '**Question 1.** Predict the output of the program below, and say what a last line `print(d1 > d2)` would '
          'do.\n\n' + code(numbered(src), 'text') + '\n' + answer_box(
              code(out, 'text') + f'\n`32000 in d1` is `False`: `in` tests the keys. `d1` and `d2` hold the same two '
              f'pairs, so they are equal. `print(d1 > d2)` stops with `{m}`: dictionaries cannot be put in order.'))
    # book v6 prints the other paper's question (two names, update() and pop()) as Q9 (O-D): a copy against a name here
    src = 'a = {"S": 1}\nb = a.copy()\nc = a\na["M"] = 2\nprint(a == b, a == c, b != c)\nprint(len(b), len(c))\n'
    out = run(src)
    ok(out == 'False True True\n1 2\n')
    t += ('**Question 2.** The book\'s **Q9** asks about two names for one dictionary. Here a copy and a second name meet. '
          'Predict the output.\n\n' + code(numbered(src), 'text') + '\n' + answer_box(
        code(out, 'text') + '\n`b` is a copy made in line 2, so the pair added in line 4 is not in it: `a == b` is `False`. '
        '`c` is a second name for `a`, so it sees the new pair: `a == c` is `True`, and `b != c` is `True`.'))
    t += ('## Explained: Ordered or unordered?\n\nA dictionary has **no positions**: in that sense it is unordered, as the syllabus '
          'says, and `d[0]` is a key, never "the first pair". Since Python 3.7 it **keeps the order in which the pairs '
          'were added**: loops and `print()` show that order, and `popitem()` takes the newest pair. `==` ignores the '
          'order. For the assertion "(A) Items in dictionaries are unordered. (R) We may not get back the data in the '
          'order in which we entered it", the answer is (c): A is true, R is false.\n\n'
          '**Dictionary, list or tuple?** The book\'s figure of section 15.10 asks two questions about the values: is each '
          'value found by a name (a dictionary), and if not, will the values change (a list) or not (a tuple)?\n\n'
          + pic('c15-choose-v5-2.png', 'Two questions about the values: found by a key? Yes: a dictionary. No: will it '
                'change? Yes: a list; No: a tuple', 990))
    sit = [('The price of each item, found by its name', 'Dictionary'),
           ('The items in a customer\'s cart, in the order added', 'List'),
           ('The marks of each roll number', 'Dictionary'),
           ('The sizes sold today, one after another, with repeats', 'List'),
           ('How many times each size was sold', 'Dictionary'),
           ('The top three items, in order', 'List'),
           ('The phone number of each friend', 'Dictionary'),
           ('The temperature at each hour from 0 to 23', 'List (the hour is the position)'),
           ('The capital of each state', 'Dictionary'),
           ('The steps of a recipe in an app', 'List')]
    t += ('## Practice: Dictionary or list? Ten situations\n\nAsk: is each value found by a **name** (a dictionary), or are the '
          'values kept in an **order** and reached by position (a list)?\n\n| Situation | Choose |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in sit) + '\n')
    write('more-15-10-dictionary-or-list.md', t)


# ================================================================ O16: sometimes asked
def page_sometimes():
    t = head('Sometimes asked: more on dictionaries', 'sections 15.5 to 15.9',
             'A list of dictionaries and a dictionary of lists, the items sorted by price, and where the book answers '
             'NCERT\'s exercises on dictionaries.')
    src = ('rows = [{"item": "Cap", "price": 299}, {"item": "Jeans", "price": 1299}, {"item": "Socks", "price": 149}]\n'
           'total = 0\nfor row in rows:\n    total = total + row["price"]\nprint(rows[1]["item"], total)\n'
           'cols = {"item": ["Cap", "Jeans", "Socks"], "price": [299, 1299, 149]}\nprint(cols["item"][1], sum(cols["price"]))\n')
    out = run(src)
    ok(out == 'Jeans 1747\nJeans 1747\n')
    t += ('## A list of dictionaries, or a dictionary of lists\n\nA table of rows can be kept two ways. A **list of '
          'dictionaries** keeps one dictionary per row: `rows[1]["item"]` reads row 1, then its field. A **dictionary of '
          'lists** keeps one list per column: `cols["item"][1]` reads the column, then position 1. Both give the same '
          'answers; the first suits adding a row, the second adding up a column.\n\n' + prog(src))
    src = ('prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}\npairs = []\nfor item in prices:\n'
           '    pairs.append((prices[item], item))\nfor price, item in sorted(pairs):\n    print(item, price)\n')
    out = run(src)
    ok(out == 'Socks 149\nCap 299\nT-shirt 499\nJeans 1299\n')
    t += ('## The items from the cheapest\n\nA list of (price, item) tuples, sorted, puts the items in the order of their '
          'prices (see also the section 15.6 page).\n\n' + prog(src))
    # book v7 (O-D): NCERT's exercises are printed in v6 (Q11, Q12, Q20, Q25); here they are pointed to, not repeated
    t += ("## NCERT's exercises, where they are\n\nThe book now prints NCERT's exercises on dictionaries as questions of "
          'its own, each with its answer:\n\n'
          '- **The odd positions** (`ODD`, which keys and values): **Q11**, the items on the shelves 1, 3, 5, 7 and 9.\n'
          '- **The capitals of the states** (`stateCapital`, predict the output): **Q12**, the store\'s main branch in '
          'each state.\n'
          '- **The highest two values**: **Q20** with `sorted()`, and in one loop with its flowchart on the '
          '[section 15.6 page](more-15-6-functions.md#highest-two).\n'
          '- **A phone book with a menu** (friends\' numbers: add, show, delete, change, search, sort): **Q25**, the '
          'customers\' phone numbers, with its flowchart on the [Flowcharts of the programs page]'
          '(practice-flowcharts-of-the-programs.md#q25).\n'
          '- **The number in words** (Program 10-8): the book\'s **Program 4**, with its flowchart on the '
          '[section 15.9 page](more-15-9-programs.md#words).\n'
          '- **The case study SMIS** (the records of the students): written without functions, with its flowchart, on the '
          '[section 15.9 page](more-15-9-programs.md#smis).\n\n')
    write('sometimes-asked-more-on-dictionaries.md', t)


# ================================================================ O17: further study
def page_beyond():
    t = head('More about dictionaries: further study', 'sections 15.2, 15.7 and 15.9',
             'Not in the syllabus: `hash()`, `fromkeys()` with a list, `zip()`, a comprehension, a deep copy, `json`, '
             '`Counter`, and tuple keys for a grid with few filled cells.')
    tb, rs = table('', ['hash("Cap") == hash("Cap")', 'hash(1) == hash(1.0) == hash(True)', 'hash((1, 2)) == hash((1, 2))',
                        'hash([1, 2])', 'hash({"a": 1})', 'hash((1, [2]))'])
    ok(rs[0][1] == 'True' and rs[1][1] == 'True' and rs[3] == ('error', "TypeError: unhashable type: 'list'"))
    ok(rs[5] == ('error', "TypeError: unhashable type: 'list'"))
    t += ('## `hash()`: how a dictionary finds a key\n\n`hash()` works a whole number out of a value; the dictionary uses '
          'it to choose where to keep the pair. Equal values give equal hashes, which is why `1`, `1.0` and `True` are one '
          'key. A list or a dictionary has no hash, because it could change; a tuple holding a list has none either. '
          '(The hash of a string differs from one run of Python to the next, so the numbers themselves are not shown.)\n\n'
          + tb)
    src = 'carts = dict.fromkeys(["Riya", "Aman"], [])\ncarts["Riya"].append("Cap")\nprint(carts)\n'
    out = run(src)
    ok(out == "{'Riya': ['Cap'], 'Aman': ['Cap']}\n")
    t += ('## `fromkeys()` with a list as the value\n\nEvery key gets the **same** list, not a list of its own, so an '
          '`append()` for one customer shows for all. A loop, or the comprehension below, gives each key its own list.\n\n'
          + prog(src))
    src = ('items = ["T-shirt", "Jeans", "Cap"]\nprices = [499, 1299, 299]\nprint(dict(zip(items, prices)))\n'
           'carts = {name: [] for name in ["Riya", "Aman"]}\ncarts["Riya"].append("Cap")\nprint(carts)\n'
           'sale = {k: v * 90 // 100 for k, v in zip(items, prices)}\nprint(sale)\n')
    out = run(src)
    ok(out == "{'T-shirt': 499, 'Jeans': 1299, 'Cap': 299}\n{'Riya': ['Cap'], 'Aman': []}\n"
              "{'T-shirt': 449, 'Jeans': 1169, 'Cap': 269}\n")
    t += ('## `zip()` and a comprehension\n\n`zip(items, prices)` pairs the two lists position by position, and `dict()` '
          'makes the pairs a dictionary: the "dictionary from two lists" program in one line. A **dictionary '
          'comprehension**, `{key: value for … in …}`, builds a dictionary in one line from a loop (Class XII).\n\n'
          + prog(src))
    src = ('import copy\nsizes = {"Cap": ["S", "M"]}\nshallow = sizes.copy()\ndeep = copy.deepcopy(sizes)\n'
           'sizes["Cap"].append("L")\nprint(shallow)\nprint(deep)\n')
    out = run(src)
    ok(out == "{'Cap': ['S', 'M', 'L']}\n{'Cap': ['S', 'M']}\n")
    t += ('## A deep copy\n\n`copy.deepcopy()`, from the module `copy` (modules: Chapter 16), copies the lists inside as '
          'well, so the copy shares nothing.\n\n' + prog(src))
    src = ('import json\norder = {"id": 1042, "paid": True, "items": ["Cap", "Socks"], "note": None}\n'
           'print(json.dumps(order))\n')
    out = run(src)
    ok(out == '{"id": 1042, "paid": true, "items": ["Cap", "Socks"], "note": null}\n')
    t += ('## A dictionary as JSON\n\nApps send dictionaries to each other as **JSON** text. `json.dumps()` writes a '
          'dictionary in that form: double quotes always, `true`, `false` and `null` for `True`, `False` and `None`.\n\n'
          + prog(src))
    src = 'from collections import Counter\ntally = Counter("good fit good price")\nprint(tally["o"], tally[" "])\nprint(tally.most_common(2))\n'
    out = run(src)
    ok(out == "4 3\n[('o', 4), (' ', 3)]\n")
    t += ('## `Counter`: counting done for you\n\n`collections.Counter` counts each item of what it is given, as the book\'s '
          'Program 1 does, and `most_common()` gives the commonest first (a tie keeps the order first met).\n\n' + prog(src))
    src = ('seats = {(1, 4): "Riya", (3, 2): "Aman"}\nfor row in range(1, 4):\n    line = ""\n    for col in range(1, 5):\n'
           '        line = line + ("X" if (row, col) in seats else ".")\n    print(line)\n')
    out = run(src)
    ok(out == '...X\n....\n.X..\n')
    t += ('## Tuple keys for a grid with few filled cells\n\nA hall of 3 rows and 4 seats has two seats booked. A nested '
          'list would keep all 12 seats; a dictionary with (row, seat) keys keeps only the two booked ones.\n\n' + prog(src))
    write('beyond-more-about-dictionaries.md', t)


# ================================================================ O18: bridge
def page_bridge():
    t = head('Bridge to Class XII: a stack from a dictionary', 'section 15.8',
             'Not in the Class XI syllabus: the Class XII question "push the items of a dictionary that pass a test onto a '
             'stack, then pop them", written first without functions, then as Class XII writes it.')
    t += ('**A stack** is a list used from one end only: `append()` puts an item on the top (a **push**), and `pop()` takes '
          'the top item off (a **pop**). The last item pushed is the first popped, like plates on a pile. Class XII papers '
          'often ask: "a dictionary holds items and prices; push the items priced above a limit onto a stack, then pop '
          'and display them until the stack is empty". Every step is Class XI work: a loop over a dictionary, a test, '
          '`append()`, `pop()`.\n\n')
    src = (PRICES + '\nstack = []\nfor item in prices:\n    if prices[item] > 300:\n        stack.append(item)\n'
           'print("Stack:", stack)\nwhile stack:\n    print("Popped:", stack.pop())\nprint("Stack empty")\n')
    out = run(src)
    ok(out == "Stack: ['T-shirt', 'Jeans']\nPopped: Jeans\nPopped: T-shirt\nStack empty\n")
    t += ('## In Class XI words\n\n' + prog(src) + 'Lines 3 to 5 **push** each item priced above 300; lines 7 and 8 '
          '**pop** until the stack is empty (`while stack:` is `False` for an empty list). The items come off in the '
          'opposite order.\n\n')
    src = (PRICES + '\nstack = []\n\ndef push(d):\n    for item in d:\n        if d[item] > 300:\n            stack.append(item)\n\n'
           'def pop_all():\n    while stack:\n        print(stack.pop(), end=" ")\n    print()\n\npush(prices)\npop_all()\n')
    out = run(src)
    ok(out == 'Jeans T-shirt \n')
    t += ('## As Class XII writes it\n\nIn Class XII the two parts are **functions**, written with `def`, and called by '
          'name.\n\n' + prog(src))
    # the syllabus-markers hook groups a page by its file name; this one is further study, said in front matter
    write('bridge-to-class-xii.md', '---\nsyllabus: further\n---\n\n' + t)


# ================================================================ O-I: the Exam Bytes of book v7
def exam_bytes():
    """O-I of plan v6-1: the 22 Exam Bytes of book v7, in the order of the book, each fact checked by Python (Chapter
    14's page is the model). Each byte is found by its first words, not by its position."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(15)
    t = ('# Revise: Exam Bytes of Chapter 15\n\n*Chapter 15 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all 22 of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', F.MD, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 22, len(blocks))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt, b[:40])
        where = (f'Section {sec.split()[0]}' if re.match(r'15\.\d+ ', sec) else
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

    R = 'review = "good fit good price"\ncounts = {}\nfor ch in review:\n    counts[ch] = counts.get(ch, 0) + 1\n'
    ok(val('{1: "a", 1.0: "b", True: "c"}') == "{1: 'c'}" and "`{1: 'c'}`" in by('1, 1.0 and True'))
    ok(message_of('d = {"Cap": 299}\nx = d["Hat"] + 1') == "KeyError: 'Hat'" and '`KeyError`' in by('A missing key on'))
    ok(run('d = {}\nprint(d.setdefault("Hat"), d)\n') == "None {'Hat': None}\n" and '`"Hat": None`' in by('`setdefault()` with'))
    ok(run('prices = {"Cap": 299, "Socks": 149}\nprices["Cap"] = 249\nprices["Wallet"] = 399\nprint(list(prices))\n')
       == "['Cap', 'Socks', 'Wallet']\n" and '`"Wallet"` last' in by('A changed value'))
    ok(run('prices = {"Cap": 299, "Socks": 149}\nk, v = prices.popitem()\nprint(k, v)\n') == 'Socks 149\n'
       and '`Socks` and 149' in by('Unpack what'))
    P2 = 'prices = {"Cap": 299, "Socks": 149}\n'
    ok(run(P2 + 'print(149 in prices.values(), 149 in prices, "Cap" in prices.keys())\n') == 'True False True\n'
       and '`149 in prices` is `False`' in by('`in` on a view'))
    ok(val('list({"Cap": 299, "Socks": 149}.items())[0]') == "('Cap', 299)" and "`('Cap', 299)`" in by('The first pair'))
    ok(message_of('marks = {103: ("Riya", 91)}\nmarks["103"]') == "KeyError: '103'" and "`KeyError: '103'`" in by('103 is not'))
    ok(run(R + 'print(len(counts), sum(counts.values()), len(review), counts[" "])\n') == '11 19 19 3\n'
       and 'is 11' in by('Two different counts') and 'is 3' in by('A space is'))
    ok(run('review = "good fit good price"\ncounts = dict.fromkeys(review, 0)\nfor ch in review:\n'
           '    counts[ch] = counts[ch] + 1\nprint(counts["o"])\n') == '4\n' and 'dict.fromkeys(review, 0)' in by('Start every'))
    ok(run('review = "good fit good price"\nc = {}\nfor w in review.split():\n    c[w] = c.get(w, 0) + 1\nprint(c)\n')
       == "{'good': 2, 'fit': 1, 'price': 1}\n" and "`{'good': 2, 'fit': 1, 'price': 1}`" in by('Words, not'))
    ok(val('({} == dict(), len({}))') == '(True, 0)' and '`len({})` is 0' in by('Two empty'))
    ok(val('dict(a=1, b=2)') == "{'a': 1, 'b': 2}" and "`{'a': 1, 'b': 2}`" in by('Names become'))
    ok(val('sorted({"b": 2, "a": 1})') == "['a', 'b']" and "`['a', 'b']`" in by('`sorted()` never'))
    ok(val('list({"Cap": 299, "Belt": 349}.values())') == '[299, 349]' and '`[299, 349]`' in by('Values in the order'))
    ok(message_of('d = {"Cap": 299}\nd[0]') == 'KeyError: 0' and '`KeyError: 0`' in by('`d[0]` is not'))
    ok(run('d = {}\na = d.get("Hat", 0)\nb = len(d)\nc = d.setdefault("Hat", 0)\nprint(a, b, c, d)\n')
       == "0 0 0 {'Hat': 0}\n" and 'Both give back 0' in by('`get()` only reads'))
    ok(run('d = {"Cap": 1}\nprint(d.copy() == dict(d) == d, d.copy() is d, dict(d) is d)\ne = d\nprint(e is d)\n')
       == 'True False False\nTrue\n' and 'only a second name' in by('Two ways to copy'))
    ok(run('d = {"a": 1, "b": 2}\nfor k in d:\n    print(k, d[k])\nfor k, v in d.items():\n    print(k, v)\n')
       == 'a 1\nb 2\na 1\nb 2\n' and 'the same lines' in by('Two loops'))
    ok(run('contacts = {"Riya": "1"}\nprint(contacts.pop("Dev", None), contacts.pop("Riya", None), contacts)\n')
       == 'None 1 {}\n' and 'no `KeyError`' in by('Delete without'))
    ok(run('contacts = {"Riya": 1, "Aman": 2}\nfor name in sorted(contacts):\n    print(name)\nprint(list(contacts))\n')
       == "Aman\nRiya\n['Riya', 'Aman']\n" and 'keeps the order of adding' in by('Sorted, but not'))
    t += ('Each Exam Byte is also a card on the [flashcards page](flashcards.md). Every value on this page was checked by '
          'running Python.\n\n')
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-A and O-J of plan v6-1): every "Online for 15.x" paragraph of the newest book version names labelled
    items; each is a labelled heading of its page, in the printed order, and the page has no other labelled heading. The
    count in words ("Four items", "Two parts") must equal the items named. Code spans are masked before the *...* labels
    are read."""
    pages = {'15.1': 'more-15-1-why-a-dictionary.md', '15.2': 'more-15-2-creating.md', '15.3': 'more-15-3-reading.md',
             '15.4': 'more-15-4-changing.md', '15.5': 'more-15-5-traversing.md', '15.6': 'more-15-6-functions.md',
             '15.7': 'more-15-7-copying.md', '15.8': 'more-15-8-records.md', '15.9': 'more-15-9-programs.md',
             '15.10': 'more-15-10-dictionary-or-list.md'}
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


# ================================================================ O1 index and O25
PAGES = [  # file, title, group, section
    ('revise-chapter-map.md', 'The whole chapter map', 'syllabus', 'the whole chapter'),
    ('more-15-1-why-a-dictionary.md', 'Online for 15.1: the mapping in colour, three examples, lookup times', 'syllabus', '15.1'),
    ('see-it-mapping-explorer.md', 'Dictionary lab: the mapping explorer', 'syllabus', '15.1 to 15.7'),
    ('more-15-2-creating.md', 'Online for 15.2: every way to make one, equal keys, an empty dictionary', 'syllabus', '15.2'),
    ('more-15-3-reading.md', 'Online for 15.3: `get()` and `in`, a value 0, keys that must match', 'syllabus', '15.3'),
    ('more-15-4-changing.md', 'Online for 15.4: `update()`, which removal, `popitem()` in a loop, a drill', 'syllabus', '15.4'),
    ('more-15-5-traversing.md', 'Online for 15.5: the loops, views, swapping keys and values', 'syllabus', '15.5'),
    ('more-15-6-functions.md', 'Online for 15.6: keys or values, `sum()`, the highest two', 'syllabus', '15.6'),
    ('more-15-7-copying.md', 'Online for 15.7: two names and a copy, a shared list', 'syllabus', '15.7'),
    ('more-15-8-records.md', 'Online for 15.8: records and lists as values, the record figure in colour', 'syllabus', '15.8'),
    ('more-15-9-programs.md', 'Online for 15.9: the five programs, four more, NCERT\'s SMIS', 'syllabus', '15.9'),
    ('see-it-count-as-you-go.md', 'Count as you go', 'syllabus', '15.9'),
    ('more-15-10-dictionary-or-list.md', 'Online for 15.10: the table run, `==` on more pairs', 'syllabus', '15.10'),
    ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs: the sections and the questions', 'syllabus', 'every section, the questions'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 25 exam tips of the chapter', 'syllabus', 'the whole chapter'),
    ('questions/index.md', 'Questions with answers, by type', 'syllabus', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'syllabus', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'syllabus', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 15 cheat sheet (printable A4)', 'syllabus', 'the whole chapter'),
    ('practice-colab-notebook.md', 'Dictionaries notebook', 'syllabus', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'syllabus', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'syllabus', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'syllabus', 'end of the chapter'),
    ('sometimes-asked-more-on-dictionaries.md', 'Lists of dictionaries, sorting by price, where NCERT\'s exercises are', 'sometimes', '15.5 to 15.9'),
    ('beyond-more-about-dictionaries.md', '`hash()`, `zip()`, a comprehension, a deep copy, JSON, `Counter`', 'further', '15.2, 15.7, 15.9'),
    ('bridge-to-class-xii.md', 'Bridge to Class XII: a stack from a dictionary', 'further', '15.8'),
    ('compare-dictionaries-in-java-and-c.md', 'Dictionaries in Python, maps in Java, and C', 'further', '15.10'),
]
GROUPS = [('syllabus', 'For the exam', 'In syllabus'), ('sometimes', 'Sometimes asked', 'Sometimes asked'),
          ('further', 'Further study (not in syllabus)', 'Not in syllabus')]
NCERT = [('10.7 Introduction to dictionaries', '15.1'), ('10.7.1 Creating a dictionary', '15.2'),
         ('10.7.2 Accessing items in a dictionary', '15.3'), ('10.8 Dictionaries are mutable: adding, modifying', '15.4'),
         ('10.9 Dictionary operations: membership', '15.3'), ('10.10 Traversing a dictionary', '15.5'),
         ('10.11 Dictionary methods and built-in functions', '15.2 to 15.7'),
         ('10.12 Manipulating dictionaries (programs)', '15.9 (Program 4 is NCERT\'s Program 10-8)'),
         ('Case study SMIS (students\' records)', '15.9 (*In NCERT*; online without functions)'),
         ('Copying, records as values, dictionary or list (not sections of NCERT)', '15.7, 15.8, 15.10')]


def index():
    t = ('# Chapter 15: Dictionaries\n\nThe online pages of Chapter 15 of *Computer Science with Python, CBSE Class XI*, '
         'in three groups. The tag says whether a page is for the exam.\n\n'
         + pic('c15-col-price-screen.png', 'The price list of a shopping app: a customer taps Cap, and the lookup '
               'prices["Cap"] goes straight to 299') +
         '*The store\'s price list on a phone. A tap on "Cap" is a lookup: the key `"Cap"` leads straight to its value, '
         '299, without looking at the other items.*\n\n')
    for g, title, tag in GROUPS:
        rows = [(f, ti, s) for f, ti, gg, s in PAGES if gg == g]
        t += f'## <span class="syl-head syl-head--{g}"></span>{title}\n\n'
        t += '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, ti, s in rows:
            t += f'| [{ti}]({f}) | <span class="syl-tag syl-tag--{g}">{tag}</span> | {s} |\n'
        t += '\n'
    t += ("## For teachers: this chapter in NCERT's order\n\nNCERT teaches dictionaries in sections 10.7 to 10.12 of its "
          'chapter 10 (the first part of that chapter is tuples: Chapter 14 of this book). This book adds the syllabus\'s '
          'methods NCERT leaves out or only lists (`setdefault()`, `popitem()`, `copy()` with its trap), a section on '
          'records as values, and a section on choosing a dictionary or a list; it explains why the keys must be '
          'immutable and what "unordered" means since Python 3.7.\n\n| NCERT Class XI | This book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT))
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    nq = len(list((D / 'questions').glob('[0-9]*.md')))
    p = head('Practise and revise: Chapter 15', 'the end of the chapter',
             'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'Questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, case studies, predict the output, find the error, write the program'),
                ('see-it-mapping-explorer.md', 'Dictionary lab: the mapping explorer', 'Choose a dictionary and an operation: see the value it gives back, the dictionary afterwards, or Python\'s error'),
                ('see-it-count-as-you-go.md', 'Count as you go', 'The counting dictionary drawn after each character of a word'),
                ('practice-flowcharts-of-the-programs.md', 'Flowcharts of the programs', 'Every program of the chapter, of the sections and of the questions: flowchart, program matched to the boxes, screen, other inputs'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 25 exam tips printed in the chapter, in one place'),
                ('more-15-9-programs.md', 'More programs on dictionaries', 'The five programs of section 15.9 and four more, NCERT\'s case study SMIS among them, with their flowcharts'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
                ('practice-colab-notebook.md', 'Dictionaries notebook', 'Making, reading, changing, removing, loops, copying, the four programs; fix-it cells with self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md', nq)


if __name__ == '__main__':
    page_151()
    page_152()
    page_153()
    page_154()
    page_155()
    page_156()
    page_157()
    page_158()
    page_159()
    page_1510()
    page_sometimes()
    page_beyond()
    page_bridge()
    exam_bytes()
    index()
    promises()
    print(f'{checks[0]} checks (Python {PYV})')
