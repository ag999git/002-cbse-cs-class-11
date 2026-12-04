"""Chapter 13 online page O19 "Compare: lists in Python, arrays in Java and C" (4 Dec 2026; online plan
ch13-online-plan-v4-1.md, O-F approved: Further study; BOOK-METHOD 6.14: other languages in words in print, their code
online). Python is run (a fresh interpreter); Java is compiled and run (javac, java) by tools/ch07_compare.py. C has no
compiler on this computer: C is described in words. Every output on the page is real, and each is tested below.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added:
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" py -3.12 tools/ch13_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch13_common import PYV, checks, further_box, head, last_line, ok, traceback_of, write  # noqa: E402


def py(src):
    """What the screen shows: the printed lines, then the last line of Python's error (if any)."""
    out, err = traceback_of(src + '\n')
    return (out + last_line(err)).strip()


def two(p, j, po, jo):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{C.fence("python", p)}\n{C.fence("text", po)}'
            f'\n</div>\n\n<div markdown>\n**Java**\n\n{C.fence("java", j)}\n{C.fence("text", jo)}\n</div>\n\n</div>\n\n')


A = 'java.util.Arrays'
AL = 'java.util.ArrayList'
# (title, words before, Python, Java, test of the two outputs, words after)
CASES = [
    ('1. Making a list and an array',
     'Python writes a list in square brackets. A Java **array** names the type of its items (`String[]`, an array of '
     'strings) and is written in braces; its length is `length`, without brackets.',
     'cart = ["T-shirt", "Jeans", "Cap"]\nprint(cart, len(cart))',
     f'String[] cart = {{"T-shirt", "Jeans", "Cap"}};\nSystem.out.println({A}.toString(cart) + " " + cart.length);',
     lambda po, jo: po == "['T-shirt', 'Jeans', 'Cap'] 3" and jo == '[T-shirt, Jeans, Cap] 3',
     'Java cannot print an array directly: `Arrays.toString()` makes a string of it.'),
    ('2. One type for every item',
     'A Python list may mix types. Every item of a Java array has the type the array was made with; anything else is '
     'refused by the compiler, before the program runs.',
     'row = ["Riya", 78, 91]\nprint(row)',
     'int[] marks = {78, 91};\nmarks[0] = "Riya";',
     lambda po, jo: po == "['Riya', 78, 91]" and jo.startswith('compile error'),
     'Java keeps a mixed row in a **class** of its own (object-oriented programming, not in this course); Python keeps '
     'it in a list.'),
    ('3. A fixed size',
     'A Python list grows when an item is appended. A Java array has the size it was made with: there is no position '
     '3 in an array of 3, and nothing can be added.',
     'cart = ["T-shirt", "Jeans", "Cap"]\ncart.append("Belt")\nprint(cart, len(cart))',
     'String[] cart = {"T-shirt", "Jeans", "Cap"};\ncart[3] = "Belt";',
     lambda po, jo: po == "['T-shirt', 'Jeans', 'Cap', 'Belt'] 4" and jo == 'run-time error: ArrayIndexOutOfBoundsException',
     'To "add" to a Java array, a new, longer array is made and every item copied into it.'),
    ('4. Java\'s ArrayList: a list that grows',
     'For a row that must grow and shrink, Java has the class `ArrayList`. Its methods do the work of Python\'s list '
     'methods under other names: `add()` for `append()`, `remove()` (by value too), `size()` for `len()`.',
     'cart = ["T-shirt", "Jeans", "Cap"]\ncart.append("Belt")\ncart.remove("Jeans")\nprint(cart, len(cart))',
     f'{AL}<String> cart = new {AL}<>(java.util.List.of("T-shirt", "Jeans", "Cap"));\ncart.add("Belt");\n'
     'cart.remove("Jeans");\nSystem.out.println(cart + " " + cart.size());',
     lambda po, jo: po == "['T-shirt', 'Cap', 'Belt'] 3" and jo == '[T-shirt, Cap, Belt] 3',
     'An `ArrayList` still holds one type, written in the angle brackets: `<String>`.'),
    ('5. No negative positions in Java',
     'Python\'s `cart[-1]` is the last item. Java has no backward positions: the last item is at `length - 1`, and −1 '
     'stops the program.',
     'cart = ["T-shirt", "Jeans", "Cap"]\nprint(cart[-1])\nprint(cart[len(cart) - 1])',
     'String[] cart = {"T-shirt", "Jeans", "Cap"};\nSystem.out.println(cart[cart.length - 1]);\nSystem.out.println(cart[-1]);',
     lambda po, jo: po == 'Cap\nCap' and jo == 'Cap\nrun-time error: ArrayIndexOutOfBoundsException', ''),
    ('6. Two names for one array',
     'As in Python (section 13.4), assigning an array to a second name makes no copy: both names refer to one array. '
     'Java copies an array with `clone()`, as Python copies a list with `[:]`.',
     'a = [1, 2]\nb = a\nb[0] = 9\nc = a[:]\nc[1] = 5\nprint(a[0], a[1])',
     'int[] a = {1, 2};\nint[] b = a;\nb[0] = 9;\nint[] c = a.clone();\nc[1] = 5;\nSystem.out.println(a[0] + " " + a[1]);',
     lambda po, jo: po == '9 2' and jo == '9 2',
     'The idea of section 13.4 is not special to Python.'),
    ('7. Sorting in place',
     'Python\'s `sort()` sorts the list itself; Java\'s `Arrays.sort()` sorts the array itself.',
     'nums = [12, 7, 15, 9]\nnums.sort()\nprint(nums)',
     f'int[] nums = {{12, 7, 15, 9}};\n{A}.sort(nums);\nSystem.out.println({A}.toString(nums));',
     lambda po, jo: po == '[7, 9, 12, 15]' and jo == '[7, 9, 12, 15]', ''),
]


