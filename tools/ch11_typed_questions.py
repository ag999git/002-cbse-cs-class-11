"""Chapter 11 questions by type, online (3 Dec 2026; online plan ch11-online-plan-v4-1.md, O15; benchmark BM4, BM6, BM8,
BM12 and the two Class XII true/false ideas). About 250 questions on 11 pages in
book/unit-2/011-ch11-errors-and-debugging/questions/. Every output, every error message and every kind of error is made
here by running Python (a fresh interpreter for each program, ch11_common); every corrected program is run and must end
without an error. None repeats a printed question of Chapter 11 v4 (Anurag, 3 Dec: printed questions appear online only
with their flowcharts, on practice-flowcharts-of-the-programs.md since book v6).
Run from the repository root:  py -3.12 tools/ch11_typed_questions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch11_common import D, PYV, checks, code, numbered, ok, outcome, run_file, traceback_of  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
NAMES = {'syntax': 'a syntax error', 'run-time': 'a run-time error', 'logical': 'a logical error', 'none': 'no error'}


def page(name, title, intro, body, n):
    head = (f'# Chapter 11: Errors and Debugging: {title} ({n})\n\n*Chapter 11 · Questions (online). {intro} The difficulty '
            f'(E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error '
            f'message on this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


def result(src, typed=()):
    """What Python gives: the screen as the student sees it (prompts and typed values) and the error's last line."""
    src = src if src.endswith('\n') else src + '\n'
    kind, out, msg, line = outcome(src, typed)
    scr, _ = run_file(src, typed)
    return kind, scr, msg, line


def kind_of(src, typed=(), fix=None, fix_typed=None):
    """syntax / run-time / logical / none: a program that ends normally is logical when its screen differs from the
    screen of the corrected program."""
    k, scr, msg, line = result(src, typed)
    if k == 'none' and fix is not None:
        fk, fscr, fmsg, _ = result(fix, typed if fix_typed is None else fix_typed)
        ok(fk == 'none', ('the corrected program fails', fix, fmsg))
        if fscr != scr:
            k = 'logical'
    return k, scr, msg, line


def shown_result(src, typed=()):
    """The screen and the message, as one text block."""
    k, scr, msg, _ = result(src, typed)
    return (scr + (msg + '\n' if msg else '')).rstrip('\n') or '(nothing is printed)'


def fits(option, src):
    """An option names what Python really gives: the error's name or the whole screen."""
    k, scr, msg, _ = result(src)
    opt = option.strip('`')
    if msg:
        return msg.split(':')[0] == opt or (opt in ('a syntax error', 'syntax error') and k == 'syntax')
    return scr.strip() == opt or (opt == 'no error' and k == 'none')


