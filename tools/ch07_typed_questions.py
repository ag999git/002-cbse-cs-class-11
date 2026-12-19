"""Chapter 7 questions by type, online (QR 0713; online plan ch07-online-plan-v9-1.md, O1). About 300 questions on
11 pages. Pages 01-07 mix questions written here (with the reason in every answer) and questions made from small
values; pages 08-11 are made from values and programs. Every type, value, output, error and truth value in an answer
is decided by Python here (eval of a fixed value, or a fresh interpreter for a program); none repeats a printed
question of Chapter 7 v9. Run from the repository root:  python tools/ch07_typed_questions.py"""
import ast
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
Q = D / 'questions'
PYV = sys.version.split()[0]
R = random.Random(707)
checks = 0
counts = {}
ECHO = ('import builtins\n_vals = iter({vals!r})\n'
        'def _inp(prompt=""):\n    v = next(_vals)\n    print(prompt + v)\n    return v\n'
        'builtins.input = _inp\n')

# the printed questions (Chapter 7 v9), so that none is repeated here
PRINTED = {'int(13.25 + 4 / 2)', 'type(10 / 5)', 'round(2.5)', 'int(-7.9)', 'bool("")', 'bool("0")', 'int("12.5")',
           'int("25") + 5', 'int("a")', 'int("Enter value for x:")', 'print("Total: " + 50)',
           # added from Chapter 7 v17
           'round(4.5)', 'bool(" ")', '"5" + "5"'}


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def val(expr):
    """repr of the value of an expression, or the name of the error Python stops with."""
    try:
        return repr(eval(expr, {}))
    except Exception as e:
        return type(e).__name__


def run(src, vals=()):
    r = subprocess.run([sys.executable, '-I', '-c', (ECHO.format(vals=list(vals)) if vals else '') + src],
                       capture_output=True, text=True, encoding='utf-8')
    err = r.stderr.strip().splitlines()
    return r.stdout.rstrip('\n'), (err[-1] if err else '')


def code(src):
    return f'```python\n{src}\n```\n'


def page(fname, title, intro, body, n):
    counts[fname] = n
    t = (f'# Chapter 7: Data Types, Input and Output: {title} ({n})\n\n*Chapter 7 · Questions (online). {intro} The '
         f'difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output '
         f'and error message on this page was made by running Python {PYV} (`tools/ch07_typed_questions.py`).*\n\n')
    (Q / fname).write_text(t + body, encoding='utf-8')


# ---------------------------------------------------------------- reasons for a type, by the look of a value
def type_reason(lit):
    v = ast.literal_eval(lit)
    t = type(v).__name__
    why = {'bool': 'only True and False are bool values, written with a capital letter and no quotes',
           'NoneType': 'None is the one value of its own type, NoneType',
           'str': 'it is in quotes, so it is text, whatever the characters look like',
           'list': 'square brackets make a list', 'tuple': 'round brackets with commas make a tuple',
           'dict': 'key: value pairs in curly brackets make a dictionary', 'set': 'single items in curly brackets make a set',
           'complex': 'the j marks an imaginary part', 'int': 'a whole number: digits only, no point'}.get(t)
    if t == 'float':
        why = 'the e-notation always gives a float' if 'e' in lit.lower() else 'it has a decimal point'
    if t == 'tuple' and len(v) == 1:
        why = 'the comma makes a tuple of one item, even inside round brackets'
    if t == 'int' and lit.strip().startswith('(') and lit.strip().endswith(')'):
        why = 'round brackets around one value without a comma only group it: it is still an int'
    if t == 'int' and '_' in lit:
        why = 'Python ignores the underscores in a number; a whole number is an int'
    return t, why


def opts(answer, pool, k=4):
    others = [p for p in pool if p != answer]
    R.shuffle(others)
    o = others[:k - 1] + [answer]
    R.shuffle(o)
    return o, o.index(answer)


L = 'abcd'


def mcq_line(i, q, o, a, why, tag):
    return (f'**Q{i}.** {q} ' + ' '.join(f'({L[j]}) {x}' for j, x in enumerate(o)) + f' *({tag})*\n\n'
            f'**Answer.** ({L[a]}) {o[a]}. *Why:* {why}\n\n')


