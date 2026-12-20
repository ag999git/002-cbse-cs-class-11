"""Chapter 9 questions by type, online (2 Dec 2026; online plan ch09-online-plan-v7-1.md, O13). About 300 questions on
12 pages in book/unit-2/009-ch09-conditional-statements/questions/. Every output, error message and value is made here
by Python (a fresh interpreter for each program); every flowchart answer is drawn by algo_lib, run on every branch and
compared with its program. None repeats a printed question of Chapter 9 v7.
Run from the repository root:  python tools/ch09_typed_questions.py"""
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch09_flow as F  # noqa: E402
from ch09_common import D, PYV, checks, code, ok, run_script  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)


def run(src, typed=()):
    bare = re.sub(r'input\("[^"]*"\)', 'input()', src)
    return run_script(bare, ''.join(f'{t}\n' for t in typed))


def outlines(src, typed=()):
    o, e = run(src, typed)
    ok(e == '', (src, typed, e))
    return [ln for ln in o.split('\n') if ln != '']


def page(name, title, intro, body, n):
    head = (f'# Chapter 9: Conditional Statements: {title} ({n})\n\n*Chapter 9 · Questions (online). {intro} The difficulty '
            f'(E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message '
            f'on this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


# ================================================================ 01 multiple choice
def mcq():
    items = [
        ('Which of these is a simple statement?', ['`if x > 0:` and its block', '`while n > 0:` and its block', '`total = price * 2`', '`else:` and its block'], 2,
         'An assignment is complete on one line; the other three are a header with a block under it (compound).', 'E', '9.1', None),
        ('The order in which the statements of a program run is called its:', ['syntax', 'flow of control', 'indentation', 'algorithm'], 1,
         'The flow of control: sequential, conditional or iterative.', 'E', '9.1', None),
        ('Conditional flow is also called:', ['iteration', 'repetition', 'selection', 'sequence'], 2,
         'A condition selects which lines run.', 'E', '9.1', None),
        ('A loop gives which kind of flow?', ['sequential', 'conditional', 'iterative', 'nested'], 2,
         'Iterative: lines run again and again.', 'E', '9.1', None),
        ('Which of these is a compound statement?', ['`x = 5`', '`print(x)`', '`if x > 5:` with its block', '`pass`'], 2,
         'A compound statement is a header ending in a colon, with a block.', 'E', '9.1', None),
        ('A header line of an `if` statement ends with:', ['a semicolon', 'a colon', 'a full stop', 'a bracket'], 1,
         'The colon says "a block comes next".', 'E', '9.2', None),
        ('How many spaces does PEP 8 ask for at each level of indentation?', ['2', '4', '8', 'any number'], 1,
         'Four spaces; IDLE puts them in when you press Tab.', 'E', '9.2', None),
        ('Another name for a block is:', ['suite', 'module', 'token', 'literal'], 0,
         'Python\'s documentation calls a block a suite; it is also called the body.', 'M', '9.2', None),
        ('When does Python report an indentation error?', ['when it reaches the wrong line', 'before the first line runs',
         'only if the block runs', 'never; it fixes it'], 1, 'Python checks the whole program first; nothing runs.', 'M', '9.2', None),
        ('Which statement does nothing?', ['`break`', '`pass`', '`None`', '`else`'], 1, '`pass` is the empty (null) statement.', 'E', '9.2', None),
        ('A block that contains only a comment:', ['runs and does nothing', 'is skipped', 'stops with "expected an indented block"',
         'prints the comment'], 2, 'A comment is not a statement, so the block is empty.', 'M', '9.2', 'if True:\n    # nothing\nprint(1)\n'),
        ('Which error do tabs and spaces mixed in one block give?', ['`SyntaxError`', '`TabError`', '`ValueError`', '`NameError`'], 1,
         '`TabError: inconsistent use of tabs and spaces in indentation`.', 'M', '9.2', 'if True:\n\tx = 1\n        y = 2\n'),
        ('`if x > 5:` runs its block when `x > 5` is:', ['`False`', '`True`', '`None`', 'an error'], 1,
         'The block runs only when the condition counts as true.', 'E', '9.3', None),
        ('What does this print? `x = 3` / `if x > 5: print("big")` / `print("done")`', ['big', 'done', 'big and done', 'nothing'], 1,
         '3 > 5 is False, so the block is skipped; the last line is not in the block.', 'E', '9.3', 'x = 3\nif x > 5:\n    print("big")\nprint("done")\n'),
        ('In an `if`–`else`, how many blocks run?', ['none', 'exactly one', 'both', 'one or both'], 1,
         'Exactly one: the `if` block when the condition is true, the `else` block otherwise.', 'E', '9.4', None),
        ('How many conditions does `else` have?', ['one', 'two', 'none', 'as many as the `if`'], 2,
         '`else` has no condition of its own.', 'E', '9.4', None),
        ('`elif` is short for:', ['else if', 'element if', 'end if', 'either if'], 0, '`elif` = `else` + `if`.', 'E', '9.5', None),
        ('In an `if`–`elif`–`else` chain, which block runs?', ['every block whose condition is true', 'the block of the first true condition',
         'the block of the last true condition', 'the `else` block always'], 1, 'Python stops at the first true condition.', 'E', '9.5', None),
        ('How many `elif`s can a chain have?', ['none', 'one', 'at most two', 'any number'], 3, 'There is no limit.', 'E', '9.5', None),
        ('How many `else`s can one `if` statement have?', ['at most one', 'one for each `elif`', 'exactly two', 'any number'], 0,
         'At most one, and it comes last.', 'E', '9.5', None),
        ('Where may the `else` of a chain stand?', ['first', 'anywhere', 'last', 'before every `elif`'], 2,
         'An `elif` after the `else` is a `SyntaxError`.', 'E', '9.5', 'if True:\n    pass\nelse:\n    pass\nelif False:\n    pass\n'),
        ('What does this print for `m = 95`? `if m >= 75: print("B")` / `elif m >= 90: print("A")`', ['A', 'B', 'A and B', 'nothing'], 1,
         'The wide condition comes first and wins; "A" can never print (the wrong order).', 'M', '9.5',
         'm = 95\nif m >= 75:\n    print("B")\nelif m >= 90:\n    print("A")\n'),
        ('Two separate `if`s with conditions `m >= 90` and `m >= 75`, for `m = 95`, print:', ['only the first', 'only the second', 'both', 'neither'], 2,
         'Two statements: Python asks both, and both are true.', 'M', '9.5', None),
        ('An `if` inside the block of another `if` is called:', ['a chain', 'a nested `if`', 'a compound condition', 'a loop'], 1,
         'A nested `if`; the outer one contains the inner one.', 'E', '9.6', None),
        ('In Python, an `else` belongs to:', ['the nearest `if` above it', 'the first `if` of the program', 'the `if` it lines up with',
         'the outer `if` always'], 2, 'The indentation decides.', 'M', '9.6', None),
        ('Which is the same as `if a > 0:` with, inside it, `if b > 0:`?', ['`if a > 0 or b > 0:`', '`if a > 0 and b > 0:`',
         '`if not a > 0:`', '`if a > b > 0:`'], 1, 'Both must be true for the inner block to run.', 'M', '9.6', None),
        ('Which value counts as false?', ['`-1`', '`" "`', '`0`', '`"0"`'], 2, '0 counts as false; −1, a space and the string "0" count as true.', 'E', '9.7', None),
        ('Which value counts as true?', ['`None`', '`""`', '`[]`', '`[0]`'], 3, 'A list with one item is not empty.', 'M', '9.7', None),
        ('`if x == 1 or 2:` runs its block when:', ['x is 1 or 2', 'x is 1 only', 'always', 'never'], 2,
         '`(x == 1) or 2`: when the left side is false, `or` gives 2, which counts as true.', 'M', '9.7', None),
        ('The right way to test "x is 1 or 2" is:', ['`x == 1 or 2`', '`x == 1 or x == 2`', '`x == (1 or 2)`', '`x = 1 or x = 2`'], 1,
         'Each side of `or` must be a whole condition.', 'E', '9.7', None),
        ('`if x = 5:` gives:', ['`True`', 'a `SyntaxError`', '`5`', 'nothing'], 1, '`=` assigns; a condition compares with `==`.', 'E', '9.7',
         'x = 3\nif x = 5:\n    pass\n'),
        ('Which condition can never be true?', ['`x > 5 and x < 15`', '`x < 5 and x > 15`', '`x < 5 or x > 15`', '`x > 5 or x < 15`'], 1,
         'No number is below 5 and above 15 at once.', 'M', '9.7', None),
        ('`10 <= n <= 20` is the same as:', ['`10 <= n or n <= 20`', '`10 <= n and n <= 20`', '`n >= 10 and n >= 20`', '`n <= 10 and n <= 20`'], 1,
         'A chain of comparisons joins them with `and`.', 'E', '9.7', None),
        ('`not (x > 3 and x < 7)` is the same as:', ['`x <= 3 or x >= 7`', '`x <= 3 and x >= 7`', '`x > 3 or x < 7`', '`x < 3 or x > 7`'], 0,
         'De Morgan: `not (A and B)` is `not A or not B`; `not x > 3` is `x <= 3`.', 'H', '9.7', None),
        ('A leap year test must check which condition first?', ['`y % 4 == 0`', '`y % 100 == 0`', '`y % 400 == 0`', 'any order works'], 2,
         'The rarest case first: 400, then 100, then 4.', 'M', '9.8', None),
        ('To find the largest of three numbers with one-way `if`s, `big` should start as:', ['0', 'the first number', 'the smallest number', '−1'], 1,
         'Starting at 0 fails when all three numbers are negative.', 'M', '9.8', None),
        ('A divisibility program must test `d == 0` before `n % d == 0` because:', ['0 is even', '`n % 0` stops with `ZeroDivisionError`',
         '`d == 0` is faster', 'Python requires it'], 1, '`%` by 0 is an error; the chain asks the safe question first.', 'M', '9.8', 'print(7 % 0)\n'),
        ('Which is a conditional expression (beyond the syllabus)?', ['`if a else b`', '`a if c else b`', '`c ? a : b`', '`a else b if c`'], 1,
         'Python writes `a if condition else b`; `c ? a : b` is C, Java and JavaScript.', 'H', '9.4', None),
        ('In C and Java, a block is marked by:', ['indentation', 'curly brackets `{ }`', 'a colon', '`begin` and `end`'], 1,
         'Python uses indentation instead of brackets.', 'E', '9.2', None),
        ('What is printed? `x = 0` / `if x: print("yes")` / `else: print("no")`', ['yes', 'no', '0', 'an error'], 1,
         '0 counts as false.', 'E', '9.7', 'x = 0\nif x:\n    print("yes")\nelse:\n    print("no")\n'),
    ]
    body, n = '', 0
    for q, opts, k, why, d, s, src in items:
        ok(len(opts) == 4 and 0 <= k < 4)
        if src:
            o, e = run_script(src)
            if 'stops' in opts[k] or 'Error' in opts[k] or 'error' in opts[k] or 'Error' in why:
                ok(e != '', (q, e))
            else:
                ok(e == '' and (opts[k] in o or opts[k].split(' and ')[0] in o or opts[k] == 'nothing'), (q, o, e))
        n += 1
        body += (f'**Q{n}.** {q} ' + ' '.join(f'({"abcd"[i]}) {o}' for i, o in enumerate(opts)) + tag(d, s) + '\n\n'
                 f'**Answer.** ({"abcd"[k]}) {opts[k]}. *Why:* {why}\n\n')
    # the TabError and comment questions: check the exact error names
    ok(run_script('if True:\n    # nothing\nprint(1)\n')[1].startswith('IndentationError'))
    ok(run_script('if True:\n\tx = 1\n        y = 2\n')[1].startswith('TabError'))
    ok(run_script('x = 3\nif x = 5:\n    pass\n')[1].startswith('SyntaxError'))
    ok(bool(0) is False and bool([0]) is True and bool(' ') and bool('0'))
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ================================================================ 02 fill in
def fill_in():
    items = [
        ('The three kinds of flow of control are sequential, conditional and ____.', 'iterative', 'E', '9.1'),
        ('A statement made of a header line and a block is a ____ statement.', 'compound', 'E', '9.1'),
        ('An assignment such as `x = 5` is a ____ statement.', 'simple', 'E', '9.1'),
        ('An `if` statement may have many `elif` parts but at most ____ `else`, and it comes last.', 'one', 'E', '9.5'),
        ('The lines under a header that belong to it are called its ____ (or suite).', 'block (body)', 'E', '9.2'),
        ('PEP 8 asks for ____ spaces for each level of indentation.', 'four', 'E', '9.2'),
        ('The statement that does nothing is ____.', '`pass`', 'E', '9.2'),
        ('A block with only a comment stops with "expected an ____ block".', 'indented', 'M', '9.2'),
        ('Mixing tabs and spaces in a block gives a ____.', '`TabError`', 'M', '9.2'),
        ('A line indented with no header above it gives "IndentationError: ____ indent".', 'unexpected', 'M', '9.2'),
        ('`if` runs its block only when the condition counts as ____.', 'true', 'E', '9.3'),
        ('In a flowchart, a decision is drawn as a ____.', 'diamond', 'E', '9.3'),
        ('A decision box has two arrows, labelled ____ and ____.', 'Yes, No', 'E', '9.3'),
        ('`else` has ____ condition of its own.', 'no', 'E', '9.4'),
        ('In an `if`–`else`, exactly ____ of the two blocks runs.', 'one', 'E', '9.4'),
        ('`n % 2 == 0` is `True` when `n` is ____.', 'even', 'E', '9.4'),
        ('`elif` stands for ____.', '"else if"', 'E', '9.5'),
        ('In a chain, Python runs the block of the ____ true condition only.', 'first', 'E', '9.5'),
        ('To avoid a hidden branch, put the ____ condition first.', 'narrowest (highest)', 'M', '9.5'),
        ('An `elif` written after the `else` gives a ____.', '`SyntaxError`', 'M', '9.5'),
        ('An `if` inside the block of another `if` is a ____ `if`.', 'nested', 'E', '9.6'),
        ('In Python, an `else` belongs to the `if` it ____ with.', 'lines up', 'M', '9.6'),
        ('In C and Java, the trap of an `else` going to the nearest `if` is called the ____ `else`.', 'dangling', 'H', '9.6'),
        ('0, `None` and empty values count as ____.', 'false', 'E', '9.7'),
        ('"A number from 1 to 100, both included" is the chain ____.', '`1 <= n <= 100`', 'E', '9.7'),
        ('`if x == 1 or 2:` should be written `if x == 1 or ____:`.', '`x == 2`', 'M', '9.7'),
        ('`not (a or b)` is the same as `not a ____ not b`.', '`and`', 'M', '9.7'),
        ('A year divisible by 100 is a leap year only if it is also divisible by ____.', '400', 'M', '9.8'),
        ('A program that shows numbered choices and does what the user picks is ____-driven.', 'menu', 'E', '9.8'),
        ('A condition stored in a variable, such as `can_vote = age >= 18`, has the type ____.', '`bool`', 'M', '9.7'),
    ]
    ok(type(19 >= 18) is bool)
    body = ''
    for n, (q, a, d, s) in enumerate(items, 1):
        body += f'**Q{n}.** {q}{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, len(items))


# ================================================================ 03 true or false
def true_false():
    items = [
        ('Python marks a block with curly brackets.', False, 'Python uses indentation after a colon.', 'E', '9.2'),
        ('A block may be indented by any number of spaces, as long as all its lines use the same number.', True,
         'Python accepts any consistent number; four is the convention (PEP 8).', 'M', '9.2'),
        ('A comment is enough to fill an empty block.', False, 'Comments are skipped; use `pass`.', 'E', '9.2'),
        ('`pass` makes the program stop.', False, 'It does nothing, and the program goes on.', 'E', '9.2'),
        ('Indentation errors are found before the program starts to run.', True, 'Python checks the whole program first.', 'M', '9.2'),
        ('An `if` must always have an `else`.', False, 'A one-way `if` has no `else`.', 'E', '9.3'),
        ('The line after an `if` block, back at the header\'s level, runs whatever the condition gives.', True,
         'It is not in the block.', 'E', '9.3'),
        ('In an `if`–`else`, both blocks may run.', False, 'Exactly one runs.', 'E', '9.4'),
        ('`else` can have a condition, such as `else n > 0:`.', False, '`else:` has no condition: `SyntaxError`.', 'E', '9.4'),
        ('A `bool` variable can be the condition of an `if` by itself.', True, '`if member:` is enough; `== True` is not needed.', 'E', '9.4'),
        ('In a chain, Python checks every condition and runs every true block.', False, 'It stops at the first true one.', 'E', '9.5'),
        ('A chain can have many `elif`s but at most one `else`.', True, 'And the `else` comes last.', 'E', '9.5'),
        ('Two separate `if`s and one `if`–`elif` always print the same.', False, 'With two `if`s, both blocks can run.', 'M', '9.5'),
        ('The order of the conditions in a chain never matters.', False, 'It matters when the conditions overlap.', 'M', '9.5'),
        ('In a grade ladder from the top, `>=` gives a boundary mark to the higher grade.', True, '75 >= 75 is True, so 75 gets the upper grade.', 'M', '9.5'),
        ('A nested `if` is asked only when the flow reaches it.', True, 'It is inside a block.', 'E', '9.6'),
        ('An `else` always belongs to the nearest `if` above it.', False, 'In Python it belongs to the `if` it lines up with.', 'M', '9.6'),
        ('Every nested `if` can be written without nesting using `and` and `elif`.', True,
         'Each path through the nesting is one condition joined with `and`; it may be longer.', 'H', '9.6'),
        ('−5 counts as false in a condition.', False, 'Only 0 counts as false among numbers.', 'E', '9.7'),
        ('An empty string counts as false.', True, '`bool("")` is False.', 'E', '9.7'),
        ('A string of one space counts as false.', False, 'It is not empty.', 'M', '9.7'),
        ('`None` counts as false.', True, '`bool(None)` is False.', 'E', '9.7'),
        ('`if x == 1 or 2:` is true only when x is 1 or 2.', False, 'It is true for every x.', 'M', '9.7'),
        ('`if x = 5:` checks whether x is 5.', False, 'It is a `SyntaxError` in Python.', 'E', '9.7'),
        ('`0.1 + 0.2 == 0.3` is `True`.', False, 'Floats are approximations; it is False.', 'M', '9.7'),
        ('`5 < x < 10` means `5 < x and x < 10`.', True, 'A chain of comparisons.', 'E', '9.7'),
        ('`not (a and b)` is the same as `not a and not b`.', False, 'It is `not a or not b` (De Morgan).', 'H', '9.7'),
        ('2000 is a leap year.', True, 'Divisible by 400.', 'E', '9.8'),
        ('1900 is a leap year.', False, 'Divisible by 100 but not by 400.', 'E', '9.8'),
        ('A program to find the largest of three numbers needs at least two comparisons.', True,
         'One comparison can only compare two of the three.', 'M', '9.8'),
        ('Testing `d == 0` before `n % d` avoids `ZeroDivisionError`.', True, 'The chain stops before the `%`.', 'M', '9.8'),
        ('A menu-driven program that repeats until the user chooses Exit needs a loop.', True, 'Chapter 10.', 'E', '9.8'),
        ('`if` statements can be written inside an `else` block.', True, 'Any statement can be in a block.', 'E', '9.6'),
        ('In Java, `if (0)` is accepted, as in Python.', False, 'Java allows only `true` or `false` there.', 'H', '9.7'),
        ('Python 3.10 added a `match` statement.', True, 'Beyond the syllabus; for the exam write `if`–`elif`.', 'H', '9.5'),
    ]
    for q, v, _, _, _ in items:
        pass
    ok(bool(-5) and not bool('') and bool(' ') and not bool(None) and (0.1 + 0.2 != 0.3))
    ok(2000 % 400 == 0 and 1900 % 100 == 0 and 1900 % 400 != 0)
    ok(not all((not (a and b)) == ((not a) and (not b)) for a in (0, 1) for b in (0, 1)))
    body = ''
    for n, (q, v, why, d, s) in enumerate(items, 1):
        body += f'**Q{n}.** {q}{tag(d, s)}\n\n**Answer.** {"True" if v else "False"}. *Why:* {why}\n\n'
    return page('03-true-false.md', 'True or false', 'One mark each. Say True or False, then read the reason.', body, len(items))


# ================================================================ 04 assertion and reason
def assertion_reason():
    KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the '
           'correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.')
    items = [
        ('A block of only a comment stops the program.', 'Python skips comments when it reads a program.', 'a',
         'The block has no statement left once the comment is skipped.', 'M', '9.2'),
        ('Python finds an indentation error in line 20 even if line 1 has a bug that would stop the program.',
         'Python checks the whole program before it runs the first line.', 'a', 'Indentation is checked first.', 'M', '9.2'),
        ('In an `if`–`else`, exactly one block runs.', '`else` has no condition of its own.', 'b',
         'Both are true, but the reason exactly one runs is that the condition is either true or false.', 'M', '9.4'),
        ('`if m >= 75:` placed before `elif m >= 90:` never prints the second block.', 'Python stops at the first true condition.', 'a',
         'Every mark of 90 or more is also 75 or more.', 'M', '9.5'),
        ('Two separate `if`s can both run their blocks.', 'An `if` statement can have at most one `else`.', 'b',
         'Both true; R is about one statement, A about two statements.', 'M', '9.5'),
        ('`if x == 1 or 2:` runs its block for every value of x.', 'A non-zero number counts as true.', 'a',
         'When `x == 1` is false, `or` gives 2, which counts as true.', 'H', '9.7'),
        ('`if score:` cannot tell a score of 0 from no score (`None`).', '0 and `None` both count as false.', 'a',
         'Both make the condition false.', 'H', '9.7'),
        ('`" "` counts as false.', 'An empty string counts as false.', 'd', 'A space is not empty: `" "` counts as true.', 'M', '9.7'),
        ('An `else` belongs to the nearest `if` in Python.', 'In Python, indentation decides which `if` an `else` belongs to.', 'd',
         'A is the rule of C and Java, not of Python.', 'M', '9.6'),
        ('1900 is not a leap year.', 'A year divisible by 100 is a leap year only if it is divisible by 400.', 'a',
         '1900 is divisible by 100 but not by 400.', 'E', '9.8'),
        ('`if x = 5:` is legal in Python.', '`=` assigns a value.', 'd', 'Python gives a `SyntaxError`; R is true.', 'M', '9.7'),
        ('`elif` needs no upper limit, as in `elif per >= 75:` after `if per >= 90:`.',
         'An `elif` is asked only when every condition above it was false.', 'a', 'So per is already below 90 there.', 'M', '9.5'),
    ]
    ok(all(per < 90 for per in range(0, 101) if not per >= 90))
    body = f'*For every question choose:* {KEY}\n\n'
    for n, (a, r, k, why, d, s) in enumerate(items, 1):
        body += f'**Q{n}.** **Assertion (A):** {a} **Reason (R):** {r}{tag(d, s)}\n\n**Answer.** ({k}). *Why:* {why}\n\n'
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(items))


