"""Chapter 11 online page O14 "Compare: errors in Python, Java and C" (3 Dec 2026; online plan ch11-online-plan-v4-1.md,
O-F approved: Further study; BOOK-METHOD 6.14: other languages in words in print, their code online).
Python is run (a fresh interpreter, ch11_common); Java is compiled and run (javac, java) by tools/ch07_compare.py. C has
no compiler on this computer: C is described in words. Every output on the page is real.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added, e.g.
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" py -3.12 tools/ch11_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch11_common import PYV, checks, further_box, head, last_line, ok, traceback_of, write  # noqa: E402


def py(src):
    """What the screen shows: the printed lines, then the last line of Python's error (if any)."""
    out, err = traceback_of(src + '\n')
    return (out + last_line(err)).strip()


def two(p, j, po, jo):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{C.fence("python", p)}\n{C.fence("text", po)}'
            f'\n</div>\n\n<div markdown>\n**Java**\n\n{C.fence("java", j)}\n{C.fence("text", jo)}\n</div>\n\n</div>\n\n')


# (title, words before, Python, Java, test of the two outputs, words after)
CASES = [
    ('1. A syntax error: found before anything runs, in both',
     'A missing bracket in Python and a missing semicolon in Java are both found before the first line runs. Neither '
     'program prints "Start".',
     'print("Start")\nprint("End"',
     'System.out.println("Start");\nSystem.out.println("End")',
     lambda po, jo: po.startswith('SyntaxError') and 'Start' not in po and jo.startswith('compile error') and 'Start' not in jo,
     'Java\'s word for "before it runs" is **compile time**: the Java compiler (`javac`) reads the whole program and turns '
     'it into code the computer runs. Python also reads the whole program first (section 11.2), so its syntax errors are '
     'compile-time errors too.'),
    ('2. A misspelt name in a branch that does not run',
     'Here the two languages part ways. With marks 45, Python never reaches line 5, so it never notices that `prnt` is '
     'not a name: the program runs and prints "Pass". Java checks every name when it compiles, so the same mistake stops '
     'the program before it starts.',
     'marks = 45\nif marks >= 33:\n    print("Pass")\nelse:\n    prnt("Fail")',
     'int marks = 45;\nif (marks >= 33) {\n    System.out.println("Pass");\n} else {\n    System.out.printn("Fail");\n}',
     lambda po, jo: po == 'Pass' and jo.startswith('compile error') and 'cannot find symbol' in jo,
     'This is why section 11.5 says: test every branch. In Python a mistake in a branch that has not run is a hidden '
     '`NameError`, waiting for the input that reaches it.'),
    ('3. A type mistake: a string where a number is needed',
     'Python runs line 1 and line 2, then stops at line 3 with a `TypeError` (a run-time error). Java knows when it '
     'compiles that `age` is a `String`, so it refuses `age - 1` before anything is printed.',
     'age = "15"\nprint("Start")\nprint(age - 1)',
     'String age = "15";\nSystem.out.println("Start");\nSystem.out.println(age - 1);',
     lambda po, jo: po.startswith('Start\nTypeError') and jo.startswith('compile error') and 'Start' not in jo,
     'Java is **statically typed**: every variable has a type, written in the program (`String age`), and the compiler '
     'checks every use. Python is **dynamically typed** (section 6.7): the type belongs to the value, and is checked '
     'only when the line runs.'),
    ('4. A name tied to a value of another type',
     'In Python this is not an error at all: `x` is tied first to an `int`, then to a `str` (section 6.7). In Java a '
     'variable declared `int` can hold only whole numbers.',
     'x = 5\nx = "five"\nprint(x)',
     'int x = 5;\nx = "five";\nSystem.out.println(x);',
     lambda po, jo: po == 'five' and jo.startswith('compile error') and 'incompatible types' in jo,
     'The freedom is useful, and it is also why some Python mistakes appear only when a line runs.'),
    ('5. Division by zero: a run-time error in both',
     'No compiler can know what a user will type, so both languages find this only when the line runs. Both print the '
     'first line and then stop.',
     'a = 10\nb = 0\nprint("Start")\nprint(a // b)',
     'int a = 10;\nint b = 0;\nSystem.out.println("Start");\nSystem.out.println(a / b);',
     lambda po, jo: po == 'Start\nZeroDivisionError: integer division or modulo by zero'
     and jo == 'Start\nrun-time error: ArithmeticException',
     'Java calls a run-time error an **exception**; Python uses the same word (`ZeroDivisionError` is an exception, '
     'section 11.3).'),
    ('6. A position that does not exist: a run-time error in both',
     'A list (in Java, an array) of three items has no position 3. Both languages check every position when the line '
     'runs.',
     'sizes = ["S", "M", "L"]\nprint(sizes[3])',
     'String[] sizes = {"S", "M", "L"};\nSystem.out.println(sizes[3]);',
     lambda po, jo: po == 'IndexError: list index out of range'
     and jo == 'run-time error: ArrayIndexOutOfBoundsException', ''),
    ('7. A logical error: no language finds it',
     'The average of 40 and 50 is 45. Both programs divide before they add (`/` before `+`, in both languages) and '
     'print 65 without a word of complaint. (Java prints `65`, not `65.0`: dividing two `int` values in Java gives an '
     '`int`, as Python\'s `//` does.)',
     'a = 40\nb = 50\nprint(a + b / 2)',
     'int a = 40;\nint b = 50;\nSystem.out.println(a + b / 2);',
     lambda po, jo: po == '65.0' and jo == '65',
     'A compiler checks that a program is *allowed*; only the person who wrote it knows what it is *meant* to do. '
     'Logical errors are found by testing with values whose answers you know (section 11.7), in every language.'),
]


