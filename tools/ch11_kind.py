"""Chapter 11, O9 (QR 1109): "Which kind of error?" (3 Dec 2026; online plan ch11-online-plan-v4-1.md, decision O-B).

Each program says what it is meant to do and what is typed. The reader chooses: syntax error, run-time error, logical
error or no error. Python runs every program here, when the page is built; the page only shows what Python printed.
  * syntax / run-time: decided by Python's own message (SyntaxError, IndentationError, TabError = syntax; any other
    error = run-time);
  * logical / no error: the program ends normally; its screen is compared with the screen of the corrected program
    (the same screen = no error; another screen = a logical error).
The kind written beside each program below is asserted against what Python did. Every corrected program must run
without an error. Then node runs tools/ch11_page_test.js, which presses every button of the page.
None of these programs is printed in the chapter (Anurag, 3 Dec: no online question repeats a printed one).
Run from the repository root:  py -3.12 tools/ch11_kind.py"""
import json
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch11_common import PYV, ROOT, checks, head, last_line, ok, outcome, run_file, traceback_of, write  # noqa: E402

# (key, kind, purpose, program, typed, corrected program or None, why)
P = [
    # ------------------------------------------------------------------ syntax errors
    ('area', 'syntax', 'Print the area of a 5 by 3 rectangle.',
     'length = 5\nwidth = 3\nprint("Area:" length * width)\n', [],
     'length = 5\nwidth = 3\nprint("Area:", length * width)\n',
     'Two things given to `print()` must be separated by a comma. Without it, Python cannot read line 3, so it runs '
     'nothing at all: not even lines 1 and 2.'),
    ('points-eq', 'syntax', 'Print "Gold member" when a shopper has exactly 100 points.',
     'points = int(input("Points: "))\nif points = 100:\n    print("Gold member")\n', ['100'],
     'points = int(input("Points: "))\nif points == 100:\n    print("Gold member")\n',
     'A test compares with `==`; a single `=` gives a value to a name and cannot stand in a test. The program never '
     'asks for the points: a syntax error stops everything before line 1 runs. (Book v6, 20 Dec 2026: this replaces an '
     'even-or-odd item that was the same as printed Worked example 1.)'),
    ('welcome', 'syntax', 'Print a welcome line.',
     'print("Welcome to the store)\n', [],
     'print("Welcome to the store")\n',
     'The string opens with `"` but never closes, so Python reaches the end of the line still inside the string.'),
    ('bracket', 'syntax', 'Work out 2 + 3 × 4 and print it.',
     'total = (2 + 3 * 4\nprint(total)\n', [],
     'total = (2 + 3 * 4)\nprint(total)\n',
     'The bracket opened in line 1 is never closed. Python names line 1, where the bracket opens, though it read on '
     'into line 2 looking for the `)`.'),
    ('for-indent', 'syntax', 'Print 0, 1 and 2, one per line.',
     'for i in range(3):\nprint(i)\n', [],
     'for i in range(3):\n    print(i)\n',
     'The body of a `for` loop must be indented under it. Line 2 is not, so the loop has no body: an '
     '`IndentationError`, which is a kind of syntax error.'),
    ('extra-indent', 'syntax', 'Print the price.',
     'price = 450\n    print(price)\n', [],
     'price = 450\nprint(price)\n',
     'Line 2 is indented, but nothing above it (no `if`, `for` or `while`) opens a block. An indent where none is '
     'expected is a syntax error.'),
    ('class-name', 'syntax', 'Keep a class and section in a name and print it.',
     'class = "XI-B"\nprint(class)\n', [],
     'section = "XI-B"\nprint(section)\n',
     '`class` is one of Python\'s 35 keywords (section 6.5), and a keyword cannot be a name.'),
    ('else-if', 'syntax', 'Print "Pass" for 33 or more and "Fail" otherwise.',
     'm = int(input("Marks: "))\nif m >= 33:\n    print("Pass")\nelse if m >= 0:\n    print("Fail")\n', ['20'],
     'm = int(input("Marks: "))\nif m >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n',
     'Python writes "else if" as one word, `elif`; `else` itself takes no test and must be followed by `:` at once.'),
    ('digit-name', 'syntax', 'Keep the price of the second shirt and print it.',
     '2nd_price = 450\nprint(2nd_price)\n', [],
     'price_2 = 450\nprint(price_2)\n',
     'A name cannot begin with a digit (section 6.5). Python reads `2` as the start of a number and then meets letters.'),
    ('start-end', 'syntax', 'Print "Start" and then "End".',
     'print("Start")\nprint("End"\n', [],
     'print("Start")\nprint("End")\n',
     'Line 1 is correct, yet it does not run: Python checks the whole program before it runs any line, and line 2 '
     'has an unclosed bracket. With a syntax error, nothing at all is printed.'),
    ('plus-nothing', 'syntax', 'Print the total of 40 and 25.',
     'print("Total:", 40 + )\n', [],
     'print("Total:", 40 + 25)\n',
     '`+` needs a value on each side. With nothing after it, the line is not Python.'),
    # ------------------------------------------------------------------ run-time errors
    ('name-case', 'run-time', 'Print the price.',
     'price = 250\nprint("Price:", Price)\n', [],
     'price = 250\nprint("Price:", price)\n',
     'Python tells capitals from small letters: `Price` is a different name from `price`, and `Price` was never '
     'given a value. Line 1 ran; line 2 stopped the program.'),
    ('age-plus', 'run-time', 'Ask for the age and print the age next year.',
     'age = input("Age: ")\nprint("Next year:", age + 1)\n', ['15'],
     'age = int(input("Age: "))\nprint("Next year:", age + 1)\n',
     '`input()` always gives a string, here `"15"`. A string and a number cannot be added, so line 2 stops. Convert '
     'with `int()` when the value is read.'),
    ('share', 'run-time', 'Share a bill of ₹600 among the people typed.',
     'total = 600\npeople = int(input("People: "))\nprint("Each pays", total / people)\n', ['0'],
     'total = 600\npeople = int(input("People: "))\nif people > 0:\n    print("Each pays", total / people)\nelse:\n'
     '    print("At least one person must pay")\n',
     'With 3 people the program works. With 0 typed, line 3 divides by zero. The fix checks the value before dividing.'),
    ('rupee', 'run-time', 'Ask for a price and print it with 18% GST.',
     'price = float(input("Price: "))\nprint("With GST:", price * 1.18)\n', ['₹500'],
     'price = float(input("Price: "))\nprint("With GST:", price * 1.18)\n',
     'The program is right; what was typed is not a number: `float()` cannot turn "₹500" into a number. Typed as '
     '500, the same program prints 590.0. (The corrected run below types 500.)'),
    ('sale', 'run-time', 'Print the sales of the last day of a three-day sale.',
     'sales = [12000, 15500, 9800]\nprint("Last day:", sales[3])\n', [],
     'sales = [12000, 15500, 9800]\nprint("Last day:", sales[2])\n',
     'Three days have the positions 0, 1 and 2 (section 7.5). Position 3 would be a fourth day, which the list does not '
     'have. (Book v6, 20 Dec 2026: this replaces an item that was the same as printed Q10 (b).)'),
    ('stock', 'run-time', 'Print how many shirts of size L are in stock.',
     'stock = {"S": 4, "M": 0}\nprint(stock["L"])\n', [],
     'stock = {"S": 4, "M": 0, "L": 7}\nprint(stock["L"])\n',
     'The dictionary has no key `"L"`, so asking for it stops the program. (The correction adds the key; which is '
     'right depends on the store\'s real stock.)'),
    ('len-int', 'run-time', 'Print how many digits the code 2045 has.',
     'code = 2045\nprint(len(code))\n', [],
     'code = 2045\nprint(len(str(code)))\n',
     '`len()` counts the items of a string, list, tuple or dictionary. A number has no items. Make it a string first.'),
    ('dash', 'run-time', 'Print a line of dashes, two and a half times as long.',
     'print("-----" * 2.5)\n', [],
     'print("-----" * 2)\n',
     'A string can be repeated a whole number of times only; there is no half string.'),
    ('prnt', 'run-time', 'Print "Pass" for 33 or more and "Fail" otherwise.',
     'm = int(input("Marks: "))\nif m >= 33:\n    print("Pass")\nelse:\n    prnt("Fail")\n', ['20'],
     'm = int(input("Marks: "))\nif m >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n',
     'With 45 typed this program works, because line 5 does not run. With 20 it runs, and `prnt` is not a name '
     'Python knows. A mistake in a branch that has not run stays hidden: test both branches.'),
    ('divide-loop', 'run-time', 'Print 100 divided by each of 4, 2, 0 and 1 (whole parts).',
     'for d in [4, 2, 0, 1]:\n    print(100 // d)\n', [],
     'for d in [4, 2, 0, 1]:\n    if d != 0:\n        print(100 // d)\n    else:\n        print("cannot divide by 0")\n',
     'The first two answers are printed; the third iteration divides by 0 and the program stops there. The last '
     'number is never reached.'),
    ('range-float', 'run-time', 'Print 0, 1 and 2.',
     'for i in range(3.0):\n    print(i)\n', [],
     'for i in range(3):\n    print(i)\n',
     '`range()` takes whole numbers (`int`) only; `3.0` is a `float`, even though it has no fraction.'),
    ('marks-minus', 'run-time', 'Print the marks less the 5 marks of grace taken back.',
     'marks = "45"\nprint(marks - 5)\n', [],
     'marks = 45\nprint(marks - 5)\n',
     '`"45"` in quotes is a string, not a number. `-` has no meaning between a string and a number.'),
    # ------------------------------------------------------------------ logical errors
    ('average3', 'logical', 'Print the average of the three marks 40, 50 and 60.',
     'total = 40 + 50 + 60\nprint("Average:", total / 2)\n', [],
     'total = 40 + 50 + 60\nprint("Average:", total / 3)\n',
     'There are three marks, so the total must be divided by 3: 150 / 2 is 75.0, but the average is 50.0. (Book v6, 20 Dec '
     '2026: this replaces an `a + b / 2` item, which printed Q8 asks.)'),
    ('gst', 'logical', 'Print the price of ₹1000 with 18% GST.',
     'price = 1000\nprint("With GST:", price + 18 / 100)\n', [],
     'price = 1000\nprint("With GST:", price + price * 18 / 100)\n',
     'The program adds 0.18 rupees, not 18% of the price. Python did exactly what was written.'),
    ('even-odd', 'logical', 'Say whether the number typed is even or odd.',
     'n = int(input("Number: "))\nif n % 2 == 1:\n    print("Even")\nelse:\n    print("Odd")\n', ['6'],
     'n = int(input("Number: "))\nif n % 2 == 0:\n    print("Even")\nelse:\n    print("Odd")\n',
     'A number is even when the remainder on dividing by 2 is 0. The test asks the opposite, so every answer is '
     'the wrong way round.'),
    ('mult5', 'logical', 'Print the multiples of 5 up to 50.',
     'for m in range(5, 50, 5):\n    print(m)\n', [],
     'for m in range(5, 55, 5):\n    print(m)\n',
     '`range(5, 50, 5)` stops before 50, so the last line printed is 45. The stop of `range()` is not included (section '
     '10.4): use a stop beyond 50, such as 55 (or 51). (Book v6, 20 Dec 2026: this replaces a `range(1, 10)` item, which '
     'section 11.5 prints.)'),
    ('join', 'logical', 'Ask for two numbers and print their sum.',
     'a = input("First: ")\nb = input("Second: ")\nprint("Sum:", a + b)\n', ['12', '30'],
     'a = int(input("First: "))\nb = int(input("Second: "))\nprint("Sum:", a + b)\n',
     'Both values are strings, and `+` joins two strings: "12" and "30" make "1230". No error, because joining '
     'strings is allowed.'),
    ('order', 'logical', 'Print "Excellent" for 90 or more, "Pass" for 33 to 89.',
     'm = int(input("Marks: "))\nif m >= 33:\n    print("Pass")\nelif m >= 90:\n    print("Excellent")\n', ['95'],
     'm = int(input("Marks: "))\nif m >= 90:\n    print("Excellent")\nelif m >= 33:\n    print("Pass")\n',
     'The first true test wins (section 9.4). 95 is also 33 or more, so "Pass" is printed and the `elif` is never '
     'asked. Test the higher limit first.'),
    ('teen', 'logical', 'Print "Teenager" for ages 13 to 19.',
     'age = int(input("Age: "))\nif age >= 13 or age <= 19:\n    print("Teenager")\nelse:\n    print("Not a teenager")\n',
     ['25'],
     'age = int(input("Age: "))\nif age >= 13 and age <= 19:\n    print("Teenager")\nelse:\n    print("Not a teenager")\n',
     'With `or`, one true side is enough: 25 is at least 13, so the test is true. Both limits must hold: `and`.'),
    ('count3', 'logical', 'Count the numbers from 1 to 10 that 3 divides.',
     'for i in range(1, 11):\n    count = 0\n    if i % 3 == 0:\n        count = count + 1\nprint(count)\n', [],
     'count = 0\nfor i in range(1, 11):\n    if i % 3 == 0:\n        count = count + 1\nprint(count)\n',
     '`count = 0` is inside the loop, so the count starts again at every iteration. Start it once, before the loop.'),
    ('half', 'logical', 'Print half of 7 kg.',
     'w = 7\nprint("Half:", w // 2, "kg")\n', [],
     'w = 7\nprint("Half:", w / 2, "kg")\n',
     '`//` gives the whole part only (section 8.2): 3, not 3.5.'),
    ('countdown', 'logical', 'Count down 5, 4, 3, 2, 1.',
     'n = 5\nwhile n > 1:\n    print(n)\n    n = n - 1\n', [],
     'n = 5\nwhile n >= 1:\n    print(n)\n    n = n - 1\n',
     'When `n` is 1 the test `n > 1` is false, so 1 is never printed. Count the iterations on the boundary.'),
    ('discount', 'logical', 'Print the price of ₹800 after 10% off.',
     'price = 800\nprice = price * 10 / 100\nprint(price)\n', [],
     'price = 800\nprice = price - price * 10 / 100\nprint(price)\n',
     'Line 2 works out the discount (80.0), not the price after it. The discount must be taken off the price.'),
    ('swap', 'logical', 'Swap a and b, then print them.',
     'a = 5\nb = 9\na = b\nb = a\nprint(a, b)\n', [],
     'a = 5\nb = 9\na, b = b, a\nprint(a, b)\n',
     'After line 3, `a` is 9 and the 5 is lost; line 4 copies that 9 back. Swap in one line: `a, b = b, a`.'),
    ('total-inside', 'logical', 'Print the total of 1, 2 and 3 once, at the end.',
     'total = 0\nfor i in range(1, 4):\n    total = total + i\n    print("Total:", total)\n', [],
     'total = 0\nfor i in range(1, 4):\n    total = total + i\nprint("Total:", total)\n',
     'The `print()` is indented, so it is part of the loop and runs at every iteration. Indentation decides what '
     'belongs to the loop.'),
    # ------------------------------------------------------------------ no error
    ('shirts', 'none', 'Print the cost of 3 shirts at ₹450.',
     'print("Total:", 3 * 450)\n', [], None,
     'The program is correct: 3 × 450 = 1350.'),
    ('fives', 'none', 'Print 555 (the digit 5 three times).',
     'print("5" * 3)\n', [], None,
     'A string times a whole number repeats it: "5" three times is "555". `5 * 3` would give 15; the quotes make '
     'the difference.'),
    ('spaces', 'none', 'Ask for a number and print it plus 8.',
     'n = int(input("Number: "))\nprint(n + 8)\n', [' 42 '], None,
     'The spaces typed around 42 are allowed: `int()` ignores spaces at the start and end. The program prints 50.'),
    ('grade', 'none', 'Print "Excellent" for 90 or more, "Pass" for 33 to 89, "Fail" below.',
     'm = int(input("Marks: "))\nif m >= 90:\n    print("Excellent")\nelif m >= 33:\n    print("Pass")\nelse:\n'
     '    print("Fail")\n', ['95'], None,
     'The highest limit is tested first, so each mark reaches the right branch.'),
    ('squares', 'none', 'Print the squares of 0 to 4.',
     'for i in range(5):\n    print(i * i)\n', [], None,
     '`range(5)` gives 0, 1, 2, 3 and 4: five iterations, squares 0 to 16.'),
    ('half-ok', 'none', 'Print half of 7.',
     'print(7 / 2)\n', [], None,
     '`/` always gives a `float`: 3.5.'),
]

