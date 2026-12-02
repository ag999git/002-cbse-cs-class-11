"""Chapter 9 online page O12 "Compare: decisions in Python, C, Java and JavaScript" (2 Dec 2026; online plan
ch09-online-plan-v7-1.md, O-D approved; BOOK-METHOD 6.14: other languages in words in print, their code online).
Uses tools/ch07_compare.py: Python run, Java compiled and run (javac, java), JavaScript run with Node. C has no compiler
on this computer: C is described in words only, and its one famous trap, if (x = 5), is shown in JavaScript, where the
same line is legal too. Every output on the page is real. Run from the repository root:  python tools/ch09_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch09_common import D, error_of  # noqa: E402

CASES = [
    ('1. Blocks: indentation or curly brackets',
     'Python marks a block by its indentation, after a colon. C, Java and JavaScript put the condition in round brackets '
     '`( )` and the block in curly brackets `{ }`; their spaces are only for people. A semicolon ends each statement.',
     'bill = 1250\ndelivery = 49\nif bill > 999:\n    delivery = 0\nprint(bill + delivery)',
     'int bill = 1250;\nint delivery = 49;\nif (bill > 999) {\n    delivery = 0;\n}\nSystem.out.println(bill + delivery);',
     'let bill = 1250;\nlet delivery = 49;\nif (bill > 999) {\n    delivery = 0;\n}\nconsole.log(bill + delivery);',
     ('1250', '1250', '1250')),
    ('2. elif and else if',
     'Python joins `else` and `if` into one word, `elif`. The other three languages write `else if`, which is an `if` '
     'inside the `else`: the same chain.',
     'per = 80\nif per >= 90:\n    print("A")\nelif per >= 75:\n    print("B")\nelse:\n    print("C")',
     'int per = 80;\nif (per >= 90) {\n    System.out.println("A");\n} else if (per >= 75) {\n    System.out.println("B");\n} else {\n    System.out.println("C");\n}',
     'let per = 80;\nif (per >= 90) {\n    console.log("A");\n} else if (per >= 75) {\n    console.log("B");\n} else {\n    console.log("C");\n}',
     ('B', 'B', 'B')),
    ('3. The conditional expression',
     'Python writes `a if condition else b`; C, Java and JavaScript write `condition ? a : b` (the "ternary operator").',
     'n = 7\nprint("even" if n % 2 == 0 else "odd")',
     'int n = 7;\nSystem.out.println(n % 2 == 0 ? "even" : "odd");',
     'let n = 7;\nconsole.log(n % 2 == 0 ? "even" : "odd");', ('odd', 'odd', 'odd')),
    ('4. One value, many cases: match and switch',
     'Java and JavaScript have `switch`; Python 3.10 added `match` (see the [Beyond page](beyond-match-and-conditional-expression.md)). '
     'In C, Java and JavaScript every case needs a `break`, or the program **falls through** into the next case; Python\'s '
     '`match` never falls through.',
     'choice = 2\nmatch choice:\n    case 1:\n        print("Add")\n    case 2:\n        print("Subtract")\n    case _:\n        print("Not on the menu")',
     'int choice = 2;\nswitch (choice) {\n    case 1: System.out.println("Add"); break;\n    case 2: System.out.println("Subtract"); break;\n    default: System.out.println("Not on the menu");\n}',
     'let choice = 2;\nswitch (choice) {\n    case 1: console.log("Add"); break;\n    case 2: console.log("Subtract"); break;\n    default: console.log("Not on the menu");\n}',
     ('Subtract', 'Subtract', 'Subtract')),
    ('5. A forgotten break',
     'The same `switch` with the `break` of case 2 left out: Java and JavaScript go on into the next case and print two '
     'lines. Python\'s `match` has nothing to forget.',
     'choice = 2\nmatch choice:\n    case 2:\n        print("Subtract")\n    case _:\n        print("Not on the menu")',
     'int choice = 2;\nswitch (choice) {\n    case 2: System.out.println("Subtract");\n    default: System.out.println("Not on the menu");\n}',
     'let choice = 2;\nswitch (choice) {\n    case 2: console.log("Subtract");\n    default: console.log("Not on the menu");\n}',
     ('Subtract', 'Subtract\nNot on the menu', 'Subtract\nNot on the menu')),
    ('6. The dangling else',
     'Without curly brackets, C, Java and JavaScript give an `else` to the **nearest** `if`, whatever the spaces say. The '
     'Java and JavaScript programs below are spaced as if the `else` answered "is a positive?", but it answers "is b '
     'positive?". In Python the spaces decide, so the program means what it shows.',
     'a, b = 5, -1\nif a > 0:\n    if b > 0:\n        print("both")\nelse:\n    print("a is not positive")',
     'int a = 5, b = -1;\nif (a > 0)\n    if (b > 0)\n        System.out.println("both");\nelse\n    System.out.println("a is not positive");',
     'let a = 5, b = -1;\nif (a > 0)\n    if (b > 0)\n        console.log("both");\nelse\n    console.log("a is not positive");',
     ('', 'a is not positive', 'a is not positive')),
    ('7. Which values count as true?',
     'Java allows only `true` or `false` after `if`: `if (0)` does not compile. JavaScript, like Python, accepts any value, '
     'but its rules differ: an **empty list** `[]` counts as **true** in JavaScript and as false in Python.',
     'if []:\n    print("true")\nelse:\n    print("false")',
     'if (0) {\n    System.out.println("true");\n}',
     'if ([]) {\n    console.log("true");\n} else {\n    console.log("false");\n}',
     ('false', None, 'true')),
]


def main():
    t = ('# Compare: decisions in Python, C, Java and JavaScript\n\n*Chapter 9 · Compare. The book says in words where '
         'Python\'s `if` differs from other languages; here is the code, each program really run.*\n\n'
         'You do not need Java or JavaScript for the exam. The differences below are the places where a habit from one '
         'language gives a wrong answer in another. C writes decisions exactly as Java does in sections 1 to 6.\n\n')
    for title, words, p, j, s, want in CASES:
        po, jo, so = C.py(p), C.java(j), C.js(s)
        if want[1] is None:
            C.ok(jo.startswith('compile error'), jo)
            want = (want[0], jo, want[2])
        C.ok((po, jo, so) == want, (title, po, jo, so))
        if title.startswith('6.'):
            po = '(nothing is printed)'
        t += f'## {title}\n\n{words}\n\n' + C.three(p, j, s, po, jo, so)
    e = error_of('x = 3\nif x = 5:\n    print("five")\n')
    C.ok(e.startswith('SyntaxError'), e)
    so = C.js('let x = 3;\nif (x = 5) {\n    console.log("five, and x is now " + x);\n}')
    C.ok(so == 'five, and x is now 5', so)
    t += ('## 8. if (x = 5): an assignment as the condition\n\nIn C and JavaScript, `if (x = 5)` is legal: it **puts** 5 into '
          '`x`, and 5 counts as true, so the block always runs. It is one of the most famous bugs in C. Java refuses it '
          'when `x` is an `int`, and Python refuses it before the program starts (section 9.7).\n\n'
          '<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n' + C.fence('python', 'x = 3\nif x = 5:\n    print("five")') +
          '\n' + C.fence('text', e) + '</div>\n\n<div markdown>\n**JavaScript (and C)**\n\n' +
          C.fence('javascript', 'let x = 3;\nif (x = 5) {\n    console.log("five, and x is now " + x);\n}') + '\n' +
          C.fence('text', so) + '</div>\n\n</div>\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    t += ('---\n\n*Every program on this page was run: Python ' + sys.version.split()[0] + ', Java ' + v +
          ' (compiled with javac), and Node.js ' + C.js('console.log(process.versions.node)') + '. C is described in words: '
          'its decisions are written as in Java.*\n')
    (D / 'compare-decisions-in-c-java-javascript.md').write_text(t, encoding='utf-8')
    print(f'wrote compare-decisions-in-c-java-javascript.md; {C.checks} checks')


if __name__ == '__main__':
    main()
