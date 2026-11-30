"""Chapter 7: online additions after the benchmark of book v14 against Sumita Arora (1 Dec 2026; Anurag "O1-O5 online,
and pushed with them": both approved). No new QR code: each page or section is reached from a page that an existing
code opens. Every output and error message on these pages is made by running Python here.
  O1  before-chapter-10-sep-and-end.md   print() with sep and end, for a school test before Chapter 10
                                          (linked from practise-and-revise.md, the 7.10 page and the index)
  O2  homework-sheets.md, homework-answer-key.md   three kinds of question without answers, and the key
  O3  more-7-5-collections.md gets "Dictionary keys"        (keys cannot repeat; a list cannot be a key)
  O4  more-7-5-collections.md gets "Forward and backward positions" (a figure and IndexError)
  O5  index.md gets "For teachers: this chapter in NCERT's order" (written by tools/ch07_index.py)
Run from the repository root, after tools/ch07_sections.py:  python tools/ch07_more.py"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07'
PYV = sys.version.split()[0]
checks = 0


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def run(src, stdin=''):
    """Run a program in a fresh Python; return what the screen shows (output, then the error line if any)."""
    if stdin:   # show what the user types after its prompt, as the screen does (the program itself is not changed)
        src = ('import builtins as _b\n_in = _b.input\ndef _echo(p=""):\n    v = _in(p)\n    print(v)\n    return v\n'
               '_b.input = _echo\n' + src)
    r = subprocess.run([sys.executable, '-X', 'utf8', '-c', src], input=stdin, capture_output=True, text=True,
                       encoding='utf-8', timeout=20)
    out = r.stdout
    if r.returncode:
        out += r.stderr.strip().split('\n')[-1] + '\n'
    return out


def prog(src, stdin=''):
    out = run(src, stdin)
    return f'```python\n{src}\n```\n\n```text\n{out.rstrip()}\n```\n\n', out


def write(name, text):
    (D / name).write_text(text, encoding='utf-8')
    print('wrote', name)


# ---------------------------------------------------------------- O1
def sep_end():
    t = ('# Online for 7.7: `print()` with `sep` and `end`\n\n*Chapter 7 · before Chapter 10. The book teaches `sep` and '
         '`end` in Chapter 10, where you print patterns with loops. Some school tests ask them earlier, so here is what '
         'you need for such a test. Every output below was made by running Python.*\n\n')
    t += ('## Two settings of `print()`\n\nIn section 7.7 you saw that `print()` puts a **space between** its values and '
          'a **new line at the end**. Both can be changed. You give `print()` the new setting as an argument written '
          '**with its name**: `sep="..."` for what goes between the values, `end="..."` for what goes at the end. An '
          'argument given by its name is called a **keyword argument**; it comes after the values.\n\n'
          '| Setting | What it decides | If you do not give it |\n|---|---|---|\n'
          '| `sep` | What is written **between** the values | `" "`, one space |\n'
          '| `end` | What is written **after** the last value | `"\\n"`, a new line |\n\n')
    t += '## `sep`: what goes between the values\n\n'
    for src in ['print("Alice", 45, 48250.75, sep=" | ")', 'print("01", "12", "2026", sep="-")',
                'print("A", "B", "C", sep="")']:
        b, out = prog(src)
        t += b
    ok(run('print("01", "12", "2026", sep="-")') == '01-12-2026\n')
    ok(run('print("A", "B", "C", sep="")') == 'ABC\n')
    t += '## `end`: what goes at the end\n\n'
    b, out = prog('print("Loading", end="...")\nprint("done")')
    ok(out == 'Loading...done\n')
    t += b + ('Line 1 ends with `...` instead of a new line, so line 2 continues on the **same line**.\n\n')
    b, out = prog('print("Total:", 97, end="\\n\\n")\nprint("Next")')
    ok(out == 'Total: 97\n\nNext\n')
    t += b + 'Line 1 ends with two new lines, so an empty line comes before `Next`.\n\n'
    b, out = prog('print("a", "b", sep=",", end="!\\n")')
    ok(out == 'a,b!\n')
    t += b
    t += '## Common mistakes\n\n'
    b, out = prog('print("a", "b", "-")')
    ok(out == 'a b -\n')
    t += ('**Thinking that a third value sets the separator.** **The wrong idea:** `print("a", "b", "-")` shows `a-b`. '
          '**Why it is wrong:** without the name `sep=`, `"-"` is just a third value to print. **The right form:** '
          '`print("a", "b", sep="-")`.\n\n') + b
    b, out = prog('print("a", "b", Sep="-")')
    ok('TypeError' in out and 'Sep' in out, out)
    t += ('**Thinking that the name can be spelt in any way.** **Why it is wrong:** Python knows only `sep` and `end`, in '
          'small letters. **The right form:** `sep="-"`.\n\n') + b
    t += '## Check yourself (cover the answers)\n\n'
    qs = ['print(1, 2, 3, sep="+")', 'print("x", end="")\nprint("y")', 'print("Hi", "there", sep="")',
          'print(10, 20, sep="\\n")', 'print("A", end=" ")\nprint("B", end=" ")\nprint("C")']
    for k, q in enumerate(qs, 1):
        out = run(q)
        t += f'**{k}.** What does this show?\n\n```python\n{q}\n```\n\n**Answer.**\n\n```text\n{out.rstrip()}\n```\n\n'
    ok(run(qs[0]) == '1+2+3\n' and run(qs[1]) == 'xy\n' and run(qs[3]) == '10\n20\n' and run(qs[4]) == 'A B C\n')
    write('before-chapter-10-sep-and-end.md', t)


# ---------------------------------------------------------------- O2
A_QS = [  # (question, answer): short conceptual
    ('Name the built-in function that gives the type of a value.', '`type()`.'),
    ('What does `input()` always return?', 'A string (`str`), whatever the user types.'),
    ('Define a mutable type. Give two examples.', 'A type whose objects can be changed in place, keeping their identity: `list`, `dict`.'),
    ('Define an immutable type. Give three examples.', 'A type whose objects cannot be changed in place; a "change" makes a new object: `int`, `str`, `tuple` (also `float`, `bool`).'),
    ('What is the difference between `None` and `0`?', '`0` is a real value, the number zero (`int`); `None` means that no value exists (type `NoneType`).'),
    ('What is meant by explicit conversion? Give an example.', 'A conversion asked for by the programmer with a function such as `int()`: `int("16")` gives 16. It is also called type casting.'),
    ('What is meant by implicit conversion?', 'A conversion Python makes by itself, also called coercion: in `3 + 2.5`, 3 becomes 3.0.'),
    ('Name the three sequence types of the syllabus.', '`str`, `list` and `tuple`.'),
    ('Why is a dictionary called a mapping?', 'It links each key to one value; a value is reached by its key, not by a position.'),
    ('What does a function call return in place of the call? Answer for `print("Hi")`.', 'Its return value. `print("Hi")` shows Hi and returns `None`.'),
]
B_QS = [  # predict the output or find the error: answers made by running Python
    'x = "5"\nprint(x * 3)',
    'print(int(7.9), round(7.9))',
    'print(type(10 / 2))',
    'print(bool(""), bool("0"), bool(0))',
    'd = {"a": 1, "a": 2}\nprint(d)',
    'name = "Alice"\nprint(name[0], name[-1])',
    'marks = [85, 90, 78]\nmarks[1] = 95\nprint(marks)',
    'age = input("Age: ")\nprint(age + 1)',
]
C_QS = [  # programming: (task, model program, sample input)
    ('Read the length and breadth of a room in metres (they may have a point) and print its area.',
     'length = float(input("Length (m): "))\nbreadth = float(input("Breadth (m): "))\nprint("Area:", length * breadth, "square metres")',
     '4.5\n3\n'),
    ('Read a temperature in °F and print it in °C, rounded to one place. (C = (F − 32) × 5 ÷ 9)',
     'f = float(input("Temperature in F: "))\nc = (f - 32) * 5 / 9\nprint("In C:", round(c, 1))',
     '98.6\n'),
    ('Read a name and an age; print the name and the age the person will be next year.',
     'name = input("Name: ")\nage = int(input("Age: "))\nprint(name, "will be", age + 1, "next year")',
     'Riya\n16\n'),
    ('Read the price of a phone and a discount in per cent; print the price after the discount, to the paisa.',
     'price = float(input("Price (Rs): "))\ndisc = float(input("Discount (%): "))\nprint("Pay Rs", round(price * (1 - disc / 100), 2))',
     '15999\n12.5\n'),
    ('Read a number of minutes; print it as hours and minutes.',
     'm = int(input("Minutes: "))\nprint(m // 60, "hours and", m % 60, "minutes")',
     '135\n'),
]


def homework():
    head = ('*Chapter 7 · for homework and class tests. The questions are new, written for this page; '
            'the answers are on a separate page, so the sheet can be printed for a test.*\n\n')
    t = '# Homework sheets: Chapter 7\n\n' + head
    t += '## Sheet A: short answers (1 or 2 marks each)\n\n' + ''.join(f'{k}. {q}\n' for k, (q, a) in enumerate(A_QS, 1))
    t += '\n## Sheet B: predict the output, or find the error (2 marks each)\n\n'
    for k, src in enumerate(B_QS, 1):
        t += f'**B{k}.**\n\n```python\n{src}\n```\n\n'
    t += 'In B8 the user types 16.\n\n## Sheet C: write a program (3 marks each)\n\n'
    t += ''.join(f'{k}. {task}\n' for k, (task, src, inp) in enumerate(C_QS, 1))
    t += '\nAnswers: [answer key](homework-answer-key.md) (for teachers and for checking your own work).\n'
    write('homework-sheets.md', t)
    k_ = '# Answer key: homework sheets of Chapter 7\n\n*Every output and error message below was made by running Python.*\n\n'
    k_ += '## Sheet A\n\n' + ''.join(f'{k}. {a}\n' for k, (q, a) in enumerate(A_QS, 1))
    k_ += '\n## Sheet B\n\n'
    for k, src in enumerate(B_QS, 1):
        out = run(src, '16\n' if 'input' in src else '')
        k_ += f'**B{k}.**\n\n```text\n{out.rstrip()}\n```\n\n'
    ok(run(B_QS[0]) == '555\n' and run(B_QS[1]) == '7 8\n' and run(B_QS[4]) == "{'a': 2}\n")
    ok('TypeError' in run(B_QS[7], '16\n'))
    k_ += ('B8: `input()` returned the string "16", and `+` cannot join a string and a number. The right form: '
           '`age = int(input("Age: "))`.\n\n## Sheet C: model programs, each run with the input shown\n\n')
    for k, (task, src, inp) in enumerate(C_QS, 1):
        out = run(src, inp)
        ok('Error' not in out, out)
        shown = out.rstrip()
        k_ += f'**C{k}.** {task}\n\n```python\n{src}\n```\n\nInput typed: {", ".join(inp.split())}. The screen shows:\n\n```text\n{shown}\n```\n\n'
    write('homework-answer-key.md', k_)


# ---------------------------------------------------------------- O3, O4
def index_figure():
    W, H = 1130, 330
    im = Image.new('RGB', (W, H), 'white')
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype('consola.ttf', 46)
    small = ImageFont.truetype('calibrib.ttf', 34)
    OR = (197, 90, 17)
    word = 'Alice'
    x0, y0, bw, bh = 330, 110, 150, 110
    d.text((20, 40), 'forward', fill=OR, font=small)
    d.text((20, 250), 'backward', fill=(64, 64, 64), font=small)
    for k, ch in enumerate(word):
        x = x0 + k * bw
        d.rectangle([x, y0, x + bw, y0 + bh], outline='black', width=4)
        d.text((x + bw / 2, y0 + bh / 2), ch, fill='black', font=f, anchor='mm')
        d.text((x + bw / 2, 60), str(k), fill=OR, font=small, anchor='mm')
        d.text((x + bw / 2, 270), str(k - len(word)), fill=(64, 64, 64), font=small, anchor='mm')
    im.save(IMG / 'c07-fig-two-way-index.png', dpi=(300, 300))


def collections_extra():
    p = D / 'more-7-5-collections.md'
    t = p.read_text(encoding='utf-8')
    ok('## Dictionary keys' not in t, 'run tools/ch07_sections.py first')
    t += '\n## Dictionary keys: they cannot repeat\n\nThe book says that each key leads to exactly one value, and that keys cannot repeat. What happens if you write a key twice?\n\n'
    b, out = prog('d = {"sales": 45, "sales": 50}\nprint(d)\nprint(len(d))')
    ok(out == "{'sales': 50}\n1\n")
    t += b + ('Python keeps **one** key `"sales"`, with the **last** value written for it, 50; the dictionary has one '
              'pair, not two. Giving a value to a key that exists replaces its value in the same way '
              '(section 7.6).\n\nCan anything be a key? Numbers, strings and tuples can; a list cannot:\n\n')
    b, out = prog('d = {(28.61, 77.21): "New Delhi"}\nprint(d[(28.61, 77.21)])\nd2 = {[1, 2]: "list key"}')
    ok(out.startswith('New Delhi\n') and 'TypeError' in out and 'unhashable' in out, out)
    t += b + ('A key must be a value that cannot change, such as a number, a string or a tuple; a list can change, so '
              'Python refuses it ("unhashable" is Python\'s word for this). Chapter 15 explains why.\n\n')
    index_figure()
    t += '## Forward and backward positions\n\nEvery sequence can be counted from the front, from 0, or from the back, from −1:\n\n'
    t += '![The string "Alice": forward positions 0 to 4, backward positions −5 to −1](../../assets/images/ch07/c07-fig-two-way-index.png){ width="560" }\n\n'
    b, out = prog('name = "Alice"\nprint(name[0], name[-1])\nprint(name[4], name[-5])\nprint(name[5])')
    ok(out.startswith('A e\ne A\n') and 'IndexError' in out, out)
    t += b + ('Position −1 is always the **last** item, whatever the length. Position 5 does not exist in a string of '
              'five characters (they are 0 to 4), so Python stops with an `IndexError`. Lists and tuples count the '
              'same way. Chapter 12 shows more.\n')
    p.write_text(t, encoding='utf-8')
    print('updated more-7-5-collections.md')


def links():
    for name, line in (('practise-and-revise.md', '| [print() with sep and end](before-chapter-10-sep-and-end.md) | For a school test before Chapter 10 |\n'
                                                  '| [Homework sheets](homework-sheets.md) and [answer key](homework-answer-key.md) | Questions without answers, in three kinds; the key on its own page |\n'),
                       ('more-7-10-programs.md', None)):
        p = D / name
        t = p.read_text(encoding='utf-8')
        if line:
            i = t.index('|---|---|\n') + len('|---|---|\n')
            t = t[:i] + line + t[i:]
        else:
            t += ('\n## Before Chapter 10\n\nTo control what `print()` writes between its values and at the end, see '
                  '[print() with sep and end](before-chapter-10-sep-and-end.md).\n')
        p.write_text(t, encoding='utf-8')
        print('linked from', name)


def main():
    sep_end()
    homework()
    collections_extra()
    links()
    print('checks', checks, f'(Python {PYV})')


if __name__ == '__main__':
    main()
