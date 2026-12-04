"""Chapter 14 online page O19 "Compare: tuples in Python, records in Java, structs in C" (4 Dec 2026; online plan
ch14-online-plan-v4-1.md, O-F approved: Further study; BOOK-METHOD 6.14: other languages in words in print, their code
online). Python is run (a fresh interpreter); Java is compiled and run (javac, java) by tools/ch07_compare.py; a Java
record may be declared inside main() (Java 16 and later). C has no compiler on this computer: C is described in words.
Every output on the page is real, and each is tested below.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added:
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" py -3.12 tools/ch14_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch14_common import PYV, checks, further_box, head, last_line, ok, traceback_of, write  # noqa: E402


def py(src):
    """What the screen shows: the printed lines, then the last line of Python's error (if any)."""
    out, err = traceback_of(src + '\n')
    return (out + last_line(err)).strip()


def two(p, j, po, jo):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{C.fence("python", p)}\n{C.fence("text", po)}'
            f'\n</div>\n\n<div markdown>\n**Java**\n\n{C.fence("java", j)}\n{C.fence("text", jo)}\n</div>\n\n</div>\n\n')


REC = 'record Order(String code, String item, String size, int qty, int price) {}\n'
MAKE = 'Order o = new Order("ORD-1027", "T-shirt", "M", 2, 499);\n'
TUP = 'order = ("ORD-1027", "T-shirt", "M", 2, 499)\n'
# (title, words before, Python, Java, test of the two outputs, words after)
CASES = [
    ('1. Making a record',
     'Python keeps a placed order as a tuple: five values in brackets. Java first **declares** a `record`: its name, '
     'and the name and type of every field. Then it makes one record with `new`, giving the values in the same order.',
     TUP + 'print(order)',
     REC + MAKE + 'System.out.println(o);',
     lambda po, jo: po == "('ORD-1027', 'T-shirt', 'M', 2, 499)"
     and jo == 'Order[code=ORD-1027, item=T-shirt, size=M, qty=2, price=499]',
     'Java prints each field with its name; Python prints only the values, in order.'),
    ('2. Reading a field',
     'A tuple\'s field is read by its **position**; a record\'s by its **name**, written as a call with brackets.',
     TUP + 'print(order[4])\nprint(order[3] * order[4])',
     REC + MAKE + 'System.out.println(o.price());\nSystem.out.println(o.qty() * o.price());',
     lambda po, jo: po == '499\n998' and jo == '499\n998',
     '`o.price()` says what it reads; `order[4]` needs the reader to remember that position 4 is the price.'),
    ('3. No change, in both',
     'Neither can be changed after it is made. Python stops the program when the line runs; Java refuses the line '
     'before the program can run at all, when it is compiled.',
     TUP + 'order[4] = 399',
     REC + MAKE + 'o.price = 399;',
     lambda po, jo: po == "TypeError: 'tuple' object does not support item assignment" and jo.startswith('compile error'),
     'Java\'s fields are `final`: given a value once, when the record is made.'),
    ('4. A "changed" record is a new one',
     'To "change" the price, both make a **new** record with the new value, as section 14.4 does for a tuple.',
     TUP + 'order = order[:4] + (399,)\nprint(order)',
     REC + MAKE + 'o = new Order(o.code(), o.item(), o.size(), o.qty(), 399);\nSystem.out.println(o);',
     lambda po, jo: po == "('ORD-1027', 'T-shirt', 'M', 2, 399)"
     and jo == 'Order[code=ORD-1027, item=T-shirt, size=M, qty=2, price=399]', ''),
    ('5. Types fixed in advance',
     'A tuple\'s items may be of any type, so a quantity typed as the word "two" is accepted, and the mistake shows '
     'only later. A record\'s fields have types declared in advance, and the compiler refuses the wrong one.',
     'order = ("ORD-1027", "T-shirt", "M", "two", 499)\nprint(order[3] * order[4])',
     REC + 'Order o = new Order("ORD-1027", "T-shirt", "M", "two", 499);',
     lambda po, jo: po.startswith('twotwo') and jo.startswith('compile error'),
     'Python did not stop: `"two" * 499` repeats the string 499 times (only its start is shown here). A wrong bill, '
     'and no error.'),
    ('6. Equal records',
     'Two tuples with the same items are equal; so are two Java records with the same fields (`equals()` is Java\'s '
     '`==` for values like these).',
     TUP + 'other = ("ORD-1027", "T-shirt", "M", 2, 499)\nprint(order == other)',
     REC + MAKE + 'Order other = new Order("ORD-1027", "T-shirt", "M", 2, 499);\nSystem.out.println(o.equals(other));',
     lambda po, jo: po == 'True' and jo == 'true', ''),
    ('7. Two answers at once',
     'Python\'s `divmod()` gives back a tuple, unpacked into two names in one line (section 14.6). Java has no tuple '
     'assignment: each answer is worked out on its own line.',
     'boxes, left = divmod(29, 6)\nprint(boxes, left)',
     'int boxes = 29 / 6;\nint left = 29 % 6;\nSystem.out.println(boxes + " " + left);',
     lambda po, jo: po == '4 5' and jo == '4 5',
     'Java\'s `/` between two whole numbers gives a whole number, like Python\'s `//`.'),
]