# ================================================================ 01 multiple choice
def mcq():
    items = [
        ('`print("Done"` gives:', ['a syntax error', 'a run-time error', 'a logical error', '`Done`'], 0,
         'The bracket is never closed, so no line can run.', 'E', '11.2', 'print("Done"'),
        ('`int("seven")` gives:', ['`TypeError`', '`ValueError`', '`NameError`', '`SyntaxError`'], 1,
         'The value is a string, the right type for `int()`, but it does not spell a number.', 'E', '11.3', 'int("seven")'),
        ('`"Price: " + 450` gives:', ['`ValueError`', '`TypeError`', '`NameError`', 'no error'], 1,
         'A string and a number cannot be joined with `+`.', 'E', '11.3', '"Price: " + 450'),
        ('`prnt("Hi")` gives:', ['`SyntaxError`', '`NameError`', '`TypeError`', '`Hi`'], 1,
         '`prnt` is a name never given a value; the line breaks no writing rule.', 'E', '11.3', 'prnt("Hi")'),
        ('`{"S": 4}["M"]` gives:', ['`IndexError`', '`KeyError`', '`ValueError`', '`NameError`'], 1,
         'The dictionary has no key `"M"`.', 'M', '11.3', '{"S": 4}["M"]'),
        ('`len(450)` gives:', ['`3`', '`TypeError`', '`ValueError`', '`450`'], 1,
         'A number has no items to count.', 'M', '11.3', 'len(450)'),
        ('`print(10 / "2")` gives:', ['`5.0`', '`TypeError`', '`ValueError`', '`ZeroDivisionError`'], 1,
         'A number cannot be divided by a string, even one that looks like a number.', 'E', '11.3', 'print(10 / "2")'),
        ('`float("₹50")` gives:', ['`50.0`', '`ValueError`', '`TypeError`', '`SyntaxError`'], 1,
         'The rupee sign is not part of a number.', 'E', '11.3', 'float("₹50")'),
        ('`int("4.0")` gives:', ['`4`', '`4.0`', '`ValueError`', '`TypeError`'], 2,
         '`int()` accepts only whole-number text; `float("4.0")` would work.', 'M', '11.3', 'int("4.0")'),
        ('`int(" 42 ")` gives:', ['`42`', '`ValueError`', '`TypeError`', '`SyntaxError`'], 0,
         'Spaces at the start and end are ignored.', 'M', '11.3', 'print(int(" 42 "))'),
        ('`float("4")` gives:', ['`4`', '`4.0`', '`ValueError`', '`TypeError`'], 1,
         'A whole-number string is a correct float too.', 'E', '11.3', 'print(float("4"))'),
        ('`"5" * "2"` gives:', ['`10`', '`55`', '`TypeError`', '`ValueError`'], 2,
         'A string can be repeated by a number, not by another string.', 'M', '11.3', '"5" * "2"'),
        ('`print("5" * 2)` gives:', ['`10`', '`55`', '`TypeError`', '`ValueError`'], 1,
         'A string times a whole number repeats it: no error.', 'E', '11.3', 'print("5" * 2)'),
        ('`print(10 // 0)` gives:', ['`0`', '`ZeroDivisionError`', '`ValueError`', '`inf`'], 1,
         'Nothing can be divided by 0, with `/`, `//` or `%`.', 'E', '11.3', 'print(10 // 0)'),
        ('`x = 5 +` gives:', ['a syntax error', '`TypeError`', '`5`', '`NameError`'], 0,
         '`+` needs a value on its right.', 'E', '11.2', 'x = 5 +'),
        ('`x = 5` followed by `if x = 5:` gives:', ['a syntax error', '`NameError`', 'no error', '`TypeError`'], 0,
         'A test compares with `==`.', 'E', '11.2', 'x = 5\nif x = 5:\n    print(x)'),
        ('Which of these is a logical error?', ['a missing colon', 'dividing by zero', '`range(1, 5)` written for 1 to 5',
                                                '`prnt("x")`'], 2,
         'It runs and ends normally, but leaves out 5.', 'E', '11.4', None),
        ('Which of these messages is a syntax error?', ['`NameError`', '`IndentationError`', '`ValueError`', '`TypeError`'], 1,
         'An indentation mistake breaks a writing rule; the others are run-time errors.', 'E', '11.2', None),
        ('Which of these is **not** a run-time error?', ['`ZeroDivisionError`', '`ValueError`', '`SyntaxError`',
                                                          '`TypeError`'], 2,
         'A syntax error is found before any line runs.', 'E', '11.5', None),
        ('A program runs to the end and prints 1050.0 where 825.0 was expected. The error is:',
         ['a syntax error', 'a run-time error', 'a logical error', 'not an error'], 2,
         'It ended normally with a wrong answer.', 'E', '11.4', None),
        ('When a run-time error stops a program, the lines before it:', ['are not run', 'have run, and their output stays',
                                                                         'are run again', 'are undone'], 1,
         'Python runs one line at a time until the line that fails.', 'E', '11.3', None),
        ('A 20-line program has a syntax error on line 20. How many lines run?', ['0', '19', '20', '1'], 0,
         'Python checks the whole program before it runs any line.', 'M', '11.2', None),
        ('The line number in a traceback tells you:', ['what went wrong', 'where Python noticed the problem',
                                                       'how to correct it', 'the type of a value'], 1,
         'The mistake itself may be on an earlier line.', 'M', '11.6', None),
        ('A program that should stop never stops. The usual cause is:', ['a missing colon', 'a loop condition that never '
                                                                          'becomes false', 'a `NameError`', 'a `TypeError`'], 1,
         'An error would stop it; a loop that never ends is a logical error.', 'E', '11.7', None),
        ('To stop a program that never ends, press:', ['Ctrl+C', 'Ctrl+S', 'F5', 'Ctrl+Z'], 0,
         'Ctrl+C interrupts the running program.', 'E', '11.7', None),
        ('The line where a debugger pauses a program is a:', ['bug', 'traceback', 'breakpoint', 'test case'], 2,
         'The debugger stops there so that you can look at the values.', 'E', '11.7', None),
        ('In IDLE\'s Debug Control window, the button that runs on until a breakpoint (or the end) is:',
         ['Step', 'Over', 'Go', 'Quit'], 2, '**Step** runs one line; **Go** runs on.', 'M', '11.7', None),
        ('An input together with the answer it should give is a:', ['bug', 'test case', 'breakpoint', 'traceback'], 1,
         'You work out the answer by hand before running.', 'E', '11.4', None),
        ('Reading a program aloud, line by line, to find a bug is called:', ['code tracing', 'rubber duck debugging',
                                                                             'halving the search', 'stepping'], 1,
         'Saying what each line does makes you notice what it really does.', 'E', '11.7', None),
        ('Following a program on paper, one line at a time, writing every value, is called:',
         ['code tracing', 'testing', 'compiling', 'halving the search'], 0, 'It is done with a trace table.', 'E', '11.7', None),
        ('Putting one `print()` near the middle of a program, to see which half holds the bug, is called:',
         ['code tracing', 'halving the search', 'a breakpoint', 'a test case'], 1,
         'Each check leaves half of the lines to search.', 'M', '11.7', None),
        ('`t1 = "45"` then `print(type(t1), t1)` prints:', ['`45`', "`<class 'str'> 45`", "`<class 'int'> 45`",
                                                            '`TypeError`'], 1,
         'The quotes make 45 a string.', 'M', '11.7', 't1 = "45"\nprint(type(t1), t1)'),
        ('Which statement about a logical error is true?', ['Python shows its line', 'Python shows its name',
                                                            'no message appears', 'it stops the program'], 2,
         'The program obeys every rule; only a test finds it.', 'E', '11.4', None),
        ('Which kind of error is the most dangerous?', ['syntax', 'run-time', 'logical', 'all are equally dangerous'], 2,
         'A wrong answer with no message can go unnoticed and be used.', 'M', '11.5', None),
        ('In Python, a "compile-time error" is:', ['a syntax error', 'any run-time error', 'a logical error', 'a warning'], 0,
         'It is found while Python reads (compiles) the program, before it runs.', 'M', '11.2', None),
        ('A program "crashes" when:', ['it stops at a run-time error', 'it gives a wrong answer', 'it has a syntax error',
                                        'it runs slowly'], 0, 'It ends abnormally, at the line that failed.', 'E', '11.3', None),
        ('Testing a program tells you:', ['that something is wrong', 'which line is wrong', 'how to correct it',
                                          'which line Python reads first'], 0,
         'Testing shows *that*; debugging finds *where and why*.', 'E', '11.1', None),
        ('Which kinds of error can depend on what the user types?', ['syntax only', 'run-time and logical',
                                                                      'syntax and run-time', 'none'], 1,
         'A syntax error is in the program\'s writing, whatever is typed.', 'M', '11.5', None),
        ('`while True:` with no `break` inside:', ['is a syntax error', 'is a run-time error', 'never stops by itself',
                                                   'runs once'], 2, '`True` never becomes false.', 'E', '11.7', None),
        ('The `^` under a line in a syntax error message marks:', ['the exact mistake, always', 'where Python noticed the '
                                                                   'problem', 'the first line', 'a breakpoint'], 1,
         'The mistake may be just before it, such as a missing comma.', 'M', '11.6', None),
    ]
    body, n = '', 0
    for q, opts, k, why, d, s, src in items:
        ok(len(opts) == 4 and 0 <= k < 4)
        if src:
            ok(fits(opts[k], src), (q, result(src)))
            ok(sum(fits(o, src) for o in opts) == 1, ('two options fit', q))
        n += 1
        body += (f'**Q{n}.** {q} ' + ' '.join(f'({"abcd"[i]}) {o}' for i, o in enumerate(opts)) + tag(d, s) + '\n\n'
                 f'**Answer.** ({"abcd"[k]}) {opts[k]}. *Why:* {why}\n\n')
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ================================================================ 02 fill in
def fill_in():
    items = [
        ('A mistake in a program is called a ____.', 'bug', 'E', '11.1', None),
        ('An error found by Python before any line runs is a ____ error.', 'syntax', 'E', '11.2', None),
        ('Python\'s name for a run-time error is an ____.', 'exception', 'E', '11.3', None),
        ('A logical error gives no ____.', 'message', 'E', '11.4', None),
        ('`IndentationError` is a kind of ____ error.', 'syntax', 'E', '11.2', 'if 5 > 2:\nprint("yes")'),
        ('The message Python prints when a run-time error stops a program is called a ____.', 'traceback', 'E', '11.6', None),
        ('In a traceback, read the ____ line first.', 'last', 'E', '11.6', None),
        ('A line where the debugger pauses a program is a ____.', 'breakpoint', 'E', '11.7', None),
        ('An input together with the answer it should give is a ____.', 'test case', 'E', '11.4', None),
        ('A program that stops at a run-time error ends ____ (it crashes).', 'abnormally', 'E', '11.3', None),
        ('Some books call a syntax error a ____ error.', 'compile-time', 'M', '11.2', None),
        ('Following a program line by line on paper is called code ____.', 'tracing', 'E', '11.7', None),
        ('`len(25)` gives a ____.', '`TypeError`', 'M', '11.3', 'len(25)'),
        ('`prnt(5)` gives a ____.', '`NameError`', 'E', '11.3', 'prnt(5)'),
        ('`{"a": 1}["b"]` gives a ____.', '`KeyError`', 'M', '11.3', '{"a": 1}["b"]'),
        ('`[1, 2, 3][5]` gives an ____.', '`IndexError`', 'E', '11.3', '[1, 2, 3][5]'),
        ('`int("3.5")` gives a ____, though `float("3.5")` works.', '`ValueError`', 'M', '11.3', 'int("3.5")'),
        ('`whlie n > 0:` gives a ____ error.', 'syntax', 'E', '11.2', 'n = 3\nwhlie n > 0:\n    n = n - 1'),
        ('To stop a program that never ends, press ____.', 'Ctrl+C', 'E', '11.7', None),
        ('The `^` in a syntax error message shows ____ Python noticed the problem.', 'where', 'M', '11.6', None),
        ('Errors that appear only for some inputs are run-time or ____ errors.', 'logical', 'M', '11.5', None),
        ('A loop whose condition never becomes false is an ____ loop.', 'infinite', 'E', '11.7', None),
        ('Putting `print()` lines into a program to see its values helps to find a ____ error.', 'logical', 'E', '11.7', None),
        ('The Debug Control window\'s ____ button ends the debugging run.', 'Quit', 'M', '11.7', None),
        ('Each check in "halving the search" leaves ____ of the lines to search.', 'half', 'E', '11.7', None),
        ('A ____ is a tool that runs a program one line at a time and shows its variables.', 'debugger', 'E', '11.7', None),
    ]
    body = ''
    for i, (q, a, d, s, src) in enumerate(items, 1):
        if src:
            k, scr, msg, _ = result(src)
            ok(msg.split(':')[0] == a.strip('`') or (a == 'syntax' and k == 'syntax'), (q, msg))
        body += f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, len(items))


