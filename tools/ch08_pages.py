"""Chapter 8 online pages (1 Dec 2026; online plan ch08-online-plan-v4-1.md, O1-O14 approved; benchmark BM7-BM12).
  index.md                  O1  every page of the chapter (QR 0801); for teachers, the chapter in NCERT's order
  more-8-2-arithmetic.md    O3  the lift in colour; other names; // and % with floats and negative divisors; bitwise (0803)
  more-8-3-relational.md    O4  strings compared, more; 20 drills; comparing across types; floats with a tolerance (0804)
  more-8-4-logical.md       O5  and/or with any values; `not a == b`; short-circuit drills; evaluate in steps (0805)
  more-8-6-identity.md      O6  `is` and `==` together; equal values that are separate objects; type(x) is int (0806)
  more-8-7-precedence.md    O8  the full precedence table; kinds of expression and atoms; type promotion; divmod() (0808)
  practise-and-revise.md    O14 the end-of-chapter page (0810)
Every output, error and value is made by running Python here (a fresh interpreter for each program); every step list is
made by the chapter's stepper (01-all-chapters-of-cbse-11/ch08-.../tools/stepper_v2.py) and checked against Python.
19 Dec 2026, book v11 (plan ch08-online-plan-v11-1.md, O-A to O-I approved): new more-8-1-operators.md (QR 0811) and
more-8-5-augmented.md (0812); every section page labelled as its printed "Online for 8.x" paragraph names its items
(rule 6.43), with the counts the paragraphs give; W1-W3 on the 8.2, 8.4 and 8.8 pages; revise-exam-bytes.md (the four
Exam Bytes of v11); the index with the section pages first; at the end every printed paragraph is checked against its page.
Run from the repository root:  py -3.12 -X utf8 tools/ch08_pages.py"""
import ast
import importlib.util
import io
import re
import shutil
import subprocess
import tokenize
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions'
PYV = sys.version.split()[0]
CHD = PROJECT / '01-all-chapters-of-cbse-11' / 'ch08-operators-and-expressions'
V11 = (CHD / 'ch08-operators-and-expressions-v11.md').read_text(encoding='utf-8')
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch08'
_s = importlib.util.spec_from_file_location(
    'stepper_v2', PROJECT / '01-all-chapters-of-cbse-11' / 'ch08-operators-and-expressions' / 'tools' / 'stepper_v2.py')
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)
checks = 0


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 8 · {label}. {intro}*\n\n'


def write(name, text):
    (D / name).write_text(text + FOOT, encoding='utf-8')
    print('wrote', name)


def run_script(src, stdin=''):
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], capture_output=True, text=True,
                       encoding='utf-8', input=stdin)
    err = r.stderr.strip().splitlines()
    return r.stdout, (err[-1] if err else '')


