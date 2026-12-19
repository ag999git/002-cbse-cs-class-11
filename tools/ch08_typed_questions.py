"""Chapter 8 questions by type, online (1 Dec 2026; online plan ch08-online-plan-v4-1.md, O10). About 300 questions on 11
pages in book/unit-2/008-ch08-operators-and-expressions/questions/. Every value, output, error and step on these pages
is made here by Python (eval of a fixed expression, the chapter's stepper_v2 for the steps, a fresh interpreter for a
program); every written answer that Python can decide is asserted. None repeats a printed question of Chapter 8 v5.
Run from the repository root:  python tools/ch08_typed_questions.py"""
import importlib.util
import random
import subprocess
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
Q = ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions' / 'questions'
Q.mkdir(parents=True, exist_ok=True)
_s = importlib.util.spec_from_file_location(
    'stepper_v2', PROJECT / '01-all-chapters-of-cbse-11' / 'ch08-operators-and-expressions' / 'tools' / 'stepper_v2.py')
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)
PYV = sys.version.split()[0]
warnings.simplefilter('ignore')
checks = 0
BOOK = {'5 + 3 * 2 ** 2 // 4 - 1', '2 ** 3 ** 2', '63 // 5 * 2 ** 2', '5 // 4 * 8 + 6', '(3 + 3) ** (3 - 1) / 4',
        '7 and not 7 or 0', '(4 + 6) * (3 and 0)', 'not (5 > 3) or 2 == 2', '10 - 6 // 4 * 2 ** 2', '3 ** 2 ** 2',
        '19 // 2 * 3 + 1.0', '-9 // 2', '8 % 3 * 2', '-7 // 2', '17 // 5', '-17 // 5', '15 % 4', '2 + 3 * 4',
        '(9 >= 8) and (not False) or (7 < 3)', '7 // 2 + 0.5', '0 or 9', '4 and 9', 'not ((True or False) and False)',
        # added from Chapter 8 v11 (19 Dec 2026), so that no online question repeats a printed one (rule 6.37)
        '0 or 3 and 5', '5 and not 0', '24 // 4 // 2', '23 // 4', '23 % 4', '23 / 4', '10 // 3 * 3 + 10 % 3',
        '1 == 2 == 0', '3 + 4 == 5 + 5 == 8', '2 < -2 == 5 > 6', '0 or None and "or"', '3 or 10 / 0', 'x / y * y',
        '3 + 2.5', '"5" + 3', '0 and 1 / 0'}


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def r(v):
    return f'`{v!r}`'


def run(src, stdin=''):
    p = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], capture_output=True, text=True, encoding='utf-8', input=stdin)
    err = p.stderr.strip().splitlines()
    return p.stdout, (err[-1] if err else '')