# ================================================================ 03 true or false
def true_false():
    items = [
        ('A syntax error message names a line number.', True, 'It names the line where Python noticed the problem.', 'E', '11.2', None),
        ('An exception may be raised even if the program has no syntax error.', True,
         'A run-time error happens in a correctly written line that cannot be carried out (based on: Class XII sample '
         'papers).', 'E', '11.3', None),
        ('The Python interpreter finds logical errors while the program runs.', False,
         'No message ever appears for a logical error; only testing finds it (based on: Class XII sample paper '
         '2024-25).', 'E', '11.4', None),
        ('A misspelt keyword such as `whlie` is a syntax error.', True, '`whlie n > 0:` is not Python\'s grammar.', 'E', '11.2',
         ('n = 3\nwhlie n > 0:\n    n = n - 1', 'syntax')),
        ('`IndentationError` is a run-time error.', False, 'It is a kind of syntax error: nothing runs.', 'E', '11.2', None),
        ('A program with a logical error ends normally.', True, 'It runs to the end; only its answer is wrong.', 'E', '11.4', None),
        ('A run-time error may appear for one input and not for another.', True,
         '`100 / n` works for 4 and fails for 0.', 'E', '11.3', None),
        ('Testing and debugging mean the same thing.', False,
         'Testing shows *that* something is wrong; debugging finds *where and why* and corrects it.', 'E', '11.1', None),
        ('A logical error can make a program never stop.', True, 'A loop whose condition never becomes false.', 'E', '11.7', None),
        ('The line number in a traceback is always the line with the mistake.', False,
         'It is where Python noticed; the mistake may be on an earlier line that gave a wrong value.', 'M', '11.6', None),
        ('`int(" 7 ")` gives a `ValueError`.', False, 'Spaces at the ends are ignored: it gives 7.', 'M', '11.3',
         ('print(int(" 7 "))', 'none')),
        ('`float("1e3")` gives 1000.0.', True, '`1e3` means 1 × 10³.', 'M', '11.3', ('print(float("1e3"))', 'none')),
        ('`int("1e3")` gives 1000.', False, 'It is a `ValueError`: `int()` takes only digits.', 'H', '11.3',
         ('int("1e3")', 'run-time')),
        ('A breakpoint stops a program for ever.', False, 'It pauses it; Go or Step carries on.', 'E', '11.7', None),
        ('IDLE\'s debugger shows the values of the variables while the program is paused.', True,
         'They appear under Locals.', 'E', '11.7', None),
        ('The `^` in a syntax error message always points exactly at the mistake.', False,
         'It marks where Python noticed; a missing comma or bracket may be just before it.', 'M', '11.6', None),
        ('One test that gives the right answer proves a program right.', False,
         'A wrong formula can give the right answer for one input by chance; test with several.', 'M', '11.4', None),
        ('Logical errors are found by the interpreter, like syntax errors.', False,
         'The interpreter cannot know what you meant (this is one of the "correct the false statements" kind).', 'E', '11.5', None),
        ('Syntax errors are easier to find than logical errors.', True, 'Python names the line of a syntax error; a '
         'logical error gives no message.', 'E', '11.5', None),
        ('A `NameError` in an `else` branch appears only when that branch runs.', True,
         'Python checks names only when their line runs.', 'M', '11.3', None),
        ('`5 / 0.0` gives a `ZeroDivisionError`.', True, 'Dividing by zero fails for floats too.', 'M', '11.3',
         ('5 / 0.0', 'run-time')),
        ('`"abc" * 0` gives an error.', False, 'It gives the empty string `\'\'`.', 'M', '11.3', ('print("abc" * 0)', 'none')),
        ('`=` in place of `==` in an `if` test is a run-time error.', False, 'It is a syntax error: nothing runs.', 'E', '11.2',
         ('x = 1\nif x = 1:\n    print(x)', 'syntax')),
        ('An infinite loop shows an error message after a while.', False, 'It runs until you press Ctrl+C.', 'E', '11.7', None),
        ('Python checks every name in a program before it runs.', False, 'Before it runs it checks only the grammar; names '
         'are checked when their line runs.', 'M', '11.2', None),
        ('A crash is a program ending abnormally.', True, 'It stops at a run-time error, before its end.', 'E', '11.3', None),
        ('A program can contain errors of all three kinds at once.', True,
         'Python shows them one at a time: syntax first, then run-time, then the wrong answer.', 'M', '11.5', None),
        ('Correcting one error can uncover another.', True, 'Python stops at the first error it meets.', 'E', '11.5', None),
        ('`range(1, 10)` written to mean 1 to 10 gives a `ValueError`.', False, 'It gives no error: it stops at 9, a logical '
         'error.', 'E', '11.4', ('print(list(range(1, 10))[-1])', 'none')),
        ('A run-time error is found before the first line runs.', False, 'It is found while the program runs, at the line '
         'that cannot be carried out.', 'E', '11.3', None),
    ]
    body = ''
    for i, (q, a, why, d, s, chk) in enumerate(items, 1):
        if chk:
            ok(result(chk[0])[0] == chk[1], (q, result(chk[0])))
        body += f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.** {"True" if a else "False"}. *Why:* {why}\n\n'
    return page('03-true-false.md', 'True or false', 'One mark each.', body, len(items))


# ================================================================ 04 assertion and reason
AR_KEY = ('(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct '
          'explanation. (c) A is true, R is false. (d) A is false, R is true.')


def assertion_reason():
    items = [
        ('A syntax error on the last line stops even the first line from running.',
         'Python checks the whole program before it runs any line.', 'a', 'E', '11.2'),
        ('`Len("SALE")` is found only when its line runs.', '`Len` is not a keyword, so the line breaks no writing rule.',
         'a', 'M', '11.3'),
        ('Logical errors are the most dangerous kind.', 'A wrong answer with no message can go unnoticed.', 'a', 'M', '11.5'),
        ('`int("3.5")` gives a `ValueError`.', '`int()` cannot convert text that has a decimal point.', 'a', 'M', '11.3'),
        ('A run-time error leaves the output of earlier lines on the screen.', 'Python runs the lines before the error.',
         'a', 'E', '11.3'),
        ('The line named in a traceback is always where the mistake is.',
         'The mistake may be on an earlier line that gave a wrong value.', 'd', 'M', '11.6'),
        ('Python reports every error of a program in one run.', 'Python stops at the first error it meets.', 'd', 'E', '11.5'),
        ('`while i < 5:` with no change to `i` in its body never stops (if `i` starts at 0).',
         'The condition never becomes false.', 'a', 'E', '11.7'),
        ('Testing can show that a program is wrong.', 'Testing finds the line of the bug.', 'c', 'M', '11.1'),
        ('An exception may happen in a program with no syntax error.',
         'Run-time errors happen in correctly written lines that cannot be carried out.', 'a', 'E', '11.3'),
        ('`"5" + 5` gives a `TypeError`.', '`+` cannot join a string and a number.', 'a', 'E', '11.3'),
        ('`10 / 0` is a syntax error.', 'Division by zero cannot be carried out.', 'd', 'E', '11.3'),
        ('A breakpoint makes the debugger pause at a line.', 'IDLE\'s debugger always runs the whole program without stopping.',
         'c', 'M', '11.7'),
        ('Dividing by a number the user types can give a run-time error.', 'The user may type 0.', 'a', 'E', '11.3'),
        ('`whlie x > 0:` gives a `NameError`.', 'A misspelt keyword is an ordinary name to Python.', 'd', 'H', '11.2'),
    ]
    ok(result('int("3.5")')[2].startswith('ValueError') and result('"5" + 5')[2].startswith('TypeError'))
    ok(result('Len("SALE")')[0] == 'run-time' and result('x = 1\nwhlie x > 0:\n    x = 0')[0] == 'syntax')
    ok(result('10 / 0')[0] == 'run-time')
    body = f'*Choose:* {AR_KEY}\n\n'
    for i, (a, r, k, d, s) in enumerate(items, 1):
        body += f'**Q{i}.** **Assertion (A):** {a} **Reason (R):** {r}{tag(d, s)}\n\n**Answer.** ({k})\n\n'
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, len(items))


