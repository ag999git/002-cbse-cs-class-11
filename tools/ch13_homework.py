"""Chapter 13 homework sheets and their answer key (4 Dec 2026; online plan ch13-online-plan-v4-1.md, O21), as Chapters
9 to 12: three sheets without answers (A short answers; B what Python gives: values and short programs; C write the
program), and the key on its own page, so that a teacher can give the sheets and keep the key. The lists are new
(none is on the question pages or in print); every value, screen and message is made by Python, and every model program
is run.
Run from the repository root:  py -3.12 tools/ch13_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_common import D, PYV, checks, evals, ok  # noqa: E402
from ch13_typed_questions import screen  # noqa: E402

SHORT = [
    ('How many items has `["Rice", ["Dal", "Roti"], ""]`? Explain.',
     'Three: the string `"Rice"`, the inner list (one item) and the empty string.', '13.1'),
    ('For `L = ["N", "E", "S", "W"]`, give the forward and the backward position of `"S"`.', 'Forward 2, backward −2 (2 − 4).', '13.2'),
    ('Why does `L[5] = 0` fail for a list of three items? How do you add a fourth item?',
     'Only an existing position can be given a value (`IndexError: list assignment index out of range`); use `L.append(0)`.', '13.3'),
    ('After `p = [7, 8]`, `q = p` and `p = p + [9]`, what are `p` and `q`? Why?',
     '`p` is `[7, 8, 9]` and `q` is `[7, 8]`: `p + [9]` made a new list and moved the name `p`; `q` kept the old list.', '13.4'),
    ('Why is `[3] * 2` not `[6]`?', '`*` with a list repeats its items: `[3, 3]`. It does not multiply the numbers.', '13.5'),
    ('Give one task where you loop over the items and one where you loop over the positions.',
     'Items: adding up all the numbers. Positions: adding 5 to every number in the list itself (`L[i] = L[i] + 5`).', '13.6'),
    ('Differentiate between `L.remove(3)` and `L.pop(3)`.',
     '`remove(3)` removes the first item equal to 3 and gives back `None`; `pop(3)` removes the item at position 3 and gives it back.', '13.7'),
    ('For `T = [["Jan", 31], ["Feb", 28]]`, write expressions for `"Feb"` and for 31.', '`T[1][0]` and `T[0][1]`.', '13.8'),
]

# (expression, setup)
VALUES = [
    ('w[2:5]', 'w = [9, 4, 7, 1, 8, 2]'), ('w[-2:]', 'w = [9, 4, 7, 1, 8, 2]'), ('w[::3]', 'w = [9, 4, 7, 1, 8, 2]'),
    ('w[4:1:-1]', 'w = [9, 4, 7, 1, 8, 2]'), ('sorted(w)[-2]', 'w = [9, 4, 7, 1, 8, 2]'), ('w.index(1)', 'w = [9, 4, 7, 1, 8, 2]'),
    ('sum(w) // len(w)', 'w = [9, 4, 7, 1, 8, 2]'), ('["Ha"] * 2 + ["!"]', ''), ('"pi" in ["pin", "tip"]', ''),
    ('"Tea,Coffee,Milk".split(",")[1]', ''), ('" | ".join(["A", "B", "C"])', ''), ('len([[1, 2], [3], [4, 5, 6]][2])', ''),
]

PROGRAMS = [
    ('L = [3, 8, 2]\nL.append(L[0] + L[1])\nL.insert(1, 0)\nprint(L)', ()),
    ('L = [5, 10, 15]\nM = L\nN = L[:]\nM[0] = 1\nN[1] = 2\nprint(L, M, N)', ()),
    ('L = [6, 1, 4]\nfor i in range(len(L)):\n    L[i] = L[i] + i\nprint(L)', ()),
]

# (task, model program, typed)
WRITE = [
    ('Read numbers typed on one line and print the largest number and how many times it appears.',
     'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\nbig = max(nums)\n'
     'print(big, nums.count(big))', ('4 9 2 9 7',)),
    ('Read names typed on one line and print those that start with a given letter, ignoring capitals.',
     'names = input("Names: ").split()\nc = input("Letter: ").lower()\nfor n in names:\n    if n[0].lower() == c:\n        print(n)',
     ('Asha Ravi arun Neha Anil', 'a')),
    ('Read numbers typed on one line and print a new list with every negative number replaced by 0.',
     'line = input("Numbers: ")\nnew = []\nfor w in line.split():\n    n = int(w)\n    if n < 0:\n        new.append(0)\n'
     '    else:\n        new.append(n)\nprint(new)', ('5 -3 8 -1 0',)),
    ('Read words typed on one line and print the shortest word (the first one, if two are equally short).',
     'words = input("Words: ").split()\nbest = words[0]\nfor w in words[1:]:\n    if len(w) < len(best):\n        best = w\nprint(best)',
     ('mango fig apple kiwi',)),
]


def indent(s, k=3):
    return '\n'.join(' ' * k + ln for ln in s.split('\n'))


def main():
    hw = ('# Homework sheets: Chapter 13\n\n*Chapter 13 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 13\n\n*Chapter 13 · Practice. Every value and every screen was '
           f'made by running Python {PYV}; every model program was run.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    rs = evals('', ['len(["Rice", ["Dal", "Roti"], ""])', '["N", "E", "S", "W"].index("S")', '[3] * 2',
                    '[["Jan", 31], ["Feb", 28]][1][0]', '[["Jan", 31], ["Feb", 28]][0][1]'])
    ok([r[1] for r in rs] == ['3', '2', '[3, 3]', "'Feb'", '31'], rs)
    ok(screen('L = [1, 2, 3]\nL[5] = 0')[1] == 'IndexError: list assignment index out of range')
    ok(screen('p = [7, 8]\nq = p\np = p + [9]\nprint(p, q)')[0] == '[7, 8, 9] [7, 8]')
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