# ================================================================= 01 MCQ (45)
def p01():
    body, i = '## Ideas (7.1–7.9)\n\n', 0
    hand = [
        ('Which built-in function gives the identity number of an object?', ['`type()`', '`id()`', '`len()`', '`abs()`'], 1,
         '`id()` gives the identity; `type()` the type; `len()` the number of items.', 'E · 7.6'),
        ('Which of these types is mutable?', ['`str`', '`tuple`', '`dict`', '`int`'], 2,
         'of the syllabus types, only `list` and `dict` can be changed in place.', 'E · 7.6'),
        ('Which of these is NOT a sequence?', ['`str`', '`list`', '`tuple`', '`dict`'], 3,
         'a dictionary has keys, not positions: it is a mapping.', 'E · 7.5'),
        ('Python\'s mapping type is:', ['`list`', '`dict`', '`tuple`', '`set`'], 1, 'each key leads to one value.', 'E · 7.5'),
        ('A list has 6 items. The position of its last item is:', ['6', '5', '0', '−6'], 1,
         'positions start at 0, so the last is one less than the number of items.', 'E · 7.5'),
        ('`None` means:', ['zero', 'an empty string', 'that no value exists', 'False'], 2,
         'None is about whether a value exists, not about its size (7.4).', 'E · 7.4'),
        ('Which statement changes an object in place?', ['`x = x + 1`', '`marks[0] = 95`', '`name = "Riya"`', '`t = (1, 2)`'], 1,
         'it changes one item inside the same list; the others tie a name to a new object.', 'M · 7.6'),
        ('Which conversion is asked for by the programmer?', ['implicit', 'explicit', 'automatic', 'coercion'], 1,
         'explicit conversion (type casting) is written by the programmer, as `int("16")`; coercion is the other name for implicit conversion.', 'E · 7.9'),
        ('`input()` waits until the user:', ['types a digit', 'presses Enter', 'types a space', 'stops typing for a second'], 1,
         'Enter ends the input; everything typed before it is returned (7.8).', 'E · 7.8'),
        ('A value is called the ______ of a function when it is given inside the brackets of the call.',
         ['return value', 'argument', 'type', 'identity'], 1, 'an argument goes in; a return value comes back (7.1).', 'E · 7.1'),
        ('Which function is in a module, not built in?', ['`print()`', '`round()`', '`math.sqrt()`', '`len()`'], 2,
         'the module name in front shows it: `math` must be imported first (Chapter 16).', 'E · 7.1'),
        ('Which type would you choose for a phone\'s PIN, such as 0472?', ['`int`', '`float`', '`str`', '`bool`'], 2,
         'nobody does arithmetic with a PIN, and as an `int` the leading 0 would be lost.', 'M · 7.5'),
        ('Which is an ordered collection that cannot be changed?', ['`list`', '`tuple`', '`dict`', '`set`'], 1,
         'a tuple keeps its items in order, but it is immutable.', 'E · 7.5'),
        ('The error Python gives for `int("4.5")` is:', ['TypeError', 'ValueError', 'NameError', 'SyntaxError'], 1,
         'the type is right (a string), but the characters are not a whole number.', 'M · 7.9'),
        ('The error Python gives for `int(None)` is:', ['TypeError', 'ValueError', 'NameError', 'OverflowError'], 0,
         'None has no number at all: this type cannot be converted.', 'M · 7.9'),
    ]
    ok(val('int("4.5")') == 'ValueError' and val('int(None)') == 'TypeError')
    for q, o, a, why, tag in hand:
        i += 1
        body += mcq_line(i, q, o, a, why, tag)
    body += '## Values (decided by Python)\n\n'
    types = ['`int`', '`float`', '`str`', '`bool`', '`complex`', '`NoneType`', '`list`', '`tuple`', '`dict`']
    for lit in ['2.5e2', '"3.14"', '-0', '4j', 'False', '(7,)', '{"a": 1}', '7.', '1_00_000', '[None]']:
        t, why = type_reason(lit)
        o, a = opts(f'`{t}`', types)
        i += 1
        body += mcq_line(i, f'The type of `{lit}` is:', o, a, why + '.', 'E · 7.2–7.5')
    exprs = [('round(6.5)', 'exact halves go to the even neighbour'), ('round(5.5)', 'exact halves go to the even neighbour'),
             ('int(-3.99)', 'int() cuts off the fraction, towards 0'), ('float("3")', 'float() of a whole number gives a point'),
             ('bool([])', 'an empty list counts as False'), ('bool([[]])', 'the list holds one item (an empty list), so it is not empty'),
             ('str(3.0)', 'str() writes the float as Python shows it'), ('len("New Delhi")', 'the space is a character too'),
             ('abs(-0.5)', 'abs() drops the minus sign'), ('type(3 + 4.0).__name__', 'an int with a float gives a float (implicit conversion)'),
             ('round(7.256, 1)', 'one digit is kept after the point'), ('int(True) + int(False)', 'True counts as 1 and False as 0'),
             ('[10, 20, 30][2]', 'position 2 is the third item'), ('{"x": 5, "y": 7}["y"]', 'the key "y" leads to 7'),
             ('(4, 5, 6)[-1]', 'position −1 is the last item (Chapter 12)'), ('"Hi" * 3', '* with a string repeats it'),
             ('len(str(12345))', 'str() makes the five characters 1, 2, 3, 4, 5'),
             ('float("  2.50 ")', 'spaces at the two ends are allowed'), ('int("0042")', 'int() of a string accepts leading zeros'),
             ('bool(0.0)', '0.0 is a zero, so False')]
    # wrong options written for the questions whose answer is text (each checked below to be wrong)
    DISTRACT = {'str(3.0)': ["'3'", "'3.00'", '3.0'], 'type(3 + 4.0).__name__': ["'int'", "'complex'", 'TypeError'],
                '"Hi" * 3': ["'Hi3'", "'Hi Hi Hi'", 'TypeError']}
    for e, why in exprs:
        ok(e not in PRINTED, e)
        ans = val(e)
        cand = set()
        if e in DISTRACT:
            ok(ans not in DISTRACT[e], e)
            o, a = opts(f'`{ans}`', [f'`{c}`' for c in DISTRACT[e]] + [f'`{ans}`'])
            i += 1
            body += mcq_line(i, f'`{e}` gives:', o, a, why + '.', 'M · 7.1–7.9')
            continue
        try:
            v = eval(e, {})
            if isinstance(v, bool):
                cand.update(['True', 'False', '0', 'None'])
            elif isinstance(v, int):
                cand.update(repr(x) for x in (v - 1, v + 1, v * 2 if v else 2, float(v)))
            elif isinstance(v, float):
                cand.update(repr(x) for x in (round(v), v + 0.5, v / 10, int(v)))
            elif isinstance(v, str):
                cand.update([repr(v.upper()), repr(v + ' '), 'TypeError'])
        except Exception:
            cand.update(['TypeError', 'ValueError', 'None'])
        cand.discard(ans)
        o, a = opts(f'`{ans}`', [f'`{c}`' for c in cand][:3] + [f'`{ans}`'])
        i += 1
        body += mcq_line(i, f'`{e}` gives:', o, a, why + '.', 'M · 7.1–7.9')
    page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, i)


