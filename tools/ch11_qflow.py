"""Chapter 11, O11 (QR 1110): the flowcharts of the programs (book v6, 20 Dec 2026: the sections' programs linked, the
questions under v6's numbers, Q11 added; first made 3 Dec 2026 as the flowcharts of the questions; rule 6.33, decision
(b) of 2 Dec; online plan ch11-online-plan-v4-1.md, O-D approved). Each question is stated in full (rule 6.31) and shown
with its flowchart (made from the program by tools/ch11_flow.py, boxes numbered, the path of one input in orange), the
program with a table of which box is which line, the screen, the answer and what other inputs give. A program that stops
with a run-time error is drawn up to the box where Python stops. A program with a syntax error never runs, so its
flowchart is the corrected program's (Anurag: a printed question may appear again online when it is shown with its
flowchart).
render() is shared with tools/ch11_pages.py. Run from the repository root:  python tools/ch11_qflow.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch11_flow as F  # noqa: E402
from ch11_common import checks, code, head, numbered, ok, screen, write  # noqa: E402


def box_table(it):
    rows = '| Box | What it does | Line of the program |\n|:-:|---|---|\n'
    plines = it.program.split('\n')
    for x in it.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        ls = it.lines[x.num]
        rows += (f'| {x.num} | {x.text.replace(chr(10), " ")} | '
                 + '; '.join(f'{n}: `{plines[n - 1].strip()}`' for n in ls) + ' |\n')
    for x in it.algo.nodes:                 # while True: no box of its own, only the arrow back
        h = getattr(x, 'head', None)
        if h and x.kind != 'decision':
            rows += f'| – | The arrow back to box {x.num} (no box: there is no test) | {h}: `{plines[h - 1].strip()}` |\n'
    return rows + '\n'


def one_run(it, typed):
    """'typed → what it prints', or the error where it stops (flowchart run = Python run, checked)."""
    boxes, text, err, stop = F.walk(it, typed)
    out, perr = F.run_py(it.program, typed)
    ok(text == out and ((err or '') == perr or (err and perr.startswith(err + '. Did you mean'))), (it.key, typed))
    lines = [ln for ln in out.split('\n') if ln != '']
    shown = ' / '.join(f'`{o}`' for o in lines) if lines else 'nothing printed'
    if err:
        shown += f', then Python stops at box {stop}: `{err}`'
    return (', '.join(typed) if typed else '(no input)') + ' → ' + shown


def trace_md(it, typed):
    """The trace table of one run: one row per box, the values after the box (a changed value in bold), the answer of a
    decision, what an output box printed. Made by the flowchart's own run, which verify() checks against Python."""
    rec = []
    _, text, err, _ = F.walk(it, typed, rec)
    out, perr = F.run_py(it.program, typed)
    ok(text == out and not err and not perr, (it.key, typed))
    names = []
    for _, _, _, env, _ in rec:
        names += [k for k in env if k not in names]
    t = '| Step | Box | ' + ' | '.join(f'`{v}`' for v in names) + ' | Answer or output |\n|:-:|---|' + ':-:|' * len(names) + '---|\n'
    before = {}
    for step, (num, kind, txt, env, res) in enumerate(rec, 1):
        cells = []
        for v in names:
            if v not in env:
                cells.append('')
            else:
                val = repr(env[v]) if isinstance(env[v], str) else str(env[v])
                cells.append(f'**{val}**' if before.get(v, object()) != env[v] else val)
        t += f'| {step} | {num}: {txt.replace(chr(10), " ").replace("|", "/")} | ' + ' | '.join(cells) + f' | {res} |\n'
        before = env
    return t + '\n'