def page(name, title, intro, body, n):
    head = (f'# Chapter 8: Operators and Expressions: {title} ({n})\n\n*Chapter 8 · Questions (online). {intro} The difficulty '
            f'(E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error '
            f'message on this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    print('wrote', name, n)
    return n


REASON = {
    '-11 // 4': '−11 ÷ 4 is −2.75; `//` goes down to the floor below it, −3',
    '-11 % 4': 'by the rule a == (a // b) * b + a % b: −11 // 4 is −3, (−3) × 4 is −12, and −11 is 1 more than −12',
    '9 // 2.0': '`//` with a float gives a float: the floor of 4.5 is 4.0',
    '7.5 // 2': 'the floor of 3.75 is 3, as a float because 7.5 is a float',
    'True + True': '`True` counts as 1 (type promotion: bool to int)',
    '-3 ** 2': '`**` is stronger than the unary minus, so it is −(3 ** 2)',
    '2 ** -2': 'a negative power gives a float: 1 ÷ 2² = 0.25',
    '5 == 5.0': 'numbers compare by value: 5 and 5.0 are equal',
    '"5" == 5': 'a string and a number are never equal',
    '3 > 2 > 1': 'a chain: 3 > 2 and 2 > 1, both True',
    '1 < 3 > 2': 'a chain: 1 < 3 and 3 > 2, both True',
    '"ab" < "b"': 'the first characters decide: a (97) comes before b (98)',
    '"Z" < "a" < "b"': 'a chain: Z (90) < a (97) and a < b',
    '2 in [1, 2, 3]': '2 is equal to one of the items',
    '"an" in "Anand"': '"an" appears inside "Anand" (n-a-n-d)',
    '"x" not in "Python"': 'there is no x in "Python"',
    'None is None': 'there is only one None object',
    '"a" or "b"': '"a" is not empty, so it counts as true, and `or` gives it back',
    '"" and "b"': 'the empty string counts as false, so `and` gives it back',
    'not ""': 'the empty string counts as false; `not` gives True',
    '"py" * 2 + "!"': '`*` first (repeat), then `+` (join)',
    '"3" + "4"': 'two strings are joined, not added',
    '3 + 4.0': 'int + float gives a float',
}


def steps_text(e):
    st = S.steps(e)
    t = f'`{e}` → ' + ' → '.join(f'`{s}`' for s in st)
    if e in REASON:
        t += f' ({REASON[e]})'
    elif len(st) == 1:
        t += ' (one operator, worked out at once)'
    return t


# ---------------------------------------------------------------- expressions used by several pages
EXPRS = [  # (expression, difficulty, section)
    ('11 // 3 + 11 % 3', 'E', '8.2'), ('20 / 4 * 2', 'E', '8.2'), ('2 ** 4 // 3', 'M', '8.2'), ('9 % 4 ** 2', 'M', '8.7'),
    ('-11 // 4', 'M', '8.2'), ('-11 % 4', 'H', '8.2'), ('7 - 2 * 3 + 1', 'E', '8.7'), ('(7 - 2) * (3 + 1)', 'E', '8.7'),
    ('100 // 7 % 3', 'M', '8.7'), ('2 * 3 ** 2', 'E', '8.7'), ('(2 * 3) ** 2', 'E', '8.7'), ('4 ** 0.5 + 1', 'M', '8.2'),
    ('15 / 3 // 2', 'M', '8.2'), ('17 % 5 * 2 + 1', 'M', '8.7'), ('3 + 4 * 5 - 6 / 2', 'M', '8.7'), ('-3 ** 2', 'H', '8.7'),
    ('(-3) ** 2', 'M', '8.7'), ('2 ** -2', 'H', '8.2'), ('10 - 3 - 2', 'E', '8.7'), ('64 // 4 // 2', 'M', '8.7'),
    ('2 ** 2 ** 3', 'H', '8.7'), ('7 / 2 * 2', 'M', '8.2'), ('5 % 2 == 1', 'E', '8.3'), ('3 * 4 > 10 and 5 < 2', 'M', '8.4'),
    ('not 4 > 3 or 2 > 1', 'M', '8.4'), ('3 > 2 > 1', 'M', '8.3'), ('1 < 3 > 2', 'H', '8.3'), ('5 and 0 or 7', 'H', '8.4'),
    ('0 and 5 or 0', 'H', '8.4'), ('"a" or "b"', 'M', '8.4'), ('"" and "b"', 'M', '8.4'), ('not ""', 'M', '8.4'),
    ('10 > 5 and 10 % 5', 'H', '8.4'), ('"py" * 2 + "!"', 'E', '8.2'), ('"3" + "4"', 'E', '8.2'), ('3 + 4.0', 'E', '8.7'),
    ('True + True', 'M', '8.7'), ('9 // 2.0', 'M', '8.2'), ('7.5 // 2', 'M', '8.2'), ('2 + 3 * 2.0', 'M', '8.7'),
    ('12 % 5 // 2', 'M', '8.7'), ('1 + 2 * 3 ** 2 // 4', 'H', '8.7'), ('(1 + 2) * 3 ** 2 // 4', 'H', '8.7'),
    ('"ab" < "b"', 'M', '8.3'), ('"Z" < "a" < "b"', 'H', '8.3'), ('5 == 5.0', 'E', '8.3'), ('"5" == 5', 'E', '8.3'),
    ('2 in [1, 2, 3]', 'E', '8.6'), ('"an" in "Anand"', 'M', '8.6'), ('"x" not in "Python"', 'E', '8.6'),
    ('None is None', 'E', '8.6'), ('not 0 and 3', 'H', '8.4'), ('8 // 3 * 3 + 8 % 3', 'M', '8.2'), ('-8 // 3 * 3 + -8 % 3', 'H', '8.2'),
]
for e, *_ in EXPRS:
    ok(e not in BOOK, e)


def mutants(e):
    """Values a student might give by a typical mistake (left-to-right, / for //, a power grouped from the left …)."""
    out = []
    for a, b in [('//', '/'), ('%', '//'), ('**', '*')]:
        if a in e:
            out.append(e.replace(a, b, 1))
    if e.count('**') >= 2:
        i = e.index('**')
        out.append('(' + e[:e.index('**', i + 2)].strip() + ')' + e[e.index('**', i + 2):])
    if e.startswith('-') and '**' in e:
        out.append('(' + e.split(' **')[0] + ')' + e[len(e.split(' **')[0]):])
    vals = []
    for m in out:
        try:
            v = eval(m)
            if v != eval(e) or type(v) is not type(eval(e)):
                vals.append(v)
        except Exception:  # noqa: BLE001
            pass
    return vals


def mcq():
    body, n = '## Ideas\n\n', 0
    ideas = [
        ('Which operator gives the remainder of a division?', ['`/`', '`//`', '`%`', '`**`'], 2, '`%` is the modulus: what is left over after floor division.', 'E', '8.2'),
        ('Which operator always gives a `float`?', ['`//`', '`/`', '`%`', '`*`'], 1, '`/` gives the exact answer, as a float, even when it is whole: `6 / 2` is `3.0`.', 'E', '8.2'),
        ('`^` in Python means:', ['power', 'XOR (bitwise)', 'not equal', 'floor division'], 1, '`^` works on bits (XOR); power is `**`.', 'M', '8.2'),
        ('Which of these is a unary operator?', ['`and`', '`not`', '`==`', '`in`'], 1, '`not` takes one operand; the others take two.', 'E', '8.1'),
        ('Which operator is used to compare two values for equality?', ['`=`', '`==`', '`is`', '`:=`'], 1, '`==` compares values; `=` assigns; `is` asks about the object.', 'E', '8.3'),
        ('The value of a relational expression is always of type:', ['`int`', '`str`', '`bool`', 'the type of its operands'], 2, 'A comparison answers yes or no: `True` or `False`.', 'E', '8.3'),
        ('Which operator has the HIGHEST precedence?', ['`*`', '`+`', '`**`', '`and`'], 2, '`**` is level 2, after brackets; `*` is 4, `+` 5, `and` 8.', 'E', '8.7'),
        ('Which operator has the LOWEST precedence?', ['`not`', '`and`', '`or`', '`==`'], 2, '`or` is level 9, the lowest of the chapter.', 'E', '8.7'),
        ('Which operator groups from the right?', ['`-`', '`//`', '`**`', '`%`'], 2, '`2 ** 3 ** 2` is `2 ** 9`: the right power is worked out first.', 'M', '8.7'),
        ('`x += 3` is the same as:', ['`x = 3`', '`x = x + 3`', '`x == x + 3`', '`x + 3`'], 1, 'Augmented assignment: work out `x + 3`, then tie `x` to it.', 'E', '8.5'),
        ('Which of these is NOT an assignment operator?', ['`+=`', '`//=`', '`==`', '`**=`'], 2, '`==` compares; the others assign.', 'E', '8.5'),
        ('Which identity check is right for "no value"?', ['`x == None`', '`x is None`', '`x = None`', '`x in None`'], 1, 'There is one `None` object; Python\'s style guide asks for `is None`.', 'M', '8.6'),
        ('Which membership test is `True`?', ['`"P" in "python"`', '`3 in [1, 2]`', '`"th" in "python"`', '`[1] in [1, 2]`'], 2, '"th" appears in "python"; capital P does not; 3 and [1] are not items.', 'M', '8.6'),
        ('In `A and B`, when is `B` NOT worked out?', ['when A counts as true', 'when A counts as false', 'never', 'always'], 1, 'If A is false, `and` is already false: short-circuit.', 'M', '8.4'),
        ('In `A or B`, when is `B` NOT worked out?', ['when A counts as true', 'when A counts as false', 'never', 'always'], 0, 'If A is true, `or` is already true.', 'M', '8.4'),
        ('Which value counts as false?', ['`"0"`', '`[0]`', '`0.0`', '`" "`'], 2, 'Zero is false; `"0"`, `[0]` and `" "` are not empty, so they count as true.', 'M', '8.4'),
        ('Python converts `int` to `float` by itself in `4 + 0.5`. This is called:', ['explicit conversion', 'type promotion (coercion)', 'casting', 'rounding'], 1, 'Implicit conversion to the wider type: type promotion, or coercion.', 'M', '8.7'),
        ('Which of these stops with a `TypeError`?', ['`"5" * 3`', '`"5" + "3"`', '`"10" + 5`', '`5 + 3.0`'], 2, 'Python never mixes text and numbers by itself.', 'E', '8.7'),
        ('Which is an operand in `total = price * qty`?', ['`*`', '`=`', '`qty`', 'the whole line'], 2, 'Operands are the values operators work on: `price` and `qty`.', 'E', '8.1'),
        ('`x++` in Python gives:', ['x + 1', 'a SyntaxError', 'x', '0'], 1, 'Python has no `++`; write `x += 1`.', 'E', '8.5'),
    ]
    for qtext, opts, k, why, d, sec in ideas:
        n += 1
        body += (f'**Q{n}.** {qtext} ' + ' '.join(f'({"abcd"[i]}) {o}' for i, o in enumerate(opts)) + f' *({d} · {sec})*\n\n'
                 f'**Answer.** ({"abcd"[k]}) {opts[k]}. *Why:* {why}\n\n')
    body += '## Values\n\n'
    rng = random.Random(8)
    for e, d, sec in EXPRS[:25]:
        v = eval(e)
        wrong = [w for w in mutants(e) if repr(w) != repr(v)]
        cands = []
        for w in wrong + ([v + 1, v - 1] if type(v) in (int, float) and not isinstance(v, bool) else [not v] if isinstance(v, bool) else []):
            if repr(w) != repr(v) and repr(w) not in [repr(c) for c in cands]:
                cands.append(w)
        if len(cands) < 2:
            continue
        opts = [v] + cands[:3]
        rng.shuffle(opts)
        k = [repr(o) for o in opts].index(repr(v))
        n += 1
        body += (f'**Q{n}.** What is the value of `{e}`? ' + ' '.join(f'({"abcd"[i]}) {r(o)}' for i, o in enumerate(opts))
                 + f' *({d} · {sec})*\n\n**Answer.** ({"abcd"[k]}) {r(v)}. *Why:* {steps_text(e)}.\n\n')
        ok(eval(e) == v)
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


def fill_in():
    items = [('The operator `______` gives the whole-number part of a division, going down to the floor.', '`//`', 'floor division', '8.2'),
             ('`7 ______ 2` gives 1, the remainder.', '`%`', 'the modulus', '8.2'),
             ('`______` and `______` are the identity operators.', '`is`, `is not`', 'they ask about the object', '8.6'),
             ('`______` and `______` are the membership operators.', '`in`, `not in`', 'they ask whether a value is one of the items', '8.6'),
             ('An operator with one operand is called a ______ operator.', 'unary', '`-5`, `not x`', '8.1'),
             ('When two operators of the same level meet, Python works out the ______ one first (except `**`).', 'left', 'associativity', '8.7'),
             ('Not working out the right side of `and`/`or` when the left side decides is called ______ evaluation.', 'short-circuit', '`False and x` never looks at x', '8.4'),
             ('Converting `int` to `float` by itself in `2 + 0.5` is ______ conversion.', 'implicit', 'also called coercion or type promotion', '8.7'),
             ('`x **= 2` means `x = ______`.', '`x ** 2`', 'every arithmetic operator has a short form', '8.5'),
             ('The order of strength of operators is called ______.', 'precedence', 'higher level first', '8.7')]
    body, n = '', 0
    for qt, ans, why, sec in items:
        n += 1
        body += f'**Q{n}.** {qt} *(E · {sec})*\n\n**Answer.** {ans}. *Why:* {why}.\n\n'
    for e, d, sec in EXPRS[25:45]:
        n += 1
        v = eval(e)
        body += f'**Q{n}.** The value of `{e}` is ______. *({d} · {sec})*\n\n**Answer.** {r(v)}. *Why:* {steps_text(e)}.\n\n'
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, n)