# ================================================================ 05 short answer
def short_answer():
    m_whl = result('n = 3\nwhlie n > 0:\n    n = n - 1')
    m_prn = result('prnt(5)')
    ok(m_whl[0] == 'syntax' and m_prn[0] == 'run-time')
    items = [
        ('What is a bug? Where does the word come from?', 'A mistake in a program. Engineers called faults in machines '
         '"bugs" long before computers; the word stayed for program mistakes.', 'E', '11.1'),
        ('Give two differences between testing and debugging.', 'Testing runs the program with inputs whose answers are '
         'known, to find out *whether* it is wrong; debugging starts when a test fails, and finds *where and why* it is '
         'wrong and corrects it. Testing can be done by anyone with the right answers; debugging needs the program\'s '
         'code.', 'E', '11.1'),
        ('What is the difference between an error and an exception?', '"Error" is any mistake in a program: syntax, '
         'run-time or logical. An exception is Python\'s name for the run-time kind: something that goes wrong while '
         'the program runs, such as letters typed where a number is needed, or a file that is missing. Every exception '
         'is an error; a syntax error or a logical error is not an exception in this sense.', 'M', '11.3'),
        ('Which kind of error is the most dangerous, and why?', 'The logical error. Python shows no message, the program '
         'ends normally, and the wrong answer may be believed and used (a wrong bill, a wrong result).', 'M', '11.5'),
        ('Correct the false statements: (i) Compile-time errors are harder to find than logical errors. (ii) Logical '
         'errors are found by the interpreter.', '(i) Compile-time (syntax) errors are **easier** to find than logical '
         'errors: Python names their line. (ii) Logical errors are **not** found by the interpreter; they are found by '
         'testing.', 'M', '11.5'),
        ('Why does a syntax error on the last line stop the first line from running?', 'Python reads and checks the whole '
         'program before it runs any line; a line that breaks a rule stops it at that check.', 'E', '11.2'),
        ('Why is `whlie n > 0:` a syntax error, while `prnt(n)` is a run-time error?',
         f'`whlie n > 0:` is two names in a row with a colon: not Python\'s grammar (`{m_whl[2]}`). `prnt(n)` is '
         f'grammatical: a call of a name; the name is checked only when the line runs (`{m_prn[2]}`).', 'H', '11.5'),
        ('What does it mean when a program "crashes"?', 'It stops at a run-time error before its end (it ends '
         'abnormally); the lines after the error do not run.', 'E', '11.3'),
        ('What is a traceback? Which two of its lines matter most?', 'The message Python prints when a run-time error '
         'stops a program. The last line (what went wrong) and the line number (where Python noticed it).', 'E', '11.6'),
        ('A message names line 7, but line 7 looks correct. Where do you look, and why?', 'At the lines above it that '
         'give line 7 its values: line 7 is where the problem was noticed, not always where it was made.', 'M', '11.6'),
        ('Why can logical errors be found only with test cases?', 'Python shows no message for them; only a known right '
         'answer, compared with the program\'s answer, shows that something is wrong.', 'E', '11.4'),
        ('What is a test case? Give three for a program that prints the larger of two numbers.', 'An input with the '
         'answer it should give: (5, 9) → 9; (9, 5) → 9; (7, 7) → 7.', 'E', '11.4'),
        ('Give four good test inputs for a program that reads marks from 0 to 100 and prints Pass from 33.', '32 (just '
         'below), 33 (the limit), 0 and 100 (the ends); also an input outside the range, such as 101.', 'M', '11.7'),
        ('What is a breakpoint? How is one set in IDLE?', 'A line where the debugger pauses the program. In the editor, '
         'right-click the line and choose **Set Breakpoint**; the line turns yellow.', 'M', '11.7'),
        ('What do **Step** and **Go** do in IDLE\'s debugger?', 'Step runs the next line and pauses again; Go runs on '
         'until a breakpoint or the end of the program.', 'E', '11.7'),
        ('What is "halving the search"?', 'Print a value near the middle of the program: if it is right, the bug is in the '
         'second half, otherwise in the first. Each check halves the lines left to search.', 'M', '11.7'),
        ('What is code tracing?', 'Following a program on paper, one line at a time, writing the value of every variable '
         'in a trace table.', 'E', '11.7'),
        ('What is rubber duck debugging?', 'Explaining a program aloud, line by line, to anyone or anything (even a toy '
         'duck); saying what each line does shows what it really does.', 'E', '11.7'),
        ('Name two run-time errors, with a line that gives each.', '`ZeroDivisionError`: `print(5 // 0)`; `ValueError`: '
         '`int("ten")`.', 'E', '11.3'),
        ('Why can a run-time error appear for one input and not for another? Give an example.', 'The line is correct; '
         'only some values make it impossible: `print(600 / people)` works for 3 and fails for 0.', 'M', '11.3'),
        ('Why does Python not find a misspelt variable name before the program runs?', 'Before running, Python checks '
         'only the grammar; a misspelt name is still a correct name, and whether it has a value is known only when its '
         'line runs.', 'H', '11.2'),
        ('What should you do when a program never stops?', 'Press Ctrl+C, then look at the loop: print its variables '
         'inside it to see why its condition stays true.', 'E', '11.7'),
        ('Why print `type(x)` along with `x` when debugging?', 'Some values look alike: `45` and `"45"` print the same, '
         'but one is a number and one a string; `type()` shows which.', 'M', '11.7'),
        ('A paper asks you to "rewrite after removing the syntax errors". What else should you correct?', 'Every error '
         'you find: misspelt names such as `Print` or `rawinput` (run-time `NameError`s), and a missing `int()` round '
         '`input()`.', 'M', '11.8'),
        ('Why is it good to correct one error and run again?', 'Python stops at the first error it meets; the next run '
         'shows the next error, and a correction may itself change what happens later.', 'E', '11.5'),
    ]
    ok(result('print(5 // 0)')[2].startswith('ZeroDivisionError') and result('int("ten")')[2].startswith('ValueError'))
    body = ''
    for i, (q, a, d, s) in enumerate(items, 1):
        body += f'**Q{i}.** {q}{tag(d, s)}\n\n**Answer.** {a}\n\n'
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, len(items))


# ================================================================ 06 long answer
def runs_in_order(src, fixes, typed=()):
    """Run, correct the first error, run again: the screen or message of every run (the "one at a time" method)."""
    out, cur = [], src
    for old, new in fixes:
        k, scr, msg, line = result(cur, typed)
        ok(k in ('syntax', 'run-time') or old is None, (k, msg))
        out.append((k, scr, msg, line, old, new))
        if old is None:
            break
        ok(cur.count(old) == 1, old)
        cur = cur.replace(old, new)
    k, scr, msg, line = result(cur, typed)
    return out, cur, (k, scr, msg)