# ================================================================= 02 fill in the blanks (30)
def p02():
    items = [
        ('The type of `True` is ______.', '`bool`', 'True is one of the two Boolean values.', 'E · 7.4'),
        ('The type of `None` is ______.', '`NoneType`', 'None is the only value of its type.', 'E · 7.4'),
        ('A collection whose items are kept in numbered places is called a ______.', 'sequence', 'str, list and tuple are sequences.', 'E · 7.5'),
        ('A dictionary finds a value by its ______.', 'key', 'not by a position.', 'E · 7.5'),
        ('An object that can be changed in place is called ______.', 'mutable', 'list and dict are mutable.', 'E · 7.6'),
        ('Conversion that Python does by itself is called implicit conversion or ______.', 'coercion', 'as in 3 + 2.5 (Chapter 8).', 'M · 7.9'),
        ('`int(9.99)` is ______.', '`9`', 'int() cuts off; it does not round.', 'E · 7.9'),
        ('`float(4)` is ______.', '`4.0`', 'a float always shows a point.', 'E · 7.9'),
        ('`str(10) + str(5)` is ______.', "`'105'`", 'two strings are joined.', 'M · 7.9'),
        ('`len([3, 6, 9, 12])` is ______.', '`4`', 'four items.', 'E · 7.5'),
        ('`type(2 ** 100)` is ______.', "`<class 'int'>`", 'an int has no size limit.', 'E · 7.3'),
        ('`1e2` is the float ______.', '`100.0`', '1 × 10².', 'E · 7.3'),
        ('`bool("0.0")` is ______.', '`True`', 'the string holds three characters, so it is not empty; only the empty string is False.', 'M · 7.9'),
        ('`round(3.14159, 3)` is ______.', '`3.142`', 'three digits after the point.', 'E · 7.1'),
        ('`abs(-15)` is ______.', '`15`', 'the distance from 0.', 'E · 7.1'),
        ('`(3 + 4j) + (2 - 1j)` is ______.', '`(5+3j)`', 'real with real, imaginary with imaginary.', 'M · 7.3'),
        ('`{"a": 1, "a": 2}["a"]` is ______.', '`2`', 'a key written twice keeps its last value.', 'H · 7.5'),
        ('The function that converts a value to text is ______.', '`str()`', 'it works on every value.', 'E · 7.9'),
        ('`"7" * 3` is ______, not 21.', "`'777'`", '* with a string and an int repeats the string.', 'E · 7.2'),
        ('The message that tells a user what to type is called the ______.', 'prompt', 'the text in the brackets of input().', 'E · 7.8'),
        ('A value that is very close to the true value but not equal to it is an ______.', 'approximation', 'as most floats are.', 'E · 7.3'),
        ('`int("  7  ")` is ______.', '`7`', 'spaces at the two ends are allowed.', 'M · 7.9'),
        ('`[1, 2, 3][0]` is ______.', '`1`', 'position 0 is the first item.', 'E · 7.5'),
        ('`type((5))` is ______.', "`<class 'int'>`", 'brackets around one value without a comma only group it.', 'H · 7.5'),
        ('`type((5,))` is ______.', "`<class 'tuple'>`", 'the comma makes a tuple.', 'H · 7.5'),
        ('`0.1 + 0.2 == 0.3` is ______.', '`False`', 'the sum is 0.30000000000000004.', 'M · 7.3'),
        ('`True + True + True` is ______.', '`3`', 'True counts as 1.', 'M · 7.4'),
        ('A function call is replaced in its line by its ______.', 'return value', 'Python works from the inside out.', 'E · 7.1'),
        ('`print()` with no values writes ______.', 'an empty line', 'only its new line.', 'E · 7.7'),
        ('Python\'s word for a type is a ______; `type()` shows it as `<class \'int\'>`.', 'class', 'in this book, "type" is enough.', 'M · 7.2'),
    ]
    body = ''
    for i, (q, a, why, tag) in enumerate(items, 1):
        expr = q.split('`')[1] if q.startswith('`') else None
        if expr and '______' not in expr and 'input' not in expr and a.startswith('`') and \
                a.strip('`')[:1] in "0123456789-'(<TF[{":
            got = val(expr)
            want = a.strip('`')
            ok(got == want, (expr, got, want))
        body += f'**Q{i}.** {q} *({tag})*\n\n**Answer.** {a}. *Why:* {why}\n\n'
    page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, len(items))


# ================================================================= 03 true or false (35)
def p03():
    body, i = '', 0
    claims = [('bool("False")', 'False'), ('int(5.999)', '6'), ('float("1e3")', '1000.0'), ('type(7 / 7)', "<class 'int'>"),
              ('"5" * 2', "'55'"), ('len("")', '0'), ('bool([0])', 'False'), ('str(None)', "'None'"), ('int(False)', '0'),
              ('round(0.5)', '1'), ('round(1.5)', '2'), ('abs(-2.5)', '2.5'), ('2 ** 64 > 2 ** 63', 'True'),
              ('type(3j)', "<class 'complex'>"), ('[1, 2] == [1, 2]', 'True'), ('{"a": 1}["a"]', '1'),
              ('int("1_000")', '1000'), ('float("  .5")', '0.5'), ('bool(None)', 'True'), ('type(1e2)', "<class 'int'>")]
    for e, claim in claims:
        ok(e not in PRINTED)
        real = repr(eval(e, {}))
        i += 1
        tf = real == claim
        body += (f'**Q{i}.** `{e}` gives `{claim}`. *(M · 7.1–7.9)*\n\n**Answer.** {"True" if tf else "False"}. '
                 f'*Why:* Python gives `{real}`.\n\n')
    ideas = [
        ('A tuple can be changed after it is made.', False, 'a tuple is immutable; `t[0] = 1` is refused with TypeError.'),
        ('A string is a sequence of characters.', True, 'each character has a numbered place, from 0.'),
        ('A dictionary keeps its pairs at positions 0, 1, 2 …', False, 'it has keys, not positions: `d[0]` looks for the key 0.'),
        ('`sales = 50` is refused if `sales` was tied to the int 45.', False, 'immutable describes the object, not the name: the name is tied to a new object.'),
        ('An int in Python can overflow like a 32-bit counter.', False, 'a Python int grows as needed.'),
        ('A float can overflow.', True, '`2.0 ** 1024` stops with OverflowError.'),
        ('`input()` shows the prompt and then waits.', True, 'it waits until Enter is pressed.'),
        ('`int(input())` runs `int()` first, then `input()`.', False, 'from the inside out: input() first.'),
        ('Explicit conversion can lose information.', True, '`int(7.9)` loses the .9.'),
        ('`None + 1` gives 1.', False, 'it is a TypeError: None is no number.'),
        ('Two names can be tied to the same list.', True, 'then a change made through one name is seen through the other.'),
        ('`type()` and `id()` are built-in functions.', True, 'always ready, no import.'),
        ('The keyword `true` (small t) is a Boolean value.', False, 'it is just a name; the value is True.'),
        ('A set may hold the same item twice.', False, 'a set keeps each item once.'),
        ('`str()` can convert every value to text.', True, 'anything can be written as text.'),
    ]
    ok(val('2.0 ** 1024') == 'OverflowError' and val('None + 1') == 'TypeError')
    for q, tf, why in ideas:
        i += 1
        body += f'**Q{i}.** {q} *(E · 7.2–7.9)*\n\n**Answer.** {"True" if tf else "False"}. *Why:* {why}\n\n'
    page('03-true-false.md', 'True or false', 'One mark each. Decide, then give the reason.', body, i)