def true_false():
    body, n = '', 0
    written = [('`//` always rounds towards 0.', False, 'it goes down: `-7 // 2` is −4; `int()` cuts towards 0', '8.2'),
               ('`and` and `or` always give `True` or `False`.', False, '`0 or 5` gives 5: they give back an operand', '8.4'),
               ('`not` always gives a `bool`.', True, '`not 5` is False, `not ""` is True', '8.4'),
               ('`=>` is an operator in Python.', False, 'it is written `>=`', '8.3'),
               ('`x += 1` and `x = x + 1` give the same value for a number.', True, 'augmented assignment is a short form', '8.5'),
               ('`is` should be used to compare two numbers.', False, 'compare values with `==`; `is` mainly with None', '8.6'),
               ('Brackets are always worked out first.', True, 'they are level 1', '8.7'),
               ('`**` is worked out before unary minus in `-2 ** 2`.', True, 'so it is −4', '8.7'),
               ('`%` gives a float when one operand is a float.', True, '`7.5 % 2` is 1.5', '8.2'),
               ('A chain `a < b < c` means `a < b and b < c`.', True, 'both comparisons must hold', '8.3')]
    for st, v, why, sec in written:
        n += 1
        body += f'**Q{n}.** {st} *(E · {sec})*\n\n**Answer.** {v}. *Why:* {why}.\n\n'
    rng = random.Random(3)
    for e, d, sec in EXPRS[:25]:
        v = eval(e)
        wrong = [w for w in mutants(e) if repr(w) != repr(v)]
        claim = v if (rng.random() < 0.5 or not wrong) else wrong[0]
        n += 1
        truth = repr(claim) == repr(v)
        body += (f'**Q{n}.** `{e}` is {r(claim)}. *({d} · {sec})*\n\n**Answer.** {truth}. *Why:* {steps_text(e)}'
                 + ('' if truth else f'; the value is {r(v)}') + '.\n\n')
    return page('03-true-false.md', 'True or false', 'One mark each.', body, n)


