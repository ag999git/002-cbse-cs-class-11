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
Run from the repository root:  python tools/ch08_pages.py"""
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions'
PYV = sys.version.split()[0]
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
    t = head('Online for 8.2: arithmetic operators', 'section 8.2', 'The lift in colour, other names, floats, negative divisors and the bitwise operators.')
    if (ROOT / 'book' / 'assets' / 'images' / 'ch08' / 'c08-lift-colour.png').exists():
        t += ('## The lift with basements, in colour\n\n'
              f'![The lift with basements: // goes down to the floor at or below the exact answer]({LIFT}){{ width="560" }}\n\n'
              '**Reading the picture.** The exact answer of −7 ÷ 2 is −3.5, between basement 3 and basement 4. `//` always takes '
              'the lift **down** to the floor at or below the exact answer, so `-7 // 2` is −4. For 3.5 the floor below is 3, so '
              'for positive numbers nothing looks strange.\n\n')
    t += ('## Other names of the operators\n\nBooks and papers use more than one name for some operators. All are right.\n\n'
          '| Operator | Name in this book | Other names |\n|:-:|---|---|\n'
          '| `+` | addition | (joins two strings: concatenation) |\n| `-` | subtraction | (unary minus: negation) |\n'
          '| `*` | multiplication | (repeats a string: replication) |\n| `/` | division | true division |\n'
          '| `//` | floor division | integer division |\n| `%` | modulus | modulo, remainder |\n'
          '| `**` | exponent | exponentiation, power |\n\n')
    t += ('## `//` and `%` with floats\n\nIf either operand is a `float`, `//` and `%` give a `float`. The floor and the remainder '
          'work as with whole numbers.\n\n')
    t += shell(['7.0 // 2', '7.5 % 2', '-7.5 // 2', '7.2 % 3'])
    ok(7.0 // 2 == 3.0 and 7.5 % 2 == 1.5 and -7.5 // 2 == -4.0 and 7.2 % 3 != 1.2)
    t += ('\nThe last answer is not exactly 1.2: 7.2 cannot be stored exactly in binary, so a tiny error shows (section 7.3). '
          'Round such a result before you show it.\n\n')
    t += ('## `%` and `//` with a negative divisor\n\nOne rule always holds: `a == (a // b) * b + a % b`. `//` goes down; the '
          'remainder is what is left, and it **takes the sign of the divisor** `b`.\n\n')
    t += shell(['7 // -2', '7 % -2', '-7 // -2', '-7 % -2'])
    for a, b in [(7, -2), (-7, -2), (7, 2), (-7, 2), (29, -6)]:
        ok(a == (a // b) * b + a % b and (a % b == 0 or (a % b > 0) == (b > 0)), (a, b))
    t += ('\nFor 7 and −2: the exact answer is −3.5, so `7 // -2` goes down to −4; then (−4) × (−2) is 8, and 7 is 1 less '
          'than 8, so `7 % -2` is −1. C and Java give 1 here, because they cut towards 0 (section 8.2 of the book).\n\n')
    t += ('## Bitwise operators *(beyond the syllabus; sometimes asked in older papers)*\n\n'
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
    t = head('Online for 8.3: relational operators', 'section 8.3', 'Strings compared, more; drills; values of different types; floats.')
    t += ('## How strings are compared\n\nPython compares two strings character by character, from the left, by the **code** of '
          'each character (Chapter 4); the first difference decides. `ord()` gives a character\'s code (Chapter 12 uses it '
          'more).\n\n| Character | `\' \'` (space) | `0` | `9` | `A` | `Z` | `a` | `z` |\n|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n'
          '| Code | ' + ' | '.join(str(ord(c)) for c in ' 09AZaz') + ' |\n\n'
          'So: a space comes before every digit and letter; digits come before capitals; capitals come before small letters. '
          'And a string that is the start of a longer one is the smaller: `"app" < "apple"`.\n\n')
    t += shell(['"Hello" <= "hello"', '"ABC" < "abc"', '" apple" < "apple"', '"app" < "apple"', '"10" < "9"', 'ord(" ")'])
    ok(("Hello" <= "hello") and ("ABC" < "abc") and (" apple" < "apple") and ("app" < "apple") and ("10" < "9"))
    t += '\n## Twenty drills (decided by Python)\n\nCover the answer, decide, then check.\n\n| No. | Expression | Value | Why |\n|:-:|---|:-:|---|\n'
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
    t += ('\n## Comparing values of different types\n\nNumbers of different types compare by value; a string and a number '
          'are never equal, and `<` between them is an error.\n\n')
    t += shell(['3 == 3.0', 'True == 1', '"3" == 3', '"3" < 3'])
    ok(3 == 3.0 and True == 1 and "3" != 3)  # noqa: E712
    t += ('\n## Comparing floats with a tolerance\n\n`0.1 + 0.2 == 0.3` is `False` (section 7.3). Ask instead whether the two '
          'values are closer than a small tolerance:\n\n')
    blk, out = run_block('a = 0.1 + 0.2\nprint(a == 0.3)\nprint(abs(a - 0.3) < 0.000001)')
    ok(out.split() == ['False', 'True'])
    t += blk + ('\n`abs()` is needed so that the test asks how far apart the values are, whichever is larger. (Chapter 16 shows '
                '`math.isclose()`, which does the same.)\n')
    write('more-8-3-relational.md', t)


# ================================================================ O5: 8.4
def page_84():
    t = head('Online for 8.4: logical operators', 'section 8.4', 'and and or with any values; not; short-circuit drills; evaluating in steps.')
    t += ('## `and` and `or` with any values\n\n`and` gives back the first operand that counts as false, or the last one; `or` '
          'gives back the first operand that counts as true, or the last one. Only `not` always gives a `bool`.\n\n'
          '| Expression | Value | Why |\n|---|:-:|---|\n')
    rows = [('0 and 5', '0 counts as false: `and` stops and gives it back'), ('5 and 0', '5 counts as true: `and` gives its right side'),
            ('5 and 7', 'both count as true: the last one'), ('0 or 5', '0 counts as false: `or` gives its right side'),
            ('5 or 0', '5 counts as true: `or` stops and gives it back'), ('"" or "Guest"', 'the empty string counts as false'),
            ('[] or [0]', '`[]` is empty, so false; `[0]` has one item, so true'), ('None or 0', 'both count as false: the last one'),
            ('not 5', '`not` always gives a bool'), ('not ""', 'the empty string counts as false, so `not` gives True')]
    for e, why in rows:
        t += f'| `{e}` | `{eval(e)!r}` | {why} |\n'
    t += ('\n## `not` and comparisons\n\n`not` is weaker than every comparison, so `not a == b` means `not (a == b)`. But `not` '
          'cannot stand on the right of `==` without brackets: `a == not b` is a `SyntaxError`; write `a == (not b)`.\n\n')
    t += shell(['a, b = 3, 4', 'not a == b', 'a == not b', 'a == (not b)'])
    a, b = 3, 4
    ok((not a == b) is True and (a == (not b)) is False)
    try:
        compile('a == not b', 'x', 'eval')
        ok(False, 'a == not b compiled')
    except SyntaxError:
        ok(True)
    t += ('\n## Short-circuit drills\n\nWhich lines stop with an error? The right side of `and` is worked out only when the '
          'left side is true; the right side of `or` only when the left side is false.\n\n| Expression | Result |\n|---|---|\n')
    for e in ['0 and 1 / 0', '1 or 1 / 0', '1 and 1 / 0', '0 or 1 / 0', '1 / 0 or 1']:
        try:
            r = f'`{eval(e)!r}` (the division is never done)'
        except ZeroDivisionError:
            r = '`ZeroDivisionError` (the division is worked out)'
        t += f'| `{e}` | {r} |\n'
    t += ('\n## Evaluating in steps\n\nEach expression below is worked out one operator at a time, in Python\'s own order, '
          'as in section 8.7 of the book. Try it first, then compare.\n\n')
    for e in ['(5 < 10) and (10 < 5) or (3 < 18) and not 8 < 18', '7 and not 7 or 0', 'not (3 > 1) or 2 == 2',
              '0 or 9 and 4', '5 > 3 and 2 ** 3 == 8']:
        t += steps_md(e) + '\n'
    write('more-8-4-logical.md', t)


# ================================================================ O6: 8.6
def page_86():
    t = head('Online for 8.6: identity and membership', 'section 8.6', '`is` and `==` together; equal values that are separate objects; types.')
    t += ('## `is` and `==` together\n\n`a is b` asks whether `a` and `b` are tied to **one** object; `a == b` asks whether their '
          'values are **equal**. One object always has one value, so **if `a is b` is True, then `a == b` is True**. The other '
          'way round is not always so: two separate objects can hold equal values.\n\n')
    blk, out = run_block('a = [499, 999]\nb = a\nc = [499, 999]\nprint(a is b, a == b)\nprint(a is c, a == c)')
    ok(out.split() == ['True', 'True', 'False', 'True'])
    t += blk
    t += ('\n## Equal values that are separate objects\n\nWhen does Python make two separate objects for equal values? Often '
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
          '## When `is` is right\n\n- With `None`: there is only one `None`, so `x is None` is the clear question (Python\'s '
          'style guide asks for it).\n- With types: `type(x) is int` asks whether `x` is an `int`.\n- When you really mean '
          '"the same object", as with two names on one list (Chapter 13).\n\n')
    t += shell(['price = 499.0', 'type(price) is float', 'type(price) is int', 'coupon = None', 'coupon is None'])
    t += ('\n## `in` with each collection\n\nFor a list or a tuple, `in` asks whether a value is equal to one of the items; for a '
          'string, whether a piece of text appears in it; for a dictionary, whether a **key** is there (Chapter 15).\n\n')
    t += shell(['"M" in ["S", "M", "L"]', '"ya" in "Riya"', '2 in (1, 2, 3)', 'd = {"name": "Alice", "sales": 45}',
                '"name" in d', '"Alice" in d'])
    ok("name" in {"name": 1} and "Alice" not in {"name": "Alice"})
    write('more-8-6-identity.md', t)


# ================================================================ O8: 8.7
def page_87():
    t = head('Online for 8.7: precedence and evaluation', 'section 8.7', 'The full table, kinds of expression, type promotion and divmod().')
    t += ('## The full precedence table\n\nThe book\'s Table 8.7 has the operators of the syllabus. Here they are with the bitwise '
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
    t += ('## Kinds of expression\n\nAn expression is named after its operators. The smallest parts are **atoms**: names, '
          'literals, and values in brackets.\n\n| Kind | Example | Its value |\n|---|---|---|\n')
    ns = {'price': 499.0, 'qty': 2, 'total': 1500, 'member': False}
    for kind, e in [('Arithmetic', 'price * qty'), ('Relational', 'total > 999'), ('Logical', 'total > 999 and member'),
                    ('String', '"Size " + "M"'), ('Compound', 'price * qty > 999 or member'), ('An atom alone', 'total')]:
        t += f'| {kind} | `{e}` | `{eval(e, ns)!r}` |\n'
    t += '\n(with `price = 499.0`, `qty = 2`, `total = 1500`, `member = False`)\n\n'
    t += ('## Type promotion\n\nWhen two numbers of different types meet, the narrower one is converted to the wider: '
          '`bool` → `int` → `float` → `complex`. Nothing is lost.\n\n')
    t += shell(['True + 2', '2 + 0.5', '0.5 + 2j', 'type(True + 2.5)'])
    ok(True + 2 == 3 and type(True + 2.5) is float and type(0.5 + 2j) is complex)
    t += ('\n## `divmod()`: both answers at once *(sometimes asked)*\n\n`divmod(a, b)` gives the quotient and the remainder '
          'together, as a pair in round brackets (a tuple, Chapter 14): `(a // b, a % b)`.\n\n')
    t += shell(['divmod(29, 6)', 'divmod(-7, 2)', 'overs, balls = divmod(125, 6)', 'overs', 'balls'])
    ok(divmod(29, 6) == (4, 5) and divmod(-7, 2) == (-4, 1) and divmod(125, 6) == (20, 5))
    t += ('\n## Try any expression\n\nThe [Expression stepper](see-it-expression-stepper.md) works out any expression of this '
          'chapter one step at a time.\n')
    write('more-8-7-precedence.md', t)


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
    ('revise-chapter-map.md', 'The whole chapter map', 'Revise', 'page 1'),
    ('more-8-2-arithmetic.md', 'Online for 8.2: the lift in colour, other names, floats, bitwise operators', 'More', '8.2'),
    ('more-8-3-relational.md', 'Online for 8.3: strings compared, drills, floats', 'More', '8.3'),
    ('more-8-4-logical.md', 'Online for 8.4: and, or, not; short-circuit; steps', 'More', '8.4'),
    ('more-8-6-identity.md', 'Online for 8.6: is and ==; in', 'More', '8.6'),
    ('see-it-expression-stepper.md', 'Expression stepper', 'See it', '8.7'),
    ('more-8-7-precedence.md', 'Online for 8.7: the full table, kinds of expression, divmod()', 'More', '8.7'),
    ('compare-operators-in-java-and-javascript.md', 'Operators in Python, Java and JavaScript', 'Compare', '8.2–8.5'),
    ('more-8-8-programs.md', 'Online for 8.8: complete programs', 'More', '8.8'),
    ('practice-ten-more-programs.md', 'Ten more programs', 'Practice', '8.8'),
    ('practice-colab-notebook.md', 'Programs notebook', 'Practice', '8.8'),
    ('questions/index.md', 'About 300 questions with answers, by type', 'Practice', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'Practice', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'Practice', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 8 cheat sheet (printable A4)', 'Revise', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'Revise', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'Revise', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'Practice', 'end of the chapter'),
]
NCERT = [('5.8 Operators', '8.1'), ('5.8.1 Arithmetic operators', '8.2'), ('5.8.2 Relational operators', '8.3'),
         ('5.8.3 Assignment operators', '8.5'), ('5.8.4 Logical operators', '8.4'), ('5.8.5 Identity operators', '8.6'),
         ('5.8.6 Membership operators', '8.6'), ('5.9 Expressions', '8.1 and 8.7'), ('5.9.1 Precedence of operators', '8.7'),
         ('5.12.2 Implicit conversion', '8.7 ("Mixing types")'), ('(examples) Complete programs', '8.8')]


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
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page, every example run in Python'),
                ('see-it-expression-stepper.md', 'Expression stepper', 'Type any expression and watch it worked out, one operator at a time'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


BUILT_LATER = {'revise-chapter-map.md', 'see-it-expression-stepper.md', 'compare-operators-in-java-and-javascript.md',
               'questions/index.md', 'homework-sheets.md', 'homework-answer-key.md', 'revise-cheat-sheet.md',
               'flashcards.md', 'glossary.md', 'practise-and-revise.md'}

if __name__ == '__main__':
    page_82()
    page_83()
    page_84()
    page_86()
    page_87()
    page_stepper()
    index()
    print(f'{checks} checks (Python {PYV})')