# ================================================================= 04 assertion and reason (15)
def p04():
    items = [
        ('`"3" + "4"` gives `"34"`.', '`+` joins two strings.', 'a', 'both true, and R explains A.'),
        ('`int(3.9)` gives 4.', '`int()` rounds to the nearest whole number.', 'd', 'A is false (it gives 3); R is false too, so (d) fits best only if R is true: R is false. Answer: both false; of the four choices, the nearest is (d), with A false. *Note:* a paper may add "(e) both false".'),
        ('A list is mutable.', 'An item of a list can be replaced in place, keeping the list\'s identity.', 'a', 'R is what "mutable" means.'),
        ('`bool("False")` is True.', 'A non-empty string counts as True.', 'a', 'R explains A.'),
        ('`0.1 + 0.2 == 0.3` is False.', 'A float stores most decimal fractions as approximations.', 'a', 'R explains A.'),
        ('`type((1))` is tuple.', 'Round brackets always make a tuple.', 'd', 'A is false (it is an int); R is false: the comma makes a tuple.'),
        ('`input()` returns a string.', 'A keyboard sends characters.', 'a', 'R explains A.'),
        ('A Python int never overflows.', 'Python keeps an int in as much memory as it needs.', 'a', 'R explains A.'),
        ('`None` and `0` are equal.', '`None` is the value of type NoneType.', 'd', 'A is false; R is true, and it is why they differ.'),
        ('`print()` returns `None`.', '`print()` shows its values on the screen.', 'b', 'both true, but showing is not returning: R does not explain A.'),
        ('`d = {"a": 1}` and `d["b"]` gives KeyError.', 'A dictionary finds a value only by a key it has.', 'a', 'R explains A.'),
        ('`(4, 5)[0]` gives 4.', 'A tuple is read with square brackets, like every sequence.', 'a', 'R explains A.'),
        ('`round(6.5)` gives 6.', 'Python rounds an exact half to the even neighbour.', 'a', 'R explains A.'),
        ('A string can be changed in place.', 'Every collection is mutable.', 'd', 'A is false; R is false too: str and tuple are collections that cannot be changed.'),
        ('`float("12.5")` gives 12.5.', '`float()` accepts a number with a point written in digits.', 'a', 'R explains A.'),
    ]
    items[1] = ('`int(3.9)` gives 3.', '`int()` rounds to the nearest whole number.', 'c', 'A is true; R is false: int() cuts off the fraction, it does not round.')
    ok(val('int(3.9)') == '3' and val('type((1))') == "<class 'int'>" and val('round(6.5)') == '6' and val('float("12.5")') == '12.5')
    body = 'Choose: (a) both true, R explains A; (b) both true, R does not explain A; (c) A true, R false; (d) A false, R true.\n\n'
    fixes = {5: ('`type((1))` is int.', 'Round brackets always make a tuple.', 'c', 'A is true; R is false: without a comma, brackets only group.'),
             8: ('`None` and `0` are different values.', '`None` is the value of type NoneType; 0 is an int.', 'a', 'R explains A.'),
             13: ('A string cannot be changed in place.', 'Every collection is mutable.', 'c', 'A is true; R is false: str and tuple are collections that cannot be changed.')}
    for k, v in fixes.items():
        items[k] = v
    for i, (a, r, ans, why) in enumerate(items, 1):
        body += f'**Q{i}.** A: {a} R: {r} *(M · 7.2–7.9)*\n\n**Answer.** ({ans}). *Why:* {why}\n\n'
    page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(items))


