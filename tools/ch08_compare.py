"""Chapter 8 online page O9 "Compare: operators in Python, Java and JavaScript" (1 Dec 2026; online plan
ch08-online-plan-v4-1.md, O-C approved; BOOK-METHOD 6.14: other languages in words in print, their code online).
Uses the helpers of tools/ch07_compare.py: Python run, Java compiled and run (javac, java), JavaScript run with Node.
Every output on the page is the real output. Run from the repository root:  python tools/ch08_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402

D = C.ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions'

CASES = [
    ('Dividing two whole numbers',
     'In Python, `/` always gives the exact answer and `//` the floor. In Java, `/` between two `int`s **drops the fraction**: '
     '`7 / 2` is 3, and you write `7.0 / 2` for 3.5. JavaScript has only one kind of number, so `7 / 2` is 3.5.',
     'print(7 / 2)\nprint(7 // 2)', 'System.out.println(7 / 2);\nSystem.out.println(7.0 / 2);', 'console.log(7 / 2);\nconsole.log(Math.floor(7 / 2));',
     ('3.5\n3', '3\n3.5', '3.5\n3')),
    ('Negative numbers: down, or towards 0?',
     'Python\'s `//` always goes **down**, and its `%` follows: `-7 // 2` is −4 and `-7 % 2` is 1. Java and JavaScript cut '
     '**towards 0**: −3, and the remainder −1. Python\'s `int(-7 / 2)` cuts towards 0 too (section 8.2).',
     'print(-7 // 2, -7 % 2)\nprint(int(-7 / 2))', 'System.out.println(-7 / 2);\nSystem.out.println(-7 % 2);',
     'console.log(Math.trunc(-7 / 2));\nconsole.log(-7 % 2);', ('-4 1\n-3', '-3\n-1', '-3\n-1')),
    ('Power, and the ^ trap',
     'Python and JavaScript write a power as `**`; Java has no power operator and uses `Math.pow()`, which gives a double. '
     'In **all three**, `^` is XOR, not power: `2 ^ 3` is 1.',
     'print(2 ** 10)\nprint(2 ^ 3)', 'System.out.println(Math.pow(2, 10));\nSystem.out.println(2 ^ 3);',
     'console.log(2 ** 10);\nconsole.log(2 ^ 3);', ('1024\n1', '1024.0\n1', '1024\n1')),
    ('Adding 1: x++ or x += 1',
     'Java and JavaScript have `++`, which adds 1. Python has no `++`: `x++` is a `SyntaxError`; write `x += 1`.',
     'x = 5\nx += 1\nprint(x)', 'int x = 5;\nx++;\nSystem.out.println(x);', 'let x = 5;\nx++;\nconsole.log(x);', ('6', '6', '6')),
    ('and, or, not, and what they give back',
     'Java and JavaScript write `&&`, `||` and `!`. Java allows them only on `true` and `false`, so `0 || 5` does not even '
     'compile. JavaScript, like Python, gives back the operand that decided the answer: `0 || 5` is 5, as `0 or 5` is 5 in '
     'Python.',
     'print(0 or 5)\nprint(not 0)', 'boolean member = false;\nSystem.out.println(1500 > 999 && member);',
     'console.log(0 || 5);\nconsole.log(!0);', ('5\nTrue', 'false', '5\ntrue')),
    ('Equal values: == and ===',
     'Python\'s `==` compares values and never converts text to a number: `"5" == 5` is `False`. JavaScript\'s `==` converts '
     'first, so `"5" == 5` is `true`; its `===` does not convert. In Java, `==` between two strings asks whether they are one '
     'object, like Python\'s `is`; values are compared with `.equals()`.',
     'print("5" == 5)\nprint("5" == "5")', 'String a = "Alice";\nString b = new String("Alice");\nSystem.out.println(a == b);\nSystem.out.println(a.equals(b));',
     'console.log("5" == 5);\nconsole.log("5" === 5);', ('False\nTrue', 'false\ntrue', 'true\nfalse')),
]


def main():
    t = ('# Compare: operators in Python, Java and JavaScript\n\n*Chapter 8 · Compare. The book says in words where Python\'s '
         'operators differ from other languages; here is the code, each program really run.*\n\n'
         'Why compare? Many of you will meet Java or JavaScript later, and the differences below are exactly the places '
         'where a habit from one language gives a wrong answer in another.\n\n')
    for title, words, p, j, s, want in CASES:
        po, jo, so = C.py(p), C.java(j), C.js(s)
        C.ok((po, jo, so) == want, (title, po, jo, so))
        t += f'## {title}\n\n{words}\n\n' + C.three(p, j, s, po, jo, so)
    v = C.java('System.out.println(System.getProperty("java.version"));')
    t += ('---\n\n*Every program on this page was run: Python ' + sys.version.split()[0] + ', Java ' + v +
          ' (compiled with javac), and Node.js ' + C.js('console.log(process.versions.node)') + '.*\n')
    (D / 'compare-operators-in-java-and-javascript.md').write_text(t, encoding='utf-8')
    print(f'wrote compare-operators-in-java-and-javascript.md; {C.checks} checks')


if __name__ == '__main__':
    main()
