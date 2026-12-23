"""Chapter 11 online pages (3 Dec 2026; online plan ch11-online-plan-v4-1.md, approved "83 CH11-7": O-A to O-G, O-E as
Python 3.12 only).
  more-11-2-syntax.md               O3  every syntax error of Class XI (each compiled here), compile-time (BM1), IDLE (QR 1103)
  more-11-3-run-time.md             O4  every run-time error with examples, crash (BM2), error vs exception (BM4),
                                        FileNotFoundError (BM5), a first try-except in a blue box (H5), flowcharts (QR 1104)
  more-11-4-logical.md              O5  twenty logical errors, each with the test that finds it; flowcharts (QR 1105)
  more-11-1-errors-and-debugging.md  book v6 (20 Dec 2026, plan v6-1 O-A): shell or file, name the kind (15 lines),
                                        testing and debugging, Figure 11.2 larger (QR 1112)
  more-11-5-three-kinds.md          book v6: one more program with three kinds, keyword or name? (12 words); flowcharts
                                        (QR 1113)
  more-11-6-reading-errors.md       O6  the whole traceback part by part with Figure 11.4 larger, the eight tracebacks,
                                        the mistake that is earlier; flowcharts (QR 1106)
  revise-exam-bytes.md              book v6 (O-G): the seven Exam Bytes, each fact checked by Python
  more-11-7-debugging.md            O7  IDLE's debugger step by step, code tracing (BM3), halving the search, the
                                        troubleshooting guide by symptom (L5), choosing test inputs (QR 1107)
  more-11-8-correcting-code.md      O8  30 more "rewrite after removing the errors", every kind checked by running;
                                        the papers' "syntax errors" (Q3); flowcharts of the worked examples (QR 1108)
  practice-break-it-on-purpose.md   O10 four programs broken one way at a time (E11)
  beyond-try-except.md              O12 try and except (D2), the flow of try-except-else-finally drawn by algo_lib
  beyond-more-debugging-tools.md    O13 VS Code and Colab, assert, pdb (G9)
  index.md                          O1  every page in three groups with tags (H4) (QR 1101)
  practise-and-revise.md            O20 the end page (QR 1111)
Run from the repository root:  python tools/ch11_pages.py"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch11_flow as F  # noqa: E402
from ch11_common import (CH, D, IMG, PROJECT, PYV, SYNTAX_KINDS, c, checks, code, further_box, head, links,  # noqa: E402
                         message_of, numbered, ok, outcome, run_file, screen, traceback_of, write)
from ch11_qflow import render  # noqa: E402

sys.path.insert(0, str(PROJECT / '50-tools'))
from algo_lib import Algo, Edge, Node  # noqa: E402,F401


def flows(keys, heading, intro='', trace=()):
    items = F.items()
    t = (f'## Flowcharts: {heading}\n\n' + intro +
         'Each program of the book is drawn box by box, with the path of one input in orange, a table of which box is which '
         'line, the screen, and what other inputs give. When the program stops with a run-time error, the path ends at the '
         'box where Python stops.\n\n')
    for k in keys:
        it = items[k]
        t += render(it, f'In the book: {it.where}', PROBLEMS[k], it.hint or ANSWERS.get(k, ''), level='###',
                    trace=k in trace)
    return t


PROBLEMS = {
    'percent': 'Read the marks out of 50 and print the percentage.',
    'noclass': 'Read the number of students and the total marks; print "A large class" when the total is more than 1000, '
               'otherwise the average.',
    'marks3': 'Read the marks of three tests and print their total (as printed in the book: with the error).',
    'marks3-fixed': 'The same, corrected: each input converted with `int()`.',
    'sum1n': 'Read n and print 1 + 2 + … + n (as printed in the book: with the error).',
    'sum1n-fixed': 'The same, corrected.',
    'three': 'Print the cost of 10 pens at ₹5 each. Run 3 of the book: the two names corrected, `price` still the string "5".',
    'three-fixed': 'The same with all three mistakes corrected.',
    'line2': 'Read the number of items and their prices; print the average price (as printed in the book: with the error).',
    'line2-fixed': 'The same, corrected.',
    'average': 'The program of Figure 11.4 (`average.py`): add three bills and print their total and average. Line 2 gives '
               '`count` the value 0 instead of 3.',
    'we1': 'Read a number and print whether it is even or odd.',
    'we2': 'Print the sum of 1 to 5.',
    'we3': 'Read the price of a shirt and print the cost of 3.',
}
ANSWERS = {}


# ================================================================ O3: 11.2 syntax errors
SYNTAX = [  # (what was written, the cure); the message is made by Python here
    ('if marks >= 33\n    print("Pass")', 'A colon after every header: `if marks >= 33:`'),
    ('total = (450 + 1200', 'Close the bracket: `(450 + 1200)`'),
    ('print("Hello)', 'Close the quote: `print("Hello")`'),
    ("print('It's open')", 'Double quotes outside, the apostrophe inside: `"It\'s open"`'),
    ('whlie n > 0:\n    n = n - 1', 'Spell the keyword: `while`'),
    ('If n > 0:\n    print(n)', '`if` in small letters'),
    ('if n = 0:\n    print(n)', '`==` to compare: `if n == 0:`'),
    ('for = 5', 'A keyword cannot be a name: `count = 5`'),
    ('if True:\nprint(1)', 'Indent the block: four spaces before `print(1)`'),
    ('if True:\n\tx = 1\n        y = 2', 'Four spaces everywhere; never a tab in one line and spaces in the next'),
    ('30 = num', 'The name goes on the left: `num = 30`'),
    ('x = *-1', 'To make `x` negative: `x = x * -1` or `x = -x`'),
    ('print("Sum" x)', 'A comma between the values: `print("Sum", x)`'),
    ('marks = [45, 38 50]', 'A comma between the items: `[45, 38, 50]`'),
    ('print "Hello"', 'Brackets round what is printed: `print("Hello")`'),
    ('if x => 5:\n    print(x)', '`>=` (greater than or equal: the `>` first)'),
    ('if x === 5:\n    print(x)', '`==`: Python has no `===`'),
    ('while x > 0\n    x = x - 1', 'A colon after the `while` header'),
    ('for i in range(5)\n    print(i)', 'A colon after the `for` header'),
    ('x = 3\nelse:\n    print(x)', '`else` only after an `if` (or a loop) block'),
    ('elif x > 3:\n    print(x)', '`elif` only after an `if` block'),
    ('print("a"))', 'One closing bracket for each opening one'),
    ('total = 5 +', 'Finish the expression: `total = 5 + 7`'),
    ('2nd_mark = 40', 'A name cannot start with a digit: `mark_2 = 40`'),
    ('my marks = 40', 'No spaces in a name: `my_marks = 40`'),
    ('price$ = 40', 'Only letters, digits and `_` in a name: `price = 40`'),
    ('x = 5\n  y = 6', 'A line not inside a block starts at the left edge'),
    ('if x > 5:\n    print(1)\n  print(2)', 'Each line back at exactly the level of a block above it (here 0 or 4 spaces)'),
    ('True = 1', '`True` is a keyword: choose another name'),
    ('x + 1 = y', 'The name on the left: `y = x + 1`'),
    ("print('Hi\")", 'The same kind of quote at both ends: `print("Hi")`'),
    ('break', '`break` only inside a loop'),
    ('else if x > 5:\n    print(x)', '`elif`, one word, and only after an `if` block'),
    ('print("Total:" + )', 'Something after `+`, or no `+`: `print("Total:")`'),
]


def syntax_rows():
    t = '| What was written | What Python 3.12 says | The cure |\n|---|---|---|\n'
    n = 0
    for src, cure in SYNTAX:
        prog = ('x = 1\nn = 1\n' if src.startswith(('if x', 'if n', 'while x', 'x + 1', 'print("Sum')) else '') + src + '\n'
        msg = message_of(prog)
        ok(msg.split(':')[0] in SYNTAX_KINDS, (src, msg))
        shown = src.replace('\t', '→').replace('\n', ' ⏎ ')
        t += f'| {c(shown)} | {c(msg)} | {cure} |\n'
        n += 1
    return t, n


def page_112():
    t = head('Online for 11.2: syntax errors', 'section 11.2',
             'Every syntax error a Class XI program meets, each with Python\'s message and the cure; why it is also called a '
             'compile-time error; how IDLE warns you before you run.')
    first = 'print("This line comes first")\nprint("So does this one")\nif 5 > 2\n    print("Bigger")\n'
    kind, out, msg, line = outcome(first)
    ok(kind == 'syntax' and out == '' and msg == "SyntaxError: expected ':'" and line == 3)
    _, tb = traceback_of(first)
    t += ('## Explained: Why it is also called a compile-time error\n\nBefore Python runs a program, it reads the whole file and '
          'translates it into simpler instructions for itself (called **bytecode**). This translation is called '
          '**compiling**. A line that breaks a writing rule cannot be translated, so the translation stops, and with it the '
          'whole program: **no line runs**, not even the first. That is why some books and papers call syntax errors '
          '**compile-time errors**: they are found at the time the program is compiled, before it runs. In Python the two '
          'names mean the same thing.\n\nThe program below has its mistake on line 3, yet lines 1 and 2 print nothing:\n\n'
          + code(numbered(first), 'text') + '\n*What Python shows:*\n\n' + code(tb, 'text') +
          '\nCompare a **run-time** error: there the lines before the bad line **have** run (section 11.3). Languages such '
          'as Java and C find even more mistakes while compiling, such as a misspelt name: see the '
          '[Compare page](compare-errors-in-java-and-c.md).\n\n')
    rows, n = syntax_rows()
    t += (f'## Practice: {n} syntax errors, with Python\'s message and the cure\n\nEach line below was given to Python {PYV}; the '
          'middle column is the last line of what it printed. `⏎` marks a new line and `→` a tab.\n\n' + rows + '\n')
    t += ('**Messages differ between versions.** These messages are Python ' + PYV + '\'s. Another version of Python may word some of them differently, or put the arrow `^` in another place. The rule of section 11.6 works with every version: read the last line, then look at the line named and the line above it.\n\n')
    t += ('## Explained: Where the arrow points\n\nPython puts the arrow `^` where it **noticed** the problem. For a missing colon that '
          'is the end of the line; for a bracket that is never closed, it is the bracket itself, even if the line where you '
          'meant to close it is further down:\n\n')
    for src in ['total = (450 + 1200\nprint(total)\n', 'name = "Asha\nprint(name)\n', 'marks = [45, 38 50]\n']:
        _, tb = traceback_of(src)
        ok(tb.strip().splitlines()[-1].startswith('SyntaxError'))
        t += code(numbered(src), 'text') + '\n' + code(tb, 'text') + '\n'
    t += ('## Explained: IDLE warns you before you run\n\nIDLE colours the words of a program as you type: **keywords orange** '
          '(`if`, `while`, `for`, `else`), **strings green**, **built-in functions purple** (`print`, `input`, `int`), '
          '**comments red**. A misspelt keyword such as `whlie` stays **black**: if a word you meant as a keyword does not '
          'turn orange, it is misspelt. A string whose closing quote is missing turns the rest of the line green.\n\n'
          '![IDLE: a misspelt keyword stays black; on running, a box names the syntax error and the place is marked in '
          'red](../../assets/images/ch11/c11-col-idle-syntax.png){ width="640" }\n\n'
          '*Left: `whlie` is black, `while` is orange. Right: after F5, IDLE shows a box with the message and marks the '
          'place of the error in red in the editor; press OK and correct it there.*\n\n')
    write('more-11-2-syntax.md', t)


# ================================================================ O4: 11.3 run-time errors
RUNTIME = [  # error name, cause, examples (each must give exactly that error), cure
    ('ZeroDivisionError', 'Dividing by 0, with `/`, `//` or `%`',
     ['print(7 / 0)', 'print(7 // 0)', 'print(7 % 0)', 'print(7.5 / 0)'], 'Check the divisor first: `if count != 0:`'),
    ('ValueError', 'The right type, but a value it cannot use',
     ['print(int("12a"))', 'print(int("17.5"))', 'print(float("abc"))', 'print(int(""))'], 'Check the input, or ask again'),
    ('TypeError', 'An operation on the wrong type',
     ['print("Total: " + 50)', 'print("5" * "2")', 'print(len(5))', 'print(abs("7"))', 'print(5 + None)'],
     'Convert first: `str(50)`, `int("5")`; or use a comma in `print()`'),
    ('NameError', 'A name with no value yet, or misspelt',
     ['total = 5\nprint(totl)', 'Print("Hi")', 'x = true', 'print(score)\nscore = 10'],
     'Spell it as it was first given a value; give it a value before using it'),
    ('IndexError', 'A position that does not exist', ['print([5, 8][2])', 'print("abc"[3])', 'print([][0])'],
     'Positions run from 0 to length − 1'),
    ('KeyError', 'A dictionary key that does not exist', ['print({"S": 499}["M"])', 'print({"S": 499}["s"])'],
     'Use a key that is there (keys are case-sensitive)'),
    ('EOFError', '`input()` with nothing left to read', ['x = input()'], 'Give the input'),
    ('OverflowError', 'A float too large', ['print(10.0 ** 400)', 'print(2.0 ** 10000)'],
     'Use an `int` if you can: `10 ** 400` works, an `int` never overflows'),
]


def runtime_table():
    t = '| Error | Its cause | Examples, and what Python says | The cure |\n|---|---|---|---|\n'
    for name, cause, exs, cure in RUNTIME:
        shown = []
        for ex in exs:
            msg = message_of(ex)
            ok(msg.startswith(name + ':') or msg == name, (ex, msg))
            shown.append(f'{c(ex.replace(chr(10), " ⏎ "))} → {c(msg)}')
        t += f'| `{name}` | {cause} | ' + '<br>'.join(shown) + f' | {cure} |\n'
    return t


def page_113():
    t = head('Online for 11.3: run-time errors', 'section 11.3',
             'Every run-time error of Class XI with several examples; what "crash" means; error and exception; a first look '
             'at catching an exception; the flowcharts of the section\'s programs.')
    t += ('## Explained: The run-time errors of Class XI\n\nEach example was run in Python; the message is the last line of what '
          'Python printed. `⏎` marks a new line.\n\n' + runtime_table() + '\n')
    t += ('**Which run-time error is it?** The figure of section 11.3 (Figure 11.3), larger: six questions in the order in '
          'which Python itself meets the problems. Ask them in this order when a paper asks you to name the error of a '
          'line.\n\n' + wfig('c11-w4-which-runtime-v5-2.png', 'Which run-time error is it? Six questions, in the order in '
          'which Python meets the problems') + '\n')
    big = 10 ** 400
    ok(len(str(big)) == 401)
    t += ('## Explained: What "crash" and "abnormal end" mean\n\nWhen a run-time error stops a program, people say the program '
          '**crashed**, or **ended abnormally**: it did not reach its last line, and it stopped without doing all its work. '
          'A program that ends normally reaches its last line. Python shows a crash with a traceback (section 11.6); the '
          'output printed before the bad line stays on the screen:\n\n')
    prog = 'print("Bill for 3 items")\nprice = 499\nqty = int("3 pieces")\nprint("Total:", price * qty)\n'
    out, err = screen(prog)
    ok(out == 'Bill for 3 items\n' and err.startswith('ValueError'))
    t += code(numbered(prog), 'text') + '\n' + code(out + err, 'text') + '\nLine 1 ran; line 3 crashed the program; line 4 never ran.\n\n'
    t += ('## Explained: Error or exception: more examples\n\nBooks use the two words in this way. An **error** is a mistake in the '
          'program: the programmer corrects it by changing the code. An **exception** is something unusual that happens '
          'while a correct program runs, often caused from outside: the program cannot prevent it, but it can be made ready '
          'for it. In Python every run-time error is raised as an exception, whatever its cause.\n\n'
          '| What happened | Error or exception? | Why |\n|---|---|---|\n'
          '| `whlie n > 0:` typed in the program | Error (syntax) | The code is wrong; correct the code |\n'
          '| `average = a + b / 2` meant as an average | Error (logical) | The code is wrong; correct the code |\n'
          '| The user types `4o` where a number is asked | Exception (`ValueError`) | The code is right; the input is unusual |\n'
          '| The user types 0 students | Exception (`ZeroDivisionError`) | The code is right for every other input |\n'
          '| The file the program opens is missing | Exception (`FileNotFoundError`) | Nothing in the code is wrong; the disk is |\n'
          '| `print(totl)` when the name is `total` | Error (a misspelt name, shown as a `NameError` exception) | The code is wrong |\n\n')
    msg = message_of('open("marks-2026.txt")')
    ok(msg.startswith('FileNotFoundError'))
    t += (f'**Files (Class XII).** Reading a file is taught in Class XII. When the file does not exist, Python stops with '
          f'`{msg}`: a run-time error caused by something outside the program.\n\n')
    tryprog = ('try:\n    marks = int(input("Marks: "))\n    print("Percentage:", marks * 2)\nexcept ValueError:\n'
               '    print("Please type the marks in digits.")\n')
    out1, e1 = screen(tryprog, ['4o'])
    out2, e2 = screen(tryprog, ['40'])
    ok(e1 == '' and e2 == '' and out1.endswith('Please type the marks in digits.\n') and out2.endswith('Percentage: 80\n'))
    t += further_box('**A first look at catching an exception (Class XII).** A program can be made ready for an exception '
                     'with `try` and `except`: the lines that may fail go under `try:`, and what to do instead goes under '
                     '`except`:\n\n' + code(tryprog) + '\n*With `4o`:*\n\n' + code(out1, 'text') + '\n*With `40`:*\n\n'
                     + code(out2, 'text') + '\nThe program no longer crashes. This is not in the Class XI syllabus; the '
                     'whole story is on the page [try and except](beyond-try-except.md).')
    t += flows(['percent', 'noclass'], 'the percentage calculator and the class with no students')
    write('more-11-3-run-time.md', t)


# ================================================================ O5: 11.4 logical errors
LOGICAL = [  # (what was meant, wrong program, corrected program, test input, the answer you worked out by hand)
    ('The total of three marks', 'a = input()\nb = input()\nc = input()\nprint(a + b + c)',
     'a = int(input())\nb = int(input())\nc = int(input())\nprint(a + b + c)', ['45', '38', '50'], '133'),
    ('The sum 1 + 2 + … + n', 'n = int(input())\ns = 0\nfor i in range(1, n):\n    s = s + i\nprint(s)',
     'n = int(input())\ns = 0\nfor i in range(1, n + 1):\n    s = s + i\nprint(s)', ['4'], '10'),
    ('Pass from 33 marks', 'm = int(input())\nif m > 33:\n    print("Pass")\nelse:\n    print("Fail")',
     'm = int(input())\nif m >= 33:\n    print("Pass")\nelse:\n    print("Fail")', ['33'], 'Pass'),
    ('A weekend day', 'd = input()\nif d == "Sat" and d == "Sun":\n    print("Holiday")\nelse:\n    print("Working day")',
     'd = input()\nif d == "Sat" or d == "Sun":\n    print("Holiday")\nelse:\n    print("Working day")', ['Sun'], 'Holiday'),
    ('The total of n prices', 'n = int(input())\nfor i in range(n):\n    total = 0\n    total = total + int(input())\nprint(total)',
     'n = int(input())\ntotal = 0\nfor i in range(n):\n    total = total + int(input())\nprint(total)', ['3', '10', '20', '30'], '60'),
    ('Count the items', 'count = 1\nfor item in [499, 1299, 250]:\n    count = count + 1\nprint(count)',
     'count = 0\nfor item in [499, 1299, 250]:\n    count = count + 1\nprint(count)', [], '3'),
    ('The average of two numbers', 'a = int(input())\nb = int(input())\nprint(a + b / 2)',
     'a = int(input())\nb = int(input())\nprint((a + b) / 2)', ['450', '1200'], '825.0'),
    ('The exact average of 7 and 8', 'print((7 + 8) // 2)', 'print((7 + 8) / 2)', [], '7.5'),
    ('Marks out of 50 as a percentage', 'm = int(input())\nprint(m / 100 * 50)', 'm = int(input())\nprint(m / 50 * 100)',
     ['40'], '80.0'),
    ('One grade for each mark', 'm = int(input())\nif m >= 75:\n    print("A")\nif m >= 40:\n    print("B")',
     'm = int(input())\nif m >= 75:\n    print("A")\nelif m >= 40:\n    print("B")', ['90'], 'A'),
    ('Grades A from 75, B from 40, else C', 'm = int(input())\nif m >= 40:\n    print("B")\nelif m >= 75:\n    print("A")\nelse:\n    print("C")',
     'm = int(input())\nif m >= 75:\n    print("A")\nelif m >= 40:\n    print("B")\nelse:\n    print("C")', ['90'], 'A'),
    ('The total, printed once at the end', 'total = 0\nfor p in [100, 200, 300]:\n    total = total + p\n    print(total)',
     'total = 0\nfor p in [100, 200, 300]:\n    total = total + p\nprint(total)', [], '600'),
    ('Swap a and b', 'a = 5\nb = 9\na = b\nb = a\nprint(a, b)', 'a = 5\nb = 9\na, b = b, a\nprint(a, b)', [], '9 5'),
    ('Count to 3', 'count = 0\nfor i in range(3):\n    count == count + 1\nprint(count)',
     'count = 0\nfor i in range(3):\n    count = count + 1\nprint(count)', [], '3'),
    ('The largest of three numbers typed', 'big = 0\nfor i in range(3):\n    x = int(input())\n    if x > big:\n        big = x\nprint(big)',
     'big = int(input())\nfor i in range(2):\n    x = int(input())\n    if x > big:\n        big = x\nprint(big)', ['-5', '-2', '-9'], '-2'),
    ('The last digit of a number', 'n = int(input())\nprint(n // 10)', 'n = int(input())\nprint(n % 10)', ['4721'], '1'),
    ('17.9 to the nearest whole number', 'print(int(17.9))', 'print(round(17.9))', [], '18'),
    ('Fahrenheit to Celsius', 'f = float(input())\nprint(f - 32 * 5 / 9)', 'f = float(input())\nprint((f - 32) * 5 / 9)',
     ['212'], '100.0'),
    ('A leap year', 'y = int(input())\nif y % 4 == 0:\n    print("Leap")\nelse:\n    print("Not leap")',
     'y = int(input())\nif (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:\n    print("Leap")\nelse:\n    print("Not leap")',
     ['1900'], 'Not leap'),
    ('Pass from 33, marks compared', 'm = input()\nif m >= "33":\n    print("Pass")\nelse:\n    print("Fail")',
     'm = int(input())\nif m >= 33:\n    print("Pass")\nelse:\n    print("Fail")', ['100'], 'Pass'),
    ('10% off a price', 'price = 500\nprice - price * 10 / 100\nprint(price)',
     'price = 500\nprice = price - price * 10 / 100\nprint(price)', [], '450.0'),
]
LOGICAL_WHY = [
    '`input()` gives strings, and `+` joins strings.',
    '`range(1, n)` stops before `n`.',
    '`>` leaves out the edge value 33.',
    'A day cannot be both: `and` is never true here.',
    '`total` is set to 0 again at every iteration.',
    'The counter should start at 0.',
    '`/` is done before `+`.',
    '`//` drops the fraction.',
    'The formula is upside down.',
    'Two separate `if`s: both can be true.',
    'The wider test comes first, so 90 never reaches `>= 75`.',
    'The `print()` is inside the loop.',
    'After `a = b`, the old value of `a` is lost.',
    '`==` compares and throws the answer away; it does not give a value.',
    '`big` starts at 0, larger than every negative number.',
    '`// 10` drops the last digit; `% 10` gives it.',
    '`int()` cuts off the fraction; it does not round.',
    '`*` and `/` are done before `-`: brackets needed.',
    '1900 is divisible by 4 but not a leap year (divisible by 100, not by 400).',
    'Strings are compared letter by letter: "100" < "33" because "1" < "3".',
    'The line works out the new price and throws it away.',
]


def run_out(src, typed):
    out, err = traceback_of(src + '\n', typed)
    ok(err == '', (src, err))
    return out.strip()


def page_114():
    assert len(LOGICAL) == len(LOGICAL_WHY) == 21
    t = head('Online for 11.4: logical errors', 'section 11.4',
             'Twenty-one logical errors from Chapters 7 to 10, each with the test input that finds it; choosing tests that a '
             'wrong formula cannot pass by luck; the flowcharts and trace tables of the section\'s programs.')
    t += ('## Practice: Twenty-one logical errors, each with the test that finds it\n\nEvery program below runs and ends normally: '
          'no message. Only the test shows the error: the answer worked out by hand does not match what the program '
          'prints. Each wrong and corrected program was run with the test input shown.\n\n')
    for i, ((meant, wrong, right, typed, want), why) in enumerate(zip(LOGICAL, LOGICAL_WHY), 1):
        w = run_out(wrong, typed)
        r = run_out(right, typed)
        ok(r == want and w != want, (meant, w, r, want))
        inp = ('typed: ' + ', '.join(typed)) if typed else 'no input'
        t += (f'### {i}. {meant}\n\n' + code(wrong) + f'\n*Test ({inp}).* Worked out by hand: **{want}**. The program '
              f'prints: **{w.replace(chr(10), " / ")}**. *Why:* {why}\n\n*Corrected:*\n\n' + code(right) + '\n')
    # the price-per-item warning of the book
    ok(5 / 5 == 1.0 and 4 / 100 != 100 / 4)
    t += ('## Explained: Tests that a wrong formula cannot pass by luck\n\nThe book\'s warning: a program that works out the price of '
          'one item as `items / total` instead of `total / items` passes a test with 5 items for ₹5, because then both '
          'give 1.0. Choose test values that are **different from each other** and **not 0 or 1**, so that a wrong formula '
          'gives a different answer:\n\n| Test | `total / items` (right) | `items / total` (wrong) | Does the test catch it? |\n'
          '|---|:-:|:-:|---|\n')
    for items_, total in [(5, 5), (1, 1), (4, 100), (3, 750)]:
        right, wrong = total / items_, items_ / total
        t += f'| {items_} items for ₹{total} | {right} | {wrong} | {"No" if right == wrong else "Yes"} |\n'
    t += '\n'
    t += flows(['marks3', 'marks3-fixed', 'sum1n', 'sum1n-fixed'], 'the three test marks and "meant to add 1 + 2 + … + n", before '
               'and after the correction, with their trace tables', trace=('marks3', 'marks3-fixed', 'sum1n', 'sum1n-fixed'))
    write('more-11-4-logical.md', t)


# ================================================================ O6: 11.5 and 11.6
def page_116():
    t = head('Online for 11.6: reading an error message', 'section 11.6',
             'A whole traceback, part by part, with the figure of the book larger; the tracebacks of the eight run-time '
             'errors of section 11.3; three more programs whose mistake is on an earlier line; the flowcharts of the '
             'section\'s programs.')
    prog = ('marks = [45, 38, 50]\ntotal = 0\nfor m in marks:\n    total = total + m\naverage = total / len(marks)\n'
            'print("Average:", average)\nprint("Best:", marks[3])\n')
    out, tb = traceback_of(prog)
    ok(out == 'Average: 44.333333333333336\n' and tb.strip().endswith('IndexError: list index out of range'))
    t += ('## Explained: A whole traceback, part by part\n\nThis program prints the average of three marks, then the best mark, '
          'but asks for position 3 of a list whose positions are 0, 1 and 2:\n\n' + code(numbered(prog), 'text') +
          '\n*What Python shows:*\n\n' + code(out + tb, 'text') + '\n')
    tl = tb.strip().splitlines()
    ok(tl[0] == 'Traceback (most recent call last):' and 'line 7' in tl[1])
    t += ('| Part of the message | What it tells you |\n|---|---|\n'
          f'| {c(tl[0])} | A run-time error happened; what follows traces back to the line where the program stopped. '
          '"Most recent call last" means the line that failed is at the bottom |\n'
          f'| {c(tl[1].strip())} | The file and the **line number**: where it stopped |\n'
          f'| {c(tl[2].strip())} | The line itself, copied, so you need not look for it |\n'
          + (f'| {c(tl[3].strip())} | The marks `^` under the part of the line that failed |\n' if len(tl) > 4 else '') +
          f'| {c(tl[-1])} | **Read this first**: the kind of error (`IndexError`) and what went wrong |\n\n'
          + '\nThe book\'s Figure 11.4, larger: the traceback of `average.py`, whose mistake is on line 2, with its parts '
          'labelled. Its flowchart is at the end of this page.\n\n'
          + wfig('c11-w2-traceback-v5-2.png', 'A traceback with its parts labelled: the line where the program stopped and '
                 'the kind of error') + '\n' +
          'In Class XII, when programs have functions, a traceback has several `File … line …` pairs, one for each function '
          'that was running; the last one is still where the program stopped.\n\n')
    # the eight tracebacks
    t += ('## Practice: The tracebacks of the eight run-time errors\n\nThe eight errors of section 11.3, each in a program of '
          'two or three lines; each traceback is exactly '
          'what Python printed. Read the last line first.\n\n')
    for name, prog_, typed_ in [
            ('ZeroDivisionError', 'students = 0\ntotal = 900\nprint(total / students)\n', []),
            ('ValueError', 'marks = int("4o")\nprint(marks)\n', []),
            ('TypeError', 'total = 50\nprint("Total: " + total)\n', []),
            ('NameError', 'total = 50\nprint(totl)\n', []),
            ('IndexError', 'marks = [45, 38, 50]\nprint(marks[3])\n', []),
            ('KeyError', 'sizes = {"S": 499, "M": 599}\nprint(sizes["L"])\n', []),
            ('EOFError', 'name = input("Name: ")\nprint(name)\n', []),
            ('OverflowError', 'x = 10.0\nprint(x ** 400)\n', [])]:
        out_, tb_ = traceback_of(prog_, typed_)
        ok(tb_.strip().splitlines()[-1].startswith(name), (name, tb_))
        t += f'**`{name}`**\n\n' + code(numbered(prog_), 'text') + '\n' + code(out_ + tb_, 'text') + '\n'
    t += ('`EOFError` appears when a program asks for input and none can come: here the program was run with nothing to '
          'read. In IDLE you will rarely see it, because the shell waits for you to type.\n\n')
    # the mistake is earlier
    t += ('## Practice: Three more programs whose mistake is on an earlier line\n\nIn each, the line named in the message looks '
          'correct. Look above it, at where its values came from.\n\n')
    for prog_, typed_, cure in [
            ('price = input("Price: ")\nqty = 3\ntotal = price * qty * 1.18\nprint("With GST:", total)\n', ['499'],
             'Line 1 should be `price = float(input("Price: "))`: line 3 is only where the string was used.'),
            ('marks = [45, 38, 50]\nlast = len(marks)\nprint("Last mark:", marks[last])\n', [],
             'Line 2 should be `last = len(marks) - 1`: the last position is one less than the length.'),
            ('total_marks = 0\nfor m in [45, 38, 50]:\n    total = total + m\nprint(total)\n', [],
             'Line 1 gave a value to `total_marks`, but the loop uses `total`. Use one name in both places.')]:
        out_, tb_ = traceback_of(prog_, typed_)
        ok(tb_.strip() != '', prog_)
        line = re.findall(r'line (\d+)', tb_)[-1]
        ok(int(line) > 1)
        t += code(numbered(prog_), 'text') + '\n' + code(tb_.strip().splitlines()[-1], 'text') + f'\nThe message names line {line}. {cure}\n\n'
    t += flows(['line2', 'line2-fixed', 'average'], 'the program whose mistake is on line 2, before and after the correction',
               'The last chart is `average.py` of Figure 11.4: its path ends at box 4, where Python stops, although the '
               'mistake is in box 2. ')
    write('more-11-6-reading-errors.md', t)


KEYWORD_OR_NAME = [  # (what was written, the word meant); the kind and the message are Python's
    ('wihle stock > 0:\n    stock = stock - 1\n', 'while'),
    ('pirnt("Sale starts today")\n', 'print'),
    ('in_stock = Ture\nprint(in_stock)\n', 'True'),
    ('size = "M"\nif size == "M":\n    print("Medium")\nesle:\n    print("Other")\n', 'else'),
    ('Print("Welcome")\n', 'print'),
    ('size = "S"\nif size == "M":\n    print("Medium")\nElif size == "S":\n    print("Small")\n', 'elif'),
    ('for i in rnage(3):\n    print(i)\n', 'range'),
    ('for i in range(3):\n    brek\n', 'break'),
    ('size = inptu("Size: ")\n', 'input'),
    ('discount = none\nprint(discount)\n', 'None'),
    ('fro i in range(3):\n    print(i)\n', 'for'),
    ('stock = 4\niff stock > 0:\n    print("In stock")\n', 'if'),
]


def page_115():
    t = head('Online for 11.5: the three kinds together', 'section 11.5',
             'One more program with all three kinds, corrected one at a time; twelve misspelt words, each a syntax error or '
             'a run-time error depending on what the word was; the flowcharts of the section\'s program.')
    # a second program with all three kinds, one at a time
    v1 = ('items = int(input("Items: "))\ntotal = 0\nfor i in range(items)\n    total = total + float(input("Price: "))\n'
          'print("Average:", totl / items)\nprint("With 10% off:", total - 10 / 100)\n')
    typed = ['2', '100', '300']
    k1, _, m1, l1 = outcome(v1, typed)
    v2 = v1.replace('range(items)\n', 'range(items):\n')
    k2, o2, m2, l2 = outcome(v2, typed)
    v3 = v2.replace('totl', 'total')
    k3, o3, m3, _ = outcome(v3, typed)
    v4 = v3.replace('total - 10 / 100', 'total - total * 10 / 100')
    k4, o4, m4, _ = outcome(v4, typed)
    ok(k1 == 'syntax' and m1 == "SyntaxError: expected ':'" and l1 == 3)
    ok(k2 == 'run-time' and m2.startswith("NameError: name 'totl' is not defined") and l2 == 5)
    ok(k3 == 'none' and 'With 10% off: 399.9' in o3)
    ok(k4 == 'none' and 'With 10% off: 360.0' in o4)
    t += ('## Explained: One more program, three kinds, one at a time\n\nMeant: read the number of items and their prices, print the '
          'average price and the total after 10% off. Typed each time: 2, 100, 300.\n\n' + code(numbered(v1), 'text') +
          f'\n- **Run 1:** `{m1}` on line {l1}: nothing runs, not even line 1. Add the colon.\n'
          f'- **Run 2:** the prices are read, then `{m2}` on line {l2}. Correct `totl` to `total`.\n'
          f'- **Run 3:** no message. It prints `Average: 200.0` and `With 10% off: 399.9`, but 10% off ₹400 is ₹360: a '
          'logical error. `total - 10 / 100` takes away 0.1. Correct it to `total - total * 10 / 100`; now it prints '
          '`With 10% off: 360.0`.\n\n')
    # keyword or name? (book v6, 11.5)
    t += ('## Practice: Keyword or name?\n\nA misspelt word gives a **syntax error** when the word was meant to be a '
          '**keyword** (`while`, `else`, `for`): Python reads the whole file first, finds a line that breaks its rules, and '
          'nothing runs. It gives a **run-time error**, a `NameError`, when the misspelt word is taken as a **name** (of a '
          'function such as `print`, or a value such as `True` written wrongly): every rule is kept, and Python finds out '
          'only when the line runs that the name has no value. Cover the answers and decide each one first.\n\n')
    kinds = {'syntax': 0, 'run-time': 0}
    for i, (prog_, meant) in enumerate(KEYWORD_OR_NAME, 1):
        k, out_, msg, line = outcome(prog_, ['M'] if 'inptu' in prog_ else [])
        ok(k in kinds, (prog_, k))
        kinds[k] += 1
        ok((k == 'run-time') == msg.startswith('NameError'), (prog_, msg))
        why = ('the word was meant to be a keyword, so the line breaks a rule: Python finds it before any line runs'
               if k == 'syntax' else
               'the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name '
               'has no value')
        t += (f'**{i}.** Meant: `{meant}`.\n\n' + code(numbered(prog_), 'text') + f'\n??? note "Answer {i}"\n\n'
              f'    A **{k} error** on line {line}: `{msg}`. Why: {why}.\n\n')
    ok(kinds == {'syntax': 5, 'run-time': 7}, kinds)
    t += ('Two traps in the list. `Ture` looks like the keyword `True`, but it is not a keyword, so Python takes it as a '
          'name and stops with a `NameError` when the line runs. `brek` on a line of its own is also a name to look up, '
          'not a keyword: the loop starts, and stops at once with a `NameError`.\n\n')
    t += flows(['three', 'three-fixed'], 'the program with three mistakes, after each correction')
    write('more-11-5-three-kinds.md', t)


# ================================================================ book v6: 11.1 (QR 1112)
NAME_THE_KIND = [  # (what it should do, the program, the corrected program); the kind is decided by running both
    ('Print a notice', 'print("Sale starts today)\n', 'print("Sale starts today")\n'),
    ('Print each item', 'for item in ["shirt", "jeans"]\n    print(item)\n', 'for item in ["shirt", "jeans"]:\n    print(item)\n'),
    ('Say when a size is sold out', 'stock = 0\nif stock = 0:\n    print("Sold out")\n', 'stock = 0\nif stock == 0:\n    print("Sold out")\n'),
    ('Read a quantity', 'qty = int(input("Qty: ")\nprint(qty)\n', 'qty = int(input("Qty: "))\nprint(qty)\n'),
    ('Keep the class of a student', 'class = "XI"\nprint(class)\n', 'grade = "XI"\nprint(grade)\n'),
    ('Welcome a shopper', 'Print("Welcome")\n', 'print("Welcome")\n'),
    ('Share ₹1200 of sales among the staff on duty', 'staff = 0\nprint(1200 / staff)\n', 'staff = 3\nprint(1200 / staff)\n'),
    ('Print the third colour', 'colours = ["red", "blue"]\nprint(colours[2])\n', 'colours = ["red", "blue", "green"]\nprint(colours[2])\n'),
    ('Turn a price into a whole number', 'price = int("499.50")\nprint(price)\n', 'price = int(float("499.50"))\nprint(price)\n'),
    ('Look up the stock of size XL', 'stock = {"S": 4, "M": 2}\nprint(stock["XL"])\n', 'stock = {"S": 4, "M": 2, "XL": 1}\nprint(stock["XL"])\n'),   # as published (561bc72)
    ('Print the cost of 3 shirts at ₹1200', 'price = 1200\nqty = 3\nprint("Total:", price + qty)\n', 'price = 1200\nqty = 3\nprint("Total:", price * qty)\n'),
    ('Print 10% of ₹2500', 'print("10% of 2500 is", 2500 * 10)\n', 'print("10% of 2500 is", 2500 * 10 / 100)\n'),
    ('Print the seven days of a sale', 'for day in range(1, 7):\n    print("Day", day)\n', 'for day in range(1, 8):\n    print("Day", day)\n'),
    ('Change 100 °C to Fahrenheit', 'celsius = 100\nprint("Fahrenheit:", celsius * 9 / 5 - 32)\n', 'celsius = 100\nprint("Fahrenheit:", celsius * 9 / 5 + 32)\n'),
    ('Count the items in a cart', 'count = 0\nfor item in ["shirt", "jeans", "cap"]:\n    count = 1\nprint(count)\n',
     'count = 0\nfor item in ["shirt", "jeans", "cap"]:\n    count = count + 1\nprint(count)\n'),
]


def shell_session(lines):
    """What Python's own shell shows for these lines typed one after another: the real shell (python -i) is run, and each
    typed line is put back after the prompt (>>> or ...) that read it, as on the screen."""
    r = subprocess.run([sys.executable, '-i', '-q', '-X', 'utf8'], input=''.join(ln + '\n' for ln in lines),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', timeout=30)
    todo, t = list(lines), ''
    for part in re.split(r'(>>> |\.\.\. )', r.stdout):
        if part in ('>>> ', '... '):
            if todo:
                t += part + todo.pop(0) + '\n'
        else:
            t += part
    ok(not todo, lines)
    return t.rstrip().removesuffix('>>>').rstrip() + '\n'


def page_111():
    t = head('Online for 11.1: errors and debugging', 'section 11.1',
             'When Python checks a line in the shell and in a file; fifteen more lines whose kind you name; one program '
             'tested with four inputs, then debugged; the figure of the book larger.')
    # Explained: Shell or file?
    s1 = shell_session(['print("A")', 'prnt "B"', 'print("C")'])
    ok(s1.count('>>> ') == 3 and 'A\n' in s1 and 'SyntaxError' in s1 and s1.rstrip().endswith('C'), s1)
    f1 = 'print("A")\nprnt "B"\nprint("C")\n'
    k1, o1, m1, l1 = outcome(f1)
    ok(k1 == 'syntax' and o1 == '' and l1 == 2)
    s2 = shell_session(['total = (450 + 1200', '+ 799)', 'print(total)'])
    ok('... + 799)' in s2 and s2.rstrip().endswith('2449'), s2)
    f2 = 'total = (450 + 1200\nprint(total)\n'
    k2, o2, m2, l2 = outcome(f2)
    ok(k2 == 'syntax' and m2 == "SyntaxError: '(' was never closed" and o2 == '')
    s3 = shell_session(['print("Bill")', 'if 1497 > 1000', 'print("Done")'])
    ok("SyntaxError: expected ':'" in s3 and s3.rstrip().endswith('Done'), s3)
    t += ('## Explained: Shell or file?\n\nSection 11.1 says that a syntax error stops a program **before any line runs**, '
          'and its NCERT box says that the shell checks **one statement at a time**. Here are both, run in Python '
          f'{PYV}. In the shell (the `>>>` prompt, which IDLE\'s window imitates) each statement is checked when you press '
          'Enter and run at once:\n\n' + code(s1, 'text') +
          '\n`A` was printed before the bad statement was even typed; the error stopped only `prnt "B"`; `print("C")` still '
          'ran. The same three lines saved in a file and run (F5):\n\n' + code(numbered(f1), 'text') +
          f'\n*What the screen shows:* only the message, `{m1}`, for line {l1}. Nothing is printed, not even `A`: Python '
          'checked the whole file before it ran line 1.\n\n'
          '**A bracket left open.** The shell does not give an error at once: it shows `...` and waits for the rest of the '
          'statement.\n\n' + code(s2, 'text') +
          f'\nIn a file, the next line is read as part of the bracket, and the file stops before it runs: `{m2}`.\n\n'
          '**A colon left out.** In the shell the error comes as soon as you press Enter on the header; the statements '
          'after it still run:\n\n' + code(s3, 'text') +
          '\nIn the exam, answer for a program in a file: a syntax error is found before the program runs, so no line '
          'runs.\n\n')
    # W1 larger
    t += ('**One program, three runs.** The figure of section 11.1 (Figure 11.2), larger: the same bill program run three '
          'times, each time with one mistake.\n\n' + wfig('c11-w1-three-runs-v5-2.png', 'One program, three mistakes: '
          'which lines run, and what the screen shows') + '\n')
    # Practice: Name the kind
    t += ('## Practice: Name the kind\n\nFifteen more lines from the store\'s programs, five of each kind, mixed. For each, '
          'say whether it has a **syntax**, a **run-time** or a **logical** error, and why. Each was run in Python '
          f'{PYV}; a logical error is one that runs without a message and prints something other than the corrected '
          'program.\n\n')
    order = [0, 5, 10, 1, 6, 11, 2, 7, 12, 3, 8, 13, 4, 9, 14]
    count = {'syntax': 0, 'run-time': 0, 'logical': 0}
    for i, j in enumerate(order, 1):
        meant, prog_, fixed = NAME_THE_KIND[j]
        typed = ['3'] if 'input(' in prog_ else []
        k, out_, msg, line = outcome(prog_, typed)
        kf, outf, msgf, _ = outcome(fixed, typed)
        ok(kf == 'none', (fixed, msgf))
        if k == 'none':
            ok(out_ != outf, prog_)
            k = 'logical'
        count[k] += 1
        if k == 'syntax':
            why = f'Python stops before any line runs, with `{msg}` on line {line}.'
        elif k == 'run-time':
            why = f'the program starts, and stops on line {line} with `{msg}`.'
        else:
            why = (f'no message: it prints `{out_.strip().replace(chr(10), " / ")}`, but the answer should be '
                   f'`{outf.strip().replace(chr(10), " / ")}`.')
        t += (f'**{i}.** It should {meant[0].lower() + meant[1:]}.\n\n' + code(numbered(prog_), 'text') + f'\n??? note "Answer {i}"\n\n'
              f'    **{k.capitalize()} error:** {why}\n\n    *Corrected:*\n\n'
              + '\n'.join('    ' + ln for ln in code(fixed).split('\n')) + '\n\n')
    ok(count == {'syntax': 5, 'run-time': 5, 'logical': 5}, count)
    # Explained: Testing and debugging
    bill = 'bill = float(input("Bill: "))\nif bill > 1000:\n    bill = bill - bill * 10 / 100\nprint("To pay:", bill)\n'
    fixed = bill.replace('bill > 1000', 'bill >= 1000')
    tests = [('500', 'To pay: 500.0'), ('2000', 'To pay: 1800.0'), ('1000', 'To pay: 900.0'), ('999', 'To pay: 999.0')]
    rows, rows2, fails = '', '', []
    for typed, want in tests:
        o, e = screen(bill, [typed])
        got = o.strip().split('\n')[-1]
        ok(e == '')
        rows += f'| {typed} | {want} | {got} | {"Yes" if got == want else "**No**"} |\n'
        if got != want:
            fails.append(typed)
        o2, e2 = screen(fixed, [typed])
        got2 = o2.strip().split('\n')[-1]
        ok(got2 == want and e2 == '')
        rows2 += f'| {typed} | {want} | {got2} | Yes |\n'
    ok(fails == ['1000'])
    ok((1000 > 1000) is False and (1000 >= 1000) is True)
    t += ('## Explained: Testing and debugging\n\nThe store gives **10% off on a bill of ₹1000 or more**. A developer wrote '
          'this program:\n\n' + code(numbered(bill), 'text') +
          '\n**Testing** tells you *that* something is wrong. Choose inputs whose answers you can work out by hand: a '
          'typical value below the limit, one above it, the edge (exactly 1000), and the value just below the edge. Work '
          'out each answer first, then run the program.\n\n| Typed | Worked out by hand | The program prints | Right? |\n'
          '|:-:|---|---|:-:|\n' + rows +
          '\nThe tests found a bug: 1000 should get the discount and does not. No message appeared, so it is a logical '
          'error.\n\n**Debugging** finds *where and why*, and mends it. Follow the run for 1000 line by line:\n\n'
          '1. Line 1 gives `bill` the value 1000.0.\n'
          '2. Line 2 asks `1000.0 > 1000`: **False**, because 1000 is not greater than 1000. So line 3 is skipped.\n'
          '3. Line 4 prints 1000.0: no discount.\n\n'
          'The rule says "1000 **or more**", so the test must be `>=`. Change line 2 to `if bill >= 1000:`, then run **all '
          'four tests again**, not only the one that failed (a correction can break another case):\n\n'
          '| Typed | Worked out by hand | The corrected program prints | Right? |\n|:-:|---|---|:-:|\n' + rows2 +
          '\nAll four pass. This is why the edge value is always one of your tests (section 11.7): the mistake was exactly '
          'at the edge.\n\n')
    write('more-11-1-errors-and-debugging.md', t)


def wfig(name, alt):
    """A figure of the book (W1–W4 of book v6), copied from the chapter's images folder and shown larger."""
    shutil.copy(CH / 'images' / name, IMG / name)
    return f'![{alt}](../../assets/images/ch11/{name}){{ width="760" }}\n'