def render(it, lab, question, answer, level='##', trace=False):
    """One block: heading, question, flowchart with the orange path, program, box table, screen, answer, other inputs."""
    ok(F.verify(it) > 0)
    _, p = F.draw(it)
    typed = it.path or []
    boxes, _, err, stop = F.walk(it, typed)
    t = f'{level} {it.title} {{#{it.key}}}\n\n*{lab}.* {question}\n\n'
    alt = f'the path of {", ".join(typed)} in orange' if typed else 'its path in orange'
    t += f'![Flowchart of {it.title}: {alt}](../../assets/images/ch11/{p.name}){{ width="480" }}\n\n'
    if err:
        t += (f'*The orange path is the run with the input {", ".join(typed)}. It ends at box {stop}: Python cannot carry '
              f'out that line and stops with `{err}`. The pale boxes were never reached.*\n\n')
    elif typed:
        t += f'*The orange path is the run with the input {", ".join(typed)}.*\n\n'
    else:
        t += '*The orange path is the run of the program (it reads nothing).*\n\n'
    t += code(numbered(it.program), 'text') + '\n' + box_table(it)
    out, e = screen(it.program, typed)
    ok(e == (err or '') or (err and e.startswith(err + '. Did you mean')), (it.key, e, err))
    shown = out + (f'{e}\n' if e else '')
    t += '*The screen' + (f' for {", ".join(typed)}' if typed else '') + ':*\n\n' + code(shown or '(nothing printed)', 'text') + '\n'
    if trace:
        t += (f'*The trace table for {", ".join(typed) if typed else "the run"}* (a value in bold has just '
              'changed):\n\n' + trace_md(it, typed))
    t += f'**Answer.** {answer}\n\n'
    others = [one_run(it, ex) for ex in it.examples if ex != typed]
    if others:
        t += '*Other inputs:* ' + '; '.join(others) + '.\n\n'
    return t


Q = [
    ('q-ec', 'Exam Corner, rewrite [2]', 'Rewrite the following code after removing the errors and underline each correction: '
     '`marks = int(input("Marks: "))` / `if marks >= 33` / `print("Pass")` (indented) / `Else:` / `print("Fail")` '
     '(indented).',
     'Two corrections: the colon after `if marks >= 33`, and `else` in small letters. The flowchart is of the corrected '
     'program (the given one never runs: Python finds the missing colon first). 33 is the edge value: `>=` makes it a pass.'),
    ('q6', 'Q6 [2]', 'Rewrite the following code after removing the errors and underline each correction: '
     '`n = int(input("n: "))` / `for i in range(1, n + 1)` / `if i % 2 = 0:` (indented) / `print(i, "is even")` '
     '(indented twice).',
     'The colon after the `for` header, and `==` to compare in the `if`. The `for` loop is drawn in its `while` form '
     '(Chapter 10): `i` starts at 1, the test `i ≤ n`, the update `i = i + 1`; inside it the decision prints only the even '
     'numbers.'),
    ('q7', 'Q7 [3]', 'Rewrite the following code after removing the errors and underline each correction (a bill of 0 ends '
     'the input): `total = 0` / `count = 0` / `While True:` / `bill = float(input("Bill: ")` / `if bill == 0:` / `break` / '
     '`total = total + bill` / `count = count + 1` / `print("Bills:", count "Total:", total)`.',
     '`while` in small letters; the bracket of `float(` closed; a comma between `count` and `"Total:"`. `while True:` has no '
     'test at the top: the arrow back goes to the input box, and the only way out is the `break` when 0 is typed.'),
    ('q8', 'Q8 [3], as given', 'Identify the kind of each error and correct it: `a = int(input("a: "))` / '
     '`b = int(input("b: "))` / `print("Average:", a + b / 2)` / `print("Ratio:", a / b)`.',
     'The given program has no syntax error, so it runs. For 450 and 1200 it prints a wrong average, 1050.0 (a **logical** '
     'error: `/` is done before `+`). For 6 and 0 it prints the wrong average and then stops at box 4 with a '
     '`ZeroDivisionError` (a **run-time** error).'),
    ('q8-fixed', 'Q8 [3], corrected', 'The same program with both errors corrected: brackets round `a + b`, and the ratio '
     'printed only when `b` is not 0.',
     'For 450 and 1200 the average is 825.0; for 6 and 0 the average is 3.0 and the ratio is not attempted, so the program '
     'ends normally.'),
    ('q11-flag', 'Q11 [3], the syntax errors corrected, `Flag` left as given',
     'The program meant to say whether a number is prime: `n = int(input("Number: "))` / `flag = 0` / '
     '`for i in range(2, n)` / `if n % i == 0:` (indented) / `Flag = 1` (indented twice) / `break` (indented twice) / '
     '`if flag = 0:` / `print(n, "is prime")` (indented) / `else` / `print(n, "is not prime")` (indented). Here the three '
     'syntax errors are corrected (the colons on lines 3 and 9, `==` on line 7) but line 5 still says `Flag = 1`.',
     'The program now runs, and that is how the logical error shows itself. For 9, box 5 gives 1 to a **new** name, `Flag`; '
     '`flag` stays 0, so the decision of line 7 takes its Yes arrow and the program says `9 is prime`. No message appears: '
     'only a test with a number that is not prime finds this error.'),
    ('q11', 'Q11 [3], corrected', 'The same program with all four errors corrected (line 5 now `flag = 1`).',
     'For 9 the loop finds 3 divides 9, box 5 sets `flag` to 1 and `break` leaves the loop: `9 is not prime`. For 7 no `i` '
     'from 2 to 6 divides it, so `flag` stays 0: `7 is prime`. For 2, `range(2, 2)` is empty, the loop body never runs, and '
     'the program says `2 is prime`.'),
    ('q12', 'Q12 [4], as written', "A student's program is meant to print the largest of the numbers typed until 0: "
     '`x = int(input("Number: "))` / `big = x` / `while x != 0:` / `x = int(input("Number: "))` / `if x > big:` / '
     '`big = x` / `print("Largest:", big)` (indented into the `if`). For 9, 4, 2, 0 it prints no answer at all. Find the '
     'logical error and correct the program.',
     'The output box is inside the Yes branch of the decision, so it is reached only when a larger number comes. With 9, '
     '4, 2, 0 no larger number comes after 9: the orange path never enters the output box.'),
    ('q12-fixed', 'Q12 [4], corrected', 'The same program with `print("Largest:", big)` moved back to the left edge, after the '
     'loop.',
     'The output box is now after the loop, on the No arrow of `x != 0`: it runs once, when 0 is typed. `Largest: 9`.'),
]

