"""Chapter 9 online pages (2 Dec 2026; online plan ch09-online-plan-v7-1.md, O1-O18, approved "O-A to O-G approved,
build the online pages / all approved").
  index.md                                  O1  every page of the chapter (QR 0901); for teachers: NCERT's order
  more-9-2-blocks.md                        O3  indentation errors run; why indentation; Tab key; which lines print; pass (0903)
  more-9-1-flow.md                          v9  simple and compound statements; kinds of flow; Compare (0912)
  more-9-3-if.md                            v9  five one-way decisions; abs() (0913)
  more-9-4-if-else.md                       v9  two ifs vs if-else; five two-way decisions; larger of two (0904)
  more-9-5-elif.md                          O5  boundaries; shared boundaries fixed; grade with range check; traffic signal (0905)
  more-9-6-nested.md                        O6  age staircase flattened; sort three with nested ifs; whose else (0906)
  more-9-7-conditions.md                    O7  truth-value table and traps; named conditions; never true; De Morgan; habits (0907)
  more-9-8-programs.md                      O8  more programs with flowcharts; the quadratic with complex roots (0908)
  beyond-match-and-conditional-expression.md O11 a if c else b; match against an if-elif chain
  practise-and-revise.md                    O18 the end-of-chapter page (0911)
Every output and error is made by running Python here (a fresh interpreter for each program); every flowchart is
algo_lib's, run on every branch and compared with its program (tools/ch09_flow.py).
Run from the repository root:  python tools/ch09_pages.py"""
import ast
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch07_compare as CMP  # noqa: E402
import ch09_astflow as A  # noqa: E402
import ch09_flow as F  # noqa: E402
from ch09_common import (D, PYV, checks, code, error_of, head, links, ok, program, run_script, screen,  # noqa: E402
                         shell, write)


def flow(key, caption):
    it = F.build()[key]
    ok(F.verify(it) > 0)
    _, p = F.draw(it, path=True)
    return (f'![{caption}](../../assets/images/ch09/{p.name}){{ width="420" }}\n\n'
            f'*{caption} The orange path is the input {", ".join(it.path)}; boxes are numbered as in the book.*\n\n')


def runs(src, inputs):
    """'input → what it prints' for several inputs (prompts removed)."""
    import re
    bare = re.sub(r'input\("[^"]*"\)', 'input()', src)
    out = []
    for typed in inputs:
        o, e = run_script(bare, ''.join(t + '\n' for t in typed))
        ok(e == '', (src, typed, e))
        lines = [ln for ln in o.split('\n') if ln]
        out.append(f'{", ".join(typed)} → ' + (' / '.join(f'`{ln}`' for ln in lines) if lines else 'nothing printed'))
    return '; '.join(out)


# ================================================================ O3: 9.2
def page_92():
    t = head('Online for 9.2: blocks and indentation', 'section 9.2',
             'Every indentation error run, why Python uses indentation, the Tab key, which lines print, and pass.')
    t += ('## Explained: Every indentation error, run\n\nThe book lists the four indentation errors in a table (numbers 1–4 below); '
          'numbers 5–7 are the three header-line errors that papers ask most often. Here each one is run, so you see '
          'the exact message Python gives (Python ' + PYV + '). In every case **nothing runs**: Python checks the '
          'whole program before the first line.\n\n')
    cases = [
        ('A header with nothing indented under it', 'bill = 1200\nif bill > 999:\nprint("Free delivery")\n',
         'Indent line 3 by four spaces; if the block has nothing to do yet, write `pass`.'),
        ('A line indented with no header above it', 'bill = 1200\n    print(bill)\n', 'Move line 2 back to the left edge.'),
        ('A line going back to a level that was never used',
         'bill = 1200\nif bill > 999:\n        print("Free")\n    print("delivery")\n',
         'Line 4 is four spaces in, but the block of line 2 is eight spaces in: line the block up, all at four spaces.'),
        ('Tabs in some lines and spaces in others', 'bill = 1200\nif bill > 999:\n\tprint("Free")\n        print("delivery")\n',
         'Use four spaces everywhere. (Line 3 starts with a tab, line 4 with eight spaces.)'),
        ('A missing colon', 'bill = 1200\nif bill > 999\n    print("Free delivery")\n', 'Put the colon at the end of the header.'),
        ('An `else` with a condition', 'n = 7\nif n % 2 == 0:\n    print("even")\nelse n % 2 == 1:\n    print("odd")\n',
         '`else` takes no condition: write `else:`.'),
        ('An `elif` after the `else`', 'n = 7\nif n > 0:\n    print("positive")\nelse:\n    print("not positive")\nelif n == 0:\n    print("zero")\n',
         '`else` comes last: move the `elif` above it.'),
    ]
    t += '| What was written | What Python says | The cure |\n|---|---|---|\n'
    progs = ''
    for i, (what, src, cure) in enumerate(cases, 1):
        e = error_of(src)
        ok(e.startswith(('IndentationError', 'TabError', 'SyntaxError')), e)
        t += f'| {i}. {what} | `{e}` | {cure} |\n'
        progs += f'**{i}. {what}.**\n\n' + code(src.replace('\t', '→   ')) + '\n'
    t += ('\nThe programs, with **→** standing for the tab in number 4 (a tab cannot be seen):\n\n' + progs)
    t += ('## Explained: Why indentation, and not brackets?\n\nIn C, C++, Java and JavaScript a block is marked by curly brackets '
          '`{ }`, and the spaces are only for people: the compiler ignores them. So a program can **look** as if a line '
          'is inside a block when it is not, and readers are misled. Python\'s designer chose to make the spaces '
          'themselves the rule: what you see is what runs. Two results follow. Every Python program is laid out the '
          'same way, so it is easy to read; and a wrong indentation is an error, found before the program starts, '
          'instead of a silent bug.\n\n')
    t += ('## Explained: Editors and the Tab key\n\nIDLE, VS Code, Thonny and Colab all put **four spaces** in when you press Tab, and '
          'they indent the next line by themselves after a line ending in a colon. Press Backspace once to go back one '
          'level. The danger is text copied from a website, a PDF or a chat: it may bring tab characters or "non-breaking '
          'spaces" with it. If a copied program stops with `TabError` or `invalid non-printable character`, delete the '
          'spaces at the start of each line and type them again.\n\n')
    src = ('x = 5\nprint("A")              # block 0: always\nif x > 0:\n    print("B")          # block 1: when x > 0\n'
           '    if x > 10:\n        print("C")      # block 2: when x > 0 and x > 10\n    print("D")          # block 1 again\n'
           'print("E")              # block 0 again\n')
    t += ('## Practice: Which lines print?\n\nLabel every line with its **block level**: 0 for the left edge, 1 for four spaces, 2 for '
          'eight. A line of level 1 runs only when its header said true; a line of level 2 needs both headers. Predict '
          'the output first.\n\n' + code(src))
    out, err = run_script(src)
    ok(err == '' and out.split() == ['A', 'B', 'D', 'E'])
    t += f'\n*Output:*\n\n' + code(out, 'text')
    t += ('\n"C" is missing: line 6 is at level 2, so it needs `x > 0` **and** `x > 10`, and 5 is not above 10. "D" is '
          'printed: line 7 is back at level 1, so it belongs to the first `if` only. With `x = 50` all five letters are '
          f'printed; with `x = -5` only {run_script(src.replace("x = 5", "x = -5"))[0].split()}.\n\n')
    ok(run_script(src.replace('x = 5', 'x = 50'))[0].split() == list('ABCDE'))
    ok(run_script(src.replace('x = 5', 'x = -5'))[0].split() == ['A', 'E'])
    t = t.replace("['A', 'E']", '"A" and "E"')
    src2 = src.replace('    print("D")          # block 1 again', '        print("D")      # block 2 now')
    ok(src2 != src and src2.replace(' ', '').replace('again', '').replace('now', '').replace('#block1', '#block2') == src.replace(' ', '').replace('again', '').replace('now', '').replace('#block1', '#block2'))
    out2, err2 = run_script(src2)
    ok(err2 == '' and out2.split() == ['A', 'B', 'E'])
    t += ('**The same program with line 7 moved four spaces to the right.** Only the spaces before line 7 changed (and '
          'its comment). Predict the output first.\n\n' + code(src2) + '\n*Output:*\n\n' + code(out2, 'text')
          + '\nNow "D" is missing too: line 7 is at level 2, inside `if x > 10:`, so it runs only when x is above 10. With '
          f'`x = 50` it prints {" ".join(run_script(src2.replace("x = 5", "x = 50"))[0].split())}. The spaces alone decided '
          'which lines run.\n\n')
    ok(run_script(src2.replace('x = 5', 'x = 50'))[0].split() == list('ABCDE'))
    t += ('## Practice: `pass` with a note\n\nWhile you write a program, you often know a branch is needed before you know what it '
          'does. Write `pass` with a comment that says so; the program runs, and the comment reminds you. Many '
          'programmers start such a comment with `TODO` ("to do"), and editors can list every `TODO` in a program.\n\n')
    b, o = program('bill = float(input("Bill: "))\nif bill > 5000:\n    pass  # TODO: a gift voucher for big bills\n'
                   'else:\n    print("No gift")\nprint("Thank you")\n', ['6000'])
    ok(o.strip().endswith('Thank you') and 'No gift' not in o)
    t += b
    t += ('\nFor 6000 the `if` block runs: `pass` does nothing, and the program goes on to the last line.\n')
    write('more-9-2-blocks.md', t)