# ================================================================ 05 short answer
def short_answer():
    items = [
        ('What is a compound statement? Give two examples.', '2', 'A statement made of a header line ending in a colon and a '
         'block under it. Examples: `if` and `while` (also `for`, `if`–`else`).', 'E', '9.1'),
        ('Name the three kinds of flow of control and give the Python statement for each.', '2',
         'Sequential: lines one after another; conditional: `if`; iterative: `while` and `for`.', 'E', '9.1'),
        ('Why is indentation part of the Python language and not only a matter of style?', '2', 'Python has no brackets for '
         'blocks: the indentation alone says which lines belong to a header. The same lines with different spaces are a '
         'different program.', 'M', '9.2'),
        ('Write the four indentation errors Python can give.', '2', '"expected an indented block", "unexpected indent", '
         '"unindent does not match any outer indentation level", and `TabError` (tabs and spaces mixed).', 'M', '9.2'),
        ('When is `pass` useful? Give an example.', '2', 'When a block is needed but has nothing to do yet: `if bill > 5000:` '
         'with `pass` in its block, to be written later.', 'E', '9.2'),
        ('Draw the flowchart symbol for a decision and say what its two arrows mean.', '2', 'A diamond with the condition '
         'inside; one arrow labelled Yes (condition true), one labelled No (false).', 'E', '9.3'),
        ('What is the difference between `if` and `if`–`else`?', '2', '`if` runs its block or skips it (one way); `if`–`else` '
         'always runs exactly one of two blocks (two ways).', 'E', '9.4'),
        ('Why do we not write `if member == True:`?', '2', '`member` is already `True` or `False`, so it is itself the '
         'condition: `if member:` says the same, more simply.', 'M', '9.4'),
        ('Differentiate between `elif` and a second `if`.', '2', '`elif` is part of one chain and is asked only when the '
         'conditions above it were false, so at most one block of the chain runs. A second `if` is a new statement: it is '
         'always asked, so both blocks can run.', 'M', '9.5'),
        ('Why does the order of conditions matter in an `elif` chain? Give an example.', '3', 'Python runs only the first '
         'true block. If a wide condition (`m >= 50`) comes before a narrow one (`m >= 90`), the narrow block can never '
         'run: 95 gets the wide answer.', 'M', '9.5'),
        ('A table says "60 to 75: C, 75 to 90: B". What must you decide before writing the program?', '2', 'Which grade gets '
         'exactly 75 (it is in both slabs). Then choose `>=` or `>` for that boundary.', 'M', '9.5'),
        ('What is a nested `if`? When is it useful?', '2', 'An `if` inside the block of another `if`, `elif` or `else`. It is '
         'useful when a question makes sense only after another has been answered, such as the bill of a member.', 'E', '9.6'),
        ('How does Python decide which `if` an `else` belongs to?', '2', 'By indentation: the `else` belongs to the `if` at '
         'its own level, the one it lines up with.', 'E', '9.6'),
        ('Rewrite without nesting: `if a > 0:` / `    if b > 0:` / `        print("both")`.', '2',
         '`if a > 0 and b > 0:` with `print("both")` in its block.', 'E', '9.6'),
        ('List the values that count as false in a condition.', '2', '`False`, 0 (and 0.0), `None`, and empty values such as '
         '`""` and `[]`. Everything else counts as true.', 'E', '9.7'),
        ('Why is `if x == 1 or 2:` wrong? Correct it.', '2', 'It means `(x == 1) or 2`, and 2 counts as true, so the block '
         'always runs. Correct: `if x == 1 or x == 2:`.', 'M', '9.7'),
        ('Write a condition that is true when `n` is a two-digit positive number.', '1', '`10 <= n <= 99`.', 'E', '9.7'),
        ('Write a condition that is true when `ch` is a vowel (small letters only).', '1',
         '`ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u"` (or `ch in "aeiou"`, section 8.6).', 'E', '9.7'),
        ('Write a condition that is true when `y` is a leap year, in one line.', '2',
         '`y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)`.', 'M', '9.8'),
        ('Why must a divisibility program test `d == 0` first?', '2', '`n % 0` stops the program with `ZeroDivisionError`; '
         'testing 0 first means the `%` is never reached for 0.', 'M', '9.8'),
        ('Why should `big` start at the first number, not at 0, in the largest-of-three program?', '2', 'If all three numbers '
         'are negative, none is above 0, and the program would wrongly print 0.', 'M', '9.8'),
        ('What does "test every branch" mean?', '2', 'Choose inputs so that each way through the flowchart is taken at least '
         'once, and test each boundary and a value just below it.', 'M', '9.7'),
        ('Give one reason to store a long condition in a named variable.', '1', 'The `if` then reads like the rule: '
         '`if can_vote:` says what `age >= 18 and has_id` means.', 'E', '9.7'),
        ('What is a menu-driven program?', '1', 'A program that shows numbered choices (a menu) and does what the user picks.', 'E', '9.8'),
        ('How does Python\'s way of marking blocks differ from C and Java?', '2', 'C and Java mark a block with curly '
         'brackets and put the condition in round brackets; Python uses a colon and indentation.', 'M', '9.2'),
    ]
    ok(all((y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)) == (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) for y in range(1, 3000)))
    body = ''
    for n, (q, m, a, d, s) in enumerate(items, 1):
        body += f'**Q{n}.** {q} [{m}]{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('05-short-answer.md', 'Short-answer questions', 'One to three marks each.', body, len(items))


