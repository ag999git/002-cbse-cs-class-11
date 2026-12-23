"""Chapter 7: the website update for book v17 (19 Dec 2026; plan
01-all-chapters-of-cbse-11/ch07-data-types-input-output/ch07-online-plan-v17-1.md, O-A to O-I approved: "O-A to O-I
approved, build the online pages").
Every "Online for 7.x" paragraph of v17 (rule 6.43) names the items of its page; this script makes the pages say exactly
that, and checks it against the printed paragraph at the end (each named item is a heading or a linked title of its page;
each count is the real count).
  O-A  new: more-7-2-data-types.md (QR 0723), more-7-4-true-false-none.md (0724), more-7-7-print.md (0725),
       more-7-8-input.md (0726); the existing section pages get the labels the book names, the 7.3 page keeps exactly
       its two notes (the complex-number note moves onto the Complex numbers page), the 7.6 page gets the two-names
       program and V5; V1 on the 7.2 page, V2 on the 7.5 page.
  O-F  revise-exam-bytes.md: the four Exam Bytes of v17, read from the book.
       practise-and-revise.md (0721): the flowcharts page and the Exam Bytes page added; the real number of flashcards.
Every value, output and error on these pages is made by running Python 3.12 here.
Run from the repository root, after ch07_pages.py, ch07_sections.py and ch07_more.py:
    py -3.12 -X utf8 tools/ch07_v17_pages.py"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07'
CH = ROOT.parent.parent / '01-all-chapters-of-cbse-11' / 'ch07-data-types-input-output'
V17 = (CH / 'ch07-data-types-input-output-v17.md').read_text(encoding='utf-8')
checks = 0


def ok(cond, msg=''):
    global checks
    if not cond:
        raise SystemExit('CHECK FAILED: ' + str(msg))
    checks += 1


def py(src, stdin=''):
    """Run a program in a fresh Python 3.12; return what the screen shows (stdout, then Python's last error line)."""
    r = subprocess.run(['py', '-3.12', '-X', 'utf8', '-I', '-c', src], input=stdin, capture_output=True, text=True,
                       encoding='utf-8', timeout=60)
    err = r.stderr.strip().split('\n')[-1] if r.returncode else ''
    return r.stdout, err


def write(name, text):
    ok('\t' not in text and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), name + ': control characters')
    ok(not re.search(r'\b(BM|H|S|N|O|V)\d+\b|\bN-[a-e]\b|\bO-[A-I]\b', text.replace('UTF-8', '')), name + ': internal code')
    (D / name).write_text(text.rstrip('\n') + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def patch(name, old, new):
    p = D / name
    t = p.read_text(encoding='utf-8')
    if new in t and old not in t:
        return                                   # already done (the script may run twice)
    ok(t.count(old) == 1, f'{name}: {old[:50]!r} found {t.count(old)} times')
    p.write_text(t.replace(old, new), encoding='utf-8', newline='\n')
    print('patched', name)


def pic(name, alt, width):
    shutil.copy(CH / 'images' / name, IMG / name)
    return f'![{alt}](../../assets/images/ch07/{name}){{ width="{width}" }}\n'


def head(sec, title, intro):
    return f'# Online for {sec}: {title}\n\n*Chapter 7 · section {sec}. {intro}*\n\n'


def links(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for f, title, what in rows:
        ok((D / f.split('#')[0]).exists(), f)
        t += f'| [{title}]({f}) | {what} |\n'
    return t + '\n'


def type_reason(v, src=''):
    """Why Python gives a value its type: the rule of section 7.2 and the flowchart of 7.4, in words."""
    n = type(v).__name__
    if n == 'float':
        return 'it is written with an `e`' if 'e' in src else 'it has a point'
    return {'str': 'it is written in quotes', 'bool': 'it is `True` or `False`, with a capital letter and no quotes',
            'int': 'it is a whole number with no point', 'NoneType': 'no value exists yet',
            'complex': 'it has a `j`'}[n]


# ------------------------------------------------------------------ 7.2
def page_7_2():
    t = head('7.2', 'data types', 'Two items for the section on data types: every value of the owner\'s table with '
             'its type, and how 42 and "42" are kept in memory.')
    t += pic('c07-v1-one-row-v16-3.png', "One row of the owner's table, four types: what makes each value its type", 620) + '\n'
    t += ('## Explained: Every value of the owner\'s table, with its type\n\n'
          'The book shows one value from each column. Here is every value of the table, as Python would hold it, '
          'with what `type()` returns and why. Eve\'s sales, not recorded yet, are `None` (section 7.4).\n\n'
          '| Person | Column | Written in Python | `type()` returns | Why |\n|---|---|---|---|---|\n')
    rows = [('Alice', 45, 48250.75, True), ('Bob', 52, 61340.50, True), ('Carol', 28, 22999.00, False),
            ('Dave', 39, 40175.25, True), ('Eve', None, None, False)]
    n = 0
    for name, sales, amount, ft in rows:
        for col, v in (('Name', name), ('Number of sales', sales), ('Sales amount (₹)', amount), ('Full-time?', ft)):
            if name == 'Eve' and col == 'Sales amount (₹)':
                continue
            src = repr(v)
            out, err = py(f'print(type({src}))')
            ok(not err and out.strip() == f"<class '{type(v).__name__}'>", (src, out))
            t += f"| {name} | {col} | `{src}` | `{out.strip()}` | {type_reason(v, src)[0].upper() + type_reason(v, src)[1:]} |\n"
            n += 1
    ok(n == 19, n)
    t += ('\nNotice two things. Carol\'s amount, typed as `22999.00`, is held as `22999.0` (section 7.3): a float keeps '
          'the value, not the zeros you typed. And `True` and `False` stand for the owner\'s "Yes" and "No": the words '
          'in her sheet are for people, the Boolean values for Python.\n\n'
          '### Ten values to identify\n\nWrite the type of each value before you open the answers.\n\n')
    vals = ['"Dave"', '39', '40175.25', 'False', 'None', '"39"', '39.0', '1e3', '3 + 4j', '"True"']
    t += ''.join(f'{i}. `{v}`\n' for i, v in enumerate(vals, 1))
    t += '\n??? note "Answers"\n\n'
    for i, v in enumerate(vals, 1):
        out, err = py(f'print(type({v}).__name__)')
        ok(not err, v)
        val = eval(v)
        t += f'    {i}. `{v}`: `{out.strip()}`, because {type_reason(val, v)}.\n'
    ok(len(vals) == 10)
    # how 42 and "42" are kept
    out, _ = py('print(format(42, "08b")); print(list("42".encode("utf-8"))); print([format(b, "08b") for b in "42".encode()]); print(ord("4"), ord("2"))')
    l = out.strip().split('\n')
    ok(l[0] == '00101010' and l[1] == '[52, 50]' and l[3] == '52 50', l)
    t += ('\n## Helps you understand: How 42 and "42" are kept in memory\n\n'
          'Inside the computer everything is 0s and 1s (Chapter 4). The type tells Python how to read them. '
          'The `int` 42 is kept as the number itself, in binary. The string `"42"` is kept as the **codes of its two '
          'characters**: the character 4 has the code 52 and the character 2 has the code 50 (ASCII and UTF-8, '
          'section 4.5).\n\n'
          '| Value | What is kept | The bits |\n|---|---|---|\n'
          f'| `42` (an `int`) | the number forty-two | `{l[0]}` |\n'
          f'| `"42"` (a `str`) | the code of 4, then the code of 2: 52 and 50 | `{" ".join(eval(l[2]))}` |\n\n'
          'So the same two digits on the screen are two different patterns inside the machine. That is why `42 + 3` '
          'can be worked out at once, while `"42" + 3` is refused: to Python, `"42"` is not a number at all, only two '
          'character codes. To see the codes of any text, use the page '
          '[Letters to bytes](../../unit-1/004-ch04-number-systems-and-encoding/see-it-letters-to-bytes.md) of Chapter 4.\n')
    ok((ROOT / 'book' / 'unit-1' / '004-ch04-number-systems-and-encoding' / 'see-it-letters-to-bytes.md').exists())
    write('more-7-2-data-types.md', t)


# ------------------------------------------------------------------ 7.4
def page_7_4():
    t = head('7.4', 'True, False and None', 'Two items for the section on `True`, `False` and `None`: the same values '
             'in Java and JavaScript, and twelve values to sort.')
    t += links([('compare-types-in-java-and-javascript.md', 'Compare: Types in Python, Java and JavaScript',
                 'The same small programs run in three languages; parts 4 and 5 show `true` and `false` in small '
                 'letters and `null` where Python has `None`')])
    cmp_ = (D / 'compare-types-in-java-and-javascript.md').read_text(encoding='utf-8')
    ok('## 4. True or true?' in cmp_ and '## 5. A value that is not there' in cmp_ and 'null' in cmp_)
    vals = ['True', '"True"', 'true', 'None', '"None"', '0', '""', 'False', '1', '0.0', '[]', '"False"']
    t += ('## Practice: True, False or None?\n\nSort the twelve values into three groups: `bool`, `NoneType`, and '
          'every other type. Decide first, then open the answers; each answer is what Python itself says.\n\n')
    t += ''.join(f'{i}. `{v}`\n' for i, v in enumerate(vals, 1))
    t += '\n??? note "Answers"\n\n'
    groups = {'bool': 0, 'NoneType': 0, 'other': 0, 'error': 0}
    for i, v in enumerate(vals, 1):
        out, err = py(f'print(type({v}).__name__)')
        if err:
            ok(err.startswith("NameError: name 'true' is not defined"), err)
            t += (f'    {i}. `{v}`: Python stops with `{err}`. `true` is not a keyword, only a name that was never '
                  'given a value; the keyword is `True`.\n')
            groups['error'] += 1
            continue
        n = out.strip()
        g = n if n in ('bool', 'NoneType') else 'other'
        groups[g] += 1
        why = {'True': 'It is the keyword: capital T, no quotes', '"True"': 'The quotes make it text, four letters',
               'None': 'It is the one value of its own type', '"None"': 'The quotes make it text', '0': 'It is a real number: zero',
               '""': 'It is the empty string: real text with no characters', 'False': 'It is the keyword: a real answer, no',
               '1': 'It is a whole number (inside Python `True` counts as 1, but `1` itself is an `int`)', '0.0': 'It is a number with a point',
               '[]': 'It is an empty list: a real list with no items', '"False"': 'The quotes make it text'}[v]
        t += f'    {i}. `{v}`: `{n}`{"" if g != "other" else ", another type"}. {why}.\n'
    ok(groups == {'bool': 2, 'NoneType': 1, 'other': 8, 'error': 1}, groups)
    ok(len(vals) == 12)
    t += ('\nOnly two values are `bool` and only one is `NoneType`. Everything in quotes is a `str`, and the "empty" '
          'values `0`, `""`, `0.0` and `[]` are real values of their own types, as the table of four "nothings" in '
          'section 7.4 says.\n')
    write('more-7-4-true-false-none.md', t)


# ------------------------------------------------------------------ 7.7
def page_7_7():
    t = head('7.7', 'output with print()', 'Two items for the section on `print()`: `sep` and `end` for an early '
             'test, and ten `print()` lines to predict.')
    t += links([('before-chapter-10-sep-and-end.md', 'Sometimes asked: `print()` with `sep` and `end`',
                 'How to change what goes between the values and at the end of the line, for school tests that ask '
                 'it before Chapter 10')])
    lines = ['print("Total:", 97)', 'print("Total:" + "97")', 'print("Total: " + str(97))', 'print("Alice", 45)',
             'print("Alice" + 45)', 'print("I", "love", "Python")', 'print("I" + "love" + "Python")',
             'print(45 + 52)', 'print("45" + "52")', 'print(97 + " sales")']
    t += ('## Practice: the comma or `+`?\n\nA comma gives `print()` separate values, and it puts a space between them. '
          'A `+` works **before** `print()` sees anything: it adds two numbers or joins two strings, and it cannot mix '
          'the two. Predict what each line shows; then open the answers, made by running each line in Python.\n\n')
    t += ''.join(f'{i}. `{s}`\n' for i, s in enumerate(lines, 1))
    t += '\n??? note "Answers"\n\n'
    errs = 0
    for i, s in enumerate(lines, 1):
        out, err = py(s)
        if err:
            errs += 1
            ok(err.startswith('TypeError'), err)
            why = ('`+` cannot join a string and a number' if '"Alice"' in s else
                   '`+` cannot add a number and a string')
            t += f'    {i}. Python stops: `{err}`. {why}; use a comma, or `str()` on the number.\n'
        else:
            shown = out.rstrip('\n')
            why = ('the comma puts a space between the values' if ', ' in s and '+' not in s else
                   'the two numbers are added first' if s == 'print(45 + 52)' else
                   'the comma puts a space; `+` joined nothing here' if '+' not in s else
                   'the strings are joined with no space, because `+` adds nothing between them')
            if s == 'print("Total: " + str(97))':
                why = '`str()` turns 97 into text, and the space inside the quotes is part of the string'
            t += f'    {i}. `{shown}`: {why}.\n'
    ok(errs == 2 and len(lines) == 10, errs)
    write('more-7-7-print.md', t)


# ------------------------------------------------------------------ 7.8
def page_7_8():
    t = head('7.8', 'input with input()', 'Two items for the section on `input()`: what `input()` returns for twelve '
             'typed answers, and `raw_input()` in old papers.')
    typed = ['16', '16.5', 'sixteen', ' ', '', '  16  ', '-5', '1e3', 'True', 'None', '3 + 4j', '₹500']
    t += ('## Explained: What `input()` returns\n\nThe program below was run twelve times. Each time a different answer '
          'was typed and Enter pressed. Whatever was typed, `input()` returned **a string**: exactly the characters '
          'typed before Enter (but not the Enter itself).\n\n'
          '```python\nanswer = input("Type something: ")\nprint(repr(answer), type(answer).__name__, len(answer))\n```\n\n'
          '`repr()` shows the string with its quotes, so you can see spaces and the empty string.\n\n'
          '| Typed | `input()` returned | Its type | Its length |\n|---|---|---|:-:|\n')
    prog = 'answer = input("Type something: ")\nprint(repr(answer), type(answer).__name__, len(answer))'
    for s in typed:
        out, err = py(prog, s + '\n')
        ok(not err, err)
        shown = out.replace('Type something: ', '').strip()
        r, ty, n = shown.rsplit(' ', 2)
        ok(ty == 'str' and int(n) == len(s) and eval(r) == s, (s, shown))
        label = {'': '(nothing: Enter at once)', ' ': '(one space)', '  16  ': '(two spaces, 16, two spaces)'}.get(s, s)
        t += f'| {label} | `{r}` | `{ty}` | {n} |\n'
    ok(len(typed) == 12)
    t += ('\nLook at the rows for 16, `True`, `None` and `3 + 4j`: they look like a number, a `bool`, `None` and a '
          'complex number, yet every one came back as a `str`. A space is one character; pressing Enter at once gives '
          'the **empty string**, of length 0. To get a number, convert the string: `int()` or `float()` '
          '(section 7.9).\n\n')
    out, err = py('raw_input("Enter your age: ")', '16\n')
    ok(err == "NameError: name 'raw_input' is not defined", err)
    out3, err3 = py('age = input("Enter your age: ")\nprint("You typed", age)', '16\n')
    ok(not err3 and out3 == 'Enter your age: You typed 16\n', out3)
    t += ('## Sometimes asked: `raw_input()` in old papers\n\n'
          'Python 2 (until 2020) had two functions for input. Its `raw_input()` did what today\'s `input()` does: it '
          'returned what was typed, as a string. Its `input()` was different: it worked out what was typed as Python '
          'code, which is why careful programs used `raw_input()`. Python 3 kept the safe one and gave it the short '
          'name `input()`. So when an old book or paper writes `raw_input()`, read it as `input()`.\n\n'
          '<div class="grid2" markdown>\n<div markdown>\n\n**Python 2** (shown, not run: Python 2 is no longer '
          'installed anywhere it is supported)\n\n```python\nage = raw_input("Enter your age: ")\nprint "You typed", age\n```\n\n'
          '</div>\n<div markdown>\n\n**Python 3** (run here, the user types 16)\n\n'
          '```python\nage = input("Enter your age: ")\nprint("You typed", age)\n```\n\n'
          f'```text\nEnter your age: 16\nYou typed 16\n```\n\n</div>\n</div>\n\n'
          'In Python 3, `raw_input()` does not exist, and `print` needs brackets:\n\n'
          f'```text\n{err}\n```\n')
    write('more-7-8-input.md', t)


# ------------------------------------------------------------------ the five existing section pages
def existing_pages():
    patch('more-7-1-functions.md', '## Where functions come from\n', '## Explained: Where functions come from\n')
    patch('more-7-1-functions.md', '*Chapter 7 · section 7.1. More on functions and how to call one.*',
          '*Chapter 7 · section 7.1. Two parts: where functions come from, and a voice assistant compared with a function call.*')
    # 7.3: exactly the three linked pages and two notes the book names; the complex-number note joins its page
    p3 = (D / 'more-7-3-numbers.md').read_text(encoding='utf-8')
    if '## Complex numbers\n' in p3:
        note = p3[p3.index('## Complex numbers\n'):]
        p3 = p3[:p3.index('## Complex numbers\n')].rstrip('\n') + '\n'
        (D / 'more-7-3-numbers.md').write_text(p3, encoding='utf-8', newline='\n')
        body = note.split('\n', 1)[1].strip()
        pc = (D / 'sometimes-asked-complex-numbers.md').read_text(encoding='utf-8')
        ok('## First, what a complex number is\n' not in pc)
        i = pc.index('## The two parts: .real and .imag')
        pc = pc[:i] + '## First, what a complex number is\n\n' + body + '\n\n' + pc[i:]
        (D / 'sometimes-asked-complex-numbers.md').write_text(pc, encoding='utf-8', newline='\n')
        print('moved the complex-number note to sometimes-asked-complex-numbers.md')
    for old, new in [('[Why 0.1 + 0.2 is not 0.3](helps-why-0-1-plus-0-2.md)', '[Helps you understand: Why 0.1 + 0.2 is not 0.3](helps-why-0-1-plus-0-2.md)'),
                     ('[Big ints and big floats](sometimes-asked-big-ints-big-floats.md)', '[Sometimes asked: Big ints and big floats](sometimes-asked-big-ints-big-floats.md)'),
                     ('[Complex numbers](sometimes-asked-complex-numbers.md)', '[Sometimes asked: Complex numbers](sometimes-asked-complex-numbers.md)'),
                     ('*Chapter 7 · section 7.3. Everything online for int, float and complex.*', '*Chapter 7 · section 7.3. Three linked pages and two short notes for the section on numbers.*')]:
        patch('more-7-3-numbers.md', old, new)
    p3 = (D / 'more-7-3-numbers.md').read_text(encoding='utf-8')
    ok(re.findall(r'(?m)^## .*', p3) == ['## Overflow and *Gangnam Style*', '## Money is kept in paise'], re.findall(r'(?m)^## .*', p3))
    # 7.5
    patch('more-7-5-collections.md', '| [Sets](beyond-sets.md) |', '| [Beyond syllabus: Sets](beyond-sets.md) |')
    patch('more-7-5-collections.md', '*Chapter 7 · section 7.5. More on the four collections, the mapping and the families of types.*',
          '*Chapter 7 · section 7.5. One linked page and six short notes for the section on collections.*')
    p5 = (D / 'more-7-5-collections.md').read_text(encoding='utf-8')
    if 'c07-v2-types-tree-v16-3.png' not in p5:
        i = p5.index('## The families of types as sets\n') + len('## The families of types as sets\n')
        p5 = p5[:i] + '\n' + pic('c07-v2-types-tree-v16-3.png', 'The built-in data types, with the chapter that teaches each; the mutable types in orange', 720) + p5[i:]
        (D / 'more-7-5-collections.md').write_text(p5, encoding='utf-8', newline='\n')
    ok(len(re.findall(r'(?m)^## ', p5)) == 6, 'six notes on the 7.5 page')
    # 7.6: the item names; the two-names program of the book and V5
    patch('more-7-6-mutable.md', '| [Two names, one list](explained-two-names-one-list.md) |', '| [Explained: Two names, one list](explained-two-names-one-list.md) |')
    patch('more-7-6-mutable.md', '*Chapter 7 · section 7.6. More on what "change" means in Python.*',
          '*Chapter 7 · section 7.6. Two items for the section on mutable and immutable types: two names on one list, and other languages.*')
    p6 = (D / 'more-7-6-mutable.md').read_text(encoding='utf-8')
    if 'c07-v5-two-names-v16-3.png' not in p6:
        prog = ('sales = 45\nlast_week = sales\nfirst_id = id(sales)\nsales = 50\nprint(sales, last_week)\n'
                'print(id(sales) == first_id, id(last_week) == first_id)')
        out, err = py(prog)
        ok(out == '50 45\nFalse True\n' and not err, out)
        p6 = p6.rstrip('\n') + ('\n\n## The book\'s program, once more\n\nSection 7.6 begins with two names for one number. '
             'The page *Two names, one list* above does the same with a list, where the answer is different.\n\n'
             f'```python linenums="1"\n{prog}\n```\n\n```text\n{out.rstrip()}\n```\n\n'
             + pic('c07-v5-two-names-v16-3.png', 'Two names, one object: (a) one name; (b) a second name tied to the same 45; (c) a new value moves only the tag sales', 720))
        (D / 'more-7-6-mutable.md').write_text(p6, encoding='utf-8', newline='\n')
    ex = (D / 'explained-two-names-one-list.md').read_text(encoding='utf-8')
    ok('## How to make a real copy' in ex and 'Chapter 13' in ex and '## Predict the output' in ex)
    nq = len(re.findall(r'(?m)^\*\*\d+\.\*\*|^### ', ex[ex.index('## Predict the output'):]))
    ok(nq == 5, f'{nq} predict-the-output questions')
    # 7.9
    patch('more-7-9-conversion.md', '| [Type detective](see-it-type-detective.md) |', '| [See it: Type detective](see-it-type-detective.md) |')
    patch('more-7-9-conversion.md', '| [More conversions](sometimes-asked-more-conversions.md) |', '| [Sometimes asked: More conversions](sometimes-asked-more-conversions.md) |')
    patch('more-7-9-conversion.md', '*Chapter 7 · section 7.9. Everything online for converting one type into another.*',
          '*Chapter 7 · section 7.9. Two items for the section on type conversion: the Type detective and more conversions.*')


# ------------------------------------------------------------------ O-F Exam Bytes; the end page
def exam_bytes():
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(7)
    t = ('# Revise: Exam Bytes of Chapter 7\n\n*Chapter 7 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*\n\n')
    sec, n = '', 0
    for ln in V17.split('\n'):
        m = re.match(r'## (7\.\d) ', ln)
        if m:
            sec = m.group(1)
    blocks = []
    for m in re.finditer(r'(?m)^## (7\.\d) |^::: byte\n(.*?)\n:::', V17, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* (.*)', b, re.S)
        ok(mt, b[:40])
        t += f'## Section {sec}: {mt.group(1).rstrip(".")}\n\n{mt.group(2).strip()}\n\n'
        n += 1
    ok(n == 4 and [s for s, _ in blocks] == ['7.3', '7.4', '7.6', '7.9'], blocks)
    # the facts of the bytes, by Python
    for src, want in [('print(type(10 / 5).__name__, type(1e3).__name__, type(7.0).__name__)', 'float float float'),
                      ('print(bool("False"))', 'True')]:
        out, err = py(src)
        ok(out.strip() == want, (src, out))
    for src, want in [('int("abc")', 'ValueError'), ('int("12.5")', 'ValueError'), ('int(None)', 'TypeError'), ('true', 'NameError')]:
        out, err = py(src)
        ok(err.startswith(want), (src, err))
    write('revise-exam-bytes.md', t)


def end_page():
    cards = (D / 'flashcards.md').read_text(encoding='utf-8')
    ncards = len(re.findall(r'class="flip"|<details|class="card"', cards))
    csv = (ROOT / 'book' / 'flashcards' / 'ch07.csv')
    ncsv = len([l for l in csv.read_text(encoding='utf-8').split('\n') if l.strip()]) if csv.exists() else 0
    ok(ncsv >= 60, ncsv)
    t = ('# Practise and revise: Chapter 7\n\n*Chapter 7 · the end of the chapter. Questions, revision sheets and '
         'flashcards for the whole chapter.*\n\n')
    t += links([('questions/index.md', 'About 300 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, predict the output, find the error'),
                ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Every program of the chapter as a flowchart, with its line numbers, and what Python does line by line'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 9 exam tips printed in the chapter, in one place'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page, every example run in Python'),
                ('flashcards.md', 'Flashcards', f'{ncsv} cards that turn over when you click them (also as a file for Anki or Quizlet)'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes'),
                ('before-chapter-10-sep-and-end.md', 'print() with sep and end', 'For a school test before Chapter 10'),
                ('homework-sheets.md', 'Homework sheets', 'Questions without answers, in three kinds; the key on its own page')])
    write('practise-and-revise.md', t)
    return ncsv


# ------------------------------------------------------------------ the printed promises, checked (rule 6.43)
def promises():
    pages = {'7.1': 'more-7-1-functions.md', '7.2': 'more-7-2-data-types.md', '7.3': 'more-7-3-numbers.md',
             '7.4': 'more-7-4-true-false-none.md', '7.5': 'more-7-5-collections.md', '7.6': 'more-7-6-mutable.md',
             '7.7': 'more-7-7-print.md', '7.8': 'more-7-8-input.md', '7.9': 'more-7-9-conversion.md'}
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* (.*)', V17)
        ok(m, sec)
        para = m.group(1)
        page = (D / f).read_text(encoding='utf-8')
        named = re.findall(r'\*([A-Z][^*]+?)\*', para)
        for item in named:
            if ':' not in item and item not in ('A voice assistant and a function call', 'Other languages'):
                continue                                         # an emphasised word, not an item name
            item_page = item.replace('`', '')
            heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*)$', page)] + \
                    [x.replace('`', '') for x in re.findall(r'\[([^\]]+)\]\(', page)]
            ok(any(h.lower().startswith(item_page.lower()) for h in heads), f'{sec}: "{item}" is not on {f}')
        for word, n in (('ten values', 10), ('twelve values', 12), ('ten `print()` lines', 10), ('twelve typed answers', 12)):
            if word in para:
                ok(len(re.findall(r'(?m)^\d+\. `', page)) == n or len(re.findall(r'(?m)^\| ', page)) - 1 >= n, (sec, word))
    print('the nine "Online for 7.x" paragraphs checked against their pages')


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    page_7_2()
    page_7_4()
    page_7_7()
    page_7_8()
    existing_pages()
    exam_bytes()
    n = end_page()
    promises()
    print('flashcards:', n)
    print('checks', checks, f'(Python {sys.version.split()[0]})')


if __name__ == '__main__':
    main()