# ================================================================ book v9 (19 Dec 2026): helpers
CHD = F.CH                                          # the chapter folder (its images/ has the book's figures)


def book_picture(name, alt, width):
    """A figure of the book, shown larger on its section page (a line drawing, at about 1.5 times its print size)."""
    src = CHD / 'images' / name
    ok(src.exists(), name)
    F.IMG.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, F.IMG / name)
    return (f'*The book\'s picture for this section, larger:*\n\n'
            f'![{alt}](../../assets/images/ch09/{name}){{ width="{width}" }}\n\n')


def fold(title, lines):
    return f'??? note "{title}"\n\n' + ''.join(f'    {ln}\n' for ln in lines) + '\n'


def both_ways(src, take, skip, what):
    """A small decision program run twice: one input that takes the block, one that does not (each run here)."""
    b, o1 = program(src, take)
    o2, e2 = screen(src, skip)
    ok(e2 == '', e2)
    return b + (f'\n*Typed {", ".join(skip)} instead:*\n\n' + code(o2, 'text') + f'\n{what}\n\n'), o1, o2


# ================================================================ v9 O-A: 9.1 (QR 0912)
SIMPLE = ['total = price * 2', 'print("Thank you")', 'count += 1', 'name = input("Name: ")', 'pass']
COMPOUND = [('if bill > 999:\n    delivery = 0', 'if bill > 999:'),
            ('if n % 2 == 0:\n    print("even")\nelse:\n    print("odd")', 'if n % 2 == 0:'),
            ('if per >= 90:\n    print("A")\nelif per >= 75:\n    print("B")', 'if per >= 90:'),
            ('while n > 0:\n    n = n - 1', 'while n > 0:'),
            ('for i in range(3):\n    print(i)', 'for i in range(3):')]
SORT = [('price = 450\nqty = 3\nprint(price * qty)', 'Sequence'),
        ('age = int(input("Age: "))\nif age >= 18:\n    print("Adult")', 'Selection'),
        ('for i in range(5):\n    print(i)', 'Repetition'),
        ('a = 5\nb = 7\na, b = b, a\nprint(a, b)', 'Sequence'),
        ('n = int(input("n: "))\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")', 'Selection'),
        ('n = 10\nwhile n > 0:\n    n = n - 3\nprint(n)', 'Repetition'),
        ('c = float(input("Celsius: "))\nprint(c * 9 / 5 + 32)', 'Sequence'),
        ('bill = 1500\nif bill > 999:\n    print("Free delivery")\nprint("Bill:", bill)', 'Selection'),
        ('total = 0\nfor price in [450, 1200, 799]:\n    total = total + price\nprint(total)', 'Repetition'),
        ('name = input("Name: ")\nprint("Hello,", name)', 'Sequence')]


def kind_of_flow(src):
    """Decided by Python's own parse: a loop anywhere is repetition, else an if is selection, else sequence."""
    nodes = list(ast.walk(ast.parse(src)))
    if any(isinstance(x, (ast.For, ast.While)) for x in nodes):
        return 'Repetition'
    if any(isinstance(x, ast.If) for x in nodes):
        return 'Selection'
    return 'Sequence'


def page_91():
    t = head('Online for 9.1: flow of control', 'section 9.1',
             'Simple and compound statements, ten programs to sort into the three kinds of flow, and blocks in other languages.')
    t += book_picture('c09-w1-three-flows-v8-2.png', 'The three kinds of flow of control: sequential, conditional and iterative', 900)
    t += ('## Explained: Simple and compound statements\n\nA **simple statement** is complete on one line: it does one thing '
          'and the program goes on to the next line. A **compound statement** contains other statements: its first line, '
          'the **header**, starts with a keyword and ends with a colon, and the statements of its block are indented under '
          'it. Python decides which is which; the table below was made by asking Python\'s own parser (`ast`) about each '
          'line.\n\n**Five simple statements:**\n\n| Statement | What it does |\n|---|---|\n')
    does = {ast.Assign: 'gives a value to a name', ast.AugAssign: 'changes the value of a name',
            ast.Expr: 'calls a function (here `print()`)', ast.Pass: 'does nothing (a place-holder)'}
    for s_ in SIMPLE:
        tree = ast.parse(s_)
        ok(len(tree.body) == 1 and not hasattr(tree.body[0], 'body'), s_)
        st = tree.body[0]
        what = does[type(st)]
        if isinstance(st, ast.Assign) and isinstance(st.value, ast.Call) and getattr(st.value.func, 'id', '') == 'input':
            what = 'reads what is typed and gives it to a name'
        t += f'| `{s_}` | {what} |\n'
    t += '\n**Five compound statements** (the header line in bold):\n\n'
    for src, header in COMPOUND:
        tree = ast.parse(src)
        st = tree.body[0]
        ok(len(tree.body) == 1 and hasattr(st, 'body') and src.split('\n')[0] == header and header.endswith(':'), src)
        word = type(st).__name__.lower()
        t += f'**Header `{header}`**: a compound `{word}` statement, its block indented under it.\n\n' + code(src) + '\n'
    t += ('Every header ends with a colon, and the block under it is indented: that is how Python knows where a compound '
          'statement ends (section 9.2). `else:` and `elif …:` are headers too, but they are parts of the `if` statement '
          'above them, not statements of their own.\n\n')
    t += ('## Practice: Sequence, selection or repetition?\n\nFor each program, say which kind of flow it shows (Table 9.1 of '
          'the book). A program with a loop is repetition, even if it also has an `if`; but none of these ten mixes '
          'them. The answers were decided by Python\'s parser, not by hand.\n\n')
    for i, (src, want) in enumerate(SORT, 1):
        ok(kind_of_flow(src) == want, (src, want))
        t += f'**{i}.**\n\n' + code(src) + '\n'
    ans = ['| Program | Kind of flow | Why |', '|:-:|---|---|']
    why = {'Sequence': 'every line runs once, top to bottom', 'Selection': 'an `if` decides which lines run',
           'Repetition': 'a loop runs its block again and again (Chapter 10)'}
    for i, (src, want) in enumerate(SORT, 1):
        ans.append(f'| {i} | {want} | {why[want]} |')
    ok([w for _, w in SORT].count('Sequence') == 4 and [w for _, w in SORT].count('Selection') == 3)
    t += fold('Answers', ans)
    t += ('## Compare: Blocks in other languages\n\nThe same `if` in Python and in three other languages. C, Java and '
          'JavaScript put the condition in round brackets `( )` and the block in curly brackets `{ }`; their spaces are only '
          'for people, and a semicolon ends each statement. Python needs the colon and the indentation, and nothing else.\n\n')
    py_src = 'bill = 1250\ndelivery = 49\nif bill > 999:\n    delivery = 0\nprint(bill + delivery)'
    j_src = 'int bill = 1250;\nint delivery = 49;\nif (bill > 999) {\n    delivery = 0;\n}\nSystem.out.println(bill + delivery);'
    js_src = 'let bill = 1250;\nlet delivery = 49;\nif (bill > 999) {\n    delivery = 0;\n}\nconsole.log(bill + delivery);'
    c_src = ('#include <stdio.h>\n\nint main(void) {\n    int bill = 1250;\n    int delivery = 49;\n    if (bill > 999) {\n'
             '        delivery = 0;\n    }\n    printf("%d\\n", bill + delivery);\n    return 0;\n}')
    po, jo, so = CMP.py(py_src), CMP.java(j_src), CMP.js(js_src)
    ok((po, jo, so) == ('1250', '1250', '1250'), (po, jo, so))
    t += CMP.three(py_src, j_src, js_src, po, jo, so)
    t += ('**C** writes the `if` exactly as Java does; only the lines around it differ (a C program starts in `main`, and '
          'prints with `printf`). The C program below is shown, not run: the computer that made this page has no C '
          'compiler. Its `if` lines are the Java lines, word for word.\n\n' + code(c_src, 'c') + '\n')
    ok(all(ln in c_src for ln in ['if (bill > 999) {', 'delivery = 0;']))
    t += ('More differences (`elif` and `else if`, the dangling `else`, `switch`) are on the '
          '[Compare page](compare-decisions-in-c-java-javascript.md).\n')
    write('more-9-1-flow.md', t)