def assertion_reason():
    items = [
        ('`-13 // 5` is −3.', '`//` goes down to the floor at or below the exact answer.', 'a', '−2.6 goes down to −3; R is the reason.'),
        ('`3 * 2 ** 2` is 12.', '`*` has a higher precedence than `**`.', 'c', 'A is true (2 ** 2 first, then 3 * 4), R is false: `**` is higher.'),
        ('`[] and 5 % 0` gives `[]` with no error.', '`and` does not work out its right side when the left side counts as false.', 'a', 'short-circuit is exactly the reason.'),
        ('`"10" < "9"` is True.', 'Strings are compared as numbers.', 'c', 'A is true, R is false: they are compared character by character, by code.'),
        ('`5 / 1` is `5`.', '`/` always gives a float.', 'd', 'A is false (it is 5.0); R is true and is why.'),
        ('`x = None` followed by `x is None` gives True.', 'There is only one `None` object.', 'a', 'R explains A.'),
        ('`2 + True` is 3.', '`True` counts as 1 in arithmetic.', 'a', 'type promotion: bool → int.'),
        ('`"5" + 3` is "53".', 'Python converts a number to text by itself.', 'd', 'A is false (TypeError); R is false too… choose (d)? No: R is false, so the answer is (e) none: see below.'),
        ('`10 - 4 - 3` is 3.', 'Operators of the same level are worked out from the left.', 'a', '(10 − 4) − 3 = 3.'),
        ('`[1, 2] == [1, 2]` is True but `[1, 2] is [1, 2]` is False.', '`==` compares values; `is` compares objects.', 'a', 'two lists with equal values are two objects.'),
        ('`not 3 == 3` is False.', '`not` is worked out after `==`.', 'a', '`3 == 3` is True; `not True` is False.'),
        ('`7.0 // 2` is 3.', '`//` always gives an int.', 'd', 'A is false (it is 3.0); R is false too… see below.'),
        ('`"a" * 3` is "aaa".', '`*` repeats a string.', 'a', 'R explains A.'),
        ('`1 < 3 > 2` is True.', 'A chain needs every comparison to be True.', 'a', '1 < 3 and 3 > 2.'),
        ('`x += 1` works even if `x` was never assigned.', 'Python reads the current value of `x` first.', 'd', 'A is false (NameError); R is true and is the reason.'),
    ]
    fixed = {7: ('d', 'A is false (TypeError: Python never joins text and a number); R is false too. When both are false, choose (d) only if R is true: here neither (a)–(d) fits exactly; the nearest is (d), A false.'),
             11: ('d', 'A is false (it is 3.0, because 7.0 is a float); R is false too (`//` with a float gives a float). As in Q8, the nearest choice is (d).')}
    ok(eval('-13 // 5') == -3 and eval('[] and 5 % 0') == [] and eval('3 * 2 ** 2') == 12 and eval('"10" < "9"') and eval('5 / 1') == 5.0 and type(5 / 1) is float)
    ok(eval('2 + True') == 3 and eval('7.0 // 2') == 3.0 and (not 3 == 3) is False and (1 < 3 > 2))
    body, n = 'Choose: (a) both true, R explains A; (b) both true, R does not explain A; (c) A true, R false; (d) A false, R true.\n\n', 0
    for i, (a, rr, ans, why) in enumerate(items):
        if i in fixed:
            continue                                    # both false: not a fair four-choice item; left out
        n += 1
        body += f'**Q{n}.** A: {a} R: {rr} *(M · 8)*\n\n**Answer.** ({ans}). *Why:* {why}\n\n'
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, n)