# ================================================================ 06 long answer
LONG = [
    ('Explain the three forms of the `if` statement with the syntax and an example of each. [5]', 'E', '9.3–9.5',
     'n = -4\nif n < 0:\n    n = -n\nprint(n)\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")\nif n > 10:\n    print("large")\nelif n > 0:\n    print("small")\nelse:\n    print("zero")\n',
     '**`if`** runs a block only when its condition is true (lines 2–3: −4 becomes 4). **`if`–`else`** runs exactly one of two '
     'blocks (lines 5–8). **`if`–`elif`–`else`** asks the conditions from the top and runs the block of the first true one '
     '(lines 9–14); `else` catches the rest.'),
    ('A shop gives a discount of 15% on a bill of ₹10000 or more, 10% on ₹5000 or more, 5% on ₹2000 or more, and none '
     'below. Write a program that reads the bill and prints the discount and the amount to pay. [4]', 'M', '9.5',
     'bill = float(input("Bill: "))\nif bill >= 10000:\n    rate = 15\nelif bill >= 5000:\n    rate = 10\nelif bill >= 2000:\n    rate = 5\nelse:\n    rate = 0\ndiscount = bill * rate / 100\nprint("Discount:", discount)\nprint("To pay:", bill - discount)\n',
     'A chain from the highest slab down; it decides only `rate`, and the formula is written once after it (habit 4).'),
    ('A weather app shows a word for the temperature in °C: below 0 "Freezing", below 16 "Cold", up to 30 "Pleasant", and '
     'above 30 "Hot". Write a program that reads the temperature and prints the word. [4]', 'M', '9.5',
     't = float(input("Temperature: "))\nif t < 0:\n    print("Freezing")\nelif t < 16:\n    print("Cold")\nelif t <= 30:\n    print("Pleasant")\nelse:\n    print("Hot")\n',
     'A chain from the lowest range up; each `elif` is asked only when the lines above said No, so it needs no lower limit. '
     '"Up to 30" includes 30, so the test is `<=`.'),
    ('Write a program that reads a year and a month number (1–12) and prints the number of days in that month. [5]', 'H', '9.5, 9.6',
     'y = int(input("Year: "))\nm = int(input("Month (1-12): "))\nif m == 2:\n    if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):\n        print(29)\n    else:\n        print(28)\nelif m == 4 or m == 6 or m == 9 or m == 11:\n    print(30)\nelif 1 <= m <= 12:\n    print(31)\nelse:\n    print("Not a month")\n',
     'February needs the leap-year test, nested inside its branch; the 30-day months are listed with `or`; every other '
     'month from 1 to 12 has 31 days, and the `else` catches 0, 13 and so on.'),
    ('Write a program that reads a number and prints whether it is a positive even number, a positive odd number, zero, '
     'or negative. Use a nested `if`, then write it again without nesting. [5]', 'M', '9.6',
     'n = int(input("n: "))\nif n > 0:\n    if n % 2 == 0:\n        print("positive even")\n    else:\n        print("positive odd")\nelif n == 0:\n    print("zero")\nelse:\n    print("negative")\n',
     'Without nesting: `if n > 0 and n % 2 == 0:` positive even; `elif n > 0:` positive odd; `elif n == 0:` zero; `else:` '
     'negative. Both give the same output for every number.'),
    ('A cinema charges ₹100 for children below 12, ₹250 for adults, and ₹150 for people of 60 or more; on Tuesdays every '
     'ticket is ₹50 less. Write a program that reads the age and the day and prints the price. [4]', 'M', '9.5',
     'age = int(input("Age: "))\nday = input("Day: ")\nif age < 12:\n    price = 100\nelif age >= 60:\n    price = 150\nelse:\n    price = 250\nif day == "Tuesday":\n    price = price - 50\nprint("Price:", price)\n',
     'Two separate decisions on purpose: the age chain sets the price, then a second, independent `if` lowers it on Tuesdays.'),
    ('Explain with an example why the order of conditions matters in an `if`–`elif` chain, and how to choose the right '
     'order. [3]', 'M', '9.5',
     'm = 95\nif m >= 40:\n    print("Pass")\nelif m >= 90:\n    print("Distinction")\n',
     'This prints Pass for 95: `m >= 40` is true first, so the distinction line can never run. When one range lies inside '
     'another, test the narrower (higher) one first: `if m >= 90:` then `elif m >= 40:`.'),
    ('Write a program that reads a character and prints whether it is a vowel, a consonant, or not a letter (small and '
     'capital letters). [4]', 'M', '9.7',
     'ch = input("Character: ")\nif ch in "aeiouAEIOU":\n    print("Vowel")\nelif "a" <= ch <= "z" or "A" <= ch <= "Z":\n    print("Consonant")\nelse:\n    print("Not a letter")\n',
     'The vowels are tested first with `in` (section 8.6); every other letter is a consonant. (This program expects one '
     'character: `in` would also accept "ae".)'),
]
LONG_INPUTS = [[], [['12500'], ['7000'], ['1500']], [['-3'], ['10'], ['30'], ['30.5']],
               [['2024', '2'], ['1900', '2'], ['2026', '4'], ['2026', '13']], [['8'], ['7'], ['0'], ['-3']],
               [['10', 'Monday'], ['30', 'Tuesday'], ['65', 'Friday']], [], [['e'], ['K'], ['7']]]