# ================================================================ v9 O-A: 9.3 (QR 0913)
ONE_WAY = [
    ('A free gift for a big bill', 'bill = float(input("Bill: "))\nif bill > 2000:\n    print("A free tote bag is added to your order")\nprint("Bill:", bill)\n',
     ['2500'], ['1800'], 'For 1800 the condition is false: line 3 is skipped, and line 4 runs as always.'),
    ('A low-stock warning', 'qty = int(input("Pieces left: "))\nif qty < 5:\n    print("Only", qty, "left: order more")\nprint("Stock checked")\n',
     ['3'], ['12'], 'With 12 pieces nothing is wrong, so nothing extra is printed.'),
    ('A late fee', 'days_late = int(input("Days late: "))\nfee = 0\nif days_late > 0:\n    fee = days_late * 10\nprint("Late fee:", fee)\n',
     ['4'], ['0'], 'The fee starts at 0; the block changes it only when the return is late. The print comes once, after the decision.'),
    ('Too many wrong passwords', 'tries = int(input("Wrong tries: "))\nif tries >= 3:\n    print("Account locked for 30 minutes")\nprint("Tries so far:", tries)\n',
     ['3'], ['1'], 'Exactly 3 is a "lock" (`>=`); 1 wrong try is skipped.'),
    ('A coupon code', 'price = float(input("Price: "))\ncode = input("Coupon: ")\nif code == "NEW50":\n    price = price - 50\nprint("To pay:", price)\n',
     ['799', 'NEW50'], ['799', 'new50'], 'Strings are compared exactly: `"new50"` is not `"NEW50"`, so the block is skipped.'),
]


def page_93():
    t = head('Online for 9.3: the one-way if', 'section 9.3',
             'Five one-way decisions, each run both ways, and the absolute value with abs().')
    t += ('## Practice: Five one-way decisions\n\nEach program has an `if` with **no** `else`: the block runs when the condition '
          'is true, and nothing extra happens when it is false. Each one is run twice: first with an input that takes the '
          'block, then with one that skips it. Predict both outputs first.\n\n')
    for i, (title, src, take, skip, why) in enumerate(ONE_WAY, 1):
        tree = ast.parse(src)
        ifs = [x for x in ast.walk(tree) if isinstance(x, ast.If)]
        ok(len(ifs) == 1 and not ifs[0].orelse, title)               # one if, no else
        b, o1, o2 = both_ways(src, take, skip, why)
        ok(len([ln for ln in o1.split('\n') if ln]) > len([ln for ln in o2.split('\n') if ln]) or i == 3 or i == 5, title)
        t += f'**{i}. {title}.**\n\n' + b
    t += ('In every program the last line is at the left edge, outside the block, so it runs for every input. Choose a '
          'one-way `if` when the "false" case needs nothing done.\n\n')
    t += ('## Explained: The absolute value with `abs()`\n\nThe book\'s absolute.py makes a negative number positive with one '
          '`if`: `if n < 0: n = -n`. Python also has a built-in function for it, `abs()`, which gives the size of a number '
          'without its sign.\n\n')
    absolute = F.block('n = int(input("Enter a number: "))')
    t += '**absolute.py** (the book):\n\n' + code(absolute)
    for v in ['-7', '0', '7']:
        o, e = screen(absolute, [v])
        ok(e == '' and o.strip().endswith(str(abs(int(v)))), (v, o))
    t += f'\n*Runs:* {runs(absolute, [["-7"], ["0"], ["7"]])}.\n\n**With `abs()`:**\n\n'
    t += shell(['abs(-7)', 'abs(0)', 'abs(7)', 'abs(-2.5)'])
    ok(abs(-7) == 7 and abs(0) == 0 and abs(-2.5) == 2.5)
    t += ('\nBoth give 7, 0 and 7. **Why does the exam still ask for the program?** Because the question is about the '
          'decision, not the answer: "write a program to find the absolute value" tests whether you can write a one-way '
          '`if`. In the exam, write the `if` unless the question says you may use a built-in function; in your own '
          'programs, `abs()` is shorter and clearer.\n')
    write('more-9-3-if.md', t)


# ================================================================ v9 O-A: 9.4 (QR 0904)
TWO_WAY = [
    ('Can the order still be returned?', 'days = int(input("Days since delivery: "))\nif days <= 7:\n    print("You can return it")\nelse:\n    print("The return window has closed")\n',
     ['5'], ['9'], 'Exactly 7 days is still allowed: `<=`.'),
    ('A driving licence', 'age = int(input("Age: "))\nlearner = input("Learner\'s licence for 30 days? (y/n): ")\nif age >= 18 and learner == "y":\n'
     '    print("You may apply for a driving licence")\nelse:\n    print("Not yet")\n',
     ['19', 'y'], ['17', 'y'], 'Two conditions joined by `and`, so still one `if`–`else`: both must be true for the `if` block.'),
    ('Attendance for the exam', 'attended = int(input("Classes attended: "))\nheld = int(input("Classes held: "))\npercent = attended * 100 / held\n'
     'if percent >= 75:\n    print("May sit the exam:", percent, "%")\nelse:\n    print("Short of attendance:", percent, "%")\n',
     ['150', '180'], ['100', '160'], 'The percentage is a `float`, so it may print many digits (Chapter 12 shows how to round it for printing).'),
    ('Cash on delivery', 'bill = float(input("Bill: "))\nif bill <= 5000:\n    print("Cash on delivery is available")\nelse:\n    print("Please pay online for orders above 5000")\n',
     ['1299'], ['7500'], 'One condition, two messages: exactly one of them is printed.'),
    ('Battery saver', 'battery = int(input("Battery %: "))\nif battery < 20:\n    mode = "saver"\nelse:\n    mode = "normal"\nprint("Phone mode:", mode)\n',
     ['15'], ['64'], 'The decision chooses a value; the print comes once, after it (habit 4 of section 9.8).'),
]


