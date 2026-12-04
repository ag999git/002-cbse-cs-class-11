"""Chapter 12 homework sheets and their answer key (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O20), as Chapters
9 to 11: three sheets without answers (A short answers; B what Python gives: values, slices and short programs; C write
the program), and the key on its own page, so that a teacher can give the sheets and keep the key. The strings are new
(none is on the question pages or in print); every value, screen and message is made by Python, and every model program
is run.
Run from the repository root:  py -3.12 tools/ch12_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch12_common import D, PYV, checks, evals, ok  # noqa: E402
from ch12_typed_questions import screen  # noqa: E402

SHORT = [
    ('What is the length of `"Ram  Lal"`? Explain.', 'Eight: six letters and two spaces; every space is a character.', '12.1'),
    ('For `s = "VARANASI"`, give the forward and the backward position of the first `"N"`.',
     'Forward 4, backward −4 (4 − 8).', '12.2'),
    ('Why does `s[0] = "Y"` fail for a string `s`? How do you get the changed string?',
     'A string is immutable; build a new one and tie the name to it: `s = "Y" + s[1:]`.', '12.3'),
    ('What do `\\n` and `\\t` stand for? How many characters is `"a\\tb"`?', 'A new line and a tab; 3 characters.', '12.4'),
    ('Why is `"Zoo" < "ant"` `True`, though z comes after a?',
     'Strings are compared by codes, and every capital (Z is 90) comes before every small letter (a is 97).', '12.5'),
    ('Why does `"Silk"[10]` stop the program but `"Silk"[1:10]` does not?',
     'A position must exist; a slice only marks where to cut, and Python cuts what is there: `"ilk"`.', '12.6'),
    ('Differentiate between `find()` and `index()`.',
     'Both give the first position of a substring; if it is not there, `find()` gives −1, `index()` stops with a `ValueError`.',
     '12.8'),
    ('Why is `"99.5".isdigit()` `False`? Why is `"abc123".islower()` `True`?',
     'The point is not a digit. `islower()` needs at least one letter and all letters small; the digits are ignored.',
     '12.8'),
]

# (expression, setup)
VALUES = [
    ('s[3:8]', 's = "BENGALURU"'), ('s[-3:]', 's = "BENGALURU"'), ('s[::3]', 's = "BENGALURU"'),
    ('s[6:2:-1]', 's = "BENGALURU"'), ('s.count("U")', 's = "BENGALURU"'), ('s.find("GAL")', 's = "BENGALURU"'),
    ('s.lower().capitalize()', 's = "BENGALURU"'), ('"Saree" * 2 + "!"', ''), ('"ice" in "Price"', ''),
    ('"  red tie ".strip().title()', ''), ('"10-20-30".replace("-", "+")', ''), ('ord("D") - ord("A")', ''),
]

PROGRAMS = [
    ('s = "Jodhpur"\nfor i in range(0, len(s), 3):\n    print(i, s[i])', ()),
    ('s = "Hampi 2024"\nr = ""\nfor ch in s:\n    if ch.isalpha():\n        r = ch + r\nprint(r)', ()),
    ('s = "AbCdE"\nn = 0\nfor ch in s:\n    if ch.isupper():\n        n = n + 1\nprint(n, s.lower())', ()),
]

# (task, model program, typed)
WRITE = [
    ('Read a word and print it with its first and last letters as capitals, the rest small: `"kanpur"` gives `"KanpuR"`.',
     'w = input("Word: ").lower()\nif len(w) == 1:\n    print(w.upper())\nelse:\n    print(w[0].upper() + w[1:-1] + w[-1].upper())',
     ('kanpur',)),
    ('Read a string and print how many times a character typed by the user appears in it, ignoring capitals, '
     'using a loop (not `count()`).',
     's = input("Text: ").lower()\nc = input("Character: ").lower()\nn = 0\nfor ch in s:\n    if ch == c:\n        n = n + 1\nprint(n)',
     ('Narmada', 'A')),
    ('Read a sentence and print it with the words joined by no spaces and each word starting with a capital '
     '("blue silk saree" gives "BlueSilkSaree").',
     's = input("Sentence: ").title()\nprint(s.replace(" ", ""))', ('blue silk saree',)),
    ('Read a string and say whether it reads the same from both ends when the spaces are removed and capitals ignored.',
     's = input("Text: ").replace(" ", "").lower()\nif s == s[::-1]:\n    print("Yes")\nelse:\n    print("No")',
     ('Never odd or even',)),
]


def indent(s, k=3):
    return '\n'.join(' ' * k + ln for ln in s.split('\n'))


def main():
    hw =('# Homework sheets: Chapter 12\n\n*Chapter 12 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 12\n\n*Chapter 12 · Practice. Every value and every screen was '
           f'made by running Python {PYV}; every model program was run.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    rs = evals('', ['len("Ram  Lal")', '"VARANASI".find("N")', 'len("a\\tb")', '"Zoo" < "ant"', '"Silk"[1:10]',
                    '"99.5".isdigit()', '"abc123".islower()'])
    ok([r[1] for r in rs] == ['8', '4', '3', 'True', "'ilk'", 'False', 'True'], rs)
    hw += ('\n## Sheet B: what does Python give? (1 mark each, 2 for a program)\n\nWrite the value of each expression, '
           'then what each program prints.\n\n')
    key += '\n## Sheet B\n\n'
    groups = {}
    for e, setup in VALUES:
        groups.setdefault(setup, []).append(e)
    n = 0
    key_rows = []
    for setup, exprs in groups.items():
        if setup:
            hw += f'With `{setup}`:\n\n'
        for e, r in zip(exprs, evals(setup, exprs)):
            ok(r[0] == 'value', (e, r))
            n += 1
            hw += f'{n}. `{e}`\n'
            key_rows.append(f'{n}. `{r[1]}`')
        hw += '\n'
    key += '\n'.join(key_rows) + '\n\n'
    for src, typed in PROGRAMS:
        n += 1
        out, msg = screen(src, typed)
        ok(msg == '', (src, msg))
        hw += f'{n}. What does this program print?\n\n   ```python\n{indent(src)}\n   ```\n\n'
        key += f'{n}. The screen:\n\n   ```text\n{indent(out)}\n   ```\n\n'
    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += '\n## Sheet C\n\nEach is one possible program; each was run.\n\n'
    for i, (task, src, typed) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (task, msg))
        hw += f'{i}. {task}\n'
        key += (f'{i}. A program:\n\n   ```python\n{indent(src)}\n   ```\n\n   *A run:*\n\n   ```text\n{indent(out)}\n   ```\n\n')
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {n} + {len(WRITE)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