def main():
    t = head('Compare: tuples in Python, records in Java, structs in C', 'Compare (further study)',
             'How three languages keep a fixed group of values about one thing: by position or by name, with any types or '
             'fixed ones, and what happens when a program tries to change it. Each program was really run.')
    t += further_box(
        'You do not need Java or C for the exam. Section 14.10 says in words that Java has the record and C the struct; '
        'this page shows them. The ideas of the chapter (a record that cannot change, a new record instead of a '
        'changed one, two answers at once) are in Java too.')
    t += ('| Feature | Python tuple | Java record | C struct |\n|---|---|---|---|\n'
          '| Declared first | no | yes: the name and type of each field | yes: the name and type of each field |\n'
          '| A field is read by | its position: `order[4]` | its name: `o.price()` | its name: `o.price` |\n'
          '| Types of the fields | any, decided by the values | fixed in the declaration | fixed in the declaration |\n'
          '| Can a field change? | no | no | yes |\n'
          '| A wrong change is found | when the line runs | when the program is compiled | not a mistake: allowed |\n\n')
    for title, before, p, j, test, after in CASES:
        po, jo = py(p), C.java(j)
        if po.startswith('twotwo'):
            po = po[:24] + ' … (499 times)'
        ok(test(po, jo), (title, po, jo))
        t += f'## {title}\n\n{before}\n\n' + two(p, j, po, jo) + (f'{after}\n\n' if after else '')
    ok(py('print(len(("ORD-1027", "T-shirt", "M", "two", 499)[3] * 499))') == str(3 * 499))
    t += ('## And C?\n\nC keeps such a group in a **struct**: `struct order { char code[9]; int qty; int price; };` '
          'declares the fields, each with its type, and `struct order o = {"ORD-1027", 2, 499};` makes one. A field is '
          'read by its name, `o.price`, as in Java. But a C struct **can** change: `o.price = 399;` is allowed. To '
          'protect a struct, a C programmer marks it `const`, and then the compiler refuses the change, as Java does.\n\n'
          'So the three languages answer "can this group change?" in three ways: a Python tuple never, a Java record '
          'never, a C struct unless it is marked `const`. Python\'s choice between a list and a tuple (section 14.10) is '
          'the same choice, made by picking the type.\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    ok(v[0].isdigit(), v)
    t += (f'---\n\n*Every program on this page was run: Python {PYV} and Java {v} (compiled with javac). C is described '
          'in words (no C compiler was used).*\n')
    write('compare-tuples-records-and-structs.md', t, foot=False)
    print(f'{checks[0]} checks')


if __name__ == '__main__':
    main()
