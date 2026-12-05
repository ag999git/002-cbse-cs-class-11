"""Chapter 15 online page O19 "Compare: dictionaries in Python, maps in Java, and C" (5 Dec 2026; online plan
ch15-online-plan-v4-1.md, O-F approved: Further study; BOOK-METHOD 6.14: other languages in words in print, their code
online). Python is run (a fresh interpreter); Java is compiled and run (javac, java) by tools/ch07_compare.py, whose
main() body has no import lines, so the page writes java.util.HashMap in full and says so. C has no compiler on this
computer: C is described in words. Every output on the page is real, and each is tested below.
On the toshiba computer javac is not on the PATH: run with the JDK's bin folder added:
  PATH="/c/Program Files/Microsoft/jdk-21.0.13.102-hotspot/bin:$PATH" py -3.12 tools/ch15_compare.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as C  # noqa: E402
from ch15_common import PYV, checks, further_box, head, last_line, ok, traceback_of, write  # noqa: E402


def py(src):
    """What the screen shows: the printed lines, then the last line of Python's error (if any)."""
    out, err = traceback_of(src + '\n')
    return (out + last_line(err)).strip()


def two(p, j, po, jo):
    return (f'<div class="grid" markdown>\n\n<div markdown>\n**Python**\n\n{C.fence("python", p)}\n{C.fence("text", po)}'
            f'\n</div>\n\n<div markdown>\n**Java**\n\n{C.fence("java", j)}\n{C.fence("text", jo)}\n</div>\n\n</div>\n\n')


PD = 'prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}\n'
JH = ('java.util.HashMap<String, Integer> prices = new java.util.HashMap<>();\n'
      'prices.put("T-shirt", 499);\nprices.put("Jeans", 1299);\nprices.put("Cap", 349);\n')
JL = JH.replace('HashMap', 'LinkedHashMap')


def same_pairs(jo):
    """Java's printed map {Belt=799, ...} holds the same three pairs, in any order."""
    return jo.startswith('{') and set(jo.strip('{}').split(', ')) == {'T-shirt=499', 'Jeans=1299', 'Cap=349'}


# (title, words before, Python, Java, test of the two outputs, words after)
CASES = [
    ('1. Making a dictionary',
     'Python writes the pairs between curly brackets. Java makes an empty **map** with `new`, says the type of the keys '
     'and of the values in angle brackets (`<String, Integer>`), and adds the pairs one by one with `put()`.',
     PD + 'print(prices)',
     JH + 'System.out.println(prices);',
     lambda po, jo: po == "{'T-shirt': 499, 'Jeans': 1299, 'Cap': 349}" and same_pairs(jo)
     and not jo.startswith('{T-shirt'),
     'Look at the order. Python keeps the pairs in the order they were added (section 15.5). A Java `HashMap` does '
     'not promise any order: here it printed `Cap` first, as the table inside it happens to hold the pairs.'),
    ('2. Keeping the order',
     'Java has a second kind of map, `LinkedHashMap`, which keeps the order in which the pairs were added, as a '
     'Python dictionary does.',
     PD + 'print(list(prices))',
     JL + 'System.out.println(prices.keySet());',
     lambda po, jo: po == "['T-shirt', 'Jeans', 'Cap']" and jo == '[T-shirt, Jeans, Cap]',
     'Python chose one kind of dictionary for everything; Java offers several and the programmer picks one.'),
    ('3. Reading a value, and a missing key',
     'Both read a value by its key. For a key that is not there, Python\'s square brackets stop the program with '
     '`KeyError`; Java\'s `get()` gives back `null` (Java\'s "nothing", like Python\'s `None`), as Python\'s own `get()` does.',
     PD + 'print(prices["Cap"])\nprint(prices.get("Hat"))\nprint(prices["Hat"])',
     JH + 'System.out.println(prices.get("Cap"));\nSystem.out.println(prices.get("Hat"));',
     lambda po, jo: po == "349\nNone\nKeyError: 'Hat'" and jo == '349\nnull',
     'Java\'s `getOrDefault("Hat", 0)` is Python\'s `get("Hat", 0)`.'),
    ('4. Adding, changing and removing',
     'One method adds a new key or replaces the value of a key that is there: Python\'s `d[k] = v`, Java\'s `put()`. '
     'Python\'s `pop()` and Java\'s `remove()` both give back the value they removed.',
     PD + 'prices["Hat"] = 299\nprices["Cap"] = 450\nx = prices.pop("Jeans")\nprint(x, len(prices))',
     JH + 'prices.put("Hat", 299);\nprices.put("Cap", 450);\nint x = prices.remove("Jeans");\n'
          'System.out.println(x + " " + prices.size());',
     lambda po, jo: po == '1299 3' and jo == '1299 3', ''),
    ('5. Going through the pairs',
     'Python\'s `for k, v in d.items():` unpacks each pair into two names. Java goes through the map\'s **entries** and '
     'asks each one for its key and its value.',
     PD + 'for item, p in prices.items():\n    print(item, p)',
     JL + 'for (var e : prices.entrySet()) {\n    System.out.println(e.getKey() + " " + e.getValue());\n}',
     lambda po, jo: po == 'T-shirt 499\nJeans 1299\nCap 349' and jo == po, ''),
    ('6. Counting',
     'The counting pattern of section 15.9 is the same in both: read the count so far, 0 for a new key, and add one.',
     'counts = {}\nfor ch in "banana":\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts)',
     'java.util.LinkedHashMap<Character, Integer> counts = new java.util.LinkedHashMap<>();\n'
     'for (char ch : "banana".toCharArray()) {\n    counts.put(ch, counts.getOrDefault(ch, 0) + 1);\n}\n'
     'System.out.println(counts);',
     lambda po, jo: po == "{'b': 1, 'a': 3, 'n': 2}" and jo == '{b=1, a=3, n=2}', ''),
    ('7. Types fixed in advance',
     'A Python dictionary takes keys and values of any immutable type, mixed. A Java map was declared with one type for '
     'the keys and one for the values, and the compiler refuses anything else before the program runs.',
     PD + 'prices[1] = "free"\nprint(prices)',
     JH + 'prices.put(1, "free");',
     lambda po, jo: po == "{'T-shirt': 499, 'Jeans': 1299, 'Cap': 349, 1: 'free'}" and jo.startswith('compile error'),
     'Python accepted a key of another type and a value of another type: allowed, but rarely what a program wants.'),
]


