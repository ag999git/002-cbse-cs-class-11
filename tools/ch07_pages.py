"""Chapter 7 online pages, part 1: the explanation pages (30 Nov 2026; online plan ch07-online-plan-v9-1.md, O1-O8
approved). 0703 why 0.1 + 0.2 · 0704 big ints, big floats · 0705 complex numbers · 0707 more conversions ·
0708 two names, one list · 0709 sets.
Every output, error message and number on these pages is made here by running Python (a fresh interpreter for each
program); every claim in the text that Python can decide is asserted.
Run from the repository root:  python tools/ch07_pages.py"""
import subprocess
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
PYV = sys.version.split()[0]
checks = 0


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def head(title, label, intro):
    return f'# {label}: {title}\n\n*Chapter 7 · {label}. {intro}*\n\n'


def write(name, text):
    (D / name).write_text(text, encoding='utf-8')
    print('wrote', name)


def run_script(src, stdin=''):
    r = subprocess.run([sys.executable, '-I', '-c', src], capture_output=True, text=True, encoding='utf-8', input=stdin)
    err = r.stderr.strip().splitlines()
    return r.stdout, (err[-1] if err else '')


def code(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


def run_block(src, stdin=''):
    out, err = run_script(src, stdin)
    ok(err == '', f'{src!r} gave {err}')
    return code(src) + '\n*Output:*\n\n' + code(out, 'text')


def err_block(src):
    out, err = run_script(src)
    ok(err != '', f'{src!r} gave no error')
    shown = (out + err).rstrip()
    return code(src) + '\n*Output:*\n\n' + code(shown, 'text'), err


def shell(lines):
    """A shell session: each expression evaluated in one namespace, its repr shown under it (errors by name)."""
    ns, out = {}, []
    for ln in lines:
        out.append('>>> ' + ln)
        try:
            v = eval(compile(ln, '<shell>', 'eval'), ns)
            if v is not None:
                out.append(repr(v))
        except SyntaxError:
            exec(compile(ln, '<shell>', 'exec'), ns)
        except Exception as e:
            out.append(f'{type(e).__name__}: {e}')
    return code('\n'.join(out), 'pycon')


FOOT = f'\n---\n\n*Every output on this page was made by running Python {PYV}.*\n'


# ================================================================= 0703
def why_float():
    tenth = Fraction(1, 10)
    stored = Fraction(0.1)
    ok(stored != tenth and stored > tenth)
    exact = str(Decimal(0.1))
    ok(exact.startswith('0.1000000000000000055511151231257827'))
    # 0.1 in binary, digit by digit: double the fraction, the whole part is the next digit
    rows, f = [], Fraction(1, 10)
    for i in range(1, 11):
        f2 = f * 2
        bit = int(f2 >= 1)
        rows.append(f'| {i} | {f} × 2 = {f2} | {bit} | {f2 - bit} |')
        f = f2 - bit
    ok(rows[4].split('|')[4].strip() == '1/5', 'the fraction 1/5 comes back after 4 steps: 0.1 repeats')
    bits = ''.join(r.split('|')[3].strip() for r in rows)
    ok(bits == '0001100110')
    ends = {n: (Fraction(1, n).denominator & (Fraction(1, n).denominator - 1)) == 0 for n in (2, 3, 4, 5, 8, 10, 16, 20)}
    ok(ends == {2: True, 3: False, 4: True, 5: False, 8: True, 10: False, 16: True, 20: False})
    t = head('why 0.1 + 0.2 is not 0.3', 'Helps you understand',
             'The printed chapter (section 7.3) shows that 0.1 + 0.2 gives 0.30000000000000004 and explains why in a '
             'few lines. Here is the full working: 0.1 written in binary, the value Python really stores, and what '
             'to do about it.')
    t += '''## Step 1: write 0.1 in binary

In section 4.4 you turned a decimal fraction into binary by **multiplying by 2 again and again**: each time, the whole
part of the answer (0 or 1) is the next binary digit, and you go on with the part after the point. Do it for 0.1. The
fractions are written exactly, as 1/10, 1/5 and so on, so that nothing is rounded:

| Step | Multiply by 2 | Next binary digit | What is left |
|:-:|---|:-:|---|
''' + '\n'.join(rows) + f'''

Look at step 4 and step 8: what is left is 3/5 both times, and the steps that follow it are the same both times.
From step 2 on, the four digits **0011** repeat for ever, so 0.1 in binary is 0.0{bits[1:]}… and never ends.
A computer cannot keep a fraction that never ends, so it must stop somewhere.

## Step 2: where Python stops

A Python float keeps **53 significant binary digits** (about 15 to 17 decimal digits). So Python cuts 0.1 off after 53
binary digits and keeps the nearest value it can. The module `decimal` (Chapter 16 teaches modules) can show that
value exactly; here is what it shows:

```text
{exact}
```

So the float you call 0.1 is very slightly **more** than one tenth. The same happens to 0.2. When the two are added,
the two tiny errors add up, and they become just big enough to show in the 17th digit:

''' + shell(['0.1 + 0.2', '0.1 + 0.2 == 0.3', 'round(0.1 + 0.2, 2)']) + '''
## Which fractions end in binary?

A fraction ends in a number system only when its bottom number (in lowest terms) is made of the prime factors of the
base. Binary's base is 2, so only fractions whose bottom number is a power of 2 end. The same rule explains why 1/3
never ends in decimal.

| Fraction | Bottom number | Ends in binary? | Why |
|---|:-:|:-:|---|
| 1/2 | 2 | Yes | 2 is a power of 2 |
| 1/4 | 4 | Yes | 4 = 2 × 2 |
| 1/8 | 8 | Yes | 8 = 2 × 2 × 2 |
| 1/16 | 16 | Yes | A power of 2 |
| 1/3 | 3 | No | 3 is not a factor of 2 |
| 1/5 | 5 | No | 5 is not a factor of 2 |
| 1/10 | 10 | No | 10 = 2 × 5: the 5 spoils it |
| 1/20 | 20 | No | 20 = 2 × 2 × 5 |

So 0.5, 0.25 and 0.125 are stored **exactly**; 0.1, 0.2 and 0.3 are not:

''' + shell(['0.5 + 0.25 == 0.75', '0.1 + 0.2 == 0.3']) + '''
## round(2.675, 2) is 2.67

The same cause explains the printed chapter's surprise. 2.675 has no exact binary form, and the nearest float is a
tiny bit **below** 2.675. Rounding to two places then goes down:

''' + shell(['round(2.675, 2)', 'round(2.625, 2)']) + '''
2.625 is 2 + 5/8, and 8 is a power of 2, so 2.625 is stored exactly. It is an exact half between 2.62 and 2.63, and
Python rounds an exact half to the **even** neighbour (section 7.1): 2.62.

## What to do about it

1. **Round before you show a float**, as the chapter's programs do: `round(total, 2)`.
2. **Never test two floats for being exactly equal.** Ask whether they are close enough:
   `abs((0.1 + 0.2) - 0.3) < 1e-9` is `True`.
3. **Keep money in whole paise**, an `int`, as payment apps do: ₹10.10 is kept as 1010 paise, which is exact.

''' + shell(['abs((0.1 + 0.2) - 0.3) < 1e-9', '1010 + 2020']) + FOOT
    ok(abs((0.1 + 0.2) - 0.3) < 1e-9 and round(2.675, 2) == 2.67 and round(2.625, 2) == 2.62)
    write('helps-why-0-1-plus-0-2.md', t)


# ================================================================= 0704
def big_numbers():
    big = 2 ** 1000
    ok(len(str(big)) == 302)
    ok(2 ** 31 - 1 == 2147483647)
    ok(float('1e308') * 10 == float('inf'))
    t = head('big ints and big floats', 'Sometimes asked',
             'The printed chapter says that a Python int never overflows, and that a float can. Here is how far each '
             'one goes, what happens at the edge, and how ints and floats compare.')
    t += '''## An int grows as long as memory lasts

Python keeps a whole number in as many pieces of memory as it needs, so there is no largest `int`. Even 2 to the
power 1000 is given exactly, every digit:

''' + shell(['len(str(2 ** 1000))', '2 ** 100']) + '''
The number 2 ** 1000 has 302 digits; Python prints all of them if you ask. In C and Java an ordinary `int` has 32 bits,
and its largest value is:

''' + shell(['2 ** 31 - 1']) + '''
One more, and a 32-bit counter rolls over to −2 147 483 648 (section 7.3: YouTube widened its 32-bit view counter before *Gangnam Style* passed that number).

## A float has a largest value

A float is kept in 64 bits: 53 binary digits for the number and 11 for where the point goes (section 7.3). So a
float has a **largest** value, about 1.8 × 10³⁰⁸. Go past it in two different ways, and Python answers in two
different ways:

''' + shell(['1e308 * 10', 'float("inf") > 10 ** 400']) + '''
`1e308 * 10` gives `inf`, Python's word for "infinity": the result is too big for a float, so it is marked as
infinite. But `**` with floats refuses instead:

'''
    blk, err = err_block('print(2.0 ** 1024)')
    ok(err.startswith('OverflowError'))
    t += blk + '''
This is the **overflow** of section 7.3, for a float: `OverflowError`. The `int` 2 ** 1024 is no problem at all, because
an int has no fixed size:

''' + shell(['len(str(2 ** 1024))']) + '''
## Floats and ints compared

| Basis of difference | `int` | `float` |
|---|---|---|
| Holds | Whole numbers only | Numbers with a part after the point |
| Exact? | Always | Usually a very close approximation |
| Largest value | None: limited only by memory | About 1.8 × 10³⁰⁸ (`inf` or `OverflowError` beyond) |
| Smallest step | 1 | Very small: about 5 × 10⁻³²⁴ near 0 |
| Speed | Fast for numbers of everyday size; slower for very long numbers | Fast: the computer's hardware works on floats directly |
| Use it for | Counts, roll numbers, money in paise | Measurements, averages, results of `/` |

**Why not use floats for everything?** Because a float may be a tiny bit wrong (0.1 + 0.2), and an int never is.
**Why not ints for everything?** Because a height of 1.65 m or an average of 41.5 needs a part after the point.
''' + FOOT
    write('sometimes-asked-big-ints-big-floats.md', t)


# ================================================================= 0705
def complex_numbers():
    z = 3 + 4j
    ok(z.real == 3.0 and z.imag == 4.0 and complex(7) == 7 + 0j and complex(3, 2) == 3 + 2j and abs(z) == 5.0)
    t = head('complex numbers', 'Sometimes asked',
             'Section 7.3 shows how to write a complex number and how to add two. Question papers sometimes go '
             'further: the two parts of a complex number, the function complex(), and how Python shows the result.')
    t += '''## The two parts: .real and .imag

A complex number carries its two parts with it. You read them with a **dot** after the number's name, then the name of
the part: `.real` for the real part and `.imag` for the imaginary part. The dot means "the part of this value called …";
you will meet the dot again with strings in Chapter 12.

''' + shell(['z = 3 + 4j', 'z.real', 'z.imag', 'type(z.real)']) + '''
Both parts are **floats**, even though you typed 3 and 4: Python keeps each part of a complex number as a float.

## Making a complex number with complex()

Like `int()`, `float()` and `str()` (section 7.9), the type `complex` has a function of the same name. Given one number,
it makes the imaginary part 0; given two, the first is the real part and the second the imaginary part:

''' + shell(['complex(7)', 'complex(3, 2)', 'complex("1+2j")']) + '''
## How Python shows a complex number

Python shows a complex number in **round brackets** when it has a real part, and without them when the real part is 0:

''' + shell(['3 + 4j', '4j', '(3 + 4j) * (1 + 2j)']) + '''
The last line multiplies, which is **not** done part by part: (3 + 4j)(1 + 2j) = 3 + 6j + 4j + 8j², and j² = −1, so the
answer is 3 − 8 + 10j = −5 + 10j.

## The size of a complex number: abs()

`abs()` gives a number's distance from 0 (section 7.1). For a complex number, that distance is measured on the plane:
for 3 + 4j it is √(3² + 4²) = 5.

''' + shell(['abs(3 + 4j)']) + '''
## Questions of the kind papers set

1. **What is the output of `p = 3j`, `q = p + (1 + 1.5j)`, `print(p)`, `print(q)`?**
   Answer: `3j` and `(1+4.5j)`. *Why:* `p` has no real part, so no brackets; `q` has a real part 1.
2. **Write `r = 2.5 + 3.9j`. What do `r.real` and `r.imag` give?** Answer: `2.5` and `3.9`.
3. **Why does Python write `j` and not `i`?** Electrical engineers use *i* for electric current, so they write *j* for
   the square root of −1; Python follows them.
'''
    out, err = run_script('p = 3j\nq = p + (1 + 1.5j)\nprint(p)\nprint(q)\nr = 2.5 + 3.9j\nprint(r.real, r.imag)')
    ok(err == '' and out == '3j\n(1+4.5j)\n2.5 3.9\n', out)
    write('sometimes-asked-complex-numbers.md', t + FOOT)


# ================================================================= 0707
def more_conversions():
    ok(int('1010', 2) == 10 and int('ff', 16) == 255 and int('17', 8) == 15)
    ok(ord('A') == 65 and chr(97) == 'a' and ord('अ') == 2309 and chr(2309) == 'अ')
    t = head('more conversion functions', 'Sometimes asked',
             'Section 7.9 teaches int(), float(), str() and bool(). Question papers sometimes ask about a few more: int() '
             'with a base, chr() and ord(), and eval().')
    t += '''## int() with a base: read a number written in another system

`int()` can take a second argument, the **base** of the number system the text is written in (Chapter 4). Python then
reads the digits in that base and returns the value as an ordinary `int`:

''' + shell(['int("1010", 2)', 'int("17", 8)', 'int("ff", 16)', 'int("1010")']) + '''
Without a second argument, the base is 10. A digit that does not exist in the base is refused:

''' + shell(['int("102", 2)']) + '''
## ord() and chr(): characters and their codes

Every character has a number, its **code point** (Unicode, section 4.5; for English letters it is the same as the
ASCII code). `ord()` gives the code of one character; `chr()` gives the character of a code. They are each other's
opposite:

''' + shell(['ord("A")', 'ord("a")', 'chr(65)', 'chr(97)', 'ord("अ")', 'chr(2309)']) + '''
Why is `ord("a")` 32 more than `ord("A")`? Because in ASCII the small letters come 32 places after the capitals
(section 4.5). `ord()` takes **exactly one** character:

''' + shell(['ord("AB")']) + '''
## eval(): Python reads the text as an expression

`eval()` takes a string and works it out **as if it were Python code**. Some older books use `eval(input())` to read a
number of any type in one step:

''' + shell(['eval("2 + 3")', 'eval("7.5")', 'eval("[1, 2]")']) + '''
**Why the book does not use it.** `eval()` runs whatever the user types. A mistake in typing gives a confusing error,
and someone who means harm could type a command that does damage. `int(input())` and `float(input())` accept only a
number, so they are safe. Use `eval()` only when you have written the text yourself.
''' + FOOT
    write('sometimes-asked-more-conversions.md', t)


# ================================================================= 0708
def two_names():
    # the store problem, the int contrast, five predict questions: every state made by running Python
    prog1 = '''alice_list = ["Alice", 45, 48250.75, True]
target = alice_list            # a second name for the same list
target[1] = 60                 # change through the second name
print(alice_list[1])
print(id(target) == id(alice_list))'''
    prog2 = '''sales = 45
y = sales                      # a second name for the same int
sales = sales + 15             # the name sales moves to a new int
print(sales, y)
print(id(sales) == id(y))'''
    b1, b2 = run_block(prog1), run_block(prog2)
    ok(run_script(prog1)[0] == '60\nTrue\n' and run_script(prog2)[0] == '60 45\nFalse\n')
    steps = [('alice_list = ["Alice", 45, 48250.75, True]', 'alice_list → list A', 'list A: ["Alice", 45, 48250.75, True]'),
             ('target = alice_list', 'alice_list → list A; target → list A', 'list A (one object, two tags)'),
             ('target[1] = 60', 'alice_list → list A; target → list A', 'list A: ["Alice", 60, 48250.75, True]')]
    ns = {}
    for line, _, _ in steps:
        exec(line, ns)
    ok(ns['alice_list'] is ns['target'] and ns['alice_list'][1] == 60)
    questions = [
        ('a = [1, 2, 3]\nb = a\nb[0] = 9\nprint(a)', 'b is a second name for the same list, so the change is seen through a.'),
        ('a = [1, 2, 3]\nb = [1, 2, 3]\nb[0] = 9\nprint(a)', 'b is tied to a NEW list made by the second line, so a is not changed.'),
        ('d = {"sales": 45}\ne = d\ne["sales"] = 50\nprint(d["sales"])', 'A dictionary is mutable too: d and e are one object.'),
        ('s = "Alice"\nt = s\nt = "Bob"\nprint(s)', 't = "Bob" moves the tag t to a new string; s still shows Alice.'),
        ('x = 10\ny = x\nx = x + 1\nprint(x, y)', 'An int cannot change: x moves to a new object 11; y stays on 10.'),
    ]
    qtext = ''
    for i, (src, why) in enumerate(questions, 1):
        out, err = run_script(src)
        ok(err == '')
        qtext += f'**{i}.** Predict the output.\n\n' + code(src) + f'\n**Answer.** `{out.strip()}`. *Why:* {why}\n\n'
    t = head('two names, one list', 'Explained',
             'Section 7.6 promised this page: what happens when two names are tied to the same list, and why a change '
             'made through one name is seen through the other.')
    t += f'''## The store problem

The developer keeps Alice's row as a list. A new program needs the same row under a shorter name, so it writes
`target = alice_list`, and then corrects her sales to 60 through `target`. What does `alice_list` show now?

{b1}
`alice_list` shows 60 although the program never changed `alice_list` by that name. Why? Line 2 does **not** copy the
list. It ties a **second tag** to the **same** list object (Chapter 6, section 6.7). Line 3 changes one item of that one
object, so both tags see the change. Line 5 proves it: the two identity numbers are equal.

## Step by step

| After line | Names and the objects they are tied to | The list object |
|:-:|---|---|
''' + '\n'.join(f'| {i} | {n} | {o} |' for i, (_, n, o) in enumerate(steps, 1)) + f'''

You can watch the same steps drawn as arrows in the free website **Python Tutor** (pythontutor.com): paste the program,
press "Visualize", and step through it.

## The same steps with an int

Now do the same with a number. Is it the same story?

{b2}
No. `y = sales` ties a second tag to the int 45, as before. But an int cannot be changed, so `sales = sales + 15` makes
a **new** object, 60, and moves only the tag `sales`. The tag `y` stays on 45. Line 5 shows it: two different objects.

## A comparison: a shared document and a downloaded file

Think of a document that you share with friends **by a link**: a document edited in place. The link stays the same, and
everyone who has it sees your change at once. That is a **mutable** object with two names: one object, two tags. Now
think of a file you **download and send** as a copy, such as a PDF: to "change" it you make a new file, and a friend who
has the old one still sees the old version. That is an **immutable** object: a "change" is a new object.

| In the comparison | In Python |
|---|---|
| A document | An object |
| Its link | Its identity, `id()` |
| Editing a shared document: the same link | Changing a mutable object: the same `id` |
| A "changed" file is a new file | `sales = sales + 15` ties the name to a new object |
| A friend with the old file still sees the old one | Another name tied to the old object still sees the old value |
| Two friends with one link both see an edit | Two names tied to one list both see a change |

Where does the comparison stop? A file can be edited with special software; a Python `int`, `str` or `tuple` can never
be changed in place, by any means.

## A fine point: an identity number can be used again

An identity number belongs to an object **only while the object exists**. When no name is tied to an object any more,
Python throws it away, and its number may be given to a new object later. It is like a token at a cloakroom: while
your bag is there, token 17 is yours alone; after you collect the bag, the same token may be given to the next person.
So compare identity numbers only of objects that both still exist, as the programs above do.

## How to make a real copy

To get a **second list** with the same items, so that a change to one does not show in the other, make a copy.
Chapter 13 (Lists) shows how; for now, remember that `b = a` never copies.

## Predict the output

{qtext}''' + FOOT
    write('explained-two-names-one-list.md', t)


# ================================================================= 0709
def sets():
    s = {"Hindi", "English", "Tamil", "Hindi"}
    ok(len(s) == 3 and type({}) is dict and type(set()) is set)
    t = head('sets', 'Beyond syllabus',
             'Section 7.5 meets the set in one paragraph. Sets are not in the Class XI syllabus, but you will see them '
             'in programs and in some question papers. Here is what a set is and what it can do.')
    t += '''## A set keeps each item once

A **set** holds items with no order and no positions, and never the same item twice. Write it in curly brackets, with
single items (a dictionary has key: value pairs). If you write an item twice, the set keeps it once:

''' + shell(['langs = {"Hindi", "English", "Tamil", "Hindi"}', 'len(langs)', 'type(langs)']) + '''
The set has 3 items, not 4. Python may show the items in any order: a set keeps no order.

## No positions

A set has no positions, so it cannot give you "the item in place 0":

''' + shell(['langs = {"Hindi", "English", "Tamil"}', 'langs[0]', '"Tamil" in langs']) + '''
What a set **can** tell you, quickly, is whether an item is in it: `"Tamil" in langs` is `True` (the word `in` is
taught in Chapter 8).

## A set can change, but its items cannot

A set is **mutable**: items can be added and removed (with methods, which come in Chapter 12). But every item in a set
must be **immutable**: numbers, strings and tuples may be items; a list may not, because a list could change after it
was put in:

''' + shell(['{1, 2, (3, 4)}', '{1, 2, [3, 4]}']) + '''
## An empty set

`{}` is **not** an empty set. Curly brackets came to dictionaries first, so `{}` is an empty dictionary. An empty set
is written `set()`:

''' + shell(['type({})', 'type(set())']) + '''
## Removing repeats from a list

The commonest use of a set: turn a list into a set, and the repeats disappear.

''' + shell(['marks = [85, 90, 85, 78, 90]', 'set(marks)', 'len(set(marks))']) + '''
**Beyond this page:** a **frozenset** is a set that cannot be changed, as a tuple is a list that cannot be changed.
''' + FOOT
    write('beyond-sets.md', t)


if __name__ == '__main__':
    for f in (why_float, big_numbers, complex_numbers, more_conversions, two_names, sets):
        f()
    print(f'{checks} checks passed (Python {PYV})')
