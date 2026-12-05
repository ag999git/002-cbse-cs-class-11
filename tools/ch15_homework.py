"""Chapter 15 homework sheets and their answer key (5 Dec 2026; online plan ch15-online-plan-v4-1.md, O21), as Chapters
9 to 14: three sheets without answers (A short answers; B what Python gives: values and short programs; C write the
program), and the key on its own page, so that a teacher can give the sheets and keep the key. The dictionaries are new
(none is on the question pages or in print); every value, screen and message is made by Python, and every model program
is run.
Run from the repository root:  py -3.12 tools/ch15_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch15_common import D, PYV, checks, evals, ok, screen  # noqa: E402

SHORT = [
    ('What is a key-value pair? Name the key and the value in `{"Gym": 900}`.',
     'One entry of a dictionary: a key with the value it maps to. The key is `"Gym"`, the value is `900`.', '15.1'),
    ('Why can a list not be a key of a dictionary, while a tuple can?',
     'A key must be immutable (hashable): a list can change after it is stored, so Python refuses it '
     "(`TypeError: unhashable type: 'list'`); a tuple of numbers or strings cannot change.", '15.2'),
    ('For `fees = {"Gym": 900, "Art": 450}`, what do `fees["Yoga"]` and `fees.get("Yoga")` give? Why are they different?',
     '`fees["Yoga"]` stops the program with `KeyError: \'Yoga\'`; `fees.get("Yoga")` gives `None`: `get()` is the safe '
     'read for a key that may be missing.', '15.3'),
    ('Write one statement that adds the key `"Yoga"` with the value 700 to `fees`, and one that changes the fee for `"Art"` '
     'to 500. Why do both use the same form?',
     '`fees["Yoga"] = 700` and `fees["Art"] = 500`. Assignment to `d[key]` adds the pair when the key is new and '
     'replaces the value when the key is already there.', '15.4'),
    ('Differentiate between `del d[k]` and `d.pop(k)`.',
     'Both remove the pair with key `k` (and both give `KeyError` if it is missing). `del` is a statement and gives '
     'back nothing; `pop()` gives back the value that was removed, and `pop(k, default)` gives the default instead of '
     'an error.', '15.4'),
    ('What does `for x in d:` give in `x`, one turn at a time? How do you get the keys and the values together?',
     'The keys, in the order they were added. `for k, v in d.items():` gives each key with its value.', '15.5'),
    ('What do `len()`, `max()` and `sorted()` work on when given a dictionary?',
     'On its keys: `len(d)` counts the pairs, `max(d)` is the largest key, `sorted(d)` is a list of the keys in order.',
     '15.6'),
    ('After `b = a` and `c = a.copy()`, `a["x"] = 1` is run. Which of `b` and `c` show the new pair? Why?',
     '`b` shows it: `b` is a second name for the same dictionary. `c` does not: `copy()` made a new dictionary.', '15.7'),
]

F = 'f = {"Gym": 900, "Music": 600, "Art": 450, "Yoga": 700}'
VALUES = [
    ('f["Music"]', F), ('f.get("Dance", 0)', F), ('len(f)', F), ('list(f)[-1]', F), ('"Art" in f', F),
    ('600 in f', F), ('max(f)', F), ('sorted(f.values())[0]', F), ('f.pop("Gym") + len(f)', F),
    ('{1: "a", 1.0: "b"}', ''), ('dict([("x", 2), ("y", 3)])["y"]', ''), ('{"a": 1} == {"a": 1.0}', ''),
]

PROGRAMS = [
    ('d = {"p": 1, "q": 2}\ne = d\nd["r"] = 3\nprint(e, len(e))', ()),
    ('marks = {"Asha": 72, "Ravi": 58, "Neha": 81}\nfor name in marks:\n    if marks[name] > 60:\n        print(name, marks[name] + 5)', ()),
    ('count = {}\nfor ch in "level":\n    count[ch] = count.get(ch, 0) + 1\nprint(count)', ()),
]

WRITE = [
    ('Read the names of five subjects and their marks, store them in a dictionary, then print the subject with the '
     'highest marks.',
     'marks = {}\nfor i in range(5):\n    s = input("Subject: ")\n    marks[s] = int(input("Marks: "))\nbest = ""\n'
     'for s in marks:\n    if best == "" or marks[s] > marks[best]:\n        best = s\nprint(best, marks[best])',
     ('Maths', '78', 'Physics', '91', 'English', '84', 'Chemistry', '66', 'CS', '88')),
    ('Read a sentence and print a dictionary of how many times each word appears.',
     'count = {}\nfor w in input("Sentence: ").split():\n    count[w] = count.get(w, 0) + 1\nprint(count)',
     ('to be or not to be',)),
    ('A dictionary maps item names to prices. Read a budget and print every item that costs no more than the budget, '
     'and how many there are.',
     'prices = {"Cap": 350, "Belt": 799, "Socks": 199, "Jeans": 1999}\nbudget = int(input("Budget: "))\nn = 0\n'
     'for item, p in prices.items():\n    if p <= budget:\n        print(item, p)\n        n = n + 1\nprint(n, "items")',
     ('800',)),
    ('Read the names and phone numbers of three friends into a dictionary. Then read a name and print the number, or '
     '"Not found".',
     'book = {}\nfor i in range(3):\n    name = input("Name: ")\n    book[name] = input("Phone: ")\n'
     'who = input("Search: ")\nprint(book.get(who, "Not found"))',
     ('Asha', '98100 11111', 'Ravi', '98100 22222', 'Neha', '98100 33333', 'Ravi')),
]


def indent(s, k=3):
    return '\n'.join(' ' * k + ln for ln in s.split('\n'))


def main():
    hw = ('# Homework sheets: Chapter 15\n\n*Chapter 15 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 15\n\n*Chapter 15 · Practice. Every value and every screen was '
           f'made by running Python {PYV}; every model program was run.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    # Sheet A's facts, by Python
    ok(screen('d = {[1, 2]: "x"}')[1] == "TypeError: unhashable type: 'list'")
    ok(screen('fees = {"Gym": 900, "Art": 450}\nprint(fees["Yoga"])')[1] == "KeyError: 'Yoga'")
    rs = evals('fees = {"Gym": 900, "Art": 450}', ['fees.get("Yoga")', 'fees.pop("Art")', 'fees.pop("Zz", 0)'])
    ok([r[1] for r in rs] == ['None', '450', '0'], rs)
    ok(screen('fees = {"Gym": 900, "Art": 450}\nfees["Yoga"] = 700\nfees["Art"] = 500\nprint(fees)')[0]
       == "{'Gym': 900, 'Art': 500, 'Yoga': 700}\n")
    ok(screen('d = {"a": 1}\ndel d["b"]')[1] == "KeyError: 'b'")
    ok(screen('d = {"a": 1}\nx = d.pop("b")')[1] == "KeyError: 'b'")
    ok(screen('a = {}\nb = a\nc = a.copy()\na["x"] = 1\nprint(b, c)')[0] == "{'x': 1} {}\n")
    rs = evals('d = {"q": 3, "b": 9, "m": 1}', ['len(d)', 'max(d)', 'sorted(d)', 'list(d)'])
    ok([r[1] for r in rs] == ['3', "'q'", "['b', 'm', 'q']", "['q', 'b', 'm']"], rs)

    hw += ('\n## Sheet B: what does Python give? (1 mark each, 2 for a program)\n\nWrite the value of each expression '
           '(or the error), then what each program prints. Each expression starts again from the dictionary as written.\n\n')
    key += '\n## Sheet B\n\n'
    n = 0
    key_rows = []
    last = None
    for e, setup in VALUES:
        if setup != last:
            hw += (f'\nWith `{setup}`:\n\n' if setup else '\nWith no setup:\n\n')
            last = setup
        r = evals(setup, [e])[0]
        ok(r[0] == 'value', (e, r))
        n += 1
        hw += f'{n}. `{e}`\n'
        key_rows.append(f'{n}. `{r[1]}`')
    key += '\n'.join(key_rows) + '\n\n'
    hw += '\n'
    for src, typed in PROGRAMS:
        n += 1
        out, msg = screen(src, typed)
        ok(msg == '', (src, msg))
        hw += f'{n}. What does this program print?\n\n   ```python\n{indent(src)}\n   ```\n\n'
        key += f'{n}. The screen:\n\n   ```text\n{indent(out.rstrip())}\n   ```\n\n'
    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += '\n## Sheet C\n\nEach is one possible program; each was run.\n\n'
    for i, (task, src, typed) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (task, msg))
        hw += f'{i}. {task}\n'
        key += (f'{i}. A program:\n\n   ```python\n{indent(src)}\n   ```\n\n   *A run:*\n\n   ```text\n'
                f'{indent(out.rstrip())}\n   ```\n\n')
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {n} + {len(WRITE)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
