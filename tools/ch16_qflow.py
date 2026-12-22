"""Chapter 16, O14 (QR 1609): the flowchart of every printed question that has a program to draw (5 Dec 2026; rule
6.33, decision (b) of 2 Dec; online plan ch16-online-plan-v8-1.md, O-D approved). Each question is stated in full
(rule 6.31) and shown with its flowchart (made from the program by tools/ch16_flow.py, boxes numbered, the path of one
run in orange), the program with a table of which box is which line, the screen, the answer and other runs.
A program that uses random is run with the seed 16, as in print, so the run shown is the printed one.
render() is shared with tools/ch16_pages.py. Run from the repository root:  python tools/ch16_qflow.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch16_flow as F  # noqa: E402
from ch16_common import checks, code, head, numbered, ok, screen, uses_random, write  # noqa: E402


def box_table(it):
    rows = '| Box | What it does | Line of the program |\n|:-:|---|---|\n'
    plines = it.program.split('\n')
    for x in it.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        ls = it.lines[x.num]
        rows += (f'| {x.num} | {x.text.replace(chr(10), " ").replace("|", chr(92) + "|")} | '
                 + '; '.join(f'{n}: `{plines[n - 1].strip()}`'.replace('|', '\\|') for n in ls) + ' |\n')
    return rows + '\n'


def typed_text(typed):
    return ', '.join(f'"{t}"' for t in typed)


def one_run(it, typed):
    boxes, text, err, stop = F.walk(it, typed)
    out, perr = F.run_py(it.program, typed)
    ok(text == out and (err or '') == perr, (it.key, typed))
    lines = [ln for ln in out.split('\n') if ln != '']
    shown = ' / '.join(f'`{o}`' for o in lines) if lines else 'nothing printed'
    if err:
        shown += f', then Python stops at box {stop}: `{err}`'
    return (typed_text(typed) if typed else '(no input)') + ' → ' + shown


NOTE_SEED = ('*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are '
             'one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can '
             'be checked; your own runs will give other numbers.')


def render(it, lab, question, answer, level='##'):
    ok(F.verify(it) > 0)
    _, p = F.draw(it)
    typed = it.path or []
    boxes, _, err, stop = F.walk(it, typed)
    t = f'{level} {it.title} {{#{it.key}}}\n\n'
    if lab:
        t += f'*{lab}.* {question}\n\n'
    elif question:
        t += question + '\n\n'
    alt = f'the path of {typed_text(typed)} in orange' if typed else 'its path in orange'
    t += f'![Flowchart of {it.title.replace("`", "")}: {alt}](../../assets/images/ch16/{p.name}){{ width="480" }}\n\n'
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
    if uses_random(it.program):
        t += NOTE_SEED + '\n\n'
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
    ('q7', 'Q7 [2]', 'What possible outputs are expected from the program below? Also give the minimum and maximum values '
     'of `a`, `b` and `c`. (a) `L#S#XS` (b) `S#XL#M` (c) `M#M#M` (d) `XS#S#M`',
     '**(a) and (c).** Boxes 2 to 4 pick each position on its own: `a` and `b` are 1 to 3 (`"S"`, `"M"` or `"L"`), `c` '
     'is 0 to 2 (`"XS"`, `"S"` or `"M"`). There is no loop, so the items may go backwards, as in (a). (b) needs `b` = 4; '
     '(d) needs `a` = 0. Minimum and maximum: `a` 1 and 3, `b` 1 and 3, `c` 0 and 2. Every one of the 27 outputs is '
     'listed on the page [16.6: every shape of the papers](more-16-6-possible-outputs.md).'),
    ('q10', 'Q10 [3]', 'Write a program that reads the two shorter sides of a right-angled triangle and prints the '
     'hypotenuse, using the `math` module.',
     'By Pythagoras, the hypotenuse is the square root of a² + b². A program without a loop or a decision is one '
     'straight column: for 6 and 8, √100 = 10.0.'),
    ('q11', 'Q11 [3]', 'Write a program that reads 7 numbers from the user into a list and prints their mean, median and '
     'mode, using the `statistics` module.',
     'The loop of boxes 3 to 6 reads the seven numbers into the list (Chapter 13). Sorted, they are 3, 4, 5, 8, 8, 8, '
     '9: the middle one is 8, and 8 is also the most common.'),
    ('q12', 'Q12 [4]', 'A school gives its parents tokens numbered 1 to 600 for a lucky draw at its Annual Day. Write a '
     'program that draws **three different** winning tokens and prints them.',
     '`randint(1, 600)` includes tokens 1 and 600. The decision "not in winners?" adds a token only once, so the loop '
     'goes on until there are three **different** winners.'),
    ('q13', 'Q13 [4]', 'At the store\'s billing counter, a customer gets a random discount of 5, 10, 15 or 20 per cent. '
     'Write a program that reads the bill amount, chooses the discount with `randrange()`, and prints the discount and '
     'the amount to pay, rounded **up** to the next whole rupee.',
     '`randrange(5, 25, 5)` gives one of 5, 10, 15, 20 (25 is the stop, not included). In the run shown, 15% off 1299 '
     'is 1104.15, and `math.ceil()` rounds it up to 1105.'),
]


# Book v12 (21 Dec 2026, plan ch16-online-plan-v11-1.md, O-E): the page becomes practice-flowcharts-of-the-programs.md,
# every program of the chapter (the sections and the questions, under v12's numbers); the old address forwards. The
# answers written for the flowcharts are kept under the new numbers (v10's Q7 is Q10, Q10 is Q15, Q11 is Q17, Q12 is Q19,
# Q13 is Q20); the other questions take the answer printed in the book.
RENUMBER = {'q7': 'q10', 'q10': 'q15', 'q11': 'q17', 'q12': 'q19', 'q13': 'q20'}
CHART_ANSWERS = {RENUMBER[k]: a for k, _, _, a in Q}
LINKED = [('roots', '16.4', 'more-16-4-math.md'), ('bags', '16.4', 'more-16-4-math.md'),
          ('draw', '16.5', 'more-16-5-random.md'), ('guess', '16.5', 'more-16-5-random.md'),
          ('sizes', '16.6', 'more-16-6-possible-outputs.md'), ('week', '16.7', 'more-16-7-statistics.md'),
          ('no-module', '16.7', 'more-16-7-statistics.md')]
LINKED_LABELS = {'roots.py', 'bags.py', 'draw.py', 'guess.py', 'sizes.py', 'week.py'}
NOT_DRAWN = {'store_info.py', 'bill.py', 'random.py'}


def printed_question(n):
    """The question Qn as printed in the newest book version (rule 6.31: stated in full), its marks, and its answer."""
    part = re.split(r'\n\*\*Q\d+\.\*\*', F.MD.split(f'\n**Q{n}.**', 1)[1], 1)[0]
    first = part.strip().split('\n\n')[0]
    m = re.match(r'(.*?) \[(\d)\]$', first.strip(), re.S)
    ok(m, f'Q{n}')
    ans = re.search(r'\*\*Answer\.\*\* (.*?)(?:\n\n|\n:::|\n\|\|\||$)', part, re.S)
    ok(ans, f'Q{n} answer')
    return m.group(1).strip(), m.group(2), ans.group(1).strip()


def printed_table(start):
    """A table of the book (W2, W3), from its caption line to the line after it, with the caption as a bold line."""
    m = re.search(r'(?m)^Table: (' + re.escape(start) + r'[^\n]*)\n\n((?:\|[^\n]*\n)+)', F.MD)
    ok(m, start)
    return f'**{m.group(1)}.**\n\n{m.group(2)}\n'


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 16, in the sections and in the questions, with its flowchart, the program matched '
             'to the boxes, the screen and what other inputs give.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one run is drawn in thick orange; the pale '
          'boxes and arrows are the ones that run did not use. The table under each program says which box is which '
          'line. Several lines that run one after another without a decision may share one process box; an `import` '
          'line is a process box of its own. A program that uses `random` is run with the seed 16, as in the book, so '
          'the run shown can be checked. When a program stops with an error, the orange path ends at the box whose line '
          'Python could not carry out.\n\n')
    t += ('## The programs of the sections\n\n**Sections 16.4 to 16.7.** Their programs are drawn on the page of their '
          'section; each link opens the flowchart.\n\n| Program | Where in the book |\n|---|---|\n'
          + ''.join(f'| [{items[k].title}]({pg}#{k}) | Section {w} |\n' for k, w, pg in LINKED) + '\n')
    t += ('**Section 16.3.** `store_info.py` and `bill.py` are two files that work together, and the file saved as '
          '`random.py` imports itself: their runs are shown, by real Python, on the [16.3 page]'
          '(more-16-3-your-own-module.md); `store_info.py` holds only values, and `bill.py` is one straight column.\n\n')
    t += ('**The short programs of 16.2, 16.4 and 16.5.** These programs show one idea each, line after line, without a '
          'loop or a decision, so each flowchart is one straight column; one stops with the error the section is '
          'about.\n\n| Program | Where in the book |\n|---|---|\n'
          + ''.join(f'| [{items[k].title}](#{k}) | Section {items[k].section} |\n' for _, k in F.DEMOS) + '\n')
    for lab, k in F.DEMOS:
        sec = items[k].section
        t += render(items[k], f'Section {sec}', f'The program *{lab}*, as printed in section {sec}.', '', level='###')
    t += ('## The programs of the questions\n\nEvery question with a program, under the numbers of the book. In the book '
          'their tag line says "flowchart online" where the question asks you to write a program or to find the possible '
          'outputs. Q1 to Q6 ask for one value, one line or an explanation; they have no program to draw. **Q13** and '
          '**Q14** print a program that stops with an error: each is drawn as printed, to the box that stops.\n\n')
    keys = [f'q{n}' for n, _, _ in F.QUESTIONS]
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(
        f'| [{items[k].title}](#{k}) | Questions with answers |\n' for k in keys) + '\n'
    for n, _, _ in F.QUESTIONS:
        q, marks, printed = printed_question(n)
        ans = CHART_ANSWERS.get(f'q{n}', printed)
        if n == 10:
            ans += '\n\n' + printed_table('The question above, position by position')
        if n == 11:
            ans += '\n\n' + printed_table('Every value of `PICK`')
        t += render(items[f'q{n}'], f'Q{n} [{marks}]', q, ans, level='###')
    ok(F.run_py(items['q15'].program, ['6', '8'])[0] == 'First side: Second side: Hypotenuse: 10.0\n'
       or F.run_py(items['q15'].program, ['6', '8'])[0].endswith('Hypotenuse: 10.0\n'))
    ok(F.run_py(items['q17'].program, list('5883984'))[0].endswith('Median: 8\nMode: 8\n'))
    ok(F.run_py(items['q19'].program, [])[0] == 'Winning tokens: [371, 481, 493]\n')
    ok(F.run_py(items['q20'].program, ['1299'])[0].endswith('Discount: 15 %\nTo pay: 1105\n'))
    ok(F.run_py(items['q13'].program, [])[1].startswith("NameError: name 'random' is not defined"))
    ok(F.run_py(items['q14'].program, [])[1] == "NameError: name 'cos' is not defined")
    labels = re.findall(r'```python \{[^}]*label=([^}]*)\}', F.MD)
    drawn = {lab for lab, _ in F.DEMOS} | LINKED_LABELS | {f'Q{n}' for n, _, _ in F.QUESTIONS} | NOT_DRAWN
    ok(set(labels) == drawn, set(labels) ^ drawn)
    ok((len(F.DEMOS), len(LINKED), len(keys)) == (8, 7, 14), (len(F.DEMOS), len(LINKED), len(keys)))
    write('practice-flowcharts-of-the-programs.md', t)
    from ch16_common import D
    old = D / 'practice-question-flowcharts.md'
    if old.exists():
        old.unlink()
        print('removed practice-question-flowcharts.md (it forwards: qr/moved.md)')
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