def code(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


def run_block(src, stdin=''):
    out, err = run_script(src, stdin)
    ok(err == '', f'{src!r} gave {err}')
    return code(src) + '\n*Output:*\n\n' + code(out, 'text'), out


def shell(lines):
    """A shell session: each line evaluated in one namespace, its repr (or the error's last line) shown under it."""
    ns, out = {}, []
    for ln in lines:
        out.append('>>> ' + ln)
        try:
            v = eval(compile(ln, '<shell>', 'eval'), ns)
            if v is not None:
                out.append(repr(v))
        except SyntaxError:
            try:
                exec(compile(ln, '<shell>', 'exec'), ns)
            except SyntaxError as e:
                out.append(f'SyntaxError: {e.msg}')
        except Exception as e:  # noqa: BLE001
            out.append(f'{type(e).__name__}: {e}')
    return code('\n'.join(out), 'pycon')


def steps_md(expr):
    seq = S.steps(expr)
    ok(eval(seq[-1]) == eval(expr), expr)
    lines = [f'`{expr}`']
    for k, s in enumerate(seq, 1):
        lines.append(f'{k}. `{s}`')
    return '\n'.join(lines[:1]) + '\n\n' + '\n'.join(lines[1:]) + '\n'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


FOOT = f'\n---\n\n*Every output on this page was made by running Python {PYV}.*\n'
LIFT = '../../assets/images/ch08/c08-lift-colour.png'


# ================================================================ O3: 8.2
def page_82():
    t = head('Online for 8.2: arithmetic operators', 'section 8.2', 'Five items for the section on arithmetic operators: the lift in colour, other names, `//` and `%` with floats, a negative divisor, and the bitwise operators.')
    t += book_picture('c08-w1-floor-mod-v10-2.png', '17 // 5 and 17 % 5: 17 shirts packed 5 to a box give 3 full boxes and 2 shirts left over', 480)
    if (ROOT / 'book' / 'assets' / 'images' / 'ch08' / 'c08-lift-colour.png').exists():
        t += ('## See it: The lift in colour\n\n'
              f'![The lift with basements: // goes down to the floor at or below the exact answer]({LIFT}){{ width="560" }}\n\n'
              '**Reading the picture.** The exact answer of −7 ÷ 2 is −3.5, between basement 3 and basement 4. `//` always takes '
              'the lift **down** to the floor at or below the exact answer, so `-7 // 2` is −4. For 3.5 the floor below is 3, so '
              'for positive numbers nothing looks strange.\n\n')
    t += ('## Explained: Other names of the operators\n\nBooks and papers use more than one name for some operators. All are right.\n\n'
          '| Operator | Name in this book | Other names |\n|:-:|---|---|\n'
          '| `+` | addition | (joins two strings: concatenation) |\n| `-` | subtraction | (unary minus: negation) |\n'
          '| `*` | multiplication | (repeats a string: replication) |\n| `/` | division | true division |\n'
          '| `//` | floor division | integer division |\n| `%` | modulus | modulo, remainder |\n'
          '| `**` | exponent | exponentiation, power |\n\n')
    t += ('## Explained: `//` and `%` with floats\n\nIf either operand is a `float`, `//` and `%` give a `float`. The floor and the remainder '
          'work as with whole numbers.\n\n')
    t += shell(['7.0 // 2', '7.5 % 2', '-7.5 // 2', '7.2 % 3'])
    ok(7.0 // 2 == 3.0 and 7.5 % 2 == 1.5 and -7.5 // 2 == -4.0 and 7.2 % 3 != 1.2)
    t += ('\nThe last answer is not exactly 1.2: 7.2 cannot be stored exactly in binary, so a tiny error shows (section 7.3). '
          'Round such a result before you show it.\n\n')
    t += ('## Explained: A negative divisor\n\nOne rule always holds: `a == (a // b) * b + a % b`. `//` goes down; the '
          'remainder is what is left, and it **takes the sign of the divisor** `b`.\n\n')
    t += shell(['7 // -2', '7 % -2', '-7 // -2', '-7 % -2'])
    for a, b in [(7, -2), (-7, -2), (7, 2), (-7, 2), (29, -6)]:
        ok(a == (a // b) * b + a % b and (a % b == 0 or (a % b > 0) == (b > 0)), (a, b))
    t += ('\nFor 7 and −2: the exact answer is −3.5, so `7 // -2` goes down to −4; then (−4) × (−2) is 8, and 7 is 1 less '
          'than 8, so `7 % -2` is −1. C and Java give 1 here, because they cut towards 0 (section 8.2 of the book).\n\n')
    t += ('## Beyond the syllabus: Bitwise operators *(sometimes asked in older papers)*\n\n'
          'These operators work on the **bits** of whole numbers, one pair of bits at a time: the gates of Chapter 3 on the '
          'binary numbers of Chapter 4. `bin()` shows a number in binary.\n\n'
          '| Operator | Name | Each pair of bits gives 1 when | Example | Value |\n|:-:|---|---|---|:-:|\n')
    rows = [('&', 'AND', 'both bits are 1', '13 & 12'), ('|', 'OR', 'at least one bit is 1', '13 | 12'),
            ('^', 'XOR', 'the bits differ', '13 ^ 12')]
    for op, name, rule, ex in rows:
        t += f'| `{op}` | {name} | {rule} | `{ex}` | {eval(ex)} |\n'
    t += (f'| `~` | NOT (complement) | the bit is 0 (all bits turned over) | `~12` | {~12} |\n'
          f'| `<<` | shift left | (moves every bit left: × 2 for each place) | `5 << 1` | {5 << 1} |\n'
          f'| `>>` | shift right | (moves every bit right: // 2 for each place) | `20 >> 2` | {20 >> 2} |\n\n')
    ok((13 & 12, 13 | 12, 13 ^ 12, ~12, 5 << 1, 20 >> 2) == (12, 13, 1, -13, 10, 5))
    t += ('**Working `13 & 12` in binary.** 13 is `1101` and 12 is `1100`. Pair by pair: 1 & 1 = 1, 1 & 1 = 1, 0 & 0 = 0, '
          '1 & 0 = 0, so the answer is `1100`, which is 12.\n\n')
    t += shell(['bin(13)', 'bin(12)', 'bin(13 & 12)', 'bin(13 ^ 12)', '~8'])
    ok(~8 == -9 and all(~x == -x - 1 for x in range(-50, 50)))
    t += ('\nWhy is `~8` −9? Python keeps negative numbers in two\'s complement, and turning over every bit of `x` always '
          'gives `-x - 1`. Remember the rule: **`~x` is `-x - 1`**.\n\n'
          '**The trap:** `^` is XOR, not power: `2 ^ 3` is 1. Power is `**` (section 8.2 of the book).\n')
    write('more-8-2-arithmetic.md', t)


# ================================================================ O4: 8.3
def page_83():
    t = head('Online for 8.3: relational operators', 'section 8.3', 'Four items for the section on relational operators: how strings are compared, twenty drills, values of different types, and floats with a tolerance.')
    t += ('## Explained: How strings are compared\n\nPython compares two strings character by character, from the left, by the **code** of '
          'each character (Chapter 4); the first difference decides. `ord()` gives a character\'s code (Chapter 12 uses it '
          'more).\n\n| Character | `\' \'` (space) | `0` | `9` | `A` | `Z` | `a` | `z` |\n|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n'
          '| Code | ' + ' | '.join(str(ord(c)) for c in ' 09AZaz') + ' |\n\n'
          'So: a space comes before every digit and letter; digits come before capitals; capitals come before small letters. '
          'And a string that is the start of a longer one is the smaller: `"app" < "apple"`.\n\n')
    t += code_table()
    t += shell(['"Hello" <= "hello"', '"ABC" < "abc"', '" apple" < "apple"', '"app" < "apple"', '"10" < "9"', 'ord(" ")'])
    ok(("Hello" <= "hello") and ("ABC" < "abc") and (" apple" < "apple") and ("app" < "apple") and ("10" < "9"))
    t += '\n## Practice: Twenty drills (decided by Python)\n\nCover the answer, decide, then check.\n\n| No. | Expression | Value | Why |\n|:-:|---|:-:|---|\n'
    drills = [('"cat" < "dog"', 'c (99) comes before d (100)'), ('"Cat" < "cat"', 'C (67) comes before c (99)'),
              ('"cat" < "Dog"', 'c (99) does not come before D (68)'), ('"zebra" > "Zebra"', 'z (122) is after Z (90)'),
              ('"apple" == "apple "', 'the second has a space at the end'), ('"5" > "45"', '5 (53) is after 4 (52)'),
              ('"2024" < "2025"', 'the first difference: 4 before 5'), ('"Riya" < "Rohit"', 'i (105) before o (111)'),
              ('"abc" < "abcd"', 'the start of a longer string is smaller'), ('"" < "a"', 'the empty string is the smallest'),
              ('"A1" < "A2"', '1 (49) before 2 (50)'), ('"a" < "B"', 'a (97) is after B (66)'),
              ('"Ram" != "ram"', 'R and r differ'), ('"9" < "10"', '9 (57) is after 1 (49)'),
              ('"x" > "X"', 'x (120) is after X (88)'), ('"Hi!" < "Hi?"', '! (33) before ? (63)'),
              ('"   " < "a"', 'a space (32) before a (97)'), ('"Mango" >= "Mango"', 'equal strings: >= is True'),
              ('"b" > "abc"', 'b (98) is after a (97); the length does not matter'), ('"Z" < "a"', 'Z (90) before a (97)')]
    for k, (e, why) in enumerate(drills, 1):
        v = eval(e)
        t += f'| {k} | `{e}` | `{v}` | {why} |\n'
        ok(isinstance(v, bool))
    t += ('\n## Explained: Values of different types\n\nNumbers of different types compare by value; a string and a number '
          'are never equal, and `<` between them is an error.\n\n')
    t += shell(['3 == 3.0', 'True == 1', '"3" == 3', '"3" < 3'])
    ok(3 == 3.0 and True == 1 and "3" != 3)  # noqa: E712
    t += ('\n## Explained: Comparing floats with a tolerance\n\n`0.1 + 0.2 == 0.3` is `False` (section 7.3). Ask instead whether the two '
          'values are closer than a small tolerance:\n\n')
    blk, out = run_block('a = 0.1 + 0.2\nprint(a == 0.3)\nprint(abs(a - 0.3) < 0.000001)')
    ok(out.split() == ['False', 'True'])
    t += blk + ('\n`abs()` is needed so that the test asks how far apart the values are, whichever is larger. (Chapter 16 shows '
                '`math.isclose()`, which does the same.)\n')
    write('more-8-3-relational.md', t)


# ================================================================ O5: 8.4
def page_84():
    t = head('Online for 8.4: logical operators', 'section 8.4', 'Four items for the section on logical operators: `and` and `or` with any values, `not` and comparisons, short-circuit drills, and evaluating in steps.')
    t += book_picture('c08-w2-or-and-v10-2.png', '1 or 0 and 1: and first; at each step the operand that decides is given back', 720)
    t += ('## Practice: `and` and `or` with any values\n\n`and` gives back the first operand that counts as false, or the last one; `or` '
          'gives back the first operand that counts as true, or the last one. Only `not` always gives a `bool`.\n\n'
          '| Expression | Value | Why |\n|---|:-:|---|\n')
    rows = [('0 and 5', '0 counts as false: `and` stops and gives it back'), ('5 and 0', '5 counts as true: `and` gives its right side'),
            ('5 and 7', 'both count as true: the last one'), ('0 or 5', '0 counts as false: `or` gives its right side'),
            ('5 or 0', '5 counts as true: `or` stops and gives it back'), ('"" or "Guest"', 'the empty string counts as false'),
            ('[] or [0]', '`[]` is empty, so false; `[0]` has one item, so true'), ('None or 0', 'both count as false: the last one'),
            ('not 5', '`not` always gives a bool'), ('not ""', 'the empty string counts as false, so `not` gives True')]
    for e, why in rows:
        t += f'| `{e}` | `{eval(e)!r}` | {why} |\n'
    t += ('\n## Explained: `not` and comparisons\n\n`not` is weaker than every comparison, so `not a == b` means `not (a == b)`. But `not` '
          'cannot stand on the right of `==` without brackets: `a == not b` is a `SyntaxError`; write `a == (not b)`.\n\n')
    t += shell(['a, b = 3, 4', 'not a == b', 'a == not b', 'a == (not b)'])
    a, b = 3, 4
    ok((not a == b) is True and (a == (not b)) is False)
    try:
        compile('a == not b', 'x', 'eval')
        ok(False, 'a == not b compiled')
    except SyntaxError:
        ok(True)
    t += ('\n## Practice: Short-circuit drills\n\nWhich lines stop with an error? The right side of `and` is worked out only when the '
          'left side is true; the right side of `or` only when the left side is false.\n\n| Expression | Result |\n|---|---|\n')
    for e in ['0 and 1 / 0', '1 or 1 / 0', '1 and 1 / 0', '0 or 1 / 0', '1 / 0 or 1']:
        try:
            r = f'`{eval(e)!r}` (the division is never done)'
        except ZeroDivisionError:
            r = '`ZeroDivisionError` (the division is worked out)'
        t += f'| `{e}` | {r} |\n'
    t += ('\n## Practice: Evaluating in steps\n\nEach of the four long expressions below is worked out one operator at a time, in Python\'s own order, '
          'as in section 8.7 of the book. Try it first, then compare.\n\n')
    for e in ['(5 < 10) and (10 < 5) or (3 < 18) and not 8 < 18', '7 and not 7 or 0', 'not (3 > 1) or 2 == 2',
              '5 > 3 and 2 ** 3 == 8']:
        t += steps_md(e) + '\n'
    write('more-8-4-logical.md', t)


# ================================================================ O6: 8.6
def page_86():
    t = head('Online for 8.6: identity and membership', 'section 8.6', 'Four items for the section on identity and membership: `is` and `==` together, equal values that are separate objects, when `is` is right, and `in` with each collection.')
    t += ('## Explained: `is` and `==` together\n\n`a is b` asks whether `a` and `b` are tied to **one** object; `a == b` asks whether their '
          'values are **equal**. One object always has one value, so **if `a is b` is True, then `a == b` is True**. The other '
          'way round is not always so: two separate objects can hold equal values.\n\n')
    blk, out = run_block('a = [499, 999]\nb = a\nc = [499, 999]\nprint(a is b, a == b)\nprint(a is c, a == c)')
    ok(out.split() == ['True', 'True', 'False', 'True'])
    t += blk
    t += ('\n## Explained: Equal values that are separate objects\n\nWhen does Python make two separate objects for equal values? Often '
          'for values that arrive while the program runs: text typed at `input()`, and numbers made from it. Here the user '
          'types the same text twice, and the same number twice:\n\n')
    src = ('s1 = input("First: ")\ns2 = input("Second: ")\nprint(s1 == s2, s1 is s2)\n'
           'n1 = int(input("Number: "))\nn2 = int(input("Number again: "))\nprint(n1 == n2, n1 is n2)')
    out, err = run_script(src, 'hello world\nhello world\n100000\n100000\n')
    ok(err == '' and [ln.split()[-2:] for ln in out.strip().split('\n')] == [['True', 'False'], ['True', 'False']], out)
    shown = out.replace('First: ', 'First: hello world\n').replace('Second: ', 'Second: hello world\n') \
               .replace('Number: ', 'Number: 100000\n').replace('Number again: ', 'Number again: 100000\n')
    t += code(src) + '\n*A run (the typed values are shown after the prompts):*\n\n' + code(shown, 'text')
    t += ('\nThe values are equal, so `==` says `True`; but each `input()` made a new object, so `is` says `False`. Whether two '
          'equal numbers or strings are one object depends on how Python stores them, and it can change from one program, or '
          'one version of Python, to another. That is why the book says: **compare values with `==`**.\n\n'
          '## Explained: When `is` is right\n\n- With `None`: there is only one `None`, so `x is None` is the clear question (Python\'s '
          'style guide asks for it).\n- With types: `type(x) is int` asks whether `x` is an `int`.\n- When you really mean '
          '"the same object", as with two names on one list (Chapter 13).\n\n')
    t += shell(['price = 499.0', 'type(price) is float', 'type(price) is int', 'coupon = None', 'coupon is None'])
    t += ('\n## Practice: `in` with each collection\n\nFor a list or a tuple, `in` asks whether a value is equal to one of the items; for a '
          'string, whether a piece of text appears in it; for a dictionary, whether a **key** is there (Chapter 15).\n\n')
    t += shell(['"M" in ["S", "M", "L"]', '"ya" in "Riya"', '2 in (1, 2, 3)', 'd = {"name": "Alice", "sales": 45}',
                '"name" in d', '"Alice" in d'])
    ok("name" in {"name": 1} and "Alice" not in {"name": "Alice"})
    write('more-8-6-identity.md', t)


# ================================================================ O8: 8.7
def page_87():
    t = head('Online for 8.7: precedence and evaluation', 'section 8.7', 'Five items for the section on precedence: the full table, kinds of expression, type promotion, `divmod()`, and the Expression stepper.')
    t += ('## Explained: The full precedence table\n\nThe book\'s Table 8.7 has the operators of the syllabus. Here they are with the bitwise '
          'operators (section 8.2 online) in their places, from Python\'s own reference, highest first.\n\n'
          '| Level | Operators | Groups |\n|:-:|---|---|\n'
          '| 1 | `( )` brackets | |\n| 2 | `**` | from the **right** |\n| 3 | unary `+x`, `-x`, `~x` | |\n'
          '| 4 | `*`  `/`  `//`  `%` | from the left |\n| 5 | `+`  `-` | from the left |\n| 6 | `<<`  `>>` | from the left |\n'
          '| 7 | `&` | from the left |\n| 8 | `^` | from the left |\n| 9 | `\\|` | from the left |\n'
          '| 10 | `<` `>` `<=` `>=` `==` `!=` `is` `is not` `in` `not in` | a **chain**: `a < b < c` means `a < b and b < c` |\n'
          '| 11 | `not` | |\n| 12 | `and` | from the left |\n| 13 | `or` | from the left |\n\n'
          'Some books list `is` and `in` on separate levels below the comparisons, and `=` as a level of its own. In Python they '
          'share one level, and `=` is not an operator inside an expression: it makes a statement.\n\n')
    t += shell(['-2 ** 2', '2 ** -1', '1 + 2 << 1', '5 & 3 == 1'])
    ok(-2 ** 2 == -4 and 2 ** -1 == 0.5 and (1 + 2 << 1) == 6 and (5 & 3 == 1) is ((5 & 3) == 1) is True)
    t += ('\nRead them with the table: `-2 ** 2` is `-(2 ** 2)`, because `**` is stronger than the unary minus; `1 + 2 << 1` '
          'is `(1 + 2) << 1`; and `&` is stronger than `==`, so `5 & 3 == 1` means `(5 & 3) == 1`. When in doubt, write '
          'brackets.\n\n')
    t += ('## Explained: Kinds of expression\n\nAn expression is named after its operators. The smallest parts are **atoms**: names, '
          'literals, and values in brackets.\n\n| Kind | Example | Its value |\n|---|---|---|\n')
    ns = {'price': 499.0, 'qty': 2, 'total': 1500, 'member': False}
    for kind, e in [('Arithmetic', 'price * qty'), ('Relational', 'total > 999'), ('Logical', 'total > 999 and member'),
                    ('String', '"Size " + "M"'), ('Compound', 'price * qty > 999 or member'), ('An atom alone', 'total')]:
        t += f'| {kind} | `{e}` | `{eval(e, ns)!r}` |\n'
    t += '\n(with `price = 499.0`, `qty = 2`, `total = 1500`, `member = False`)\n\n'
    t += ('## Explained: Type promotion\n\nWhen two numbers of different types meet, the narrower one is converted to the wider: '
          '`bool` → `int` → `float` → `complex`. Nothing is lost.\n\n')
    t += shell(['True + 2', '2 + 0.5', '0.5 + 2j', 'type(True + 2.5)'])
    ok(True + 2 == 3 and type(True + 2.5) is float and type(0.5 + 2j) is complex)
    t += ('\n## Sometimes asked: `divmod()`, both answers at once\n\n`divmod(a, b)` gives the quotient and the remainder '
          'together, as a pair in round brackets (a tuple, Chapter 14): `(a // b, a % b)`.\n\n')
    t += shell(['divmod(29, 6)', 'divmod(-7, 2)', 'overs, balls = divmod(125, 6)', 'overs', 'balls'])
    ok(divmod(29, 6) == (4, 5) and divmod(-7, 2) == (-4, 1) and divmod(125, 6) == (20, 5))
    t += ('\n## See it: Try any expression\n\nThe [Expression stepper](see-it-expression-stepper.md) works out any expression of this '
          'chapter one step at a time.\n')
    write('more-8-7-precedence.md', t)


# ================================================================ 19 Dec 2026, book v11: helpers
def book_picture(name, alt, width):
    """A figure of the book, shown larger on its section page (a line drawing, at about 1.5 times its print size)."""
    src = CHD / 'images' / name
    ok(src.exists(), name)
    IMG.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, IMG / name)
    return (f'*The book\'s picture for this section, larger:*\n\n'
            f'![{alt}](../../assets/images/ch08/{name}){{ width="{width}" }}\n\n')


def code_table():
    """Every character from the space (32) to z (122) with its code, in three pairs of columns (rule 6.43: the 8.3
    paragraph promises "the code of every character from the space to z")."""
    chars = [chr(c) for c in range(32, 123)]
    ok(len(chars) == 91 and chars[0] == ' ' and chars[-1] == 'z')

    def show(c):
        if c == ' ':
            return '(space)'
        if c == '|':
            return '`\\|`'
        if c == '`':
            return '`` ` ``'
        return f'`{c}`'
    cols = 3
    rows = -(-len(chars) // cols)
    t = ('**Every code from the space to `z`.** Read down each pair of columns. The smaller code comes first in a '
         'comparison, so `"#" < "A"` and `"Z" < "_" < "a"`.\n\n'
         + '| ' + ' | '.join(['Char', 'Code'] * cols) + ' |\n|' + '|'.join([':-:'] * (2 * cols)) + '|\n')
    for r in range(rows):
        cells = []
        for k in range(cols):
            i = k * rows + r
            cells += [show(chars[i]), str(ord(chars[i]))] if i < len(chars) else ['', '']
        t += '| ' + ' | '.join(cells) + ' |\n'
    ok(("#" < "A") and ("Z" < "_" < "a"))
    return t + '\n'


def fold(title, lines):
    return f'??? note "{title}"\n\n' + ''.join(f'    {ln}\n' for ln in lines) + '\n'


# ================================================================ v11 O-A: 8.1 (QR 0811)
FAMILY = {ast.Add: 'Arithmetic', ast.Sub: 'Arithmetic', ast.Mult: 'Arithmetic', ast.Div: 'Arithmetic',
          ast.FloorDiv: 'Arithmetic', ast.Mod: 'Arithmetic', ast.Pow: 'Arithmetic',
          ast.Lt: 'Relational', ast.Gt: 'Relational', ast.LtE: 'Relational', ast.GtE: 'Relational', ast.Eq: 'Relational',
          ast.NotEq: 'Relational', ast.And: 'Logical', ast.Or: 'Logical', ast.Not: 'Logical',
          ast.Is: 'Identity', ast.IsNot: 'Identity', ast.In: 'Membership', ast.NotIn: 'Membership'}
FSEC = {'Arithmetic': '8.2', 'Relational': '8.3', 'Logical': '8.4', 'Assignment': '8.5', 'Identity': '8.6', 'Membership': '8.6'}


def family_of(line):
    """The family of the one operator of a checkout line, decided from Python's own parse of the line."""
    st = ast.parse(line).body[0]
    if isinstance(st, (ast.Assign, ast.AugAssign)):
        ok(not any(isinstance(n, (ast.BinOp, ast.Compare, ast.BoolOp, ast.UnaryOp)) for n in ast.walk(st)), line)
        return 'Assignment'
    e = st.value
    ops = [n for n in ast.walk(e) if isinstance(n, (ast.BinOp, ast.Compare, ast.BoolOp, ast.UnaryOp))]
    ok(len(ops) == 1, line)
    n = ops[0]
    op = n.op if isinstance(n, (ast.BinOp, ast.BoolOp, ast.UnaryOp)) else n.ops[0]
    return FAMILY[type(op)]


def page_81():
    t = head('Online for 8.1: operators and operands', 'section 8.1',
             'Three items for the section on operators and operands: name the family, unary or binary, and expression or not.')
    lines = [('price * qty', '*'), ('total - discount', '-'), ('bill / 2', '/'), ('items // 3', '//'), ('qty % 3', '%'),
             ('side ** 2', '**'), ('total > 999', '>'), ('qty <= 5', '<='), ('size == "M"', '=='), ('stock != 0', '!='),
             ('member and paid', 'and'), ('cash or card', 'or'), ('not paid', 'not'), ('total += price', '+='),
             ('stock -= 1', '-='), ('bill = 0', '='), ('coupon is None', 'is'), ('coupon is not None', 'is not'),
             ('"M" in sizes', 'in'), ('"L" not in sizes', 'not in')]
    ok(len(lines) == 20)
    fams = [family_of(ln) for ln, _ in lines]
    ok(sorted(set(fams)) == sorted(FSEC), set(fams))
    t += ('## Practice: Name the family\n\nEach line below is part of the checkout program of the book. Name the family of '
          'its operator (Table 8.2 of the book: arithmetic, relational, logical, assignment, identity, membership). '
          'Decide all twenty first, then open the answers; each answer was decided from Python\'s own reading of the '
          'line.\n\n')
    t += ''.join(f'{k}. `{ln}`: the operator `{op}`\n' for k, (ln, op) in enumerate(lines, 1)) + '\n'
    t += fold('Answers', [f'{k}. `{op}`: {f} (section {FSEC[f]})' for k, ((ln, op), f) in enumerate(zip(lines, fams), 1)])
    counts = {f: fams.count(f) for f in FSEC}
    t += ('In the twenty lines: ' + ', '.join(f'{v} {k.lower()}' for k, v in counts.items()) + '. `is not` and `not in` '
          'are each **one** operator of two words, so they are named once.\n\n')

    # Unary or binary?
    t += ('## Explained: Unary or binary?\n\nA **binary** operator has two operands, one on each side; a **unary** operator '
          'has one, written before it. The minus is both: in `7 - 5` it is binary, in `-5` it is unary. Each row marks every '
          'operator of the expression, from the left; the marking was made from Python\'s own reading of it (a unary '
          'operator is a `UnaryOp` to Python, every other one has two sides). The values use `paid = False`, `x = 3` and '
          '`price = 499`.\n\n| No. | Expression | Its operators, from the left | Value |\n|:-:|---|---|:-:|\n')
    ns = {'paid': False, 'x': 3, 'price': 499}
    exprs = ['-5', '7 - 5', '10 - -4', '- -5', 'not paid', '+5', 'price * -1', '-x ** 2', 'not x > 2', '-x + 10']
    ok(len(exprs) == 10)
    for k, e in enumerate(exprs, 1):
        marks = unary_binary(e)
        t += f'| {k} | `{e}` | ' + '; '.join(f'`{op}` {kind}' for op, kind in marks) + f' | `{eval(e, dict(ns))!r}` |\n'
    ok(eval('-x ** 2', dict(ns)) == -9 and eval('10 - -4') == 14 and eval('- -5') == 5)
    t += ('\nTwo rows to look at again: in `10 - -4` the first minus is binary and the second unary, so the value is 14; '
          'and in `-x ** 2` the unary minus is weaker than `**`, so it is `-(3 ** 2)`, which is −9 (section 8.7).\n\n')

    # Expression or not?
    t += ('## Practice: Expression or not?\n\nAn expression is anything Python can work out to a value: a value alone, a name '
          'alone, or values and names joined by operators (section 8.1 of the book). Decide for each of the twelve lines; '
          'then open the answers, which Python itself decided by trying to read each line as an expression.\n\n')
    tests = ['100', 'price', 'price * 2', '"M" in sizes', '-5', '(3 + 4)', 'print("Hi")', 'x = 5', 'total += 1',
             'price *', 'not', '+']
    ok(len(tests) == 12 and tests[0] == '100' and tests[-1] == '+')
    t += ''.join(f'{k}. `{ln}`\n' for k, ln in enumerate(tests, 1)) + '\n'
    ans, nyes = [], 0
    why = {'print("Hi")': 'a function call is an expression; its value is `None` (section 7.7)',
           'x = 5': 'it is a statement (an assignment): it ties a name, it has no value',
           'total += 1': 'it is a statement (an augmented assignment), not a value',
           'price *': '`*` needs an operand on its right', 'not': '`not` needs an operand', '+': 'an operator alone has nothing to work on',
           '100': 'a value alone', 'price': 'a name alone', 'price * 2': 'a name, an operator and a value',
           '"M" in sizes': 'a membership test', '-5': 'a unary minus and a value', '(3 + 4)': 'brackets around an expression'}
    for k, ln in enumerate(tests, 1):
        try:
            ast.parse(ln, mode='eval')
            ans.append(f'{k}. `{ln}`: **an expression**: {why[ln]}.')
            nyes += 1
        except SyntaxError as e:
            ans.append(f'{k}. `{ln}`: **not an expression**: {why[ln]}. Python: `SyntaxError: {e.msg}`.')
    ok(nyes == 7, nyes)
    t += fold('Answers', ans)
    write('more-8-1-operators.md', t)


def unary_binary(e):
    """The operators of an expression, from the left, each marked unary or binary. Tokens give the order; Python's own
    tree gives how many are unary, and the two must agree."""
    toks = [tk for tk in tokenize.generate_tokens(io.StringIO(e).readline)
            if tk.type in (tokenize.OP, tokenize.NAME, tokenize.NUMBER, tokenize.STRING)]
    marks, prev = [], None
    for tk in toks:
        s_ = tk.string
        if s_ in ('(', ')'):
            prev = tk
            continue
        if tk.type == tokenize.OP or s_ in ('not', 'and', 'or', 'is', 'in'):
            if s_ == 'not' or (s_ in '+-' and (prev is None or (prev.type == tokenize.OP and prev.string != ')')
                                                or prev.string in ('not', 'and', 'or'))):
                marks.append((s_, 'unary'))
            else:
                marks.append((s_, 'binary'))
        prev = tk
    tree = ast.parse(e, mode='eval')
    n_un = sum(isinstance(n, ast.UnaryOp) for n in ast.walk(tree))
    n_bin = sum(isinstance(n, (ast.BinOp, ast.Compare)) for n in ast.walk(tree))
    ok(sum(k == 'unary' for _, k in marks) == n_un and sum(k == 'binary' for _, k in marks) == n_bin, (e, marks))
    return marks


# ================================================================ v11 O-A: 8.5 (QR 0812)
def page_85():
    t = head('Online for 8.5: augmented assignment', 'section 8.5',
             'Three items for the section on assignment operators: what `x += 1` does, twelve drills, and why Python has no `++`.')
    t += ('## Explained: What `x += 1` does\n\n`x += 1` is done in three steps. (1) Python **reads** the value that `x` is tied '
          'to now. (2) It **works out** the new value, the old value plus 1. (3) It **ties** the name `x` to the new value. '
          'For an `int` and a `str` the new value is a new object, as the identity test of section 7.6 shows: `id()` gives '
          'the identity number of an object, and the program compares the number before and after (the numbers themselves '
          'are not printed: they differ from one run to another).\n\n')
    src = ('x = 5\nbefore = id(x)\nx += 1\nprint(x, id(x) == before)\n'
           's = "ab"\nbefore = id(s)\ns += "c"\nprint(s, id(s) == before)')
    blk, out = run_block(src)
    ok(out.split() == ['6', 'False', 'abc', 'False'], out)
    t += blk + ('\nBoth lines end with `False`: after `+=` the name is tied to **another** object, 6 and `"abc"`. The old '
                'values 5 and `"ab"` were not changed: an `int` and a `str` cannot be changed (section 7.6). So `x += 1` '
                'gives the same result as `x = x + 1`. (A list behaves differently with `+=`: Chapter 13 shows it.)\n\n'
                'The name must already have a value: `+=` reads it first, in step 1.\n\n')
    out2, err2 = run_script('count += 1')
    ok(err2.startswith('NameError'), err2)
    t += code('count += 1') + f'\n*Python says:* `{err2}`\n\n'

    t += ('## Practice: Augmented assignment drills\n\nPredict what each of the twelve programs prints; then open the answers, '
          'which come from running them in Python.\n\n')
    drills = [('x = 7', 'x += 3'), ('x = 7', 'x -= 10'), ('x = 4', 'x *= 2.5'), ('x = 9', 'x /= 3'), ('x = 17', 'x //= 5'),
              ('x = 17', 'x %= 5'), ('x = 2', 'x **= 5'), ('x = "ha"', 'x *= 3'), ('x = "Size"', 'x += " M"'),
              ('x = 10', 'x += x'), ('x = 5', 'x *= 2 + 1'), ('x = -7', 'x //= 2')]
    ok(len(drills) == 12)
    t += ''.join(f'{k}. `{a}`, then `{b}`, then `print(x)`\n' for k, (a, b) in enumerate(drills, 1)) + '\n'
    reasons = {'x *= 2.5': 'a float operand gives a float', 'x /= 3': '`/` always gives a float',
               'x *= 3': '`*` with a string repeats it', 'x += " M"': '`+` joins two strings',
               'x += x': 'the right side is the current value of `x`: 10 + 10',
               'x *= 2 + 1': 'the whole right side is worked out first: `x = x * (2 + 1)`, not `x * 2 + 1`',
               'x //= 2': '`//` goes down: −3.5 goes down to −4', 'x %= 5': 'the remainder of 17 ÷ 5',
               'x //= 5': 'three full fives in 17', 'x **= 5': '2 to the power 5', 'x -= 10': '7 − 10', 'x += 3': '7 + 3'}
    ans = []
    for k, (a, b) in enumerate(drills, 1):
        o, e = run_script(f'{a}\n{b}\nprint(x)')
        ok(e == '', (a, b, e))
        ans.append(f'{k}. `{o.strip()}`: {reasons[b]}.')
    ok(ans[10].startswith('11. `15`') and ans[11].startswith('12. `-4`') and ans[7].startswith('12') is False)
    t += fold('Answers', ans)

    t += ('## Explained: Why there is no `++`\n\nC, C++ and Java have `x++`, which adds 1 to `x`. Python has no such operator: '
          'it keeps one clear way, `x += 1`. What happens if you type the C form in Python?\n\n')
    o1, e1 = run_script('x = 5\nx++')
    ok(e1.startswith('SyntaxError'), e1)
    t += code('x = 5\nx++') + f'\n*Python says:* `{e1}`\n\n'
    t += ('`x++` stops with a `SyntaxError`: Python reads `x++` as `x + +`, a binary plus followed by a unary plus, and finds no operand after them. '
          'But `++x` is not an error, and that is the trap:\n\n')
    blk, out = run_block('x = 5\nprint(++x)\nprint(x)')
    ok(out.split() == ['5', '5'], out)
    t += blk + ('\n`++x` is read as `+(+x)`: two **unary** pluses (section 8.1), each of which gives back the same number. '
                'So `++x` is 5, and `x` is still 5: nothing was added. In Python, write `x += 1`.\n')
    write('more-8-5-augmented.md', t)


# ================================================================ v11 O-G: the Exam Bytes of the book
def exam_bytes():
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(8)
    t = ('# Revise: Exam Bytes of Chapter 8\n\n*Chapter 8 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## (8\.\d) |^::: byte\n(.*?)\n:::', V11, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok([s_ for s_, _ in blocks] == ['8.4', '8.4', '8.6', '8.8'], blocks)
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* (.*)', b, re.S)
        ok(mt, b[:40])
        t += f'## Section {sec}: {mt.group(1).rstrip(".")}\n\n{mt.group(2).strip()}\n\n'
    # the facts of the bytes, by Python
    ok((not 3 == 4) is True and (3 == (not 4)) is False and (True or False and False) is True
       and ((True or False) and False) is False and ("" in "Riya") and ("" in "") and ("" not in ["S", "M"])
       and "5" * 2 == "55")
    try:
        compile('3 == not 4', 'x', 'eval')
        ok(False)
    except SyntaxError:
        ok(True)
    (D / 'revise-exam-bytes.md').write_text(t + FOOT, encoding='utf-8')
    print('wrote revise-exam-bytes.md')


def n_cards():
    csv = ROOT / 'book' / 'flashcards' / 'ch08.csv'
    return len([ln for ln in csv.read_text(encoding='utf-8-sig').split('\n') if ln.strip()])


# ================================================================ v11: the printed promises, checked (rule 6.43)
def promises():
    pages = {'8.1': 'more-8-1-operators.md', '8.2': 'more-8-2-arithmetic.md', '8.3': 'more-8-3-relational.md',
             '8.4': 'more-8-4-logical.md', '8.5': 'more-8-5-augmented.md', '8.6': 'more-8-6-identity.md',
             '8.7': 'more-8-7-precedence.md', '8.8': 'more-8-8-programs.md'}
    words = {'two': 2, 'three': 3, 'four': 4, 'five': 5}
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* The page has (\w+) items?\. (.*)', V11)
        ok(m, sec)
        para = m.group(2)
        page = (D / f).read_text(encoding='utf-8')
        heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*)$', page)] + \
                [x.replace('`', '') for x in re.findall(r'\[([^\]]+)\]\(', page)]
        named = [x for x in re.findall(r'(?<![*\w])\*([A-Z][^*]+?)\*(?!\*)', para) if ':' in x]
        ok(len(named) == words[m.group(1)], (sec, named))
        for item in named:
            it = item.replace('`', '')
            ok(any(h.lower().startswith(it.lower()) for h in heads), f'{sec}: "{item}" is not on {f}')
        n_items = sum(1 for h in re.findall(r'(?m)^## (.*)$', page) if re.match(r'(See it|Explained|Practice|Sometimes asked|Beyond the syllabus|Try it):', h))
        ok(n_items <= words[m.group(1)], (sec, n_items))
    # the counts the paragraphs give
    p = {s_: (D / f).read_text(encoding='utf-8') for s_, f in pages.items()}
    sect = lambda s_, h: p[s_].split('## ' + h, 1)[1].split('\n## ', 1)[0]   # noqa: E731
    ok(len(re.findall(r'(?m)^\d+\. `', sect('8.1', 'Practice: Name the family'))) == 20)
    ok(len(re.findall(r'(?m)^\| \d+ \|', sect('8.1', 'Explained: Unary or binary?'))) == 10)
    ok(len(re.findall(r'(?m)^\d+\. `', sect('8.1', 'Practice: Expression or not?'))) == 12)
    ok(len(re.findall(r'(?m)^\| \d+ \|', sect('8.3', 'Practice: Twenty drills'))) == 20)
    ok(len(re.findall(r'(?m)^\| `', sect('8.4', 'Practice: `and` and `or` with any values'))) == 10)
    ok(len(re.findall(r'(?m)^\| `', sect('8.4', 'Practice: Short-circuit drills'))) == 5)
    ok(len(re.findall(r'(?m)^`[^`]+`$', sect('8.4', 'Practice: Evaluating in steps'))) == 4)
    ok(len(re.findall(r'(?m)^\d+\. `', sect('8.5', 'Practice: Augmented assignment drills'))) == 12)
    ok('| (space) | 32 |' in p['8.3'] and '| `z` | 122 |' in p['8.3'])
    for s_, t_ in p.items():
        ok('\t' not in t_ and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t_), s_)
        ok(not re.search(r'\b(BM|J|W|O|N|R)\d+\b|\bO-[A-I]\b|\bN-[a-e]\b', t_), (s_, 'an internal code'))
    print('the eight "Online for 8.x" paragraphs checked against their pages')


# ================================================================ O7: the Expression stepper
EXAMPLES = ['5 + 3 * 2 ** 2 // 4 - 1', '2 ** 3 ** 2', '-7 // 2', '63 // 5 * 2 ** 2', '(3 + 3) ** (3 - 1) / 4',
            'not (5 > 3) or 2 == 2', '7 and not 7 or 0', '0 or "Guest"', '1 < 5 < 10', '"10" < "9"', '3 + 2.5 * 2',
            '(1 - 5) ** 2', '"M" in ["S", "M", "L"]', '0 and 1 / 0', '"5" + 3']


def page_stepper():
    import html
    t = head('See it: the Expression stepper', 'See it, section 8.7', 'Type an expression and watch Python work it out, one operator at a time.')
    t += ('Type an expression made of numbers, strings, `True`, `False`, `None`, lists and the operators of this chapter, '
          'then press **Work it out**. Each line works out **one** operator: the one of the highest level among those whose '
          'operands are ready (on a tie, the leftmost; `**` from the right), exactly as in the step lists of section 8.7. '
          'The right side of `and` and `or` is worked out only if it is needed.\n\n'
          '<div class="ch08-step-box">\n<input id="ch08-step-input" type="text" value="5 + 3 * 2 ** 2 // 4 - 1" '
          'aria-label="An expression" spellcheck="false" autocomplete="off">\n'
          '<button id="ch08-step-go" type="button">Work it out</button>\n<div>Or try: '
          + ' '.join(f'<button class="ch08-step-ex" type="button" data-expr="{html.escape(e, quote=True)}">{html.escape(e)}</button>'
                     for e in EXAMPLES)
          + '</div>\n<div id="ch08-step-out" aria-live="polite"></div>\n</div>\n\n')
    for e in EXAMPLES:                       # every example works in Python (or stops with the error the page names)
        try:
            S.steps(e) if '1 / 0' not in e and '"5" + 3' not in e else eval(e)
            ok(True)
        except (ZeroDivisionError, TypeError):
            ok(e in ('"5" + 3',), e)
    t += ('**Levels** (section 8.7): 1 brackets · 2 `**` · 3 unary `-` `+` · 4 `*` `/` `//` `%` · 5 `+` `-` · 6 comparisons, '
          '`is`, `in` · 7 `not` · 8 `and` · 9 `or`.\n\n'
          '**What it does not do:** names (type values, not `price`), tuples, dictionaries, `%` on strings, the bitwise '
          'operators, and `is` with anything but `None`, `True` and `False` (compare values with `==`). A complex result '
          'stops the working.\n\n'
          '**How it was checked:** the page\'s program was run on the book\'s step lists and on 3,000 random expressions, '
          'and every step, value and type matched Python (and, where Python stops with an error, the same error).\n')
    write('see-it-expression-stepper.md', t)


# ================================================================ O1 index, O14 practise and revise
PAGES = [
    ('more-8-1-operators.md', 'Online for 8.1: name the family, unary or binary, expression or not', 'More', '8.1'),
    ('more-8-2-arithmetic.md', 'Online for 8.2: the lift in colour, other names, floats, bitwise operators', 'More', '8.2'),
    ('more-8-3-relational.md', 'Online for 8.3: strings compared, drills, floats', 'More', '8.3'),
    ('more-8-4-logical.md', 'Online for 8.4: and, or, not; short-circuit; steps', 'More', '8.4'),
    ('more-8-5-augmented.md', 'Online for 8.5: what x += 1 does, drills, no ++', 'More', '8.5'),
    ('more-8-6-identity.md', 'Online for 8.6: is and ==; in', 'More', '8.6'),
    ('more-8-7-precedence.md', 'Online for 8.7: the full table, kinds of expression, divmod()', 'More', '8.7'),
    ('more-8-8-programs.md', 'Online for 8.8: more programs, flowcharts, the notebook', 'More', '8.8'),
    ('see-it-expression-stepper.md', 'Expression stepper', 'See it', '8.7'),
    ('compare-operators-in-java-and-javascript.md', 'Operators in Python, Java and JavaScript', 'Compare', '8.2–8.5'),
    ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Practice', '8.8 and the questions'),
    ('practice-ten-more-programs.md', 'Ten more programs', 'Practice', '8.8'),
    ('practice-colab-notebook.md', 'Programs notebook', 'Practice', '8.8'),
    ('questions/index.md', 'About 300 questions with answers, by type', 'Practice', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'Practice', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'Practice', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 8 cheat sheet (printable A4)', 'Revise', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'Revise', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'Revise', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes', 'Revise', 'the whole chapter'),
    ('revise-chapter-map.md', 'The whole chapter map', 'Revise', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'Practice', 'end of the chapter'),
]
NCERT = [('5.8 Operators', '8.1'), ('5.8.1 Arithmetic operators', '8.2'), ('5.8.2 Relational operators', '8.3'),
         ('5.8.3 Assignment operators', '8.5'), ('5.8.4 Logical operators', '8.4'), ('5.8.5 Identity operators', '8.6'),
         ('5.8.6 Membership operators', '8.6'), ('5.9 Expressions', '8.1 (a value alone is an expression too) and 8.7'), ('5.9.1 Precedence of operators', '8.7'),
         ('5.12.1 Explicit conversion', '7.9; `int()` with a base, 8.7'), ('5.12.2 Implicit conversion', '8.7 ("Mixing types")'), ('(examples) Complete programs', '8.8')]


def index():
    t = ('# Chapter 8: Operators and Expressions\n\nThe online pages of Chapter 8 of *Computer Science with Python, CBSE Class '
         'XI*. Each page is marked with what it is for: **More** (the section page that a QR code in the book opens), **See '
         'it**, **Compare**, **Practice** and **Revise**.\n\n| Online page | Label | In the book |\n|---|---|---|\n')
    for f, title, label, sec in PAGES:
        ok((D / f).exists() or f in BUILT_LATER, f)
        t += f'| [{title}]({f}) | {label} | {sec} |\n'
    t += ('\n## For teachers: this chapter in NCERT\'s order\n\n| NCERT Class XI, chapter 5 | This book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT)
          + '\nUntil 1 December 2026 the complete programs were section 7.10 of Chapter 7; they are now section 8.8.\n')
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 8', 'the end of the chapter', 'Questions, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'About 300 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, evaluate, predict the output, find the error, write the program'),
                ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Every program of the chapter and its questions as a flowchart, with its line numbers, and what Python does line by line'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 5 exam tips printed in the chapter, in one place'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page, every example run in Python'),
                ('see-it-expression-stepper.md', 'Expression stepper', 'Type any expression and watch it worked out, one operator at a time'),
                ('flashcards.md', 'Flashcards', f'{n_cards()} cards that turn over when you click them (also as a file for Anki or Quizlet)'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


BUILT_LATER = {'practice-flowcharts-of-the-programs.md', 'revise-chapter-map.md', 'see-it-expression-stepper.md', 'compare-operators-in-java-and-javascript.md',
               'questions/index.md', 'homework-sheets.md', 'homework-answer-key.md', 'revise-cheat-sheet.md',
               'flashcards.md', 'glossary.md', 'practise-and-revise.md'}

if __name__ == '__main__':
    page_81()
    page_82()
    page_83()
    page_84()
    page_85()
    page_86()
    page_87()
    page_stepper()
    exam_bytes()
    index()
    promises()
    print(f'{checks} checks (Python {PYV})')