def main():
    t = head('Compare: lists in Python, arrays in Java and C', 'Compare (further study)',
             'How three languages keep a row of values: whether it can grow, whether its items may differ in type, and '
             'how positions work. Each program was really run.')
    t += further_box(
        'You do not need Java or C for the exam. Section 13.1 says in words that a Java or C array has a fixed size and '
        'one type; this page shows it running. The ideas of the chapter (positions from 0, a second name that is not '
        'a copy, sorting in place) are in Java too.')
    t += ('| Feature | Python list | Java array | Java `ArrayList` | C array |\n|---|---|---|---|---|\n'
          '| Size | grows and shrinks | fixed | grows and shrinks | fixed |\n'
          '| Types of items | any, mixed | one | one | one |\n'
          '| Positions | from 0; also from −1 backward | from 0 only | from 0 only | from 0 only |\n'
          '| A position not there | `IndexError` | `ArrayIndexOutOfBoundsException` | `IndexOutOfBoundsException` | not checked |\n'
          '| Length | `len(L)` | `a.length` | `a.size()` | not stored |\n'
          '| Copy | `L[:]`, `list(L)`, `L.copy()` | `a.clone()` | `new ArrayList<>(a)` | copy each item |\n\n')
    for title, before, p, j, test, after in CASES:
        po, jo = py(p), C.java(j)
        ok(test(po, jo), (title, po, jo))
        t += f'## {title}\n\n{before}\n\n' + two(p, j, po, jo) + (f'{after}\n\n' if after else '')
    t += ('## And C?\n\nA C array is a row of places in memory, all of one type, its size fixed when it is made: '
          '`int sales[7];` keeps seven whole numbers side by side. C does not store the length with the array, so a '
          'program must keep it in a separate variable, and C does **not** check positions: `sales[7] = 5;` writes '
          'into the memory just after the array, which belongs to something else. Mistakes of this kind have caused '
          'many security problems in real programs. Python and Java check every position, which costs a little time '
          'and saves a great deal of trouble.\n\n'
          'A Python list is built on the same idea as a C array of **references** (the "Sometimes asked" box of the '
          '[13.4 page](more-13-4-names-and-copies.md)): a row of arrows, each to a value of any type, which Python makes '
          'larger whenever the list grows.\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    ok(v[0].isdigit(), v)
    t += (f'---\n\n*Every program on this page was run: Python {PYV} and Java {v} (compiled with javac). C is described '
          'in words (no C compiler was used).*\n')
    write('compare-lists-and-arrays.md', t, foot=False)
    print(f'{checks[0]} checks')


if __name__ == '__main__':
    main()