def long_answer():
    body = ''
    for n, ((q, d, s, src, why), ins) in enumerate(zip(LONG, LONG_INPUTS), 1):
        body += f'**Q{n}.** {q}{tag(d, s)}\n\n**Answer.**\n\n' + code(src)
        if ins:
            body += '\n*Runs:* ' + '; '.join(f'{", ".join(t)} → ' + ' / '.join(f'`{x}`' for x in outlines(src, t)) for t in ins) + '.\n\n'
        else:
            body += '\n*Output:* ' + ' / '.join(f'`{x}`' for x in outlines(src)) + '.\n\n'
        body += why + '\n\n'
    # the nested and flat forms of Q5 agree
    flat = 'n = int(input())\nif n > 0 and n % 2 == 0:\n    print("positive even")\nelif n > 0:\n    print("positive odd")\nelif n == 0:\n    print("zero")\nelse:\n    print("negative")\n'
    for v in range(-5, 12):
        ok(outlines(LONG[4][3], [str(v)]) == outlines(flat, [str(v)]))
    ok(outlines(LONG[3][3], ['2024', '2']) == ['29'] and outlines(LONG[3][3], ['1900', '2']) == ['28'])
    return page('06-long-answer.md', 'Long-answer questions', 'Three to five marks each. Every program was run on the inputs shown.', body, len(LONG))


