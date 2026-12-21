"""Chapter 15 questions by type, online (5 Dec 2026; online plan ch15-online-plan-v4-1.md, O20; benchmark BM1, BM2,
BM5, BM12). About 250 questions on 10 pages in book/unit-2/015-ch15-dictionaries/questions/.
Every value, every output and every error message is made here by running Python (a fresh interpreter, ch15_common):
an option, a blank or a true/false claim that names a value is checked against what Python gives. None repeats a printed
question of Chapter 15 v4 (rule 6.37): the dictionaries are new ones (the apps on a phone and their sizes, airport codes,
quiz scores, data used each day, a library's books), not the book's prices, stock, staff, marks or kit.
Run from the repository root:  python tools/ch15_typed_questions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch15_common import D, PYV, checks, evals, last_line, ok, run_file  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
TOTAL = [0]


def page(name, title, intro, body, n):
    head = (f'# Chapter 15: Dictionaries: {title} ({n})\n\n*Chapter 15 · Questions (online). {intro} The difficulty '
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


A = 'apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}'
C = 'codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}'
R = 'R = {1: ("Ira", 72), 2: ("Dev", 88), 3: ("Sana", 65)}'

# ------------------------------------------------------------------ 1. multiple choice
# (question words, expression or None, setup, options, the right option if not decided by Python, why, d, section)
MCQ = [
    ('Which of these makes an empty dictionary?', None, '', ['`[]`', '`()`', '`{}`', '`""`'], 2,
     '`{}` is the empty dictionary; `[]` is an empty list, `()` an empty tuple, `""` an empty string.', 'E', '15.2'),
    ('`type({})` is:', 'type({})', '', ["`<class 'set'>`", "`<class 'dict'>`", "`<class 'list'>`", "`<class 'tuple'>`"],
     None, 'Empty curly brackets make a dictionary.', 'E', '15.2'),
    ('`len({"x": 1, "y": 2, "x": 3})` is:', 'len({"x": 1, "y": 2, "x": 3})', '', ['`1`', '`2`', '`3`', '`Error`'], None,
     'The key `"x"` is written twice; a dictionary keeps each key once.', 'E', '15.2'),
    ('`dict([("a", 1), ("b", 2)])` gives:', 'dict([("a", 1), ("b", 2)])', '',
     ["`[('a', 1), ('b', 2)]`", "`{'a': 1, 'b': 2}`", "`{'a': 'b'}`", '`Error`'], None,
     'Each tuple of the list becomes one pair.', 'E', '15.2'),
    ('`dict(p=1, q=2)` gives:', 'dict(p=1, q=2)', '', ['`{p: 1, q: 2}`', "`{'p': 1, 'q': 2}`", "`[('p', 1), ('q', 2)]`",
                                                       '`Error`'], None,
     'The names written with `=` become string keys.', 'E', '15.2'),
    ('`dict.fromkeys("ab", 0)` gives:', 'dict.fromkeys("ab", 0)', '',
     ["`{'ab': 0}`", "`{'a': 0, 'b': 0}`", "`{'a': 'b'}`", '`Error`'], None,
     'A string gives one key per character, each with the value 0.', 'M', '15.2'),
    ('`dict.fromkeys([1, 2])` gives:', 'dict.fromkeys([1, 2])', '', ['`{1: 0, 2: 0}`', '`{1: None, 2: None}`', '`{1: 2}`',
                                                                     '`Error`'], None,
     'With no value given, every key gets `None`.', 'E', '15.2'),
    ('Which of these can be a key?', None, '', ['`[1, 2]`', '`{1: 2}`', '`(1, 2)`', '`[]`'], 2,
     'Keys must be immutable: a tuple of numbers is; lists and dictionaries are not.', 'E', '15.2'),
    ('`{(1, 2): "a"}[(1, 2)]` gives:', '{(1, 2): "a"}[(1, 2)]', '', ["`'a'`", '`(1, 2)`', '`KeyError`', '`TypeError`'], None,
     'The tuple `(1, 2)` is the key.', 'M', '15.2'),
    (f'For `{A}`, `apps["Music"]` is:', 'apps["Music"]', A, ['`120`', "`'Music'`", '`2`', '`KeyError`'], None,
     'The key leads straight to its value.', 'E', '15.3'),
    (f'For `{A}`, `apps["music"]` stops with:', 'apps["music"]', A, ['`KeyError`', '`NameError`', '`120`', '`None`'], None,
     '`"music"` and `"Music"` are different strings.', 'E', '15.3'),
    (f'For `{A}`, `apps.get("Clock")` gives:', 'apps.get("Clock")', A, ['`None`', '`0`', '`KeyError`', '`False`'], None,
     '`get()` gives `None` for a missing key, without an error.', 'E', '15.3'),
    (f'For `{A}`, `apps.get("Clock", 0)` gives:', 'apps.get("Clock", 0)', A, ['`None`', '`0`', '`KeyError`', "`'Clock'`"],
     None, 'The second argument is the default for a missing key.', 'E', '15.3'),
    (f'For `{A}`, `"Maps" in apps` gives:', '"Maps" in apps', A, ['`True`', '`False`', '`85`', '`0`'], None,
     '`in` tests the keys, and `"Maps"` is a key.', 'E', '15.3'),
    (f'For `{A}`, `85 in apps` gives:', '85 in apps', A, ['`True`', '`False`', "`'Maps'`", '`Error`'], None,
     '`in` tests only the keys; 85 is a value.', 'M', '15.3'),
    (f'For `{A}`, `85 in apps.values()` gives:', '85 in apps.values()', A, ['`True`', '`False`', "`'Maps'`", '`Error`'], None,
     '`values()` gives the values, so `in` now looks at them.', 'M', '15.5'),
    (f'For `{A}`, after `apps["Clock"] = 5`, `len(apps)` is:', 'len(apps)', A + '\napps["Clock"] = 5',
     ['`4`', '`5`', '`6`', '`9`'], None, 'A new key adds a fifth pair.', 'E', '15.4'),
    (f'For `{A}`, after `apps["Maps"] = 90`, `list(apps)[0]` is:', 'list(apps)[0]', A + '\napps["Maps"] = 90',
     ["`'Maps'`", "`'Notes'`", "`'Camera'`", '`90`'], None,
     'Changing the value of a key keeps the pair in its place.', 'M', '15.4'),
    (f'For `{A}`, `apps.pop("Notes")` gives:', 'apps.pop("Notes")', A, ['`15`', "`'Notes'`", "`('Notes', 15)`", '`None`'],
     None, '`pop()` gives back the value of the pair it removes.', 'E', '15.4'),
    (f'For `{A}`, `apps.pop("Clock", -1)` gives:', 'apps.pop("Clock", -1)', A, ['`-1`', '`None`', '`KeyError`', '`0`'],
     None, 'With a default, a missing key gives the default.', 'M', '15.4'),
    (f'For `{A}`, `apps.popitem()` gives:', 'apps.popitem()', A, ["`('Notes', 15)`", "`('Maps', 85)`", '`15`', "`'Notes'`"],
     None, 'It removes the pair added last and gives it back as a tuple.', 'M', '15.4'),
    ('`dict.fromkeys(["S", "M"])` gives:', 'dict.fromkeys(["S", "M"])', '',
     ["`{'S': None, 'M': None}`", "`{'S': 0, 'M': 0}`", "`['S', 'M']`", '`TypeError`'], None,
     'Without a value, every key gets `None`.', 'M', '15.2'),
    (f'For `{A}`, what does `apps.clear()` give back?', 'apps.clear()', A, ['`None`', '`{}`', '`0`', '`4`'], None,
     '`clear()` empties the dictionary in place and gives back `None`.', 'M', '15.4'),
    (f'For `{A}`, after `apps.update({{"Maps": 0, "Pay": 30}})`, `len(apps)` is:', 'len(apps)',
     A + '\napps.update({"Maps": 0, "Pay": 30})', ['`4`', '`5`', '`6`', '`2`'], None,
     '`"Maps"` gets a new value; `"Pay"` is a new key.', 'M', '15.4'),
    (f'For `{A}`, `apps.setdefault("Maps", 1)` gives:', 'apps.setdefault("Maps", 1)', A, ['`85`', '`1`', '`None`', '`86`'],
     None, 'The key is there: its value comes back, and nothing changes.', 'M', '15.4'),
    (f'For `{A}`, `apps.setdefault("Pay", 30)` gives:', 'apps.setdefault("Pay", 30)', A, ['`30`', '`None`', '`KeyError`',
                                                                                         '`0`'], None,
     'The key is missing: the pair is added, and 30 comes back.', 'M', '15.4'),
    (f'For `{A}`, `list(apps.keys())[1]` is:', 'list(apps.keys())[1]', A, ["`'Camera'`", "`'Maps'`", '`40`', '`Error`'], None,
     'The keys in the order they were added; position 1 is the second.', 'E', '15.5'),
    (f'For `{A}`, `type(apps.values())` is:', 'type(apps.values())', A,
     ["`<class 'list'>`", "`<class 'dict_values'>`", "`<class 'tuple'>`", "`<class 'dict'>`"], None,
     '`values()` gives a view, not a list.', 'M', '15.5'),
    (f'For `{A}`, `list(apps.items())[0]` is:', 'list(apps.items())[0]', A, ["`('Maps', 85)`", "`['Maps', 85]`", "`'Maps'`",
                                                                           '`85`'], None,
     'Each pair is a tuple.', 'E', '15.5'),
    (f'For `{A}`, `max(apps)` is:', 'max(apps)', A, ["`'Notes'`", "`'Music'`", '`120`', '`Error`'], None,
     '`max()` compares the keys: "Notes" comes last in alphabetical order.', 'M', '15.6'),
    (f'For `{A}`, `min(apps.values())` is:', 'min(apps.values())', A, ['`15`', "`'Camera'`", "`'Notes'`", '`40`'], None,
     'The smallest value.', 'E', '15.6'),
    (f'For `{A}`, `sorted(apps)` is:', 'sorted(apps)', A,
     ["`['Camera', 'Maps', 'Music', 'Notes']`", "`[15, 40, 85, 120]`", "`{'Camera': 40, 'Maps': 85, 'Music': 120, 'Notes': 15}`",
      "`('Camera', 'Maps', 'Music', 'Notes')`"], None, '`sorted()` gives a list of the keys.', 'M', '15.6'),
    (f'For `{A}`, `sum(apps.values())` is:', 'sum(apps.values())', A, ['`260`', '`4`', '`Error`', '`120`'], None,
     '85 + 40 + 120 + 15.', 'E', '15.6'),
    ('`sum({2: "x", 5: "y"})` is:', 'sum({2: "x", 5: "y"})', '', ['`7`', "`'xy'`", '`TypeError`', '`2`'], None,
     '`sum()` goes through the keys, as a loop does: 2 + 5.', 'H', '15.6'),
    (f'For `{A}`, after `b = apps` and `b["Maps"] = 0`, `apps["Maps"]` is:', 'apps["Maps"]', A + '\nb = apps\nb["Maps"] = 0',
     ['`0`', '`85`', '`None`', '`KeyError`'], None, '`b` is a second name for the same dictionary.', 'M', '15.7'),
    (f'For `{A}`, after `c = apps.copy()` and `c["Maps"] = 0`, `apps["Maps"]` is:', 'apps["Maps"]',
     A + '\nc = apps.copy()\nc["Maps"] = 0', ['`0`', '`85`', '`None`', '`KeyError`'], None,
     '`copy()` made a new dictionary; only the copy changed.', 'M', '15.7'),
    ('Which empties a dictionary `d` and keeps the name?', None, '', ['`del d`', '`d.clear()`', '`d.pop()`', '`d.popitem()`'], 1,
     '`del d` removes the name; `pop()` needs a key; `popitem()` removes one pair.', 'E', '15.4'),
    ('`{1: "a"} == {1.0: "a"}` gives:', '{1: "a"} == {1.0: "a"}', '', ['`True`', '`False`', '`TypeError`', '`None`'], None,
     '1 and 1.0 are equal, so the two dictionaries hold the same pair.', 'H', '15.10'),
    ('`{"a": 1, "b": 2} == {"b": 2, "a": 1}` gives:', '{"a": 1, "b": 2} == {"b": 2, "a": 1}', '',
     ['`True`', '`False`', '`TypeError`', '`None`'], None, '`==` compares the pairs, not their order.', 'M', '15.10'),
    ('`{"a": 1} > {"a": 0}` gives:', '{"a": 1} > {"a": 0}', '', ['`True`', '`False`', '`TypeError`', '`KeyError`'], None,
     'Dictionaries cannot be put in order.', 'H', '15.10'),
    (f'For `{A}`, `del apps["Clock"]` stops with:', None, A, ['`TypeError`', '`KeyError`', '`NameError`', '`ValueError`'], 1,
     '`"Clock"` is not a key.', 'E', '15.4'),
    (f'For `{A}`, `apps[0]` stops with:', 'apps[0]', A, ['`IndexError`', '`KeyError`', '`TypeError`', '`85`'], None,
     'A dictionary has no positions: 0 is looked for as a key.', 'M', '15.3'),
    ('`{["a"]: 1}` stops with:', '{["a"]: 1}', '', ['`TypeError`', '`KeyError`', '`SyntaxError`', '`ValueError`'], None,
     'A list cannot be a key: unhashable.', 'M', '15.2'),
    ('Which of these is a dictionary method?', None, '', ['`append()`', '`items()`', '`sort()`', '`index()`'], 1,
     'The others are list methods.', 'E', '15.5'),
    ('`len(dict())` is:', 'len(dict())', '', ['`0`', '`1`', '`None`', '`Error`'], None, '`dict()` is the empty dictionary.',
     'E', '15.2'),
    (f'For `{R}`, `R[2][1]` is:', 'R[2][1]', R, ['`88`', "`'Dev'`", '`72`', '`KeyError`'], None,
     'Key 2 gives Dev\'s record; position 1 of it is the marks.', 'M', '15.8'),
    (f'For `{R}`, `R[0]` stops with:', 'R[0]', R, ['`IndexError`', '`KeyError`', '`TypeError`', "`('Ira', 72)`"], None,
     'The keys are 1, 2 and 3: there is no key 0.', 'M', '15.8'),
    (f'For `{C}`, `codes.get("CCU", "unknown")` gives:', 'codes.get("CCU", "unknown")', C,
     ["`'unknown'`", '`None`', '`KeyError`', "`'CCU'`"], None, 'The default is given for a missing key.', 'E', '15.3'),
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
    ok(screen(A + '\ndel apps["Clock"]')[1] == "KeyError: 'Clock'")
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ------------------------------------------------------------------ 2. fill in the blanks
# (sentence with ______, answer, expression whose value is the answer or None, setup, d, section)
FILL = [
    ('`{"a": 1}` has ______ item.', '1', 'len({"a": 1})', '', 'E', '15.1'),
    ('The keys of a dictionary must be unique and ______.', 'immutable', None, '', 'E', '15.2'),
    (f'For `{A}`, `apps["Camera"]` gives ______.', '40', 'apps["Camera"]', A, 'E', '15.3'),
    (f'For `{A}`, `apps.get("Clock", "none")` gives ______.', "'none'", 'apps.get("Clock", "none")', A, 'E', '15.3'),
    ('Reading a missing key with `d[k]` stops the program with a ______.', '`KeyError`', None, '', 'E', '15.3'),
    ('`list({"p": 1, "q": 2}.values())` gives ______.', '[1, 2]', 'list({"p": 1, "q": 2}.values())', '', 'E', '15.5'),
    ('`dict.fromkeys(("x", "y"), 5)` gives ______.', "{'x': 5, 'y': 5}", 'dict.fromkeys(("x", "y"), 5)', '', 'E', '15.2'),
    ('`{"a": 1, "a": 2}["a"]` gives ______.', '2', '{"a": 1, "a": 2}["a"]', '', 'M', '15.2'),
    ('The method that removes the pair added last is ______.', '`popitem()`', None, '', 'E', '15.4'),
    ('The method that gives the value of a key, or adds the key with a given value when it is missing, is ______.',
     '`setdefault()`', None, '', 'M', '15.4'),
    (f'For `{A}`, `apps.pop("Maps")` gives ______.', '85', 'apps.pop("Maps")', A, 'E', '15.4'),
    (f'For `{A}`, `type(apps.items())` is ______.', "<class 'dict_items'>", 'type(apps.items())', A, 'M', '15.5'),
    ('`min({"b": 1, "a": 2})` gives ______.', "'a'", 'min({"b": 1, "a": 2})', '', 'E', '15.6'),
    (f'For `{A}`, `len(apps.keys())` gives ______.', '4', 'len(apps.keys())', A, 'E', '15.5'),
    ('A dictionary is ______ (mutable or immutable).', 'mutable', None, '', 'E', '15.4'),
    ('`bool({})` gives ______.', 'False', 'bool({})', '', 'E', '15.2'),
    ('`bool({})` gives ______.', 'False', 'bool({})', '', 'M', '15.2'),
    ('`max({3: "x", 10: "y"})` gives ______.', '10', 'max({3: "x", 10: "y"})', '', 'M', '15.6'),
    ('`"y" in {"x": "y"}` gives ______.', 'False', '"y" in {"x": "y"}', '', 'M', '15.3'),
    ('`list({"x": "y"}.values())` gives ______.', "['y']", 'list({"x": "y"}.values())', '', 'E', '15.5'),
    ('After `d = {"a": 1}` and `d.update(a=5)`, `d["a"]` is ______.', '5', 'd["a"]', 'd = {"a": 1}\nd.update(a=5)', 'M',
     '15.4'),
    ('`dict([("k", 1), ("k", 2)])` gives ______.', "{'k': 2}", 'dict([("k", 1), ("k", 2)])', '', 'M', '15.2'),
    ('`len({"a": 1, "A": 1})` gives ______.', '2', 'len({"a": 1, "A": 1})', '', 'M', '15.2'),
    ('The function that gives a list of the keys in ascending order is ______.', '`sorted()`', None, '', 'E', '15.6'),
    ('`del d` removes the ______ `d` itself, not only its pairs.', 'name', None, '', 'E', '15.4'),
    ('A copy made with `copy()` is called a ______ copy: a list kept as a value is shared.', 'shallow', None, '', 'M', '15.7'),
    ('`len({"a": [1, 2, 3]})` gives ______.', '1', 'len({"a": [1, 2, 3]})', '', 'M', '15.8'),
    ('`{"a": [1, 2, 3]}["a"][-1]` gives ______.', '3', '{"a": [1, 2, 3]}["a"][-1]', '', 'M', '15.8'),
    (f'For `{C}`, `codes["BOM"]` gives ______.', "'Mumbai'", 'codes["BOM"]', C, 'E', '15.3'),
    (f'For `{C}`, `list(codes)[-1]` gives ______.', "'MAA'", 'list(codes)[-1]', C, 'M', '15.5'),
]


def fill_in():
    body, n = '', 0
    for i, (sent, ans, expr, setup, d, sec) in enumerate(FILL, 1):
        if expr is not None:
            r = value(expr, setup)
            ok(r == ('value', ans), (sent, r, ans))
        a = ans if ans.startswith('`') or not expr else f'`{ans}`'
        body += f'**Q{i}.** {sent}{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, n)


# ------------------------------------------------------------------ 3. true or false
# (statement, True/False, expression that must give the stated truth or None, setup, why, d, section)
TF = [
    ('A dictionary can hold the same key twice.', False, 'len({"k": 1, "k": 2}) == 2', '',
     'A repeated key keeps only its last value.', 'E', '15.2'),
    ('The same value may appear under two keys.', True, 'len({"a": 1, "b": 1}) == 2', '',
     'Only keys must be unique.', 'E', '15.2'),
    ('A tuple of numbers can be a key.', True, '{(1, 2): 0}[(1, 2)] == 0', '', 'A tuple of numbers cannot change.', 'E', '15.2'),
    (f'For `{A}`, `85 in apps` is `True`.', False, '85 in apps', A, '`in` tests the keys; 85 is a value.', 'M', '15.3'),
    ('`get()` adds a missing key to the dictionary.', False, '(apps.get("Clock"), "Clock" in apps)[1]', A,
     '`get()` only reads.', 'M', '15.3'),
    ('`setdefault()` adds a missing key to the dictionary.', True, '(apps.setdefault("Clock", 1), "Clock" in apps)[1]', A,
     'It adds the pair with the value given.', 'M', '15.4'),
    ('`update()` gives back the changed dictionary.', False, 'apps.update({}) == apps', A,
     'It changes the dictionary in place and gives back `None`.', 'M', '15.4'),
    ('`pop(k)` gives back the value of the key it removes.', True, 'apps.pop("Maps") == 85', A, '', 'E', '15.4'),
    ('`popitem()` gives back the pair as a list.', False, 'type(apps.popitem()) == list', A,
     "It gives a tuple: `('Notes', 15)`.", 'E', '15.4'),
    ('After `d.clear()`, `len(d)` is 0.', True, '(d.clear(), len(d))[1] == 0', 'd = {"a": 1}',
     'The name `d` stays, tied to an empty dictionary.', 'E', '15.4'),
    (f'For `{A}`, `len(apps)` is 8, because it counts the keys and the values.', False, 'len(apps) == 8', A,
     '`len()` counts the pairs: 4.', 'E', '15.6'),
    (f'For `{A}`, `max(apps)` is `"Music"`, the largest app.', False, 'max(apps) == "Music"', A,
     '`max()` compares the keys: it gives `"Notes"`. `max(apps.values())` is 120.', 'M', '15.6'),
    ('`sorted()` of a dictionary gives a list.', True, 'type(sorted(apps)) == list', A, 'A list of the keys.', 'E', '15.6'),
    ('`d.keys()[0]` gives the first key.', False, None, '', 'A view has no positions: `TypeError`.', 'M', '15.5'),
    ('A view made by `keys()` shows keys added later.', True, '"Pay" in k', A + '\nk = apps.keys()\napps["Pay"] = 30',
     'A view is live.', 'M', '15.5'),
    ('`b = d` makes a copy of the dictionary `d`.', False, 'b is not apps', A + '\nb = apps',
     'It ties a second name to the same dictionary.', 'E', '15.7'),
    ('`d.copy()` makes a new dictionary.', True, 'apps.copy() is not apps', A, '', 'E', '15.7'),
    ('Two dictionaries with the same pairs, added in different orders, are equal.', True,
     '{"x": 1, "y": 2} == {"y": 2, "x": 1}', '', '`==` compares the pairs, not the order.', 'M', '15.10'),
    ('`d1 < d2` tells which of two dictionaries is smaller.', False, None, '', 'Dictionaries cannot be ordered: `TypeError`.',
     'H', '15.10'),
    ('An empty dictionary counts as `False` in a condition.', True, 'not {}', '', '', 'E', '15.2'),
    ('`{0: 0}` counts as `False` in a condition.', False, 'not {0: 0}', '', 'It has a pair; only `{}` is false.', 'H', '15.2'),
    ('`dict()` with nothing inside the brackets gives an empty dictionary.', True, 'dict() == {}', '', '', 'E', '15.2'),
    ('A list can be a value of a dictionary.', True, '{"a": [1]}["a"] == [1]', '', 'Only keys must be immutable.', 'E', '15.8'),
    (f'For `{A}`, `sum(apps.values())` is 260.', True, 'sum(apps.values()) == 260', A,
     '85 + 40 + 120 + 15.', 'M', '15.6'),
    ('`(1, 2)` and `(2, 1)` are two different keys.', True, 'len({(1, 2): "a", (2, 1): "b"}) == 2', '',
     'Tuples with the same items in another order are not equal.', 'M', '15.2'),
    ('`"1"` and `1` are two different keys.', True, 'len({"1": "a", 1: "b"}) == 2', '', 'A string is not equal to a number.',
     'M', '15.2'),
    ('A dictionary keeps its pairs in the order they were added.', True, 'list({"z": 1, "a": 2}) == ["z", "a"]', '',
     'Since Python 3.7.', 'M', '15.10'),
    ('Giving a key a new value moves its pair to the end.', False, 'list(d) == ["b", "a"]', 'd = {"a": 1, "b": 2}\nd["a"] = 5',
     'The pair keeps its place.', 'M', '15.4'),
    ('`del d[k]` gives back the value it removes.', False, None, '', '`del` is a statement; it gives back nothing.', 'M', '15.4'),
    ('`d.pop(k, 0)` gives 0 for a missing key instead of a `KeyError`.', True, '{}.pop("a", 0) == 0', '', '', 'M', '15.4'),
    ('The keys of one dictionary may be of different types.', True, 'len({1: "a", "b": 2, (3,): 4}) == 3', '',
     'Any immutable values can be keys.', 'M', '15.2'),
    ('`sorted()` works on the keys of any dictionary.', False, None, '',
     'Keys of mixed types, such as 1 and "b", cannot be compared: `TypeError`.', 'H', '15.6'),
    ('`list(d)` gives the pairs of `d`.', False, 'list({"a": 1}) == [("a", 1)]', '', 'It gives the keys.', 'M', '15.5'),
    ('`d.items()` gives each pair as a tuple.', True, 'list({"a": 1}.items())[0] == ("a", 1)', '', '', 'E', '15.5'),
    ('`len()` of an empty dictionary is 0.', True, 'len({}) == 0', '', '', 'E', '15.2'),
]


def true_false():
    body, n = '', 0
    for i, (st, truth, expr, setup, why, d, sec) in enumerate(TF, 1):
        if expr is not None:
            r = value(expr, setup)
            ok(r == ('value', str(truth)), (st, r))
        body += f'**Q{i}.** {st}{tag(d, sec)}\n\n**Answer.** {"True" if truth else "False"}.' + \
            (f' *Why:* {why}' if why else '') + '\n\n'
        n += 1
    ok(value('d.clear()', 'd = {"a": 1}') == ('value', 'None') and value('d', 'd = {"a": 1}\nd.clear()') == ('value', '{}'))
    ok(value('{"a": 1}.keys()[0]')[1] == "TypeError: 'dict_keys' object is not subscriptable")
    ok(value('{"a": 1} < {"b": 2}')[0] == 'error')
    ok(value('sorted({1: "a", "b": 2})')[1].startswith('TypeError'))
    ok(screen('d = {"a": 1}\nx = del d["a"]')[1].startswith('SyntaxError'))
    return page('03-true-false.md', 'True or false', 'One mark each. Give the reason too.', body, n)


# ------------------------------------------------------------------ 4. assertion and reason
AR_KEY = ('*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the '
          'correct explanation. (c) A is true, R is false. (d) A is false, R is true.*\n\n')
AR = [
    ('`{"a": 1, "a": 2}` has one item.', 'The keys of a dictionary are unique; a repeated key keeps its last value.', 'a', '',
     'E', '15.2'),
    ('`{[1]: "x"}` stops with a `TypeError`.', 'A list is mutable, and keys must be immutable.', 'a', '', 'E', '15.2'),
    (f'For `{A}`, `85 in apps` is `False`.', '`in` on a dictionary tests the keys.', 'a', '', 'M', '15.3'),
    (f'For `{A}`, `apps.get("Clock")` stops with a `KeyError`.', '`"Clock"` is not a key of `apps`.', 'd',
     '`get()` gives `None` for a missing key; R is true.', 'M', '15.3'),
    (f'For `{A}`, `apps[0]` gives 85.', 'A dictionary has no positions.', 'd', '`apps[0]` is a `KeyError`.', 'M', '15.3'),
    (f'For `{A}`, `max(apps)` is `"Notes"`.', '`max()` compares the keys of a dictionary.', 'a', '', 'M', '15.6'),
    (f'For `{A}`, `apps.update({{"Pay": 30}})` gives back `None`.', '`update()` changes the dictionary in place.', 'a', '',
     'M', '15.4'),
    ('`d.get("z", 0)` gives 0 when `"z"` is not a key.', 'The second argument of `get()` is given back for a missing key.',
     'a', '', 'E', '15.3'),
    ('`d.popitem()` gives back a tuple.', '`popitem()` removes the pair added last.', 'b',
     'Both are true, but the tuple comes from giving back the whole pair, key and value, not from which pair is chosen.',
     'H', '15.4'),
    ('`b = d` makes a copy of `d`.', '`=` ties a second name to the same dictionary.', 'd', '', 'E', '15.7'),
    ('`d.copy()` is a shallow copy.', 'A list kept as a value is shared by the copy and the original.', 'a', '', 'H', '15.7'),
    ('Dictionaries are mutable.', 'The keys of a dictionary must be immutable.', 'b',
     'Both are true; a dictionary is mutable because pairs can be added, changed and removed.', 'M', '15.4'),
    ('`{"x": 1, "y": 2} == {"y": 2, "x": 1}` is `True`.', '`==` compares the pairs of two dictionaries, not their order.',
     'a', '', 'M', '15.10'),
    (f'For `{C}`, `list(codes)` gives `[\'DEL\', \'BOM\', \'MAA\']`.',
     'Going through a dictionary gives its keys in the order they were added.', 'a', '', 'M', '15.5'),
    ('`sum({1: 5, 2: 5})` is 3.', 'Going through a dictionary gives its keys.', 'a', '', 'H', '15.6'),
    ('Deleting keys inside `for k in d:` stops the program.', 'The dictionary changes size during the loop.', 'a', '',
     'M', '15.5'),
    ('`len({"a": (1, 2, 3)})` is 3.', 'A tuple kept as a value counts as one value.', 'd', '`len()` counts the pairs: 1.',
     'M', '15.8'),
    ('A roll number is a better key than a name.', 'Two students may have the same name.', 'a', '', 'E', '15.8'),
    ('`{(1, 2): "x"}` is a valid dictionary.', 'A tuple of numbers is immutable.', 'a',
     'An immutable value can be a key.', 'M', '15.2'),
    ('`d.keys()[0]` stops with a `TypeError`.', 'A view has no positions.', 'a', '', 'M', '15.5'),
]


def ar_check():
    for e, want in [('len({"a": 1, "a": 2})', '1'), ('85 in apps', 'False'), ('apps.get("Clock")', 'None'),
                    ('max(apps)', "'Notes'"), ('apps.update({"Pay": 30})', 'None'), ('type(apps.popitem())', "<class 'tuple'>"),
                    ('{"x": 1, "y": 2} == {"y": 2, "x": 1}', 'True'), ('sorted({"b": 1, "a": 2})', "['a', 'b']"),
                    ('sum({1: 5, 2: 5})', '3'), ('len({"a": (1, 2, 3)})', '1'), ('{1: "a", 1.0: "b"}', "{1: 'b'}"),
                    ('b is apps', 'True')]:
        ok(value(e, A + '\nb = apps') == ('value', want), e)
    for e, name in [('{[1]: "x"}', 'TypeError'), ('apps[0]', 'KeyError'), ('apps.keys()[0]', 'TypeError')]:
        ok(value(e, A)[1].startswith(name), e)
    ok(screen('d = {"a": 1, "b": 2}\nfor k in d:\n    del d[k]')[1] == 'RuntimeError: dictionary changed size during iteration')
    ok(value('s["Cap"]', 'd = {"Cap": ["S"]}\ns = d.copy()\nd["Cap"].append("M")') == ('value', "['S', 'M']"))


def assertion_reason():
    ar_check()
    body, n = AR_KEY, 0
    for i, (a, r, k, why, d, sec) in enumerate(AR, 1):
        body += f'**Q{i}.** **A:** {a} **R:** {r}{tag(d, sec)}\n\n**Answer.** ({k}).' + (f' *Why:* {why}' if why else '') + '\n\n'
        n += 1
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, n)


# ------------------------------------------------------------------ 5. short answer
SHORT = [
    ('Write two ways to make an empty dictionary, and one way to test whether a dictionary `d` is empty.',
     '`d = {}` or `d = dict()`. To test: `if not d:` (an empty dictionary is false), or `len(d) == 0`, or `d == {}`.',
     'E', '15.2'),
    ('Why can a tuple be a key of a dictionary, but a list cannot?',
     'A dictionary works out where to keep a pair from its key, so a key must never change. A tuple (of strings or '
     'numbers) cannot change; a list can, so `{["a"]: 1}` stops with `TypeError: unhashable type: \'list\'`.', 'E', '15.2'),
    (f'For `{A}`, what do `apps["Clock"]` and `apps.get("Clock")` give, and why do they differ?',
     '`apps["Clock"]` stops with `KeyError: \'Clock\'`; `apps.get("Clock")` gives `None`. Square brackets require the key '
     'to be there; `get()` is made for keys that may be missing.', 'E', '15.3'),
    (f'For `{A}`, what does each statement do: `apps["Pay"] = 30` and `apps["Maps"] = 30`?',
     '`"Pay"` is a new key, so the first adds the pair `"Pay": 30` at the end. `"Maps"` is already a key, so the second '
     'changes its value from 85 to 30, in its place.', 'E', '15.4'),
    (f'For `{C}`, what do `list(codes.keys())`, `list(codes.values())` and `list(codes.items())[0]` give?',
     "`['DEL', 'BOM', 'MAA']`, `['Delhi', 'Mumbai', 'Chennai']` and `('DEL', 'Delhi')`.", 'E', '15.5'),
    ('What is the difference between `d.pop(k)` and `d.pop(k, x)`?',
     'Both remove the pair of `k` and give back its value. For a missing `k`, `pop(k)` stops with a `KeyError`, while '
     '`pop(k, x)` gives back `x` and changes nothing.', 'M', '15.4'),
    ('When would you use `d.update(e)` instead of `d[k] = v`?',
     'When several pairs are to be added or changed at once: `update()` puts every pair of the dictionary `e` into `d`. '
     '`d[k] = v` does it for one key.', 'E', '15.4'),
    (f'For `{A}`, why does `max(apps)` not give the largest app? How do you get the size of the largest app?',
     '`max()` compares the keys, the names, and gives `\'Notes\'`, the last in alphabetical order. '
     '`max(apps.values())` gives the largest size, 120.', 'M', '15.6'),
    (f'Write the lines that find the **name** of the largest app in `apps`.',
     '`big = list(apps)[0]`, then `for a in apps:` and `if apps[a] > apps[big]: big = a`. For `apps`, `big` is '
     '`\'Music\'`.', 'M', '15.6'),
    ('What is a view? Give two of its properties.',
     'What `keys()`, `values()` and `items()` give: a live look at the dictionary, not a copy. (1) It shows changes made '
     'to the dictionary later. (2) It has no positions: `d.keys()[0]` is a `TypeError`; `list()` makes a list of it.',
     'M', '15.5'),
    ('Write the lines that remove every pair with the value 0 from `stock = {"S": 0, "M": 4, "L": 0}`.',
     '`for k in list(stock):`, then `if stock[k] == 0: del stock[k]`. The loop goes through a list of the keys made '
     "first, so deleting from `stock` is safe. `stock` becomes `{'M': 4}`.", 'M', '15.5'),
    ('What is the difference between `b = apps` and `c = apps.copy()`?',
     '`b = apps` ties a second name to the same dictionary: a change through `b` shows in `apps`. `c = apps.copy()` makes '
     'a new dictionary with the same pairs: a change to `c` does not change `apps`.', 'E', '15.7'),
    ('What does `setdefault()` do? Give an example.',
     'It gives the value of a key that is there and changes nothing; for a missing key it adds the pair and gives back '
     'the value given. `d = {"a": 1}`: `d.setdefault("a", 5)` gives 1; `d.setdefault("b", 5)` gives 5 and `d` becomes '
     "`{'a': 1, 'b': 5}`.", 'M', '15.4'),
    ('What does `fromkeys()` do? Make a dictionary of the sizes S, M and L, each with 0 pieces.',
     "It makes a new dictionary with the given keys, all with one value (`None` if none is given). "
     "`dict.fromkeys(\"SML\", 0)` or `dict.fromkeys((\"S\", \"M\", \"L\"), 0)` gives `{'S': 0, 'M': 0, 'L': 0}`.", 'E',
     '15.2'),
    ('Write `d` after each line: `d = {}`, `d["x"] = 1`, `d["y"] = 2`, `d["x"] = d["x"] + 5`.',
     "`{}`, `{'x': 1}`, `{'x': 1, 'y': 2}`, `{'x': 6, 'y': 2}`.", 'E', '15.4'),
    ('Give two differences between `d.pop(k)` and `d.get(k)`.',
     '(1) `pop()` removes the pair and gives its value; `get()` only reads the value. (2) For a missing key, `pop(k)` '
     'stops with a `KeyError`; `get(k)` gives `None`.', 'E', '15.4'),
    ('Why do books call a dictionary "unordered", when Python keeps the pairs in the order they were added?',
     'A dictionary has no positions: no first or second item can be read by number, and it is not a sequence. Since '
     'Python 3.7 it does keep the order of adding, which loops and `print()` show; `==` ignores it.', 'M', '15.10'),
    ('Show how to keep a record (name, marks) for each roll number, and how to read the marks of roll number 2.',
     f'`{R}`; `R[2][1]` gives 88: the key 2 gives the tuple, position 1 the marks.', 'E', '15.8'),
    ('What dictionary does counting each vowel of `"education"` with `get()` give, if only vowels are counted?',
     "`{'e': 1, 'u': 1, 'a': 1, 'i': 1, 'o': 1}`: each vowel once, in the order first met.", 'M', '15.9'),
    ('What does `d.pop("z", 0)` give when `"z"` is not a key of `d`, and what happens to `d`?',
     'It gives 0, the default, and `d` does not change: there was no pair to remove.', 'E', '15.4'),
    ('Name two things a list can do that a dictionary cannot, and one thing a dictionary can do that a list cannot.',
     'A list can be read by position and sliced (`L[0]`, `L[1:3]`). A dictionary can go straight to a value by a name '
     '(its key), without a search.', 'M', '15.10'),
    ('What is `len({"a": [1, 2], "b": (3, 4, 5)})`, and why?',
     '2: `len()` counts the pairs; each list or tuple is one value.', 'E', '15.8'),
    ('How many keys does `{"S": 1, "M": 2, "S": 3}` have, and what is the value of `"S"`?',
     "Two: a key written twice is one key, and the last value stays: `{'S': 3, 'M': 2}`.", 'M', '15.2'),
    ('Write one statement that gives every key of a dictionary `stock` the value 0.',
     '`stock = dict.fromkeys(stock, 0)` (going through `stock` gives its keys). Or a loop: `for k in stock: stock[k] = 0`.',
     'H', '15.5'),
    (f'For `{C}`, write a statement that prints `"Delhi"` without the key `"DEL"` appearing in it.',
     '`print(list(codes.values())[0])`: the values as a list, read at position 0.', 'H', '15.5'),
]


def short_answer():
    for e, want, setup in [('apps.get("Clock")', 'None', A), ('list(codes.keys())', "['DEL', 'BOM', 'MAA']", C),
                           ('list(codes.items())[0]', "('DEL', 'Delhi')", C), ('max(apps)', "'Notes'", A),
                           ('max(apps.values())', '120', A), ('dict.fromkeys("SML", 0)', "{'S': 0, 'M': 0, 'L': 0}", ''),
                           ('R[2][1]', '88', R), ('{"S": 1, "M": 2, "S": 3}', "{'S': 3, 'M': 2}", ''),
                           ('len({"a": [1, 2], "b": (3, 4, 5)})', '2', ''), ('list(codes.values())[0]', "'Delhi'", C),
                           ('dict.fromkeys(stock, 0)', "{'S': 0, 'M': 0}", 'stock = {"S": 3, "M": 5}')]:
        ok(value(e, setup) == ('value', want), e)
    ok(value('apps["Clock"]', A) == ('error', "KeyError: 'Clock'"))
    ok(value('(d.setdefault("a", 5), d.setdefault("b", 5), d)', 'd = {"a": 1}') == ('value', "(1, 5, {'a': 1, 'b': 5})"))
    ok(value('d', 'd = {}\nd["x"] = 1\nd["y"] = 2\nd["x"] = d["x"] + 5') == ('value', "{'x': 6, 'y': 2}"))
    src = 'counts = {}\nfor ch in "education":\n    if ch in "aeiou":\n        counts[ch] = counts.get(ch, 0) + 1\nprint(counts)'
    ok(screen(src)[0] == "{'e': 1, 'u': 1, 'a': 1, 'i': 1, 'o': 1}")
    ok(value('(d.pop("z", 0), d)', 'd = {"a": 1}') == ('value', "(0, {'a': 1})"))
    src = 'stock = {"S": 0, "M": 4, "L": 0}\nfor k in list(stock):\n    if stock[k] == 0:\n        del stock[k]\nprint(stock)'
    ok(screen(src)[0] == "{'M': 4}")
    src = A + '\nbig = list(apps)[0]\nfor a in apps:\n    if apps[a] > apps[big]:\n        big = a\nprint(big)'
    ok(screen(src)[0] == 'Music')
    ok(screen('d = {"a": 1}\ndel d\nprint(d)')[1].startswith("NameError: name 'd' is not defined"))
    body, n = '', 0
    for i, (q, a, d, sec) in enumerate(SHORT, 1):
        body += f'**Q{i}.** {q} [2]{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 6. long answer
LONG = [
    (f'For `{A}` (the apps on a phone, with their sizes in MB), write an expression for each and its value: (i) the '
     'number of apps (ii) the size of the camera app (iii) whether a clock app is installed (iv) the size of the clock '
     'app, or 0 (v) the names in alphabetical order (vi) the total size (vii) the largest size.', 'M', '15.3–15.6', A,
     ['len(apps)', 'apps["Camera"]', '"Clock" in apps', 'apps.get("Clock", 0)', 'sorted(apps)', 'sum(apps.values())',
      'max(apps.values())'], 'Each expression, with what Python gives:'),
    ('Explain, with an example each, the ways of removing from a dictionary and what each gives back.', 'M', '15.4', '',
     ['{"a": 1, "b": 2}.pop("a")', '{"a": 1, "b": 2}.pop("z", 0)', '{"a": 1, "b": 2}.popitem()', '{"a": 1, "b": 2}.clear()'],
     '`del d[k]` removes one pair and gives back nothing (it is a statement); `del d` removes the name. The methods, '
     'each on a new dictionary `{"a": 1, "b": 2}`:'),
]

LONG_PROGRAMS = [
    ('Read the number of apps, then the name and size (in MB) of each, into a dictionary. Print the apps larger than 50 MB '
     'and the total size.', 'M', '15.9',
     'n = int(input("How many apps? "))\napps = {}\nfor i in range(n):\n    name = input("App: ")\n'
     '    apps[name] = int(input("Size in MB: "))\ntotal = 0\nfor name in apps:\n    total = total + apps[name]\n'
     '    if apps[name] > 50:\n        print(name, apps[name])\nprint("Total:", total, "MB")',
     [('3', 'Maps', '85', 'Notes', '15', 'Music', '120')],
     'The first loop adds one pair per app; the second reads each value by its key, adds it up and tests it.'),
    ('Read a sentence and count each vowel in it with a dictionary that starts with every vowel at 0. Print the '
     'dictionary.', 'M', '15.9',
     'sentence = input("Sentence: ").lower()\nvowels = dict.fromkeys("aeiou", 0)\nfor ch in sentence:\n'
     '    if ch in vowels:\n        vowels[ch] = vowels[ch] + 1\nprint(vowels)',
     [('An apple a day',)],
     '`fromkeys()` makes every vowel a key with 0, so `vowels[ch] + 1` never meets a missing key; `ch in vowels` skips '
     'the other characters.'),
    ('Read the names and quiz scores of n students into a dictionary. Print the student with the highest score and the '
     'average score.', 'M', '15.9',
     'n = int(input("How many students? "))\nscore = {}\nfor i in range(n):\n    name = input("Name: ")\n'
     '    score[name] = int(input("Score: "))\ntop = list(score)[0]\nfor name in score:\n    if score[name] > score[top]:\n'
     '        top = name\nprint("Top:", top, score[top])\nprint("Average:", sum(score.values()) / len(score))',
     [('3', 'Ira', '72', 'Dev', '88', 'Sana', '65')],
     '`top` starts at the first key; the loop keeps a name with a higher score. The average is the sum of the values '
     'divided by the number of pairs.'),
    ('A shopping cart keeps the quantity of each item. Read item names until the user types `done`; each name adds 1 to '
     'its quantity. Print the cart and the number of different items.', 'M', '15.9',
     'cart = {}\nitem = input("Item: ")\nwhile item != "done":\n    cart[item] = cart.get(item, 0) + 1\n'
     '    item = input("Item: ")\nprint(cart)\nprint(len(cart), "different items")',
     [('Cap', 'Socks', 'Cap', 'done')],
     'The `while` loop reads until `done`; `get(item, 0)` gives 0 for a new item, so one line adds the item or puts its '
     'quantity up.'),
    ('An app keeps the city of each airport code. Read a code: print its city, or, for a new code, read the city and add '
     'it. Print all the codes in alphabetical order.', 'M', '15.9',
     C + '\ncode = input("Code: ").upper()\nif code in codes:\n    print(codes[code])\nelse:\n'
     '    codes[code] = input("City: ")\n    print("Added", code)\nprint(sorted(codes))',
     [('bom',), ('ccu', 'Kolkata')],
     '`upper()` makes the code match the keys; `in` decides between reading and adding; `sorted()` gives the keys as a '
     'list.'),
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
    ok(screen(LONG_PROGRAMS[1][3], ('An apple a day',))[0].endswith("{'a': 4, 'e': 1, 'i': 0, 'o': 0, 'u': 0}"))
    ok(screen(LONG_PROGRAMS[3][3], ('Cap', 'Socks', 'Cap', 'done'))[0].endswith("{'Cap': 2, 'Socks': 1}\n2 different items"))
    ok(screen(LONG_PROGRAMS[2][3], LONG_PROGRAMS[2][4][0])[0].endswith('Top: Dev 88\nAverage: 75.0'))
    return page('06-long-answer.md', 'Long-answer questions', 'Three or four marks each. Each program was run.', body, n)


# ------------------------------------------------------------------ 7. case studies
CASES = [
    ('Data used on a phone', 'A phone\'s settings show the mobile data used each day of the week so far, in GB.',
     'usage = {"Mon": 1.5, "Tue": 0.75, "Wed": 2.5, "Thu": 1.25}',
     [('On how many days was data used?', 'len(usage)', ''),
      ('What was the most data used on one day?', 'max(usage.values())', '`max(usage)` would give the last day name in '
       'alphabetical order.'),
      ('How much data was used in all?', 'sum(usage.values())', ''),
      ('Is there a figure for Friday yet?', '"Fri" in usage', ''),
      ('What is Friday\'s figure, or 0 if there is none?', 'usage.get("Fri", 0)', '')]),
    ('A library app', 'A school library app keeps, under each book code, the title and the number of copies on the shelf.',
     'books = {"B1": ("Wings of Fire", 3), "B2": ("Gitanjali", 0), "B3": ("Malgudi Days", 2)}',
     [('What is the title of book B3?', 'books["B3"][0]', 'Key B3, then position 0 of the record.'),
      ('How many copies of B1 are on the shelf?', 'books["B1"][1]', ''),
      ('How many copies are on the shelf in all?', 'books["B1"][1] + books["B2"][1] + books["B3"][1]', ''),
      ('Is B4 a book code?', '"B4" in books', ''),
      ('How many book codes are there?', 'len(books)', '')]),
    ('A quiz answer key', 'A quiz app keeps the right answer of each question and a student\'s answers, by question number.',
     'key = {1: "b", 2: "d", 3: "a"}\ngiven = {1: "b", 2: "c", 3: "a"}',
     [('Did the student answer every question exactly right?', 'key == given', '`==` compares every pair.'),
      ('Is question 2 right?', 'key[2] == given[2]', ''),
      ('What did the student answer for question 3?', 'given[3]', ''),
      ('What are the student\'s answers, as a list?', 'list(given.values())', ''),
      ('What are the question numbers, as a list?', 'list(key)', '')]),
]


def case_study():
    body, n = '', 0
    for i, (title, story, setup, parts) in enumerate(CASES, 1):
        rs = evals(setup, [e for _, e, _ in parts])
        body += f'## Case {i}: {title}\n\n{story}\n\n' + fence(setup) + '\n'
        for k, ((q, e, why), r) in enumerate(zip(parts, rs), 1):
            ok(r[0] == 'value', (q, r))
            body += (f'**{i}.{k}** {q} Write the expression and its value. *(M · 15.3–15.8)*\n\n**Answer.** `{e}` gives '
                     f'`{r[1]}`.' + (f' *Why:* {why}' if why else '') + '\n\n')
            n += 1
    ok(value('sum(usage.values())', CASES[0][2]) == ('value', '6.0'))
    return page('07-case-study.md', 'Case studies', 'One mark each part. Read the story, then answer each part.', body, n)


# ------------------------------------------------------------------ 8. predict the output (BM1, BM2, BM5, BM12)
PREDICT = [
    (A + '\napps["Clock"] = 5\napps["Maps"] = 90\nprint(apps)', (), 'E', '15.4',
     'A new key goes to the end; a changed value keeps its place.'),
    (A + '\nprint(apps.pop("Camera"), len(apps))\nprint(apps.popitem())\nprint(apps)', (), 'M', '15.4',
     '`pop()` gives the value; `popitem()` the pair added last, as a tuple.'),
    ('d = {"x": 1}\nd.update({"y": 2, "x": 3})\nprint(d)\nprint(d.get("x") + len(d))', (), 'M', '15.4',
     '`update()` changes the value of `"x"` and adds `"y"`.'),
    ('d = {}\nfor w in ["red", "blue", "red", "red"]:\n    d[w] = d.get(w, 0) + 1\nprint(d)', (), 'M', '15.9', ''),
    (C + '\nfor code in codes:\n    print(code, end=" ")\nprint()\nfor city in codes.values():\n    print(city[0], end="")',
     (), 'M', '15.5', '`city[0]` is the first letter of each city.'),
    (C + '\nfor code, city in codes.items():\n    print(code + ":" + city)', (), 'E', '15.5', ''),
    ('d = {1: "a", 2: "b"}\nprint(d.get(2, "-"), d.get("2", "-"))', (), 'E', '15.3',
     'The key `2` is a number; `"2"` is a string, another key.'),
    ('d = {}\nd[1] = "one"\nd["1"] = "string"\nd[1.0] = "float"\nprint(d)\nprint(len(d))', (), 'H', '15.2',
     '`1.0 == 1`: the key 1 gets a new value; `"1"` is another key.'),
    ('print({"a": 1, "b": 2} == {"b": 2, "a": 1})\nprint([1, 2] == [2, 1])\nprint({"a": 1} != {"a": 1.0})', (), 'M', '15.10',
     'Dictionaries compare their pairs; lists compare in order; `1 == 1.0`.'),
    ('d1 = {"x": 10, "y": 20}\nd2 = d1\nd2["z"] = 30\nprint(d1 == d2, len(d1))\nprint(d1 > d2)', (), 'H', '15.10',
     '`d2` is the same dictionary; dictionaries cannot be ordered.'),
    ('print(sum({4: "a", 6: "b"}))\nprint(sum({"a": 4, "b": 6}.values()))\nprint(sum({"a": 4}))', (), 'H', '15.6',
     '`sum()` of a dictionary adds the keys; string keys cannot be added.'),
    ('d = {"p": 1, "q": 2, "r": 3}\nwhile d:\n    print(d.popitem())\nprint(d)', (), 'M', '15.4',
     'The pairs come out newest first, until the dictionary is empty.'),
    ('d = {"p": 1, "q": 2}\nk = d.keys()\nd["r"] = 3\nprint(k)\nprint(len(k))', (), 'M', '15.5', 'A view is live.'),
    ('d = {"p": 1, "q": 2}\nL = list(d)\nd["r"] = 3\nprint(L)', (), 'M', '15.5', 'A list made before the change does not change.'),
    ('d = {"b": 3, "a": 7, "c": 5}\nprint(sorted(d))\nprint(sorted(d.values(), reverse=True))\nprint(d)', (), 'E', '15.6',
     '`sorted()` gives lists and leaves `d` as it was.'),
    ('d = {"b": 3, "a": 7, "c": 5}\nprint(max(d), min(d))\nprint(max(d.values()), min(d.values()))', (), 'E', '15.6', ''),
    ('a = {"x": [1, 2]}\nb = a.copy()\nb["x"].append(3)\nb["y"] = 0\nprint(a)\nprint(b)', (), 'H', '15.7',
     'A shallow copy shares the list; the new key is only in `b`.'),
    ('a = {"x": 1}\nb = a\nc = a.copy()\na["x"] = 2\nprint(b["x"], c["x"])', (), 'M', '15.7', ''),
    (R + '\nfor roll in R:\n    name, m = R[roll]\n    if m >= 70:\n        print(roll, name)', (), 'M', '15.8', ''),
    (R + '\nR[4] = ("Om", 91)\nprint(len(R), R[4][0])\nprint(list(R)[-1])', (), 'E', '15.8', ''),
    ('d = dict.fromkeys(["a", "b", "c"], 0)\nd["b"] = d["b"] + 5\nprint(d)', (), 'E', '15.2', ''),
    ('d = dict(zero=0, one=1)\nprint(d)\nprint(d["one"] + 1)', (), 'E', '15.2', ''),
    ('d = {"x": 1}\nprint(d.setdefault("x", 9), d.setdefault("y", 9))\nprint(d)', (), 'M', '15.4', ''),
    ('d = {"a": 1, "b": 2}\ndel d["a"]\nprint(d)\nd.clear()\nprint(d, len(d))', (), 'E', '15.4', ''),
    ('d = {"a": 1, "b": 2}\nprint(d.pop("c", "none"))\nprint(d.pop("c"))', (), 'M', '15.4', ''),
    ('d = {"a": 1}\nprint(d["A"])', (), 'E', '15.3', 'Keys must match exactly.'),
    ('d = {"a": 1, "b": 2}\nprint(d[0])', (), 'M', '15.3', 'A dictionary has no positions.'),
    ('d = {"a": 1, "b": 2}\nfor k in d:\n    d[k] = d[k] * 10\nprint(d)', (), 'M', '15.5',
     'Changing values in a loop is allowed.'),
    ('d = {"a": 1, "b": 2}\nfor k in d:\n    d[k + k] = 0', (), 'H', '15.5', 'Adding keys in the loop changes its size.'),
    ('word = "level"\nd = {}\nfor ch in word:\n    d[ch] = d.get(ch, 0) + 1\nprint(d)\nprint(len(d), d["l"])', (), 'M',
     '15.9', ''),
    ('d = {"x": 2, "y": 3}\ntotal = 0\nfor k, v in d.items():\n    total = total + v * v\nprint(total)', (), 'E', '15.5', ''),
    ('d = {1: 10, 2: 20, 3: 30}\nprint(1 in d, 10 in d, 10 in d.values())\nprint((1, 10) in d.items())', (), 'M', '15.5', ''),
    ('d = {}\nprint(bool(d), d == {})\nd[0] = 0\nprint(bool(d))', (), 'M', '15.2', 'A dictionary with a pair is true.'),
    ('prices = {"Pen": 10, "Ink": 25}\nnew = {}\nfor k, v in prices.items():\n    new[v] = k\nprint(new)\nprint(new[25])', (),
     'M', '15.5', 'The keys and values swapped.'),
    ('d = {"a": [1, 2], "b": [3]}\nd["b"].append(4)\nprint(d)\nprint(len(d), len(d["b"]))', (), 'M', '15.8', ''),
]


def predict():
    body, n = ('Write exactly what the screen shows. If the program stops with an error, write the lines printed before '
               'it and the last line of the message.\n\n'), 0
    for i, (src, typed, d, sec, why) in enumerate(PREDICT, 1):
        out, msg = screen(src, typed)
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(src)}\n**Answer.**\n\n{fence(out, "text")}\n'
                 + (f'*Why:* {why}\n\n' if why else '\n'))
        n += 1
    ok(screen(PREDICT[7][0])[0] == "{1: 'float', '1': 'string'}\n2")
    ok(screen(PREDICT[9][0])[0].endswith("TypeError: '>' not supported between instances of 'dict' and 'dict'"))
    ok(screen(PREDICT[10][0])[0] == "10\n10\nTypeError: unsupported operand type(s) for +: 'int' and 'str'")
    ok(screen(PREDICT[11][0])[0] == "('r', 3)\n('q', 2)\n('p', 1)\n{}")
    ok(screen(PREDICT[16][0])[0] == "{'x': [1, 2, 3]}\n{'x': [1, 2, 3], 'y': 0}")
    ok(screen(PREDICT[28][0])[1] == 'RuntimeError: dictionary changed size during iteration')
    return page('08-predict-the-output.md', 'Predict the output or the error', 'One or two marks each.', body, n)


# ------------------------------------------------------------------ 9. find the error
ERRORS = [
    (A + '\nprint(apps[Maps])', A + '\nprint(apps["Maps"])', 'Without quotes, `Maps` is a name, and there is no such name.',
     'E', '15.3'),
    (A + '\nprint(apps["maps"])', A + '\nprint(apps["Maps"])', 'Keys must match exactly: `"maps"` is not `"Maps"`.', 'E',
     '15.3'),
    (A + '\nprint(apps[0])', A + '\nprint(list(apps)[0])', 'A dictionary has no positions; make a list of the keys first.',
     'M', '15.3'),
    ('d = {["S", "M"]: 2}\nprint(d)', 'd = {("S", "M"): 2}\nprint(d)', 'A list cannot be a key; a tuple can.', 'E', '15.2'),
    ('d = {"a": 1}\nd["b"] = d["b"] + 1\nprint(d)', 'd = {"a": 1}\nd["b"] = d.get("b", 0) + 1\nprint(d)',
     'The right side reads a key that is not there yet.', 'M', '15.4'),
    ('d = {"a": 1}\ndel d["z"]\nprint(d)', 'd = {"a": 1}\nd.pop("z", None)\nprint(d)',
     '`del` of a missing key is a `KeyError`; `pop()` with a default is not.', 'M', '15.4'),
    ('d = {}\nprint(d.popitem())', 'd = {}\nif d:\n    print(d.popitem())\nelse:\n    print("empty")',
     'An empty dictionary has nothing to remove; test it first.', 'M', '15.4'),
    (A + '\nprint(apps.keys()[0])', A + '\nprint(list(apps.keys())[0])', 'A view has no positions; make a list of it.', 'M',
     '15.5'),
    ('d = {"a": 1, "b": 2}\nprint(d.pop())', 'd = {"a": 1, "b": 2}\nprint(d.popitem())',
     '`pop()` needs a key; `popitem()` removes the pair added last without one.', 'M', '15.4'),
    ('d = {"x": 1}\nd = d.update({"y": 2})\nprint(d["y"])', 'd = {"x": 1}\nd.update({"y": 2})\nprint(d["y"])',
     '`update()` gives back `None`, so `d` was tied to `None`.', 'H', '15.4'),
    ('d = {"a": 1}\nd.update("b", 2)\nprint(d)', 'd = {"a": 1}\nd.update({"b": 2})\nprint(d)',
     '`update()` takes one dictionary of pairs, not a key and a value.', 'M', '15.4'),
    ('d = {"b": 2, "a": 1}\nd.sort()\nprint(d)', 'd = {"b": 2, "a": 1}\nprint(sorted(d))',
     'A dictionary has no method `sort()`.', 'M', '15.6'),
    ('d = {"a": 1}\nd.append("b", 2)\nprint(d)', 'd = {"a": 1}\nd["b"] = 2\nprint(d)',
     'A dictionary has no `append()`; assign to the new key.', 'E', '15.4'),
    ('d = {"a": 1}\nx = d.get["a"]\nprint(x)', 'd = {"a": 1}\nx = d.get("a")\nprint(x)',
     '`get` is a method: it is called with round brackets.', 'E', '15.3'),
    ('d = {"a": 1, "b": 2}\nprint(d + {"c": 3})', 'd = {"a": 1, "b": 2}\nd.update({"c": 3})\nprint(d)',
     'Two dictionaries cannot be joined with `+`; `update()` adds the pairs of one to the other.', 'M', '15.10'),
    ('d = dict([("a", 1), ("b")])\nprint(d)', 'd = dict([("a", 1), ("b", 2)])\nprint(d)',
     'Every item given to `dict()` must be a pair; `("b")` is only a string.', 'H', '15.2'),
    ('d = {"a": 1}\nprint(d.get())', 'd = {"a": 1}\nprint(d.get("a"))', '`get()` needs a key.', 'E', '15.3'),
    ('d = {1: "x", "2": "y"}\nprint(sorted(d))', 'd = {1: "x", 2: "y"}\nprint(sorted(d))',
     'Keys of different types (a number and a string) cannot be compared.', 'H', '15.6'),
    ('d = {"a": 1}\nfor k, v in d:\n    print(k, v)', 'd = {"a": 1}\nfor k, v in d.items():\n    print(k, v)',
     'A loop over `d` gives keys; to unpack pairs, loop over `d.items()`.', 'M', '15.5'),
    ('d1 = {"a": 3}\nd2 = {"a": 5}\nprint(max(d1, d2))', 'd1 = {"a": 3}\nd2 = {"a": 5}\nprint(max(d1["a"], d2["a"]))',
     'Two dictionaries cannot be compared with `>`, which `max()` needs.', 'H', '15.10'),
]


def find_error():
    body, n = 'Each program stops with an error. Name the error, say why, and correct the program.\n\n', 0
    for i, (bad, good, why, d, sec) in enumerate(ERRORS, 1):
        out, msg = screen(bad)
        ok(msg != '', ('no error', bad))
        gout, gmsg = screen(good)
        ok(gmsg == '', ('the correction fails', good, gmsg))
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(bad)}\n**Answer.** Python stops with `{msg}`. *Why:* {why}\n\n'
                 f'*Corrected:*\n\n{fence(good)}\n*It prints:*\n\n{fence(gout, "text")}\n')
        n += 1
    return page('09-find-the-error.md', 'Find the error', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 10. write the program
WRITE = [
    ('Read a word and print each letter with the number of times it appears, using a dictionary.', 'E', '15.9',
     'word = input("Word: ")\ncounts = {}\nfor ch in word:\n    counts[ch] = counts.get(ch, 0) + 1\n'
     'for ch, n in counts.items():\n    print(ch, n)', ('banana',)),
    ('A dictionary holds the apps and their sizes. Print the names of the apps of 50 MB or less, in alphabetical order.',
     'E', '15.6', A + '\nfor name in sorted(apps):\n    if apps[name] <= 50:\n        print(name)', ()),
    ('Read a sentence and count how many words of each length it has (length as the key).', 'M', '15.9',
     'sentence = input("Sentence: ")\nby_len = {}\nfor w in sentence.split():\n    n = len(w)\n'
     '    by_len[n] = by_len.get(n, 0) + 1\nprint(by_len)', ('I like to code in Python',)),
    ('Read a number and print the sum of its digits, using a dictionary that maps each digit character to its value '
     '(no `int()` of a digit).', 'H', '15.9',
     'value = {"0": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9}\n'
     'number = input("Number: ")\ntotal = 0\nfor d in number:\n    total = total + value[d]\nprint(total)', ('2026',)),
    ('Given the scores of two quiz rounds as two dictionaries, make a dictionary of each student\'s total and print it.',
     'M', '15.4',
     'round1 = {"Ira": 7, "Dev": 9}\nround2 = {"Dev": 6, "Sana": 8}\ntotal = round1.copy()\n'
     'for name, s in round2.items():\n    total[name] = total.get(name, 0) + s\nprint(total)', ()),
    ('Read five temperatures with the names of the days, into a dictionary. Print the day that was the hottest.', 'M',
     '15.9',
     'temp = {}\nfor i in range(5):\n    day = input("Day: ")\n    temp[day] = float(input("Temperature: "))\n'
     'hot = list(temp)[0]\nfor day in temp:\n    if temp[day] > temp[hot]:\n        hot = day\nprint("Hottest:", hot)',
     ('Mon', '31.5', 'Tue', '33', 'Wed', '32.4', 'Thu', '34.1', 'Fri', '30')),
    ('A dictionary holds airport codes and cities. Print the codes of the cities whose names start with a letter the user '
     'types.', 'E', '15.5',
     C + '\nletter = input("Letter: ").upper()\nfor code, city in codes.items():\n    if city[0] == letter:\n'
     '        print(code)', ('m',)),
    ('Remove from a dictionary of app sizes every app larger than 100 MB, and print what is left.', 'M', '15.5',
     A + '\nfor name in list(apps):\n    if apps[name] > 100:\n        del apps[name]\nprint(apps)', ()),
    ('Read n names and phone numbers into a dictionary. Then read a name and print the number, or "not found".', 'E',
     '15.9',
     'n = int(input("How many? "))\nphone = {}\nfor i in range(n):\n    name = input("Name: ")\n'
     '    phone[name] = input("Number: ")\nwho = input("Find: ")\nprint(phone.get(who, "not found"))',
     ('2', 'Ira', '98110 00001', 'Dev', '98110 00002', 'Om')),
    ('Make a dictionary with the numbers 1 to 5 as keys and their squares as values, with a loop, and print it.', 'E',
     '15.4', 'squares = {}\nfor n in range(1, 6):\n    squares[n] = n * n\nprint(squares)', ()),
    ('Given a list of the subjects chosen by students, print each subject with how many chose it, the most chosen first '
     '(use a list of (count, subject) tuples).', 'H', '15.6',
     'chosen = ["CS", "Bio", "CS", "Eco", "CS", "Bio"]\ncount = {}\nfor s in chosen:\n    count[s] = count.get(s, 0) + 1\n'
     'pairs = []\nfor s in count:\n    pairs.append((count[s], s))\nfor n, s in sorted(pairs, reverse=True):\n    print(s, n)',
     ()),
    ('Read a sentence and make a dictionary with each first letter as the key and the list of the words starting with it '
     'as the value.', 'H', '15.8',
     'sentence = input("Sentence: ")\ngroups = {}\nfor w in sentence.split():\n    first = w[0]\n'
     '    if first not in groups:\n        groups[first] = []\n    groups[first].append(w)\nprint(groups)',
     ('big blue boats sail slowly',)),
]


def write_program():
    body, n = 'Each answer is one possible program; each was run, and the run is shown.\n\n', 0
    for i, (q, d, sec, src, typed) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (q, msg))
        body += f'**Q{i}.** {q} [3]{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n*A run:*\n\n{fence(out, "text")}\n'
        n += 1
    ok(screen(WRITE[3][3], ('2026',))[0].endswith('10'))
    ok(screen(WRITE[4][3])[0] == "{'Ira': 7, 'Dev': 15, 'Sana': 8}")
    ok(screen(WRITE[7][3])[0] == "{'Maps': 85, 'Camera': 40, 'Notes': 15}")
    return page('10-write-the-program.md', 'Write the program', 'Three marks each.', body, n)


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-predict-the-output.md', 'Predict the output or the error'),
            ('09-find-the-error.md', 'Find the error'), ('10-write-the-program.md', 'Write the program')]
    t = (f'# Chapter 15: Dictionaries: questions\n\n*Chapter 15 · Questions (online). {sum(counts)} questions with answers, '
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
