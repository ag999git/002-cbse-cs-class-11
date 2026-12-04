"""Chapter 12: the strings notebook (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O23), built as Chapters 9 to 11
(tools/ch11_notebook.py).
Part 1: "Predict, then check": the reader writes what an expression gives; check(n, answer) works the value out in
        Colab itself and says Right or not; show(n) prints it.
Part 2: "Write it": a slice, a method or a test goes in place of None (or False); the check under each cell says
        Correct only when the value is right.
Part 3: "Fix it": one cell for each common mistake of the chapter; each check tests a value that exists only after the
        fix (the Chapter 6 lesson: the first lines of a buggy cell still run).
The notebook is RUN here, each cell on its own as Colab runs it (an error in one cell does not stop the next): with the
blanks and bugs as published (no "Right!" and no "Correct" may appear) and with the model answers (every check must
say so). Writes notebooks/ch12-strings.ipynb and book/unit-2/012-ch12-strings/practice-colab-notebook.md.
Run from the repository root:  py -3.12 tools/ch12_notebook.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch12_common import D, ROOT, checks, ok  # noqa: E402

NB = ROOT / 'notebooks' / 'ch12-strings.ipynb'
PAGE = D / 'practice-colab-notebook.md'

# Part 1: (setup, expression, the model answer as the reader would type it)
PREDICT = [
    ('s = "SAREE-RED-L-1299"', 's[6:9]', 'RED'),
    ('s = "SAREE-RED-L-1299"', 's[-4:]', '1299'),
    ('s = "SAREE-RED-L-1299"', 'len(s)', '16'),
    ('s = "SAREE-RED-L-1299"', 's[10]', 'L'),
    ('s = "SAREE-RED-L-1299"', 's[::4]', 'SED1'),
    ('s = "SAREE-RED-L-1299"', 's.count("E")', '3'),
    ('s = "SAREE-RED-L-1299"', 's.find("-")', '5'),
    ('', '"pune" < "Pune"', 'False'),
    ('', '"kurta pyjama".title()', 'Kurta Pyjama'),
    ('', '"Size: " + "M" * 2', 'Size: MM'),
]

HELPER = '''# Run this cell first (Shift + Enter). It makes the checks below; you need not read it.
PREDICT = {predict}

def _value(n):
    setup, expr = PREDICT[n]
    ns = {{}}
    exec(setup, ns)
    return eval(expr, ns)

def check_answer(n, answer):
    if answer.strip() in ("", "____"):
        print("Write your answer between the quotes (without quotes of its own), then run the cell again.")
    elif answer.strip() == str(_value(n)):
        print("Right!", PREDICT[n][1], "gives", repr(_value(n)))
    else:
        print("Not this time. Run show(" + str(n) + ") to see what Python gives, and work out why.")

def show(n):
    setup, expr = PREDICT[n]
    print((setup + "\\n" if setup else "") + expr, "->", repr(_value(n)))

def check(name, value, wanted):
    if value == wanted:
        print("Correct:", name, "is", repr(value))
    else:
        print("Not yet:", name, "is", repr(value), "- try again.")'''

# Part 2: (task, cell as published, model answer cell)
WRITE = [
    ('Take out the colour of the product code with a slice.',
     'code = "TSH-BLU-M-0499"\ncolour = None   # write a slice of code in place of None\ncheck("colour", colour, "BLU")',
     'code = "TSH-BLU-M-0499"\ncolour = code[4:7]\ncheck("colour", colour, "BLU")'),
    ('Take out the price as a number: a slice, then `int()`.',
     'code = "TSH-BLU-M-0499"\nprice = None   # a slice and int()\ncheck("price", price, 499)',
     'code = "TSH-BLU-M-0499"\nprice = int(code[-4:])\ncheck("price", price, 499)'),
    ('The last character, with a negative position.',
     'code = "TSH-BLU-M-0499"\nlast = None\ncheck("last", last, "9")',
     'code = "TSH-BLU-M-0499"\nlast = code[-1]\ncheck("last", last, "9")'),
    ('The whole code reversed, with one slice.',
     'code = "TSH-BLU-M-0499"\nrev = None\ncheck("rev", rev, "9940-M-ULB-HST")',
     'code = "TSH-BLU-M-0499"\nrev = code[::-1]\ncheck("rev", rev, "9940-M-ULB-HST")'),
    ('Tidy the name: no spaces at the ends, a capital for each word (two methods).',
     'name = "  riya sharma "\ntidy = None\ncheck("tidy", tidy, "Riya Sharma")',
     'name = "  riya sharma "\ntidy = name.strip().title()\ncheck("tidy", tidy, "Riya Sharma")'),
    ('Remove the space from the phone number, then test that only digits are left.',
     'phone = "98765 43210"\nphone = None   # replace()\nall_digits = None   # a test\ncheck("all_digits", all_digits, True)',
     'phone = "98765 43210"\nphone = phone.replace(" ", "")\nall_digits = phone.isdigit()\ncheck("all_digits", all_digits, True)'),
    ('Count the vowels in a loop: replace `False` by a test.',
     'n = 0\nfor ch in "Riya Sharma".lower():\n    if False:   # is ch a vowel?\n        n = n + 1\ncheck("n", n, 4)',
     'n = 0\nfor ch in "Riya Sharma".lower():\n    if ch in "aeiou":\n        n = n + 1\ncheck("n", n, 4)'),
    ('Build the new string of Program 1: capitals small, small letters capital, a digit one more, others `#`. One '
     'line is missing.',
     't = "Py3@Ok"\nr = ""\nfor ch in t:\n    if ch.isupper():\n        r = r + ch.lower()\n    elif ch.isalpha():\n'
     '        r = r + ch.upper()\n    elif ch.isdigit():\n        r = r + ch   # correct this line\n    else:\n'
     '        r = r + "#"\ncheck("r", r, "pY4#oK")',
     't = "Py3@Ok"\nr = ""\nfor ch in t:\n    if ch.isupper():\n        r = r + ch.lower()\n    elif ch.isalpha():\n'
     '        r = r + ch.upper()\n    elif ch.isdigit():\n        r = r + str(int(ch) + 1)\n    else:\n'
     '        r = r + "#"\ncheck("r", r, "pY4#oK")'),
    ('Is the word a palindrome, ignoring capitals? One comparison.',
     'w = "Malayalam".lower()\nsame = None\ncheck("same", same, True)',
     'w = "Malayalam".lower()\nsame = w == w[::-1]\ncheck("same", same, True)'),
]

# Part 3: (the mistake, buggy cell, corrected cell, hint)
FIX = [
    ('Thinking that `s[len(s)]` is the last character.',
     'code = "TSH-BLU-M-0499"\nlast = code[len(code)]\ncheck("last", last, "9")',
     'code = "TSH-BLU-M-0499"\nlast = code[len(code) - 1]\ncheck("last", last, "9")', 'Positions run from 0 to len − 1.'),
    ('Thinking that a string can be changed.',
     'code = "TSH-BLU-M-0499"\ncode[0] = "P"\ncheck("code", code, "PSH-BLU-M-0499")',
     'code = "TSH-BLU-M-0499"\ncode = "P" + code[1:]\ncheck("code", code, "PSH-BLU-M-0499")', 'Build a new string from a slice.'),
    ('Thinking that `s.upper()` changes `s`.',
     'coupon = " save10"\ncoupon.strip().upper()\ncheck("coupon", coupon, "SAVE10")',
     'coupon = " save10"\ncoupon = coupon.strip().upper()\ncheck("coupon", coupon, "SAVE10")', 'Keep the result.'),
    ('Thinking that `+` can join a string and a number.',
     'price = 499\nlabel = "Rs " + price\ncheck("label", label, "Rs 499")',
     'price = 499\nlabel = "Rs " + str(price)\ncheck("label", label, "Rs 499")', 'Make the number a string first.'),
    ('Thinking that a backslash is always printed as it is written.',
     'path = "C:\\new"\nprint(path)\ncheck("path", path, "C:\\\\new")',
     'path = "C:\\\\new"\nprint(path)\ncheck("path", path, "C:\\\\new")', 'What does `\\n` stand for?'),
    ('Thinking that the counter can start inside the loop.',
     'code = "TSH-BLU-M-0499"\nfor ch in code:\n    digits = 0\n    if ch.isdigit():\n        digits = digits + 1\n'
     'check("digits", digits, 4)',
     'code = "TSH-BLU-M-0499"\ndigits = 0\nfor ch in code:\n    if ch.isdigit():\n        digits = digits + 1\n'
     'check("digits", digits, 4)', 'How often does `digits = 0` run?'),
    ('Thinking that the last position is `len(w)`.',
     'w = "madam"\ni = 0\nj = len(w)\nsame = True\nwhile i < j:\n    if w[i] != w[j]:\n        same = False\n'
     '        break\n    i = i + 1\n    j = j - 1\ncheck("same", same, True)',
     'w = "madam"\ni = 0\nj = len(w) - 1\nsame = True\nwhile i < j:\n    if w[i] != w[j]:\n        same = False\n'
     '        break\n    i = i + 1\n    j = j - 1\ncheck("same", same, True)', 'Where does the back position start?'),
    ('Thinking that a slice gives the character at the stop too.',
     'code = "TSH-BLU-M-0499"\nitem = code[0:2]\ncheck("item", item, "TSH")',
     'code = "TSH-BLU-M-0499"\nitem = code[0:3]\ncheck("item", item, "TSH")', 'The stop is left out.'),
]


def cell(kind, src):
    c = {'cell_type': kind, 'metadata': {}, 'source': src.splitlines(keepends=True)}
    if kind == 'code':
        c.update({'execution_count': None, 'outputs': []})
    return c


RUNNER = '''import sys, json
cells = json.loads(sys.stdin.read())
ns = {}
for src in cells:
    try:
        exec(compile(src, "<cell>", "exec"), ns)
    except BaseException as e:
        print("CELL-ERROR", type(e).__name__)
'''


def run_cells(cells):
    """Run each cell on its own, in one shared namespace, as Colab does; return everything printed."""
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', RUNNER], input=json.dumps(cells), capture_output=True,
                       text=True, encoding='utf-8', timeout=60)
    ok(r.returncode == 0, r.stderr)
    return r.stdout


def predict_cell(n, answer='____'):
    return f'my_answer = "{answer}"   # what Python gives, without quotes\ncheck_answer({n}, my_answer)'


def main():
    pred = '{\n' + ''.join(f'    {i}: ({s!r}, {e!r}),\n' for i, (s, e, _) in enumerate(PREDICT, 1)) + '}'
    helper = HELPER.format(predict=pred)
    # the model answers of part 1 must be what Python gives
    for setup, expr, ans in PREDICT:
        ns = {}
        exec(setup, ns)
        ok(str(eval(expr, ns)) == ans, (expr, ans))
    published = ([helper] + [predict_cell(i) for i in range(1, len(PREDICT) + 1)] + [b for _, b, _ in WRITE]
                 + [b for _, b, _, _ in FIX])
    o = run_cells(published)
    ok('Right!' not in o and 'Correct' not in o, o)
    ok(o.count('Write your answer') == len(PREDICT), o)
    for err in ('IndexError', 'TypeError'):
        ok(f'CELL-ERROR {err}' in o, (err, o))
    model = ([helper] + [predict_cell(i, a) for i, (_, _, a) in enumerate(PREDICT, 1)] + [f for _, _, f in WRITE]
             + [f for _, _, f, _ in FIX])
    o = run_cells(model)
    ok(o.count('Right!') == len(PREDICT) and o.count('Correct') == len(WRITE) + len(FIX) and 'CELL-ERROR' not in o, o)
    o = run_cells([helper, 'show(1)', 'show(8)'])
    ok("s[6:9] -> 'RED'" in o and '"pune" < "Pune" -> False' in o, o)
    cells = [cell('markdown', '# Notebook 12: Strings\n\n*Computer Science with Python, CBSE Class XI · Chapter 12.* Run '
                              'each cell with **Shift + Enter**. Part 1: predict what an expression gives, then check. '
                              'Part 2: write a slice, a method or a test; the check under each cell says **Correct** only '
                              'when the value is right. Part 3: correct the common mistakes of the chapter. Use '
                              '**File → Save a copy in Drive** to keep your work.'),
             cell('code', helper),
             cell('markdown', '## Part 1: predict, then check\n\nWrite what Python gives between the quotes, **without** '
                              'quotes of your own (`RED`, not `"RED"`), and run the cell. Then run `show(n)`.')]
    for i, (setup, expr, _) in enumerate(PREDICT, 1):
        cells.append(cell('markdown', f'**{i}.** ' + (f'With `{setup}`: what is `{expr}`?' if setup else
                                                       f'What is `{expr}`?')))
        cells.append(cell('code', predict_cell(i)))
        cells.append(cell('code', f'show({i})'))
    cells.append(cell('markdown', '## Part 2: write it\n\nPut your code in place of `None` (or `False`) and run the cell '
                                  'until the check says **Correct**.'))
    for i, (task, src, _) in enumerate(WRITE, 1):
        cells.append(cell('markdown', f'**{i}.** {task}'))
        cells.append(cell('code', src))
    cells.append(cell('markdown', '## Part 3: fix it\n\nEach cell has one of the common mistakes of the chapter. Run it, '
                                  'read what happens, correct the cell and run it again until the check says '
                                  '**Correct**.'))
    for i, (what, bug, _, hint) in enumerate(FIX, 1):
        cells.append(cell('markdown', f'**{i}.** {what}'))
        cells.append(cell('code', bug))
        cells.append(cell('markdown', f'*Hint, if you need it:* {hint}'))
    nb = {'cells': cells, 'metadata': {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                                       'language_info': {'name': 'python'}}, 'nbformat': 4, 'nbformat_minor': 5}
    NB.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    PAGE.write_text(
        '# Practice: strings notebook\n\n*Chapter 12 · Practice. Slices, methods and loops in your browser. The notebook '
        'opens in Google Colab (sign in with a Google account); use **File → Save a copy in Drive** to keep your work. '
        'Every cell was run before the notebook was published: with the blanks and the mistakes (nothing is praised) and '
        'with the model answers (every check passes).*\n\n'
        '**[Open "Notebook 12: Strings" in Colab](https://colab.research.google.com/github/ag999git/'
        '002-cbse-cs-class-11/blob/main/notebooks/ch12-strings.ipynb)**\n\n'
        f'| Part | What you do |\n|:-:|---|\n| 1 | **Predict, then check:** {len(PREDICT)} expressions; write what '
        'Python gives, then see it |\n'
        f'| 2 | **Write it:** {len(WRITE)} slices, methods and tests on the order form, the transform loop and a '
        'palindrome |\n'
        f'| 3 | **Fix it:** {len(FIX)} cells, one for each common mistake of the chapter |\n\n'
        'To try slices and methods with buttons, use the [Slice explorer](see-it-slice-explorer.md) and the '
        '[Method lab](see-it-method-lab.md).\n',
        encoding='utf-8')
    print(f'wrote {NB.name} ({len(cells)} cells) and its page; {checks[0]} checks')


if __name__ == '__main__':
    main()