CY = [  # the Check yourself questions that have code (printed in book v6), each made into a whole program where needed
    ('cy-112', 'Check yourself 11.2 (2)', 'Find the syntax error: `while n > 0` (followed by an indented block). Here it is '
     'made into a whole program that counts down from n, with the colon put in.',
     'The colon is missing: `while n > 0:`. Corrected, the loop prints n, n − 1, … 1; for 0 the test is False at once and '
     'nothing is printed.'),
    ('cy-113', 'Check yourself 11.3 (1)', 'Which error does `print("Marks: " + 45)` give, and how is it cured?',
     '`TypeError`: a string and a number cannot be joined with `+`. The one-box flowchart shows it: Python stops at box 1 and '
     'nothing is printed. Write `print("Marks:", 45)` or `"Marks: " + str(45)`.'),
    ('cy-114', 'Check yourself 11.4 (2), as given', '`average = a + b / 2` gives 1050.0 for 450 and 1200. Correct it. Here '
     'the line is put in a whole program that reads `a` and `b`.',
     'No message: the program ends normally with the wrong answer, 1050.0. That is a logical error: `/` is done before `+`.'),
    ('cy-114-fixed', 'Check yourself 11.4 (2), corrected', 'The same program with brackets round `a + b`.',
     '`average = (a + b) / 2` gives 825.0 for 450 and 1200.'),
    ('cy-115', 'Check yourself 11.5 (2)', 'Name the kind: `print(totl)` when the variable is `total`.',
     'A run-time error (`NameError`): the name `totl` was never given a value. Box 1 runs; Python stops at box 2, and Python '
     '3.12 adds the hint "Did you mean: \'total\'?".'),
    ('cy-118', 'Check yourself 11.8 (1), corrected', 'Correct and underline: `while x > 0` / `print(x)` / `x = x - 1` (the last '
     'two lines indented). Here an input line is added so that `x` has a value.',
     'The only error is the missing colon: `while x > 0:`. Corrected, for 3 it prints 3, 2, 1; for 0 it prints nothing.'),
    ('cy-118b', 'Check yourself 11.8 (2)', 'Why is `print("Total" + 50)` worth checking in a "find the errors" question?',
     'A string and a number cannot be joined with `+`: a `TypeError` when the line runs, so Python stops at box 1. Write '
     '`print("Total", 50)`.'),
]