def page_94():
    t = head('Online for 9.4: if–else', 'section 9.4',
             'Why one if–else is better than two ifs, five two-way decisions run both ways, and the larger of two numbers with its algorithm.')
    t += ('## Explained: Why not two `if`s instead of `if`–`else`?\n\nBoth programs below print the same for every number. But the '
          'right one asks one question, and its `else` cannot be missed or contradicted. The left one asks two, and if '
          'one condition is edited later (say `>` to `>=` in line 2 only) both blocks may run, or neither.\n\n')
    two = 'n = 0\nif n > 0:\n    print("positive")\nif n <= 0:\n    print("not positive")\n'
    one = 'n = 0\nif n > 0:\n    print("positive")\nelse:\n    print("not positive")\n'
    ok(run_script(two)[0] == run_script(one)[0] == 'not positive\n')
    edited = two.replace('if n > 0', 'if n >= 0')
    ok(run_script(edited)[0] == 'positive\nnot positive\n')
    t += '**Two `if`s:**\n\n' + code(two) + '\n**One `if`–`else`:**\n\n' + code(one) + '\n'
    t += ('Both print `not positive` for 0. **The one edit that breaks it:** change line 2 of the first program to '
          '`if n >= 0:` and it prints **both** lines for 0 (run here: `positive` then `not positive`). An `else` can never '
          'do that: it runs exactly when its `if` did not.\n\n'
          'Try both in [Which branch runs?](see-it-which-branch-runs.md) (**Two separate ifs** and **One chain**).\n\n')
    t += ('## Practice: Five two-way decisions\n\nEach program has an `if`–`else`, and each is run for both branches: '
          'first the `if` block, then the `else` block. Predict both outputs first.\n\n')
    for i, (title, src, a, b_, why) in enumerate(TWO_WAY, 1):
        tree = ast.parse(src)
        ifs = [x for x in ast.walk(tree) if isinstance(x, ast.If)]
        ok(len(ifs) == 1 and ifs[0].orelse and not isinstance(ifs[0].orelse[0], ast.If), title)   # if-else, no elif
        blk, o1, o2 = both_ways(src, a, b_, why)
        ok(o1 != o2, title)
        t += f'**{i}. {title}.**\n\n' + blk
    t += ('## The larger of two numbers, with its flowchart and algorithm\n\n*Problem:* read two numbers and print the '
          'larger one; if they are equal, say so. This is asked in school papers as "write the algorithm, draw the '
          'flowchart and write the program". There are three answers, so the program needs `if`–`elif`–`else` (section '
          '9.5); with only `if`–`else` two equal numbers would be reported as "b is larger".\n\n')
    t += flow('m-larger', 'The larger of two numbers.')
    al = F.ITEMS['m-larger'].algo
    t += ('**The algorithm**, step numbers as the box numbers:\n\n'
          '1. Start.\n2. Input a and b.\n3. If a > b, go to step 4; otherwise go to step 5.\n4. Print a. Go to step 8.\n'
          '5. If b > a, go to step 6; otherwise go to step 7.\n6. Print b. Go to step 8.\n7. Print "Both are equal".\n8. Stop.\n\n')
    ok([x.kind for x in al.nodes] == ['start', 'input', 'decision', 'output', 'decision', 'output', 'output', 'stop'])
    b, _ = program(F.ITEMS['m-larger'].program, ['12', '7'])
    t += '**The program:**\n\n' + b + f'\n*Other inputs:* {runs(F.ITEMS["m-larger"].program, [["3", "9.5"], ["4", "4"]])}.\n'
    write('more-9-4-if-else.md', t)


# ================================================================ O5: 9.5
def page_95():
    t = head('Online for 9.5: if–elif–else', 'section 9.5',
             'The first true condition, boundaries, a ladder with shared boundaries fixed, more crossed-out branches, and the grade program with its range check.')
    t += ('## Explained: Who gets exactly 75?\n\nA table that says "75 and above: B; 60 to 75: C" gives 75 to **B**. In a '
          'ladder from the top, `>=` gives each boundary to the higher grade, `>` to the lower one. Test each boundary '
          'and one value on each side of it.\n\n')
    src = 'per = {}\nif per >= 90:\n    print("A")\nelif per >= 75:\n    print("B")\nelif per >= 60:\n    print("C")\nelse:\n    print("D")\n'
    rows = '| `per` | With `>=` (the book) | With `>` |\n|:-:|:-:|:-:|\n'
    for v in ['90', '89.9', '75', '74.9', '60', '59.9']:
        a = run_script(src.format(v))[0].strip()
        b = run_script(src.format(v).replace('>=', '>'))[0].strip()
        rows += f'| {v} | {a} | {b} |\n'
    ok(run_script(src.format('75'))[0].strip() == 'B' and run_script(src.format('75').replace('>=', '>'))[0].strip() == 'C')
    t += rows + '\nOnly the boundaries change; every other mark gets the same grade.\n\n'
    t += ('## Practice: Shared boundaries\n\nA question paper says: "80 to 100: A, 60 to 80: B, 40 to 60: C, below '
          '40: D". Which grade does exactly 80 get? The table does not say: 80 is in two slabs. A student who copies the '
          'table into `and` conditions gets a program that gives 80 **two** answers, but Python prints only the first:\n\n')
    shared = ('m = 80\nif m >= 80 and m <= 100:\n    print("A")\nelif m >= 60 and m <= 80:\n    print("B")\nelif m >= 40 and m <= 60:\n'
              '    print("C")\nelse:\n    print("D")\n')
    ok(run_script(shared)[0].strip() == 'A')
    t += code(shared) + '\n*Output:* `A`.\n\n'
    t += ('It works, but only because the A line comes first: swap lines 2–3 with lines 4–5 and 80 gets B. Decide the '
          'boundary first (here: "80 and above is A"), write it **once**, and let the ladder do the rest: each `elif` is '
          'asked only when the line above said No, so it needs no upper limit.\n\n')
    fixed = 'm = 80\nif m >= 80:\n    print("A")\nelif m >= 60:\n    print("B")\nelif m >= 40:\n    print("C")\nelse:\n    print("D")\n'
    for m in range(0, 101):
        a = run_script(fixed.replace('m = 80', f'm = {m}'))[0].strip() if m in (0, 39, 40, 59, 60, 79, 80, 100) else None
        if a:
            want = 'A' if m >= 80 else 'B' if m >= 60 else 'C' if m >= 40 else 'D'
            ok(a == want, (m, a))
    t += code(fixed) + '\n*For 80:* `A`; for 79: `B`; for 60: `B`; for 40: `C`; for 39: `D` (all run).\n\n'
    t += ('## Practice: The crossed-out branch\n\nIn the book, "Print A" after `per > 50` can never be reached. Two more '
          'branches that no input can reach:\n\n')
    d1 = 'n = 7\nif n % 2 == 0:\n    print("even")\nelif n % 4 == 0:\n    print("multiple of 4")\nelse:\n    print("odd")\n'
    ok(all(not (n % 2 != 0 and n % 4 == 0) for n in range(-200, 201)))
    t += (code(d1) + '\nLine 5 is dead: a multiple of 4 is also even, so line 2 has already said Yes. (Checked here for every '
          'whole number from −200 to 200.) Put `n % 4 == 0` first.\n\n')
    d2 = 'age = 30\nif age >= 18:\n    print("adult")\nelif age >= 60:\n    print("senior")\n'
    ok(all(not (a < 18 and a >= 60) for a in range(0, 121)))
    t += code(d2) + '\nLine 5 is dead for the same reason: every senior is also 18 or older. The narrowest condition, `age >= 60`, goes first.\n\n'
    t += ('## Program: The grade with the range check\n\nThe book says: a careful program asks about the range first. '
          'Here it is. Its first condition catches every impossible percentage; the ladder after it is unchanged.\n\n')
    g = ('per = float(input("Percentage: "))\nif per < 0 or per > 100:\n    print("Not a percentage")\nelif per >= 90:\n'
         '    print("Grade A")\nelif per >= 75:\n    print("Grade B")\nelif per >= 60:\n    print("Grade C")\nelse:\n    print("Grade D")\n')
    b, o = program(g, ['-5'])
    ok('Not a percentage' in o)
    t += b + f'\n*Other inputs:* {runs(g, [["150"], ["80"], ["100"], ["0"]])}.\n\n'
    t += ('Exactly 100 and exactly 0 are percentages, so they get a grade (A and D): `per > 100` and `per < 0` leave both '
          'boundaries inside the range.\n')
    write('more-9-5-elif.md', t)


