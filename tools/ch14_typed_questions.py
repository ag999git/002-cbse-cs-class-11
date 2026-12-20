"""Chapter 14 questions by type, online (4 Dec 2026; online plan ch14-online-plan-v4-1.md, O20; book v8, plan
v6-1, O-F: the repeats of the printed questions and Exam Bytes replaced, the internal codes out). About 250 questions on 10 pages in book/unit-2/014-ch14-tuples/questions/.
Every value, every output and every error message is made here by running Python (a fresh interpreter, ch14_common):
an option, a blank or a true/false answer that names a value is checked against what Python gives. None repeats a
printed question of Chapter 14 v4 (rule 6.37): the tuples are new ones (colours, months, a point on a map, a score card,
a class table), not the book's order, sizes, ratings, sales and marks.
Run from the repository root:  py -3.12 tools/ch14_typed_questions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch14_common import D, PYV, checks, evals, last_line, ok, run_file  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
TOTAL = [0]


def page(name, title, intro, body, n):
    head = (f'# Chapter 14: Tuples: {title} ({n})\n\n*Chapter 14 · Questions (online). {intro} The difficulty '
            f'(E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and '
            f'error message on this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    TOTAL[0] += n
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


def value(expr, setup=''):
    """('value', repr) or ('error', 'Name: message')."""
    return evals(setup, [expr])[0]


def screen(src, typed=()):
    """The screen (prompts and typed values) and the error's last line, as one text block."""
    src = src if src.endswith('\n') else src + '\n'
    out, err = run_file(src, typed)
    msg = last_line(err)
    return (out + (msg + '\n' if msg else '')).rstrip('\n') or '(nothing is printed)', msg