TYPED_FIX = {'rupee': ['500']}       # the corrected run types a number
NAMES = {'syntax': 'a syntax error', 'run-time': 'a run-time error', 'logical': 'a logical error', 'none': 'no error'}
WHERE = {'syntax': 'section 11.2', 'run-time': 'section 11.3', 'logical': 'section 11.4', 'none': 'sections 11.2 to 11.4'}


def screen_and_error(src, typed):
    """What the student sees: the screen (prompts and what was typed) and Python's error, exactly."""
    scr, _ = run_file(src, typed)
    _, err = traceback_of(src, typed)
    return scr, err


def build():
    data, seen = [], set()
    printed = (ROOT.parent.parent / '01-all-chapters-of-cbse-11' / 'ch11-errors-and-debugging')
    chapter = sorted(printed.glob('ch11-errors-and-debugging-v*.md'), key=lambda p: int(p.stem.split('-v')[-1]))[-1]
    text = chapter.read_text(encoding='utf-8')
    printed_lines = set(text.split('\n'))
    for key, kind, purpose, src, typed, fix, why in P:
        ok(key not in seen, key)
        seen.add(key)
        # book v6 (20 Dec 2026): no item repeats a printed question; the line that holds the error is compared (the lines of
        # the program that the correction changes), and the first line as before
        err_lines = [ln for ln in src.split('\n') if fix is not None and ln not in fix.split('\n')]
        ok(src.rstrip('\n') not in text, ('printed program?', key))
        ok(not [ln for ln in err_lines if len(ln.strip()) >= 12 and ln in printed_lines], ('printed error line?', key, err_lines))
        k, out, msg, line = outcome(src, typed)
        scr, err = screen_and_error(src, typed)
        right = None
        if fix is not None:
            ft = TYPED_FIX.get(key, typed)
            fk, fout, fmsg, _ = outcome(fix, ft)
            ok(fk == 'none', (key, 'the corrected program fails', fmsg))
            right, ferr = screen_and_error(fix, ft)
            ok(ferr == '', key)
        if k == 'none':
            k = 'none' if fix is None or scr == right else 'logical'
        ok(k == kind, (key, 'said', kind, 'Python', k, msg))
        if kind == 'syntax':
            ok(scr == '', (key, 'a syntax error printed something'))
        if kind == 'logical':
            ok(right is not None and right != scr, key)
        data.append({'key': key, 'kind': kind, 'purpose': purpose, 'program': src.rstrip('\n').split('\n'),
                     'typed': typed, 'screen': scr, 'error': err.rstrip('\n'), 'message': msg, 'line': line,
                     'right': right, 'fix': fix.rstrip('\n').split('\n') if fix else None,
                     'fixTyped': TYPED_FIX.get(key), 'why': why, 'where': WHERE[kind]})
    random.Random(11).shuffle(data)                  # mixed order, the same at every build
    counts = {k: sum(d['kind'] == k for d in data) for k in NAMES}
    ok(len(data) >= 40 and all(v >= 6 for v in counts.values()), counts)
    return data, counts


