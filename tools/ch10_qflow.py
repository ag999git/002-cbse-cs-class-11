"""Chapter 10, O11 (QR 1011): the flowchart of every printed question that has a program or a loop (3 Dec 2026; rule
6.33 and decision (b) of 2 Dec). Each question: stated in full (rule 6.31), its flowchart (made from the program by
tools/ch10_flow.py, boxes numbered, the path of one input in orange), the program with a table of which box is which
line, the screen for that input, the answer, and what other inputs print (every value run here).
render() is shared with tools/ch10_pages.py, which shows the flowcharts of the chapter's own programs on the section pages.
Run from the repository root:  python tools/ch10_qflow.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F  # noqa: E402
from ch10_common import checks, code, head, ok, screen, write  # noqa: E402

Q = [
    ('q-ec-sum', 'Exam Corner, write code [3]', 'Write a program to read n and print the sum 1 + 1/2 + 1/3 + … + 1/n.',
     '`total` starts at 0 before the loop. The `for` loop is drawn in its `while` form: `i` starts at 1, the test '
     '`i ≤ n` is asked before every iteration, and `i = i + 1` is the update. Each iteration adds the next term, `1 / i`. '
     'The range is `range(1, n + 1)` because the stop is left out.'),
    ('q-ec-table', 'Exam Corner, write code [2]', 'Write a program to print the multiplication table of a number read from '
     'the user, from × 1 to × 10.',
     'Ten iterations, known before the loop starts, so a `for` loop: `i` from 1 while `i ≤ 10`. The output box prints one '
     'line of the table per iteration.'),
    ('q-ec-rewrite', 'Exam Corner, rewrite [2]', 'Rewrite using a `for` loop: `x = 20`, `while x >= 5:`, `print(x)`, '
     '`x = x - 5`.',
     '`for x in range(20, 0, -5):` with `print(x)` in its block. A negative step, so the test is `x > 0` and the update '
     '`x = x − 5`. It prints 20, 15, 10 and 5, exactly as the `while` loop does.'),
    ('q1', 'Q1 [1]', 'What is printed by `for i in range(20, 30, 4): print(i)`?',
     '20, 24 and 28, each on its own line. After 28 the update makes `i` 32, and the test says No: 32 is past the stop.'),
    ('q2', 'Q2 [1]', 'How many iterations does `k = 1` / `while k < 50:` / `k = k * 3` make?',
     'Four. The trace table shows the test is Yes for `k` = 1, 3, 9 and 27, and No for 81. The program prints nothing: '
     'open it in [Watch the loop](see-it-watch-the-loop.md) to see the four iterations.'),
    ('q5', 'Q5 [2]', 'Rewrite using a `while` loop: `for i in range(3, 16, 4): print(i)`.',
     '`i = 3`, then `while i < 16:` with `print(i)` and `i = i + 4` in its block. The start becomes the first assignment, the '
     'stop the test (`<`, because the stop is left out), the step the update. Both print 3, 7, 11, 15.'),
    ('q6', 'Q6 [2]', 'Predict the output: `for i in range(1, 4):` with, in its block, `for j in range(i):` / '
     '`print(i, end="")` and then `print()`.',
     'Three lines: `1`, `22`, `333`. For each `i` the inner loop runs `i` times and prints `i` without a new line; '
     '`print()` then ends the row. In the flowchart the inner loop is the small loop inside the big one.'),
    ('q7', 'Q7 [2]', 'Find the errors and correct them: `n = 5`, `While n > 0`, `print(n)` (indented), `n = n - 1` '
     '(not indented).',
     '`while` in lower case, with a colon: `while n > 0:`; and `n = n - 1` indented into the body. The flowchart is of the '
     'corrected program: the update is inside the loop, so the arrow back starts after it. It prints 5, 4, 3, 2, 1.'),
    ('q8', 'Q8 [3]', 'Write a program to print the pattern 1 / 1 2 / 1 2 3 / 1 2 3 4 (one row per line), for n rows read '
     'from the user.',
     'Two loops: the outer one counts the rows (`r` from 1 to n), the inner one prints 1 to `r` in a row with `end=" "`; '
     '`print()` ends the row. Each row has one number more than the one before, so the inner stop depends on `r`.'),
    ('q10', 'Q10 [4]', 'Write a program to read a number and print all its factors, then say how many there are.',
     'The loop tries every `d` from 1 to n. The decision inside it keeps those that divide `n` exactly (`n % d == 0`): '
     'only on its Yes side is `d` printed and counted. The counter starts at 0 before the loop.'),
    ('q11', 'Q11 [4]', 'Write a program that reads numbers until the user types a negative number, then prints how many '
     'were even and how many odd (the negative number is not counted).',
     'The number of inputs is not known, so `while True:` with the test in the middle: there is no decision at the top, '
     'and the arrow back goes to the input box. The first decision is the way out (`break` on a negative number); only '
     'after it are the numbers counted. 0 is even.'),
    ('q12', 'Q12 [4]', 'Write a program to print the first n terms of the series 1, 4, 9, 16, … and their sum.',
     'The i-th term is i², for i = 1 to n: each iteration prints the square (with a space, on the same line) and adds it to '
     'the sum. After the loop, `print()` ends the line and the sum is printed.'),
    ('cy-x10', 'Check yourself, section 10.2', 'How many times does `while x > 10:` run when `x` starts at 3?',
     '0 times. The test is asked first and is No at once, so the arrow from the decision goes straight out of the loop: '
     'the trace table has a single row.'),
    ('cy-range', 'Check yourself, section 10.5', 'How many iterations does `for k in range(3, 18, 4):` make?',
     'Four: 3, 7, 11, 15. After 15 the update makes `k` 19, past the stop.'),
    ('cy-rewrite', 'Check yourself, section 10.6', 'Rewrite with `for`: `n = 5`, `while n >= 1:`, `print(n)`, `n = n - 1`.',
     '`for n in range(5, 0, -1):` with `print(n)` in its block. The flowchart of the `for` is exactly the `while` you '
     'started from: start 5, test `n > 0`, update `n = n − 1`.'),
    ('cy-continue', 'Check yourself, section 10.7', 'What does `for n in range(1, 6):` print if its body is '
     '`if n == 3: continue` and then `print(n)`?',
     '1, 2, 4, 5. For 3 the Yes arrow of the decision skips the print and goes straight to the update.'),
    ('cy-nested', 'Check yourself, section 10.8', 'How many times does `print()` run in `for i in range(4):` / '
     '`for j in range(3):` / `print(i * j)`?',
     '12 times: the inner loop makes 3 iterations for each of the 4 iterations of the outer loop.'),
    ('cy-count0', 'Check yourself, section 10.9', 'A digit counter is built like digits.py: `count = 0`, then `while m > 0:` '
     'with `count = count + 1` and `m = m // 10`. What does it give for 0? Is that right?',
     '0, but 0 has one digit. For 0 the test is No at once and the body never runs. Always test the input for which a loop '
     'runs 0 times.'),
]


def numbered(src):
    ls = src.rstrip('\n').split('\n')
    return '\n'.join(f'{i:>2}  {ln}' for i, ln in enumerate(ls, 1))


def box_table(it):
    rows = '| Box | What it does | Line of the program |\n|:-:|---|---|\n'
    plines = it.program.split('\n')
    for x in it.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        ls = it.lines[x.num]
        rows += (f'| {x.num} | {x.text.replace(chr(10), " ")} | ' + '; '.join(f'{n}: `{plines[n - 1].strip()}`' for n in ls)
                 + ' |\n')
    for x in it.algo.nodes:                # while True: no box of its own, only the arrow back
        h = getattr(x, 'head', None)
        if h and x.kind != 'decision':
            rows += f'| – | The arrow back to box {x.num} (no box: there is no test) | {h}: `{plines[h - 1].strip()}` |\n'
    return rows + '\n'


def shown_screen(it, typed):
    out, err = screen(it.program, typed)
    ok(err == '', (it.key, typed, err))
    return out


def render(it, lab, question, answer, level='##', title=None):
    """One block: heading, question or problem, flowchart with the orange path, program, box table, screen, answer, others."""
    ok(F.verify(it) > 0)
    _, p = F.draw(it, path=True)
    typed = it.path or []
    t = f'{level} {title or it.title} {{#{it.key}}}\n\n*{lab}.* {question}\n\n'
    alt = f'the path of {", ".join(typed)} in orange' if typed else 'its path in orange'
    t += f'![Flowchart of {it.title}: {alt}](../../assets/images/ch10/{p.name}){{ width="480" }}\n\n'
    t += (f'*The orange path is the run with the input {", ".join(typed)}.*\n\n' if typed else
          '*The orange path is the run of the program (it reads nothing).*\n\n')
    t += code(numbered(it.program), 'text') + '\n' + box_table(it)
    t += '*The screen' + (f' for {", ".join(typed)}' if typed else '') + ':*\n\n' + code(shown_screen(it, typed) or '(nothing printed)', 'text') + '\n'
    t += f'**Answer.** {answer}\n\n'
    others = []
    for ex in it.examples:
        if ex == typed:
            continue
        out = F.run_py(it, ex)
        _, text, err = F.walk(it.algo, ex, kinds=it.kinds)
        ok(err is None and text == out, (it.key, ex))
        lines = [ln for ln in out.split('\n') if ln != '']
        others.append(f'{", ".join(ex)} → ' + (' / '.join(f'`{o}`' for o in lines) if lines else 'nothing printed'))
    if others:
        t += '*Other inputs:* ' + '; '.join(others) + '.\n\n'
    t += f'*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "{it.title}".*\n\n'
    return t


def build():
    items = F.build()
    t = head('Practice: the flowcharts of the questions', 'Practice, all sections',
             'Every printed question of Chapter 10 that has a program or a loop, with its flowchart, the program matched '
             'to the boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. A `for` loop over a range is drawn in its `while` form (section 10.6): the start, the test, the update.\n\n'
          '**Drawing a loop in the exam.** One diamond for the test, with Yes going into the body and No leaving the loop; '
          'after the last box of the body, an arrow goes **back up** to the line just above the diamond. A `break` is an '
          'arrow from inside the body to the first box after the loop. For `while True:` there is no diamond at the top: '
          'the arrow back goes to the first box of the body, and the only way out is the `break`. Number the boxes, and '
          'make sure every path can reach Stop.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n' for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer)
    # facts stated in the answers, checked
    ok(F.run_py(items['q-ec-rewrite'], []).split() == ['20', '15', '10', '5'])
    ok(F.run_py(items['q1'], []).split() == ['20', '24', '28'])
    _, its, _, _ = __import__('ch10_player').walk(items['q2'], [])
    ok([r[2] for r in its] == ['Yes'] * 4 + ['No'])
    ok(F.run_py(items['q5'], []).split() == ['3', '7', '11', '15'])
    ok(F.run_py(items['q6'], []).split('\n')[:3] == ['1', '22', '333'])
    ok(F.run_py(items['q7'], []).split() == ['5', '4', '3', '2', '1'])
    ok(F.run_py(items['cy-x10'], []) == 'x: 3\n')
    ok(F.run_py(items['cy-range'], []).split() == ['3', '7', '11', '15'])
    ok(F.run_py(items['cy-continue'], []).split() == ['1', '2', '4', '5'])
    ok(len(F.run_py(items['cy-nested'], []).split()) == 12)
    ok(F.run_py(items['cy-count0'], ['0']) == 'Digits: 0\n')
    write('practice-question-flowcharts.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    raise SystemExit('Since Chapter 10 v7 the page is written by ch10_progflow.py; this module only gives render().')