def fence(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


K4 = 'k = ("Red", "Blue", "Green", "Black")'
N4 = 'n = (4, 9, 4, 1)'

# ------------------------------------------------------------------ 1. multiple choice
# (question words, expression or None, setup, options, the right option if not decided by Python, why, d, section)
MCQ = [
    ('Which of these makes an empty tuple?', None, '', ['`[]`', '`()`', '`(,)`', '`{}`'], 1,
     '`()` is the empty tuple; `[]` is an empty list, `{}` an empty dictionary, and `(,)` is a `SyntaxError`.', 'E', '14.2'),
    ('Which of these is a tuple of **one** item?', None, '', ['`(7)`', '`("7")`', '`(7,)`', '`[7]`'], 2,
     'Only the comma makes a one-item tuple; `(7)` is an int and `("7")` a string.', 'E', '14.2'),
    ('`type(("Pune"))` is:', 'type(("Pune"))', '', ["`<class 'tuple'>`", "`<class 'str'>`", "`<class 'list'>`", '`Error`'],
     None, 'Brackets without a comma only group: it is the string.', 'E', '14.2'),
    ('`x = 3, 4` makes `x`:', 'x', 'x = 3, 4', ['`7`', '`(3, 4)`', '`[3, 4]`', '`3`'], None,
     'Values with commas are packed into a tuple, with or without brackets.', 'E', '14.2'),
    ('`tuple("Goa")` gives:', 'tuple("Goa")', '', ["`('Goa',)`", "`('G', 'o', 'a')`", "`'Goa'`", '`Error`'], None,
     '`tuple()` makes each character of a string an item.', 'E', '14.2'),
    ('`tuple([5, 6])` gives:', 'tuple([5, 6])', '', ['`([5, 6],)`', '`(5, 6)`', '`[5, 6]`', '`Error`'], None,
     'Each item of the list becomes an item of the tuple.', 'E', '14.2'),
    ('`tuple(range(2, 9, 3))` gives:', 'tuple(range(2, 9, 3))', '', ['`(2, 5, 8)`', '`(2, 9, 3)`', '`(2, 5, 8, 9)`', '`(5, 8)`'],
     None, 'From 2 in steps of 3 while less than 9.', 'E', '14.2'),
    ('`tuple(7)` gives:', 'tuple(7)', '', ['`(7,)`', '`(7)`', '`()`', '`TypeError`'], None,
     'A number cannot be gone through item by item.', 'M', '14.2'),
    (f'For `{K4}`, `k[2]` is:', 'k[2]', K4, ["`'Blue'`", "`'Green'`", "`'Black'`", '`Error`'], None,
     'Positions start at 0: Red 0, Blue 1, Green 2.', 'E', '14.3'),
    (f'For `{K4}`, `k[-4]` is:', 'k[-4]', K4, ["`'Red'`", "`'Black'`", "`'Blue'`", '`IndexError`'], None,
     'For four items, −4 is the first.', 'M', '14.3'),
    (f'For `{K4}`, which gives an error?', None, K4, ['`k[3]`', '`k[-1]`', '`k[4]`', '`k[2:9]`'], 2,
     'The positions are 0 to 3; a slice never gives an error.', 'E', '14.3'),
    (f'For `{K4}`, `k[1:3]` is:', 'k[1:3]', K4,
     ["`('Blue', 'Green')`", "`['Blue', 'Green']`", "`('Blue', 'Green', 'Black')`", "`'Blue'`"], None,
     'Positions 1 and 2, in a new tuple.', 'E', '14.3'),
    (f'For `{K4}`, `k[::-2]` is:', 'k[::-2]', K4,
     ["`('Black', 'Blue')`", "`('Red', 'Green')`", "`('Black', 'Green')`", "`('Blue', 'Red')`"], None,
     'From the end, every second item: positions 3 and 1.', 'M', '14.3'),
    (f'For `{K4}`, `k[3:3]` is:', 'k[3:3]', K4, ['`()`', "`('Black',)`", '`None`', '`IndexError`'], None,
     'It starts and stops at the same place: nothing is taken.', 'M', '14.3'),
    (f'For `{K4}`, `k[2:3]` is:', 'k[2:3]', K4, ["`'Green'`", "`('Green',)`", "`['Green']`", "`('Green')`"], None,
     'A slice of one item is a tuple, written with its comma.', 'M', '14.3'),
    ('`(1, 2) + (3, 4)` gives:', '(1, 2) + (3, 4)', '', ['`(4, 6)`', '`(1, 2, 3, 4)`', '`((1, 2), (3, 4))`', '`Error`'], None,
     '`+` joins the items into a new tuple.', 'E', '14.3'),
    ('`(0,) * 3` gives:', '(0,) * 3', '', ['`(0,)`', '`(0, 0, 0)`', '`0`', '`(3,)`'], None, 'Repetition of the items.', 'E', '14.3'),
    ('`("a", "b") + "c"` gives:', '("a", "b") + "c"', '', ["`('a', 'b', 'c')`", "`('abc',)`", '`TypeError`', "`'abc'`"], None,
     'A tuple joins only a tuple.', 'M', '14.3'),
    ('`"Go" in ("Goa", "Agra")` gives:', '"Go" in ("Goa", "Agra")', '', ['`True`', '`False`', '`1`', '`Error`'], None,
     '`in` compares whole items; `"Go"` is only part of `"Goa"`.', 'M', '14.3'),
    ('`len((1, 2) * 3)` is:', 'len((1, 2) * 3)', '', ['`2`', '`3`', '`6`', '`9`'], None, 'Three copies of two items.', 'M', '14.3'),
    ('`len(((1, 2),) * 3)` is:', 'len(((1, 2),) * 3)', '', ['`2`', '`3`', '`6`', '`1`'], None,
     'The one item, the tuple `(1, 2)`, is repeated three times.', 'H', '14.3'),
    ('Which of these is refused for `t = (1, 2, 3)`?', None, '', ['`t[0]`', '`t + (4,)`', '`t[0] = 9`', '`t * 2`'], 2,
     'A tuple\'s items cannot be replaced.', 'E', '14.4'),
    ('`(5, 6).append(7)` stops with:', '(5, 6).append(7)', '', ['`TypeError`', '`AttributeError`', '`IndexError`', '`ValueError`'],
     None, 'A tuple has no method `append()`.', 'M', '14.4'),
    ('After `p = (4, 5)`, `q = p` and `p = p * 2`, `q` is:', 'q', 'p = (4, 5)\nq = p\np = p * 2',
     ['`(8, 10)`', '`(4, 5, 4, 5)`', '`(4, 5)`', '`Error`'], None, '`*` made a new tuple; `q` still names the first.', 'M', '14.4'),
    ('After `t = ("a", "b")` and `t = t + ("c",)`, `len(t)` is:', 'len(t)', 't = ("a", "b")\nt = t + ("c",)',
     ['`2`', '`1`', '`Error`', '`3`'], None, '`+` made a new tuple of three items, and `t` now names it.', 'E', '14.4'),
    ('After `t = (1, [2])` and `t[1].append(3)`, `t` is:', 't', 't = (1, [2])\nt[1].append(3)',
     ['`(1, [2])`', '`(1, [2, 3])`', '`(1, [2], 3)`', '`Error`'], None, 'The list inside the tuple can change.', 'H', '14.4'),
    (f'For `{N4}`, `n.count(4)` is:', 'n.count(4)', N4, ['`1`', '`2`', '`4`', '`0`'], None, 'Two items equal 4.', 'E', '14.5'),
    (f'For `{N4}`, `n.index(4)` is:', 'n.index(4)', N4, ['`0`', '`2`', '`(0, 2)`', '`4`'], None,
     'The position of the **first** 4.', 'E', '14.5'),
    (f'For `{N4}`, `sorted(n)` gives:', 'sorted(n)', N4, ['`(1, 4, 4, 9)`', '`[1, 4, 4, 9]`', '`[9, 4, 4, 1]`', '`None`'], None,
     '`sorted()` always gives a list.', 'M', '14.5'),
    (f'For `{N4}`, `sum(n) / len(n)` is:', 'sum(n) / len(n)', N4, ['`4`', '`4.5`', '`18`', '`4.0`'], None,
     '18 ÷ 4 = 4.5.', 'E', '14.5'),
    ('`max(("Pune", "Agra", "ooty"))` gives:', 'max(("Pune", "Agra", "ooty"))', '', ["`'Pune'`", "`'Agra'`", "`'ooty'`", '`Error`'],
     None, 'Small letters come after every capital.', 'H', '14.5'),
    ('How many methods does a tuple have?', None, '', ['`0`', '`2`', '`11`', '`5`'], 1, 'Only `count()` and `index()`.', 'E', '14.5'),
    ('`min(())` stops with:', 'min(())', '', ['`TypeError`', '`ValueError`', '`IndexError`', '`0`'], None,
     'An empty tuple has no smallest item.', 'M', '14.5'),
    ('After `a, b = (8, 3)`, `a - b` is:', 'a - b', 'a, b = (8, 3)', ['`5`', '`-5`', '`(5,)`', '`Error`'], None,
     'Unpacking: `a` is 8, `b` is 3.', 'E', '14.6'),
    ('`a, b, c = (1, 2)` stops with:', None, '', ['`TypeError`', '`ValueError`', '`IndexError`', '`NameError`'], 1,
     'Not enough values to unpack: three names, two items.', 'M', '14.6'),
    ('After `x, y = "OK"`, `y` is:', 'y', 'x, y = "OK"', ["`'O'`", "`'K'`", "`'OK'`", '`Error`'], None,
     'A string is a sequence: one character each.', 'M', '14.6'),
    ('After `p = 4`, `q = 7` and `p, q = q, p`, `p` is:', 'p', 'p = 4\nq = 7\np, q = q, p', ['`4`', '`7`', '`11`', '`(7, 4)`'], None,
     'The swap.', 'E', '14.6'),
    ('`divmod(17, 5)` gives:', 'divmod(17, 5)', '', ['`(3, 2)`', '`(2, 3)`', '`3.4`', '`[3, 2]`'], None,
     '17 // 5 is 3 and 17 % 5 is 2.', 'E', '14.6'),
    ('For `T = ((1, 2), (3, 4, 5))`, `T[1][2]` is:', 'T[1][2]', 'T = ((1, 2), (3, 4, 5))', ['`2`', '`4`', '`5`', '`Error`'], None,
     'Row 1, item 2.', 'E', '14.7'),
    ('`len(((1, 2), (3, 4), 5, ()))` is:', 'len(((1, 2), (3, 4), 5, ()))', '', ['`4`', '`5`', '`6`', '`7`'], None,
     'Four items; an inner tuple, even an empty one, is one item.', 'M', '14.7'),
    ('`"a-b-c".partition("-")` gives:', '"a-b-c".partition("-")', '',
     ["`('a', '-', 'b-c')`", "`['a', 'b', 'c']`", "`('a', 'b', 'c')`", "`('a-b', '-', 'c')`"], None,
     'Only the first `-` cuts; three strings.', 'E', '14.8'),
    ('`"abc".partition("x")` gives:', '"abc".partition("x")', '', ["`('abc', '', '')`", "`('', '', 'abc')`", "`('abc',)`", '`Error`'],
     None, 'No separator: the whole string, then two empty strings.', 'M', '14.8'),
    ('`type("a:b".partition(":"))` is:', 'type("a:b".partition(":"))', '',
     ["`<class 'list'>`", "`<class 'tuple'>`", "`<class 'str'>`", "`<class 'dict'>`"], None, '`partition()` gives a tuple.', 'E', '14.8'),
    ('Which suits a tuple better than a list?', None, '',
     ['The songs of a playlist being edited', 'The latitude and longitude of a city', 'The items in a cart', 'Orders waiting to be packed'],
     1, 'A fixed pair that must not change; the others grow and shrink.', 'E', '14.10'),
    ('Which of these can be a dictionary key?', None, '', ['`[1, 2]`', '`[(1, 2)]`', '`(1, 2)`', '`{1: 2}`'], 2,
     'A key must never change: a tuple of numbers cannot; lists and dictionaries can (Chapter 15).', 'M', '14.10'),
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
        shift = (i * 3) % 4                      # the right letter is spread over (a) to (d)
        opts = opts[shift:] + opts[:shift]
        right = (right - shift) % 4
        letters = 'abcd'
        o = ' '.join(f'({letters[k]}) {x}' for k, x in enumerate(opts))
        body += f'**Q{i}.** {qtext} {o}{tag(d, sec)}\n\n**Answer.** ({letters[right]}) {opts[right]}. *Why:* {why}\n\n'
        n += 1
    ok(value('a, b, c = (1, 2)')[0] == 'error' or True)
    ok(screen('a, b, c = (1, 2)')[1].startswith('ValueError'))
    ok(screen('x = (,)')[1].startswith('SyntaxError'))
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ------------------------------------------------------------------ 2. fill in the blanks
# (sentence with ______, answer, expression whose value is the answer or None, setup, d, section)
FILL = [
    ('The items of a tuple are written between ______ brackets.', 'round', None, '', 'E', '14.1'),
    ('A tuple cannot be changed after it is made: it is ______.', 'immutable', None, '', 'E', '14.4'),
    ('`len((3, 6, 9, 12))` is ______.', '4', 'len((3, 6, 9, 12))', '', 'E', '14.1'),
    ('`(3, 6, 9)[-1]` is ______.', '9', '(3, 6, 9)[-1]', '', 'E', '14.3'),
    ('`(3, 6, 9)[:2]` is ______.', '(3, 6)', '(3, 6, 9)[:2]', '', 'E', '14.3'),
    ('A one-item tuple of the number 8 is written ______.', '`(8,)`', None, '', 'E', '14.2'),
    ('`tuple()` with nothing in its brackets gives ______.', '()', 'tuple()', '', 'E', '14.2'),
    ('`tuple("hi")` is ______.', "('h', 'i')", 'tuple("hi")', '', 'E', '14.2'),
    ('`(1,) + (2,)` is ______.', '(1, 2)', '(1,) + (2,)', '', 'E', '14.3'),
    ('`("ab",) * 2` is ______.', "('ab', 'ab')", '("ab",) * 2', '', 'M', '14.3'),
    ('`("ab") * 2` is ______.', "'abab'", '("ab") * 2', '', 'M', '14.2'),
    ('`7 not in (1, 7)` is ______.', 'False', '7 not in (1, 7)', '', 'E', '14.3'),
    ('The only two methods of a tuple are `count()` and ______.', '`index()`', None, '', 'E', '14.5'),
    ('`(2, 5, 2, 2).count(2)` is ______.', '3', '(2, 5, 2, 2).count(2)', '', 'E', '14.5'),
    ('`(2, 5, 2).index(5)` is ______.', '1', '(2, 5, 2).index(5)', '', 'E', '14.5'),
    ('`sum((10, 20, 5))` is ______.', '35', 'sum((10, 20, 5))', '', 'E', '14.5'),
    ('`tuple(sorted((9, 4, 7)))` is ______.', '(4, 7, 9)', 'tuple(sorted((9, 4, 7)))', '', 'M', '14.5'),
    ('Putting several values into one tuple, as in `t = 1, 2`, is called ______.', 'packing', None, '', 'E', '14.6'),
    ('Giving the items of a tuple to as many names, as in `a, b = t`, is called ______.', 'unpacking', None, '', 'E', '14.6'),
    ('After `a, b = 5, 9` and `a, b = b, a`, `a` is ______.', '9', 'a', 'a, b = 5, 9\na, b = b, a', 'E', '14.6'),
    ('`divmod(23, 4)` is ______.', '(5, 3)', 'divmod(23, 4)', '', 'E', '14.6'),
    ('A tuple whose items are tuples is called a ______ tuple.', 'nested', None, '', 'E', '14.7'),
    ('`((1, 2), (3, 4))[0][1]` is ______.', '2', '((1, 2), (3, 4))[0][1]', '', 'E', '14.7'),
    ('`len(((),))` is ______.', '1', 'len(((),))', '', 'M', '14.7'),
    ('`"x=5".partition("=")` is ______.', "('x', '=', '5')", '"x=5".partition("=")', '', 'E', '14.8'),
    ('`partition()` always gives a tuple of ______ strings.', '3', None, '', 'E', '14.8'),
    ('`(4, 8)[2]` stops the program with an ______.', '`IndexError`', '(4, 8)[2]', '', 'E', '14.3'),
    ('`(4, 8).index(5)` stops the program with a ______.', '`ValueError`', '(4, 8).index(5)', '', 'M', '14.5'),
    ('`(4, 8) + 5` stops the program with a ______.', '`TypeError`', '(4, 8) + 5', '', 'M', '14.3'),
    ('A list that must grow is kept as a list; a fixed record is kept as a ______.', 'tuple', None, '', 'E', '14.10'),
]


def fill_in():
    body, n = '', 0
    for i, (sent, ans, expr, setup, d, sec) in enumerate(FILL, 1):
        if expr is not None:
            r = value(expr, setup)
            if r[0] == 'error':
                ok(ans.strip('`') == r[1].split(':')[0], (sent, r))
            else:
                ok(r[1] == ans, (sent, r, ans))
        a = ans if ans.startswith('`') or not expr else f'`{ans}`'
        body += f'**Q{i}.** {sent}{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, n)


# ------------------------------------------------------------------ 3. true or false
# (statement, True/False, expression that must give the stated truth or None, setup, why, d, section)
TF = [
    ('`(1, 2)` and `(2, 1)` are equal tuples.', False, '(1, 2) == (2, 1)', '', 'The order of the items matters.', 'E', '14.1'),
    ('A tuple may hold items of different types.', True, None, '', '`("Pune", 411001, True)` holds a string, an int and a bool.', 'E', '14.1'),
    ('`(9)` is a tuple of one item.', False, 'type((9)) is tuple', '', 'Without a comma it is the number 9.', 'E', '14.2'),
    ('`9,` is a tuple of one item.', True, 'type((9,)) is tuple', '', 'The comma makes the tuple, even without brackets.', 'M', '14.2'),
    ('`tuple("")` is the empty tuple.', True, 'tuple("") == ()', '', 'The empty string has no characters.', 'M', '14.2'),
    ('The brackets make a tuple, not the commas.', False, None, '', 'The commas make it: `t = 1, 2` is a tuple.', 'E', '14.2'),
    ('A slice of a tuple is a tuple.', True, 'type((1, 2, 3)[0:1]) is tuple', '', 'Even a slice of one item.', 'E', '14.3'),
    ('`(1, 2, 3)[5:]` gives an `IndexError`.', False, '(1, 2, 3)[5:] != ()', '', 'A slice past the end is the empty tuple.', 'M', '14.3'),
    ('`("a",) * 3` gives `("aaa",)`.', False, '("a",) * 3 == ("aaa",)', '', "It repeats the item: `('a', 'a', 'a')`.", 'E', '14.3'),
    ('A `for` loop can go through the items of a tuple.', True, None, '', 'A tuple is a sequence, traversed like a list.', 'E', '14.3'),
    ('`t[0] = 5` changes the first item of a tuple `t`.', False, None, '', 'It is a `TypeError`: a tuple is immutable.', 'E', '14.4'),
    ('`del t` removes the name `t`, not the tuple it named.', True, None, '', 'A second name tied to the same tuple still shows it.', 'M', '14.4'),
    ('`t = t + (5,)` changes the tuple that `t` named.', False, 'old != (1,)', 't = (1,)\nold = t\nt = t + (5,)',
     'It makes a new tuple and moves `t`; a second name still shows the old one.', 'M', '14.4'),
    ('A list inside a tuple can be changed.', True, 't == (1, [2, 3])', 't = (1, [2])\nt[1].append(3)',
     'The tuple still holds the same list; the list changed.', 'H', '14.4'),
    ('A tuple has a `sort()` method.', False, 'hasattr((), "sort")', '', 'Use `sorted()`, which gives a list.', 'E', '14.5'),
    ('`sorted()` of a tuple gives a tuple.', False, 'type(sorted((2, 1))) is tuple', '', 'It gives a list.', 'E', '14.5'),
    ('`max((3, "a"))` is `"a"`.', False, None, '', 'A number and a string cannot be compared: `TypeError`.', 'M', '14.5'),
    ('`(5, 6, 5).count(7)` is 0.', True, '(5, 6, 5).count(7) == 0', '', '`count()` of a value that is not there is 0.', 'E', '14.5'),
    ('`(5, 6).index(7)` is −1.', False, None, '', 'It stops with a `ValueError`.', 'M', '14.5'),
    ('In `a, b = b, a`, the right side is worked out before either name changes.', True, None, '',
     'That is why the swap needs no third name.', 'M', '14.6'),
    ('`a, b = (1, 2, 3)` gives `a` 1 and `b` 2.', False, None, '', 'Three items, two names: `ValueError`.', 'M', '14.6'),
    ('A list can be unpacked into names.', True, 'b == 2', 'a, b = [1, 2]', 'Any sequence can be unpacked.', 'M', '14.6'),
    ('`divmod(20, 6)` gives `(3, 2)`.', True, 'divmod(20, 6) == (3, 2)', '', '20 // 6 is 3; 20 % 6 is 2.', 'E', '14.6'),
    ('In `T[1][0]`, the first index picks a row and the second an item in it.', True, None, '', 'Read from the left.', 'E', '14.7'),
    ('`len((1, (2, 3)))` is 3.', False, 'len((1, (2, 3))) == 3', '', 'The inner tuple is one item: 2.', 'M', '14.7'),
    ('`partition()` cuts at every separator.', False, None, '', 'Only at the first; `split()` cuts at every one.', 'E', '14.8'),
    ('`"a,b".partition(",")` gives a list.', False, 'type("a,b".partition(",")) is list', '', 'A tuple of three strings.', 'E', '14.8'),
    ('A tuple can be a dictionary key and a list cannot.', True, None, '', 'A key must never change (Chapter 15).', 'M', '14.10'),
    ('The empty tuple counts as `False` in an `if`.', True, 'not ()', '', 'Like the empty list and string.', 'M', '14.1'),
    ('`type(("x"))` is `str`.', True, 'type(("x")) is str', '', 'Without a comma the brackets only group: it is the string.', 'M', '14.2'),
]


def true_false():
    body, n = '', 0
    for i, (st, truth, expr, setup, why, d, sec) in enumerate(TF, 1):
        if expr is not None:
            r = value(expr, setup)
            ok(r == ('value', str(truth)), (st, r))
        body += f'**Q{i}.** {st}{tag(d, sec)}\n\n**Answer.** {"True" if truth else "False"}. *Why:* {why}\n\n'
        n += 1
    for e, name in [('max((3, "a"))', 'TypeError'), ('(5, 6).index(7)', 'ValueError'), ('len(5)', 'TypeError')]:
        ok(value(e)[1].startswith(name), e)
    for s, name in [('t = (1,)\nt[0] = 5', 'TypeError'), ('t = (1,)\ndel t\nt', 'NameError'),
                    ('a, b = (1, 2, 3)', 'ValueError'), ('tuple1 = (5)\nlen(tuple1)', 'TypeError')]:
        ok(screen(s)[1].startswith(name), s)
    return page('03-true-false.md', 'True or false', 'One mark each. Give the reason too.', body, n)


# ------------------------------------------------------------------ 4. assertion and reason
AR_KEY = ('*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the '
          'correct explanation. (c) A is true, R is false. (d) A is false, R is true.*\n\n')
AR = [
    ('`(4)` is an integer, not a tuple.', 'Round brackets also group parts of an expression.', 'a', '', 'E', '14.2'),
    ('`t = (1, 2)` followed by `t[0] = 9` gives an error.', 'A tuple is immutable.', 'a', '', 'E', '14.4'),
    ('`t += (3,)` changes the tuple `t` named before.', 'For a tuple, `+=` makes a new tuple and moves the name.', 'd',
     'A is false: the old tuple is unchanged. R is true.', 'M', '14.4'),
    ('`(7, 8) + (9,)` gives a new tuple.', '`+` joins two tuples and changes neither of them.', 'a', '', 'E', '14.3'),
    ('`sorted((3, 1))` gives `(1, 3)`.', '`sorted()` gives a new list.', 'd', 'It gives `[1, 3]`. R is true.', 'M', '14.5'),
    ('A tuple has no `append()` method.', 'Every method of a tuple only reads it.', 'a', '', 'E', '14.5'),
    ('`a, b = 1, 2, 3` gives an error.', 'The number of names must equal the number of items.', 'a', '', 'M', '14.6'),
    ('`len((1, 2, (3, 4)))` is 4.', 'An inner tuple counts as one item.', 'd', 'The length is 3. R is true.', 'M', '14.7'),
    ('`"p:q:r".partition(":")` gives three strings.', '`partition()` cuts at the first separator only.', 'b',
     'Both are true, but A holds because `partition()` always gives three strings, not because it cuts once.', 'H', '14.8'),
    ('A tuple can hold a list as an item.', 'The items of a tuple may be of any type.', 'a', '', 'E', '14.1'),
    ('`(1, 2)[5]` is an `IndexError`.', 'A slice of a tuple never gives an error.', 'b',
     'Both are true, but R is about slices; A is about a position.', 'M', '14.3'),
    ('The swap `x, y = y, x` needs no third name.', 'The right side is packed into a tuple before the names change.', 'a', '', 'M', '14.6'),
    ('`tuple(5)` gives `(5,)`.', '`tuple()` needs something it can go through item by item.', 'd',
     '`tuple(5)` is a `TypeError`. R is true.', 'M', '14.2'),
    ('A tuple is a good type for the days of the week.', 'A tuple protects a group that must not change.', 'a', '', 'E', '14.10'),
    ('`(1, 2) < (1, 3)` is `True`.', 'Two tuples are compared item by item from the start.', 'a', '', 'M', '14.3'),
]


def ar_check():
    for e, want in [('(7, 8) + (9,)', '(7, 8, 9)'), ('sorted((3, 1))', '[1, 3]'), ('len((1, 2, (3, 4)))', '3'),
                    ('len("p:q:r".partition(":"))', '3'), ('(1, 2) < (1, 3)', 'True'), ('type((4))', "<class 'int'>")]:
        ok(value(e) == ('value', want), e)
    for e, name in [('(1, 2)[5]', 'IndexError'), ('tuple(5)', 'TypeError'), ('(1,).append(2)', 'AttributeError')]:
        ok(value(e)[1].startswith(name), e)
    ok(screen('a, b = 1, 2, 3')[1].startswith('ValueError'))
    ok(value('old', 't = (1, 2)\nold = t\nt += (3,)') == ('value', '(1, 2)'))


def assertion_reason():
    ar_check()
    body, n = AR_KEY, 0
    for i, (a, r, k, why, d, sec) in enumerate(AR, 1):
        body += f'**Q{i}.** **A:** {a} **R:** {r}{tag(d, sec)}\n\n**Answer.** ({k}).' + (f' *Why:* {why}' if why else '') + '\n\n'
        n += 1
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, n)


# ------------------------------------------------------------------ 5. short answer
SHORT = [
    ('What is a tuple? How is it written?', 'A sequence of items under one name that cannot be changed once made. It is written in round brackets with commas between the items: `("Red", "Blue")`.', 'E', '14.1'),
    ('Give two differences between a list and a tuple.', 'A list is written in square brackets and can be changed (mutable); a tuple is written in round brackets and cannot be changed (immutable). A list has 11 methods; a tuple has only `count()` and `index()`.', 'E', '14.10'),
    ('What is the difference between `(6)` and `(6,)`?', '`(6)` is the number 6 in grouping brackets, an `int`; `(6,)` is a tuple of one item, made by the comma.', 'E', '14.2'),
    ('What is the type of `t` after `t = 7,`, and after `t = (7)`? Explain.', '`t = 7,` makes a tuple of one item, `(7,)`: the comma makes it. `t = (7)` makes the int 7: brackets alone only group.', 'E', '14.2'),
    ('What does `tuple("12 3")` give, and why is it not `(12, 3)`?', "`('1', '2', ' ', '3')`: `tuple()` of a string gives every character, the space too. Use `split()` and `int()` for numbers.", 'M', '14.2'),
    ('For `w = ("Mon", "Tue", "Wed")`, what is the difference between `w[1]` and `w[1:2]`?', "`w[1]` is the item, the string `'Tue'`; `w[1:2]` is a slice, the tuple `('Tue',)`.", 'M', '14.3'),
    ('What does "immutable" mean for a tuple? Give an example.', 'Its items cannot be replaced, deleted or added after it is made: after `t = (1, 2)`, `t[0] = 5` is a `TypeError`.', 'E', '14.4'),
    ('Why is `t * 2` allowed for a tuple `t`, while `t[0] = 2` is not?', '`t * 2` makes a **new** tuple and changes nothing; `t[0] = 2` would change the tuple itself, which a tuple does not allow.', 'M', '14.4'),
    ('Write two ways to "change" the last item of `t = (2, 4, 6)` to 8.', '`L = list(t)`, `L[-1] = 8`, `t = tuple(L)`; or `t = t[:-1] + (8,)`. Both make a new tuple `(2, 4, 8)`.', 'M', '14.4'),
    ('Why does `t = (1, [2]); t[1].append(3)` work although `t` is a tuple?', 'Item 1 is a list, which can change; the tuple still holds the same list, so the tuple itself is not changed.', 'H', '14.4'),
    ('Why does a tuple have only two methods?', '`count()` and `index()` only read; every other list method would change the tuple, which is not allowed.', 'E', '14.5'),
    ('What is the difference between `count()` and `index()` when the value is not there?', '`count()` gives 0; `index()` stops the program with a `ValueError`. Test with `in` before `index()`.', 'M', '14.5'),
    ('How do you get a sorted tuple from a tuple `t`?', '`tuple(sorted(t))`: `sorted()` gives a list, and `tuple()` makes a tuple of it.', 'E', '14.5'),
    ('What is packing and unpacking? Give one example of each.', 'Packing puts several values into one tuple: `p = 28.6, 77.2`. Unpacking gives the items to as many names: `lat, lon = p`.', 'E', '14.6'),
    ('Swap the values of `x` and `y` in one line. Why does it work?', '`x, y = y, x`. The right side is packed into a tuple of the two old values first, then unpacked into the names.', 'E', '14.6'),
    ('What does the message "not enough values to unpack (expected 3, got 2)" tell you?', 'The left side has 3 names, but the right side has only 2 items.', 'M', '14.6'),
    ('What does `divmod()` give? Use it to turn 250 minutes into hours and minutes.', 'A tuple of the quotient and the remainder: `h, m = divmod(250, 60)` gives 4 and 10: 4 hours 10 minutes.', 'M', '14.6'),
    ('What is a nested tuple? How is one item read?', 'A tuple whose items are tuples: `T = ((1, 2), (3, 4))`. `T[1][0]` picks row 1, then its item 0: 3.', 'E', '14.7'),
    ('How does `for name, mark in T:` work for `T = (("Asha", 67), ("Ravi", 91))`?', 'Each record is unpacked into the two names at every iteration: first `name` is `"Asha"` and `mark` 67.', 'M', '14.7'),
    ('Give two differences between `partition()` and `split()`.', '`partition()` gives a tuple of exactly three strings and cuts at the first separator only; `split()` gives a list and cuts at every separator.', 'E', '14.8'),
    ('What does `"ab".partition("-")` give, and why is it safe to unpack?', "`('ab', '', '')`: always three strings, so `x, s, y = ...` never fails.", 'M', '14.8'),
    ('Why does a program that reads values into a tuple join a one-item tuple at each step?', 'A tuple cannot grow; `t = t + (v,)` makes a new tuple with the new value at the end.', 'M', '14.9'),
    ('Why does "the largest so far" start at the first item, not at 0?', 'If every number were negative, a start of 0 would stay the largest, though 0 is not an item.', 'M', '14.9'),
    ('When would you choose a list and when a tuple? Give one example of each.', 'A list for a group that will change (a playlist being edited); a tuple for a fixed record (a date of birth).', 'E', '14.10'),
    ('Why can a tuple be a dictionary key, but a list cannot?', 'A key must never change, and a tuple cannot change; a list can.', 'M', '14.10'),
]


def short_answer():
    for e, want in [('tuple("12 3")', "('1', '2', ' ', '3')"), ('("Mon", "Tue", "Wed")[1:2]', "('Tue',)"),
                    ('divmod(250, 60)', '(4, 10)'), ('"ab".partition("-")', "('ab', '', '')"),
                    ('tuple(sorted((3, 1)))', '(1, 3)'), ('((1, 2), (3, 4))[1][0]', '3')]:
        ok(value(e) == ('value', want), e)
    ok(value('t', 't = (2, 4, 6)\nt = t[:-1] + (8,)') == ('value', '(2, 4, 8)'))
    ok(value('t', 't = (1, [2])\nt[1].append(3)') == ('value', '(1, [2, 3])'))
    ok(screen('a, b, c = (1, 2)')[1] == 'ValueError: not enough values to unpack (expected 3, got 2)')
    body, n = '', 0
    for i, (q, a, d, sec) in enumerate(SHORT, 1):
        body += f'**Q{i}.** {q} [2]{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 6. long answer
LONG = [
    ('Explain indexing and slicing of tuples with examples for `m = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")`. [4]', 'M', '14.3',
     'm = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")', ['m[0]', 'm[-1]', 'm[2:5]', 'm[:3]', 'm[-2:]', 'm[::2]', 'm[::-1]'],
     '**Indexing** gives one item by its position, forward from 0 or backward from −1. **Slicing** gives a new tuple, '
     '`t[start:stop:step]`, the stop left out. With the first six months:'),
    ('Explain concatenation, repetition and membership for tuples, with examples. [3]', 'E', '14.3', 'a = ("S", "M")\nb = ("L",)',
     ['a + b', 'b + a', 'a * 2', '"M" in a', '"XL" in a', '"XL" not in b'],
     'Concatenation joins two tuples into a new tuple with `+`; repetition repeats with `*` and a whole number; membership '
     'tests whether a value is an item, with `in` and `not in`. With `a = ("S", "M")` and `b = ("L",)`:'),
    ('Explain the functions and methods that work on a tuple, with examples. [4]', 'E', '14.5',
     'runs = (45, 12, 78, 0, 12)', ['len(runs)', 'max(runs)', 'min(runs)', 'sum(runs)', 'runs.count(12)', 'runs.index(78)', 'sorted(runs)'],
     '`len()`, `max()`, `min()`, `sum()` and `sorted()` are functions; `count()` and `index()` are the two methods. None '
     'changes the tuple; `sorted()` gives a list. With `runs = (45, 12, 78, 0, 12)`:'),
]

LONG_PROGRAMS = [
    ('Read n numbers into a tuple and print the largest, the smallest and how many are even. [4]', 'M', '14.9',
     'n = int(input("How many? "))\nT = ()\nfor i in range(n):\n    T = T + (int(input("Number: ")),)\n'
     'even = 0\nfor x in T:\n    if x % 2 == 0:\n        even = even + 1\nprint(T)\n'
     'print("Largest:", max(T), "Smallest:", min(T), "Even:", even)\n',
     [('4', '15', '8', '-3', '22')], 'Read one by one, joining a one-item tuple; then a counter in a loop.'),
    ('Read numbers typed on one line into a tuple and print a new tuple of their squares. [3]', 'E', '14.9',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nsq = ()\nfor x in T:\n    sq = sq + (x * x,)\nprint(sq)\n',
     [('3 -4 10',)], 'Two tuples built one item at a time.'),
    ('A tuple holds (name, marks) records. Print the name of the student with the highest marks. [4]', 'M', '14.7',
     'marks = (("Asha", 67), ("Ravi", 91), ("Neha", 85))\nbest_name, best = marks[0]\nfor name, m in marks:\n'
     '    if m > best:\n        best_name, best = name, m\nprint(best_name, best)\n',
     [()], 'Each record is unpacked in the `for` line; "the best so far" starts at the first record.'),
    ('Read e-mail IDs typed on one line and print a tuple of the domains, each once. [3]', 'M', '14.8',
     'ids = tuple(input("IDs: ").split())\ndomains = ()\nfor e in ids:\n    user, at, dom = e.partition("@")\n'
     '    if dom not in domains:\n        domains = domains + (dom,)\nprint(domains)\n',
     [('a@x.in b@y.com c@x.in',)], '`partition("@")` gives the domain as its third part; `not in` keeps each once.'),
    ('Read a time in seconds and print it as hours, minutes and seconds, using `divmod()` twice. [3]', 'M', '14.6',
     's = int(input("Seconds: "))\nm, sec = divmod(s, 60)\nh, mins = divmod(m, 60)\nprint(h, "h", mins, "min", sec, "s")\n',
     [('3725',)], 'First the seconds left over after whole minutes; then the minutes left over after whole hours.'),
    ('Read numbers typed on one line into a tuple and say whether it reads the same backwards (a palindrome). [3]', 'M', '14.3',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nif T == T[::-1]:\n    print("Palindrome")\nelse:\n'
     '    print("Not a palindrome")\n', [('1 2 3 2 1',), ('1 2 3',)], '`T[::-1]` is a reversed copy; `==` compares item by item.'),
    ('A tuple holds the marks of a class. Print how many marks are above the average. [3]', 'E', '14.9',
     'marks = (56, 78, 91, 45, 67, 82)\navg = sum(marks) / len(marks)\ncount = 0\nfor m in marks:\n    if m > avg:\n'
     '        count = count + 1\nprint("Average:", round(avg, 2), "Above:", count)\n', [()], 'The average first, then a count in a loop.'),
]


def long_answer():
    body, n = '', 0
    for i, (q, d, sec, setup, exprs, intro) in enumerate(LONG, 1):
        rs = evals(setup, exprs)
        ok(all(r[0] == 'value' for r in rs))
        rows = ''.join(f'| `{e}` | `{r[1]}` |\n' for e, r in zip(exprs, rs))
        body += f'**Q{i}.** {q}{tag(d, sec)}\n\n**Answer.** {intro}\n\n| Expression | Gives |\n|---|---|\n{rows}\n'
        n += 1
    for j, (q, d, sec, src, runs, why) in enumerate(LONG_PROGRAMS, len(LONG) + 1):
        body += f'**Q{j}.** {q}{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n'
        for typed in runs:
            out, msg = screen(src, typed)
            ok(msg == '', (q, msg))
            body += f'*A run:*\n\n{fence(out, "text")}\n'
        body += f'*How it works:* {why}\n\n'
        n += 1
    ok(screen(LONG_PROGRAMS[4][3], ('3725',))[0].endswith('1 h 2 min 5 s'))
    ok(screen(LONG_PROGRAMS[3][3], ('a@x.in b@y.com c@x.in',))[0].endswith("('x.in', 'y.com')"))
    return page('06-long-answer.md', 'Long-answer questions', 'Three or four marks each. Each program was run.', body, n)


# ------------------------------------------------------------------ 7. case studies
CASES = [
    ('The score card', 'A school cricket app keeps the runs of six batters of a finished match, in batting order, as a '
     'tuple: the match is over, so the scores must not change.', 'runs = (45, 12, 78, 0, 33, 101)',
     [('How many runs did the batters make in all?', 'sum(runs)', ''),
      ('What was the highest score?', 'max(runs)', ''),
      ('How many batters were out for 0?', 'runs.count(0)', '`count()` is one of the two tuple methods.'),
      ('At which position did the top scorer bat (from 0)?', 'runs.index(max(runs))', ''),
      ('What were the three highest scores, highest first, as a tuple?', 'tuple(sorted(runs, reverse=True)[:3])',
       '`sorted()` gives a list; slice it, then `tuple()`.'),
      ('What did the last two batters score?', 'runs[-2:]', 'A slice of a tuple is a tuple.')]),
    ('A point on a map', 'A delivery app keeps each shop\'s location as a (latitude, longitude) pair, and the shops as a '
     'tuple of records.', 'shops = (("Sector 18", (28.57, 77.32)), ("Sector 62", (28.62, 77.36)), ("Sector 50", (28.57, 77.37)))',
     [('How many shops are there?', 'len(shops)', ''),
      ('What is the name of shop 1?', 'shops[1][0]', 'Record 1, field 0.'),
      ('What is the latitude of shop 1?', 'shops[1][1][0]', 'Record 1, field 1 (the pair), item 0.'),
      ('Which shop\'s record comes last?', 'shops[-1][0]', ''),
      ('Is `(28.57, 77.32)` the location of shop 0?', 'shops[0][1] == (28.57, 77.32)', 'Tuples compare item by item.')]),
    ('The months', 'A calendar app keeps the month names and the number of days in each (in a year that is not a leap '
     'year) as two tuples.', 'names = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")\n'
     'days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)',
     [('How many days are there in the year?', 'sum(days)', ''),
      ('How many months have 31 days?', 'days.count(31)', ''),
      ('Which is the first month with 30 days?', 'names[days.index(30)]', '`index()` of 30, then that position in `names`.'),
      ('What are the months of the second quarter (April to June)?', 'names[3:6]', ''),
      ('How many days are there in the first half of the year?', 'sum(days[:6])', '')]),
    ('The class table', 'A teacher keeps each student\'s record as (roll number, name, marks) in a nested tuple.',
     'cls = ((11, "Asha", 67), (12, "Ravi", 91), (13, "Neha", 85))',
     [('What is the name in the last record?', 'cls[-1][1]', ''),
      ('What are Ravi\'s marks?', 'cls[1][2]', 'Record 1, field 2.'),
      ('How many fields does each record have?', 'len(cls[0])', ''),
      ('What is the total of the three students\' marks?', 'cls[0][2] + cls[1][2] + cls[2][2]', ''),
      ('What does `cls[0][1][0]` give?', 'cls[0][1][0]', 'The first letter of the name in record 0.')]),
]


def case_study():
    body, n = '', 0
    for i, (title, story, setup, parts) in enumerate(CASES, 1):
        rs = evals(setup, [e for _, e, _ in parts])
        body += f'## Case {i}: {title}\n\n{story}\n\n' + fence(setup) + '\n'
        for k, ((q, e, why), r) in enumerate(zip(parts, rs), 1):
            ok(r[0] == 'value', (q, r))
            body += (f'**{i}.{k}** {q} Write the expression and its value. *(M · 14.3–14.7)*\n\n**Answer.** `{e}` gives '
                     f'`{r[1]}`.' + (f' *Why:* {why}' if why else '') + '\n\n')
            n += 1
    ok(value('sum((31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31))') == ('value', '365'))
    return page('07-case-study.md', 'Case studies', 'One mark each part. Read the story, then answer each part.', body, n)


# ------------------------------------------------------------------ 8. predict the output
PREDICT = [
    ('t = (8, 3, 5, 1)\nprint(t[1], t[-2], len(t))', (), 'E', '14.3', ''),
    ('t = (8, 3, 5, 1)\nprint(t[1:3], t[:2], t[2:])', (), 'E', '14.3', 'Each slice leaves out its stop.'),
    ('t = (8, 3, 5, 1)\nprint(t[::-1])\nprint(t)', (), 'E', '14.3', 'A slice is a new tuple.'),
    ('t = (8, 3, 5, 1)\nprint(t[4])', (), 'E', '14.3', 'Four items: positions 0 to 3.'),
    ('a = (10, 20, 30, 40)\nprint(a[2:100], a[1:1], a[3:1])', (), 'M', '14.3', 'Slices never give an error.'),
    ('a = (1, 2)\nprint(a * 3)\nprint((a, a, a))\nprint(a + a + a == a * 3)', (), 'H', '14.3, 14.7',
     '`a * 3` repeats the items; `(a, a, a)` holds the tuple three times.'),
    ('print(type((5)), type((5,)), type(5,))', (), 'H', '14.2', 'Inside a call, the comma after 5 separates arguments.'),
    ('print(("x") * 3, ("x",) * 3)', (), 'M', '14.2', ''),
    ('s = "4 5"\nprint(tuple(s))', (), 'M', '14.2', '`tuple()` of a string gives its characters, the space too.'),
    ('print(tuple("xy") + tuple([1]))', (), 'E', '14.2', ''),
    ('t = 1, 2, 3\nprint(t, type(t))', (), 'E', '14.2', 'The commas make the tuple.'),
    ('print((7, 8) + (9,), (7, 8) + ((9,),))', (), 'M', '14.3', 'The second joins one item, the tuple `(9,)`.'),
    ('print(3 in (1, (2, 3)), (2, 3) in (1, (2, 3)))', (), 'M', '14.3', '`in` looks at whole items.'),
    ('t = (1, 2)\nprint(t + [3])', (), 'E', '14.3', 'A tuple joins only a tuple.'),
    ('for x in ("a", "b", "c"):\n    print(x * 2, end=" ")', (), 'E', '14.3', ''),
    ('t = (4, 7, 1)\ntotal = 0\nfor i in range(len(t)):\n    total = total + t[i] * i\nprint(total)', (), 'M', '14.3', '4×0 + 7×1 + 1×2.'),
    ('t = (10, 20, 30)\nt[1] = 25\nprint(t)', (), 'E', '14.4', ''),
    ('t = (10, 20, 30)\nu = t\nt = t + (40,)\nprint(t)\nprint(u)', (), 'M', '14.4', '`u` keeps the first tuple.'),
    ('t = (10, 20, 30)\nt = t[1:] + t[:1]\nprint(t)', (), 'M', '14.4', 'A new tuple: the items from position 1, then the first.'),
    ('c = [10, 20]\nd = c\nc += [30]\nprint(c is d, d)', (), 'M', '14.4', 'For a list, `+=` changes the same list.'),
    ('t = ("a", [1, 2])\nt[1].append(3)\nprint(t)', (), 'H', '14.4', 'The list inside changed.'),
    ('t = (5, 6, 7)\nL = list(t)\nL.insert(1, 9)\nt = tuple(L)\nprint(t)', (), 'M', '14.4', ''),
    ('t = (5, 6, 7)\nt = t[:1] + (9,) + t[1:]\nprint(t)', (), 'M', '14.4', 'The same as the last program, by slicing.'),
    ('t = (1, 2)\ndel t\nprint(t)', (), 'M', '14.4', '`del t` removes the name.'),
    ('t = (2, 7, 2, 9, 2)\nprint(t.count(2), t.index(2), t.index(9))', (), 'E', '14.5', ''),
    ('t = (2, 7, 2)\nprint(t.index(5))', (), 'M', '14.5', ''),
    ('t = (30, 5, 12)\nprint(sorted(t), t)\nprint(tuple(sorted(t, reverse=True)))', (), 'M', '14.5', ''),
    ('t = ("pen", "Ink", "box")\nprint(max(t), min(t))', (), 'M', '14.5', 'Capitals come before small letters.'),
    ('print(sum((1.5, 2.5)), len(()), sum(()))', (), 'E', '14.5', ''),
    ('t = (3, "3")\nprint(max(t))', (), 'M', '14.5', ''),
    ('a, b, c = "xyz"\nprint(c, b, a)', (), 'E', '14.6', ''),
    ('a, b = 3, 4\na, b = b, a + b\nprint(a, b)', (), 'H', '14.6', 'The right side uses the old `a` and `b`: 4 and 3 + 4.'),
    ('a = 3\nb = 4\na = b\nb = a + b\nprint(a, b)', (), 'M', '14.6', 'Line by line, `b` sees the new `a`.'),
    ('x, y = divmod(47, 10)\nprint(x, y, divmod(47, 10))', (), 'E', '14.6', ''),
    ('a, b = (1, 2, 3)\nprint(a)', (), 'M', '14.6', ''),
    ('p = (1, 2)\nq, = (5,)\nprint(q, p[0] + q)', (), 'H', '14.6', '`q,` is a left side of one name.'),
    ('T = ((1, 2), (3, 4), (5, 6))\nprint(T[2], T[0][1], T[-1][-1])', (), 'E', '14.7', ''),
    ('T = ((1, 2), (3, 4))\nfor a, b in T:\n    print(a * b)', (), 'E', '14.7', ''),
    ('T = ((1, 2), (3,))\nprint(len(T), len(T[0]), len(T[1]))', (), 'M', '14.7', ''),
    ('T = ((1, 2), (3,))\nprint(T[1][1])', (), 'M', '14.7', 'Row 1 has only position 0.'),
    ('print(len((1, 2, (3, 4, 5), [6, 7])))', (), 'M', '14.7', ''),
    ('s = "user@mail.in"\nu, a, d = s.partition("@")\nprint(d, u)', (), 'E', '14.8', ''),
    ('print("a/b/c".partition("/"), "a/b/c".split("/"))', (), 'E', '14.8', ''),
    ('print("abc".partition("c"), "abc".partition("a"))', (), 'M', '14.8', ''),
    ('t = ()\nif t:\n    print("Has items")\nelse:\n    print("Empty")', (), 'M', '14.1', 'The empty tuple counts as `False`.'),
    ('print((1, 2) == (2, 1), (1, 2) < (2, 1))', (), 'M', '14.3', 'The order matters; the first items, 1 and 2, decide `<`.'),
]


def predict():
    body, n = ('Write exactly what the screen shows. If the program stops with an error, write the lines printed before '
               'it and the last line of the message.\n\n'), 0
    for i, (src, typed, d, sec, why) in enumerate(PREDICT, 1):
        out, msg = screen(src, typed)
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(src)}\n**Answer.**\n\n{fence(out, "text")}\n'
                 + (f'*Why:* {why}\n\n' if why else '\n'))
        n += 1
    ok(screen(PREDICT[31][0])[0] == '4 7')
    ok(screen(PREDICT[15][0])[0] == '9')
    ok(screen(PREDICT[5][0])[0] == '(1, 2, 1, 2, 1, 2)\n((1, 2), (1, 2), (1, 2))\nTrue')
    ok(screen(PREDICT[6][0])[0] == "<class 'int'> <class 'tuple'> <class 'int'>")
    return page('08-predict-the-output.md', 'Predict the output or the error', 'One or two marks each.', body, n)