def main():
    t = head('Compare: dictionaries in Python, maps in Java, and C', 'Compare (further study)',
             'How three languages keep pairs of a key and a value: how they are made, read, changed and gone through, '
             'and what each does with a missing key. Each program was really run.')
    t += further_box(
        'You do not need Java or C for the exam. This page shows that the idea of the chapter (reach a value by a key, '
        'not a position) is in other languages too, under other names: a **map** in Java, a **hash table** that a C '
        'programmer writes.')
    t += ('| Feature | Python dictionary | Java `HashMap` | C |\n|---|---|---|---|\n'
          '| Built in | yes: `{}` | yes, in the library: `java.util.HashMap` | no: the programmer writes it |\n'
          '| Types of keys and values | any (keys immutable), mixed | declared: `<String, Integer>` | declared by the programmer |\n'
          '| Reading a missing key | `d[k]`: `KeyError`; `d.get(k)`: `None` | `get(k)`: `null` | what the programmer wrote |\n'
          '| Order of the pairs | the order they were added | no order promised (`LinkedHashMap` keeps it) | what the programmer wrote |\n'
          '| Add or change | `d[k] = v` | `put(k, v)` | a function the programmer wrote |\n\n'
          'Java programs normally write `import java.util.HashMap;` at the top and then `HashMap` alone; the programs '
          'below are only the body of `main()`, so they write the full name `java.util.HashMap`.\n\n')
    for title, before, p, j, test, after in CASES:
        po, jo = py(p), C.java(j)
        ok(test(po, jo), (title, po, jo))
        t += f'## {title}\n\n{before}\n\n' + two(p, j, po, jo) + (f'{after}\n\n' if after else '')
    t += ('## And C?\n\nC has no dictionary. The simplest way is two arrays side by side, one of keys and one of values, '
          'and a loop that compares the key looked for with each key in turn: the slow search of section 15.1, which '
          'grows with the number of pairs. A fast C program writes its own **hash table**: an array of slots, and a '
          'function that turns each key into a slot number, so that a key is found in one step. That is what Python\'s '
          'dictionary and Java\'s `HashMap` do inside, already written and tested.\n\n'
          'So the three languages give the same idea three ways: Python as a type of the language, Java as a class in '
          'its library, and C as something the programmer builds.\n\n')
    v = C.java('System.out.println(System.getProperty("java.version"));')
    ok(v[0].isdigit(), v)
    t += (f'---\n\n*Every program on this page was run: Python {PYV} and Java {v} (compiled with javac). C is described '
          'in words (no C compiler was used).*\n')
    write('compare-dictionaries-in-java-and-c.md', t, foot=False)
    print(f'{checks[0]} checks')


if __name__ == '__main__':
    main()