# ================================================================ 07 case studies
def case_study():
    cases = [
        ('**The parking app.** A mall\'s parking app charges ₹30 for the first 2 hours, then ₹20 for each further hour, with '
         'a cap of ₹150 for the day. (a) Write the program for whole hours. (b) What does it charge for 1, 5 and 12 hours? '
         '(c) Which condition must come first if parking is free for 15 minutes or less (0 hours)?', 'M', '9.5',
         'hours = int(input("Hours: "))\nif hours == 0:\n    fee = 0\nelif hours <= 2:\n    fee = 30\nelse:\n    fee = 30 + (hours - 2) * 20\nif fee > 150:\n    fee = 150\nprint("Fee:", fee)\n',
         [['1'], ['5'], ['12'], ['0']], '(b) as run above. (c) `hours == 0` first: it is also `<= 2`, so it would be hidden '
         'below that line. The cap is a separate `if` after the chain.'),
        ('**The exam result.** A student passes if every one of three marks is 33 or more; with a pass, the division is '
         'first for an average of 60 or more, second for 45 or more, third otherwise. Write the program and run it for '
         '70, 65, 80 and for 70, 30, 90.', 'M', '9.6',
         'a = int(input("Mark 1: "))\nb = int(input("Mark 2: "))\nc = int(input("Mark 3: "))\nif a >= 33 and b >= 33 and c >= 33:\n    avg = (a + b + c) / 3\n    if avg >= 60:\n        print("Pass, first division")\n    elif avg >= 45:\n        print("Pass, second division")\n    else:\n        print("Pass, third division")\nelse:\n    print("Fail")\n',
         [['70', '65', '80'], ['70', '30', '90'], ['50', '45', '40']], 'The division is asked only for a pass: a nested chain '
         'inside the `if` block. The average 71.67 of the first student is first division.'),
        ('**The smart thermostat.** A thermostat reads the room temperature: below 18 it turns the heater on, above 26 the '
         'cooler on, otherwise both off. (a) Write it. (b) A developer wrote two `if`s, `if t < 18:` heater, `if t > 26:` '
         'cooler, with no `else`. What goes wrong?', 'E', '9.5',
         't = float(input("Temperature: "))\nif t < 18:\n    print("Heater on")\nelif t > 26:\n    print("Cooler on")\nelse:\n    print("Both off")\n',
         [['15'], ['30'], ['22']], '(b) Nothing is printed between 18 and 26: no branch says "both off". Two `if`s here can '
         'never both run, but the missing `else` loses the third case.'),
        ('**The online order.** An app ships free when the order is ₹499 or more, or when the customer is a member; '
         'otherwise shipping is ₹40. (a) Write the condition. (b) Fill the table for (member, order): (True, 200), '
         '(False, 600), (False, 300).', 'E', '9.4',
         'member = False\norder = 300\nif member or order >= 499:\n    ship = 0\nelse:\n    ship = 40\nprint("Shipping:", ship)\n',
         None, '(b) True, 200 → 0 (member); False, 600 → 0 (large order); False, 300 → 40. `or` needs only one true side.'),
        ('**The ticket booth.** A water park lets in children under 12 only with an adult. Write a program that reads the '
         'age and whether an adult is present (y/n), and prints "Allowed" or "Not allowed".', 'E', '9.6',
         'age = int(input("Age: "))\nadult = input("Adult with you? (y/n): ")\nif age >= 12 or adult == "y":\n    print("Allowed")\nelse:\n    print("Not allowed")\n',
         [['10', 'n'], ['10', 'y'], ['15', 'n']], 'The rule "under 12 only with an adult" turns round into "allowed when 12 or '
         'older, or with an adult".'),
        ('**The password check.** A form accepts a password only if it is at least 8 characters long and is not the same '
         'as the user name. Write the check with `len()` (section 7.8) and print a different message for each problem.', 'M', '9.5',
         'user = input("User name: ")\npwd = input("Password: ")\nif len(pwd) < 8:\n    print("Too short")\nelif pwd == user:\n    print("Must differ from the user name")\nelse:\n    print("Accepted")\n',
         [['alice', 'abc'], ['alicesmith', 'alicesmith'], ['alice', 'sunflower9']], 'One problem is reported at a time, the '
         'first that is found; the `else` is the only way to "Accepted".'),
    ]
    body = ''
    for n, (q, d, s, src, ins, why) in enumerate(cases, 1):
        body += f'**Case {n}.** {q}{tag(d, s)}\n\n**Answer.**\n\n' + code(src)
        if ins:
            body += '\n*Runs:* ' + '; '.join(f'{", ".join(t)} → ' + ' / '.join(f'`{x}`' for x in outlines(src, t)) for t in ins) + '.\n\n'
        else:
            for m, o, want in [(True, 200, 0), (False, 600, 0), (False, 300, 40)]:
                ok(outlines(src.replace('member = False', f'member = {m}').replace('order = 300', f'order = {o}')) == [f'Shipping: {want}'])
        body += why + '\n\n'
    ok(outlines(cases[0][3], ['12']) == ['Fee: 150'] and outlines(cases[0][3], ['5']) == ['Fee: 90'])
    return page('07-case-study.md', 'Case studies', 'Four to five marks each.', body, len(cases))


# ================================================================ 08 predict the output (generated)
def predict():
    R = random.Random(909)
    body, n = '', 0

    def item(src, why, d, s):
        nonlocal body, n
        o = outlines(src)
        n += 1
        body += f'**Q{n}.**{tag(d, s)}\n\n' + code(src) + '\n**Answer.** ' + (' / '.join(f'`{x}`' for x in o) if o else 'Nothing is printed.') + f' *Why:* {why}\n\n'

    body += '## One decision\n\n'
    for x, k in [(7, 7), (12, 10), (-3, 0), (0, 0), (5, 6), (10, 10)]:
        src = f'x = {x}\nif x > {k}:\n    print("above")\nprint("end")\n'
        item(src, f'`{x} > {k}` is {x > k}' + (', so line 3 runs.' if x > k else ', so line 3 is skipped; line 4 is not in the block.'), 'E', '9.3')
    for x in [8, 15, -4, 0]:
        src = f'x = {x}\nif x % 4 == 0:\n    print(x, "fits")\nelse:\n    print(x, "does not fit")\n'
        item(src, f'`{x} % 4` is {x % 4}.', 'E', '9.4')
    body += '## Chains\n\n'
    for _ in range(10):
        v = R.randint(-20, 120)
        a, b, c = sorted(R.sample(range(10, 100, 5), 3), reverse=True)
        src = f'v = {v}\nif v >= {a}:\n    print("high")\nelif v >= {b}:\n    print("middle")\nelif v >= {c}:\n    print("low")\nelse:\n    print("none")\n'
        first = next((i for i, t in enumerate([a, b, c]) if v >= t), None)
        why = (f'`{v} >= {[a, b, c][first]}` is the first true condition' if first is not None else 'All three conditions are false, so `else` runs') + '.'
        item(src, why, 'E', '9.5')
    for v in [95, 70, 30]:
        src = f'm = {v}\nif m > 50:\n    print("pass")\nif m > 90:\n    print("top")\nelse:\n    print("not top")\n'
        item(src, 'Two statements: the first `if` stands alone; the `else` belongs to the second `if`.', 'M', '9.5')
    for v in [0, 5, 12, 20]:
        src = f'n = {v}\nif n > 10:\n    print("A")\nelif n > 3:\n    print("B")\nif n % 2 == 0:\n    print("C")\n'
        item(src, 'Lines 2–5 are one chain (at most one of A, B); line 6 is a new `if`.', 'M', '9.5')
    body += '## Nested ifs\n\n'
    for a, b in [(3, 4), (3, -4), (-3, 4), (-3, -4)]:
        src = f'a, b = {a}, {b}\nif a > 0:\n    if b > 0:\n        print("both")\n    else:\n        print("a only")\nelse:\n    print("not a")\n'
        item(src, 'The inner `if` is asked only when `a > 0`.', 'M', '9.6')
    for a, b in [(3, 4), (3, -4), (-3, 4)]:
        src = f'a, b = {a}, {b}\nif a > 0:\n    if b > 0:\n        print("both")\nelse:\n    print("not a")\nprint("done")\n'
        item(src, 'The `else` lines up with the outer `if`; the inner `if` has no `else`.', 'H', '9.6')
    body += '## Truth values and conditions\n\n'
    for val in ['0', '-1', '""', '" "', 'None', '[]', '[0]', '0.0']:
        src = f'x = {val}\nif x:\n    print("true")\nelse:\n    print("false")\n'
        item(src, f'`bool({val})` is {bool(eval(val))}.', 'M', '9.7')
    for x in [1, 2, 5]:
        src = f'x = {x}\nif x == 1 or 2:\n    print("one or two")\nelse:\n    print("other")\n'
        item(src, '`x == 1 or 2` is true for every x: `2` counts as true.', 'H', '9.7')
    for x in [7, 3, 20]:
        src = f'x = {x}\nif 5 < x < 10:\n    print("inside")\nelif x < 5 and x > 15:\n    print("never")\nelse:\n    print("outside")\n'
        item(src, 'Line 4 can never be true: no number is below 5 and above 15.', 'M', '9.7')
    for age, card in [(19, True), (19, False), (15, True)]:
        src = f'age, card = {age}, {card}\ncan_vote = age >= 18 and card\nif not can_vote:\n    print("cannot vote")\nelse:\n    print("can vote")\n'
        item(src, '`can_vote` is a bool; `not` turns it round.', 'M', '9.7')
    for s in ['"apple"', '"Apple"', '"5"']:
        src = f's = {s}\nif s < "b":\n    print("before b")\nelse:\n    print("b or after")\n'
        item(src, 'Strings compare by character codes: capitals and digits come before small letters.', 'H', '9.7')
    return page('08-predict-the-output.md', 'Predict the output', 'One or two marks each. Write the output, then check.', body, n)