# ================================================================ O7: 11.7 debugging
HALVE = '''price = 1200.0
qty = 3
subtotal = price * qty
discount_percent = 10
discount = subtotal * discount_percent / 100
after_discount = subtotal - discount
gst_percent = 18
gst = after_discount * gst_percent / 100
with_gst = after_discount + gst
delivery = 0
if with_gst < 500:
    delivery = 49
bill = with_gst + delivery
points = int(bill // 100)
wallet = 200
use_wallet = min(wallet, 100)
to_pay = bill - use_wallet
coupon = 50
to_pay = to_pay + coupon
to_pay = round(to_pay, 2)
paid = 4000
change = round(paid - to_pay, 2)
print("Subtotal:", subtotal)
print("After discount:", after_discount)
print("GST:", gst)
print("Bill:", bill)
print("Points:", points)
print("To pay:", to_pay)
print("Change:", change)
'''


def probe(n_lines, name):
    """Run the first n_lines of HALVE and print one variable: the value at that point."""
    src = '\n'.join(HALVE.split('\n')[:n_lines]) + f'\nprint({name!r}, "=", {name})\n'
    out, err = traceback_of(src)
    ok(err == '', err)
    return out.strip()


def page_117():
    t = head('Online for 11.7: debugging a program', 'section 11.7',
             "IDLE's debugger step by step; code tracing compared; halving the search on a 29-line program; the "
             'troubleshooting guide by symptom; choosing test inputs.')
    marks = 't1 = input("Test 1: ")\nt2 = input("Test 2: ")\nt3 = input("Test 3: ")\nprint("Total:", t1 + t2 + t3)\n'
    out, err = screen(marks, ['45', '38', '50'])
    ok(err == '' and out.endswith('Total: 453850\n'))
    t += ("## Explained: IDLE's debugger, step by step\n\nThe program of section 11.4, which joins the test marks instead of adding "
          'them:\n\n' + code(numbered(marks), 'text') + '\n')
    steps = [
        ('c11-col-dbg-1.png', 'Open the debugger', 'In the **shell** window choose **Debug → Debugger**. The shell prints '
         '`[DEBUG ON]` and the **Debug Control** window opens, with the buttons **Go, Step, Over, Out, Quit** and the boxes '
         '**Stack, Source, Locals, Globals**. Tick **Locals** if it is not ticked.'),
        ('c11-col-dbg-2.png', 'Run the program', 'In the **editor** window press **F5**. The program does not run at once: '
         'it pauses **before line 1**, and Debug Control shows the line it will run next.'),
        ('c11-col-dbg-3.png', 'Step through the lines', 'Press **Over** (or **Step**) to run line 1. The line asks for input, '
         'so type `45` in the shell and press Enter. The program pauses again before line 2, and the **Locals** panel now '
         "shows `t1` with the value `'45'`. Press Over twice more, typing 38 and 50."),
        ('c11-col-dbg-4.png', 'Read the Locals panel', "Before line 4, Locals shows `t1 '45'`, `t2 '38'`, `t3 '50'`: the "
         'values are in **quotes**, so they are strings. That is the bug: `+` joins strings. (Locals also lists names that '
         'Python itself makes, such as `__name__`: ignore them.)'),
        ('c11-col-dbg-5.png', 'Pause at one line: a breakpoint', 'To skip straight to a line, **right-click** it in the '
         'editor and choose **Set Breakpoint**: the line turns yellow. Run with F5 and press **Go**: the program runs until '
         'it reaches that line, and pauses there. **Clear Breakpoint** (right-click again) removes it. **Quit** stops the '
         'program at any time.'),
    ]
    for i, (img, title, text) in enumerate(steps, 1):
        t += (f'### Step {i}: {title}\n\n{text}\n\n![{title}: IDLE\'s debugger (a drawing)](../../assets/images/ch11/{img})'
              '{ width="600" }\n\n')
    t += ('**Step or Over?** Both run one line. On a line that **calls a function you wrote** (Class XII), **Step** goes '
          'into the function and **Over** runs the whole call at once. In Class XI programs use **Over**: it never takes '
          "you into Python's own code. **Out** finishes the function you are in.\n\n"
          'Turn the debugger off with **Debug → Debugger** again (the shell prints `[DEBUG OFF]`).\n\n')
    t += ('## Explained: Code tracing, three ways compared\n\nFollowing a program line by line, to see what each line does to the '
          'variables, is called **code tracing**. There are three ways to do it:\n\n'
          '| Way | How | Best for | Its limit |\n|---|---|---|---|\n'
          '| A dry run with a trace table | On paper: one row per step, one column per variable | The exam; short programs; '
          'loops (the row where a value first goes wrong) | Slow for long programs; you may copy your own mistake |\n'
          '| Printing values | `print()` lines at chosen places, with `type()` when the kind of value matters | Any program; '
          'finding the half where a value goes wrong | Extra lines to add and then remove |\n'
          '| A debugger | IDLE: Debug → Debugger, Step/Over, Locals | Watching every variable without changing the code | '
          'Not available on paper in the exam |\n\n')
    # halving the search
    full_out, err = traceback_of(HALVE)
    ok(err == '')
    lines = HALVE.rstrip('\n').split('\n')
    ok(len(lines) == 29)
    p13 = probe(13, 'bill')
    p18 = probe(18, 'to_pay')
    p20 = probe(20, 'to_pay')
    ok(p13 == 'bill = 3823.2' and p18 == 'to_pay = 3723.2' and p20 == 'to_pay = 3773.2', (p13, p18, p20))
    ok(1200 * 3 * 0.9 * 1.18 == 3823.2 or abs(1200 * 3 * 0.9 * 1.18 - 3823.2) < 1e-9)
    t += ('## Program: Halving the search\n\nThis 29-line program works out a bill: 3 phone covers at ₹1200, 10% off, 18% GST, delivery '
          '₹49 below ₹500, ₹100 from the wallet, then a coupon of ₹50 **off**. Its output:\n\n'
          + code(numbered(HALVE), 'text') + '\n' + code(full_out, 'text') +
          '\nWorked out by hand: 3600 less 10% is 3240; with 18% GST, 3823.20; less ₹100 and ₹50, **3673.20**. The program '
          'says 3773.2: wrong by ₹100. The work is done in lines 1–22 (the rest only print). Instead of reading all 22, '
          'look at one value near the middle, then near the middle of the half that is wrong:\n\n'
          f'1. **After line 13**, near the middle of 1–22: `{p13}`. By hand, 3823.20: right. The mistake is in **14–22**.\n'
          f'2. **After line 18**, near the middle of 14–22: `{p18}`. By hand, 3823.20 less ₹100 from the wallet, 3723.20: '
          'right. The mistake is in **19–22**.\n'
          f'3. **After line 20**: `{p20}`. By hand, 3723.20 less the ₹50 coupon, 3673.20: wrong. The mistake is in '
          '**lines 19–20**.\n'
          '4. Line 19 reads `to_pay = to_pay + coupon`, but a coupon is taken **off**: correct it to '
          '`to_pay = to_pay - coupon`.\n\n'
          'Three checks found the line among 22. Each check was made here by running the first lines of the program and '
          'printing the value; in your own program, put a `print()` at the line, run, and remove it afterwards.\n\n')
    fixed = HALVE.replace('to_pay = to_pay + coupon', 'to_pay = to_pay - coupon')
    fo, _ = traceback_of(fixed)
    ok('To pay:' in fo)
    t += '*After the correction the program prints:*\n\n' + code(fo, 'text') + '\n'
    # troubleshooting by symptom
    t += ('## Explained: The troubleshooting guide, by symptom\n\n| What you see | The likely cause | What to do |\n|---|---|---|\n'
          '| Nothing runs; a message with `^` | A syntax error | Go to the line named and the line above it; check colons, '
          'brackets, quotes, spelling, `==` |\n'
          '| `IndentationError` or `TabError` | Spaces wrong at the start of a line | Four spaces for each level; no tabs; '
          'each line back at a level used above |\n'
          '| It runs, then stops with a red message | A run-time error | Read the last line (what), then the line number '
          '(where); print the values used on that line |\n'
          '| `NameError` for a name you are sure you made | A misspelt name, a capital letter, or the name used before it '
          'was given a value | Compare the spellings letter by letter; check the order of the lines |\n'
          '| `TypeError: can only concatenate str …` | A number joined to a string with `+` | `str()` round the number, or '
          'a comma in `print()` |\n'
          '| `ValueError: invalid literal for int()` | Letters, a decimal point or nothing typed where a whole number was '
          'asked | Type a whole number; use `float()` for decimals |\n'
          '| It never stops | A loop whose test never becomes false | Ctrl+C; print the loop variable inside the loop; '
          'check the update |\n'
          '| It prints nothing at all | The `print()` is inside an `if` or a loop that never runs | Check the test; move the '
          '`print()` to the right level |\n'
          '| The same line printed many times | The `print()` is inside the loop | Move it after the loop (to the left) |\n'
          '| Numbers joined, such as `453850` | `input()` not converted | `int()` or `float()` round `input()` |\n'
          '| One number too few or too many | `range()` stop, or `<` for `<=` | Test with the smallest case by hand |\n'
          '| A whole number where a decimal was expected | `//` used for `/` | Use `/` |\n'
          '| A total that is too small | The total set to 0 inside the loop | Set it to 0 once, before the loop |\n'
          '| `Pass` for 32 or `Fail` for 33 | `>` for `>=` at the edge | Test the edge values |\n'
          '| The right answer for one test, wrong for others | A wrong formula that passed by luck | Test with several, '
          'unequal values |\n\n')
    # choosing test inputs
    t += ('## Practice: Choosing test inputs for three more programs\n\n'
          '**A grade program** (A from 75, B from 40, C below 40; marks 0 to 100):\n\n'
          '| Kind | Inputs | Why |\n|---|---|---|\n| Typical | 90, 60, 20 | One for each grade |\n'
          '| At the edges | 75, 74, 40, 39, 0, 100 | `>` for `>=` shows only here |\n| Wrong | -1, 101, `abc` | Should be refused |\n\n'
          '**A leap-year program:**\n\n| Kind | Inputs | Why |\n|---|---|---|\n'
          '| Typical | 2024 (leap), 2023 (not) | The usual cases |\n| The special rule | 1900 (not), 2000 (leap) | Divisible by '
          '100 but not 400; divisible by 400 |\n\n'
          '**The largest of three numbers:**\n\n| Kind | Inputs | Why |\n|---|---|---|\n'
          '| The largest in each place | 9 2 4, 2 9 4, 2 4 9 | Each branch runs once |\n| Equal values | 5 5 5, 9 9 2 | `>` '
          'and `>=` differ here |\n| Negative numbers | -5 -2 -9 | A program that starts at 0 fails |\n\n')
    for y, want in [(2024, True), (2023, False), (1900, False), (2000, True)]:
        ok(((y % 4 == 0 and y % 100 != 0) or y % 400 == 0) == want)
    write('more-11-7-debugging.md', t)