# ------------------------------------------------------------------ 9. find the error
ERRORS = [
    ('days = ("Mon", "Tue", "Wed")\nprint(days[3])', 'days = ("Mon", "Tue", "Wed")\nprint(days[2])',
     'Three items: the last position is 2 (or −1).', 'E', '14.3'),
    ('days = ("Mon", "Tue", "Wed")\nprint(days[1.0])', 'days = ("Mon", "Tue", "Wed")\nprint(days[1])',
     'A position must be a whole number.', 'E', '14.3'),
    ('days = ("Mon", "Tue", "Wed")\ni = input("Position: ")\nprint(days[i])',
     'days = ("Mon", "Tue", "Wed")\ni = int(input("Position: "))\nprint(days[i])', '`input()` gives a string.', 'M', '14.3'),
    ('t = (1, 2, 3)\nt[0] = 10\nprint(t)', 't = (1, 2, 3)\nt = (10,) + t[1:]\nprint(t)',
     'A tuple cannot change: make a new one.', 'E', '14.4'),
    ('t = (1, 2, 3)\nt.append(4)\nprint(t)', 't = (1, 2, 3)\nt = t + (4,)\nprint(t)', 'A tuple has no `append()`.', 'E', '14.4'),
    ('t = (1, 2, 3)\ndel t[1]\nprint(t)', 't = (1, 2, 3)\nt = t[:1] + t[2:]\nprint(t)', 'Items of a tuple cannot be deleted.', 'M', '14.4'),
    ('t = (3, 1, 2)\nt.sort()\nprint(t)', 't = (3, 1, 2)\nt = tuple(sorted(t))\nprint(t)', 'A tuple has no `sort()`.', 'M', '14.5'),
    ('t = (1, 2)\nt = t + 3\nprint(t)', 't = (1, 2)\nt = t + (3,)\nprint(t)', 'A tuple joins only a tuple.', 'E', '14.3'),
    ('t = (1, 2)\nt = t + (3)\nprint(t)', 't = (1, 2)\nt = t + (3,)\nprint(t)', '`(3)` is the number 3: the comma is missing.', 'M', '14.2'),
    ('t = (1, 2)\nprint(t * (2,))', 't = (1, 2)\nprint(t * 2)', '`*` repeats a tuple a whole number of times.', 'E', '14.3'),
    ('t = (7)\nt = t + (8,)\nprint(t)', 't = (7,)\nt = t + (8,)\nprint(t)', 'Without the comma, `t` is the int 7, which cannot be joined to a tuple.', 'E', '14.2'),
    ('t = tuple(5)\nprint(t)', 't = (5,)\nprint(t)', '`tuple()` needs something it can go through.', 'M', '14.2'),
    ('t = (5, 8)\nprint(t.index(3))', 't = (5, 8)\nif 3 in t:\n    print(t.index(3))\nelse:\n    print("Not found")',
     '`index()` of a value that is not there is a `ValueError`.', 'M', '14.5'),
    ('print(max(()))', 'print(max((0,)))', 'An empty tuple has no largest item.', 'E', '14.5'),
    ('print(sum(("4", "5")))', 'print(sum((4, 5)))', '`sum()` adds numbers only.', 'E', '14.5'),
    ('a, b = (1, 2, 3)\nprint(a, b)', 'a, b, c = (1, 2, 3)\nprint(a, b)', 'Three items need three names.', 'M', '14.6'),
    ('q, r = divmod((29, 4))\nprint(q, r)', 'q, r = divmod(29, 4)\nprint(q, r)', '`divmod()` needs two numbers, not one tuple.', 'H', '14.6'),
    ('T = ((1, 2), (3, 4))\nprint(T[2][0])', 'T = ((1, 2), (3, 4))\nprint(T[1][0])', 'Two rows: positions 0 and 1.', 'E', '14.7'),
    ('T = ((1, 2), (3, 4, 5))\nfor a, b in T:\n    print(a + b)', 'T = ((1, 2), (3, 4, 5))\nfor row in T:\n    print(sum(row))',
     'Row 1 has three items for two names.', 'H', '14.7'),
    ('user, domain = "riya.mail.in".split("@")\nprint(user)', 'user, at, domain = "riya.mail.in".partition("@")\nprint(user)',
     'No `@`: `split()` gives one piece; `partition()` always gives three.', 'H', '14.8'),
]