# ================================================================ O6: 9.6
def page_96():
    t = head('Online for 9.6: nested if', 'section 9.6',
             'A staircase of nested ifs flattened, three numbers sorted with nested ifs, and more on which if an else belongs to.')
    t += ('## Practice: A staircase flattened\n\nEach new case added inside the `else` of the last one makes a staircase that walks '
          'off to the right. It works, but every level is four more spaces and one more place for an `else` to go '
          'wrong. The same decisions as one `elif` ladder read from top to bottom, and as one chain with `and`.\n\n')
    stair = ('age = int(input("Age: "))\nif age < 13:\n    print("Child")\nelse:\n    if age < 20:\n        print("Teenager")\n'
             '    else:\n        if age < 60:\n            print("Adult")\n        else:\n            print("Senior")\n')
    flat = 'age = int(input("Age: "))\nif age < 13:\n    print("Child")\nelif age < 20:\n    print("Teenager")\nelif age < 60:\n    print("Adult")\nelse:\n    print("Senior")\n'
    import re
    for a in ['0', '12', '13', '19', '20', '59', '60', '95']:
        ok(run_script(re.sub(r'input\("[^"]*"\)', 'input()', stair), a + '\n')[0] == run_script(re.sub(r'input\("[^"]*"\)', 'input()', flat), a + '\n')[0])
    t += '**The staircase (nested):**\n\n' + code(stair) + '\n**The ladder (flat):**\n\n' + code(flat) + '\n'
    t += f'Both give the same answer for every age (run here for 0, 12, 13, 19, 20, 59, 60 and 95): {runs(flat, [["12"], ["13"], ["59"], ["60"]])}.\n\n'
    t += ('`elif` is exactly "`else`, then `if`" written on one line: that is why the two programs are the same. Keep a nested '
          '`if` for a question that belongs to one branch only, as in nested.py of the book.\n\n')
    full = ('age = int(input("Age: "))\nif age < 13:\n    print("Child")\nelif age >= 13 and age < 20:\n    print("Teenager")\n'
            'elif age >= 20 and age < 60:\n    print("Adult")\nelse:\n    print("Senior")\n')
    for a in ['0', '12', '13', '19', '20', '59', '60', '95']:
        ok(run_script(re.sub(r'input\("[^"]*"\)', 'input()', full), a + '\n')[0] == run_script(re.sub(r'input\("[^"]*"\)', 'input()', stair), a + '\n')[0])
    t += ('Many students write the chain with each range in full, joined by `and`, as the question states it ("13 to 19: '
          'teenager"). That is also right (the same answers for the same eight ages):\n\n' + code(full) +
          '\nThe `and` parts `age >= 13` and `age >= 20` are never needed: an `elif` is asked only when every condition above '
          'it was false, so the lower limit is already known. Both forms earn the marks; the shorter one has fewer places '
          'to make a slip.\n\n')
    t += ('## Program: Three numbers in order with nested `if`s\n\nSome books sort three numbers by asking which of them is the '
          'smallest, then comparing the other two, inside each branch. That needs a nested `if` in every branch and six '
          'print lines, one for each order:\n\n')
    nested = ('a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nif a <= b and a <= c:\n    if b <= c:\n'
              '        print(a, b, c)\n    else:\n        print(a, c, b)\nelif b <= a and b <= c:\n    if a <= c:\n        print(b, a, c)\n'
              '    else:\n        print(b, c, a)\nelse:\n    if a <= b:\n        print(c, a, b)\n    else:\n        print(c, b, a)\n')
    import itertools
    bare = re.sub(r'input\("[^"]*"\)', 'input()', nested)
    n_perm = 0
    for tri in [(9, 4, 7), (1, 2, 3), (5, 5, 2), (3, 3, 3), (-1, 0, -1)]:
        for p in set(itertools.permutations(tri)):
            o = run_script(bare, ''.join(f'{v}\n' for v in p))[0].split()
            ok(o == [str(v) for v in sorted(p)], (p, o))
            n_perm += 1
    b, _ = program(nested, ['9', '4', '7'])
    t += b + (f'\nIt is right for every order (run here on {n_perm} inputs, with equal numbers too). The book\'s sort3.py does '
              'the same with **three one-way `if`s that swap**: shorter (10 lines against 18), no nesting, and one print line. '
              'Both are correct answers in the exam; the swap method is easier to get right, because each line has one job.\n\n')
    t += ('## Practice: Which `if` does an `else` belong to?\n\nFor each program, say what it prints before you read '
          'the answer. The only difference is the indentation of the `else`.\n\n')
    progs = [('a, b = -2, 3\nif a > 0:\n    if b > 0:\n        print("X")\n    else:\n        print("Y")\nprint("Z")\n',
              'The `else` lines up with the inner `if`, which is never reached (a is not positive), so only line 7 prints.'),
             ('a, b = -2, 3\nif a > 0:\n    if b > 0:\n        print("X")\nelse:\n    print("Y")\nprint("Z")\n',
              'The `else` lines up with the outer `if`: "is a positive?" No, so it prints Y; then Z.'),
             ('a, b = 2, -3\nif a > 0:\n    if b > 0:\n        print("X")\nelse:\n    print("Y")\nprint("Z")\n',
              'a is positive, so the outer block runs; the inner `if` says No and has no `else` of its own. Only Z.'),
             ('a, b = 2, 3\nif a > 0:\n    if b > 0:\n        print("X")\n    else:\n        print("Y")\nprint("Z")\n',
              'Both numbers are positive: the inner `if` says Yes, so X; its `else` is skipped; then Z.'),
             ('a, b = 2, -3\nif a > 0:\n    if b > 0:\n        print("X")\n    else:\n        print("Y")\nprint("Z")\n',
              'The same values as program 3, with the `else` under the inner `if`: a is positive and b is not, so Y; then Z. '
              'Moving the `else` four spaces changed the output.')]
    ok(len(progs) == 5)
    for i, (src, why) in enumerate(progs, 1):
        o, e = run_script(src)
        ok(e == '')
        t += f'**{i}.**\n\n' + code(src) + f'\n*Output:* ' + ' then '.join(f'`{x}`' for x in o.split()) + f'. {why}\n\n'
    t += ('**The dangling `else` in other languages.** In C and Java, `if (a > 0) if (b > 0) x = 1; else x = 2;` gives the '
          '`else` to the nearest `if` (the inner one), however the lines are spaced; programmers add brackets `{ }` to '
          'make the other meaning. Python has no such rule to remember: the indentation decides, and what you see is '
          'what runs.\n')
    write('more-9-6-nested.md', t)


