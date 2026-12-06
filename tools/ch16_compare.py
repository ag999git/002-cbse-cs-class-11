"""Chapter 16 online page O18 "Compare: modules in Python, Java and C" (5 Dec 2026; online plan ch16-online-plan-v8-1.md,
O-F approved: Further study; BOOK-METHOD 6.14: other languages in words in print, their code online). Python is run (a
fresh interpreter); Java is compiled and run (javac, java) by tools/ch07_compare.py, whose main() body has no import
lines, so the page writes java.util.Random in full and says so. C has no compiler on this computer: C is described in
words. Every output on the page is real, and each is tested below.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added:
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" python tools/ch16_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch16_common import PYV, checks, further_box, head, last_line, ok, traceback_of, write  # noqa: E402


def py(src):
    """What the screen shows: the printed lines, then the last line of Python's error (if any). No hidden seed: a
    program that needs one sets it itself."""
    out, err = traceback_of(src + '\n', seed=None)
    return (out + last_line(err)).strip()


def two(p, j, po, jo):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{C.fence("python", p)}\n{C.fence("text", po)}'
            f'\n</div>\n\n<div markdown>\n**Java**\n\n{C.fence("java", j)}\n{C.fence("text", jo)}\n</div>\n\n</div>\n\n')


def dice_ok(text):
    ns = [int(x) for x in text.split()]
    return len(ns) == 10 and all(1 <= n <= 6 for n in ns)


# (title, words before, Python, Java, test of the two outputs, words after)
CASES = [
    ('1. A square root, a power, a ceiling and a floor',
     'Python keeps these functions in the module `math`, which a program must import. Java keeps them in the class '
     '`Math`, which every Java program can use without an `import` (it is in the package `java.lang`, which Java '
     'imports by itself).',
     'import math\nprint(math.sqrt(16))\nprint(math.pow(2, 10))\nprint(math.ceil(4.3), math.floor(4.7))',
     'System.out.println(Math.sqrt(16));\nSystem.out.println(Math.pow(2, 10));\n'
     'System.out.println(Math.ceil(4.3) + " " + Math.floor(4.7));',
     lambda po, jo: po == '4.0\n1024.0\n5 4' and jo == '4.0\n1024.0\n5.0 4.0',
     'Look at the last line. Python\'s `ceil()` and `floor()` give an **int** (5 and 4); Java\'s give a **double** '
     '(5.0 and 4.0), Java\'s float type. Both `pow()` functions give a float, as section 16.4 says of `math.pow()`.'),
    ('2. Forgetting the import',
     'The same first line without `import math`: Python does not know the name `math`. Java needs nothing.',
     'print(math.sqrt(16))',
     'System.out.println(Math.sqrt(16));',
     lambda po, jo: po == "NameError: name 'math' is not defined. Did you forget to import 'math'?" and jo == '4.0',
     'For anything outside `java.lang`, such as the random numbers below, Java too needs an `import` line, or the full '
     'name.'),
    ('3. The two constants',
     'Python\'s `math.pi` and `math.e` are Java\'s `Math.PI` and `Math.E`: the same float values, written in capitals in '
     'Java because they never change (the convention of Chapter 6).',
     'import math\nprint(math.pi)\nprint(math.e)',
     'System.out.println(Math.PI);\nSystem.out.println(Math.E);',
     lambda po, jo: po == '3.141592653589793\n2.718281828459045' and jo == po, ''),
    ('4. Ten dice throws with a seed',
     'Python\'s `random.randint(1, 6)` includes both ends. Java makes a **random-number object** with `new '
     'java.util.Random(16)` (16 is the seed) and asks it for `nextInt(6)`, a whole number from 0 up to, not including, '
     '6, like `randrange(6)`; adding 1 gives 1 to 6.',
     'import random\nrandom.seed(16)\nfor i in range(10):\n    print(random.randint(1, 6), end=" ")',
     'java.util.Random r = new java.util.Random(16);\nfor (int i = 0; i < 10; i++) {\n'
     '    System.out.print((r.nextInt(6) + 1) + " ");\n}',
     lambda po, jo: dice_ok(po) and dice_ok(jo) and po.split() != jo.split(),
     'Both give ten throws from 1 to 6, and both repeat them in every run because of the seed; but the two lists '
     'differ, because each language has its own pseudo-random formula. A seed repeats numbers only in the same '
     'language (and the same version).'),
    ('5. The mean of the week',
     'Python has the module `statistics`. Java\'s library has no such module for a list of numbers: the programmer adds '
     'them in a loop and divides, as Chapter 13 did without the module.',
     'import statistics\nsales = [12, 7, 15, 9, 15, 4, 11]\nprint(statistics.mean(sales))',
     'int[] sales = {12, 7, 15, 9, 15, 4, 11};\nint total = 0;\nfor (int s : sales) {\n    total = total + s;\n}\n'
     'System.out.println((double) total / sales.length);',
     lambda po, jo: po == '10.428571428571429' and jo == po,
     '`(double) total` turns the int total into a double first; without it, Java would divide two ints and drop the '
     'fraction, giving 10, like Python\'s `//`.'),
]


def main():
    t = head('Compare: modules in Python, Java and C', 'Compare (further study)',
             'Where three languages keep their ready-made functions, how a program asks for them, and what they give. '
             'Each program was really run.')
    t += further_box(
        'You do not need Java or C for the exam. This page shows that the idea of the chapter (ready-made functions kept '
        'in a module, asked for by name) is in other languages too: Java\'s **packages and classes**, C\'s **header '
        'files and libraries**.')
    t += ('| Feature | Python | Java | C |\n|---|---|---|---|\n'
          '| Where `sqrt()` is kept | module `math` | class `Math` (package `java.lang`) | library `math`, header `math.h` |\n'
          '| How a program asks for it | `import math` | nothing for `java.lang`; `import java.util.Random;` for others | '
          '`#include <math.h>` |\n'
          '| A call | `math.sqrt(16)` | `Math.sqrt(16)` | `sqrt(16)` |\n'
          '| `ceil()` gives | an int | a double | a double |\n'
          '| A random whole number | `random.randint(1, 6)` | `new java.util.Random().nextInt(6) + 1` | `rand() % 6 + 1` |\n'
          '| Mean, median, mode | module `statistics` | written by the programmer | written by the programmer |\n\n'
          'Java programs normally write `import java.util.Random;` at the top and then `Random` alone; the programs below '
          'are only the body of `main()`, so they write the full name `java.util.Random`.\n\n')
    for title, before, p, j, test, after in CASES:
        po, jo = py(p), C.java(j)
        ok(test(po, jo), (title, po, jo))
        t += f'## {title}\n\n{before}\n\n' + two(p, j, po, jo) + (f'{after}\n\n' if after else '')
    t += ('## And C?\n\nA C program asks for ready-made functions with a line at the top, `#include <math.h>`, which tells '
          'the compiler the names and types of the functions of the maths library: `sqrt()`, `pow()`, `ceil()`, '
          '`floor()`, `fabs()`, `sin()`, `cos()` and `tan()` have the same names as in Python\'s `math`, and all give a '
          '`double`. C has no `pi` in its standard; many compilers give `M_PI`. Random numbers come from `rand()` in '
          '`stdlib.h`, a whole number from 0 to a large maximum; `rand() % 6 + 1` makes a dice throw, and `srand(16)` '
          'sets the seed. C has no module for the mean, median or mode: the programmer writes them.\n\n'
          'So the three languages give the same idea three ways: Python\'s modules, imported by name; Java\'s classes in '
          'packages; C\'s libraries, described to the compiler by header files.\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    ok(v[0].isdigit(), v)
    t += (f'---\n\n*Every program on this page was run: Python {PYV} and Java {v} (compiled with javac). C is described '
          'in words (no C compiler was used).*\n')
    write('compare-modules-in-java-and-c.md', t, foot=False)
    print(f'{checks[0]} checks')


if __name__ == '__main__':
    main()