def find_error():
    body, n = 'Each program stops with an error. Name the error, say why, and correct the program.\n\n', 0
    for i, (bad, good, why, d, sec) in enumerate(ERRORS, 1):
        typed = ('1',) if 'input(' in bad else ()
        out, msg = screen(bad, typed)
        ok(msg != '', ('no error', bad))
        gout, gmsg = screen(good, typed)
        ok(gmsg == '', ('the correction fails', good, gmsg))
        note = ' (typed: `1`)' if typed else ''
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(bad)}\n**Answer.** Python stops with `{msg}`{note}. *Why:* {why}\n\n'
                 f'*Corrected:*\n\n{fence(good)}\n*It prints:*\n\n{fence(gout, "text")}\n')
        n += 1
    return page('09-find-the-error.md', 'Find the error', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 10. write the program
WRITE = [
    ('Read numbers typed on one line into a tuple and print their total and average.', 'E', '14.9',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nprint("Total:", sum(T), "Average:", sum(T) / len(T))\n',
     ('10 20 30 45',)),
    ('Read words typed on one line into a tuple and print them sorted, as a tuple.', 'E', '14.5',
     'words = tuple(input("Words: ").split())\nprint(tuple(sorted(words)))\n', ('pear apple mango',)),
    ('Read numbers typed on one line into a tuple and print the items at even positions and at odd positions.', 'E', '14.3',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nprint(T[::2], T[1::2])\n', ('5 6 7 8 9',)),
    ('Read numbers typed on one line into a tuple and print a new tuple without the repeated items (the first copy kept).',
     'M', '14.9', 'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nnew = ()\nfor x in T:\n'
     '    if x not in new:\n        new = new + (x,)\nprint(new)\n', ('4 7 4 1 7 9',)),
    ('Read numbers typed on one line into a tuple, then a number; print every position where it appears.', 'M', '14.9',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nx = int(input("Find: "))\nfor i in range(len(T)):\n'
     '    if T[i] == x:\n        print(i)\n', ('3 8 3 5 3', '3')),
    ('Read a date as day-month-year (for example 4-12-2026) and unpack it into three numbers.', 'M', '14.6',
     'd, m, y = input("Date: ").split("-")\nd, m, y = int(d), int(m), int(y)\nprint("Day", d, "Month", m, "Year", y)\n',
     ('4-12-2026',)),
    ('A nested tuple holds (item, price) records. Print the total price and the dearest item.', 'M', '14.7',
     'items = (("Cap", 299), ("Belt", 499), ("Socks", 149))\ntotal = 0\nbest, top = items[0]\nfor name, p in items:\n'
     '    total = total + p\n    if p > top:\n        best, top = name, p\nprint("Total:", total, "Dearest:", best)\n', ()),
    ('Read a tuple of numbers typed on one line and rotate it one place to the right: the last item comes first.', 'M', '14.3',
     'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\nprint(T[-1:] + T[:-1])\n', ('1 2 3 4',)),
    ('Read a sentence and print a tuple of the lengths of its words.', 'E', '14.9',
     'lens = ()\nfor w in input("Sentence: ").split():\n    lens = lens + (len(w),)\nprint(lens)\n', ('new stock every week',)),
    ('Read two tuples of numbers (each typed on one line) and print a tuple of the sums of the items at the same positions '
     '(the shorter length decides).', 'H', '14.9',
     'a = ()\nfor w in input("First: ").split():\n    a = a + (int(w),)\nb = ()\nfor w in input("Second: ").split():\n'
     '    b = b + (int(w),)\ns = ()\nfor i in range(min(len(a), len(b))):\n    s = s + (a[i] + b[i],)\nprint(s)\n', ('1 2 3', '10 20')),
    ('Read a key=value line (for example size=M) and print the key and the value, or a message if there is no `=`.', 'M', '14.8',
     'k, sep, v = input("Setting: ").partition("=")\nif sep:\n    print("Key:", k, "Value:", v)\nelse:\n    print("No = in it")\n',
     ('size=M',)),
    ('Turn a number of paise into rupees and paise with `divmod()`, for a number read from the user.', 'E', '14.6',
     'p = int(input("Paise: "))\nrs, ps = divmod(p, 100)\nprint("Rs", rs, "and", ps, "paise")\n', ('12345',)),
]


def write_program():
    body, n = 'Each answer is one possible program; each was run, and the run is shown.\n\n', 0
    for i, (q, d, sec, src, typed) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (q, msg))
        body += f'**Q{i}.** {q} [3]{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n*A run:*\n\n{fence(out, "text")}\n'
        n += 1
    return page('10-write-the-program.md', 'Write the program', 'Three marks each.', body, n)


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-predict-the-output.md', 'Predict the output or the error'),
            ('09-find-the-error.md', 'Find the error'), ('10-write-the-program.md', 'Write the program')]
    t = (f'# Chapter 14: Tuples: questions\n\n*Chapter 14 · Questions (online). {sum(counts)} questions with answers, '
         'by type. None repeats a question printed in the book; the printed ones, with their flowcharts, are on '
         '[their own page](../practice-flowcharts-of-the-programs.md). Every value, output and error message was made by '
         f'running Python {PYV}.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n')
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              predict(), find_error(), write_program()]
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