# ================================================================ O7: 9.7
def page_97():
    t = head('Online for 9.7: conditions in practice', 'section 9.7',
             'The truth-value table and its two traps, named conditions, conditions that are never true, De Morgan drills and the five habits in full.')
    t += book_picture('c09-w3-falsy-v8-2.png', 'Which values count as false in a condition, and which count as true', 900)
    t += ('## Explained: Which values count as true?\n\nAny value can stand after `if`. Python asks `bool()` of it: the table was made '
          'by running `bool()` on each value.\n\n| Value | Type | `bool(value)` | So `if value:` |\n|---|---|:-:|---|\n')
    vals = [('-5', '-5'), ('12', '12'), ('0', '0'), ('0.0', '0.0'), ('None', 'None'), ('[]', '[]'), ('[0]', '[0]'), ('""', '""'),
            ('" "', '" "'), ('"0"', '"0"'), ('"False"', '"False"')]
    for shown, src in vals:
        v = eval(src)
        tp = type(v).__name__
        b = bool(v)
        t += f'| `{shown}` | `{tp}` | `{b}` | {"runs its block" if b else "skips its block"} |\n'
    ok(bool(-5) and not bool(0) and bool(' ') and bool('0') and bool('False') and not bool([]) and bool([0]))
    t += ('\nThe rule: **0 (of any number type), `None` and empty values count as false; everything else counts as true**, '
          'even −5, a string of one space, the string `"0"` and the string `"False"`.\n\n')
    t += '**Trap 1: a real score of 0.** A quiz app stores `None` until the student has answered, then the score.\n\n'
    trap = 'score = 0      # the student answered, and scored 0\nif score:\n    print("Score:", score)\nelse:\n    print("Not answered yet")\n'
    o, _ = run_script(trap)
    ok(o.strip() == 'Not answered yet')
    t += code(trap) + f'\n*Output:* `{o.strip()}`. Wrong: the student did answer. `if score:` cannot tell 0 from `None`. Ask the real question:\n\n'
    good = 'score = 0\nif score is None:\n    print("Not answered yet")\nelse:\n    print("Score:", score)\n'
    o, _ = run_script(good)
    ok(o.strip() == 'Score: 0')
    t += code(good) + f'\n*Output:* `{o.strip()}`. (`is None`: section 8.6.)\n\n'
    t += '**Trap 2: a name of one space.** A form must refuse an empty name.\n\n'
    trap2 = 'name = " "      # the user pressed the space bar\nif name:\n    print("Welcome,", name)\nelse:\n    print("Please type your name")\n'
    o, _ = run_script(trap2)
    ok(o.strip() == 'Welcome,')
    t += (code(trap2) + '\n*Output:* `Welcome, ` (with nothing after it). `" "` is not empty, so it counts as true. '
          'Chapter 12 shows `name.strip()`, which removes the spaces before the test.\n\n')
    t += ('## Explained: Give a long condition a name\n\nA condition is an expression whose value is `True` or `False`, so it can be '
          'stored in a variable with a name that says what it means. The `if` then reads like the rule.\n\n')
    named = ('age = 19\nhas_id = True\nis_member = False\nbill = 2600\ncan_vote = age >= 18 and has_id\n'
             'gets_points = is_member and bill > 2000\nif can_vote:\n    print("May vote")\nif not gets_points:\n    print("No points")\n')
    o, e = run_script(named)
    ok(e == '' and o.split('\n')[:2] == ['May vote', 'No points'])
    t += code(named) + '\n*Output:*\n\n' + code(o, 'text') + ('\nThe names `can_vote` and `gets_points` are `bool` values; '
          'by habit, such names start with `is_`, `has_` or `can_`.\n\n')
    t += ('## Practice: Conditions never true, or always true\n\nEach condition below is a slip: checked here for every '
          'whole number from −1000 to 1000.\n\n| Condition | Always | Why | Meant |\n|---|:-:|---|---|\n')
    xs = range(-1000, 1001)
    rows = [('x < 5 and x > 15', False, 'no number is both below 5 and above 15', '`x < 5 or x > 15`'),
            ('x > 5 or x < 15', True, 'every number is above 5 or below 15', '`5 < x < 15`'),
            ('x == 3 and x == 4', False, 'x cannot be two values at once', '`x == 3 or x == 4`'),
            ('x != 3 or x != 4', True, 'any x differs from 3 or from 4', '`x != 3 and x != 4`')]
    for cond, always, why, meant in rows:
        ok(all(eval(cond, {'x': x}) == always for x in xs), cond)
        t += f'| `{cond}` | `{always}` | {why} | {meant} |\n'
    t += ('\nThe last two come from turning "x is 3 or 4" round wrongly. "x is **not** 3 or 4" is `not (x == 3 or x == 4)`, '
          'which De Morgan\'s law turns into `x != 3 and x != 4` (below).\n\n')
    t += ('## Practice: De Morgan drills\n\nDe Morgan\'s laws (section 3.6): `not (A or B)` is `not A and not B`; `not (A and B)` is '
          '`not A or not B`. With comparisons, `not` turns each comparison round: `not x < 5` is `x >= 5`. Write each '
          'condition without `not`, then read the answer. Every pair was checked for every whole number from −1000 to '
          '1000 (and every pair of values from −20 to 20 where there are two names).\n\n')
    drills = [('not (x < 0 or x > 100)', 'x >= 0 and x <= 100', 'that is, `0 <= x <= 100`'),
              ('not (x >= 18 and x < 60)', 'x < 18 or x >= 60', ''),
              ('not (x % 2 == 0 or x % 3 == 0)', 'x % 2 != 0 and x % 3 != 0', ''),
              ('not (a > 0 and b > 0)', 'a <= 0 or b <= 0', ''),
              ('not a > b and not b > a', 'a <= b and b <= a', 'that is, `a == b`')]
    for i, (q, a, note) in enumerate(drills, 1):
        if 'a' in q.replace('and', '').replace('not', ''):
            ok(all(eval(q, {'a': a_, 'b': b_}) == eval(a, {'a': a_, 'b': b_}) for a_ in range(-20, 21) for b_ in range(-20, 21)), q)
        else:
            ok(all(eval(q, {'x': x}) == eval(a, {'x': x}) for x in xs), q)
        t += f'{i}. `{q}`\n\n    ??? note "Answer"\n        `{a}`' + (f', {note}' if note else '') + '.\n\n'
    t += ('## Explained: The five habits, each with an example\n\nThe book lists five habits for good `if` statements. Here each one '
          'is shown with a program that breaks it and one that keeps it.\n\n')
    h1_bad = 'choice = 7\nif choice == 1:\n    print("Add")\nelif choice == 2:\n    print("Subtract")\n'
    h1_good = h1_bad + 'else:\n    print("Not a choice on the menu")\n'
    ok(run_script(h1_bad)[0] == '' and run_script(h1_good)[0].strip() == 'Not a choice on the menu')
    t += ('**1. End a chain with an `else` that catches the unexpected.** Without it, a wrong choice prints nothing and the '
          'user does not know why.\n\n' + code(h1_good) + '\n*Output:* `Not a choice on the menu` (without lines 6–7: '
          'nothing at all).\n\n')
    t += ('**2. Nest at most two deep.** The staircase of the [page for 9.6](more-9-6-nested.md) goes three deep; its flat '
          'ladder says the same in fewer, straighter lines.\n\n')
    t += ('**3. Give a long condition a name.** See "Give a long condition a name" above: `if can_vote:` instead of '
          '`if age >= 18 and has_id:`.\n\n')
    h4_bad = ('bill = 2400\nif bill >= 2000:\n    print("Pay", bill - bill * 10 / 100)\nelif bill >= 1000:\n'
              '    print("Pay", bill - bill * 5 / 100)\nelse:\n    print("Pay", bill)\n')
    h4_good = ('bill = 2400\nif bill >= 2000:\n    d = 10\nelif bill >= 1000:\n    d = 5\nelse:\n    d = 0\n'
               'print("Pay", bill - bill * d / 100)\n')
    ok(run_script(h4_bad)[0] == run_script(h4_good)[0] == 'Pay 2160.0\n')
    t += ('**4. Let the chain decide a value; print it once, after the chain.** Both programs print `Pay 2160.0`. The first '
          'repeats the formula three times, and a change (a new rounding, say) must be made three times; the second '
          'decides only `d`, and the formula is written once.\n\n' + code(h4_bad) + '\n' + code(h4_good) + '\n')
    t += ('**5. Test every branch, and the boundaries.** One input for each way through the flowchart, plus each boundary '
          'and a value just below it. For grade.py: 95, 80, 65, 40 (one per branch), and 90, 89.9, 75, 74.9, 60, 59.9. '
          '[Which branch runs?](see-it-which-branch-runs.md) shades the boxes that ran: when every box has been shaded '
          'by some input, every branch has been tested.\n')
    write('more-9-7-conditions.md', t)