# ================================================================ O8: 11.8 correcting code
# Each question: (what the program should do, typed input, [(line, wrong, right, kind)], the corrected program).
# The given program is made from the corrected one by putting every wrong part back. Each correction's kind is checked by
# running: all the other corrections made, this one left wrong.
RQ = [
    ('Read a number and print its square.', ['7'],
     'n = int(input("Number: "))\nprint("Square:", n * n)\n',
     [(1, 'n = int(input("Number: ")', 'n = int(input("Number: "))', 'syntax'), (2, 'Print(', 'print(', 'run-time')]),
    ('Read two numbers and print the larger.', ['8', '13'],
     'a = int(input("a: "))\nb = int(input("b: "))\nif a > b:\n    print("Larger:", a)\nelse:\n    print("Larger:", b)\n',
     [(3, 'if a > b', 'if a > b:', 'syntax'), (5, 'Else:', 'else:', 'syntax')]),
    ('Print the numbers 1 to 5.', [],
     'for i in range(1, 6):\n    print(i)\n',
     [(1, 'for i in range(1, 6)', 'for i in range(1, 6):', 'syntax'), (2, 'print(j)', 'print(i)', 'run-time')]),
    ('Read the marks and print Pass from 33, else Fail.', ['33'],
     'marks = int(input("Marks: "))\nif marks >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n',
     [(2, 'if marks => 33:', 'if marks >= 33:', 'syntax'), (3, 'print("Pass)', 'print("Pass")', 'syntax')]),
    ('Read a price and print the price with 18% GST.', ['500'],
     'price = float(input("Price: "))\ngst = price * 18 / 100\nprint("With GST:", price + gst)\n',
     [(1, 'price = input("Price: ")', 'price = float(input("Price: "))', 'run-time'),
      (3, 'print("With GST:" price + gst)', 'print("With GST:", price + gst)', 'syntax')]),
    ('Print the sum of the even numbers from 2 to 10.', [],
     'total = 0\nfor i in range(2, 11, 2):\n    total = total + i\nprint("Sum:", total)\n',
     [(2, 'for i in range(2, 10, 2):', 'for i in range(2, 11, 2):', 'logical'), (4, 'print("Sum:", Total)', 'print("Sum:", total)', 'run-time')]),
    ('Read a number and say whether it is positive, negative or zero.', ['-4'],
     'n = int(input("n: "))\nif n > 0:\n    print("Positive")\nelif n < 0:\n    print("Negative")\nelse:\n    print("Zero")\n',
     [(4, 'else if n < 0:', 'elif n < 0:', 'syntax'), (6, 'else', 'else:', 'syntax')]),
    ('Print 10, 8, 6, 4, 2.', [],
     'n = 10\nwhile n > 0:\n    print(n)\n    n = n - 2\n',
     [(2, 'while n > 0', 'while n > 0:', 'syntax'), (4, '    n = n - 2', '    n = n - 2', 'none')]),
    ('Read the length and breadth of a rectangle; print its area.', ['10', '5'],
     'length = float(input("Length: "))\nbreadth = float(input("Breadth: "))\narea = length * breadth\nprint("Area:", area)\n',
     [(3, 'area = 2 * (length + breadth)', 'area = length * breadth', 'logical'), (4, 'print("Area:", Area)', 'print("Area:", area)', 'run-time')]),
    ('Print the multiplication table of 7, from 7 × 1 to 7 × 10.', [],
     'for i in range(1, 11):\n    print(7, "x", i, "=", 7 * i)\n',
     [(1, 'for i in range(1, 10):', 'for i in range(1, 11):', 'logical'), (2, 'print(7, "x", i, "=" 7 * i)', 'print(7, "x", i, "=", 7 * i)', 'syntax')]),
    ('Read three marks and print their average.', ['45', '38', '50'],
     'a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nprint("Average:", (a + b + c) / 3)\n',
     [(3, 'c = input("c: ")', 'c = int(input("c: "))', 'run-time'), (4, 'print("Average:", a + b + c / 3)', 'print("Average:", (a + b + c) / 3)', 'logical')]),
    ('Count the vowels in a word typed by the user.', ['education'],
     'word = input("Word: ")\ncount = 0\nfor ch in word:\n    if ch in "aeiou":\n        count = count + 1\nprint("Vowels:", count)\n',
     [(3, 'for ch in word', 'for ch in word:', 'syntax'), (5, '        count == count + 1', '        count = count + 1', 'logical')]),
    ('Read n and print n! (1 × 2 × … × n).', ['5'],
     'n = int(input("n: "))\nfact = 1\nfor i in range(1, n + 1):\n    fact = fact * i\nprint("Factorial:", fact)\n',
     [(2, 'fact = 0', 'fact = 1', 'logical'), (3, 'for i in range(1, n + 1)', 'for i in range(1, n + 1):', 'syntax')]),
    ('Read a year and say whether it is a leap year.', ['1900'],
     'y = int(input("Year: "))\nif (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:\n    print("Leap year")\nelse:\n    print("Not a leap year")\n',
     [(2, 'if y % 4 == 0:', 'if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:', 'logical'), (4, 'Else:', 'else:', 'syntax')]),
    ('Print the digits of 4721 from the last one.', [],
     'n = 4721\nwhile n > 0:\n    print(n % 10)\n    n = n // 10\n',
     [(3, '    print(n % 10', '    print(n % 10)', 'syntax'), (4, '    n = n / 10', '    n = n // 10', 'logical')]),
    ('Read a word and print it with its length.', ['Python'],
     'word = input("Word: ")\nprint(word, "has", len(word), "letters")\n',
     [(2, 'print(word, "has", len(word) "letters")', 'print(word, "has", len(word), "letters")', 'syntax'),
      (2, 'Print', 'print', 'run-time')]),
    ('Read the price of 4 items and print the total.', ['100', '200', '300', '400'],
     'total = 0\nfor i in range(4):\n    price = float(input("Price: "))\n    total = total + price\nprint("Total:", total)\n',
     [(5, '    print("Total:", total)', 'print("Total:", total)', 'logical'), (3, 'price = float(input("Price: ")', 'price = float(input("Price: "))', 'syntax')]),
    ('Read a number and print whether it is divisible by 7.', ['49'],
     'n = int(input("n: "))\nif n % 7 == 0:\n    print("Divisible by 7")\nelse:\n    print("Not divisible by 7")\n',
     [(2, 'if n % 7 = 0:', 'if n % 7 == 0:', 'syntax'), (2, 'If', 'if', 'syntax')]),
    ('Print the squares of 1 to 5 on one line.', [],
     'for i in range(1, 6):\n    print(i * i, end=" ")\nprint()\n',
     [(2, '    print(i * i, end=" ")', '    print(i * i, end=" ")', 'none'), (1, 'for i in range(1, 6)', 'for i in range(1, 6):', 'syntax'),
      (2, 'print(i ** i,', 'print(i * i,', 'logical')]),
    ('Read the temperature in °C and print it in °F.', ['100'],
     'c = float(input("Celsius: "))\nf = c * 9 / 5 + 32\nprint("Fahrenheit:", f)\n',
     [(2, 'f = c * 9 / (5 + 32)', 'f = c * 9 / 5 + 32', 'logical'), (3, 'print("Fahrenheit:", F)', 'print("Fahrenheit:", f)', 'run-time')]),
    ('Read 5 numbers and print how many are even.', ['4', '7', '10', '3', '8'],
     'count = 0\nfor i in range(5):\n    n = int(input("n: "))\n    if n % 2 == 0:\n        count = count + 1\nprint("Even:", count)\n',
     [(4, '    if n % 2 == 0', '    if n % 2 == 0:', 'syntax'), (1, 'count = 0', 'count = 0', 'none'),
      (6, 'print("Even:", count', 'print("Even:", count)', 'syntax')]),
    ('Read the marks and print the grade: A from 75, B from 40, C below.', ['80'],
     'm = int(input("Marks: "))\nif m >= 75:\n    print("A")\nelif m >= 40:\n    print("B")\nelse:\n    print("C")\n',
     [(4, 'if m >= 40:', 'elif m >= 40:', 'logical'), (6, 'else', 'else:', 'syntax')]),
    ('Print the first 6 terms of 1, 2, 4, 8, …', [],
     'term = 1\nfor i in range(6):\n    print(term)\n    term = term * 2\n',
     [(4, '    term = term + 2', '    term = term * 2', 'logical'), (2, 'for i in range[6]:', 'for i in range(6):', 'run-time')]),
    ('Read a number and print its absolute value without abs().', ['-12'],
     'n = int(input("n: "))\nif n < 0:\n    n = -n\nprint("Absolute value:", n)\n',
     [(3, '    n = *-1', '    n = -n', 'syntax'), (4, 'print("Absolute value:" n)', 'print("Absolute value:", n)', 'syntax')]),
    ('Read a number and print the sum of its digits.', ['4721'],
     'n = int(input("n: "))\ns = 0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10\nprint("Sum of digits:", s)\n',
     [(1, 'n = input("n: ")', 'n = int(input("n: "))', 'run-time'), (3, 'while n > 0', 'while n > 0:', 'syntax')]),
    ('Print each letter of "CBSE" on its own line.', [],
     'word = "CBSE"\nfor letter in word:\n    print(letter)\n',
     [(1, 'word = "CBSE', 'word = "CBSE"', 'syntax'), (3, '    print(Letter)', '    print(letter)', 'run-time')]),
    ('Read the bill amount and give 10% off when it is ₹1000 or more.', ['1000'],
     'bill = float(input("Bill: "))\nif bill >= 1000:\n    bill = bill - bill * 10 / 100\nprint("To pay:", bill)\n',
     [(2, 'if bill > 1000:', 'if bill >= 1000:', 'logical'), (3, '    bill - bill * 10 / 100', '    bill = bill - bill * 10 / 100', 'logical')]),
    ('Read a number n and print the sum 1 + 1/2 + … + 1/n.', ['4'],
     'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + 1 / i\nprint("Sum:", total)\n',
     [(4, '    total = total + 1 // i', '    total = total + 1 / i', 'logical'), (3, 'for i in range(1, n + 1)', 'for i in range(1, n + 1):', 'syntax')]),
    ('Read two numbers and print their quotient, but not when the second is 0.', ['9', '0'],
     'a = float(input("a: "))\nb = float(input("b: "))\nif b != 0:\n    print("Quotient:", a / b)\nelse:\n    print("Cannot divide by 0")\n',
     [(3, 'if b != 0', 'if b != 0:', 'syntax'), (4, '    print("Quotient:", a / b)', '    print("Quotient:", a / b)', 'none'),
      (6, '    print("Cannot divide by 0)', '    print("Cannot divide by 0")', 'syntax')]),
    ('Read 3 numbers and print the largest.', ['-5', '-2', '-9'],
     'big = int(input("n: "))\nfor i in range(2):\n    n = int(input("n: "))\n    if n > big:\n        big = n\nprint("Largest:", big)\n',
     [(1, 'big = 0', 'big = int(input("n: "))', 'logical'), (2, 'for i in range(2)', 'for i in range(2):', 'syntax')]),
]