def long_answer():
    body, n = '', 0
    # 1. the three kinds
    a = 'print("Bill")\nprint(450 * 3'
    b = 'print("Bill")\nqty = 0\nprint(1350 / qty)'
    c = 'price = 450\nqty = 3\nprint("Bill:", price + qty)'
    ka, kb, kc = result(a), result(b), result(c)
    ok(ka[0] == 'syntax' and kb[0] == 'run-time' and kc[0] == 'none')
    n += 1
    body += (f'**Q{n}.** Explain the three kinds of error, with a short program for each: when it is found, what the '
             f'screen shows, and who finds it.{tag("E", "11.1–11.5")}\n\n**Answer.**\n\n'
             '*Syntax error*: a line breaks a writing rule. Python finds it before any line runs, so even `"Bill"` is '
             'not printed:\n\n' + code(a) + '\n' + code(shown_result(a), 'text') +
             '\n*Run-time error*: a correct line cannot be carried out. The lines before it run, then the program stops:\n\n'
             + code(b) + '\n' + code(shown_result(b), 'text') +
             '\n*Logical error*: the program ends normally with a wrong answer and no message. Meant: price × quantity '
             '= 1350:\n\n' + code(c) + '\n' + code(shown_result(c), 'text') +
             '\nPython finds the first two kinds and names the line; only the programmer finds the third, by testing.\n\n')
    # 2. three kinds, one at a time
    src = 'n = int(input("How many? "))\ntotal = 0\nfor i in range(n)\n    total = total + int(input("Mark: "))\nprint("Average:", totl / n)\n'
    fixes = [('for i in range(n)\n', 'for i in range(n):\n'), ('totl / n', 'total / n'), (None, None)]
    typed = ['2', '40', '50']
    runs, cur, last = runs_in_order(src, fixes, typed)
    ok(runs[0][0] == 'syntax' and runs[1][0] == 'run-time' and last[0] == 'none')
    ok(last[1].strip().endswith('Average: 45.0'))
    n += 1
    t = (f'**Q{n}.** This program is meant to print the average of n marks. Run it with 2, 40 and 50, correct the first '
         f'error, and run again until it works. Name the kind of each error.{tag("M", "11.5")}\n\n' + code(numbered(src), 'text')
         + '\n**Answer.** Python shows one error at a time:\n\n')
    for j, (k, scr, msg, line, old, new) in enumerate(runs[:2], 1):
        t += (f'{j}. **Run {j}:** {NAMES[k]} at line {line}: `{msg}`. Correct `{old.strip()}` to `{new.strip()}`.\n')
    t += f'3. **Run 3:** it works:\n\n' + code(last[1], 'text') + '\n'
    t += ('Here the third run is right: 45.0 is the average of 40 and 50. Always check the answer by hand: a program '
          'that runs can still hold a logical error.\n\n')
    body += t
    # 3. the debugging method
    bug = 'price = 800\nprice = price * 10 / 100\nprint("To pay:", price)\n'
    fixed = 'price = 800\nprice = price - price * 10 / 100\nprint("To pay:", price)\n'
    ok(result(bug)[1].strip() == 'To pay: 80.0' and result(fixed)[1].strip() == 'To pay: 720.0')
    n += 1
    body += (f'**Q{n}.** Describe the method of debugging, step by step, using this program, which should print the price '
             f'of ₹800 after 10% off.{tag("M", "11.7")}\n\n' + code(bug) + '\n' + code(shown_result(bug), 'text') +
             '\n**Answer.**\n\n1. **Reproduce**: run it again with the same input; it prints 80.0 each time.\n'
             '2. **Locate**: by hand the answer is 800 − 80 = 720. Print `price` after line 1 (800, right) and after '
             'line 2 (80.0, wrong): the mistake is in line 2.\n'
             '3. **Understand**: line 2 works out the discount, 10% of the price, not the price after it.\n'
             '4. **Correct**: `price = price - price * 10 / 100`.\n'
             '5. **Test again**, with more than one price (800 → 720.0; 1000 → 900.0):\n\n' + code(fixed) + '\n'
             + code(shown_result(fixed), 'text') + '\n')
    # 4. reading a traceback, the mistake earlier
    src = 'marks = [45, 38, 50]\ncount = 0\ntotal = 0\nfor m in marks:\n    total = total + m\nprint("Average:", total / count)\n'
    _, err = traceback_of(src)
    k, scr, msg, line = result(src)
    ok(k == 'run-time' and line == 6)
    n += 1
    body += (f'**Q{n}.** Explain how to read a traceback, using this program and its message. Where is the mistake?'
             f'{tag("M", "11.6")}\n\n' + code(numbered(src), 'text') + '\n' + code(err.strip(), 'text') +
             f'\n**Answer.** Read the **last line** first: `{msg}`, what went wrong. Then the **line number**: line '
             f'{line}, where Python noticed it. Then ask **why**: `count` is 0 there. Line 6 is correct; the mistake is '
             'line 2, which should count the marks (`count = len(marks)`, or `count = count + 1` inside the loop). The '
             'line named is where the problem showed itself; look above it, at where its values came from.\n\n')
    # 5. IDLE's debugger
    n += 1
    body += (f'**Q{n}.** Explain how to use IDLE\'s debugger to watch a program\'s variables. Name its buttons.'
             f'{tag("M", "11.7")}\n\n**Answer.** In IDLE\'s shell choose **Debug → Debugger**: the Debug Control window '
             'opens and the shell shows `[DEBUG ON]`. Tick **Locals**. Run the program (F5): it pauses before the first '
             'line. **Step** runs the next line and pauses; **Over** runs it too, without going into a function it '
             'calls; **Out** finishes the function you are in; **Go** runs on until a breakpoint or the end; **Quit** '
             'stops the run. After each step the Locals pane shows every variable with its value (strings in quotes, '
             'so `\'45\'` is seen to be a string). A **breakpoint** (right-click a line, **Set Breakpoint**) lets Go run '
             'straight to that line. Turn the debugger off from the same menu.\n\n')
    # 6. choosing test inputs
    bug = 'bill = float(input("Bill: "))\nif bill > 1000:\n    bill = bill * 0.9\nprint("To pay:", bill)\n'
    good = bug.replace('> 1000', '>= 1000')
    rows = []
    for v, want in [('999', 'To pay: 999.0'), ('1000', 'To pay: 900.0'), ('1001', 'To pay: 900.9'), ('0', 'To pay: 0.0')]:
        got = result(bug, [v])[1].strip().split('\n')[-1]
        ok(result(good, [v])[1].strip().split('\n')[-1] == want, (v, want))
        rows.append((v, want, got, 'right' if got == want else '**wrong**'))
    ok(sum(r[3] == '**wrong**' for r in rows) == 1)
    n += 1
    body += (f'**Q{n}.** A store gives 10% off on bills of ₹1000 or more. Choose test inputs for this program, run them, '
             f'and find the error.{tag("H", "11.7")}\n\n' + code(bug) + '\n**Answer.** Test just below the limit, at it, '
             'just above it, and an end value:\n\n| Bill | Should print | Prints | |\n|---|---|---|---|\n' +
             ''.join(f'| {v} | `{w}` | `{g}` | {r} |\n' for v, w, g, r in rows) +
             '\nOnly the test **at the limit** finds the logical error: `>` leaves out 1000 itself. Correct it to '
             '`if bill >= 1000:`. A test with an easy value such as 5000 would have passed.\n\n')
    # 7. compare in a table
    n += 1
    body += (f'**Q{n}.** Compare syntax, run-time and logical errors under five headings, with an example of each.'
             f'{tag("E", "11.5")}\n\n**Answer.**\n\n| Basis of difference | Syntax error | Run-time error | Logical error |\n'
             '|---|---|---|---|\n| When found | Before any line runs | While the program runs | When the answer is '
             'checked |\n| Found by | Python | Python | The programmer, by testing |\n| Message | `SyntaxError`, '
             '`IndentationError` | `ZeroDivisionError`, `ValueError`, `TypeError`, `NameError` … | None |\n| Lines that '
             'run | None | Those before it | All |\n| Example | `print("Hi"` | `int("ten")` | `range(1, 10)` for 1 to 10 |\n\n')
    ok(result('print("Hi"')[0] == 'syntax' and result('int("ten")')[0] == 'run-time')
    return page('06-long-answer.md', 'Long-answer questions', 'Four or five marks each.', body, n)


# ================================================================ 07 case studies
def case_study():
    cases = []
    # 1
    src = 'a = input("Shirt: ")\nb = input("Jeans: ")\nprint("Total:", a + b)\n'
    fix = 'a = float(input("Shirt: "))\nb = float(input("Jeans: "))\nprint("Total:", a + b)\n'
    typed = ['799', '1499']
    k, scr, _, _ = kind_of(src, typed, fix)
    ok(k == 'logical')
    cases.append(('Riya\'s bill', 'Riya writes a program to add the prices of a shirt and a pair of jeans:', src, typed,
                  [('What does it print?', code(scr, 'text')),
                   ('Which kind of error is it, and why is there no message?', 'A logical error: `input()` gives strings, '
                    'and `+` joins two strings, which is allowed.'),
                   ('Correct it.', code(fix) + '\n' + code(result(fix, typed)[1], 'text'))], 'M', '11.4'))
    # 2
    src = 'total = 1200\nfriends = int(input("Friends: "))\nprint("Each pays", total / friends)\n'
    k0, s0, _, _ = result(src, ['4'])
    k1, s1, m1, _ = result(src, ['0'])
    ok(k0 == 'none' and k1 == 'run-time')
    fix = ('total = 1200\nfriends = int(input("Friends: "))\nif friends > 0:\n    print("Each pays", total / friends)\n'
           'else:\n    print("Type at least 1")\n')
    cases.append(('Arjun\'s bill splitter', 'Arjun tested his program with 4 friends and it worked:', src, ['4'],
                  [('What does it print for 4?', code(s0, 'text')),
                   ('His sister types 0. What happens, and which kind of error is it?',
                    code(s1 + m1, 'text') + '\nA run-time error: the line is correct, but 0 makes it impossible.'),
                   ('What should Arjun have tested, and how can the program be made safe?',
                    'Unusual inputs too: 0, a negative number. Check before dividing:\n\n' + code(fix) + '\n'
                    + code(result(fix, ['0'])[1], 'text'))], 'M', '11.3'))
    # 3
    src = 'n = 3\nwhile n > 0:\n    print(n)\n    n = n + 1\n'
    fix = src.replace('n = n + 1', 'n = n - 1')
    ok(result(fix)[1] == '3\n2\n1\n')
    cases.append(('The countdown that never ends', 'Meena\'s program should count down 3, 2, 1, but it keeps printing '
                  'bigger and bigger numbers:', src, [],
                  [('Which kind of error is it?', 'A logical error: no message; the loop\'s condition never becomes false.'),
                   ('How does she stop it?', 'Ctrl+C.'),
                   ('Find and correct the mistake.', '`n = n + 1` moves `n` away from 0; it should be `n = n - 1`:\n\n'
                    + code(fix) + '\n' + code(result(fix)[1], 'text'))], 'E', '11.7'))
    # 4
    src = 'm = int(input("Marks: "))\nif m >= 90:\n    prnt("Excellent")\nelif m >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n'
    ok(result(src, ['50'])[0] == 'none' and result(src, ['20'])[0] == 'none')
    k9, s9, m9, l9 = result(src, ['95'])
    ok(k9 == 'run-time' and l9 == 3)
    cases.append(('The result that worked for months', 'A school\'s result program worked for every student until the '
                  'topper typed 95:', src, ['95'],
                  [('What did the topper see?', code(s9 + m9, 'text')),
                   ('Why did nobody see the error before?', 'Line 3 runs only for 90 or more; Python checks a name only '
                    'when its line runs, so the misspelt `prnt` stayed hidden.'),
                   ('What testing rule would have found it at once?', 'Test every branch: one input for each of '
                    '`if`, `elif` and `else` (95, 50, 20).')], 'M', '11.3'))
    # 5
    src = 'price = float(input("Price: "))\nqty = int(input("Quantity: "))\nprint("Bill:", price * qty)\n'
    kq, sq, mq, lq = result(src, ['499', '2.5'])
    ok(kq == 'run-time' and lq == 2)
    kp, sp, mp, lp = result(src, ['₹499', '2'])
    ok(kp == 'run-time' and lp == 1)
    cases.append(('Typing mistakes', 'A store\'s billing program is given two wrong inputs:', src, ['499', '2.5'],
                  [('What happens when 2.5 is typed for the quantity?', code(sq + mq, 'text')),
                   ('And when ₹499 is typed for the price?', code(sp + mp, 'text')),
                   ('Are these errors in the program?', 'The program is correct for correct inputs; the inputs cannot be '
                    'converted. Such run-time errors are handled with `try` and `except` (Class XII; see '
                    '[try and except](../beyond-try-except.md)).')], 'M', '11.3'))
    body = ''
    for i, (title, intro, src, typed, parts, d, s) in enumerate(cases, 1):
        body += (f'## Case {i}: {title}{tag(d, s)}\n\n{intro}\n\n' + code(src) +
                 (f'\nTyped: {", ".join(typed)}.\n' if typed else '') + '\n')
        for j, (q, a) in enumerate(parts, 1):
            body += f'**({"abc"[j - 1]})** {q}\n\n**Answer.**' + ('\n\n' if a.startswith('```') else ' ') + f'{a}\n\n'
    return page('07-case-study.md', 'Case studies', 'Three short questions on each case.', body, len(cases))