# ================================================================ O8: 9.8
def page_98():
    t = head('Online for 9.8: more programs', 'section 9.8',
             'Five more programs with their flowcharts, and the quadratic with complex roots (beyond the syllabus).')
    t += ('Each program is stated in full, then its flowchart (the path of one input in orange) and the program with its '
          'output. All of them can be run box by box in [Which branch runs?](see-it-which-branch-runs.md) under "More '
          'programs". For "what kind of character is it?" see Q11 on the [flowcharts of the programs](practice-flowcharts-of-the-programs.md#q11) page.\n\n')
    items = [
        ('m-opcalc', 'A calculator with an operator symbol',
         'Read two numbers and an operator symbol (`+`, `-`, `*` or `/`), and print the result. Refuse division by 0 '
         'and any other symbol. (Compare Q12 of the book, where the user types a number from a menu, and division has '
         'a nested `if`: here one flat chain does it, with `and` in line 10.)', ['12', '/', '0'],
         [['12', '+', '5'], ['12', '*', '5'], ['12', '/', '5'], ['12', '%', '5']]),
        ('m-angles', 'A triangle from three angles',
         'Read three angles in degrees (whole numbers). They make a triangle only if every angle is above 0 and they add '
         'up to 180. If so, say whether the triangle is right-angled (one angle is 90), obtuse-angled (one is above 90) '
         'or acute-angled (all below 90).', ['30', '60', '90'],
         [['60', '60', '60'], ['100', '50', '30'], ['90', '90', '0'], ['50', '50', '50']]),
        ('m-bmi', 'BMI slabs',
         'Read a weight in kilograms and a height in metres, work out the body mass index (BMI = weight ÷ height²) and '
         'print the category: below 18.5 underweight, below 25 normal, below 30 overweight, otherwise obese.',
         ['60', '1.7'], [['45', '1.7'], ['80', '1.7'], ['95', '1.7']]),
        ('m-electric', 'An electricity bill in slabs',
         'Read the units used. The first 100 units cost ₹5 each, the next 100 ₹7 each, and every unit above 200 ₹10. '
         'Print the bill.', ['250'], [['80'], ['100'], ['150'], ['200']]),
        ('m-unique', 'The sum of the numbers that are not repeated',
         'Read three whole numbers and print the sum of those that appear only once (if all three are equal, the sum is 0).',
         ['4', '7', '4'], [['5', '5', '5'], ['2', '2', '9'], ['3', '8', '8'], ['1', '2', '3']]),
    ]
    for key, title, problem, ex, others in items:
        it = F.ITEMS[key]
        ok(it.path == ex)
        t += f'## Program: {title}\n\n*Problem:* {problem}\n\n' + flow(key, f'{title}.')
        b, _ = program(it.program, ex)
        t += b + f'\n*Other inputs:* {runs(it.program, others)}.\n\n'
        if key == 'm-electric':
            ok(100 * 5 + 100 * 7 + 50 * 10 == 1700)
            t += ('*Working for 250:* 100 × 5 = 500, 100 × 7 = 700, 50 × 10 = 500: 1700. Lines 5 and 7 start from 500 and '
                  '1200, the cost of the slabs already full.\n\n')
        if key == 'm-unique':
            t += ('Line 4 must come first: with 5, 5, 5, `a == b` is also true, and line 6 would give 5. The order matters '
                  'because the ranges overlap (section 9.5).\n\n')
        if key == 'm-bmi':
            ok(abs(60 / 1.7 ** 2 - 20.76) < 0.01)
            t += 'For 60 kg and 1.7 m: 60 ÷ (1.7 × 1.7) is about 20.76, below 25: Normal.\n\n'
    t += ('## Beyond: The quadratic with complex roots\n\nThe book\'s quadratic.py prints "No real roots" when '
          '`d` is negative. Mathematics (Class XI, complex numbers) says there are two roots then too, of the form '
          'p ± qi. Python\'s `complex` type (section 7.3) can print them: Python writes the imaginary unit as `j`, as '
          'engineers do. The square root of a negative `d` is the imaginary number √(−d) times j.\n\n')
    cq = ('a = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\nd = b * b - 4 * a * c\nif a == 0:\n'
          '    print("Not a quadratic")\nelif d >= 0:\n    r = d ** 0.5\n    print("Real roots:", (-b + r) / (2 * a), (-b - r) / (2 * a))\n'
          'else:\n    r = complex(0, (-d) ** 0.5)\n    print("Complex roots:", (-b + r) / (2 * a), (-b - r) / (2 * a))\n')
    cit = A.make('complexroots', 'The quadratic with complex roots', cq, [['1', '2', '5'], ['1', '-3', '2'], ['0', '2', '1']])
    ok(A.verify(cit) > 0)
    cp = A.draw(cit)
    t += (f'![The quadratic with complex roots: flowchart](../../assets/images/ch09/{cp.name}){{ width="420" }}\n\n'
          '*The quadratic with complex roots. The orange path is the input 1, 2, 5; the boxes are numbered in the order of the program.*\n\n')
    b, o = program(cq, ['1', '2', '5'])
    ok('(-1+2j)' in o and '(-1-2j)' in o)
    t += b + f'\n*Other inputs:* {runs(cq, [["1", "-3", "2"], ["1", "0", "4"]])}.\n\n'
    t += ('For x² + 2x + 5: d = 4 − 20 = −16, √16 = 4, so the roots are (−2 ± 4j) ÷ 2, that is −1 + 2j and −1 − 2j. Line 11 '
          'builds the imaginary part with `complex(0, …)`, so the program never asks Python for the square root of a '
          'negative number.\n')
    ok((2 * 2 - 4 * 1 * 5) == -16)
    write('more-9-8-programs.md', t)


# ================================================================ O11
def page_beyond():
    t = head('Beyond the syllabus: the conditional expression and match', 'Beyond syllabus, sections 9.4 and 9.5',
             'Two more ways to choose in Python, and when to use which.')
    t += ('## The conditional expression: `a if condition else b`\n\nAn `if`–`else` that only chooses a **value** can be '
          'written as one expression. Python works out the condition first; if it is true, the value is the part before '
          '`if`, otherwise the part after `else`.\n\n')
    t += shell(['n = 7', '"even" if n % 2 == 0 else "odd"', 'bill = 650', 'delivery = 0 if bill >= 1000 else 49',
                'delivery', 'max_of_two = 12 if 12 > 7 else 7', 'max_of_two'])
    ok(('even' if 7 % 2 == 0 else 'odd') == 'odd')
    t += ('\nIt is called the **conditional expression** (other books: the ternary operator, because it has three parts). '
          'Use it for a short choice between two values. For anything longer, or for statements such as `print()` in '
          'both branches, write `if`–`else`: it is easier to read. C, Java and JavaScript write the same thing as '
          '`condition ? a : b`.\n\n')
    t += ('## `match`: one value against many cases (Python 3.10 and later)\n\nWhen a chain asks about **one** value again '
          'and again (`choice == 1`, `choice == 2`, …), Python 3.10 added the `match` statement, which names the value '
          'once and lists the cases. `case _:` (an underscore) catches everything else, like `else`.\n\n')
    chain = ('choice = int(input("Choice (1-3): "))\nif choice == 1:\n    print("Add")\nelif choice == 2:\n    print("Subtract")\n'
             'elif choice == 3:\n    print("Multiply")\nelse:\n    print("Not a choice on the menu")\n')
    match = ('choice = int(input("Choice (1-3): "))\nmatch choice:\n    case 1:\n        print("Add")\n    case 2:\n'
             '        print("Subtract")\n    case 3:\n        print("Multiply")\n    case _:\n        print("Not a choice on the menu")\n')
    for v in ['1', '2', '3', '7']:
        ok(screen(chain, [v])[0] == screen(match, [v])[0])
    t += '**With an `if`–`elif` chain:**\n\n' + code(chain) + '\n**With `match`:**\n\n' + code(match)
    t += f'\nBoth print the same for every choice (run here for 1, 2, 3 and 7): {runs(match, [["2"], ["7"]])}.\n\n'
    t += ('`match` can do much more (it can take a list or a dictionary apart), but that is beyond Class XI. **For the '
          'exam, write `if`–`elif`–`else`**: it is in the syllabus, it works in every Python 3, and it can test ranges '
          '(`per >= 90`), which `match` cannot do directly. In C, Java and JavaScript the nearest statement is '
          '`switch`; see the [Compare page](compare-decisions-in-c-java-javascript.md).\n\n'
          '| Choose | When |\n|---|---|\n| `if`–`else` | Two ways; any condition |\n'
          '| `if`–`elif`–`else` | Many ways; ranges and any conditions (the exam\'s choice) |\n'
          '| `a if c else b` | A short choice between two values, inside an expression |\n'
          '| `match` | One value compared with many fixed values (Python 3.10+) |\n')
    write('beyond-match-and-conditional-expression.md', t)