def undo(fixed, corrections, keep):
    """The corrected program with the corrections whose index is in `keep` undone (put back wrong), in the listed order."""
    lines = fixed.rstrip('\n').split('\n')
    for k, (ln, wrong, right, kind) in enumerate(corrections):
        if kind == 'none' or k not in keep:
            continue
        cur = lines[ln - 1]
        assert cur.count(right) == 1, (cur, right)
        lines[ln - 1] = cur.replace(right, wrong)
    return '\n'.join(lines) + '\n'


def make_given(fixed, corrections):
    return undo(fixed, corrections, set(range(len(corrections))))


def kind_of_one(fixed, corrections, k, typed, want_out):
    """Leave only correction k undone and run: which kind of error does that mistake alone make?"""
    k_, out, msg, _ = outcome(undo(fixed, corrections, {k}), typed)
    if k_ in ('syntax', 'run-time'):
        return k_, msg
    return ('logical' if out != want_out else 'none'), out


def underline(fixed, corrections):
    """The corrected program as HTML, the corrected characters underlined in orange (as in the printed book)."""
    import difflib
    import html
    lines = fixed.rstrip('\n').split('\n')
    spans = {}
    for ln, wrong, right, kind in corrections:
        if kind == 'none':
            continue
        cur = lines[ln - 1]
        start = cur.index(right)
        ops = difflib.SequenceMatcher(None, wrong, right, autojunk=False).get_opcodes()
        if any(op == 'delete' for op, *_ in ops) or sum(op != 'equal' for op, *_ in ops) > 2:
            # something was taken away, or the line was rewritten: underline the whole corrected part
            right_s = right.lstrip()
            spans.setdefault(ln, []).append((start + len(right) - len(right_s), start + len(right)))
            continue
        for op, i1, i2, j1, j2 in ops:
            if op in ('replace', 'insert') and j2 > j1:
                spans.setdefault(ln, []).append((start + j1, start + j2))
    out = []
    for i, line in enumerate(lines, 1):
        marks = sorted(spans.get(i, []))
        h, pos = '', 0
        for x1, x2 in marks:
            if x1 < pos:
                continue
            h += html.escape(line[pos:x1]) + '<u class="c11-fix">' + html.escape(line[x1:x2]) + '</u>'
            pos = x2
        out.append(h + html.escape(line[pos:]))
    return '<pre class="c11-fixed"><code>' + '\n'.join(out) + '</code></pre>\n'