# ================================================================ 09 find the error
def find_error():
    items = [
        ('x = 10\nif x > 5\n    print("big")\n', 'The colon after the condition is missing: `if x > 5:`.', 'E'),
        ('x = 10\nif x = 10:\n    print("ten")\n', '`=` assigns; compare with `==`: `if x == 10:`.', 'E'),
        ('x = 10\nif x > 5:\nprint("big")\n', 'The block is not indented: indent line 3 by four spaces.', 'E'),
        ('x = 10\n    print(x)\n', 'Line 2 is indented with no header above it: move it to the left edge.', 'E'),
        ('x = 10\nif x > 5:\n    print("big")\n  print("really")\n', 'Line 4 is two spaces in, a level that was never used: four spaces, like line 3.', 'M'),
        ('x = 10\nif x > 5:\n    print("big")\nelse x <= 5:\n    print("small")\n', '`else` takes no condition: `else:`.', 'E'),
        ('x = 10\nif x > 5:\n    print("big")\nelse:\n    print("small")\nelif x == 5:\n    print("five")\n', 'An `elif` after the `else`: move it above the `else`.', 'M'),
        ('x = 10\nif x > 5:\n    print("big")\nelse if x == 5:\n    print("five")\n', 'Python writes `elif`, not `else if` on one line.', 'M'),
        ('x = 10\nIf x > 5:\n    print("big")\n', 'Keywords are in small letters: `if`, not `If`.', 'E'),
        ('x = 10\nif x > 5:\n    print("big")\nElse:\n    print("small")\n', '`else` is in small letters.', 'E'),
        ('x = 10\nif x > 5:\n    print("big")\nelif:\n    print("small")\n', '`elif` needs a condition; with no condition, write `else:`.', 'M'),
        ('x = 10\nif (x > 5):\n    print("big")\nelse\n    print("small")\n', 'The colon after `else` is missing. (The brackets round the condition are allowed.)', 'M'),
        ('x = 10\nif x > 5:\n    # to do\nprint("end")\n', 'A block of only a comment is empty: write `pass` under the comment.', 'M'),
        ('x = 10\nif x > 5:\nelse:\n    print("small")\n', 'The `if` block is empty: put a statement (or `pass`) in it.', 'M'),
        ('x = 10\nif x > 5 and < 20:\n    print("middle")\n', 'Each side of `and` must be a whole comparison: `x > 5 and x < 20`, or `5 < x < 20`.', 'M'),
        ('x = 10\nif x => 5:\n    print("big")\n', 'The operator is `>=`, with the `=` second.', 'E'),
        ('x = 10\nif x > 5:\n    print("big")\n    else:\n        print("small")\n', 'The `else` must line up with its `if`, at the left edge.', 'M'),
        ('name = "Alice"\nif name == Alice:\n    print("hi")\n', '`Alice` without quotes is a name that does not exist: `"Alice"`.', 'E'),
        ('age = input("Age: ")\nif age >= 18:\n    print("adult")\n', '`input()` gives a string: `int(input("Age: "))`.', 'M'),
        ('n = 7\nif n % 2 == 0:\n    print("even")\nelse:\nprint("odd")\n', 'The `else` block is not indented.', 'E'),
        ('a, b = 5, 0\nif a % b == 0:\n    print("divisible")\n', 'Dividing by 0: test `b == 0` (or `b != 0 and …`) before the `%`.', 'M'),
        ('x = 10\nif x > 5:\n\tprint("big")\n    print("really")\n', 'A tab in line 3 and spaces in line 4: use four spaces in both.', 'H'),
        ('x = 10\nif x > 5 print("big")\n', 'The colon is missing: `if x > 5: print("big")` (one line is allowed for a one-statement block).', 'M'),
        ('x = 10\nif x > 5:\n    print("big")\nelse:\n    print("small")\nelse:\n    print("other")\n', 'Two `else`s: an `if` statement has at most one.', 'M'),
        ('score = 75\nif score > 90:\n    grade = "A"\nelif score > 60:\n    grade = "B"\nprint(grade)\n',
         'For 50, no branch sets `grade`, and line 6 stops with `NameError`; add `else: grade = "C"` (habit 1).', 'H'),
    ]
    body = ''
    n_err = 0
    for n, (src, cure, d) in enumerate(items, 1):
        if n == 25:
            o, e = run_script(src.replace('score = 75', 'score = 50'))
            msg = e
            ok(e.startswith('NameError'), e)
            shown = src.replace('score = 75', 'score = 50')
        else:
            o, e = run_script(src)
            ok(e != '', (src, o))
            msg = e
            shown = src
        n_err += 1
        body += (f'**Q{n}.** Find the error and correct it.{tag(d, "9.2–9.8")}\n\n' + code(shown.replace('\t', '→   ')) +
                 f'\n**Answer.** {cure} *Python says:* `{msg}`\n\n')
    body = body.replace('Find the error and correct it. *(H · 9.2–9.8)*\n\n```python\nx = 10\nif x > 5:\n→', 'Find the error and correct it (→ is a tab). *(H · 9.2–9.8)*\n\n```python\nx = 10\nif x > 5:\n→')
    return page('09-find-the-error.md', 'Find the error', 'Two marks each. Every message was made by running the program.', body, len(items))