def page(data, counts):
    t = head('See it: which kind of error?', 'See it, sections 11.2 to 11.4',
             '' + f'{len(data)} programs. ' + 'Read what each is meant to do, decide what kind of error it has, then see what '
             'Python really did.')
    t += ('**How it works.** Each program says what it should do and what is typed when it runs. Choose one of the '
          'four buttons. The page then shows what Python printed (the screen, with the typed values, and any error '
          'message), the right kind, and why. For a logical error it also shows what the screen *should* show.\n\n'
          '**Remember the test (section 11.5):** nothing runs at all → a **syntax error**; it starts and then stops '
          'with a message → a **run-time error**; it ends normally with a wrong result → a **logical error**.\n\n'
          f'*There are {counts["syntax"]} syntax errors, {counts["run-time"]} run-time errors, {counts["logical"]} '
          f'logical errors and {counts["none"]} programs with no error, in mixed order. Python {PYV} ran every '
          'program when this page was made; nothing runs in your browser.*\n\n')
    t += '''<div class="ch11-kind" markdown="0">
<p><label>Program: <select id="k11-select"></select></label>
<button id="k11-prev" class="md-button">Previous</button>
<button id="k11-next" class="md-button">Next</button>
<span id="k11-score" class="ch11-kind-score"></span></p>
<p id="k11-purpose" class="ch11-kind-purpose"></p>
<div id="k11-code"></div>
<p id="k11-typed"></p>
<p class="ch11-kind-buttons"><b>What kind of error?</b><br>
<button class="md-button" id="k11-syntax">Syntax error</button>
<button class="md-button" id="k11-run-time">Run-time error</button>
<button class="md-button" id="k11-logical">Logical error</button>
<button class="md-button" id="k11-none">No error</button></p>
<div id="k11-answer"></div>
</div>
'''
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    t += f'<script id="k11-data" type="application/json">{js}</script>\n'
    t += '''<script>
document.addEventListener('DOMContentLoaded', function () {   /* the site's scripts load after this page's text */
  var data = JSON.parse(document.getElementById('k11-data').textContent);
  Ch11Kind.page(data);
});
</script>

'''
    t += ('**After the page.** The same four kinds are asked in the [questions](questions/index.md) ("Identify the '
          'kind"), and the [notebook](practice-colab-notebook.md) lets you break and correct programs yourself.\n')
    write('see-it-which-kind-of-error.md', t)


def main():
    data, counts = build()
    page(data, counts)
    r = subprocess.run(['node', 'tools/ch11_page_test.js'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0, 'page test failed')
    print('programs', len(data), counts, 'checks', checks[0])


if __name__ == '__main__':
    main()