def page_118():
    t = head('Online for 11.8: correcting code in the exam', 'section 11.8',
             'Thirty more "rewrite the code after removing the errors" questions, each answer with the corrections '
             'underlined and the kind of each error; the papers\' "syntax errors" that are not syntax errors; the flowcharts '
             'of the worked examples.')
    t += ('**How these were checked.** Each corrected program was run with the input shown and gives the right answer. '
          'The kind of each error was found by running the program with **only that mistake** left in: if Python refuses '
          'to start, it is a syntax error; if it stops with a message, a run-time error; if it ends with a wrong answer, a '
          'logical error.\n\n')
    t += ('## Explained: The papers\' "syntax errors"\n\nThe question often says "remove the **syntax** errors", but the code usually '
          'hides run-time errors too. These lines come from school papers (rewritten); each was run:\n\n'
          '| Line in the question | What Python 3.12 really does | The correction |\n|---|---|---|\n')
    for line, pre, cure in [
            ('x = input("x: ") ⏎ print(abs(x))', 'x = "5"\nprint(abs(x))', '`x = int(input("x: "))`'),
            ('Num = int(rawinput("Num: "))', 'Num = int(rawinput("Num: "))', '`input`'),
            ('Print("Done")', 'Print("Done")', '`print`'),
            ('30 = num', '30 = num', '`num = 30`'),
            ('IF k % 4 == 0:', 'k = 8\nIF k % 4 == 0:\n    print(k)', '`if`'),
            ('for i in range[0, 11]:', 'for i in range[0, 11]:\n    print(i)', '`range(0, 11)`'),
            ('x = int("Enter x: ")', 'x = int("Enter x: ")', '`x = int(input("Enter x: "))`')]:
        msg = message_of(pre)
        kind = 'Syntax error' if msg.split(':')[0] in SYNTAX_KINDS else 'Run-time error'
        t += f'| {c(line)} | {kind}: {c(msg)} | {cure} |\n'
    t += '\nCorrect every error you find, whatever its kind; that is what the marking scheme rewards.\n\n'
    t += '<style>.c11-fix{text-decoration:underline;text-decoration-color:#C55A11;text-decoration-thickness:2px;color:#C55A11;font-weight:700}</style>\n\n'
    t += ('**Eight questions to ask of every line.** The figure of section 11.8 (Figure 11.7), larger: the checklist for a '
          '"rewrite the code" question.\n\n' + wfig('c11-w3-eight-questions-v5-2.png', 'Eight questions to ask of every '
          'line of a "rewrite the code" question') + '\n')
    t += '## Practice: Thirty more "rewrite the code" questions\n\nTry each before you open its answer.\n\n'
    assert len(RQ) == 30
    for i, (task, typed, fixed, corr) in enumerate(RQ, 1):
        out, err = traceback_of(fixed, typed)
        ok(err == '', (task, err))
        shown, err2 = run_file(fixed, typed)
        ok(err2 == '', (task, err2))
        given = make_given(fixed, corr)
        ok(given != fixed, task)
        kinds = []
        for k, (ln, wrong, right, kind) in enumerate(corr):
            if kind == 'none':
                continue
            got, what = kind_of_one(fixed, corr, k, typed, out)
            ok(got == kind, (task, ln, wrong, got, what, kind))
            kinds.append((ln, wrong.strip(), right.strip(), kind, what))
        kgiven, _, _, _ = outcome(given, typed)
        ok(kgiven != 'none' or traceback_of(given, typed)[0] != out, task)
        inp = f' (typed: {", ".join(typed)})' if typed else ''
        rows = ''.join(f'| {ln} | {c(w)} | {c(r)} | {kd}' + (f': {c(wh)}' if kd != 'logical' else ': a wrong answer, no message')
                       + ' |\n' for ln, w, r, kd, wh in kinds)
        t += (f'### Question {i}\n\nRewrite the following code after removing the errors. Underline each correction. '
              f'*The program should:* {task}\n\n' + code(numbered(given), 'text') +
              f'\n??? note "Answer {i}"\n\n' +
              '\n'.join('    ' + ln for ln in (underline(fixed, corr) + f'\n*Output{inp}:*\n\n' + code(shown, 'text') +
                        '\n| Line | Was | Corrected to | Kind of error |\n|:-:|---|---|---|\n' + rows).split('\n')) + '\n\n')
    t += ('## Flowcharts: the three worked examples, as given and corrected\n\nEach worked example is printed in the book as '
          'given and corrected. The given programs never run (each has a syntax error), so they have no path: each '
          'flowchart is of the corrected program, and its table matches the boxes to the lines.\n\n')
    items = F.items()
    for k in ['we1', 'we2', 'we3']:
        it = items[k]
        t += render(it, f'In the book: {it.where}', PROBLEMS[k], 'The corrected program, as printed in the book.', level='###')
    write('more-11-8-correcting-code.md', t)