# ================================================================ 10 write the program
WRITE = [
    ('Read a number and print "Positive" if it is above 0.', 'n = float(input("n: "))\nif n > 0:\n    print("Positive")\n', [['5'], ['-2']], 'E', '9.3'),
    ('Read the price and the quantity; print the total, with a ₹50 handling charge only if the total is below ₹500.',
     'price = float(input("Price: "))\nqty = int(input("Quantity: "))\ntotal = price * qty\nif total < 500:\n    total = total + 50\nprint("Total:", total)\n',
     [['120', '3'], ['200', '3']], 'E', '9.3'),
    ('Read two numbers and print the smaller one.', 'a = float(input("a: "))\nb = float(input("b: "))\nif a < b:\n    print("Smaller:", a)\nelse:\n    print("Smaller:", b)\n',
     [['4', '9'], ['9', '4']], 'E', '9.4'),
    ('Read a whole number and print whether it is a multiple of 5.', 'n = int(input("n: "))\nif n % 5 == 0:\n    print(n, "is a multiple of 5")\nelse:\n    print(n, "is not a multiple of 5")\n',
     [['35'], ['36']], 'E', '9.4'),
    ('Read a whole number and print whether its last digit is 7.', 'n = int(input("n: "))\nif n % 10 == 7:\n    print("Ends in 7")\nelse:\n    print("Does not end in 7")\n',
     [['157'], ['170']], 'E', '9.4'),
    ('Read a temperature in °C and print "Freezing" (below 0), "Cold" (below 15), "Pleasant" (below 30) or "Hot".',
     't = float(input("Temperature: "))\nif t < 0:\n    print("Freezing")\nelif t < 15:\n    print("Cold")\nelif t < 30:\n    print("Pleasant")\nelse:\n    print("Hot")\n',
     [['-2'], ['10'], ['25'], ['38']], 'E', '9.5'),
    ('Read the marks (out of 100) and print the grade: A1 for 91 and above, A2 for 81–90, B1 for 71–80, B2 for 61–70, C for 33–60, and E below 33.',
     'm = int(input("Marks: "))\nif m >= 91:\n    print("A1")\nelif m >= 81:\n    print("A2")\nelif m >= 71:\n    print("B1")\nelif m >= 61:\n    print("B2")\nelif m >= 33:\n    print("C")\nelse:\n    print("E")\n',
     [['95'], ['81'], ['70'], ['33'], ['32']], 'M', '9.5'),
    ('Read a day number (1–7) and print the day of the week (1 is Monday); print "Invalid" for any other number.',
     'd = int(input("Day number: "))\nif d == 1:\n    print("Monday")\nelif d == 2:\n    print("Tuesday")\nelif d == 3:\n    print("Wednesday")\nelif d == 4:\n    print("Thursday")\nelif d == 5:\n    print("Friday")\nelif d == 6:\n    print("Saturday")\nelif d == 7:\n    print("Sunday")\nelse:\n    print("Invalid")\n',
     [['3'], ['7'], ['9']], 'E', '9.5'),
    ('Read three numbers and print the smallest.', 'a = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\nsmall = a\nif b < small:\n    small = b\nif c < small:\n    small = c\nprint("Smallest:", small)\n',
     [['4', '-2', '9'], ['5', '5', '6']], 'M', '9.8'),
    ('Read three numbers and print the middle one (the one neither largest nor smallest).',
     'a = float(input("a: "))\nb = float(input("b: "))\nc = float(input("c: "))\nif a <= b <= c or c <= b <= a:\n    print("Middle:", b)\nelif b <= a <= c or c <= a <= b:\n    print("Middle:", a)\nelse:\n    print("Middle:", c)\n',
     [['9', '4', '7'], ['1', '2', '3'], ['5', '9', '1']], 'H', '9.8'),
    ('Read a year and print whether it is a leap year, using one condition.', 'y = int(input("Year: "))\nif y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):\n    print("Leap year")\nelse:\n    print("Not a leap year")\n',
     [['2024'], ['2100'], ['2000']], 'M', '9.8'),
    ('Read a whole number and print whether it is divisible by 3, by 7, by both or by neither.',
     'n = int(input("n: "))\nif n % 3 == 0 and n % 7 == 0:\n    print("Both")\nelif n % 3 == 0:\n    print("By 3")\nelif n % 7 == 0:\n    print("By 7")\nelse:\n    print("Neither")\n',
     [['21'], ['9'], ['14'], ['10']], 'M', '9.5'),
    ('Read the coordinates x and y of a point and print its quadrant (I to IV), or "On an axis".',
     'x = float(input("x: "))\ny = float(input("y: "))\nif x == 0 or y == 0:\n    print("On an axis")\nelif x > 0 and y > 0:\n    print("Quadrant I")\nelif x < 0 and y > 0:\n    print("Quadrant II")\nelif x < 0:\n    print("Quadrant III")\nelse:\n    print("Quadrant IV")\n',
     [['3', '4'], ['-3', '4'], ['-3', '-4'], ['3', '-4'], ['0', '5']], 'M', '9.5'),
    ('Read a salary; tax is 0 up to ₹3 lakh, 5% of the part above ₹3 lakh up to ₹7 lakh, and ₹20000 plus 10% of the part above ₹7 lakh. Print the tax.',
     's = float(input("Salary: "))\nif s <= 300000:\n    tax = 0\nelif s <= 700000:\n    tax = (s - 300000) * 5 / 100\nelse:\n    tax = 20000 + (s - 700000) * 10 / 100\nprint("Tax:", tax)\n',
     [['250000'], ['500000'], ['900000']], 'M', '9.5'),
    ('Read the amount spent at a store and whether the customer has a coupon (y/n). A customer with a coupon gets ₹100 off a bill of ₹1000 or more; print the amount to pay.',
     'amount = float(input("Amount: "))\ncoupon = input("Coupon? (y/n): ")\nif coupon == "y" and amount >= 1000:\n    amount = amount - 100\nprint("Pay:", amount)\n',
     [['1500', 'y'], ['1500', 'n'], ['800', 'y']], 'E', '9.3'),
    ('Read a character and print "Digit" if it is a digit, otherwise "Not a digit".', 'ch = input("Character: ")\nif "0" <= ch <= "9":\n    print("Digit")\nelse:\n    print("Not a digit")\n',
     [['7'], ['x']], 'E', '9.7'),
    ('Read the number of units of mobile data used (in GB) and print the plan to recommend: up to 1.5 "Basic", up to 3 "Regular", above 3 "Unlimited".',
     'gb = float(input("GB per day: "))\nif gb <= 1.5:\n    print("Basic")\nelif gb <= 3:\n    print("Regular")\nelse:\n    print("Unlimited")\n',
     [['1'], ['2.5'], ['4']], 'E', '9.5'),
    ('Read a number and print its absolute value without using `abs()`, using `if`–`else`.', 'n = float(input("n: "))\nif n < 0:\n    print(-n)\nelse:\n    print(n)\n',
     [['-6.5'], ['3']], 'E', '9.4'),
    ('Read the lengths of the sides of a rectangle and print "Square" if they are equal, else "Rectangle", and the area in either case.',
     'l = float(input("Length: "))\nb = float(input("Breadth: "))\nif l == b:\n    print("Square")\nelse:\n    print("Rectangle")\nprint("Area:", l * b)\n',
     [['4', '4'], ['4', '6']], 'E', '9.4'),
    ('Read a person\'s age and print the ticket type for a metro: under 5 "Free", under 18 "Student", 60 and over "Senior", else "Regular".',
     'age = int(input("Age: "))\nif age < 5:\n    print("Free")\nelif age < 18:\n    print("Student")\nelif age >= 60:\n    print("Senior")\nelse:\n    print("Regular")\n',
     [['3'], ['12'], ['70'], ['30']], 'E', '9.5'),
]


def write_code():
    body = ''
    for n, (q, src, ins, d, s) in enumerate(WRITE, 1):
        runs = '; '.join(f'{", ".join(t)} → ' + ' / '.join(f'`{x}`' for x in outlines(src, t)) for t in ins)
        body += f'**Q{n}.** {q}{tag(d, s)}\n\n**Answer.**\n\n' + code(src) + f'\n*Runs:* {runs}.\n\n'
    ok(outlines(WRITE[9][1], ['5', '9', '1']) == ['Middle: 5.0'])
    ok(outlines(WRITE[13][1], ['900000']) == ['Tax: 40000.0'])
    return page('10-write-the-program.md', 'Write the program', 'Two to four marks each. Each answer was run on the inputs shown.', body, len(WRITE))