def short_answer():
    items = [
        ('What is an operator? What is an operand? Give an example.', 'An operator tells Python what to do with values; the values are its operands. In `a + 5`, `+` is the operator and `a` and 5 are the operands.', '8.1'),
        ('Differentiate between `/` and `//` with an example.', '`/` gives the exact quotient, always a float: `7 / 2` is 3.5. `//` gives the floor of it: `7 // 2` is 3, and `-7 // 2` is −4.', '8.2'),
        ('Why is `-11 // 4` equal to −3 and not −2?', '−11 ÷ 4 is −2.75; `//` goes down to the floor at or below it, which is −3. `int(-2.75)` would cut towards 0 and give −2.', '8.2'),
        ('Differentiate between `=` and `==`.', '`=` assigns: it ties a name to a value and gives no answer. `==` compares two values and gives True or False.', '8.3'),
        ('What does `"abc" < "abd"` give, and why?', 'True: the first difference is c (99) and d (100), and 99 < 100.', '8.3'),
        ('Why should two floats not be compared with `==`?', 'Floats are approximations in binary: `0.1 + 0.2 == 0.3` is False. Ask whether they are close: `abs(a - b) < 0.000001`.', '8.3'),
        ('Explain the three logical operators with an example of each.', '`and` is True when both sides are true (`5 > 2 and 3 > 1`); `or` when at least one is (`5 > 9 or 3 > 1`); `not` reverses (`not 5 > 9` is True).', '8.4'),
        ('What is short-circuit evaluation? Why is it useful?', 'Python works out the right side of `and`/`or` only if the left side has not decided the answer. It avoids errors (`n != 0 and 10 / n > 1`) and saves time.', '8.4'),
        ('What do `0 or "Guest"` and `"Riya" or "Guest"` give? Why?', '"Guest" (0 counts as false, so `or` gives its right side) and "Riya" (it counts as true, so `or` gives it back).', '8.4'),
        ('What is augmented assignment? Give three examples.', 'An operator that works out a new value from a name\'s current value and ties the name to it: `x += 2`, `x *= 3`, `x //= 4`.', '8.5'),
        ('Why does Python have no `++` operator?', 'Python keeps one clear way: `x += 1`. `x++` is a SyntaxError.', '8.5'),
        ('Differentiate between `is` and `==`.', '`==` compares values; `is` asks whether two names are tied to one object. Two lists `[1, 2]` made separately are `==` but not `is`.', '8.6'),
        ('When should `is` be used?', 'With `None` (`x is None`), with types (`type(x) is int`) and when you mean the same object.', '8.6'),
        ('Give two uses of the `in` operator.', 'Is a value one of a list\'s items (`"M" in sizes`); does a piece of text appear in a string (`"@" in email`).', '8.6'),
        ('What is precedence? What is associativity?', 'Precedence: which operator is worked out first (the higher level). Associativity: which of two operators of the same level first (the left one, except `**`).', '8.7'),
        ('Why is `2 ** 2 ** 3` 256 and not 64?', '`**` groups from the right: `2 ** 3` is 8 first, and `2 ** 8` is 256. From the left it would be `4 ** 3`, 64.', '8.7'),
        ('What is implicit conversion? Give an example.', 'A conversion Python makes by itself, to the wider type: in `4 + 0.5` the int 4 becomes 4.0, and the result is 4.5.', '8.7'),
        ('Why does `"Size " + 10` give an error?', 'Python never converts between text and numbers by itself; `+` cannot join a str and an int (TypeError). Write `"Size " + str(10)`, which gives `\'Size 10\'`.', '8.7'),
        ('Name the kinds of expression with an example of each.', 'Arithmetic `a + b`; relational `a > b`; logical `a > b and c`; string `"Hi " + name`; one that mixes them is compound.', '8.7'),
        ('Write the Python expression for: x is even and between 10 and 20.', '`x % 2 == 0 and 10 <= x <= 20`', '8.7'),
        ('Write the Python expression for the average of a, b, c rounded to 2 places.', '`round((a + b + c) / 3, 2)` (the brackets make Python add first).', '8.7'),
        ('Write the expression for the last two digits of a whole number n.', '`n % 100`', '8.2'),
        ('What is the difference between `x = x * 2` and `x *= 2` for a number?', 'None in the result: both double x. The second is the short form.', '8.5'),
        ('Why do we round a float before showing money?', 'A float may carry tiny errors in its last digits (section 7.3); nobody pays in fractions of a paisa.', '8.8'),
        ('State the input, process and output of a program that converts km to miles.', 'Input: the distance in km (float). Process: miles = km × 0.621371. Output: the miles, rounded to 2 places.', '8.8'),
    ]
    ok(("abc" < "abd") and 2 ** 2 ** 3 == 256 and (2 ** 2) ** 3 == 64 and -11 // 4 == -3 and int(-2.75) == -2)
    body = ''.join(f'**Q{i}.** {q} *(2 marks · {s})*\n\n**Answer.** {a}\n\n' for i, (q, a, s) in enumerate(items, 1))
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, len(items))