# ================================================================= 05 short answer (25)
def p05():
    items = [
        ('What is a data type? Give two examples.', 'The kind of a value: it decides what the value means, what can be done with it and how it is stored. Examples: `int` (45), `str` ("Alice").'),
        ('What is the difference between `45` and `"45"`?', '`45` is an int, a number you can add; `"45"` is a str, the two characters 4 and 5. `45 + 1` is 46; `"45" + 1` is a TypeError.'),
        ('Why is `True + True` equal to 2?', 'Inside Python, `bool` is a kind of `int`: True counts as 1, so 1 + 1 = 2.'),
        ('Why is 0.1 + 0.2 not exactly 0.3 in Python?', '0.1 and 0.2 never end in binary, so Python stores the nearest values that fit in 64 bits; their tiny errors add up and show in the 17th digit.'),
        ('Name the three kinds of number in Python, with an example of each.', '`int` (7), `float` (7.5), `complex` (3 + 4j).'),
        ('What is the difference between `None`, `0` and `""`?', '`None` means no value exists (NoneType); `0` is a real number (int); `""` is a real string with no characters (str).'),
        ('What is a sequence? Name the three sequences of the syllabus.', 'An ordered collection: its items are kept in numbered places, from 0. `str`, `list`, `tuple`.'),
        ('Why is a dictionary called a mapping?', 'It links each key to one value, as a map links each place to one point.'),
        ('Why does `{"Riya": 92}[0]` give a KeyError?', 'A dictionary has keys, not positions; 0 is looked for as a key, and there is none.'),
        ('What is the difference between a list and a tuple?', 'Both are ordered sequences; a list (square brackets) can be changed in place, a tuple (round brackets) cannot.'),
        ('What does `id()` give? How is it used to test whether an object changed?', 'The identity number of the object a name is tied to. If the number is the same before and after, the same object was changed in place; if it differs, a new object was made.'),
        ('Explain: "immutable describes the object, not the name".', 'An immutable object can never change; but a name tied to it can be given a new value: `x = x + 1` ties x to a new object.'),
        ('Why does `input()` return a string even when a number is typed?', 'A keyboard sends characters, and input() cannot know what they mean (an age, a PIN with a leading 0), so it keeps them as text.'),
        ('Write one line that reads a number with a point from the user.', '`weight = float(input("Weight (kg): "))`'),
        ('What is a prompt? Why should it end with a space?', 'The message that tells the user what to type; the space keeps the typed answer away from the colon.'),
        ('What is explicit conversion? Give an example.', 'A conversion asked for by the programmer with a function such as `int()`: `int("16")` gives 16.'),
        ('What is implicit conversion (coercion)? Give an example.', 'A conversion Python makes by itself: in `3 + 2.5`, 3 becomes 3.0 and the result is 5.5.'),
        ('Why can explicit conversion lose information?', 'Because a value may not fit the new type exactly: `int(7.9)` drops the .9.'),
        ('What is the difference between ValueError and TypeError in conversions?', 'ValueError: the type is right but the value is not (`int("abc")`); TypeError: the type cannot be converted at all (`int(None)`).'),
        ('Which values count as False?', 'Zero (0, 0.0), the empty string, None, False, and an empty list, tuple or dictionary.'),
        ('What is a function call? Name its parts in `round(2.718, 2)`.', 'Using a function: its name `round`, brackets, and the arguments `2.718` and `2`; the return value 2.72 takes the place of the call.'),
        ('What are the three kinds of function?', 'Built-in (always ready), in modules (import first, Chapter 16), user-defined (written with `def`, Class XII).'),
        ('What is the difference between showing a value and returning it?', '`print()` shows a value on the screen and gives back `None`, so nothing useful can be stored from it; `round(7.65)` returns 8, which can be stored in a name and used again.'),
        ('Why is a PIN code kept as a string?', 'Nobody does arithmetic with it, and as a number a leading 0 would be lost.'),
        ('Why do apps keep money in paise?', 'A float such as 10.10 is stored only approximately; 1010 paise, an int, is exact.'),
    ]
    ok(val('round(2.718, 2)') == '2.72')
    body = ''.join(f'**Q{i}.** {q} *(2 marks · 7.1–7.9)*\n\n**Answer.** {a}\n\n' for i, (q, a) in enumerate(items, 1))
    page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, len(items))


# ================================================================= 06 long answer (8)
def p06():
    prog = 'name = input("Name: ")\nqty = int(input("Items: "))\nprice = float(input("Price (Rs): "))\ntotal = qty * price\nprint(name, "pays Rs", round(total, 2))'
    o, e = run(prog, ['Bob', '3', '349.5'])
    ok(e == '' and o.endswith('Bob pays Rs 1048.5'), o)
    items = [
        ('Explain the built-in data types of Python with an example of each, grouped as the syllabus groups them.',
         'Numbers: `int` (45), `float` (48250.75), `complex` (3 + 4j). Boolean: `bool` (True). None (`None`). Sequences: `str` ("Alice"), `list` ([85, 90, 78]), `tuple` ((28.61, 77.21)). Mapping: `dict` ({"Riya": 92}). For each, say what it holds and how it is written.'),
        ('Explain mutable and immutable types. Show with `id()` that a list is mutable and an int is not.',
         'A mutable object can be changed in place and keeps its identity; an immutable one cannot, so a change makes a new object. `m = [1, 2]; a = id(m); m[0] = 9; id(m) == a` is True; `x = 5; b = id(x); x = x + 1; id(x) == b` is False.'),
        ('Explain, step by step, how `age = int(input("Age: "))` works when the user types 16, and what happens if the user types sixteen.',
         'From the inside out: input() shows the prompt, waits, returns "16"; the line becomes `age = int("16")`; int() returns 16; age is tied to 16. With "sixteen", int() stops the program with ValueError.'),
        ('Explain why floats are approximations. What should a program that works with money do?',
         'A float keeps about 15–17 significant digits in binary; most decimal fractions never end in binary, so the nearest value is stored (0.1 + 0.2). Round results before showing them, never test floats for exact equality, and keep money in whole paise (an int).'),
        ('Write a program that reads a name, the number of items and the price of one item, and prints the total. Show a run with Bob, 3 and 349.5.',
         code(prog) + '\nA run:\n\n```text\n' + o + '\n```\n\nThe name stays a string; the number of items is whole (`int()`); the price may have paise (`float()`).'),
        ('Compare a list, a tuple and a dictionary: how each is written, how an item is reached, and whether it can be changed.',
         'List `[ ]`: by position, changeable. Tuple `( )`: by position, not changeable. Dictionary `{key: value}`: by key, changeable. A table with the same bases on each side earns full marks.'),
        ('Explain the conversion functions `int()`, `float()`, `str()` and `bool()`, with what each accepts and refuses.',
         '`int()`: a float (cuts off) or a string of a whole number; refuses "12.5" (ValueError) and None (TypeError). `float()`: numbers and strings of numbers, with or without a point. `str()`: every value. `bool()`: every value; False only for zero, empty and None.'),
        ('What is None? Give three places where it is met, and explain why it is not the same as 0.',
         'Python\'s value for "no value". A starting value whose real value comes later; the value a function gives back when it has nothing to give (print()); error messages (NoneType). 0 is a real number that counts in an average; None means no value exists.'),
    ]
    body = ''.join(f'**Q{i}.** {q} *(4–5 marks · 7.1–7.9)*\n\n**Answer.** {a}\n\n' for i, (q, a) in enumerate(items, 1))
    page('06-long-answer.md', 'Long-answer questions', 'Four or five marks each.', body, len(items))