# ================================================================ O10: break it on purpose
BREAK = [
    ('The average of three marks',
     'a = int(input("Mark 1: "))\nb = int(input("Mark 2: "))\nc = int(input("Mark 3: "))\naverage = (a + b + c) / 3\n'
     'print("Average:", average)\n', ['45', '38', '50'],
     [('Leave out a bracket', 'average = (a + b + c) / 3', 'average = (a + b + c / 3'),
      ('Write `Print` with a capital', 'print("Average:", average)', 'Print("Average:", average)'),
      ('Leave out `int()`', 'c = int(input("Mark 3: "))', 'c = input("Mark 3: ")'),
      ('Leave out the brackets round the sum', 'average = (a + b + c) / 3', 'average = a + b + c / 3'),
      ('Type 4o for the first mark', None, ['4o', '38', '50'])]),
    ('Pass or fail',
     'marks = int(input("Marks: "))\nif marks >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n', ['33'],
     [('Leave out the colon', 'if marks >= 33:', 'if marks >= 33'),
      ('Use `=` to compare', 'if marks >= 33:', 'if marks = 33:'),
      ('Use `>` for `>=`', 'if marks >= 33:', 'if marks > 33:'),
      ('Remove the indent of `print("Fail")`', '    print("Fail")', 'print("Fail")'),
      ('Write `Else`', 'else:', 'Else:')]),
    ('The sum of 1 to n',
     'n = int(input("n: "))\ntotal = 0\nfor i in range(1, n + 1):\n    total = total + i\nprint("Sum:", total)\n', ['4'],
     [('Stop the range one short', 'range(1, n + 1)', 'range(1, n)'),
      ('Set the total to 0 inside the loop', 'total = 0\nfor i in range(1, n + 1):\n    total = total + i',
       'for i in range(1, n + 1):\n    total = 0\n    total = total + i'),
      ('Indent the `print()` into the loop', 'print("Sum:", total)', '    print("Sum:", total)'),
      ('Misspell `total` once', '    total = total + i', '    total = totl + i'),
      ('Leave out the colon of `for`', 'for i in range(1, n + 1):', 'for i in range(1, n + 1)')]),
    ('The bills until 0',
     'total = 0\ncount = 0\nwhile True:\n    bill = float(input("Bill: "))\n    if bill == 0:\n        break\n'
     '    total = total + bill\n    count = count + 1\nprint("Average bill:", total / count)\n', ['450', '1200', '0'],
     [('Type 0 as the first bill', None, ['0']),
      ('Write `while true:`', 'while True:', 'while true:'),
      ('Forget to count', '    count = count + 1\n', ''),
      ('Leave out `break`', '        break', '        pass')]),
]


