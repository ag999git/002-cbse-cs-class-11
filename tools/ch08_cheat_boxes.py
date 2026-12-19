"""The boxes of the Chapter 8 cheat sheet (tools/ch08_cheatsheet.py). Every code example is run by ch06_cheatsheet's
ex() / er() when this module is imported: the output printed on the sheet is Python's."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_cheatsheet as C6  # noqa: E402

ex, er = C6.ex, C6.er

BOXES8 = [
    ('Operators and operands (8.1)', [
        ('t', 'An <b>operator</b> tells Python what to do with its <b>operands</b>: in <code>price * qty</code>, '
              '<code>*</code> works on <code>price</code> and <code>qty</code>. <b>Unary</b>: one operand (<code>-5</code>, '
              '<code>not x</code>); <b>binary</b>: two. Six families: arithmetic, relational, logical, assignment, identity, membership. '
              'A value or a name alone is an <b>expression</b> too; an operator alone is a <b>SyntaxError</b>.'),
    ]),
    ('Arithmetic (8.2)', [
        ('c', ex('print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)')),
        ('c', ex('print(-7 // 2, -7 % 2, int(-7 / 2))')),
        ('c', ex('print(7.0 // 2, 6 / 2, 2 ^ 3)')),
        ('t', '<code>/</code> always a float. <code>//</code> (integer division) always goes <b>down</b>. '
              '<code>a == (a // b) * b + a % b</code>. <code>^</code> is XOR, not power. Division by 0: <b>ZeroDivisionError</b>.'),
    ]),
    ('Relational (8.3)', [
        ('c', ex('print("Zebra" < "apple", "10" < "9", 1 < 5 < 10)')),
        ('c', ex('print(0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-6)')),
        ('t', 'Answer: <code>True</code> or <code>False</code>. <code>==</code> compares; <code>=</code> assigns. '
              '<code>&gt;=</code>, not <code>=&gt;</code>. Strings by code: capitals before small letters.'),
    ]),
    ('Logical and short-circuit (8.4)', [
        ('c', ex('print(0 or 5, 3 and 7, "" or "Guest", not 5)')),
        ('c', ex('count = 0\nprint(count != 0 and 100 / count > 5)')),
        ('t', '<code>and</code> gives the first operand that counts as false (or the last); <code>or</code> the first that '
              'counts as true (or the last); only <code>not</code> always gives a bool. The right side is worked out only if needed.'),
    ]),
    ('Assignment, identity, membership (8.5, 8.6)', [
        ('c', ex('x = 10\nx += 5\nx //= 4\ns = "ab"\ns *= 3\nprint(x, s)')),
        ('c', ex('a, b = 499, 999\na, b = b, a\nprint(a, b)')),
        ('c', ex('a = [1, 2]\nb = a\nc = [1, 2]\nprint(a == c, a is c, a is b, 2 in a)')),
        ('err', [er('x = 1\nx++')]),
        ('t', 'No <code>++</code>: write <code>x += 1</code>. Use <code>is</code> with <code>None</code> (<code>x is None</code>); '
              'compare values with <code>==</code>.'),
    ]),
    ('Precedence (8.7)', [
        ('tab', [('1', '<code>( )</code>'), ('2', '<code>**</code> (from the right)'), ('3', 'unary <code>-</code> <code>+</code>'),
                 ('4', '<code>*  /  //  %</code>'), ('5', '<code>+  -</code>'), ('6', 'comparisons, <code>is</code>, <code>in</code>'),
                 ('7', '<code>not</code>'), ('8', '<code>and</code>'), ('9', '<code>or</code>')]),
        ('c', ex('print(2 ** 3 ** 2, -2 ** 2, 10 - 4 - 3)')),
        ('c', ex('print(3 + 2.5, True + 1, 2 + 3j + 1.5)')),
        ('c', ex('print(int("101", 2), int("ff", 16))')),
        ('err', [er('"5" + 3')]),
        ('t', 'One operator per step: the highest level first; on a tie the leftmost (<code>**</code>: the rightmost). '
              'Type promotion: bool → int → float → complex; text and numbers never mix.'),
    ]),
]