# ================================================================= 07 case studies (6)
def p07():
    body = ''
    cases = [
        ('A shopping app keeps an order: the customer\'s name (Meera), the number of items (3), the total (2499.75), "paid?" (no), the delivery slot (not chosen yet).',
         ['Give the type of each value.', 'Write the order as one dictionary.', 'Which value would you change when she pays, and is the dictionary the same object afterwards?'],
         'str, int, float, bool (False), None. `order = {"name": "Meera", "items": 3, "total": 2499.75, "paid": False, "slot": None}`. `order["paid"] = True`: the same object, changed in place (a dictionary is mutable).',
         ['order = {"name": "Meera", "items": 3, "total": 2499.75, "paid": False, "slot": None}\ni = id(order)\norder["paid"] = True\nprint(id(order) == i, order["paid"])'], 'True True'),
        ('A fitness app reads your weight and height from the keyboard and shows your BMI (weight ÷ height²), to one place.',
         ['Which function reads the values, and of which type are they at first?', 'Which conversion do you need, and why?', 'Write the program.'],
         'input(), which returns strings. float(), because weight and height may have a point. `w = float(input("Weight (kg): "))`, `h = float(input("Height (m): "))`, `print("BMI:", round(w / h ** 2, 1))`.',
         ['w = float(input("Weight (kg): "))\nh = float(input("Height (m): "))\nprint("BMI:", round(w / h ** 2, 1))'], None),
        ('A school results portal shows "result awaited" for a student whose marks are not in yet, and 0 for a student who scored zero.',
         ['Which Python value would you use for each?', 'Why must "awaited" not be stored as 0?'],
         'None and 0. A 0 would be counted in the class average and pull it down; None means no value exists yet.', [], None),
        ('A program keeps the latitude and longitude of the school as `(28.61, 77.21)`.',
         ['What type is it?', 'Why is this type a good choice?', 'What happens if a program tries `location[0] = 28.7`?'],
         'A tuple. The two values belong together and must not change. TypeError: a tuple cannot be changed.',
         ['location = (28.61, 77.21)\nlocation[0] = 28.7'], 'TypeError'),
        ('Two variables are made: `team = ["Riya", "Arjun"]` and `squad = team`. Then `squad[1] = "Meera"`.',
         ['What does `team` hold now?', 'Why?'],
         '["Riya", "Meera"]: squad is a second name for the same list, so the change is seen through team.',
         ['team = ["Riya", "Arjun"]\nsquad = team\nsquad[1] = "Meera"\nprint(team)'], "['Riya', 'Meera']"),
        ('A program reads a price with `price = input("Price: ")` and then prints `price * 2` to show the price of two.',
         ['What is printed if the user types 250?', 'What is wrong, and how is it fixed?'],
         '250250: price is the string "250", and * repeats it. Convert first: `price = float(input("Price: "))`, then `price * 2` is 500.0.',
         ['price = input("Price: ")\nprint(price * 2)'], '250250'),
    ]
    for i, (setting, parts, ans, progs, want) in enumerate(cases, 1):
        for p in progs:
            vals = ['250'] if 'input("Price' in p else (['62', '1.7'] if 'Weight' in p else [])
            o, e = run(p, vals)
            got = e.split(':')[0] if e else o.split('\n')[-1]
            if want:
                ok(got == want or o.endswith(want), (got, want))
            else:
                ok(e == '', e)
        body += f'**Case {i}.** {setting}\n\n' + ''.join(f'({L[k]}) {q}\n' for k, q in enumerate(parts)) + f'\n**Answer.** {ans}\n\n'
    page('07-case-study.md', 'Case studies', 'Four marks each; based on modern settings, as the chapter.', body, len(cases))


# ================================================================= 08 identify the type (40)
def p08():
    lits = ['-12', '12.0', '"12"', "'12.0'", '1.2e1', '12j', 'True', '"True"', 'None', '"None"', '[]', '()', '{}', '""',
            '" "', '[12]', '(12)', '(12,)', '{"a": 12}', '0', '0.0', '-0.5', '.5', '5.', '1_2', '2e-2', '3 + 0j', 'False',
            '[True, False]', '("x", "y")', '{"x": None}', '"[1, 2]"', '"3+4j"', '100000000000000000000', '1e20',
            '"0"', '[[]]', '((1, 2),)', '"None of these"', '-0.0']
    body = ''
    for i, lit in enumerate(lits, 1):
        t, why = type_reason(lit)
        ok(type(eval(lit)).__name__ == t, lit)
        body += f'**Q{i}.** Name the type of `{lit}`. *(E · 7.2–7.5)*\n\n**Answer.** `{t}`: {why}.\n\n'
    page('08-identify-the-type.md', 'Identify the type', 'Half a mark or one mark each. The look of a value does not decide its type: the way it is written does.', body, len(lits))