def page_break():
    t = head('Practice: break it on purpose', 'Practice, sections 11.1 to 11.6',
             'Four working programs, each broken one way at a time. Predict what happens, then open the answer: every '
             'message was made by running the broken program.')
    t += ('**How to use this page.** For each change: say which kind of error it makes (syntax, run-time, logical, or '
          'none at all), and what you expect Python to show. Then open the answer. The same programs are in the '
          '[notebook](practice-colab-notebook.md), where you can break them yourself.\n\n')
    for title, prog, typed, changes in BREAK:
        out, err = traceback_of(prog, typed)
        ok(err == '', (title, err))
        shown, _ = run_file(prog, typed)
        t += (f'## {title}\n\n*The working program (typed: {", ".join(typed)}):*\n\n' + code(numbered(prog), 'text') + '\n'
              + code(shown, 'text') + '\n')
        for j, (what, old, new) in enumerate(changes, 1):
            if old is None:
                src, ty = prog, new
            else:
                ok(prog.count(old) >= 1, (title, old))
                src, ty = prog.replace(old, new, 1), typed
            kind, o2, msg, line = outcome(src, ty)
            scr, _ = run_file(src, ty)
            the_line = src.split('\n')[line - 1].strip() if line else ''
            if kind == 'none' and o2 == out:
                verdict = 'No error: the program still works.'
            elif kind == 'none':
                verdict = 'A **logical error**: no message, but the screen shows:\n\n' + code(scr, 'text')
            elif kind == 'syntax':
                verdict = f'A **syntax error**: nothing runs. Python points to `{the_line}` and says `{msg}`.'
            else:
                verdict = f'A **run-time error** at the line `{the_line}`: `{msg}`.'
                if scr.strip():
                    verdict += ' The screen up to that moment:\n\n' + code(scr, 'text')
                if msg.startswith('EOFError'):
                    verdict += ('\nWithout `break` the loop never ends. Here the typed values ran out, so `input()` had '
                                'nothing to read; at a keyboard the program would ask for bills for ever (stop it with '
                                'Ctrl+C).\n')
            ok(kind != 'none' or o2 != out, (title, what))
            t += (f'**{j}. {what}.**' + (f' (typed: {", ".join(ty)})' if old is None else '')
                  + '\n\n??? note "What happens"\n\n    ' + verdict.replace('\n', '\n    ') + '\n\n')
    write('practice-break-it-on-purpose.md', t)


# ================================================================ O12: try and except
def page_try():
    t = head('try and except', 'Beyond the syllabus (Class XII)',
             'How a program can be made ready for a run-time error and go on, instead of crashing.')
    t += ('**This page is not in the Class XI syllabus.** Exception handling is taught in Class XII. It is here because '
          'section 11.3 promises a first look, and because it answers the question every student asks after Chapter 11: '
          'can a program stop itself from crashing?\n\n')
    p1 = ('while True:\n    try:\n        marks = int(input("Marks: "))\n        break\n    except ValueError:\n'
          '        print("Please type the marks in digits.")\nprint("Percentage:", marks * 2)\n')
    o1, e1 = screen(p1, ['4o', 'forty', '40'])
    ok(e1 == '' and o1.count('Please type') == 2 and o1.endswith('Percentage: 80\n'))
    t += ('## Ask again until the input is a number\n\n' + code(p1) + '\n*Typed: 4o, forty, 40:*\n\n' + code(o1, 'text') +
          '\n- The lines under `try:` are carried out as usual.\n- If one of them raises a `ValueError`, Python does not '
          'crash: it jumps to the lines under `except ValueError:` and carries on after them.\n- Here the `try` is inside a '
          '`while True:` loop (Chapter 10): a good number reaches `break`, a bad one prints the message and the loop asks '
          'again.\n\n')
    p2 = ('students = int(input("Students: "))\ntotal = float(input("Total marks: "))\ntry:\n    print("Average:", total / students)\n'
          'except ZeroDivisionError:\n    print("No students: no average.")\n')
    o2, e2 = screen(p2, ['0', '0'])
    ok(e2 == '' and o2.endswith('No students: no average.\n'))
    t += ('## The class with no students, caught\n\nThe program of section 11.3 that crashed for 0 students:\n\n' + code(p2) +
          '\n*Typed: 0, 0:*\n\n' + code(o2, 'text') + '\nIn Class XI the simpler cure is an `if`: `if students > 0:` before '
          'dividing. `try` is for errors you cannot check for in advance, such as text that may not be a number.\n\n')
    p3 = ('try:\n    a = int(input("a: "))\n    b = int(input("b: "))\n    result = a / b\nexcept ValueError:\n'
          '    print("Not a whole number")\nexcept ZeroDivisionError:\n    print("b cannot be 0")\nelse:\n'
          '    print("a / b =", result)\nfinally:\n    print("Done")\n')
    rows = []
    for typed in (['9', '3'], ['9', 'x'], ['9', '0']):
        o, e = screen(p3, typed)
        ok(e == '')
        rows.append((typed, o))
    ok(rows[0][1].endswith('a / b = 3.0\nDone\n') and 'Not a whole number' in rows[1][1] and 'b cannot be 0' in rows[2][1])
    t += ('## else and finally\n\n' + code(p3) + '\n| Typed | What it prints |\n|---|---|\n' +
          ''.join(f'| {", ".join(ty)} | ' + ' / '.join(f'`{ln}`' for ln in o.strip().split('\n')[2:]) + ' |\n' for ty, o in rows) +
          '\n- **`except` with a name** catches only that error; a program can have several.\n'
          '- **`else`** runs only when no error happened in the `try` part.\n'
          '- **`finally`** runs in every case, error or not.\n\n')
    # the flow, drawn with algo_lib
    nodes = [Node(1, 'start', 'Start', (1.5, 6.0), next=2),
             Node(2, 'process', 'Run the lines\nunder try', (1.5, 5.2), next=3, size=(1.5, 0.55)),
             Node(3, 'decision', 'An error\nraised?', (1.5, 4.2), yes=4, no=6, size=(1.5, 0.75)),
             Node(4, 'decision', 'An except for\nthis error?', (3.9, 4.2), yes=5, no=8, size=(1.7, 0.75)),
             Node(5, 'process', 'Run that\nexcept block', (3.9, 3.1), next=7, size=(1.5, 0.55)),
             Node(6, 'process', 'Run the\nelse block', (1.5, 3.1), next=7, size=(1.5, 0.55)),
             Node(7, 'process', 'Run the\nfinally block', (1.5, 2.0), next=9, size=(1.5, 0.55)),
             Node(8, 'output', 'Crash: the\ntraceback', (6.2, 4.2), next=10, size=(1.6, 0.6)),
             Node(9, 'stop', 'Go on after the try', (1.5, 1.0), size=(1.9, 0.45)),
             Node(10, 'stop', 'Program stops', (6.2, 3.1), size=(1.6, 0.45))]
    edges = [Edge(1, 2), Edge(2, 3), Edge(3, 4, 'Yes'), Edge(3, 6, 'No'), Edge(4, 5, 'Yes'), Edge(4, 8, 'No'),
             Edge(5, 7, out='bottom', into='right', via=[(3.9, 2.0)]), Edge(6, 7), Edge(7, 9), Edge(8, 10)]
    a = Algo(name='c11-col-try-flow', title='try', nodes=nodes, edges=edges, tests=[])
    try:
        p, _, _ = a.draw(IMG)
        Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
        t += (f'## The flow, as a flowchart\n\n![The flow of try, except, else and finally]'
              f'(../../assets/images/ch11/{p.name}){{ width="420" }}\n\n'
              '*If an error is raised and no `except` names it, the `finally` block still runs before the crash (not drawn, '
              'to keep the chart simple).*\n\n')
    except Exception as ex:  # noqa: BLE001
        print('try flowchart not drawn:', ex)
        raise
    t += ('## Why it is not in Class XI\n\nIn Class XI the aim is to **find and correct** errors: the syllabus names the three '
          'kinds and debugging. Catching an exception hides a crash; used too early it also hides mistakes that should be '
          'corrected (a misspelt name caught by a broad `except` is never seen). Class XII teaches it with files, where '
          'errors from outside the program (a missing file) are common.\n\n')
    write('beyond-try-except.md', t)


# ================================================================ O13: more debugging tools
def page_tools():
    t = head('More debugging tools: VS Code, Colab, assert and pdb', 'Beyond the syllabus',
             'Debuggers outside IDLE, and two tools that are part of Python itself.')
    t += ('**This page is not in the Class XI syllabus.** The exam asks about debugging and, at most, the name of Python\'s '
          'debugger. These tools are for students who write longer programs in other editors.\n\n')
    t += ('## The VS Code debugger\n\nWith the Python extension installed (see [Get started](../../get-started/vs-code.md)):\n\n'
          '1. **Set a breakpoint:** click just left of a line number. A **red dot** appears.\n'
          '2. **Start:** open the **Run and Debug** view (the play button with a small bug, on the left) and choose **Run '
          'and Debug**, or press **F5**; choose **Python Debugger: Current File** if asked.\n'
          '3. The program runs and **pauses at the breakpoint**; that line is marked in yellow.\n'
          '4. The **Variables** panel on the left shows every variable and its value.\n'
          '5. The **toolbar** at the top: **Continue** (F5, run to the next breakpoint), **Step Over** (F10, the next line), '
          '**Step Into** (F11, into a function), **Step Out**, **Restart**, **Stop**.\n'
          '6. Input typed by the program is read in the **terminal** panel at the bottom.\n\n'
          '![The VS Code debugger (a drawing): a breakpoint, the paused line, the Variables panel and the toolbar]'
          '(../../assets/images/ch11/c11-col-vscode-debug.png){ width="640" }\n\n')
    t += ('## Google Colab\n\nColab has no step-by-step debugger with buttons. Two ways help:\n\n'
          '- **`%debug`**: after a cell stops with an error, run `%debug` in a new cell. It opens Python\'s own debugger '
          '(pdb, below) at the line that failed: type `p name` to see a value, `q` to leave.\n'
          '- **`breakpoint()`**: put this line where you want to pause; running the cell opens the same debugger there.\n\n'
          'The simplest tool in Colab is the one of section 11.7: print the values, with `type()`.\n\n')
    p = 'total = 0\nfor m in [45, 38, 50]:\n    total = total + m\nassert total == 133, "the total is wrong"\nprint("Total:", total)\n'
    o, e = traceback_of(p)
    ok(e == '' and o == 'Total: 133\n')
    pbad = p.replace('total = total + m', 'total = m')
    o2, e2 = traceback_of(pbad)
    ok(e2.strip().endswith('AssertionError: the total is wrong'))
    t += ('## assert: a check that stops the program when it fails\n\n`assert condition, "message"` does nothing when the '
          'condition is true, and stops the program with an `AssertionError` when it is false. Programmers put asserts at '
          'places where they **know** what must be true, so that a logical error turns into a message:\n\n' + code(p) +
          '\n' + code(o, 'text') + '\nWith the bug `total = m` (the total is replaced, not added to):\n\n' +
          code(o2 + e2, 'text') + '\nThe logical error is now found at once, at line 4.\n\n')
    prog = 'marks = [45, 38, 50]\ntotal = 0\nfor m in marks:\n    total = total + m\nprint("Total:", total)\n'
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'program.py').write_text(prog, encoding='utf-8')
        cmds = 'n\nn\nn\nn\np total\nn\nn\np m, total\nc\nq\n'
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-m', 'pdb', 'program.py'], cwd=d, input=cmds,
                           capture_output=True, text=True, encoding='utf-8', timeout=30)
    session = r.stdout
    session = re.sub(r'> [^\n]*program\.py\(', '> program.py(', session)
    ok('Total: 133' in session and '(Pdb)' in session, session)
    t += ('## pdb: the debugger that comes with Python\n\nPython has a command-line debugger, **`pdb`** (the Python '
          'debugger). Start a program under it with `python -m pdb program.py`. It pauses before the first line and shows '
          '`(Pdb)`, waiting for a command:\n\n| Command | What it does |\n|---|---|\n'
          '| `n` (next) | Run the next line, then pause |\n| `s` (step) | Like `n`, but go into a function |\n'
          '| `p name` (print) | Show the value of a name |\n| `c` (continue) | Run on to the end or to a breakpoint |\n'
          '| `b 4` (break) | Set a breakpoint at line 4 |\n| `l` (list) | Show the lines around the current one |\n'
          '| `q` (quit) | Stop |\n\n*A real session* (the commands typed were `n` four times, `p total`, `n`, `n`, '
          '`p m, total`, `c`, `q`):\n\n' + code(prog) + '\n' + code(session, 'text') +
          '\nEach `>` line shows the file, the line number in brackets and the line that runs next; `->` shows that line. '
          'When the program ends, pdb starts it again from line 1; `q` leaves. IDLE\'s debugger does the same with '
          'buttons.\n\n')
    write('beyond-more-debugging-tools.md', t)