# ================================================================ 08 identify the kind
def identify():
    # (what the program is meant to do, program, typed, corrected program for a logical error (or None), why)
    items = [
        ('Print a notice.', 'print("Sale ends today)', [], None, 'The string is never closed.'),
        ('Print the remainder of 15 divided by a number.', 'print(15 % 0)', [], None,
         '`%` also divides, and 0 cannot be a divisor.'),
        ('Print the marks with a label.', 'print("Marks: " + 95)', [], None, 'A string cannot be joined to a number.'),
        ('Print 95.5 as a whole number.', 'print(int("95.5"))', [], None, 'Text with a decimal point is not whole-number '
         'text (`int(95.5)`, without quotes, would give 95).'),
        ('Print 0 to 4.', 'for i in range(5)\n    print(i)', [], None, 'The `for` header has no colon.'),
        ('Print the total.', 'total = 100\nprint(Total)', [], None, '`Total` and `total` are different names.'),
        ('Print (5 + 3) × 2.', 'print((5 + 3) * 2', [], None, 'One bracket is never closed.'),
        ('Print the second size.', 'sizes = ["S", "M"]\nprint(sizes[2])', [], None,
         'Two items have the positions 0 and 1 only; the second is `sizes[1]`.'),
        ('Keep 5 in a name.', 'else = 5', [], None, '`else` is a keyword and cannot be a name.'),
        ('Print the area of a square of side 5.', 'side = 5\nprint("Area:", side * 2)', [],
         'side = 5\nprint("Area:", side * side)', 'The area is side × side; `side * 2` is twice the side.'),
        ('Keep two numbers.', 'x = 10\n  y = 20', [], None, 'Line 2 is indented with no block above it.'),
        ('Print how many digits 2024 has.', 'print(len(2024))', [], None, 'A number has no length; `len(str(2024))` '
         'counts the characters of its text.'),
        ('Print 1 to 5.', 'for i in range(1, 5):\n    print(i)', [], 'for i in range(1, 6):\n    print(i)',
         'The stop of `range()` is left out, so 5 is missing.'),
        ('Print "Yes" because 7 is more than 5.', 'if 7 > 5:\n    print("Yes")\nelse:\n    print("No")', [], None,
         'The test is true, so the `if` branch runs.'),
        ('Print the square of the number typed.', 'n = int(input("n: "))\nprint(n * n)', ['seven'], None,
         'The program is right; the word "seven" is not digits, so `int()` cannot convert it.'),
        ('Print the square of the number typed.', 'n = int(input("n: "))\nprint(n * n)', ['-7'], None,
         'A negative whole number is fine for `int()`, and (−7)² = 49.'),
        ('Print the price of one shirt when 4 cost ₹2000 together.', 'total = 2000\nshirts = 4\nprint("One shirt:", shirts / total)', [],
         'total = 2000\nshirts = 4\nprint("One shirt:", total / shirts)', 'The division is the wrong way round: 4 / 2000 is 0.002, '
         'but one shirt costs 2000 / 4 = 500.0.'),
        ('Print the size of -5.', 'print(abs("-5"))', [], None, '`abs()` needs a number; `"-5"` is a string.'),
        ('Count three iterations.', 'count = 0\nfor i in range(3):\n    count = count + 1\nprint(count)', [], None,
         'The counter starts at 0 and goes up once in each of the three iterations.'),
        ('Print 12 plus 1 (12 typed with spaces round it).', 'print(int("  12  ") + 1)', [], None,
         '`int()` ignores spaces at the start and end of the text.'),
        ('Print the stock of size S.', 'stock = {"S": 3}\nprint(stock["s"])', [], None,
         'Keys tell capitals from small letters: `"s"` is not `"S"`.'),
        ('Print the two words "Hi" and "there", with a space.', 'print("Hi" "there")', [], 'print("Hi", "there")',
         'Two strings side by side, with no comma, are joined into one with no space.'),
        ('Print "x" for ever.', 'while True\n    print("x")', [], None, 'No colon after `while True`.'),
        ('Add 1 to x.', 'x = 5\nx = x + "1"', [], None, 'A number and a string cannot be added: `"1"` is a string.'),
        ('Take 3 from 10 until it is no longer above 0, then print it.', 'n = 10\nwhile n > 0:\n    n = n - 3\nprint(n)',
         [], None, '10, 7, 4, 1, then -2, which ends the loop.'),
        ('Print (2³)², that is 64.', 'print(2 ** 3 ** 2)', [], 'print((2 ** 3) ** 2)',
         '`**` works from the right, so this is 2 ** 9 = 512.'),
        ('Print 10 divided by 4.', 'print(10 / 4)', [], None, '`/` gives a float: 2.5.'),
        ('Print Pass for 33 or more.', 'marks = 45\nif marks => 33:\n    print("Pass")', [], None,
         'The operator is `>=`, not `=>`.'),
        ('Print twice the price typed.', 'price = int(input("Price: "))\nprint(price * 2)', ['300'], None,
         'The price is converted with `int()` before it is doubled.'),
        ('Share ₹1200 equally among 3 items.', 'items = 3\nprint("Each:", items / 1200)', [],
         'items = 3\nprint("Each:", 1200 / items)', 'The division is the wrong way round.'),
    ]
    body = ('Each program says what it is meant to do. Is it a syntax error, a run-time error, a logical error, or no '
            'error? Where something is typed, it is given.\n\n')
    counts = {}
    for i, (meant, src, typed, fix, why) in enumerate(items, 1):
        k, scr, msg, line = kind_of(src, typed, fix)
        counts[k] = counts.get(k, 0) + 1
        sec = {'syntax': '11.2', 'run-time': '11.3', 'logical': '11.4', 'none': '11.5'}[k]
        body += (f'**Q{i}.** Meant to: {meant[0].lower() + meant[1:]}' +(f' Typed: {", ".join(typed)}.' if typed else '')
                 + tag("E" if k != "logical" else "M", sec) + '\n\n' + code(src))
        if k in ('syntax', 'run-time'):
            ans = f'{NAMES[k].capitalize()}, at line {line}: `{msg}`. {why}\n\n'
        elif k == 'logical':
            ans = f'A logical error: no message, but a wrong answer. {why} It prints:\n\n' + code(scr, 'text')
        else:
            ans = f'No error. {why} It prints:\n\n' + code(scr, 'text')
        body += f'\n**Answer.** {ans}\n'
    ok(all(counts.get(k, 0) >= 4 for k in NAMES), counts)
    return page('08-identify-the-kind.md', 'Identify the kind', 'One mark each.', body, len(items))