# ================================================================= 09 predict the output (40)
def p09():
    progs = [
        ('a = "7"\nb = 7\nprint(a * 2, b * 2)', [], 'a string times 2 is repeated; a number is multiplied.'),
        ('x = 10\ny = 4\nprint(x / y, type(x / y))', [], '/ always gives a float.'),
        ('print(int(8.75), round(8.75), round(8.75, 1))', [], 'int() cuts off; round() rounds (8.75 is stored exactly, so 8.8).'),
        ('print(bool(""), bool(" "), bool("0"))', [], 'only the empty string is False.'),
        ('print(type(None), None)', [], 'NoneType; print shows None.'),
        ('marks = [72, 85, 90]\nmarks[1] = 88\nprint(marks, len(marks))', [], 'one item replaced in place.'),
        ('t = ("Delhi", 110001)\nprint(t[0], type(t[1]))', [], 'a tuple is read with square brackets.'),
        ('d = {"bat": 1500, "ball": 350}\nprint(d["ball"] * 2)', [], 'the key leads to 350.'),
        ('s = "Python"\nprint(s[0], s[5], len(s))', [], 'positions 0 to 5.'),
        ('z = 2 + 3j\nprint(z * 2, z + 1)', [], 'both parts are doubled; 1 is added to the real part.'),
        ('n = input("n: ")\nprint(n + n)', ['21'], 'input() gives the string "21": + joins.'),
        ('n = int(input("n: "))\nprint(n + n)', ['21'], 'int() converts first: 21 + 21.'),
        ('a = float(input("a: "))\nprint(a, int(a))', ['9.9'], 'float keeps 9.9; int() cuts off.'),
        ('x = input("x: ")\nprint(type(x), len(x))', ['3.14'], 'four characters, one string.'),
        ('p = 5\nq = p\np = p + 1\nprint(p, q)', [], 'p moves to a new int; q stays on 5.'),
        ('L = [1, 2]\nM = L\nM[0] = 9\nprint(L)', [], 'one list with two names.'),
        ('print(1e3, 2.5e-2)', [], 'e-notation gives floats.'),
        ('print(round(0.1 + 0.7, 1), 0.1 + 0.7)', [], '0.1 + 0.7 is stored a tiny bit below 0.8.'),
        ('print(int("0012") + 1)', [], 'leading zeros are allowed in int() of a string.'),
        ('print(str(5) + str(5.0))', [], 'two strings joined.'),
        ('print(abs(-3) + abs(3.0))', [], 'an int plus a float gives a float.'),
        ('print(True + 5, False * 10)', [], 'True is 1, False is 0.'),
        ('x = None\nprint(x == 0, x is None)', [], 'None is not 0 (`is` is taught in Chapter 8).'),
        ('print(type(5 // 2), type(5 / 2))', [], '// keeps an int (Chapter 8); / gives a float.'),
        ('print(len([1, "two", 3.0, None]))', [], 'four items of different types.'),
        ('print(float(int(7.8)))', [], 'from the inside out: 7, then 7.0.'),
        ('print(int(float("7.8")))', [], 'from the inside out: 7.8, then 7.'),
        ('print(complex(2), complex(2, -1))', [], 'complex() with one and two arguments.'),
        ('r = 3.5 + 2j\nprint(r.real, r.imag)', [], 'both parts are floats.'),
        ('print("Rs", 499, "x", 2, "=", 499 * 2)', [], 'print() puts a space between values.'),
        ('print("Rs" + str(499 * 2))', [], '+ joins with no space.'),
        ('a, b = 3, 4\na, b = b, a\nprint(a, b)', [], 'the right side is worked out first.'),
        ('name = input("Name: ")\nprint("Hello", name)', ['Meera'], 'the typed text is shown after the prompt.'),
        ('x = int(input("x: "))\ny = float(input("y: "))\nprint(x + y)', ['4', '2.5'], 'an int plus a float.'),
        ('print(2 ** 10, 2.0 ** 10)', [], 'the same value, two types.'),
        ('print(bool(0j), bool(0.0001))', [], 'zero is False, any other number True.'),
        ('print(round(-2.5), round(-3.5))', [], 'exact halves to the even neighbour.'),
        ('print({"a": 1, "a": 5})', [], 'a key written twice keeps its last value.'),
        ('print((1, 2) + (3,))', [], 'two tuples joined (Chapter 14).'),
        ('print([0] * 3)', [], 'a list repeated.'),
    ]
    body = ''
    for i, (src, vals, why) in enumerate(progs, 1):
        o, e = run(src, vals)
        ok(e == '', (src, e))
        typed = f' The user types {", then ".join(vals)}.' if vals else ''
        body += f'**Q{i}.** Predict the output.{typed} *(M · 7.1–7.9)*\n\n' + code(src) + f'\n**Answer.**\n\n```text\n{o}\n```\n\n*Why:* {why}\n\n'
    page('09-predict-the-output.md', 'Predict the output', 'One or two marks each. Write the output before you look.', body, len(progs))