# ================================================================ 11 draw the flowchart (answers drawn)
def draw_flow():
    L, out, proc = F.ladder2, F.out, F.proc
    qs = []
    al = L('c09-dq-1', ['n'], 'Input n', [('Is n % 5\n== 0?', 'n % 5 == 0', out('Print:\nmultiple of 5', "'multiple of 5'", 1.2))],
           out('Print: not a\nmultiple', "'not a multiple'", 1.2), [])
    qs.append(('Draw the flowchart: read a whole number and print whether it is a multiple of 5.', al,
               'n = int(input())\nif n % 5 == 0:\n    print("multiple of 5")\nelse:\n    print("not a multiple")\n', {'n': 'int'},
               {2: [1], 3: [2], 4: [3], 5: [5]}, [['35'], ['12']], 'E'))
    al = L('c09-dq-2', ['t'], 'Input t', [('t < 0?', 't < 0', out('Print\nFreezing', "'Freezing'")), ('t < 15?', 't < 15', out('Print Cold', "'Cold'")),
                                          ('t < 30?', 't < 30', out('Print\nPleasant', "'Pleasant'"))], out('Print Hot', "'Hot'"), [])
    qs.append(('Draw the flowchart of the temperature program (Freezing below 0, Cold below 15, Pleasant below 30, otherwise Hot).', al,
               WRITE[5][1].replace('float(input("Temperature: "))', 'float(input())'), {'t': 'float'},
               {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]}, [['-2'], ['10'], ['25'], ['38']], 'E'))
    al = F.oneway('c09-dq-3', ['price', 'qty'], 'Input\nprice, qty', [('total\n< 500?', 'total < 500', 'process', 'total =\ntotal + 50', 'total = total + 50')],
                  ('Print total', "'Total: ' + str(total)"), first=('total =\nprice × qty', 'total = price * qty'))
    qs.append(('Draw the flowchart: read the price and quantity, add ₹50 handling only when the total is below ₹500, and print the total.', al,
               WRITE[1][1].replace('float(input("Price: "))', 'float(input())').replace('int(input("Quantity: "))', 'int(input())'),
               {'price': 'float', 'qty': 'int'}, {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6]}, [['120', '3'], ['200', '3']], 'E'))
    al = L('c09-dq-4', ['y'], 'Input y', [('y % 400 == 0 or\n(y % 4 == 0 and\ny % 100 != 0)?', 'y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)',
                                         out('Print:\nLeap year', "'Leap year'", 1.2))], out('Print: Not a\nleap year', "'Not a leap year'", 1.2), [],
           dsize=(1.85, 0.95), x2=2.75)
    qs.append(('Draw the flowchart of the leap-year test written as one condition.', al,
               WRITE[10][1].replace('int(input("Year: "))', 'int(input())'), {'y': 'int'}, {2: [1], 3: [2], 4: [3], 5: [5]},
               [['2024'], ['2100'], ['2000']], 'M'))
    al = L('c09-dq-5', ['n'], 'Input n', [('n % 3 == 0 and\nn % 7 == 0?', 'n % 3 == 0 and n % 7 == 0', out('Print Both', "'Both'")),
                                          ('n % 3\n== 0?', 'n % 3 == 0', out('Print By 3', "'By 3'")), ('n % 7\n== 0?', 'n % 7 == 0', out('Print By 7', "'By 7'"))],
           out('Print\nNeither', "'Neither'"), [], dsize=(1.3, 0.66), gap=0.84)
    qs.append(('Draw the flowchart: divisible by 3, by 7, by both or by neither.', al, WRITE[11][1].replace('int(input("n: "))', 'int(input())'),
               {'n': 'int'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]}, [['21'], ['9'], ['14'], ['10']], 'M'))
    al = F.oneway('c09-dq-6', ['a', 'b', 'c'], 'Input a, b, c',
                  [('Is b < small?', 'b < small', 'process', 'small = b', 'small = b'), ('Is c < small?', 'c < small', 'process', 'small = c', 'small = c')],
                  ('Print small', "'Smallest: ' + str(small)"), first=('small = a', 'small = a'))
    qs.append(('Draw the flowchart: the smallest of three numbers.', al,
               re.sub(r'float\(input\("[^"]*"\)\)', 'float(input())', WRITE[8][1]), {'a': 'float', 'b': 'float', 'c': 'float'},
               {2: [1, 2, 3], 3: [4], 4: [5], 5: [6], 6: [7], 7: [8], 8: [9]}, [['4', '-2', '9'], ['5', '5', '6']], 'M'))
    al = L('c09-dq-7', ['s'], 'Input s', [('s ≤ 300000?', 's <= 300000', proc('tax = 0', 'tax = 0', 1.6)),
                                          ('s ≤ 700000?', 's <= 700000', proc('tax = (s − 300000)\n× 5 / 100', 'tax = (s - 300000) * 5 / 100', 1.6))],
           proc('tax = 20000 + (s −\n700000) × 10 / 100', 'tax = 20000 + (s - 700000) * 10 / 100', 1.75), [out('Print tax', "'Tax: ' + str(tax)", 1.2)],
           dsize=(1.3, 0.6), x2=2.75)
    qs.append(('Draw the flowchart of the income-tax program.', al, WRITE[13][1].replace('float(input("Salary: "))', 'float(input())'),
               {'s': 'float'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [7], 8: [8]}, [['250000'], ['500000'], ['900000']], 'M'))
    al = L('c09-dq-8', ['age', 'adult'], 'Input\nage, adult', [('age ≥ 12 or\nadult == "y"?', 'age >= 12 or adult == "y"', out('Print\nAllowed', "'Allowed'"))],
           out('Print: Not\nallowed', "'Not allowed'"), [], dsize=(1.4, 0.7))
    qs.append(('Draw the flowchart of the water-park rule: children under 12 only with an adult.', al,
               'age = int(input())\nadult = input()\nif age >= 12 or adult == "y":\n    print("Allowed")\nelse:\n    print("Not allowed")\n',
               {'age': 'int', 'adult': 'str'}, {2: [1, 2], 3: [3], 4: [4], 5: [6]}, [['10', 'n'], ['10', 'y'], ['15', 'n']], 'E'))
    al = L('c09-dq-9', ['x', 'y'], 'Input x, y', [('x == 0 or\ny == 0?', 'x == 0 or y == 0', out('Print: On\nan axis', "'On an axis'")),
                                               ('x > 0 and\ny > 0?', 'x > 0 and y > 0', out('Print I', "'Quadrant I'")),
                                               ('x < 0 and\ny > 0?', 'x < 0 and y > 0', out('Print II', "'Quadrant II'")),
                                               ('x < 0?', 'x < 0', out('Print III', "'Quadrant III'"))], out('Print IV', "'Quadrant IV'"), [],
           dsize=(1.3, 0.66), gap=0.84)
    qs.append(('Draw the flowchart of the quadrant program.', al, re.sub(r'float\(input\("[^"]*"\)\)', 'float(input())', WRITE[12][1]),
               {'x': 'float', 'y': 'float'}, {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [7], 8: [8], 9: [9], 10: [10], 11: [12]},
               [['3', '4'], ['-3', '4'], ['-3', '-4'], ['3', '-4'], ['0', '5']], 'M'))
    al = L('c09-dq-10', ['m1', 'm2'], 'Input m1, m2', [('m1 ≥ 33 and\nm2 ≥ 33?', 'm1 >= 33 and m2 >= 33', out('Print Pass', "'Pass'"))],
           out('Print Fail', "'Fail'"), [], dsize=(1.35, 0.66))
    qs.append(('Draw the flowchart: a student passes only if both marks are 33 or more.', al,
               'm1 = int(input())\nm2 = int(input())\nif m1 >= 33 and m2 >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n',
               {'m1': 'int', 'm2': 'int'}, {2: [1, 2], 3: [3], 4: [4], 5: [6]}, [['40', '70'], ['40', '20']], 'E'))
    body = ('Draw each flowchart yourself first: Start and Stop, input and output in parallelograms, one diamond for each '
            'condition with Yes and No. Then open the answer: it is drawn with the path of one input in orange, and the '
            'program it matches is below it.\n\n')
    for n, (q, al, py, kinds, lines, ex, d) in enumerate(qs, 1):
        it = F.Item(f'dq{n}', f'Q{n}', al, py, kinds, lines, ex, path=ex[0], where='online question')
        ok(F.verify(it) > 0)
        _, p = F.draw(it, path=True)
        runs = '; '.join(f'{", ".join(t)} → ' + ' / '.join(f'`{x}`' for x in F.run_py(it, t)) for t in ex)
        body += (f'**Q{n}.** {q} [2]{tag(d, "9.3–9.8")}\n\n??? note "Answer: the flowchart"\n    '
                 f'![Flowchart answer to question {n}](../../../assets/images/ch09/{p.name}){{ width="380" }}\n\n'
                 f'    *The orange path is the input {", ".join(ex[0])}.*\n\n' +
                 '\n'.join('    ' + ln for ln in code(py).split('\n')) + f'\n\n    *Runs:* {runs}.\n\n')
    return page('11-draw-the-flowchart.md', 'Draw the flowchart', 'Two marks each. The answers are drawn by program and checked against the program below each.', body, len(qs))


# ================================================================ 12 which lines run
def which_lines():
    R = random.Random(99)
    body, n = ('For each program, list the **line numbers** that run, in order. Line 1 always runs. *Why this helps:* it '
               'is exactly what [Which branch runs?](../see-it-which-branch-runs.md) shows.\n\n'), 0
    progs = []
    for v in [5, -3, 0, 12, 30]:
        progs.append(f'n = {v}\nif n > 10:\n    print("big")\nelif n > 0:\n    print("small")\nelse:\n    print("not positive")\nprint("end")\n')
    for a, b in [(2, 3), (2, -3), (-2, 3), (-2, -3)]:
        progs.append(f'a, b = {a}, {b}\nif a > 0:\n    if b > 0:\n        print("both")\n    else:\n        print("a only")\nelse:\n    print("not a")\nprint("end")\n')
    for x in [4, 7, 20, 15, 9]:
        progs.append(f'x = {x}\ny = 0\nif x % 2 == 0:\n    y = y + 1\nif x > 10:\n    y = y + 10\nprint(y)\n')
    for m in R.sample(range(20, 100), 6):
        progs.append(f'm = {m}\nif m >= 80:\n    g = "A"\nelif m >= 60:\n    g = "B"\nelif m >= 40:\n    g = "C"\nelse:\n    g = "D"\nprint(g)\n')
    import sys as _s
    for src in progs:
        seen = []

        def tr(frame, event, arg):
            if frame.f_code.co_filename == '<q>' and event == 'line':
                seen.append(frame.f_lineno)
            return tr
        import io
        import contextlib
        buf = io.StringIO()
        _s.settrace(tr)
        try:
            with contextlib.redirect_stdout(buf):
                exec(compile(src, '<q>', 'exec'), {})
        finally:
            _s.settrace(None)
        ok(buf.getvalue() == run_script(src)[0])
        n += 1
        body += (f'**Q{n}.**{tag("M", "9.3–9.6")}\n\n' + code('\n'.join(f'{i:>2}  {ln}' for i, ln in enumerate(src.rstrip().split("\n"), 1)), 'text') +
                 f'\n**Answer.** Lines {", ".join(map(str, seen))}. *Output:* ' + ' / '.join(f'`{x}`' for x in buf.getvalue().split('\n') if x) + '.\n\n')
    body += ('*How the answers were made:* each program was run with Python\'s line tracer, which reports every line as it '
             'runs. A line such as `else:` or `elif …:` whose condition is not reached is never reported, and an `else:` '
             'line itself is not a step: Python jumps straight into its block.\n')
    return page('12-which-lines-run.md', 'Which lines run?', 'One or two marks each.', body, n)


def main():
    counts = [('01-mcq.md', 'Multiple-choice questions', mcq()), ('02-fill-in.md', 'Fill in the blanks', fill_in()),
              ('03-true-false.md', 'True or false', true_false()), ('04-assertion-reason.md', 'Assertion and reason', assertion_reason()),
              ('05-short-answer.md', 'Short-answer questions', short_answer()), ('06-long-answer.md', 'Long-answer questions', long_answer()),
              ('07-case-study.md', 'Case studies', case_study()), ('08-predict-the-output.md', 'Predict the output', predict()),
              ('09-find-the-error.md', 'Find the error', find_error()), ('10-write-the-program.md', 'Write the program', write_code()),
              ('11-draw-the-flowchart.md', 'Draw the flowchart', draw_flow()), ('12-which-lines-run.md', 'Which lines run?', which_lines())]
    total = sum(c for _, _, c in counts)
    idx = (f'# Chapter 9: Conditional Statements: questions ({total})\n\nThese questions are for **learning**: every answer is '
           'directly below its question, with the reason. None of them repeats a question printed in the chapter. Every '
           f'output and error was made by running Python {PYV}; every flowchart answer was drawn by program and run on '
           'every branch.\n\n| Page | Questions |\n|---|:-:|\n' + ''.join(f'| [{t}]({f}) | {c} |\n' for f, t, c in counts) +
           '\nThe flowcharts of the **printed** programs and questions are on their own page: [the flowcharts of the programs](../practice-flowcharts-of-the-programs.md).\n')
    (Q / 'index.md').write_text(idx, encoding='utf-8')
    print('total', total, checks[0], 'checks')


if __name__ == '__main__':
    main()