SECTIONS = [  # (key, where in the book, page of its section)
    ('percent', 'Section 11.3', 'more-11-3-run-time.md'),
    ('noclass', 'Section 11.3', 'more-11-3-run-time.md'),
    ('marks3', 'Section 11.4', 'more-11-4-logical.md'),
    ('marks3-fixed', 'Section 11.4', 'more-11-4-logical.md'),
    ('sum1n', 'Section 11.4', 'more-11-4-logical.md'),
    ('sum1n-fixed', 'Section 11.4', 'more-11-4-logical.md'),
    ('three', 'Section 11.5', 'more-11-5-three-kinds.md'),
    ('three-fixed', 'Section 11.5', 'more-11-5-three-kinds.md'),
    ('line2', 'Section 11.6', 'more-11-6-reading-errors.md'),
    ('line2-fixed', 'Section 11.6', 'more-11-6-reading-errors.md'),
    ('average', 'Section 11.6, Figure 11.4', 'more-11-6-reading-errors.md'),
    ('we1', 'Section 11.8, Worked example 1', 'more-11-8-correcting-code.md'),
    ('we2', 'Section 11.8, Worked example 2', 'more-11-8-correcting-code.md'),
    ('we3', 'Section 11.8, Worked example 3', 'more-11-8-correcting-code.md'),
]

def build():
    items = F.items()
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 11, in the sections and in the questions, with its flowchart. The programs of the '
             'sections are drawn on their section pages (linked below); the programs of the questions are drawn here, with '
             'the program matched to the boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. When a program stops with a **run-time error**, the orange path ends at the box whose line Python could '
          'not carry out, and the boxes after it stay pale. A program with a **syntax error** never runs, so it has no '
          'path: its flowchart is drawn for the corrected program.\n\n'
          '**Questions not drawn.** Q1 to Q5, Q9 and Q10 at the end of the chapter ask about single lines (such as '
          '`print([5, 8][2])`) whose answer is the name of an error; the Check yourself programs below show how such a '
          'line looks as a flowchart.\n\n')
    t += '## The programs of the sections\n\nEach link opens the flowchart on the page of its section.\n\n'
    t += '| Program | Where in the book |\n|---|---|\n' + ''.join(
        f'| [{items[k].title}]({pg}#{k}) | {where} |\n' for k, where, pg in SECTIONS) + '\n'
    t += '## The programs of the questions\n\n'
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n' for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer, level='###')
    t += ('## The programs of the Check yourself questions\n\nThe Check yourself questions that have code. A line '
          'given alone in the book is drawn as it is; where the book gives a single line of a bigger program, an '
          'input line is added so that it can run, and the question says so.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n' for k, lab, _, _ in CY) + '\n'
    for key, lab, question, answer in CY:
        t += render(items[key], lab, question, answer, level='###')
    # facts stated in the answers, checked
    ok(F.run_py(items['q-ec'].program, ['33'])[0].endswith('Pass\n'))
    ok(F.run_py(items['q8'].program, ['450', '1200'])[0] == 'Average: 1050.0\nRatio: 0.375\n')
    ok(F.run_py(items['q8'].program, ['6', '0'])[1] == 'ZeroDivisionError: division by zero')
    ok(F.walk(items['q8'], ['6', '0'])[3] == 4)
    ok(F.run_py(items['q8-fixed'].program, ['450', '1200'])[0].startswith('Average: 825.0'))
    ok(F.run_py(items['q8-fixed'].program, ['6', '0']) == ('Average: 3.0\n', ''))
    ok('Flag = 1' in items['q11-flag'].program and 'Flag' not in items['q11'].program)
    ok(F.run_py(items['q11-flag'].program, ['9'])[0].endswith('9 is prime\n'))
    ok(F.run_py(items['q11'].program, ['9'])[0].endswith('9 is not prime\n'))
    ok(F.run_py(items['q11'].program, ['7'])[0].endswith('7 is prime\n'))
    ok(F.run_py(items['q11'].program, ['2'])[0].endswith('2 is prime\n'))
    ok(F.run_py(items['q12'].program, ['9', '4', '2', '0'])[0] == '')
    ok(F.run_py(items['q12-fixed'].program, ['9', '4', '2', '0'])[0] == 'Largest: 9\n')
    ok(F.run_py(items['cy-114'].program, ['450', '1200'])[0] == '1050.0\n')
    ok(F.run_py(items['cy-114-fixed'].program, ['450', '1200'])[0] == '825.0\n')
    ok(F.run_py(items['cy-115'].program, [])[1].endswith("Did you mean: 'total'?"))
    ok(F.run_py(items['cy-118'].program, ['3'])[0] == '3\n2\n1\n')
    for k, _, pg in SECTIONS:
        ok(k in items, k)
    write('practice-flowcharts-of-the-programs.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
