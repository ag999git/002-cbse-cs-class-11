"""Chapter 12 online page O18 "Compare: strings in Python, Java and C" (4 Dec 2026; online plan ch12-online-plan-v3-1.md,
O-F approved: Further study; BOOK-METHOD 6.14: other languages in words in print, their code online).
Python is run (a fresh interpreter); Java is compiled and run (javac, java) by tools/ch07_compare.py. C has no compiler
on this computer: C is described in words. Every output on the page is real, and each is tested below.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added:
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" py -3.12 tools/ch12_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch12_common import PYV, checks, further_box, head, last_line, ok, traceback_of, write  # noqa: E402


def py(src):
    """What the screen shows: the printed lines, then the last line of Python's error (if any)."""
    out, err = traceback_of(src + '\n')
    return (out + last_line(err)).strip()


def two(p, j, po, jo):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{C.fence("python", p)}\n{C.fence("text", po)}'
            f'\n</div>\n\n<div markdown>\n**Java**\n\n{C.fence("java", j)}\n{C.fence("text", jo)}\n</div>\n\n</div>\n\n')


# (title, words before, Python, Java, test of the two outputs, words after)
CASES = [
    ('1. The length and one character',
     'Both languages count positions from 0. Python writes the position in square brackets; Java calls a method, '
     '`charAt()`. Java\'s length is a method too, `length()`.',
     'code = "TSH-BLU-M-0499"\nprint(len(code))\nprint(code[0], code[8])',
     'String code = "TSH-BLU-M-0499";\nSystem.out.println(code.length());\nSystem.out.println(code.charAt(0) + " " + code.charAt(8));',
     lambda po, jo: po == '14\nT M' and jo == '14\nT M',
     'Java has a separate type for one character, `char`, written in single quotes: `\'T\'` is a `char`, `"T"` a '
     '`String`. Python has no such type: `code[0]` is a string of length 1 (section 12.2).'),
    ('2. The last character: no negative positions in Java',
     'Python\'s `code[-1]` counts back from the end. Java has no backward positions: the last character is at '
     '`length() - 1`, and a negative position stops the program.',
     'code = "TSH-BLU-M-0499"\nprint(code[-1])\nprint(code[len(code) - 1])',
     'String code = "TSH-BLU-M-0499";\nSystem.out.println(code.charAt(code.length() - 1));\nSystem.out.println(code.charAt(-1));',
     lambda po, jo: po == '9\n9' and jo.startswith('9\nrun-time error: StringIndexOutOfBoundsException'),
     'Both languages stop at a position that does not exist: Python with `IndexError`, Java with '
     '`StringIndexOutOfBoundsException`. In Java, −1 is simply one of those positions.'),
    ('3. Immutable in both',
     'A Java `String` cannot be changed either. Python refuses when the line runs (`TypeError`); Java refuses before '
     'anything runs, because `charAt(0)` gives a value, and a value cannot be given a new value.',
     'code = "TSH"\nprint("Start")\ncode[0] = "P"',
     'String code = "TSH";\nSystem.out.println("Start");\ncode.charAt(0) = \'P\';',
     lambda po, jo: po == "Start\nTypeError: 'str' object does not support item assignment"
     and jo.startswith('compile error') and 'Start' not in jo,
     'In both languages the cure is the same (section 12.3): build a new string and tie the name to it.'),
    ('4. A slice: substring(), with the stop left out',
     'Java\'s `substring(start, stop)` follows the same rule as Python\'s slice: from `start` up to `stop`, the stop '
     'left out, so it gives stop − start characters. Java has no step, and no slice past the end.',
     'code = "TSH-BLU-M-0499"\nprint(code[4:7])\nprint(code[10:])\nprint(code[10:100])',
     'String code = "TSH-BLU-M-0499";\nSystem.out.println(code.substring(4, 7));\nSystem.out.println(code.substring(10));\nSystem.out.println(code.substring(10, 100));',
     lambda po, jo: po == 'BLU\n0499\n0499' and jo.startswith('BLU\n0499\nrun-time error: StringIndexOutOfBoundsException'),
     'Python\'s slice cuts what is there (section 12.6); Java\'s `substring()` stops the program when a number lies '
     'beyond the string.'),
    ('5. Joining a number to a string',
     'Python\'s `+` will not join a string and a number: `str()` must turn the number into text first (section 12.5). '
     'Java\'s `+` turns the number into text by itself.',
     'print("Rs " + str(499))\nprint("Rs " + 499)',
     'System.out.println("Rs " + 499);',
     lambda po, jo: po == 'Rs 499\nTypeError: can only concatenate str (not "int") to str' and jo == 'Rs 499',
     'Python asks you to say what you mean; Java guesses. Neither is wrong, but in Python the mistake is a `TypeError`.'),
    ('6. Are two strings equal? == in Python, equals() in Java',
     'In Python, `==` compares the characters. In Java, `==` between two strings asks whether they are the **same '
     'object**, and two strings with the same characters made separately are not; Java compares the characters with '
     '`equals()`.',
     'a = "TSH"\nb = "".join(["T", "S", "H"])\nprint(a == b)',
     'String a = "TSH";\nString b = new String("TSH");\nSystem.out.println(a == b);\nSystem.out.println(a.equals(b));',
     lambda po, jo: po == 'True' and jo == 'false\ntrue',
     'This is one of the commonest mistakes of students who learn Java after Python. (`join()` makes a new string '
     'from parts; it is taught in Chapter 13.)'),
    ('7. The same methods, other names',
     'Java\'s string methods do the same work under other names: `toUpperCase()` for `upper()`, `indexOf()` for '
     '`find()` (−1 when the text is not there), `trim()` for `strip()`.',
     'coupon = " save10"\nprint(coupon.strip().upper())\nprint("TSH-BLU".find("BLU"), "TSH-BLU".find("RED"))',
     'String coupon = " save10";\nSystem.out.println(coupon.trim().toUpperCase());\nSystem.out.println("TSH-BLU".indexOf("BLU") + " " + "TSH-BLU".indexOf("RED"));',
     lambda po, jo: po == 'SAVE10\n4 -1' and jo == 'SAVE10\n4 -1',
     'And as in Python, a Java string method never changes the string: it gives back a new one.'),
]