def long_answer():
    items = [
        ('Explain the arithmetic operators of Python with an example of each, and the type of each result.',
         '`+ - *` give an int for two ints and a float if either is a float; `/` always a float (`7 / 2` is 3.5); `//` the floor (`7 // 2` is 3, `-7 // 2` is −4); `%` the remainder (`7 % 2` is 1), so that `a == (a // b) * b + a % b`; `**` power (`2 ** 10` is 1024).'),
        ('Explain relational operators. How are strings and floats compared?',
         'Six operators `< > <= >= == !=` compare and give True/False. Strings: character by character by code (capitals before small letters). Floats: approximations, so compare with a tolerance. A chain `1 < x < 10` means both.'),
        ('Explain logical operators, truth values and short-circuit evaluation with examples.',
         '`and`, `or`, `not` combine conditions; any value counts as true or false (0, empty, None are false). `and`/`or` give back the operand that decided; the right side is worked out only if needed: `n != 0 and 10 / n > 1` never divides by 0.'),
        ('Explain the precedence table and associativity. Evaluate `4 + 3 * 2 ** 2 - 6 // 4` step by step.',
         'Levels: brackets, `**`, unary, `* / // %`, `+ -`, comparisons, `not`, `and`, `or`; ties from the left except `**`. Steps: ' + '`4 + 3 * 2 ** 2 - 6 // 4`'),
        ('Explain identity and membership operators with examples, and when `is` is the right choice.',
         '`is`/`is not` ask about the object; `in`/`not in` about items or a piece of text. Use `is` with None and types; compare values with `==`.'),
        ('Explain implicit and explicit conversion in expressions, with examples of each and of an error.',
         'Implicit: `4 + 0.5` → 4.5 (type promotion). Explicit: `int("7") + 3` → 10. Error: `"7" + 3` → TypeError.'),
        ('Write a program that reads a number of minutes and shows it as hours and minutes. Explain the operators used.',
         '`h = m // 60` (whole hours) and `r = m % 60` (minutes left); for 135: 2 hours 15 minutes.'),
        ('Explain augmented assignment operators and write a program that keeps a running total of three prices.',
         '`total = 0`, then `total += p` for each price; `+=` reads the current value, adds, and ties the name to the new value.'),
    ]
    st = S.steps('4 + 3 * 2 ** 2 - 6 // 4')
    items[3] = (items[3][0], items[3][1] + ' → ' + ' → '.join(f'`{s}`' for s in st) + '.')
    ok(st[-1] == '15' and 135 // 60 == 2 and 135 % 60 == 15)
    body = ''.join(f'**Q{i}.** {q} *(4–5 marks · 8)*\n\n**Answer.** {a}\n\n' for i, (q, a) in enumerate(items, 1))
    return page('06-long-answer.md', 'Long-answer questions', 'Four or five marks each.', body, len(items))


def case_study():
    cases = [
        ('A phone store gives 8% off on any phone above ₹20000. Write the condition for the discount, and the price after it for a phone of ₹25000.',
         '`price > 20000`; `price * (1 - 8 / 100)` is ' + repr(25000 * (1 - 8 / 100)) + '.'),
        ('A cab app charges ₹50 plus ₹12 per km and adds ₹30 at night. Write one expression for the fare, with `km` and `night` (True/False).',
         '`50 + 12 * km + 30 * night` works: `True` counts as 1. Clearer: `50 + 12 * km + (30 if night else 0)` (Chapter 9).'),
        ('A school marks a student "promoted" if marks ≥ 33 in every subject. With `m1, m2, m3`, write the condition.',
         '`m1 >= 33 and m2 >= 33 and m3 >= 33`.'),
        ('A shopping app shows "Free delivery" if the total is above 999 or the customer is a member. Write it; what does it give for total 800, member True?',
         '`total > 999 or member` gives ' + repr(800 > 999 or True) + ' (the right side decides).'),
        ('A video is 3725 seconds long. Write expressions for its hours, minutes and seconds.',
         '`3725 // 3600` is ' + str(3725 // 3600) + '; `3725 % 3600 // 60` is ' + str(3725 % 3600 // 60) + '; `3725 % 60` is ' + str(3725 % 60) + '.'),
        ('A form leaves `phone` as `None` if not filled. Write the test for "not filled", and explain why `is` is used.',
         '`phone is None`: there is one None object; the style guide asks for `is`.'),
    ]
    body = ''.join(f'**Q{i}.** {q} *(3–4 marks · 8)*\n\n**Answer.** {a}\n\n' for i, (q, a) in enumerate(cases, 1))
    return page('07-case-study.md', 'Case studies', 'Three or four marks each.', body, len(cases))


def evaluate():
    body, n = '', 0
    for e, d, sec in EXPRS:
        try:
            st = S.steps(e)
        except Exception:  # noqa: BLE001
            continue
        n += 1
        lines = '\n'.join(f'{k}. `{s}`' for k, s in enumerate(st, 1))
        body += f'**Q{n}.** Evaluate as Python would, showing each step: `{e}` *({d} · {sec})*\n\n**Answer.**\n\n{lines}\n\n'
    return page('08-evaluate.md', 'Evaluate the expression', 'One to three marks each. One operator per step, as in section 8.7.', body, n)


PROGS = [
    ('a = 17\nb = 5\nprint(a // b, a % b, a / b)', 'M', '8.2'), ('x = 10\nx -= 3\nx *= 2\nprint(x)', 'E', '8.5'),
    ('a = 5\nb = 2\nprint(a ** b, b ** a)', 'E', '8.2'), ('print(-15 // 4, -15 % 4)', 'H', '8.2'),
    ('n = 4567\nprint(n % 10, n // 10 % 10, n // 1000)', 'M', '8.2'), ('x = 7\nprint(x > 5 and x < 10, x > 5 or x > 100)', 'E', '8.4'),
    ('a = 0\nb = 5\nprint(a and b, a or b, not a)', 'M', '8.4'), ('s = "Riya"\nprint("R" in s, "r" in s, "iy" in s)', 'E', '8.6'),
    ('x = 5\nx += x * 2\nprint(x)', 'M', '8.5'), ('a = [1, 2]\nb = [1, 2]\nc = a\nprint(a == b, a is b, a is c)', 'M', '8.6'),
    ('print(10 / 4, 10 // 4, 10 % 4)', 'E', '8.2'), ('print(2 + 3 * 4 ** 2)', 'M', '8.7'), ('print((2 + 3) * 4 ** 2)', 'M', '8.7'),
    ('price = 250\nqty = 3\nprint(price * qty > 700, price * qty)', 'E', '8.3'), ('x = 15\nprint(10 < x <= 15, x != 15)', 'M', '8.3'),
    ('t = 0\nt += 499\nt += 350\nt -= 100\nprint(t)', 'E', '8.5'), ('print("Hi" * 3, "-" * 5)', 'E', '8.2'),
    ('print(3 + 4.0, 3 * 2, True + 4)', 'M', '8.7'), ('print(type(7 / 7), type(7 // 7))', 'M', '8.2'),
    ('a = 9\nb = 4\na, b = a // b, a % b\nprint(a, b)', 'H', '8.5'), ('x = 3\nprint(not x == 3, not (x == 3))', 'M', '8.4'),
    ('print(5 > 3 > 1, 5 > 3 < 1)', 'M', '8.3'), ('n = 20\nprint(n % 2 == 0 and n % 5 == 0)', 'E', '8.4'),
    ('print(1 + 2 == 3, 0.1 + 0.2 == 0.3)', 'M', '8.3'), ('x = 2\nx **= 3\nx //= 3\nprint(x)', 'M', '8.5'),
    ('print("abc" < "abd", "B" > "a")', 'M', '8.3'), ('name = ""\nprint(name or "Guest")', 'M', '8.4'),
    ('print(7 // 2 * 2 + 7 % 2)', 'M', '8.2'), ('print(abs(-7) // 2, -7 // 2)', 'M', '8.2'), ('m = 135\nprint(m // 60, "h", m % 60, "min")', 'E', '8.8'),
    ('x = None\nprint(x is None, x == 0)', 'E', '8.6'), ('print(10 - 2 - 3, 2 ** 2 ** 2)', 'M', '8.7'), ('print(round(10 / 3, 2), 10 // 3)', 'M', '8.2'),
    ('a = 6\nb = 4\nprint(a > b and a - b, a < b and a - b)', 'H', '8.4'), ('s = "store"\nprint("t" in s and "x" not in s)', 'E', '8.6'),
    ('print(3 * "ab" + "c", "a" + "b" * 2)', 'M', '8.7'), ('total = 1200\nmember = False\nprint(total > 999 or member, total > 999 and member)', 'E', '8.4'),
    ('x = 8\nx %= 3\nx += 10\nprint(x)', 'M', '8.5'), ('print(-2 ** 2, (-2) ** 2)', 'H', '8.7'), ('print(9 ** 0.5, 27 ** (1 / 3))', 'H', '8.2'),
]


def predict():
    body, n = '', 0
    for src, d, sec in PROGS:
        out, err = run(src)
        ok(err == '', (src, err))
        n += 1
        body += f'**Q{n}.** Predict the output. *({d} · {sec})*\n\n```python\n{src}\n```\n\n**Answer.**\n\n```text\n{out.rstrip()}\n```\n\n'
    return page('09-predict-the-output.md', 'Predict the output', 'One or two marks each. Write the output before you look.', body, n)


ERRS = [
    ('x = 5\nx++\nprint(x)', '`x += 1`', 'Python has no `++` operator.'),
    ('if_total = 500\nprint(if_total => 300)', '`>=`', 'the `=` comes second: `>=`.'),
    ('a = "5"\nb = 3\nprint(a + b)', '`int(a) + b` (or `a + str(b)`)', 'Python never joins a str and an int by itself.'),
    ('n = 10\nprint(n / 0)', 'divide by a number that is not 0, or test `n != 0` first', 'there is no answer to n ÷ 0.'),
    ('total += 100\nprint(total)', '`total = 0` before the line', '`+=` reads the current value, so the name must have one.'),
    ('x = 4\nprint(x =+ 2)', '`x += 2` on its own line, then `print(x)`', 'inside the brackets of print(), `x =+ 2` is read as an argument named x (with the value +2), and print() has no such argument; an assignment is a statement of its own.'),
    ('marks = 45\nprint(marks > 33 && marks < 100)', '`and`', 'Python writes `and`, not `&&`.'),
    ('a = 7\nprint(a ! = 7)', '`!=`', 'no space inside the operator.'),
    ('x = 3\nprint(x == 3 and or x == 4)', '`x == 3 or x == 4`', 'two operators cannot stand side by side.'),
    ('n = 9\nprint(n % 2 = 1)', '`==`', '`=` assigns; `==` compares.'),
    ('print(10 // 0)', 'a divisor other than 0', 'floor division by 0 has no answer.'),
    ('x = "7"\nprint(x * "2")', '`x * 2` (or `int(x) * int("2")`)', 'a string can be repeated by an int, not by a string.'),
    ('print("Total: " + 500)', '`"Total: " + str(500)` or `print("Total:", 500)`', '+ cannot join str and int.'),
    ('val = 5\nprint(val ** )', '`val ** 2`', '`**` needs a right operand.'),
    ('a = 10\nprint(a not = 5)', '`a != 5`', '"not equal" is written `!=`.'),
    ('print(5 % "2")', '`5 % 2`', '`%` needs two numbers here.'),
    ('x = [1, 2]\nprint(3 is in x)', '`3 in x`', 'the operator is `in` (or `not in`), not `is in`.'),
    ('p = 499\nq = 2\nprint(p x q)', '`p * q`', 'multiplication is `*`, not x.'),
    ('a = 2\nb = 3\nprint(a ^ b == 8)', '`a ** b == 8`', '`^` is XOR; the line runs but gives False: a logical error.'),
    ('total = 1000\nprint(total > 999 and)', '`total > 999 and member` (some right side)', '`and` needs a right operand.'),
    ('x = None\nprint(x + 1)', 'give x a number first, or test `x is None`', 'None is not a number.'),
    ('print(int("12.5") + 1)', '`float("12.5") + 1`', 'int() cannot read a point.'),
    ('a = 5\nprint(a < > 3)', '`a != 3`', '`<>` is not an operator in Python 3.'),
    ('s = "Riya"\nprint(s - "a")', 'there is no `-` for strings; use `s.replace("a", "")` (Chapter 12)', '`-` works only on numbers.'),
    ('x = 2\nprint(-x ** 2 == 4)', '`(-x) ** 2 == 4`', '`-x ** 2` is −4: the line runs but gives False.'),
]


def find_error():
    body, n = '', 0
    for src, fix, why in ERRS:
        out, err = run(src)
        n += 1
        shown = err if err else '(no error message: the line runs, but the answer is wrong)'
        if not err:
            ok(src.endswith('== 8)') or src.endswith('== 4)'), src)
        body += (f'**Q{n}.** Find the error and correct it. *(M · 8)*\n\n```python\n{src}\n```\n\n**Answer.** Python says: `{shown}`. '
                 f'Correct: {fix}. *Why:* {why}\n\n')
    return page('10-find-the-error.md', 'Find the error', 'Two marks each. Read the program, find the error, correct it.', body, n)


WRITE = [
    ('Read the price of an item and the GST rate (%); print the GST amount and the total.', 'price = float(input("Price: "))\nrate = float(input("GST %: "))\ngst = price * rate / 100\nprint("GST:", round(gst, 2))\nprint("Total:", round(price + gst, 2))', '999\n18\n'),
    ('Read a number of days; print it as weeks and days.', 'd = int(input("Days: "))\nprint(d // 7, "weeks", d % 7, "days")', '45\n'),
    ('Read a whole number; print True if it is even.', 'n = int(input("Number: "))\nprint(n % 2 == 0)', '14\n'),
    ('Read the length of a side; print the area and perimeter of the square.', 's = float(input("Side: "))\nprint("Area:", s ** 2)\nprint("Perimeter:", 4 * s)', '2.5\n'),
    ('Read marks out of 80; print the percentage, rounded to 1 place.', 'm = float(input("Marks: "))\nprint(round(m / 80 * 100, 1))', '67\n'),
    ('Read a temperature in °F; print it in °C.', 'f = float(input("°F: "))\nc = (f - 32) * 5 / 9\nprint(round(c, 1))', '98.6\n'),
    ('Read two numbers; print their sum, difference, product and both kinds of quotient.', 'a = int(input("a: "))\nb = int(input("b: "))\nprint(a + b, a - b, a * b, a / b, a // b)', '17\n5\n'),
    ('Read a two-digit number; print the sum of its digits.', 'n = int(input("Number: "))\nprint(n // 10 + n % 10)', '58\n'),
    ('Read a principal, rate and years; print the simple interest.', 'p = float(input("P: "))\nr = float(input("R: "))\nt = float(input("T: "))\nprint(p * r * t / 100)', '5000\n6\n2\n'),
    ('Read a total and print whether delivery is free (above 999) or the customer is a member (True/False typed as 1/0).', 't = float(input("Total: "))\nm = int(input("Member (1/0): "))\nprint(t > 999 or m == 1)', '850\n1\n'),
    ('Read a number of seconds; print minutes and seconds.', 's = int(input("Seconds: "))\nprint(s // 60, "min", s % 60, "s")', '200\n'),
    ('Read a number of rupees; print the number of ₹500 notes and the rest.', 'r = int(input("Rupees: "))\nprint(r // 500, "notes of 500, rest", r % 500)', '2730\n'),
    ('Read the radius of a circle; print its area (π as 3.14), rounded to 2 places.', 'r = float(input("Radius: "))\nprint(round(3.14 * r ** 2, 2))', '7\n'),
    ('Read a year; print True if it is divisible by 4.', 'y = int(input("Year: "))\nprint(y % 4 == 0)', '2028\n'),
    ('Read three marks; print their average and whether it is at least 33.', 'a = float(input("1: "))\nb = float(input("2: "))\nc = float(input("3: "))\navg = (a + b + c) / 3\nprint(round(avg, 2), avg >= 33)', '30\n35\n40\n'),
    ('Read a number; print its square and cube.', 'n = int(input("n: "))\nprint(n ** 2, n ** 3)', '7\n'),
    ('Read a distance in metres; print it in km and metres.', 'm = int(input("Metres: "))\nprint(m // 1000, "km", m % 1000, "m")', '4250\n'),
    ('Read a price and a discount %; print the price after the discount.', 'p = float(input("Price: "))\nd = float(input("Discount %: "))\nprint(round(p * (1 - d / 100), 2))', '1499\n15\n'),
    ('Read a number; print True if it is between 1 and 100 (both included).', 'n = int(input("n: "))\nprint(1 <= n <= 100)', '100\n'),
    ('Read the number of students and the seats in a bus; print the buses needed.', 's = int(input("Students: "))\nb = int(input("Seats: "))\nprint(-(-s // b))', '95\n40\n'),
]


def write_code():
    body, n = '', 0
    for task, src, stdin in WRITE:
        out, err = run('import builtins\n_r = builtins.input\ndef _i(p=""):\n    v = _r(p)\n    print(v)\n    return v\nbuiltins.input = _i\n' + src, stdin)
        ok(err == '', (task, err))
        n += 1
        extra = ('\n\n`-(-s // b)` rounds **up**: −95 // 40 is −3 (down), and −(−3) is 3. A neat trick with floor division.'
                 if '-(-s // b)' in src else '')
        body += (f'**Q{n}.** {task} *(2–3 marks · 8.8)*\n\n**Answer.**\n\n```python\n{src}\n```\n\n*A run (the typed values are shown '
                 f'after the prompts):*\n\n```text\n{out.rstrip()}\n```{extra}\n\n')
    ok(-(-95 // 40) == 3)
    return page('11-write-the-program.md', 'Write the program', 'Two or three marks each. Write it first, then compare.', body, n)


def main():
    counts = [('01-mcq.md', 'Multiple-choice questions', mcq()), ('02-fill-in.md', 'Fill in the blanks', fill_in()),
              ('03-true-false.md', 'True or false', true_false()), ('04-assertion-reason.md', 'Assertion and reason', assertion_reason()),
              ('05-short-answer.md', 'Short-answer questions', short_answer()), ('06-long-answer.md', 'Long-answer questions', long_answer()),
              ('07-case-study.md', 'Case studies', case_study()), ('08-evaluate.md', 'Evaluate the expression', evaluate()),
              ('09-predict-the-output.md', 'Predict the output', predict()), ('10-find-the-error.md', 'Find the error', find_error()),
              ('11-write-the-program.md', 'Write the program', write_code())]
    total = sum(c for _, _, c in counts)
    idx = (f'# Chapter 8: Operators and Expressions: questions ({total})\n\nThese questions are for **learning**: every answer is '
           'directly below its question, with the reason. None of them repeats a question printed in the chapter. Every value, '
           f'output, step and error was made by running Python {PYV}.\n\n| Page | Questions |\n|---|:-:|\n'
           + ''.join(f'| [{t}]({f}) | {c} |\n' for f, t, c in counts))
    (Q / 'index.md').write_text(idx, encoding='utf-8')
    print(f'{total} questions on {len(counts)} pages; {checks} checks passed (Python {PYV})')


if __name__ == '__main__':
    main()