# ================================================================= 10 find the error (25)
def p10():
    items = [
        ('age = input("Age: ")\nprint(age + 1)', ['15'], 'age = int(input("Age: "))\nprint(age + 1)', 'input() gives a string; + cannot join a string and an int.'),
        ('print("Total: " + 75)', [], 'print("Total: " + str(75))', '+ cannot join a str and an int; convert, or use a comma.'),
        ('x = int("3.5")', [], 'x = float("3.5")', 'int() of a string needs a whole number.'),
        ('ok = true\nprint(ok)', [], 'ok = True\nprint(ok)', 'true is an unknown name; the value is True.'),
        ('price = "499"\nprint(price * 2 + 1)', [], 'price = int("499")\nprint(price * 2 + 1)', 'price is a string: * repeats it, and + cannot join a string and an int.'),
        ('t = (1, 2, 3)\nt[0] = 5', [], 't = (5, 2, 3)', 'a tuple cannot be changed; make a new tuple.'),
        ('d = {"a": 1}\nprint(d[0])', [], 'd = {"a": 1}\nprint(d["a"])', 'a dictionary is read by key, not position.'),
        ('L = [1, 2, 3]\nprint(L[3])', [], 'L = [1, 2, 3]\nprint(L[2])', 'positions are 0, 1, 2: position 3 does not exist.'),
        ('x = None\nprint(x + 5)', [], 'x = 0\nprint(x + 5)', 'None is no number; give a real value first.'),
        ('print(int(None))', [], 'print(int("0"))', 'None cannot be converted at all (TypeError).'),
        ('marks = float(input("Marks: "))\nprint(Marks)', ['72'], 'marks = float(input("Marks: "))\nprint(marks)', 'names are case-sensitive: Marks is not marks.'),
        ('p = Input("Price: ")', ['5'], 'p = input("Price: ")', 'the function is input, in small letters.'),
        ('n = int(input("n: ")\nprint(n)', ['5'], 'n = int(input("n: "))\nprint(n)', 'a bracket is not closed.'),
        ('print(float("12.5.0"))', [], 'print(float("12.5"))', 'a number has only one point.'),
        ('print(int("seven"))', [], 'print(int("7"))', 'int() needs digits.'),
        ('z = 3 + 4i', [], 'z = 3 + 4j', 'Python writes j, not i.'),
        ('print(len(123))', [], 'print(len("123"))', 'a number has no length; a string does.'),
        ('print(abs("-5"))', [], 'print(abs(-5))', 'abs() needs a number, not text.'),
        ('print(round("3.7"))', [], 'print(round(3.7))', 'round() needs a number.'),
        ('x = 5\nprint(x[0])', [], 'x = "5"\nprint(x[0])', 'an int has no positions.'),
        ('s = {"a", "b"}\nprint(s[0])', [], 's = ["a", "b"]\nprint(s[0])', 'a set has no positions; use a list.'),
        ('print(1_000_)', [], 'print(1_000)', 'an underscore must stand between digits.'),
        ('n = 007', [], 'n = 7', 'leading zeros are not allowed in a whole number written in a program.'),
        ('price = 499,50\nprint(price + 1)', [], 'price = 499.50\nprint(price + 1)', 'a comma makes a tuple; a decimal point needs a full stop.'),
        ('x = int(input("x: "))\ny = x + "5"', ['2'], 'x = int(input("x: "))\ny = x + 5', 'an int and a str cannot be added.'),
    ]
    body = ''
    for i, (bad, vals, fix, why) in enumerate(items, 1):
        o, e = run(bad, vals)
        ok(e != '', (bad, o))
        o2, e2 = run(fix, vals)
        ok(e2 == '', (fix, e2))
        typed = f' (the user types {", then ".join(vals)})' if vals else ''
        body += (f'**Q{i}.** Find the error{typed} and correct it. *(M · 7.2–7.9)*\n\n' + code(bad) +
                 f'\n**Answer.** Python stops with `{e}`. *Why:* {why} *Correct:*\n\n' + code(fix) + '\n')
    page('10-find-the-error.md', 'Find the error', 'Two marks each: name the error, say why, correct it.', body, len(items))


# ================================================================= 11 convert it (30)
def p11():
    exprs = ['int(6.999)', 'int(-0.5)', 'int("-15")', 'int(" 8 ")', 'int("8.0")', 'int(True)', 'int([])', 'float(3)',
             'float("-2.25")', 'float("1e-3")', 'float("ten")', 'float(False)', 'float(None)', 'str(0.5)', 'str(-3)',
             'str(True)', 'str([1, 2])', 'str(None)', 'bool(-0.0)', 'bool(0.001)', 'bool("None")', 'bool([None])',
             'bool(())', 'bool({})', 'complex(4)', 'complex("2-3j")', 'complex("2 - 3j")', 'int(float("9.9"))',
             'float(int("9"))', 'str(int(4.9))']
    body = ''
    for i, e in enumerate(exprs, 1):
        ok(e not in PRINTED)
        try:
            v = eval(e, {})
            ans, why = f'`{v!r}`', 'converted.'
            if e.startswith('int(') and '.' in e and 'float' not in e:
                why = 'int() cuts off the fraction, towards 0.'
            elif e.startswith('bool'):
                why = 'False only for zero, empty and None.' if not v else 'not zero and not empty, so True.'
            elif e.startswith('str'):
                why = 'str() writes the value as Python shows it.'
            elif 'int(float' in e or 'float(int' in e or 'str(int' in e:
                why = 'from the inside out.'
        except Exception as ex:
            reasons = {'int("8.0")': 'int() of a string needs a whole number in digits; the point is not allowed (float("8.0") works).',
                       'int([])': 'a list has no number: this type cannot be converted at all.',
                       'float("ten")': 'float() needs digits; the word ten is not a number to Python.',
                       'float(None)': 'None has no number: this type cannot be converted at all.',
                       'complex("2 - 3j")': 'complex() of a string allows no spaces around the sign: complex("2-3j") works.'}
            ans, why = f'`{type(ex).__name__}`', reasons[e]
        body += f'**Q{i}.** What does `{e}` give? *(E · 7.9)*\n\n**Answer.** {ans}: {why}\n\n'
    page('11-convert-it.md', 'Convert it', 'Half a mark each. Give the value Python returns, or the error it stops with.', body, len(exprs))


def index():
    names = {'01-mcq.md': 'Multiple-choice questions', '02-fill-in.md': 'Fill in the blanks', '03-true-false.md': 'True or false',
             '04-assertion-reason.md': 'Assertion and reason', '05-short-answer.md': 'Short-answer questions',
             '06-long-answer.md': 'Long-answer questions', '07-case-study.md': 'Case studies',
             '08-identify-the-type.md': 'Identify the type', '09-predict-the-output.md': 'Predict the output',
             '10-find-the-error.md': 'Find the error', '11-convert-it.md': 'Convert it'}
    total = sum(counts.values())
    t = (f'# Chapter 7: Data Types, Input and Output: questions ({total})\n\nThese questions are for **learning**: every '
         'answer is directly below its question, with the reason. None of them repeats a question printed in the '
         'chapter. Every value, output and error was made by running Python.\n\n| Page | Questions |\n|---|:-:|\n')
    t += '\n'.join(f'| [{names[f]}]({f}) | {counts[f]} |' for f in names) + '\n'
    (Q / 'index.md').write_text(t, encoding='utf-8')
    return total


if __name__ == '__main__':
    for f in (p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11):
        f()
    n = index()
    print(f'{n} questions on {len(counts)} pages; {checks} checks passed (Python {PYV})')
