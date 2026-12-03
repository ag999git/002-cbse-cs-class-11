"""Chapter 11, O11 (QR 1110): the flowchart of every printed question that has a program (3 Dec 2026; rule 6.33, decision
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
    ok(text == out and (err or '') == perr, (it.key, typed))
    lines = [ln for ln in out.split('\n') if ln != '']
    shown = ' / '.join(f'`{o}`' for o in lines) if lines else 'nothing printed'
    if err:
        shown += f', then Python stops at box {stop}: `{err}`'
    return (', '.join(typed) if typed else '(no input)') + ' → ' + shown


def render(it, lab, question, answer, level='##'):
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
    ok(e == (err or ''), (it.key, e, err))
    shown = out + (f'{e}\n' if e else '')
    t += '*The screen' + (f' for {", ".join(typed)}' if typed else '') + ':*\n\n' + code(shown or '(nothing printed)', 'text') + '\n'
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
    ('q5', 'Q5 [2]', 'Rewrite the following code after removing the errors and underline each correction: '
     '`n = int(input("n: "))` / `for i in range(1, n + 1)` / `if i % 2 = 0:` (indented) / `print(i, "is even")` '
     '(indented twice).',
     'The colon after the `for` header, and `==` to compare in the `if`. The `for` loop is drawn in its `while` form '
     '(Chapter 10): `i` starts at 1, the test `i ≤ n`, the update `i = i + 1`; inside it the decision prints only the even '
     'numbers.'),
    ('q6', 'Q6 [3]', 'Rewrite the following code after removing the errors and underline each correction (a bill of 0 ends '
     'the input): `total = 0` / `count = 0` / `While True:` / `bill = float(input("Bill: ")` / `if bill == 0:` / `break` / '
     '`total = total + bill` / `count = count + 1` / `print("Bills:", count "Total:", total)`.',
     '`while` in small letters; the bracket of `float(` closed; a comma between `count` and `"Total:"`. `while True:` has no '
     'test at the top: the arrow back goes to the input box, and the only way out is the `break` when 0 is typed.'),
    ('q7', 'Q7 [3], as given', 'Identify the kind of each error and correct it: `a = int(input("a: "))` / '
     '`b = int(input("b: "))` / `print("Average:", a + b / 2)` / `print("Ratio:", a / b)`.',
     'The given program has no syntax error, so it runs. For 450 and 1200 it prints a wrong average, 1050.0 (a **logical** '
     'error: `/` is done before `+`). For 6 and 0 it prints the wrong average and then stops at box 4 with a '
     '`ZeroDivisionError` (a **run-time** error).'),
    ('q7-fixed', 'Q7 [3], corrected', 'The same program with both errors corrected: brackets round `a + b`, and the ratio '
     'printed only when `b` is not 0.',
     'For 450 and 1200 the average is 825.0; for 6 and 0 the average is 3.0 and the ratio is not attempted, so the program '
     'ends normally.'),
    ('q8', 'Q8 [4], as written', "A student's program is meant to print the largest of the numbers typed until 0: "
     '`x = int(input("Number: "))` / `big = x` / `while x != 0:` / `x = int(input("Number: "))` / `if x > big:` / '
     '`big = x` / `print("Largest:", big)` (indented into the `if`). For 9, 4, 2, 0 it prints no answer at all. Find the '
     'logical error and correct the program.',
     'The output box is inside the Yes branch of the decision, so it is reached only when a larger number comes. With 9, '
     '4, 2, 0 no larger number comes after 9: the orange path never enters the output box.'),
    ('q8-fixed', 'Q8 [4], corrected', 'The same program with `print("Largest:", big)` moved back to the left edge, after the '
     'loop.',
     'The output box is now after the loop, on the No arrow of `x != 0`: it runs once, when 0 is typed. `Largest: 9`.'),
]


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the questions', 'Practice, all sections',
             'Every printed question of Chapter 11 that has a program, with its flowchart, the program matched to the '
             'boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. When a program stops with a **run-time error**, the orange path ends at the box whose line Python could '
          'not carry out, and the boxes after it stay pale. A program with a **syntax error** never runs, so it has no '
          'path: its flowchart is drawn for the corrected program.\n\n'
          '**Check yourself questions.** The Check yourself questions of this chapter have one-line programs only (such as '
          '`print("Marks: " + 45)`); a one-box flowchart would show nothing, so they are not drawn here.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n' for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer)
    # facts stated in the answers, checked
    ok(F.run_py(items['q-ec'].program, ['33'])[0].endswith('Pass\n'))
    ok(F.run_py(items['q7'].program, ['450', '1200'])[0] == 'Average: 1050.0\nRatio: 0.375\n')
    ok(F.run_py(items['q7'].program, ['6', '0'])[1] == 'ZeroDivisionError: division by zero')
    ok(F.walk(items['q7'], ['6', '0'])[3] == 4)
    ok(F.run_py(items['q7-fixed'].program, ['450', '1200'])[0].startswith('Average: 825.0'))
    ok(F.run_py(items['q7-fixed'].program, ['6', '0']) == ('Average: 3.0\n', ''))
    ok(F.run_py(items['q8'].program, ['9', '4', '2', '0'])[0] == '')
    ok(F.run_py(items['q8-fixed'].program, ['9', '4', '2', '0'])[0] == 'Largest: 9\n')
    write('practice-question-flowcharts.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