def main():
    t = head('Compare: errors in Python, Java and C', 'Compare (further study)',
             'Which mistakes each language finds before the program runs, and which only when the line runs. Each '
             'program was really run.')
    t += further_box(
        'You do not need Java or C for the exam. This page answers a question that section 11.2 leaves open: '
        '*if Python checks the whole program before it runs, why does it not find a misspelt name?* Because Python checks '
        'only the **grammar** before it runs. Java and C also check every **name** and every **type** before they run, '
        'so more mistakes are compile-time errors there.')
    t += ('| Mistake | Python | Java | C |\n|---|---|---|---|\n'
          '| Grammar (a missing bracket, `:` or `;`) | before it runs | before it runs | before it runs |\n'
          '| A name never given a value | when the line runs | before it runs | before it runs |\n'
          '| A value of the wrong type | when the line runs | before it runs | before it runs (mostly) |\n'
          '| Dividing by zero | when the line runs | when the line runs | not checked (see below) |\n'
          '| A position that does not exist | when the line runs | when the line runs | not checked (see below) |\n'
          '| A logical error | never | never | never |\n\n')
    for title, before, p, j, test, after in CASES:
        po, jo = py(p), C.java(j)
        ok(test(po, jo), (title, po, jo))
        t += f'## {title}\n\n{before}\n\n' + two(p, j, po, jo) + (f'{after}\n\n' if after else '')
    t += ('## And C?\n\nC is compiled, like Java: its compiler checks the grammar, every name and (mostly) every type '
          'before the program runs, so the mistakes of examples 1 to 4 stop a C program at compile time too.\n\n'
          'At run time C checks much less. It does **not** check positions: reading position 3 of a three-item array '
          'may print whatever happens to be in the memory beyond it, or crash the program. Dividing a whole number by '
          'zero usually crashes it without a clear message. The C standard calls both **undefined behaviour**: '
          'anything may happen. This is one reason Python and Java check every position and every division, even '
          'though it costs a little time.\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    ok(v[0].isdigit(), v)
    t += (f'---\n\n*Every program on this page was run: Python {PYV} and Java {v} (compiled with javac). C is described '
          'in words (no C compiler was used).*\n')
    write('compare-errors-in-java-and-c.md', t, foot=False)
    print(f'{checks[0]} checks')


if __name__ == '__main__':
    main()