# ================================================================ 09 find the error and the reason
def find_error():
    items = [
        ('age = input("Age: ")\nprint("In five years:", age + 5)', ['14'], 'age = int(input("Age: "))\nprint("In five years:", age + 5)',
         '`input()` gives a string; a string and a number cannot be added.'),
        ('a = input("a: ")\nb = input("b: ")\nprint(float(a / b))', ['7', '2'],
         'a = input("a: ")\nb = input("b: ")\nprint(float(a) / float(b))',
         'The division is done before `float()`, on two strings. Convert each value first.'),
        ('print(int("3.14"))', [], 'print(float("3.14"))', '`int()` takes whole-number text only.'),
        ('x = int(input("x: "))\nprint(abs(x)', ['-4'], 'x = int(input("x: "))\nprint(abs(x))', 'A bracket is not closed.'),
        ('num = int(rawinput("Number: "))\nprint(num * 2)', ['6'], 'num = int(input("Number: "))\nprint(num * 2)',
         '`rawinput` is not a function in Python 3: `input()`.'),
        ('n = 5\nIF n > 3:\n    print("big")', [], 'n = 5\nif n > 3:\n    print("big")', 'Keywords are in small letters.'),
        ('n = 4\nif n % 2 == 0:\n    print("even")\nElse:\n    print("odd")', [],
         'n = 4\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")', '`Else` is not the keyword `else`.'),
        ('30 = num\nprint(num)', [], 'num = 30\nprint(num)', 'A name goes on the left of `=`; a value cannot be given '
         'a value.'),
        ('x = -6\nif x < 0:\n    x = *-1\nprint(x)', [], 'x = -6\nif x < 0:\n    x = x * -1\nprint(x)',
         '`*` needs a value on its left.'),
        ('total = 450\nprint("Total is" total)', [], 'total = 450\nprint("Total is", total)', 'A comma is missing between '
         'the two values.'),
        ('for i in range(1, 6):\nprint(i * i)', [], 'for i in range(1, 6):\n    print(i * i)', 'The loop body must be '
         'indented.'),
        ('marks = [40, 50]\nprint(marks[2])', [], 'marks = [40, 50]\nprint(marks[1])', 'Position 2 does not exist; the '
         'last is 1.'),
        ('stock = {"red": 5}\nprint(stock[red])', [], 'stock = {"red": 5}\nprint(stock["red"])',
         'Without quotes, `red` is a name with no value; the key is the string `"red"`.'),
        ('rate = 5\nprint("Rate: " + rate + "%")', [], 'rate = 5\nprint("Rate: " + str(rate) + "%")',
         'A number cannot be joined to strings with `+`; use `str()` or commas.'),
        ('n = 0\nprint(100 / n)', [], 'n = 4\nprint(100 / n)', 'Division by zero (here the value of `n` must change).'),
        ('print(len(12345))', [], 'print(len(str(12345)))', 'A number has no length; count the characters of its text.'),
        ('for i in range(3.0):\n    print(i)', [], 'for i in range(3):\n    print(i)', '`range()` takes whole numbers only.'),
        ('word = "SALE"\nprint(word * 1.5)', [], 'word = "SALE"\nprint(word * 2)', 'A string is repeated a whole number '
         'of times only.'),
        ('k = 12\nif k % 4 = 0:\n    print("yes")', [], 'k = 12\nif k % 4 == 0:\n    print("yes")', '`=` gives a value; '
         '`==` compares.'),
        ('Print("Welcome")', [], 'print("Welcome")', '`print` is in small letters; `Print` is an unknown name.'),
        ('stock = 5\nwhile stock >= 1\n    stock = stock - 1', [], 'stock = 5\nwhile stock >= 1:\n    stock = stock - 1', 'The `while` header has no colon.'),
        ('name = "Ravi\nprint(name)', [], 'name = "Ravi"\nprint(name)', 'The string is never closed.'),
        ('price = float(input("Price: "))\nprint(price * 1.18)', ['five hundred'], None,
         'The program is correct; the input is not a number. Type 500.'),
        ('a = 10\nb = 3\nprint("Quotient:", a // b, "Remainder:", a % B)', [],
         'a = 10\nb = 3\nprint("Quotient:", a // b, "Remainder:", a % b)', '`B` is not `b`.'),
        ('true_marks = 40\nif true_marks > 33 and True\n    print("Pass")', [],
         'true_marks = 40\nif true_marks > 33 and True:\n    print("Pass")', 'The `if` header has no colon.'),
    ]
    body = ('Each program stops with an error. Find the line, give the kind of error and the reason, and correct it. '
            'The message was made by running the program.\n\n')
    for i, (src, typed, fix, why) in enumerate(items, 1):
        k, scr, msg, line = result(src, typed)
        ok(k in ('syntax', 'run-time'), (src, k))
        sec = '11.2' if k == 'syntax' else '11.3'
        body += (f'**Q{i}.**{tag("E" if k == "syntax" else "M", sec)}' + (f' Typed: {", ".join(typed)}.' if typed else '')
                 + '\n\n' + code(src) + f'\n**Answer.** Line {line}, {NAMES[k]}: `{msg}`. *Why:* {why}')
        if fix:
            fk, fscr, fmsg, _ = result(fix, typed)
            ok(fk == 'none', (fix, fmsg))
            body += ' Corrected:\n\n' + code(fix) + '\n' + code(fscr, 'text') + '\n'
        else:
            body += '\n\n'
    return page('09-find-the-error.md', 'Find the error and the reason', 'One or two marks each.', body, len(items))


# ================================================================ 10 predict the output or the error
def predict():
    items = [
        ('print("A")\nprint(45 / 0)\nprint("B")', [], 'Line 1 runs; line 2 stops the program, so B is never printed.'),
        ('print("A")\nprint("B"\nprint("C")', [], 'A syntax error: nothing is printed, not even A.'),
        ('x = "4"\nprint(x * 3)', [], 'A string times 3 repeats it.'),
        ('x = "4"\nprint(int(x) * 3)', [], 'Converted first, then multiplied.'),
        ('for d in [5, 1, 0, 2]:\n    print(10 // d)', [], 'Two answers, then 10 // 0 stops the loop.'),
        ('total = 0\nfor i in range(1, 4):\n    total = total + i\n    print(total)', [], 'The print is inside the loop.'),
        ('n = int(input("n: "))\nprint(10 / n)', ['4'], '10 / 4.'),
        ('n = int(input("n: "))\nprint(10 / n)', ['4.0'], '`int()` refuses "4.0".'),
        ('a = input("a: ")\nprint(a * 2)', ['21'], 'The string "21" is repeated.'),
        ('print(int("0012"))', [], 'Leading zeros are allowed in text given to `int()`.'),
        ('print(float(".5"))', [], 'A float may begin with a point.'),
        ('print(int(7.9))', [], '`int()` of a float drops the fraction; no error.'),
        ('print(int("7.9"))', [], 'Text with a point is not whole-number text.'),
        ('print(int(float("7.9")))', [], 'First a float, then its whole part.'),
        ('print("Total: " + str(450))', [], '`str()` makes the number a string, so `+` joins them.'),
        ('print("Total:", 450)', [], 'A comma: a space is put between the two values.'),
        ('marks = [45, 38, 50]\nprint(marks[-1])', [], 'Position -1 is the last item; no error.'),
        ('marks = [45, 38, 50]\nprint(marks[-4])', [], 'Three items have the positions -1 to -3 only.'),
        ('x = 5\nif x > 3:\n    print("big")\nelse:\n    prnt("small")', [], 'The `else` branch never runs, so `prnt` is '
         'never checked.'),
        ('x = 1\nif x > 3:\n    print("big")\nelse:\n    prnt("small")', [], 'Now the `else` branch runs.'),
        ('print(7 // 2, 7 % 2)', [], 'Whole part and remainder.'),
        ('print(-7 // 2)', [], '`//` rounds down, towards minus infinity.'),
        ('print(0.1 + 0.2)', [], 'Floats are not stored exactly; no error, but not 0.3 either.'),
        ('print(2 ** 0.5 ** 2)', [], '`**` works from the right: 2 ** 0.25.'),
        ('print(True + True)', [], '`True` counts as 1 in arithmetic.'),
        ('print("5" + "5")', [], 'Two strings joined.'),
        ('print(5 + "5")', [], 'A number and a string cannot be added.'),
        ('print(len("") == 0)', [], 'The empty string has 0 characters.'),
        ('n = 3\nwhile n > 0:\n    print(n)\n    n = n - 2', [], '3, then 1, then n is -1 and the loop ends.'),
        ('print(10 / 2 * 5)', [], '`/` and `*` from left to right: 5.0 × 5.'),
    ]
    body = ('Write exactly what the screen shows. If the program stops with an error, write the lines printed before it '
            'and the last line of the message. Where something is typed, it is given.\n\n')
    for i, (src, typed, why) in enumerate(items, 1):
        k, scr, msg, line = result(src, typed)
        sec = {'syntax': '11.2', 'run-time': '11.3', 'none': '11.5'}[k]
        body += (f'**Q{i}.**{tag("M" if k != "none" else "E", sec)}' + (f' Typed: {", ".join(typed)}.' if typed else '')
                 + '\n\n' + code(src) + '\n**Answer.**\n\n' + code(shown_result(src, typed), 'text') + f'\n*Why:* {why}\n\n')
    return page('10-predict-the-output.md', 'Predict the output or the error', 'One mark each.', body, len(items))