# ================================================================ O1 index, O18 practise and revise
PAGES = [
    ('more-9-1-flow.md', 'Online for 9.1: simple and compound statements, three kinds of flow, blocks elsewhere', 'More', '9.1'),
    ('more-9-2-blocks.md', 'Online for 9.2: every indentation error, which lines print, pass', 'More', '9.2'),
    ('more-9-3-if.md', 'Online for 9.3: five one-way decisions, abs()', 'More', '9.3'),
    ('more-9-4-if-else.md', 'Online for 9.4: two ifs or if–else, five two-way decisions, the larger of two', 'More', '9.4'),
    ('more-9-5-elif.md', 'Online for 9.5: the first true condition, boundaries, the crossed-out branch, the range check', 'More', '9.5'),
    ('more-9-6-nested.md', 'Online for 9.6: staircase flattened, sort three nested, whose else', 'More', '9.6'),
    ('more-9-7-conditions.md', 'Online for 9.7: truth values, named conditions, De Morgan, the five habits', 'More', '9.7'),
    ('more-9-8-programs.md', 'Online for 9.8: five more programs with flowcharts; complex roots', 'More', '9.8'),
    ('see-it-which-branch-runs.md', 'Which branch runs?', 'See it', '9.3–9.8'),
    ('beyond-match-and-conditional-expression.md', 'The conditional expression and match', 'Beyond syllabus', '9.4, 9.5'),
    ('compare-decisions-in-c-java-javascript.md', 'Decisions in Python, C, Java and JavaScript', 'Compare', '9.1–9.6'),
    ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Practice', 'sections and questions'),
    ('practice-colab-notebook.md', 'Conditions notebook ("I predict")', 'Practice', 'the whole chapter'),
    ('questions/index.md', 'About 300 questions with answers, by type', 'Practice', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'Practice', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'Practice', 'the whole chapter'),
    ('revise-exam-bytes.md', 'Exam Bytes of Chapter 9', 'Revise', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 9 cheat sheet (printable A4)', 'Revise', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'Revise', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'Revise', 'the whole chapter'),
    ('revise-chapter-map.md', 'The whole chapter map', 'Revise', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'Practice', 'end of the chapter'),
]
NCERT = [('6.1 Introduction (flow of control)', '9.1'), ('6.2 Selection (if, if–else, if–elif–else)', '9.3, 9.4, 9.5'),
         ('6.2 (the operators used in conditions)', 'Chapter 8; the Q12 answer of Chapter 9'),
         ('6.2 (nested if, in the programs)', '9.6'), ('6.3 Indentation (leading whitespace)', '9.2'),
         ('6.4–6.6 Repetition, break and continue, nested loops', 'Chapter 10')]


def index():
    t = ('# Chapter 9: Conditional Statements\n\nThe online pages of Chapter 9 of *Computer Science with Python, CBSE Class '
         'XI*. Each page is marked with what it is for: **More** (the section page that a QR code in the book opens), **See '
         'it**, **Beyond syllabus**, **Compare**, **Practice** and **Revise**.\n\n| Online page | Label | In the book |\n|---|---|---|\n')
    for f, title, label, sec in PAGES:
        ok((D / f).exists() or f in BUILT_LATER, f)
        t += f'| [{title}]({f}) | {label} | {sec} |\n'
    t += ('\nThe eight section pages (9.1 to 9.8) are the ones the QR codes of the book open.\n\n'
          '## For teachers: this chapter in NCERT\'s order\n\n| NCERT Class XI, chapter 6 | This book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT)
          + '\nNCERT teaches indentation (6.3) after selection (6.2); this book teaches blocks first (9.2), because every '
          '`if` needs one.\n')
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 9', 'the end of the chapter', 'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'About 300 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, predict the output, find the error, write the program, draw the flowchart'),
                ('practice-flowcharts-of-the-programs.md', 'The flowcharts of the programs', 'Every program of the chapter, in the sections and in the questions: flowchart, program matched to the boxes, answer'),
                ('revise-exam-bytes.md', 'Exam Bytes', 'The 8 exam tips printed in the chapter, in one place'),
                ('see-it-which-branch-runs.md', 'Which branch runs?', 'Choose a program, type the inputs, watch the path light up on the flowchart and in the code'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page, every example run in Python'),
                ('practice-colab-notebook.md', 'Conditions notebook', 'Predict True or False, then run; write the missing condition; self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


BUILT_LATER = {'practice-flowcharts-of-the-programs.md', 'revise-exam-bytes.md', 'see-it-which-branch-runs.md', 'revise-chapter-map.md', 'compare-decisions-in-c-java-javascript.md', 'practice-colab-notebook.md',
               'questions/index.md', 'homework-sheets.md', 'homework-answer-key.md', 'revise-cheat-sheet.md',
               'flashcards.md', 'glossary.md', 'practise-and-revise.md'}

# ================================================================ book v9: Exam Bytes (O-G) and the printed promises (O-I)
V9 = (F.CH / 'ch09-conditional-statements-v9.md').read_text(encoding='utf-8')


def exam_bytes():
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(9)
    t = ('# Revise: Exam Bytes of Chapter 9\n\n*Chapter 9 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*\n\n')
    sec, blocks = '', []
    for m in re.finditer(r'(?m)^## (9\.\d) |^::: byte\n(.*?)\n:::', V9, re.S):
        if m.group(1):
            sec = m.group(1)
        else:
            blocks.append((sec, m.group(2)))
    ok([s_ for s_, _ in blocks] == ['9.5', '9.8', '9.8'], blocks)
    for sec, b in blocks:
        mt = re.match(r'\*\*(.+?)\*\* (.*)', b, re.S)
        ok(mt, b[:40])
        t += f'## Section {sec}: {mt.group(1).rstrip(".")}\n\n{mt.group(2).strip()}\n\n'
    # the facts of the bytes, by Python
    e1 = error_of('x = -3\nif x > 0:\n    print("positive")\nelse if x < 0:\n    print("negative")\n')
    ok(e1 == "SyntaxError: expected ':'", e1)
    ok(blocks[0][1].count("SyntaxError: expected ':'") == 1)
    e2 = error_of('n = int("12.5")\n')
    ok(e2 == "ValueError: invalid literal for int() with base 10: '12.5'", e2)
    ok(e2.split(': ', 1)[1] in blocks[1][1])
    for member in (True, False):
        ok((member == True) == bool(member))          # noqa: E712  (the byte's claim)
    write('revise-exam-bytes.md', t)


def promises():
    """Rule 6.43: every "Online for 9.x" paragraph of v9 names items that are headings of its page, in order, and the
    counts it gives are the real counts."""
    pages = {'9.1': 'more-9-1-flow.md', '9.2': 'more-9-2-blocks.md', '9.3': 'more-9-3-if.md', '9.4': 'more-9-4-if-else.md',
             '9.5': 'more-9-5-elif.md', '9.6': 'more-9-6-nested.md', '9.7': 'more-9-7-conditions.md', '9.8': 'more-9-8-programs.md'}
    words = {'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5, 'Six': 6}
    p = {}
    for sec, f in pages.items():
        m = re.search(r'\*\*Online for ' + re.escape(sec) + r'\.\*\* (\w+) items?[^.]*\. (.*)', V9)
        ok(m, sec)
        para = m.group(2)
        page = (D / f).read_text(encoding='utf-8')
        p[sec] = page
        heads = [h.replace('`', '') for h in re.findall(r'(?m)^## (.*)$', page)]
        named = [x.strip().rstrip(':.').replace('`', '') for x in
                 re.findall(r'\*((?:Explained|Practice|Program|Compare|Beyond|See it): [^*]+?)\*', para)]
        ok(len(named) == words[m.group(1)], (sec, named))
        at = []
        for item in named:
            hit = [i for i, h in enumerate(heads) if h.lower().rstrip('?').startswith(item.lower().rstrip('?'))]
            ok(hit, f'{sec}: "{item}" is not a heading of {f}')
            at.append(hit[0])
        ok(at == sorted(at), (sec, 'items not in the printed order'))
        labelled = [h for h in heads if re.match(r'(Explained|Practice|Program|Compare|Beyond|See it):', h)]
        ok(len(labelled) == len(named), (sec, labelled))
    sect = lambda s_, h: p[s_].split('## ' + h, 1)[1].split('\n## ', 1)[0]   # noqa: E731
    ok(len(re.findall(r'(?m)^\| `', sect('9.1', 'Explained: Simple and compound statements'))) == 5)
    ok(len(re.findall(r'(?m)^\*\*Header `', sect('9.1', 'Explained: Simple and compound statements'))) == 5)
    ok(len(re.findall(r'(?m)^\*\*\d+\.\*\*$', sect('9.1', 'Practice: Sequence, selection or repetition?'))) == 10)
    ok(len(re.findall(r'(?m)^\*\*\d+\. ', sect('9.3', 'Practice: Five one-way decisions'))) == 5)
    ok(len(re.findall(r'(?m)^\*\*\d+\. ', sect('9.4', 'Practice: Five two-way decisions'))) == 5)
    ok(len(re.findall(r'(?m)^\| \d', sect('9.5', 'Explained: Who gets exactly 75?'))) == 6)
    ok(sect('9.5', 'Practice: The crossed-out branch').count('```python') == 2)
    ok(len(re.findall(r'(?m)^\*\*\d+\.\*\*$', sect('9.6', 'Practice: Which `if` does an `else` belong to?'))) == 5)
    ok('40, 80 and 95' in sect('9.5', 'Explained: Only the first true condition counts'))
    nine8 = p['9.8'].split('## Program: ', 1)[1]
    ok(nine8.count('![') - nine8.count('c09-col-') >= 6, 'six flowcharts in 9.8')
    ok('`and`' in sect('9.6', 'Practice: A staircase flattened'))
    for s_, t_ in p.items():
        ok('\t' not in t_ and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t_), s_)
        ok(not re.search(r'\b(BM|J|W|O|N|R)\d+\b|\bO-[A-I]\b|\bN-[a-e]\b', t_), (s_, 'an internal code'))
    print('the eight "Online for 9.x" paragraphs checked against their pages')


if __name__ == '__main__':
    page_92()
    page_91()
    page_93()
    page_94()
    page_95()
    page_96()
    page_97()
    page_98()
    page_beyond()
    index()
    # the full-colour pictures (3 Dec): put back on the regenerated pages
    import ch09_ch10_pictures_place
    ch09_ch10_pictures_place.main()
    exam_bytes()
    promises()
    print(f'{checks[0]} checks (Python {PYV})')