def main():
    t = head('Compare: strings in Python, Java and C', 'Compare (further study)',
             'How three languages store a string, reach its characters, and whether they let it change. Each program '
             'was really run.')
    t += further_box(
        'You do not need Java or C for the exam. This page shows that the ideas of Chapter 12 (positions from 0, a '
        'string that cannot change, a part cut out by a start and a stop) are not special to Python: Java has them '
        'too, with other names. C is different, and shows why the rules exist.')
    t += ('| Feature | Python | Java | C |\n|---|---|---|---|\n'
          '| One character | a string of length 1 | a `char` | a `char` |\n'
          '| Positions | from 0; also backward from −1 | from 0 only | from 0 only |\n'
          '| A position not there | `IndexError` | `StringIndexOutOfBoundsException` | not checked |\n'
          '| Can a character be changed? | no: immutable | no: immutable | yes |\n'
          '| A part of a string | slice `s[a:b:c]` | `substring(a, b)` | no operator: copy the characters |\n'
          '| Same characters? | `==` | `equals()` | `strcmp()` |\n\n')
    for title, before, p, j, test, after in CASES:
        po, jo = py(p), C.java(j)
        ok(test(po, jo), (title, po, jo))
        t += f'## {title}\n\n{before}\n\n' + two(p, j, po, jo) + (f'{after}\n\n' if after else '')
    t += ('## And C?\n\nC has no string type. A string in C is a **row of characters** in memory (an array of '
          '`char`), and its end is marked by a special character with the code 0, written `\\0`. The word "TSH" takes '
          'four places: `T`, `S`, `H` and `\\0`. To find the length, C counts the characters up to the `\\0` '
          '(`strlen()`), so the length is not stored anywhere.\n\n'
          'A C string **can be changed**: `code[0] = \'P\';` simply writes a new character into the first place. And C '
          'does **not** check positions: writing to a place beyond the end overwrites whatever memory lies there, and '
          'a string that has lost its `\\0` makes `strlen()` keep counting into memory that is not part of it. Such '
          'mistakes have caused many security problems in real programs. This is one reason Python and Java make '
          'strings immutable and check every position, even though it costs a little time.\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    ok(v[0].isdigit(), v)
    t += (f'---\n\n*Every program on this page was run: Python {PYV} and Java {v} (compiled with javac). C is described '
          'in words (no C compiler was used).*\n')
    write('compare-strings-in-java-and-c.md', t, foot=False)
    print(f'{checks[0]} checks')


if __name__ == '__main__':
    main()