# ================================================================ 11 correct the code
def correct_code():
    items = [
        ('Read two numbers and print the larger.',
         'a = int(input("a: "))\nb = int(input("b: ")\nif a > b\n    print(a)\nelse:\nprint(b)',
         'a = int(input("a: "))\nb = int(input("b: "))\nif a > b:\n    print(a)\nelse:\n    print(b)', ['4', '9'],
         ['line 2: the bracket of `int(` closed', 'line 3: a colon after the `if` header', 'line 6: `print(b)` indented '
          'into the `else` block']),
        ('Print the squares of 1 to 5.',
         'For i in range(1, 5):\n    Print(i * i)',
         'for i in range(1, 6):\n    print(i * i)', [],
         ['`For` → `for`', '`range(1, 5)` → `range(1, 6)` (5 was left out: a logical error)', '`Print` → `print`']),
        ('Read marks and print Pass from 33, else Fail.',
         'm = input("Marks: ")\nif m >= 33:\n    print("Pass")\nelse\n    print("Fail")',
         'm = int(input("Marks: "))\nif m >= 33:\n    print("Pass")\nelse:\n    print("Fail")', ['40'],
         ['line 1: `int()` round `input()` (a string cannot be compared with 33)', 'line 4: a colon after `else`']),
        ('Print the sum of the numbers typed until 0.',
         'total = 0\nwhile True:\n    n = int(input("n: "))\n    if n = 0:\n        break\n    total = total + n\nprint("Sum:" total)',
         'total = 0\nwhile True:\n    n = int(input("n: "))\n    if n == 0:\n        break\n    total = total + n\nprint("Sum:", total)',
         ['5', '7', '0'], ['line 4: `=` → `==`', 'line 7: a comma between the two values']),
        ('Print whether a number is positive, negative or zero.',
         'n = int(input("n: "))\nif n > 0:\n    print("positive")\nelif n < 0\n    print("negative")\nelse:\n    print("zero")',
         'n = int(input("n: "))\nif n > 0:\n    print("positive")\nelif n < 0:\n    print("negative")\nelse:\n    print("zero")',
         ['-3'], ['line 4: a colon after the `elif` header']),
        ('Print the price with 18% GST.',
         'price = float(input("Price: ")\ngst = price * 18 / 100\nprint("To pay:", price + GST)',
         'price = float(input("Price: "))\ngst = price * 18 / 100\nprint("To pay:", price + gst)', ['500'],
         ['line 1: the bracket of `float(` closed', 'line 3: `GST` → `gst`']),
        ('Print the even numbers from 2 to 10.',
         'for i in range(2, 10, 2)\n    print(i, end=" ")',
         'for i in range(2, 11, 2):\n    print(i, end=" ")', [],
         ['a colon after the `for` header', '`range(2, 10, 2)` → `range(2, 11, 2)` (10 was left out: a logical error)']),
        ('Count down from 5 to 1.',
         'n = 5\nwhile n >= 1\n    print(n)\n    n = n + 1',
         'n = 5\nwhile n >= 1:\n    print(n)\n    n = n - 1', [],
         ['line 2: a colon after the `while` header', 'line 4: `n + 1` → `n - 1` (the loop would never end)']),
        ('Print the average of three marks.',
         'a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\navg = a + b + c / 3\nprint("Average:", Avg)',
         'a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\navg = (a + b + c) / 3\nprint("Average:", avg)',
         ['40', '50', '60'], ['line 4: brackets round `a + b + c`', 'line 5: `Avg` → `avg`']),
        ('Print a 10% discount for bills of ₹1000 or more.',
         'bill = float(input("Bill: "))\nif bill > 1000:\n    bill = bill - bill * 10 / 100\nprint("To pay:" bill)',
         'bill = float(input("Bill: "))\nif bill >= 1000:\n    bill = bill - bill * 10 / 100\nprint("To pay:", bill)',
         ['1000'], ['line 2: `>` → `>=` (a bill of exactly 1000 got no discount: a logical error)',
                    'line 4: a comma between the two values']),
        ('Print the factorial of n.',
         'n = int(input("n: "))\nfact = 0\nfor i in range(1, n + 1):\n    fact = fact * i\nprint(Fact)',
         'n = int(input("n: "))\nfact = 1\nfor i in range(1, n + 1):\n    fact = fact * i\nprint(fact)', ['5'],
         ['line 2: `fact = 0` → `fact = 1` (a product that starts at 0 stays 0: a logical error)',
          'line 5: `Fact` → `fact`']),
        ('Print each letter of a word on its own line.',
         'word = input("Word: ")\nfor ch in word\nprint(ch)',
         'word = input("Word: ")\nfor ch in word:\n    print(ch)', ['SALE'],
         ['line 2: a colon after the `for` header', 'line 3: `print(ch)` indented into the loop']),
        ('Read a price and quantity and print the bill.',
         'price = float(input("Price: "))\nqty = input("Quantity: ")\nprint("Bill: " + price * qty)',
         'price = float(input("Price: "))\nqty = int(input("Quantity: "))\nprint("Bill:", price * qty)', ['250', '3'],
         ['line 2: `int()` round `input()`', 'line 3: a comma instead of `+` (a string and a number cannot be joined)']),
        ('Print the multiplication table of 7 up to 7 × 10.',
         'for i in range(1, 11):\n    print("7 x", i, "=", 7 x i)',
         'for i in range(1, 11):\n    print("7 x", i, "=", 7 * i)', [],
         ['`7 x i` → `7 * i` (`x` is not the multiplication operator)']),
        ('Swap two numbers and print them.',
         'a = 5\nb = 9\na = b\nb = a\nprint(a b)',
         'a = 5\nb = 9\na, b = b, a\nprint(a, b)', [],
         ['lines 3–4: `a, b = b, a` (otherwise the 5 is lost: a logical error)', 'line 5: a comma between `a` and `b`']),
    ]
    body = ('Rewrite each program after removing **all** its errors (syntax, run-time and logical) and list the '
            'corrections. Each corrected program was run; its output is shown.\n\n')
    for i, (what, wrong, right, typed, fixes) in enumerate(items, 1):
        k, _, msg, _ = result(wrong, typed)
        ok(k in ('syntax', 'run-time'), (what, k))
        rk, rscr, rmsg, _ = result(right, typed)
        ok(rk == 'none', (what, rmsg))
        body += (f'**Q{i}.** {what}{tag("M", "11.8")}' + (f' Typed: {", ".join(typed)}.' if typed else '') + '\n\n'
                 + code(wrong) + '\n**Answer.**\n\n' + code(right) + '\n' + code(rscr, 'text') + '\nCorrections: '
                 + '; '.join(fixes) + '.\n\n')
    checks_out = {'Print the squares of 1 to 5.': '1\n4\n9\n16\n25\n', 'Print the factorial of n.': 'n: 5\n120\n',
                  'Swap two numbers and print them.': '9 5\n', 'Count down from 5 to 1.': '5\n4\n3\n2\n1\n',
                  'Print a 10% discount for bills of ₹1000 or more.': 'Bill: 1000\nTo pay: 900.0\n'}
    for what, wrong, right, typed, fixes in items:
        if what in checks_out:
            ok(result(right, typed)[1] == checks_out[what], (what, result(right, typed)[1]))
    return page('11-correct-the-code.md', 'Correct the code', 'Two or three marks each.', body, len(items))


def main():
    counts = [('01-mcq.md', 'Multiple-choice questions', mcq()), ('02-fill-in.md', 'Fill in the blanks', fill_in()),
              ('03-true-false.md', 'True or false', true_false()),
              ('04-assertion-reason.md', 'Assertion and reason', assertion_reason()),
              ('05-short-answer.md', 'Short-answer questions', short_answer()),
              ('06-long-answer.md', 'Long-answer questions', long_answer()),
              ('07-case-study.md', 'Case studies', case_study()),
              ('08-identify-the-kind.md', 'Identify the kind', identify()),
              ('09-find-the-error.md', 'Find the error and the reason', find_error()),
              ('10-predict-the-output.md', 'Predict the output or the error', predict()),
              ('11-correct-the-code.md', 'Correct the code', correct_code())]
    total = sum(c for _, _, c in counts)
    idx = (f'# Chapter 11: Errors and Debugging: questions ({total})\n\nThese questions are for **learning**: every answer '
           'is directly below its question, with the reason. None of them repeats a question printed in the chapter. '
           f'Every output, every error message and every kind of error was made by running Python {PYV}; every corrected '
           'program was run.\n\n| Page | Questions |\n|---|:-:|\n' + ''.join(f'| [{t}]({f}) | {c} |\n' for f, t, c in counts)
           + '\nThe flowcharts of the **printed** programs and questions are on their own page: [the flowcharts of the '
           'programs](../practice-flowcharts-of-the-programs.md). To practise the four kinds with buttons, try [Which kind of error?]'
           '(../see-it-which-kind-of-error.md).\n')
    (Q / 'index.md').write_text(idx, encoding='utf-8')
    print('total', total, checks[0], 'checks')


if __name__ == '__main__':
    main()
