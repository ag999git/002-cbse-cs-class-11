"""Chapter 14, O16 (QR 1412): the flowchart of every printed question that has a program (4 Dec 2026; rule 6.33, decision
(b) of 2 Dec; online plan ch14-online-plan-v4-1.md, O-D approved). Each question is stated in full (rule 6.31) and shown
with its flowchart (made from the program by tools/ch14_flow.py, boxes numbered, the path of one input in orange), the
program with a table of which box is which line, the screen, the answer and what other inputs give.
render() is shared with tools/ch14_pages.py. Run from the repository root:  python tools/ch14_qflow.py
Book v8 (plan v6-1, O-E): the page becomes practice-flowcharts-of-the-programs.md, every program of the chapter."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch14_flow as F  # noqa: E402
from ch14_common import checks, code, head, numbered, ok, screen, write  # noqa: E402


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
    t += f'![Flowchart of {it.title.replace("`", "")}: {alt}](../../assets/images/ch14/{p.name}){{ width="480" }}\n\n'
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
    ('q6', 'Q6 [2]', 'Predict the output: `T = (10, 12, 43, 39)` / `print(T[1:3], T[::-1])` / '
     '`print(len(T), max(T) - min(T))` / `print(T * 2)`.',
     'A program without a loop or a decision is one straight column: each box runs once, in order. `T[1:3]` is the items '
     'at positions 1 and 2; `T[::-1]` the tuple from the end. There are four items, and 43 − 10 = 33. `T * 2` is a new '
     'tuple: the items twice.'),
    ('q7', 'Q7 [2]', 'Predict the output: `t = tuple("python")` / `print(len(t), t[-1])` / `a, b = t[0], t[3]` / '
     '`print(a + b)` / `print("y" in t, t.count("o"))`.',
     '`tuple("python")` makes one item for each character: `(\'p\', \'y\', \'t\', \'h\', \'o\', \'n\')`. Box 3 is a tuple '
     'assignment: `a` gets `\'p\'` and `b` gets `\'h\'`, and `+` joins the two strings.'),
    ('q8', 'Q8 [2]', 'The program `T = (65, 70, 80)` / `T[-1] = 78` / `print(T)` should give the tuple a new last item, 78, '
     'but it stops with an error. Find the error and correct it.',
     'The orange path ends at box 3: a tuple is immutable, so `T[-1] = 78` is a `TypeError`. Make a new tuple instead: '
     '`T = T[:-1] + (78,)`, which prints `(65, 70, 78)`.'),
    ('q9', 'Q9 [2]', 'The program `t1 = (1, 2, 3)` / `print(t1[1.5])` stops with an error. Find it and correct it. Then say '
     'what is wrong with `t1 + 5` and with `a, b = t1`.',
     'The orange path ends at box 3: a position must be a whole number, so `t1[1.5]` is a `TypeError`; `t1[1]` gives 2. '
     '`t1 + 5` is a `TypeError` (a tuple joins only a tuple: write `t1 + (5,)`); `a, b = t1` gives three items to two '
     'names, a `ValueError` (write `a, b, c = t1`).'),
    ('q10', 'Q10 [3]', 'Write a program that copies the items of the tuple `t = (3, 6, 9)` into a list, **without** using '
     'any method or the function `list()`, and prints the list.',
     'Start with an empty list; each iteration joins a one-item list `[x]` with `+`: no method, no `list()`.'),
    ('q11', 'Q11 [3]', 'A tuple holds marks in five subjects (each out of 100), `(78, 85, 62, 90, 71)`. Print the total, '
     'the percentage and the highest marks.',
     '`sum()` adds the five marks: 386. The maximum is 5 × 100 = 500, so the percentage is 386 ÷ 500 × 100 = 77.2. '
     '`max()` gives the highest marks.'),
    ('q12', 'Q12 [4]', 'Write a program that reads integers, typed on one line with spaces between them, into a tuple `T`, '
     'then (i) prints the tuple in descending order, (ii) "updates" the last item to 78 (by making a new tuple) and prints '
     'it, and (iii) prints the number of items.',
     'The loop builds the tuple one number at a time, each converted with `int()`: a new tuple at every iteration. '
     '`sorted(..., reverse=True)` gives a list from the largest to the smallest, and `tuple()` makes it a tuple. '
     '`T[:-1] + (78,)` is a new tuple: every item but the last, and 78. `len()` counts the items.'),
    ('q13', 'Q13 [4]', 'A tuple holds some changes in stock, `(23, -78, 65, 45, 30, -12, -65, -12)`. Write a program that '
     'counts the positive numbers and the negative numbers in it.',
     'Two counters start at 0, both in one tuple assignment. Each item is tested: greater than 0 adds 1 to `pos`, less '
     'than 0 adds 1 to `neg` (a 0 would be counted in neither). There are four of each.'),
]


# Book v8 (plan v6-1, O-E): the answers written for the flowcharts (v5's Q12 and Q13 are now Q21 and Q22); the other
# questions take the answer printed in the book
RENUMBER = {'q12': 'q21', 'q13': 'q22'}
CHART_ANSWERS = {RENUMBER.get(k, k): a for k, _, _, a in Q}

# the programs of the sections drawn on their section pages (linked from here, not drawn twice)
LINKED = [('circle', '14.6', 'more-14-6-tuple-assignment.md'), ('report', '14.7', 'more-14-7-nested-tuples.md'),
          ('row-means', '14.7', 'more-14-7-nested-tuples.md'), ('email', '14.8', 'more-14-8-partition.md'),
          ('stats', '14.9', 'more-14-9-programs.md'), ('search', '14.9', 'more-14-9-programs.md'),
          ('frequency', '14.9', 'more-14-9-programs.md'), ('read-prices', '14.9', 'more-14-9-programs.md')]


def printed_question(n):
    """The question Qn as printed in the newest book version (rule 6.31: stated in full), its marks, and its answer."""
    part = re.split(r'\n\*\*Q\d+\.\*\*', F.MD.split(f'\n**Q{n}.**', 1)[1], 1)[0]
    first = part.strip().split('\n\n')[0]
    m = re.match(r'(.*?) \[(\d)\]$', first.strip(), re.S)
    ok(m, f'Q{n}')
    ans = re.search(r'\*\*Answer\.\*\* (.*?)(?:\n\n|\n:::|\n\|\|\||$)', part, re.S)
    ok(ans, f'Q{n} answer')
    return m.group(1).strip(), m.group(2), ans.group(1).strip()


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 14, in the sections and in the questions, with its flowchart, the program matched '
             'to the boxes, the screen and what other inputs give.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. A `for` loop over a tuple is drawn as three boxes: *take the items*, *an item left?*, and *the next item*; '
          'a `for` that unpacks each record (`for roll, name, mark in students:`) gives the names their items in the third '
          'box; a `for` over `range()` is drawn in its `while` form (Chapter 10). When a program stops with an error, the '
          'orange path ends at the box whose line Python could not carry out.\n\n')
    t += ('## The programs of the sections\n\n**Sections 14.6 to 14.9.** Their programs are drawn on the page of their '
          'section; each link opens the flowchart.\n\n| Program | Where in the book |\n|---|---|\n'
          + ''.join(f'| [{items[k].title}]({pg}#{k}) | Section {w} |\n' for k, w, pg in LINKED) + '\n')
    t += ('**The short programs of 14.1 to 14.8.** These programs show one idea each, line after line, mostly without a '
          'loop or a decision, so most flowcharts are one straight column; some stop with the error the section is '
          'about.\n\n| Program | Where in the book |\n|---|---|\n'
          + ''.join(f'| [{items[k].title}](#{k}) | Section {items[k].section} |\n' for _, k in F.DEMOS) + '\n')
    for lab, k in F.DEMOS:
        sec = items[k].section
        t += render(items[k], f'Section {sec}', f'The program *{lab}*, as printed in section {sec}.', '', level='###')
    t += ('## The programs of the questions\n\nEvery question with a program, under the numbers of the book. In the book '
          'their tag line says "flowchart online" where the question asks you to write a program. The other questions ask '
          'for a value or an explanation (such as `t.index(4) + t.count(4)` or "what advantages does a tuple have?"); '
          'they have no program to draw. **Q17** has three lines, each run **on its own** after line 1, so it is not one '
          'program with one path; its three messages are in its printed answer.\n\n')
    keys = [f'q{n}' for n, _, _ in F.QUESTIONS]
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(
        f'| [{items[k].title}](#{k}) | Questions with answers |\n' for k in keys) + '\n'
    for n, _, _ in F.QUESTIONS:
        q, marks, printed = printed_question(n)
        t += render(items[f'q{n}'], f'Q{n} [{marks}]', q, CHART_ANSWERS.get(f'q{n}', printed), level='###')
        if n == 23:
            t += ('*Box note:* the line `ids = ids + (input("E-mail ID: "),)` is drawn as two boxes: the input, which the '
                  'flowchart calls `e_id`, then `ids = ids + (e_id,)`. The same program is drawn on the '
                  '[14.8 page](more-14-8-partition.md#email), as NCERT\'s programming problem 1.\n\n')
    ok(F.run_py(items['q7'].program, [])[0] == "6 n\nph\nTrue 1\n")
    ok(F.run_py(items['q11'].program, [])[0] == 'Total: 386\nPercent: 77.2\nHighest: 90\n')
    ok(F.run_py(items['q8'].program, [])[1] == "TypeError: 'tuple' object does not support item assignment")
    ok(F.run_py(items['q21'].program, ['45 12 67 30'])[0] == '(67, 45, 30, 12)\n(45, 12, 67, 78)\nItems: 4\n')
    ok(F.run_py(items['q22'].program, [])[0] == 'Positive: 4\nNegative: 4\n')
    ok(F.run_py(items['q20'].program, [])[0] == 'Mean: 77.2 Grade: B\n')
    ok(F.run_py(items['q16'].program, [])[1] == "TypeError: object of type 'int' has no len()")
    # every program of the book: 22 short programs, 8 linked from their section pages, 17 questions (Q17 named)
    ok((len(F.DEMOS), len(LINKED), len(keys)) == (22, 8, 17), (len(F.DEMOS), len(LINKED), len(keys)))
    labels = re.findall(r'```python \{[^}]*label=([^}]*)\}', F.MD)
    drawn = {lab for lab, _ in F.DEMOS} | {'report.py', 'row_means.py', 'stats.py', 'search.py', 'frequency.py',
                                           'read_prices.py'} | {f'Q{n}' for n, _, _ in F.QUESTIONS} | {'Q17'}
    ok(set(labels) == drawn, set(labels) ^ drawn)
    write('practice-flowcharts-of-the-programs.md', t)
    from ch14_common import D
    old = D / 'practice-question-flowcharts.md'
    if old.exists():
        old.unlink()
        print('removed practice-question-flowcharts.md (it forwards: qr/moved.md)')
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
