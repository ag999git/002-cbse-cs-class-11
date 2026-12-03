"""Chapter 10 online page O13 "Compare: loops in Python, C, Java and JavaScript" (3 Dec 2026; online plan
ch10-online-plan-v4-1.md, O-D approved; BOOK-METHOD 6.14: other languages in words in print, their code online).
Uses tools/ch07_compare.py: Python run, Java compiled and run (javac, java), JavaScript run with Node. C has no compiler
on this computer: C is described in words (its loops are written as in Java). Every output on the page is real.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added, e.g.
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" python tools/ch10_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch10_common import D, error_of  # noqa: E402
import subprocess  # noqa: E402


def js(src):
    """As ch07_compare.js, but a program that stops shows its error line (ch07_compare.js drops stderr)."""
    r = subprocess.run([C.NODE, '-e', src], capture_output=True, text=True)
    if r.returncode:
        first = [l for l in r.stderr.splitlines() if 'Error' in l][0].strip()
        return (r.stdout + 'run-time error: ' + first).strip()
    return r.stdout.rstrip('\n')


CASES = [
    ('1. The three-part for loop',
     'C, Java and JavaScript write a counting loop with three parts in round brackets: the start, the test and the update, '
     'separated by semicolons. They are exactly the four parts of a `while` (section 10.2) packed into one line. Python\'s '
     '`for` takes the values of a `range()` instead.',
     'for i in range(1, 6):\n    print(i)',
     'for (int i = 1; i <= 5; i++) {\n    System.out.println(i);\n}',
     'for (let i = 1; i <= 5; i++) {\n    console.log(i);\n}',
     ('1\n2\n3\n4\n5',) * 3),
    ('2. i++ and i += 1',
     '`i++` adds 1 to `i` in C, Java and JavaScript. Python has no `++`: write `i += 1` or `i = i + 1`. (In Python `i++` '
     'is a `SyntaxError`, section 8.6.)',
     'i = 5\ni += 1\nprint(i)',
     'int i = 5;\ni++;\nSystem.out.println(i);',
     'let i = 5;\ni++;\nconsole.log(i);', ('6',) * 3),
    ('3. The while loop',
     'The same in all four, except for the brackets: the condition in `( )` and the body in `{ }` in the other three.',
     'n = 10\nwhile n > 0:\n    print(n)\n    n = n - 4',
     'int n = 10;\nwhile (n > 0) {\n    System.out.println(n);\n    n = n - 4;\n}',
     'let n = 10;\nwhile (n > 0) {\n    console.log(n);\n    n = n - 4;\n}', ('10\n6\n2',) * 3),
    ('4. do … while: the test at the end',
     'C, Java and JavaScript have a loop that runs its body first and tests afterwards, so it always runs at least once. '
     'Python has none; it writes the same with `while True:` and a `break` at the end (section 10.7). Here the test is '
     'false from the start, yet the body runs once.',
     'n = 50\nwhile True:\n    print("n is", n)\n    n = n + 1\n    if not n < 10:\n        break',
     'int n = 50;\ndo {\n    System.out.println("n is " + n);\n    n = n + 1;\n} while (n < 10);',
     'let n = 50;\ndo {\n    console.log("n is " + n);\n    n = n + 1;\n} while (n < 10);', ('n is 50',) * 3),
    ('5. Changing the loop variable inside the body',
     'In the three-part loop of the other languages, the update works on whatever the body left in `i`, so `i = i + 5` '
     'in the body really skips values. In Python the `for` gives `i` the next value of the range anyway, so the change '
     'is lost (the Common mistake of section 10.5).',
     'for i in range(10):\n    print(i, end=" ")\n    i = i + 5\nprint()',
     'for (int i = 0; i < 10; i++) {\n    System.out.print(i + " ");\n    i = i + 5;\n}\nSystem.out.println();',
     'let line = "";\nfor (let i = 0; i < 10; i++) {\n    line += i + " ";\n    i = i + 5;\n}\nconsole.log(line);',
     ('0 1 2 3 4 5 6 7 8 9 ', '0 6 ', '0 6 ')),
    ('6. The loop variable after the loop',
     'In Python the loop variable keeps its last value after the loop. In Java and JavaScript a variable made in the '
     '`for` line exists only inside the loop: using it afterwards does not compile (Java) or stops the program (JavaScript).',
     'for i in range(3):\n    pass\nprint(i)',
     'for (int i = 0; i < 3; i++) {\n}\nSystem.out.println(i);',
     'for (let i = 0; i < 3; i++) {\n}\nconsole.log(i);', ('2', None, None)),
    ('7. The items of a string',
     'Python\'s `for ch in "SALE":` is written `for (char ch : "SALE".toCharArray())` in Java and `for (const ch of '
     '"SALE")` in JavaScript: a "for-each" loop.',
     'for ch in "SALE":\n    print(ch)',
     'for (char ch : "SALE".toCharArray()) {\n    System.out.println(ch);\n}',
     'for (const ch of "SALE") {\n    console.log(ch);\n}', ('S\nA\nL\nE',) * 3),
    ('8. break and continue',
     'The same words with the same meaning in all four languages.',
     'for i in range(1, 8):\n    if i == 3:\n        continue\n    if i == 6:\n        break\n    print(i)',
     'for (int i = 1; i < 8; i++) {\n    if (i == 3) continue;\n    if (i == 6) break;\n    System.out.println(i);\n}',
     'for (let i = 1; i < 8; i++) {\n    if (i == 3) continue;\n    if (i == 6) break;\n    console.log(i);\n}', ('1\n2\n4\n5',) * 3),
]


def main():
    t = ('# Compare: loops in Python, C, Java and JavaScript\n\n*Chapter 10 · Compare. The book says in words where Python\'s '
         'loops differ from other languages; here is the code, each program really run.*\n\n'
         'You do not need Java or JavaScript for the exam. The differences below are the places where a habit from one '
         'language gives a wrong answer in another. C writes its loops exactly as Java does.\n\n')
    for title, words, p, j, s, want in CASES:
        po, jo, so = C.py(p), C.java(j), js(s)
        if want[1] is None:
            C.ok(jo.startswith('compile error'), jo)
            C.ok('ReferenceError' in so or 'not defined' in so, so)
            want = (want[0], jo, so)
        C.ok((po, jo, so) == want, (title, po, jo, so))
        t += f'## {title}\n\n{words}\n\n' + C.three(p, j, s, po, jo, so)
    e = error_of('i = 5\ni++\nprint(i)\n')
    C.ok(e.startswith('SyntaxError'), e)
    t += ('## 9. i++ in Python\n\nWritten in Python, `i++` stops the program before it starts:\n\n' +
          C.fence('python', 'i = 5\ni++\nprint(i)') + '\n' + C.fence('text', e) + '\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    t += ('---\n\n*Every program on this page was run: Python ' + sys.version.split()[0] + ', Java ' + v +
          ' (compiled with javac), and Node.js ' + js('console.log(process.versions.node)') + '. C is described in words: '
          'its loops are written as in Java.*\n')
    (D / 'compare-loops-in-c-java-javascript.md').write_text(t, encoding='utf-8')
    print(f'wrote compare-loops-in-c-java-javascript.md; {C.checks} checks')


if __name__ == '__main__':
    main()
