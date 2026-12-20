"""Chapter 13 questions by type, online (4 Dec 2026; online plan ch13-online-plan-v4-1.md, O20; benchmark BM10, BM11,
BM12, BM16). About 250 questions on 10 pages in book/unit-2/013-ch13-lists/questions/.
Every value, every output and every error message is made here by running Python (a fresh interpreter, ch13_common):
an option, a blank or a true/false answer that names a value is checked against what Python gives. None repeats a
printed question of Chapter 13 v4 (rule 6.37): the lists are new ones (cities, a week's temperatures, a cricket
score card, a playlist, a class table), not the book's cart, prices and sales.
Run from the repository root:  py -3.12 tools/ch13_typed_questions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_common import D, PYV, checks, evals, last_line, ok, run_file, traceback_of  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
TOTAL = [0]


def page(name, title, intro, body, n):
    head = (f'# Chapter 13: Lists: {title} ({n})\n\n*Chapter 13 · Questions (online). {intro} The difficulty '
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


C4 = 'cities = ["Agra", "Pune", "Kochi", "Ooty"]'
M4 = 'm = [4, 9, 4, 1]'

# ------------------------------------------------------------------ 1. multiple choice
# (question words, expression or None, setup, options, the right option if not decided by Python, why, d, section)
MCQ = [
    ('`len(["Pune", "Goa", ""])` is:', 'len(["Pune", "Goa", ""])', '', ['`2`', '`3`', '`4`', '`Error`'], None,
     'The empty string is an item too: three items.', 'E', '13.1'),
    ('Which of these is an empty list?', None, '', ['`{}`', '`[]`', '`()`', '`""`'], 1,
     'Square brackets make a list; `{}` is an empty dictionary (Chapter 15), `()` an empty tuple (Chapter 14), `""` the empty string.', 'E', '13.1'),
    (f'For `{C4}`, `cities[1]` is:', 'cities[1]', C4, ["`'Agra'`", "`'Pune'`", "`'Kochi'`", '`Error`'], None,
     'Positions start at 0: Agra 0, Pune 1.', 'E', '13.2'),
    (f'For `{C4}`, `cities[-1]` is:', 'cities[-1]', C4, ["`'Agra'`", "`'Kochi'`", "`'Ooty'`", '`Error`'], None,
     '−1 is always the last item.', 'E', '13.2'),
    (f'For `{C4}`, which gives an error?', None, C4, ['`cities[3]`', '`cities[-4]`', '`cities[4]`', '`cities[1:9]`'], 2,
     'Four items have the positions 0 to 3 and −4 to −1; a slice never gives an error.', 'M', '13.2'),
    (f'For `{C4}`, `cities[1:3]` is:', 'cities[1:3]', C4,
     ["`['Pune', 'Kochi']`", "`['Pune', 'Kochi', 'Ooty']`", "`['Agra', 'Pune', 'Kochi']`", "`'Pune'`"], None,
     'Positions 1 and 2; the stop, 3, is left out.', 'E', '13.2'),
    (f'For `{C4}`, `cities[::-2]` is:', 'cities[::-2]', C4,
     ["`['Ooty', 'Pune']`", "`['Agra', 'Kochi']`", "`['Ooty', 'Kochi']`", "`['Pune', 'Agra']`"], None,
     'From the end, every second item: positions 3 and 1.', 'M', '13.2'),
    (f'For `{C4}`, `type(cities[0:1])` is:', 'type(cities[0:1])', C4,
     ["`<class 'str'>`", "`<class 'list'>`", "`<class 'int'>`", '`Error`'], None,
     'A slice is a list, even of one item; `cities[0]` would be a string.', 'M', '13.2'),
    ('`list("Goa")` gives:', 'list("Goa")', '', ["`['Goa']`", "`['G', 'o', 'a']`", "`'Goa'`", '`Error`'], None,
     '`list()` makes each character of a string an item.', 'E', '13.1'),
    ('`list(range(3, 10, 3))` gives:', 'list(range(3, 10, 3))', '',
     ['`[3, 6, 9]`', '`[3, 6, 9, 10]`', '`[3, 10, 3]`', '`[6, 9]`'], None, 'From 3, in steps of 3, while less than 10.', 'E', '13.1'),
    ('`[2, 4] + [6]` gives:', '[2, 4] + [6]', '', ['`[8, 10]`', '`[2, 4, 6]`', '`[2, 4, [6]]`', '`Error`'], None,
     '`+` joins the two lists into a new list.', 'E', '13.5'),
    ('`[0] * 4` gives:', '[0] * 4', '', ['`[0]`', '`[0, 0, 0, 0]`', '`[4]`', '`0`'], None,
     '`*` repeats the items: a quick row of four counters.', 'E', '13.5'),
    ('`"Goa" in ["Agra", "Goa"]` gives:', '"Goa" in ["Agra", "Goa"]', '', ['`True`', '`False`', '`1`', '`Error`'], None,
     '`"Goa"` is one of the items.', 'E', '13.5'),
    ('`"Go" in ["Agra", "Goa"]` gives:', '"Go" in ["Agra", "Goa"]', '', ['`True`', '`False`', '`1`', '`Error`'], None,
     '`in` compares whole items; `"Go"` is part of an item, not an item.', 'M', '13.5'),
    ('After `t = [5, 8]` and `t.append([1, 2])`, `len(t)` is:', 'len(t)', 't = [5, 8]\nt.append([1, 2])',
     ['`2`', '`3`', '`4`', '`Error`'], None, '`append()` adds the list as one item.', 'M', '13.7'),
    ('After `t = [5, 8]` and `t.extend([1, 2])`, `len(t)` is:', 'len(t)', 't = [5, 8]\nt.extend([1, 2])',
     ['`2`', '`3`', '`4`', '`Error`'], None, '`extend()` adds each item.', 'M', '13.7'),
    (f'For `{M4}`, `m.index(4)` is:', 'm.index(4)', M4, ['`0`', '`2`', '`4`', '`[0, 2]`'], None,
     'The position of the **first** 4.', 'E', '13.7'),
    (f'For `{M4}`, `m.count(4)` is:', 'm.count(4)', M4, ['`1`', '`2`', '`4`', '`0`'], None,
     'Two items are equal to 4.', 'E', '13.7'),
    (f'For `{M4}`, after `m.remove(4)`, `m` is:', 'm', M4 + '\nm.remove(4)',
     ['`[9, 1]`', '`[9, 4, 1]`', '`[4, 9, 4]`', '`[4, 9, 1]`'], None, '`remove()` removes only the first 4.', 'M', '13.7'),
    (f'For `{M4}`, `x = m.pop()` makes `x`:', 'x', M4 + '\nx = m.pop()', ['`4`', '`1`', '`None`', '`[4, 9, 4]`'], None,
     '`pop()` removes the last item and gives it back.', 'E', '13.7'),
    (f'For `{M4}`, `m.pop(1)` gives:', 'm.pop(1)', M4, ['`4`', '`9`', '`None`', '`Error`'], None,
     'The item at position 1.', 'E', '13.7'),
    (f'For `{M4}`, after `m.insert(2, 7)`, `m` is:', 'm', M4 + '\nm.insert(2, 7)',
     ['`[4, 9, 7, 4, 1]`', '`[4, 7, 9, 4, 1]`', '`[4, 9, 4, 7, 1]`', '`[4, 9, 7, 1]`'], None,
     '7 goes before the item at position 2; nothing is replaced.', 'M', '13.7'),
    ('`sorted([30, 5, 12])` gives:', 'sorted([30, 5, 12])', '', ['`[5, 12, 30]`', '`[30, 12, 5]`', '`None`', '`[30, 5, 12]`'],
     None, 'A new list, smallest first.', 'E', '13.7'),
    ('`max(["Pune", "Agra", "Ooty"])` gives:', 'max(["Pune", "Agra", "Ooty"])', '',
     ["`'Agra'`", "`'Ooty'`", "`'Pune'`", '`Error`'], None, 'Strings compare by their first different character: P is after O and A.', 'M', '13.7'),
    ('`min([3, -7, 0])` gives:', 'min([3, -7, 0])', '', ['`0`', '`3`', '`-7`', '`7`'], None, 'The smallest number.', 'E', '13.7'),
    ('`sum([2.5, 1.5, 4])` gives:', 'sum([2.5, 1.5, 4])', '', ['`8`', '`8.0`', '`7.5`', '`Error`'], None,
     'A float in the sum makes the total a float.', 'M', '13.7'),
    ('Which of these is a method, not a function?', None, '', ['`len()`', '`sorted()`', '`append()`', '`max()`'], 2,
     'A method is written after the list with a dot: `L.append(x)`.', 'E', '13.7'),
    ('Which of these does **not** change the list `L`?', None, '', ['`L.sort()`', '`sorted(L)`', '`L.reverse()`', '`L.clear()`'], 1,
     '`sorted()` is a function: it gives a new list.', 'E', '13.7'),
    ('After `a = [5, 6]`, `b = a` and `b.insert(0, 4)`, `a` is:', 'a', 'a = [5, 6]\nb = a\nb.insert(0, 4)',
     ['`[5, 6]`', '`[4, 5, 6]`', '`[4]`', '`Error`'], None, '`b` is a second name for the same list.', 'M', '13.4'),
    ('After `a = [1, 2]`, `b = a[:]` and `b.append(3)`, `a` is:', 'a', 'a = [1, 2]\nb = a[:]\nb.append(3)',
     ['`[1, 2]`', '`[1, 2, 3]`', '`[3]`', '`Error`'], None, '`a[:]` is a copy: only the copy changes.', 'M', '13.4'),
    ('After `a = [1, 2]` and `b = list(a)`, `a is b` is:', 'a is b', 'a = [1, 2]\nb = list(a)',
     ['`True`', '`False`', '`None`', '`Error`'], None, '`list(a)` makes a new list.', 'M', '13.4'),
    ('After `a = [1, 2]` and `b = list(a)`, `a == b` is:', 'a == b', 'a = [1, 2]\nb = list(a)',
     ['`True`', '`False`', '`None`', '`Error`'], None, 'The two lists hold the same items.', 'M', '13.4'),
    ('`[[1, 2], [3, 4]][1][0]` is:', '[[1, 2], [3, 4]][1][0]', '', ['`1`', '`2`', '`3`', '`4`'], None,
     'Row 1 is `[3, 4]`; its item 0 is 3.', 'E', '13.8'),
    ('`len([[1, 2], [3, 4], []])` is:', 'len([[1, 2], [3, 4], []])', '', ['`2`', '`3`', '`4`', '`5`'], None,
     'Three rows; the empty row is an item too.', 'M', '13.8'),
    ('`"10-12-2026".split("-")` gives:', '"10-12-2026".split("-")', '',
     ["`['10', '12', '2026']`", '`[10, 12, 2026]`', "`['10-12-2026']`", "`'10 12 2026'`"], None,
     'The pieces are strings, cut at each hyphen.', 'E', '13.9'),
    ('`"+".join(["a", "b", "c"])` gives:', '"+".join(["a", "b", "c"])', '',
     ["`'a+b+c'`", "`'+a+b+c+'`", "`['a+b+c']`", '`Error`'], None, 'The glue goes only between the pieces.', 'E', '13.9'),
    ('`[1, 2] * 0` gives:', '[1, 2] * 0', '', ['`[1, 2]`', '`[]`', '`0`', '`Error`'], None, 'Zero copies: the empty list.', 'M', '13.5'),
    ('`[1, 2, 3][5:]` gives:', '[1, 2, 3][5:]', '', ['`[]`', '`[3]`', '`IndexError`', '`None`'], None,
     'A slice past the end is the empty list, not an error.', 'M', '13.2'),
    ('`bool([0])` is:', 'bool([0])', '', ['`True`', '`False`', '`0`', '`Error`'], None,
     'Only the empty list counts as `False`; `[0]` has an item.', 'M', '13.1'),
    ('After `g = [3, 1, 2]` and `g.reverse()`, `g` is:', 'g', 'g = [3, 1, 2]\ng.reverse()',
     ['`[1, 2, 3]`', '`[2, 1, 3]`', '`[3, 2, 1]`', '`None`'], None, '`reverse()` turns the order round; it does not sort.', 'M', '13.7'),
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
        letters = 'abcd'
        o = ' '.join(f'({letters[k]}) {x}' for k, x in enumerate(opts))
        body += f'**Q{i}.** {qtext} {o}{tag(d, sec)}\n\n**Answer.** ({letters[right]}) {opts[right]}. *Why:* {why}\n\n'
        n += 1
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ------------------------------------------------------------------ 2. fill in the blanks
# (sentence with ______, answer, expression whose value is the answer or None, setup, d, section)
FILL = [
    ('The items of a list are written between ______ brackets.', 'square', None, '', 'E', '13.1'),
    ('`len([7, 8, 9, 10])` is ______.', '4', 'len([7, 8, 9, 10])', '', 'E', '13.1'),
    ('In a list of 6 items, the last forward position is ______.', '5', None, '', 'E', '13.2'),
    ('`[3, 6, 9][-1]` is ______.', '9', '[3, 6, 9][-1]', '', 'E', '13.2'),
    ('`[3, 6, 9][1:]` is ______.', '[6, 9]', '[3, 6, 9][1:]', '', 'E', '13.2'),
    ('A value that can be changed after it is made is called ______.', 'mutable', None, '', 'E', '13.3'),
    ('To add one item at the end of a list, use the method ______.', '`append()`', None, '', 'E', '13.7'),
    ('`[1, 2, 3].index(3)` is ______.', '2', '[1, 2, 3].index(3)', '', 'E', '13.7'),
    ('`[5, 5, 6].count(5)` is ______.', '2', '[5, 5, 6].count(5)', '', 'E', '13.7'),
    ('`sum([10, 20, 30])` is ______.', '60', 'sum([10, 20, 30])', '', 'E', '13.7'),
    ('`max([2, 11, 7])` is ______.', '11', 'max([2, 11, 7])', '', 'E', '13.7'),
    ('`list("ab") + ["c"]` is ______.', "['a', 'b', 'c']", 'list("ab") + ["c"]', '', 'M', '13.5'),
    ('`["x"] * 3` is ______.', "['x', 'x', 'x']", '["x"] * 3', '', 'E', '13.5'),
    ('`5 not in [1, 5]` is ______.', 'False', '5 not in [1, 5]', '', 'E', '13.5'),
    ('The method that removes every item and leaves an empty list is ______.', '`clear()`', None, '', 'E', '13.7'),
    ('The function that gives a new sorted list and leaves the list unchanged is ______.', '`sorted()`', None, '', 'E', '13.7'),
    ('`sorted([4, 1, 3], reverse=True)` is ______.', '[4, 3, 1]', 'sorted([4, 1, 3], reverse=True)', '', 'M', '13.7'),
    ('A second name for the same list is called an ______.', 'alias', None, '', 'E', '13.4'),
    ('`"a b  c".split()` is ______.', "['a', 'b', 'c']", '"a b  c".split()', '', 'M', '13.9'),
    ('`"".join(["2", "0", "2", "6"])` is ______.', "'2026'", '"".join(["2", "0", "2", "6"])', '', 'M', '13.9'),
    ('`[[1, 2], [3]][0][1]` is ______.', '2', '[[1, 2], [3]][0][1]', '', 'E', '13.8'),
    ('`len([[]])` is ______.', '1', 'len([[]])', '', 'M', '13.8'),
    ('Going through a list one item at a time is called ______ the list.', 'traversing', None, '', 'E', '13.6'),
    ('For a list of 4 items, `range(len(L))` gives the positions ______.', '0, 1, 2, 3', None, '', 'E', '13.6'),
    ('`list(range(4))` is ______.', '[0, 1, 2, 3]', 'list(range(4))', '', 'E', '13.1'),
    ('`[9, 8, 7][::2]` is ______.', '[9, 7]', '[9, 8, 7][::2]', '', 'E', '13.2'),
    ('`[1, 2].remove(5)` stops the program with a ______.', '`ValueError`', '[1, 2].remove(5)', '', 'M', '13.7'),
    ('`[1, 2] * 2.0` stops the program with a ______.', '`TypeError`', '[1, 2] * 2.0', '', 'M', '13.5'),
    ('`[].pop()` stops the program with an ______.', '`IndexError`', '[].pop()', '', 'M', '13.7'),
    ('`[10, 20, 30].pop(0)` gives ______.', '10', '[10, 20, 30].pop(0)', '', 'E', '13.7'),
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
    ('`[1, 2]` and `[2, 1]` are equal lists.', False, '[1, 2] == [2, 1]', '', 'The order of the items matters.', 'E', '13.1'),
    ('A list may hold another list as an item.', True, None, '', '`["Cap", ["S", "M"]]` is a list of two items.', 'E', '13.1'),
    ('`len([])` is 0.', True, 'len([]) == 0', '', 'The empty list has no items.', 'E', '13.1'),
    ('`[10, 20, 30][3]` is 30.', False, None, '', 'The positions are 0, 1, 2: position 3 is an `IndexError`; 30 is at 2.', 'E', '13.2'),
    ('A slice of a list is always a list.', True, None, '', 'Even a slice of one item, or of none, is a list.', 'E', '13.2'),
    ('`L[-1]` and `L[len(L) - 1]` name the same item of a non-empty list.', True, None, '', 'Both name the last position.', 'M', '13.2'),
    ('`L[1.0]` gives the item at position 1.', False, None, '', 'A position must be a whole number: `TypeError`.', 'M', '13.2'),
    ('`L.append(x)` gives back the new list.', False, 'L.append(1) is not None', 'L = []', 'It changes `L` in place and gives back `None`.', 'M', '13.7'),
    ('`extend()` with a string adds each character as an item.', True, 'L == ["a", "b"]', 'L = []\nL.extend("ab")', '`extend()` goes through the string character by character.', 'M', '13.7'),
    ('`insert()` with a position past the end gives an `IndexError`.', False, None, '', 'It adds the item at the end.', 'M', '13.7'),
    ('`pop()` with no position removes the first item.', False, None, '', 'It removes the **last** item.', 'E', '13.7'),
    ('`remove(x)` removes every item equal to `x`.', False, 'L.count(1) == 0', 'L = [1, 2, 1]\nL.remove(1)', 'Only the first; one 1 is left.', 'M', '13.7'),
    ('`sorted(L)` changes the list `L`.', False, None, '', 'It gives a new sorted list; `L` is unchanged.', 'E', '13.7'),
    ('`[2, 1].sort()` gives back `None`.', True, '[2, 1].sort() is None', '', 'It sorts in place and gives back nothing.', 'E', '13.7'),
    ('`max([])` is 0.', False, None, '', 'An empty list has no largest item: `ValueError`.', 'M', '13.7'),
    ('`sum(["a", "b"])` gives `"ab"`.', False, None, '', '`sum()` adds numbers only: `TypeError`.', 'M', '13.7'),
    ('After `a = [1]` and `b = a`, `b is a` is `True`.', True, 'b is a', 'a = [1]\nb = a', 'One list with two names.', 'E', '13.4'),
    ('After `a = [1]` and `b = a[:]`, `b == a` is `True` and `b is a` is `False`.', True, '(b == a) and (b is not a)',
     'a = [1]\nb = a[:]', 'The same items in a new list.', 'M', '13.4'),
    ('`a = a + [1]` changes the list `a` named before, in place.', False, None, '', 'It makes a new list and moves the name `a` to it.', 'M', '13.4'),
    ('`a += [1]` changes the list in place.', True, 'b == [0, 1]', 'a = [0]\nb = a\na += [1]', 'A second name sees the change.', 'M', '13.4'),
    ('`[0] * 3` gives `[0, 0, 0]`.', True, '[0] * 3 == [0, 0, 0]', '', 'Repetition.', 'E', '13.5'),
    ('`3 in [[1, 2, 3]]` is `True`.', False, '3 in [[1, 2, 3]]', '', 'The only item is the list `[1, 2, 3]`.', 'M', '13.5'),
    ('The rows of a nested list must all have the same length.', False, None, '', '`[[1], [2, 3]]` is a list too.', 'E', '13.8'),
    ('`"a,b".split(",")` gives `["a", "b"]`.', True, '"a,b".split(",") == ["a", "b"]', '', 'Cut at the comma.', 'E', '13.9'),
    ('`" ".join([1, 2])` gives `"1 2"`.', False, None, '', '`join()` needs strings: `TypeError`.', 'M', '13.9'),
    ('`del L` removes all the items but keeps the list named `L`.', False, None, '', 'It removes the name: `L` is then a `NameError`. `L.clear()` keeps an empty list.', 'M', '13.3'),
    ('An empty list counts as `False` in an `if`.', True, 'not []', '', 'Only the empty list does.', 'M', '13.1'),
    ('`list(5)` gives `[5]`.', False, None, '', 'A number cannot be gone through: `TypeError`. `[5]` is written directly.', 'M', '13.1'),
    ('`L.index(x)` gives −1 when `x` is not in `L`.', False, None, '', 'It stops with a `ValueError`; −1 is what a string\'s `find()` gives.', 'M', '13.7'),
    ('Removing items from a list while a `for` loop goes through that list can skip items.', True, None, '',
     'The later items move one place left, and the loop moves on.', 'M', '13.6'),
]


def true_false():
    body, n = '', 0
    for i, (st, truth, expr, setup, why, d, sec) in enumerate(TF, 1):
        if expr is not None:
            r = value(expr, setup)
            ok(r == ('value', str(truth)), (st, r))
        body += f'**Q{i}.** {st}{tag(d, sec)}\n\n**Answer.** {"True" if truth else "False"}. *Why:* {why}\n\n'
        n += 1
    # the errors named in the reasons
    ok(value('[1, 2][i]', 'i = 1.0')[1].startswith('TypeError'))
    for e, name in [('[10, 20, 30][3]', 'IndexError'), ('max([])', 'ValueError'),
                    ('sum(["a", "b"])', 'TypeError'), ('" ".join([1, 2])', 'TypeError'), ('list(5)', 'TypeError'),
                    ('[1].index(2)', 'ValueError')]:
        ok(value(e)[1].startswith(name), e)
    return page('03-true-false.md', 'True or false', 'One mark each. Give the reason too.', body, n)


# ------------------------------------------------------------------ 4. assertion and reason
AR_KEY = ('*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the '
          'correct explanation. (c) A is true, R is false. (d) A is false, R is true.*\n\n')
AR = [
    ('`[499, "Cap", [1, 2]]` is a list of three items.', 'A list may hold items of different types, a list among them.', 'a', '', 'E', '13.1'),
    ('`L[-len(L) - 1]` is an `IndexError` for any list `L`.', 'Counted from the end, the first item is at `-len(L)`.', 'a', '', 'M', '13.2'),
    ('`[7, 8, 9][-4]` is 7.', 'For a list of n items, −n is the position of the first item.', 'd',
     'For three items −3 is the first; −4 is an `IndexError`. R is true.', 'M', '13.2'),
    ('`L.sort()` and `sorted(L)` both give back a sorted list.', '`sort()` changes the list in place.', 'd',
     '`L.sort()` gives back `None`. R is true.', 'M', '13.7'),
    ('After `b = a`, `b.append(1)` changes `a` too.', 'An assignment ties a second name to the same list.', 'a', '', 'M', '13.4'),
    ('`[1, 2] + [[3]]` gives `[1, 2, [3]]`.', '`+` joins the items of two lists into a new list.', 'a', '', 'M', '13.5'),
    ('`len([1, [2, 3]])` is 3.', 'A list inside a list counts as one item.', 'd', 'The length is 2. R is true.', 'M', '13.1'),
    ('`[].pop()` gives `None`.', '`pop()` gives back the item it removed.', 'd', '`[].pop()` is an `IndexError`. R is true.', 'M', '13.7'),
    ('`"1 2 3".split()` gives `[\'1\', \'2\', \'3\']`.', '`split()` gives a list of strings.', 'a', '', 'E', '13.9'),
    ('`sum("1 2".split())` gives 3.', 'The items that `split()` gives are strings.', 'd',
     'Strings cannot be summed: `TypeError`. R is true, and is why.', 'M', '13.9'),
    ('`L.insert(0, x)` puts `x` first.', 'The items from position 0 on move one place right.', 'a', '', 'E', '13.7'),
    ('`del L[1:3]` removes two items of a list of five.', 'The stop of a slice is left out.', 'a', '', 'M', '13.3'),
    ('`[2, 4, 6].index(4)` is 1.', '`index()` gives the position of the first item equal to its argument.', 'a', '', 'E', '13.7'),
    ('`max(["Belt", "cap"])` is `"cap"`.', 'Small letters have larger codes than capitals.', 'a', '', 'M', '13.7'),
    ('Lists, strings and tuples can all be sliced.', 'All three are sequences.', 'a', '', 'E', '13.2'),
]


def ar_check():
    for e, want in [('len([499, "Cap", [1, 2]])', '3'), ('[2, 4, 6].index(4)', '1'), ('max(["Belt", "cap"])', "'cap'"),
                    ('len([1, [2, 3]])', '2'), ('"1 2 3".split()', "['1', '2', '3']"), ('[1, 2] + [[3]]', '[1, 2, [3]]')]:
        ok(value(e) == ('value', want), e)
    ok(value('L[-len(L) - 1]', 'L = [4, 5]')[1].startswith('IndexError'))
    for e, name in [('[7, 8, 9][-4]', 'IndexError'), ('[].pop()', 'IndexError'), ('sum("1 2".split())', 'TypeError')]:
        ok(value(e)[1].startswith(name), e)
    ok(value('L', 'L = [1, 2, 3, 4, 5]\ndel L[1:3]') == ('value', '[1, 4, 5]'))
    ok(value('[3, 1].sort()') == ('value', 'None'))


def assertion_reason():
    ar_check()
    body, n = AR_KEY, 0
    for i, (a, r, k, why, d, sec) in enumerate(AR, 1):
        body += f'**Q{i}.** **A:** {a} **R:** {r}{tag(d, sec)}\n\n**Answer.** ({k}).' + (f' *Why:* {why}' if why else '') + '\n\n'
        n += 1
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, n)


# ------------------------------------------------------------------ 5. short answer
SHORT = [
    ('What is a list? How is it written?', 'A row of values kept under one name. It is written in square brackets, with commas between the items: `["Agra", "Pune"]`.', 'E', '13.1'),
    ('What is the difference between `[]` and `[0]`?', '`[]` is the empty list, with no items (length 0, counts as `False`); `[0]` has one item, the number 0 (length 1, counts as `True`).', 'E', '13.1'),
    ('Why do positions start at 0?', 'A position counts the steps from the start of the list: the first item is 0 steps from the start.', 'E', '13.2'),
    ('For `t = [31, 28, 35]`, what is the difference between `t[1]` and `t[1:2]`?', '`t[1]` is the item, the number 28; `t[1:2]` is a slice, a new list of one item, `[28]`.', 'M', '13.2'),
    ('Explain "mutable" with a list and a string.', '`L = [1, 2]`, then `L[0] = 5`, changes the list itself: a list is mutable. `s = "ab"`, then `s[0] = "x"`, is a `TypeError`: a string is immutable.', 'E', '13.3'),
    ('What happens to the later items when `del L[1]` runs?', 'The item at position 1 is removed, and every later item moves one place left: its position goes down by 1.', 'E', '13.3'),
    ('What is an alias? Give an example.', 'A second name for the same list. After `a = [1]` and `b = a`, `b` is an alias of `a`: `b.append(2)` is seen through `a`.', 'E', '13.4'),
    ('Name three ways to copy a list `L`.', '`L[:]`, `list(L)` and `L.copy()`; each makes a new list with the same items.', 'E', '13.4'),
    ('What do `==` and `is` ask about two lists?', '`==`: do they hold the same items in the same order? `is`: are they the same list? A copy is `==` but not `is`.', 'M', '13.4'),
    ('Why does `L + 5` fail for a list `L`? Correct it.', '`+` joins a list only to a list: `TypeError`. Write `L + [5]` (a new list) or `L.append(5)` (in place).', 'E', '13.5'),
    ('Why is `"Ag" in ["Agra"]` `False`?', '`in` compares whole items with `==`; `"Ag"` is part of the string `"Agra"`, but no item equals `"Ag"`.', 'M', '13.5'),
    ('When do you loop over the positions of a list instead of its items?', 'When the position is needed (to print it, or to look at a neighbour), and when the items must be changed, because `L[i] = …` needs the position.', 'E', '13.6'),
    ('Why does `for t in temps: t = t + 1` not change `temps`?', '`t` is a name tied to each item in turn; `t = t + 1` ties `t` to a new number and leaves the list as it was.', 'M', '13.6'),
    ('What is the difference between a function and a method? Give one example of each for lists.', 'A function takes the list in its brackets: `len(L)`. A method is written after the list with a dot: `L.append(4)`.', 'E', '13.7'),
    ('What is the difference between `insert()` and `append()`?', '`append(x)` adds `x` at the end; `insert(i, x)` puts `x` at position `i`, moving the items from `i` on one place right.', 'E', '13.7'),
    ('What do `count()` and `index()` give? Which can stop the program?', '`count(x)`: how many items equal `x` (0 if none). `index(x)`: the position of the first item equal to `x`; it stops with a `ValueError` if there is none.', 'M', '13.7'),
    ('What is the difference between `L.clear()` and `del L`?', '`L.clear()` removes every item: `L` is then `[]`. `del L` removes the name: using `L` afterwards is a `NameError`.', 'M', '13.3, 13.7'),
    ('What is the difference between `L.reverse()` and `L[::-1]`?', '`L.reverse()` reverses `L` in place and gives back `None`; `L[::-1]` gives a new, reversed list and leaves `L` unchanged.', 'M', '13.7'),
    ('Why does `t = t.append(5)` lose the list?', '`append()` changes `t` and gives back `None`; the assignment then ties `t` to `None`.', 'M', '13.7'),
    ('How many loops does it take to print every item of a nested list, and why?', 'Two, one inside the other: the outer loop takes each row, and the inner loop takes each item of that row.', 'E', '13.8'),
    ('What does `"S,M,,L".split(",")` give, and why?', "`['S', 'M', '', 'L']`: between the two commas is an empty piece.", 'M', '13.9'),
    ('Why must every item be a string for `join()`?', '`join()` builds one string from the pieces; a number is not a string: `TypeError`. Use `str()` on each number first.', 'M', '13.9'),
    ('How do you read five numbers typed on one line into a list of numbers?', '`line = input()`, then `nums = []` and `for w in line.split(): nums.append(int(w))`: split into words, turn each into an `int`.', 'M', '13.9'),
    ('Why should you not remove items from a list while a `for` loop goes through it? Give a cure.', 'The later items move left, so the loop jumps over one. Loop over a copy (`for x in L[:]:`), or build a new list of the items to keep.', 'H', '13.6'),
    ('Why is `max([3, "a"])` an error?', 'A number and a string cannot be compared, so there is no largest item: `TypeError`.', 'M', '13.7'),
]


def short_answer():
    for e, want in [('[31, 28, 35][1]', '28'), ('[31, 28, 35][1:2]', '[28]'), ('"S,M,,L".split(",")', "['S', 'M', '', 'L']"),
                    ('"Ag" in ["Agra"]', 'False'), ('[1].clear()', 'None')]:
        ok(value(e) == ('value', want), e)
    for e, name in [('[1] + 5', 'TypeError'), ('max([3, "a"])', 'TypeError'), ('"-".join([1])', 'TypeError')]:
        ok(value(e)[1].startswith(name), e)
    ok(screen('L = [1]\ndel L\nprint(L)')[1] == "NameError: name 'L' is not defined")
    ok(value('t', 't = [1]\nt = t.append(5)') == ('value', 'None'))
    body, n = '', 0
    for i, (q, a, d, sec) in enumerate(SHORT, 1):
        body += f'**Q{i}.** {q} [2]{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 6. long answer
LONG = [
    ('Explain indexing and slicing of lists, with examples for `temps = [31, 28, 35, 33, 29, 30]`. [4]', 'M', '13.2',
     'temps = [31, 28, 35, 33, 29, 30]', ['temps[0]', 'temps[-1]', 'temps[2:5]', 'temps[:3]', 'temps[-2:]', 'temps[::2]', 'temps[::-1]'],
     '**Indexing** gives one item by its position: forward from 0, backward from −1. **Slicing** gives a new list, '
     '`L[start:stop:step]`, from the start up to the stop, the stop left out. With the week\'s temperatures:'),
    ('Explain concatenation, repetition and membership for lists, with examples. [3]', 'E', '13.5', 'a = ["S", "M"]\nb = ["L"]',
     ['a + b', 'b + a', 'a * 2', '"M" in a', '"XL" in a', '"XL" not in b'],
     'Concatenation joins two lists into a new list with `+`; repetition repeats a list with `*` and a whole number; '
     'membership tests whether a value is an item, with `in` and `not in`. With `a = ["S", "M"]` and `b = ["L"]`:'),
    ('Explain six functions or methods that tell you something about a list without changing it. [4]', 'E', '13.7',
     'runs = [45, 12, 78, 0, 12]', ['len(runs)', 'max(runs)', 'min(runs)', 'sum(runs)', 'runs.count(12)', 'runs.index(78)', 'sorted(runs)'],
     '`len()`, `max()`, `min()`, `sum()` and `sorted()` are functions; `count()` and `index()` are methods. None of them '
     'changes the list. With `runs = [45, 12, 78, 0, 12]`:'),
]

LONG_PROGRAMS = [
    ('Read the marks of n students into a list. Print the highest, the lowest, and how many passed (33 or more). [4]',
     'M', '13.6, 13.10',
     'n = int(input("How many? "))\nmarks = []\nfor i in range(n):\n    marks.append(int(input("Marks: ")))\n'
     'passed = 0\nfor m in marks:\n    if m >= 33:\n        passed = passed + 1\n'
     'print("Highest:", max(marks), "Lowest:", min(marks))\nprint("Passed:", passed)\n',
     [('4', '56', '28', '91', '33')], 'Start empty, loop, append to read; then a counter in a second loop.'),
    ('Read words typed on one line and print a list of the words longer than four letters. [3]', 'E', '13.9, 13.10',
     'words = input("Words: ").split()\nlong = []\nfor w in words:\n    if len(w) > 4:\n        long.append(w)\nprint(long)\n',
     [('the store opens every morning',)], 'Start empty, loop, append only what passes the test.'),
    ('Read numbers typed on one line and print a new list of their squares. [3]', 'E', '13.9',
     'line = input("Numbers: ")\nsq = []\nfor w in line.split():\n    n = int(w)\n    sq.append(n * n)\nprint(sq)\n',
     [('3 -4 10',)], 'Each word is turned into a number, squared and appended.'),
    ('Read numbers typed on one line and print how many are even and how many odd. [3]', 'E', '13.10',
     'line = input("Numbers: ")\neven = odd = 0\nfor w in line.split():\n    if int(w) % 2 == 0:\n        even = even + 1\n'
     '    else:\n        odd = odd + 1\nprint("Even:", even, "Odd:", odd)\n',
     [('12 7 9 20 31',)], '`% 2` is 0 for an even number.'),
    ('Read items typed on one line and rotate the list one place to the left: the first item goes to the end. [3]',
     'M', '13.7', 'items = input("Items: ").split()\nif items:\n    first = items.pop(0)\n    items.append(first)\nprint(items)\n',
     [('Mon Tue Wed Thu',)], '`pop(0)` removes the first item and gives it back; `append()` puts it at the end. `if items:` skips an empty list.'),
    ('Read numbers typed on one line (at least two) and print the list without one copy of the largest and one copy of '
     'the smallest. [3]', 'M', '13.7',
     'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\nnums.remove(max(nums))\n'
     'nums.remove(min(nums))\nprint(nums)\n', [('7 3 9 5 3',)],
     '`remove()` removes the first copy of the value `max()` (or `min()`) gives; the other 3 stays.'),
    ('Read numbers typed on one line and say whether they are in ascending order (each at least as large as the one '
     'before). [4]', 'H', '13.6',
     'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\nin_order = True\n'
     'for i in range(1, len(nums)):\n    if nums[i] < nums[i - 1]:\n        in_order = False\n        break\n'
     'if in_order:\n    print("In ascending order")\nelse:\n    print("Not in order")\n',
     [('2 5 5 9',), ('2 9 5',)], 'Each number is compared with the one before it, so the loop starts at position 1; the first pair out of order ends the search.'),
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
    ok(screen(LONG_PROGRAMS[5][3], ('7 3 9 5 3',))[0].endswith('[7, 5, 3]'))
    return page('06-long-answer.md', 'Long-answer questions', 'Three or four marks each. Each program was run.', body, n)


# ------------------------------------------------------------------ 7. case studies
CASES = [
    ('The score card', 'A school cricket app keeps the runs of six batters, in batting order.',
     'runs = [45, 12, 78, 0, 33, 101]',
     [('How many runs did the team\'s batters make in all?', 'sum(runs)', '`sum()` adds the items.'),
      ('What was the highest score?', 'max(runs)', '`max()` gives the largest item.'),
      ('How many batters were out for 0 (a duck)?', 'runs.count(0)', '`count()` counts the items equal to 0.'),
      ('At which position did the top scorer bat (counted from 0)?', 'runs.index(max(runs))', '`index()` of the largest item.'),
      ('What were the three highest scores, highest first?', 'sorted(runs, reverse=True)[:3]', 'Sort a copy from largest to smallest, then slice the first three.'),
      ('What did the last batter score?', 'runs[-1]', '−1 is the last position.')]),
    ('A week\'s temperatures', 'A weather app keeps the highest temperature of each day of a week, Monday first.',
     'temps = [31, 33, 35, 34, 30, 29, 32]',
     [('What was the hottest temperature?', 'max(temps)', ''),
      ('By how many degrees did the hottest and coolest days differ?', 'max(temps) - min(temps)', 'The largest minus the smallest.'),
      ('What was the average, to one decimal place?', 'round(sum(temps) / len(temps), 1)', 'The total divided by the number of days.'),
      ('What were the temperatures from Wednesday to Friday?', 'temps[2:5]', 'Wednesday is position 2; the stop, 5, is left out.'),
      ('What is the middle temperature when they are sorted (the median)?', 'sorted(temps)[3]', 'Seven numbers: the middle one is at position 3 of the sorted list.'),
      ('Was any day below 30 degrees? Use `min()`.', 'min(temps) < 30', 'The coolest day was 29.')]),
    ('The playlist', 'A music app keeps a playlist as a list of song names.',
     'songs = ["Intro", "Raga", "Beat", "Outro"]',
     [('Which song plays first?', 'songs[0]', ''),
      ('How many songs are on the playlist?', 'len(songs)', ''),
      ('Is "Beat" on the playlist?', '"Beat" in songs', '`in` tests the items.'),
      ('At which position is "Beat"?', 'songs.index("Beat")', ''),
      ('Which songs are between the first and the last?', 'songs[1:-1]', 'From position 1 up to the last, which is left out.')]),
    ('The class table', 'A teacher keeps each student\'s name and the marks of two tests as one row of a nested list.',
     'marks = [["Asha", 67, 88], ["Ravi", 91, 72], ["Neha", 85, 94]]',
     [('Whose row is the last one?', 'marks[-1][0]', 'The last row, then its item 0, the name.'),
      ('What did Ravi get in the first test?', 'marks[1][1]', 'Row 1, item 1.'),
      ('What is Asha\'s total?', 'marks[0][1] + marks[0][2]', 'Items 1 and 2 of row 0.'),
      ('How many students are in the table?', 'len(marks)', 'One row per student.'),
      ('What is Neha\'s better mark?', 'max(marks[2][1:])', 'The slice leaves out the name; `max()` of the two marks.')]),
]


def case_study():
    body, n = '', 0
    for i, (title, story, setup, parts) in enumerate(CASES, 1):
        rs = evals(setup, [e for _, e, _ in parts])
        body += f'## Case {i}: {title}\n\n{story}\n\n' + fence(setup) + '\n'
        for k, ((q, e, why), r) in enumerate(zip(parts, rs), 1):
            ok(r[0] == 'value', (q, r))
            body += (f'**{i}.{k}** {q} Write the expression and its value. *(M · 13.2–13.8)*\n\n**Answer.** `{e}` gives '
                     f'`{r[1]}`.' + (f' *Why:* {why}' if why else '') + '\n\n')
            n += 1
    ok(value('sorted([31, 33, 35, 34, 30, 29, 32])[3]') == ('value', '32'))
    return page('07-case-study.md', 'Case studies', 'One mark each part. Read the story, then answer each part.', body, n)


# ------------------------------------------------------------------ 8. predict the output (BM11, BM12, BM16)
PREDICT = [
    ('L = [8, 3, 5, 1]\nprint(L[1], L[-2], len(L))', (), 'E', '13.2', ''),
    ('L = [8, 3, 5, 1]\nprint(L[1:3], L[:2], L[2:])', (), 'E', '13.2', 'Each slice leaves out its stop.'),
    ('L = [8, 3, 5, 1]\nprint(L[::-1])\nprint(L)', (), 'E', '13.2', 'A slice is a new list: `L` is unchanged.'),
    ('L = [8, 3, 5, 1]\nprint(L[4])', (), 'E', '13.2', 'Four items: positions 0 to 3.'),
    ('L = [8, 3, 5, 1]\nprint(L[4:], L[-9:2])', (), 'M', '13.2', 'Slices never give an error.'),
    ('L = [10, 20, 30]\nL[1] = L[0] + L[2]\nprint(L)', (), 'E', '13.3', ''),
    ('L = [10, 20, 30, 40]\ndel L[1]\nprint(L, L[1])', (), 'E', '13.3', 'After the delete, 30 moves to position 1.'),
    ('L = [10, 20, 30, 40, 50]\ndel L[::2]\nprint(L)', (), 'M', '13.3', 'Positions 0, 2, 4 are removed.'),
    ('a = [1, 2]\nb = a\nb[0] = 7\nprint(a, b)', (), 'E', '13.4', 'One list, two names.'),
    ('a = [1, 2]\nb = a.copy()\nb[0] = 7\nprint(a, b)', (), 'E', '13.4', '`copy()` makes a new list.'),
    ('a = [1, 2]\nb = a\na = [5]\nprint(a, b)', (), 'M', '13.4', '`a = [5]` moves the name `a`; `b` keeps the old list.'),
    ('a = [1]\nb = a\na += [2]\nprint(b)\na = a + [3]\nprint(b)', (), 'H', '13.4', '`+=` changes the one list; `a + [3]` makes a new one.'),
    ('a = [1, 2]\nb = a * 2\nc = [a] * 2\na[0] = 0\nprint(b)\nprint(c)', (), 'H', '13.4, 13.5',
     '`a * 2` copied the numbers; `[a] * 2` holds the list `a` itself twice.'),
    ('a = [1, 2, 3]\nprint(a == a[:], a is a[:])', (), 'M', '13.4', 'Same items, different lists.'),
    ('print([1, 2] + [3] * 2)', (), 'M', '13.5', '`*` is worked out before `+`.'),
    ('print(["a"] * 3 + ["b"])', (), 'E', '13.5', ''),
    ('print(2 in [1, [2, 3]], [2, 3] in [1, [2, 3]])', (), 'M', '13.5', '`in` looks at whole items.'),
    ('L = ["x"]\nL += "yz"\nprint(L)', (), 'M', '13.5', '`+=` adds each character of the string.'),
    ('L = [1, 2]\nprint(L + 3)', (), 'E', '13.5', 'Only a list can be joined to a list.'),
    ('for x in [3, 6, 9]:\n    print(x * 2, end=" ")', (), 'E', '13.6', ''),
    ('L = [4, 7, 1]\nfor i in range(len(L)):\n    L[i] = L[i] * 10\nprint(L)', (), 'E', '13.6', ''),
    ('L = [4, 7, 1]\nfor x in L:\n    x = x * 10\nprint(L)', (), 'M', '13.6', '`x` is a name for each item; the list does not change.'),
    ('L = ["a", "b", "c"]\ni = len(L) - 1\nwhile i >= 0:\n    print(L[i], end="")\n    i = i - 1', (), 'M', '13.6', 'From the last position down to 0.'),
    ('L = [2, 2, 3, 2]\nfor x in L:\n    if x == 2:\n        L.remove(x)\nprint(L)', (), 'H', '13.6',
     'Items are skipped as the list shrinks under the loop.'),
    ('L = [5, 1, 4]\nL.append(2)\nL.insert(1, 9)\nprint(L)', (), 'E', '13.7', ''),
    ('L = [5, 1, 4]\nprint(L.append(2))\nprint(L)', (), 'M', '13.7', '`append()` gives back `None`.'),
    ('L = [5, 1, 4, 1]\nL.remove(1)\nprint(L, L.count(1))', (), 'M', '13.7', 'Only the first 1 is removed.'),
    ('L = [5, 1, 4]\nx = L.pop(0)\ny = L.pop()\nprint(x, y, L)', (), 'M', '13.7', ''),
    ('L = [5, 1, 4]\nprint(sorted(L), L)\nL.sort(reverse=True)\nprint(L)', (), 'M', '13.7', ''),
    ('L1 = [2, 4, 6]\nprint(L1 == L1.reverse())\nprint(L1)', (), 'H', '13.7',
     '`reverse()` gives back `None`, and it has reversed `L1`.'),
    ('L = [3, 1, 2]\nM = L.sort()\nprint(M)', (), 'M', '13.7', ''),
    ('L = [3, 1, 2]\nprint(L.index(2), L.index(4))', (), 'M', '13.7', '`index()` of a value that is not there stops the program.'),
    ('L = ["pen", "Ink", "box"]\nL.sort()\nprint(L)', (), 'M', '13.7', 'Capitals come before small letters.'),
    ('L = [1, 2, 3]\nL.extend([4])\nL.append([5])\nprint(L, len(L))', (), 'M', '13.7', ''),
    ('L = [1, 2, 3]\nL.clear()\nprint(L, len(L))', (), 'E', '13.7', ''),
    ('print(max([4, 9, 2]) - min([4, 9, 2]), sum([]))', (), 'E', '13.7', ''),
    ('T = [[1, 2], [3, 4], [5, 6]]\nprint(T[2], T[0][1], T[-1][-1])', (), 'E', '13.8', ''),
    ('T = [[1, 2], [3, 4]]\nfor row in T:\n    print(sum(row))', (), 'E', '13.8', ''),
    ('T = [[1, 2], [3]]\nprint(len(T), len(T[0]), len(T[1]))', (), 'M', '13.8', ''),
    ('T = [[1, 2], [3]]\nprint(T[1][1])', (), 'M', '13.8', 'Row 1 has only position 0.'),
    ('s = "12 7 30"\nprint(s.split())\nprint(list(s))', (), 'M', '13.1, 13.9', '`list()` gives every character, the spaces too.'),
    ('parts = "2026-12-04".split("-")\nprint(parts[1], len(parts))', (), 'E', '13.9', ''),
    ('print("/".join(["10", "12", "2026"]))', (), 'E', '13.9', ''),
    ('print("".join(["a", "b"]) + "c")', (), 'E', '13.9', ''),
    ('print("-".join([1, 2]))', (), 'M', '13.9', '`join()` needs strings.'),
    ('L = []\nif L:\n    print("Has items")\nelse:\n    print("Empty")', (), 'M', '13.1', 'The empty list counts as `False`.'),
]


def predict():
    body, n = ('Write exactly what the screen shows. If the program stops with an error, write the lines printed before '
               'it and the last line of the message.\n\n'), 0
    for i, (src, typed, d, sec, why) in enumerate(PREDICT, 1):
        out, msg = screen(src, typed)
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(src)}\n**Answer.**\n\n{fence(out, "text")}\n'
                 + (f'*Why:* {why}\n\n' if why else '\n'))
        n += 1
    ok(screen(PREDICT[12][0])[0] == '[1, 2, 1, 2]\n[[0, 2], [0, 2]]')
    ok(screen(PREDICT[29][0])[0] == 'False\n[6, 4, 2]')
    ok(screen(PREDICT[23][0])[0] == '[3, 2]')
    return page('08-predict-the-output.md', 'Predict the output or the error', 'One or two marks each.', body, n)


# ------------------------------------------------------------------ 9. find the error
ERRORS = [
    ('days = ["Mon", "Tue", "Wed"]\nprint(days[3])', 'days = ["Mon", "Tue", "Wed"]\nprint(days[2])',
     'Three items: the last position is 2 (or −1).', 'E', '13.2'),
    ('days = ["Mon", "Tue", "Wed"]\nprint(days[1.0])', 'days = ["Mon", "Tue", "Wed"]\nprint(days[1])',
     'A position must be a whole number.', 'E', '13.2'),
    ('days = ["Mon", "Tue", "Wed"]\ni = input("Position: ")\nprint(days[i])', 'days = ["Mon", "Tue", "Wed"]\ni = int(input("Position: "))\nprint(days[i])',
     '`input()` gives a string; a position must be an `int`.', 'M', '13.2'),
    ('L = [1, 2, 3]\nL[3] = 4\nprint(L)', 'L = [1, 2, 3]\nL.append(4)\nprint(L)',
     'A position that does not exist cannot be given a value: add the item with `append()`.', 'E', '13.3'),
    ('L = [1, 2]\nL = L + 3\nprint(L)', 'L = [1, 2]\nL = L + [3]\nprint(L)', 'Only a list can be joined to a list.', 'E', '13.5'),
    ('L = [1, 2]\nL += 3\nprint(L)', 'L = [1, 2]\nL += [3]\nprint(L)', '`+=` needs something it can go through item by item.', 'M', '13.5'),
    ('L = [1, 2]\nprint(L * [2])', 'L = [1, 2]\nprint(L * 2)', '`*` repeats a list a whole number of times.', 'E', '13.5'),
    ('L = [1, 2]\nL.append(3, 4)\nprint(L)', 'L = [1, 2]\nL.extend([3, 4])\nprint(L)', '`append()` takes one argument; `extend()` adds several items.', 'M', '13.7'),
    ('L = [5, 8]\nL.remove(3)\nprint(L)', 'L = [5, 8]\nif 3 in L:\n    L.remove(3)\nprint(L)', '`remove()` of a value that is not there is a `ValueError`: test with `in` first.', 'M', '13.7'),
    ('L = []\nprint(L.pop())', 'L = []\nif L:\n    print(L.pop())\nelse:\n    print("Empty")', 'An empty list has nothing to pop.', 'M', '13.7'),
    ('L = [5, 8]\nprint(L.index(6))', 'L = [5, 8]\nif 6 in L:\n    print(L.index(6))\nelse:\n    print("Not found")', '`index()` of a value that is not there is a `ValueError`.', 'M', '13.7'),
    ('L = [3, 1, 2]\nL = L.sort()\nprint(L[0])', 'L = [3, 1, 2]\nL.sort()\nprint(L[0])', '`sort()` gives back `None`; `L` was tied to `None`.', 'M', '13.7'),
    ('L = [3, 1, 2]\nM = L.sort() + [9]\nprint(M)', 'L = [3, 1, 2]\nM = sorted(L) + [9]\nprint(M)', '`L.sort()` is `None`; `sorted()` gives a list.', 'H', '13.7'),
    ('L = [4, "a"]\nL.sort()\nprint(L)', 'L = [4, 1]\nL.sort()\nprint(L)', 'A number and a string cannot be compared, so they cannot be sorted.', 'M', '13.7'),
    ('print(sum(["4", "5"]))', 'print(sum([4, 5]))', '`sum()` adds numbers only.', 'E', '13.7'),
    ('print(max([]))', 'print(max([0]))', 'An empty list has no largest item.', 'E', '13.7'),
    ('T = [[1, 2], [3, 4]]\nprint(T[2][0])', 'T = [[1, 2], [3, 4]]\nprint(T[1][0])', 'Two rows: positions 0 and 1.', 'E', '13.8'),
    ('nums = "4 5 6".split()\nprint(sum(nums))', 'nums = []\nfor w in "4 5 6".split():\n    nums.append(int(w))\nprint(sum(nums))',
     'The pieces of `split()` are strings: turn each into an `int`.', 'M', '13.9'),
    ('print("-".join("2026", "12"))', 'print("-".join(["2026", "12"]))', '`join()` takes one list of strings, not two strings.', 'M', '13.9'),
    ('L = [1, 2]\ndel L\nprint(L)', 'L = [1, 2]\nL.clear()\nprint(L)', '`del L` removes the name; `clear()` empties the list and keeps it.', 'M', '13.3'),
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
    ('Read numbers typed on one line and print their total and their average.', 'E', '13.9',
     'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\n'
     'print("Total:", sum(nums), "Average:", sum(nums) / len(nums))\n', ('10 20 30 45',)),
    ('Read words typed on one line and print them sorted, one per line.', 'E', '13.7',
     'words = input("Words: ").split()\nwords.sort()\nfor w in words:\n    print(w)\n', ('pear apple mango',)),
    ('Read numbers typed on one line and print the list reversed, without `reverse()` or a slice.', 'M', '13.6',
     'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\nrev = []\n'
     'for i in range(len(nums) - 1, -1, -1):\n    rev.append(nums[i])\nprint(rev)\n', ('1 2 3 4',)),
    ('Read numbers typed on one line and print the numbers greater than their average.', 'M', '13.10',
     'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\navg = sum(nums) / len(nums)\n'
     'above = []\nfor n in nums:\n    if n > avg:\n        above.append(n)\nprint(above)\n', ('4 8 15 16 23 42',)),
    ('Read a sentence and print how many words start with a capital letter.', 'E', '13.9',
     's = input("Sentence: ")\nn = 0\nfor w in s.split():\n    if w[0].isupper():\n        n = n + 1\nprint(n)\n',
     ('We met Riya in Pune',)),
    ('Read items typed on one line and a position; print the item at that position, or a message if there is none '
     '(forward and backward positions both allowed).', 'M', '13.2',
     'items = input("Items: ").split()\np = int(input("Position: "))\nif -len(items) <= p < len(items):\n'
     '    print(items[p])\nelse:\n    print("No item at", p)\n', ('red blue green', '-1')),
    ('Read numbers typed on one line and make two lists: the numbers at even positions and those at odd positions.',
     'M', '13.6', 'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\n'
     'print("Even positions:", nums[::2])\nprint("Odd positions:", nums[1::2])\n', ('5 6 7 8 9',)),
    ('Read a list of marks typed on one line and replace every mark below 33 by 33, in the list itself.', 'M', '13.6',
     'line = input("Marks: ")\nmarks = []\nfor w in line.split():\n    marks.append(int(w))\nfor i in range(len(marks)):\n'
     '    if marks[i] < 33:\n        marks[i] = 33\nprint(marks)\n', ('45 20 88 31',)),
    ('Read words typed on one line and print the word that appears most often (the first such word if there is a tie).',
     'H', '13.10', 'words = input("Words: ").split()\nbest = words[0]\nfor w in words:\n    if words.count(w) > words.count(best):\n'
     '        best = w\nprint(best, words.count(best))\n', ('M L M S L M',)),
    ('Read numbers typed on one line and print the sum of each pair of neighbours: items 0 and 1, 1 and 2, and so on.',
     'M', '13.6', 'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\npairs = []\n'
     'for i in range(len(nums) - 1):\n    pairs.append(nums[i] + nums[i + 1])\nprint(pairs)\n', ('1 4 2 8',)),
    ('Keep a table of three rows of three numbers (a nested list) and print the total of each column.', 'H', '13.8',
     'T = [[1, 2, 3],\n     [4, 5, 6],\n     [7, 8, 9]]\nfor j in range(3):\n    total = 0\n    for row in T:\n'
     '        total = total + row[j]\n    print("Column", j, total)\n', ()),
    ('Read a sentence and print its words joined by hyphens, all in small letters.', 'E', '13.9',
     's = input("Sentence: ")\nprint("-".join(s.lower().split()))\n', ('New Arrivals This Week',)),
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
    t = (f'# Chapter 13: Lists: questions\n\n*Chapter 13 · Questions (online). {sum(counts)} questions with answers, '
         'by type. None repeats a question printed in the book; the printed ones, with their flowcharts, are on '
         '[the page of the program flowcharts](../practice-flowcharts-of-the-programs.md). Every value, output and error message was made by '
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
