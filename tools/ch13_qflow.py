"""Chapter 13, O15 (QR 1312): the flowchart of every printed question that has a program (4 Dec 2026; rule 6.33, decision
(b) of 2 Dec; online plan ch13-online-plan-v4-1.md, O-D approved). Each question is stated in full (rule 6.31) and shown
with its flowchart (made from the program by tools/ch13_flow.py, boxes numbered, the path of one input in orange), the
program with a table of which box is which line, the screen, the answer and what other inputs give.
render() is shared with tools/ch13_pages.py. Run from the repository root:  python tools/ch13_qflow.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch13_flow as F  # noqa: E402
from ch13_common import checks, code, head, numbered, ok, screen, write  # noqa: E402


def box_table(it):
    rows = '| Box | What it does | Line of the program |\n|:-:|---|---|\n'
    plines = it.program.split('\n')
    for x in it.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        ls = it.lines[x.num]
        rows += (f'| {x.num} | {x.text.replace(chr(10), " ").replace("|", chr(92) + "|")} | '
                 + '; '.join(f'{n}: `{plines[n - 1].strip()}`'.replace('|', '\\|') for n in ls) + ' |\n')
    for x in it.algo.nodes:                 # while True: no box of its own, only the arrow back
        h = getattr(x, 'head', None)
        if h and x.kind != 'decision':
            rows += f'| – | The arrow back to box {x.num} (no box: there is no test) | {h}: `{plines[h - 1].strip()}` |\n'
    return rows + '\n'


def typed_text(typed):
    return ', '.join(f'"{t}"' for t in typed)


def one_run(it, typed):
    """'typed → what it prints' (flowchart run = Python run, checked)."""
    boxes, text, err, stop = F.walk(it, typed)
    out, perr = F.run_py(it.program, typed)
    ok(text == out and (err or '') == perr, (it.key, typed))
    lines = [ln for ln in out.split('\n') if ln != '']
    shown = ' / '.join(f'`{o}`' for o in lines) if lines else 'nothing printed'
    if err:
        shown += f', then Python stops at box {stop}: `{err}`'
    return (typed_text(typed) if typed else '(no input)') + ' → ' + shown


NOTES = {
    'number': ('*Box note:* the line `nums.append(int(input(...)))` is drawn as two boxes: the input, which the flowchart '
               'calls `number`, then `nums.append(number)`.'),
    'line': ('*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls '
             '`line`, then the loop over `line.split()`.'),
}


def render(it, lab, question, answer, level='##'):
    """One block: heading, question, flowchart with the orange path, program, box table, screen, answer, other inputs."""
    ok(F.verify(it) > 0)
    _, p = F.draw(it)
    typed = it.path or []
    boxes, _, err, stop = F.walk(it, typed)
    t = f'{level} {it.title} {{#{it.key}}}\n\n*{lab}.* {question}\n\n'
    alt = f'the path of {typed_text(typed)} in orange' if typed else 'its path in orange'
    t += f'![Flowchart of {it.title.replace("`", "")}: {alt}](../../assets/images/ch13/{p.name}){{ width="480" }}\n\n'
    if err:
        t += (f'*The orange path is the run with the input {typed_text(typed)}. It ends at box {stop}: Python cannot carry '
              f'out that line and stops with `{err}`.*\n\n' if typed else
              f'*The orange path is the run of the program. It ends at box {stop}: Python cannot carry out that line and '
              f'stops with `{err}`.*\n\n')
    elif typed:
        t += f'*The orange path is the run with the input {typed_text(typed)}.*\n\n'
    else:
        t += '*The orange path is the run of the program (it reads nothing).*\n\n'
    t += code(numbered(it.program), 'text') + '\n' + box_table(it)
    if 'append(int(input(' in it.program:
        t += NOTES['number'] + '\n\n'
    if re.search(r'for \w+ in input\(', it.program):
        t += NOTES['line'] + '\n\n'
    out, e = screen(it.program, typed)
    ok(e == (err or ''), (it.key, e, err))
    shown = out + (f'{e}\n' if e else '')
    t += '*The screen' + (f' for {typed_text(typed)}' if typed else '') + ':*\n\n' + code(shown or '(nothing printed)', 'text') + '\n'
    if answer:
        t += f'**Answer.** {answer}\n\n'
    others = [one_run(it, ex) for ex in it.examples if ex != typed]
    if others:
        t += '*Other inputs:* ' + '; '.join(others) + '.\n\n'
    return t


Q = [
    ('q5', 'Q5 [2]', 'Predict the output: `L = [4, 3, 7, 6, 4, 9, 5, 0, 3]` / `print(L[7::-2])` / `print(L[-6:-2])` / '
     '`print(L[1:4] + L[:1])`.',
     'A program without a loop or a decision is one straight column: each box runs once, in order. `L[7::-2]` starts at '
     'position 7 (the 0) and walks back two places at a time: positions 7, 5, 3, 1. `L[-6:-2]` is positions 3 to 6. The '
     'last line joins two slices into a new list.'),
    ('q6', 'Q6 [3]', 'Predict the output: `L = [10, 20, 30]` / `L.append(40)` / `L.insert(1, 15)` / `x = L.pop(2)` / '
     '`L.remove(30)` / `print(L, x)` / `L.extend([5, 5])` / `print(L.count(5), L.index(40))`.',
     'Each method is one process box, because each changes the list in place. `pop(2)` removes the 20 (position 2 after '
     'the insert) and gives it back to `x`; `remove(30)` removes the value 30. After `extend()`, 5 appears twice, and 40 '
     'is at position 2.'),
    ('q7', 'Q7 [2]', 'Predict the output: `a = [1, 2, 3]` / `b = a` / `c = a[:]` / `b[0] = 9` / `c[1] = 8` / '
     '`print(a, b, c)`.',
     '`b = a` gives the one list a second name, so `b[0] = 9` is seen through `a` too; `a[:]` is a new list, so `c[1] = 8` '
     'changes only `c`.'),
    ('q8', 'Q8 [2]', 'The program below should print the items of `L = ["S", "M", "L"]` from the last to the first, but '
     'it stops with an error. Find the error and correct it.',
     'The orange path ends at the output box the first time round: `i` starts at `len(L)`, 3, one past the last '
     'position, so `L[3]` is an `IndexError`. Start at `i = len(L) - 1`: then the loop prints `L`, `M`, `S` and stops '
     'when `i` becomes −1.'),
    ('q9', 'Q9 [3]', 'Write a program that reads two lists of numbers, each typed on one line, and prints a list of the '
     'numbers that appear in both.',
     'Start empty, loop, append, three times: twice to read the lists, once to keep the numbers of the first list that '
     'are also `in` the second.'),
    ('q10', 'Q10 [4]', 'Write a program that reads a list of product codes, typed on one line, and a code to look for, and '
     'prints **every** position where the code appears, or "not found".',
     'A linear search without `break`: every position is looked at. `found` remembers whether anything was printed, so '
     '"not found" is printed only when there was no match.'),
    ('q11', 'Q11 [4]', 'Write a program that reads n numbers into a list, then prints their mean and how many of the '
     'numbers are greater than the mean.',
     'Two loops: the first reads the numbers, the second compares each with the mean, which is known only after all of '
     'them are in the list. For 60, 75, 40, 90, 85 the mean is 70.0, and three numbers are greater.'),
]


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the questions', 'Practice, all sections',
             'Every printed question of Chapter 13 that has a program, with its flowchart, the program matched to the '
             'boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. A `for` loop over a list is drawn as three boxes: *take the items*, *an item left?*, and *the next item*; '
          'a `for` over `range()` is drawn in its `while` form (Chapter 10). A method that changes the list, such as '
          '`L.append(40)`, is one process box.\n\n'
          '**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a '
          'value or an explanation (such as `cart[-1]` or "what is a nested list?"); they have no program to draw.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n'
                                                                    for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer)
    ok(F.run_py(items['q7'].program, [])[0] == '[9, 2, 3] [9, 2, 3] [1, 8, 3]\n')
    ok(F.run_py(items['q11'].program, ['5', '60', '75', '40', '90', '85'])[0] == 'Mean: 70.0\nAbove the mean: 3\n')
    ok(F.run_py(items['q8'].program, [])[1] == 'IndexError: list index out of range')
    write('practice-question-flowcharts.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