# ================================================================ O1 index (H4), O20 practise and revise
PAGES = [  # file, title, group, section
    ('revise-chapter-map.md', 'The whole chapter map', 'syllabus', 'the whole chapter'),
    ('more-11-1-errors-and-debugging.md', 'Online for 11.1: shell or file, name the kind, testing and debugging', 'syllabus', '11.1'),
    ('more-11-2-syntax.md', 'Online for 11.2: every syntax error, compile-time errors, IDLE\'s warnings', 'syllabus', '11.2'),
    ('more-11-3-run-time.md', 'Online for 11.3: every run-time error, crash, error and exception', 'syllabus', '11.3'),
    ('more-11-4-logical.md', 'Online for 11.4: twenty-one logical errors and the tests that find them', 'syllabus', '11.4'),
    ('more-11-5-three-kinds.md', 'Online for 11.5: one more program with three kinds, keyword or name?', 'syllabus', '11.5'),
    ('more-11-6-reading-errors.md', 'Online for 11.6: a whole traceback, the eight tracebacks, the earlier mistake', 'syllabus', '11.6'),
    ('more-11-7-debugging.md', "Online for 11.7: IDLE's debugger step by step, halving the search, troubleshooting", 'syllabus', '11.7'),
    ('more-11-8-correcting-code.md', 'Online for 11.8: thirty more "rewrite after removing the errors"', 'syllabus', '11.8'),
    ('see-it-which-kind-of-error.md', 'Which kind of error?', 'syllabus', '11.1–11.5'),
    ('practice-break-it-on-purpose.md', 'Break it on purpose', 'syllabus', '11.1–11.6'),
    ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'syllabus', 'every section, the questions'),
    ('revise-exam-bytes.md', 'Exam Bytes: the 9 exam tips of the chapter', 'syllabus', 'the whole chapter'),
    ('questions/index.md', 'About 250 questions with answers, by type', 'syllabus', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'syllabus', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'syllabus', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 11 cheat sheet (printable A4)', 'syllabus', 'the whole chapter'),
    ('practice-colab-notebook.md', 'Find-the-bug notebook', 'syllabus', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'syllabus', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'syllabus', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'syllabus', 'end of the chapter'),
    ('beyond-try-except.md', 'try and except (Class XII)', 'further', '11.3'),
    ('beyond-more-debugging-tools.md', 'More debugging tools: VS Code, Colab, assert, pdb', 'further', '11.7'),
    ('compare-errors-in-java-and-c.md', 'Errors in Python, Java and C', 'further', '11.2, 11.3'),
]
GROUPS = [('syllabus', 'For the exam', 'In syllabus'), ('sometimes', 'Sometimes asked', 'Sometimes asked'),
          ('further', 'Further study (not in syllabus)', 'Not in syllabus')]
NCERT = [('5.13 Debugging', '11.1'), ('5.13.1 Syntax errors', '11.2'), ('5.13.2 Logical errors', '11.4'),
         ('5.13.3 Runtime error', '11.3'), ('Program 5-11 (runtime errors)', '11.3')]


def exam_bytes():
    """O-G of plan v6-1 (20 Dec 2026): the seven Exam Bytes of book v6, in the order of the book, each fact checked by
    Python. Each byte is found by its first words, not by its position (Chapter 10's page is the model)."""
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(11)
    t = ('# Revise: Exam Bytes of Chapter 11\n\n*Chapter 11 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all seven of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', F.MD, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok(len(blocks) == 7, len(blocks))
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* ?(.*)', b, re.S)
        ok(mt, b[:40])
        where = (f'Section {sec.split()[0]}' if re.match(r'11\.\d ', sec) else
                 'Questions' if sec.startswith('Questions') else 'End of the chapter')
        title, body = mt.group(1).rstrip('.:,'), mt.group(2).strip()
        if body[:1].islower() or body[:1] in '(`,;':        # the bold words begin the sentence: keep them in the text
            body = f'**{mt.group(1)}**' + ('' if body[:1] in ',;' else ' ') + body
        t += f'## {where}: {title}\n\n{body}\n\n'
    B = [b for _, b in blocks]

    def by(start):
        hit = [b for b in B if b.startswith('**' + start)]
        ok(len(hit) == 1, start)
        return hit[0] if hit else ''

    import builtins
    ok(not hasattr(builtins, 'FloatingError') and 'Three: syntax, run-time and logical' in by('How many kinds'))
    k, o, m, line = outcome('print("Bill")\nprint(10 / 0)\n')
    ok(k == 'run-time' and o == 'Bill\n' and 'carried out' in by('"An illegal operation'))
    ok(message_of('int("17.5")').startswith('ValueError') and float('17.5') == 17.5 and int(17.5) == 17
       and 'gives 17.5' in by('`int("17.5")`') and 'gives 17' in by('`int("17.5")`'))
    k, o, m, line = outcome('print("Total:", 450 + 1200 / 2)\n')
    ok(k == 'none' and o == 'Total: 1050.0\n' and 'During testing' in by('When are logical errors'))
    k, o, m, line = outcome('print(10 / 0)\nprint(totl)\nif 5 > 2\n    print("yes")\n')
    ok(k == 'syntax' and o == '' and line == 3 and 'no line runs' in by('A syntax error hides'))
    ok('underline only what you changed' in by('In a "rewrite" answer'))
    r = subprocess.run([sys.executable, '-I', '-c', 'import pdb; print(pdb.__name__)'], capture_output=True, text=True)
    ok(r.stdout == 'pdb\n' and 'python -m pdb program.py' in by("Python's own debugger"))
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43 (O-I of plan v6-1, 20 Dec 2026): every "Online for 11.x" paragraph of book v6 gives the real number of
    items, and each item it names is a labelled heading of its page, in the printed order; the page has no other labelled
    heading. The counts the paragraphs give are checked too."""
    pages = {'11.1': 'more-11-1-errors-and-debugging.md', '11.2': 'more-11-2-syntax.md', '11.3': 'more-11-3-run-time.md',
             '11.4': 'more-11-4-logical.md', '11.5': 'more-11-5-three-kinds.md', '11.6': 'more-11-6-reading-errors.md',
             '11.7': 'more-11-7-debugging.md', '11.8': 'more-11-8-correcting-code.md'}
    words = {'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6}
    lab = r'(Explained|Practice|Program|Compare|Beyond|See it|Flowcharts)'
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* (\w+) items?\. (.*)', F.MD)
        ok(m, sec)
        para = m.group(2)
        heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*?)(?: \{#[^}]*\})?$', (D / f).read_text(encoding='utf-8'))]
        labelled = [h for h in heads if re.match(lab + ':', h)]
        named = re.findall(r'\*(' + lab + r':[^*]*)\*', para)
        want = []
        for full, kind in named:
            item = full.rstrip(':. ').replace('`', '')
            if item == 'Flowcharts':
                want += [h for h in labelled if h.startswith('Flowcharts:')][:1]
            else:
                hit = [h for h in labelled if h.lower().rstrip('?').startswith(item.lower().rstrip('?'))]
                ok(hit, f'{sec}: "{item}" is not a heading of {f}')
                want += hit[:1]
        ok(want == labelled, (sec, want, labelled))
        ok(len(labelled) == words.get(m.group(1), 0), (sec, m.group(1), len(labelled)))

    def part(f, h):
        return (D / f).read_text(encoding='utf-8').split('## ' + h, 1)[1].split('\n## ', 1)[0]
    ok(len(re.findall(r'(?m)^\*\*\d+\.\*\* It should', part(pages['11.1'], 'Practice: Name the kind'))) == 15)
    ok(part(pages['11.1'], 'Explained: Testing and debugging').count('| 1000 |') == 2)
    ok(len(re.findall(r'(?m)^\| `', part(pages['11.2'], 'Practice: 34 syntax errors'))) == 34)
    ok(len(re.findall(r'(?m)^### ', part(pages['11.4'], 'Practice: Twenty-one logical errors'))) == 21)
    ok(len(re.findall(r'(?m)^\*\*\d+\.\*\* Meant', part(pages['11.5'], 'Practice: Keyword or name?'))) == 12)
    ok(len(re.findall(r'(?m)^\*\*`\w+Error`\*\*$', part(pages['11.6'], 'Practice: The tracebacks of the eight'))) == 8)
    ok(len(re.findall(r'(?m)^The message names line', part(pages['11.6'], 'Practice: Three more programs'))) == 3)
    ok(len(re.findall(r'c11-col-dbg-\d', part(pages['11.7'], "Explained: IDLE's debugger"))) >= 5)
    ok(len(re.findall(r'(?m)^### Question \d+$', part(pages['11.8'], 'Practice: Thirty more'))) == 30)
    ok(part(pages['11.4'], 'Flowcharts:').count('*The trace table for') == 4)
    print('promises: 8 paragraphs match their pages')


def index():
    t = ('# Chapter 11: Errors and Debugging\n\nThe online pages of Chapter 11 of *Computer Science with Python, CBSE Class '
         'XI*, in three groups. The tag says whether a page is for the exam.\n\n')
    for g, title, tag in GROUPS:
        rows = [(f, ti, s) for f, ti, gg, s in PAGES if gg == g]
        t += f'## <span class="syl-head syl-head--{g}"></span>{title}\n\n'
        if not rows:
            t += ('*None in this chapter: the papers ask nothing about errors that the printed chapter leaves out.*\n\n')
            continue
        t += '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, ti, s in rows:
            t += f'| [{ti}]({f}) | <span class="syl-tag syl-tag--{g}">{tag}</span> | {s} |\n'
        t += '\n'
    t += ("## For teachers: this chapter in NCERT's order\n\nNCERT teaches errors in section 5.13, at the end of its chapter "
          '5, "Getting Started with Python". This book gives them a chapter of their own, after Loops, so that the errors '
          'of every construct (`if`, loops, conversions) can be shown.\n\n| NCERT Class XI | This book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT) +
          '\nNCERT\'s average example `10 + 12/2` prints `16.0` in Python 3 (a float), not 16.\n')
    ok(10 + 12 / 2 == 16.0)
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 11', 'the end of the chapter',
             'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'About 250 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, identify the kind, find the error, predict the output, correct the code'),
                ('see-it-which-kind-of-error.md', 'Which kind of error?', 'See a program, choose the kind of its error, see what Python really did'),
                ('practice-break-it-on-purpose.md', 'Break it on purpose', 'Working programs broken one way at a time'),
                ('more-11-8-correcting-code.md', 'Thirty more "rewrite after removing the errors"', 'The exam\'s favourite question, with answers underlined'),
                ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Every program of the chapter: flowchart, program matched to the boxes, answer'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 9 exam tips printed in the chapter, in one place'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
                ('practice-colab-notebook.md', 'Find-the-bug notebook', 'Correct the bug, run the self-check'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


if __name__ == '__main__':
    page_112()
    page_113()
    page_114()
    page_111()
    page_115()
    page_116()
    page_117()
    page_118()
    page_break()
    page_try()
    page_tools()
    index()
    exam_bytes()
    promises()
    print(f'{checks[0]} checks (Python {PYV})')
