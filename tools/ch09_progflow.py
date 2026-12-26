"""Chapter 9, book v9 (19 Dec 2026; online plan ch09-online-plan-v9-1.md, O-D approved: "O-A to O-I approved, build
the online pages"): the page "Practice: the flowcharts of the programs" (QR 0910), which replaces the page of the
question flowcharts of 2 Dec (practice-question-flowcharts.md, now forwarding here).

v9's paragraph promises: "Every program of this chapter, in the sections and in the questions (the Check yourself
answers included), has its flowchart online: the boxes numbered, the path of one input in orange, the program with its
lines matched to the boxes, the answer and other inputs." So the page has
  * the programs of sections 9.2-9.8: the hand-drawn charts of tools/ch09_flow.py where they exist (they are the
    printed figures), the others made from the program by tools/ch09_astflow.py;
  * the Exam Corner, MCQ 7, Q1-Q21 in v50's numbering (v9 had Q14 and Q21, Q19 and Q20 the other way round) (Q7 is the even-odd chart of 9.4; the delivery charge is Q9);
  * the Check yourself programs.
Every chart is run on every example and compared with its program run by a fresh Python.
Run from the repository root:  python tools/ch09_progflow.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch09_astflow as A  # noqa: E402
import ch09_flow as F  # noqa: E402
import ch09_qflow as QF  # noqa: E402
from ch09_common import checks, code, head, ok, write  # noqa: E402

V9 = (F.CH / 'ch09-conditional-statements-v51.md').read_text(encoding='utf-8')   # 26 Dec 2026: book v51 (website for v51, W3)
QTEXT = {k: (lab, q, a) for k, lab, q, a in QF.Q}


def block_label(label):
    L = V9.split('\n')
    hits = [i for i, ln in enumerate(L) if ln.startswith('```python') and f'label={label}' in ln]
    ok(len(hits) == 1, label)
    i = hits[0]
    return '\n'.join(L[i + 1:L.index('```', i + 1)]) + '\n'


def block_after(text):
    i = V9.index(text)
    a = V9.index('```python', i)
    a = V9.index('\n', a) + 1
    return V9[a:V9.index('\n```', a)] + '\n'


def strip_answers(src):
    """The chapter's demonstration blocks end print lines with '# output' comments: drop them for the online copy."""
    return '\n'.join(ln.split('  #')[0].rstrip() if ln.split('  #')[0].strip() else ln for ln in src.split('\n'))


# (anchor, section heading, kind, key or (title, program, examples), statement, answer)
SECTIONS = [
    ('9.2', [('pass', 'ast', ('`pass` holds the place (9.2)', 'label', 'pass holds the place', [[]]),
              'A block that has nothing to do yet: `pass` keeps the place.',
              'Box 4 is `pass`: it does nothing, but the `if` has its block, so the program runs and prints the bill.')]),
    ('9.3', [('free', 'ast', ('Free delivery above ₹999 (9.3)', 'label', 'Free delivery above ₹999', [[]]),
              'Delivery costs ₹49, but it is free when the bill is above ₹999.',
              'A one-way `if`: for 1250 the block (box 4) runs and delivery becomes 0. With a bill of 999 the path goes '
              'straight from box 3 to box 5.'),
             ('abs', 'hand', None, None, None)]),
    ('9.4', [('cy-member', 'hand', None, 'Member price or normal price (section 9.4, and its Check yourself (1)).', None),
             ('evenodd', 'hand', None, None, None)]),
    ('9.5', [('cy-discount', 'hand', None, 'The discount slabs (section 9.5, and its Check yourself (1)).', None),
             ('first', 'hand', None, None, None), ('grade', 'hand', None, None, None), ('wrong', 'hand', None, None, None),
             ('right', 'hand', None, None, None), ('twoifs', 'hand', None, None, None), ('chain', 'hand', None, None, None)]),
    ('9.6', [('nested', 'hand', None, None, None), ('flat', 'hand', None, None, None),
             ('else-inner', 'ast', ('The `else` under the inner `if` (9.6)', 'label', 'else under the inner if', [[]]),
              'The same two `if`s; the `else` lines up with the inner one.',
              'The `else` belongs to "Is b > 0?" (box 4): a is positive and b is not, so box 6 runs.'),
             ('else-outer', 'ast', ('The `else` under the outer `if` (9.6)', 'label', 'else under the outer if', [[]]),
              'The same two `if`s; the `else` lines up with the outer one.',
              'The `else` belongs to "Is a > 0?" (box 3). a is positive, so the outer block runs, the inner `if` says No '
              'and has no `else`: nothing is printed.')]),
    ('9.8', [('sort3', 'hand', None, None, None), ('divisible', 'hand', None, None, None), ('largest', 'hand', None, None, None),
             ('shortcut', 'ast', ('The shortcut that is wrong for 5, 5, 2 (9.8)', 'label', 'The shortcut: wrong for 5, 5, 2', [[]]),
              'The largest of three written with `and` in a chain, run for 5, 5, 2.',
              'Both "Is a > b and a > c?" and "Is b > a and b > c?" say No, because 5 is not greater than 5; the `else` '
              'prints c, which is 2. That is why largest.py uses one-way `if`s instead.'),
             ('leap', 'hand', None, None, None),
             ('leap-one', 'ast', ('Leap year in one condition (9.8)', 'label', 'Leap year in one condition', [[]]),
              'The leap-year rule as one condition joined by `or` and `and`.',
              'One decision box asks the whole rule; for 1900 it is false, so the `else` prints "is not a leap year".'),
             ('quadratic', 'hand', None, None, None), ('triangle', 'hand', None, None, None)]),
]

Q13 = 'x = int(input("x: "))\nif x % 4 == 0:\n    print(x * 4)\nelse:\n    print(x + 3)\n'
QUESTIONS = [
    ('q-sign', 'hand', None, None, None), ('q-grade5', 'hand', None, None, None),
    ('mcq7', 'ast', ('MCQ 7: two statements, W, X, Y or Z', 'after', '**7.** What does this print?', [[]]),
     'MCQ 7 [1]. What does this print? (a) W (b) X (c) X and Z (d) X, Y and Z.',
     '(c). These are two `if` statements, one after the other. The first chain prints X (box 3 says No, box 5 Yes); then '
     'box 7, the second `if`, is asked as well, and its `else` (box 9) prints Z.'),
    ('q1', 'hand', None, None, None), ('q5', 'hand', None, None, None), ('q6', 'hand', None, None, None),
    ('q7', 'link', 'evenodd', 'Q7 [2]. Draw the flowchart of the even-or-odd program of section 9.4, and say which '
     'flowchart box is which line.', 'The flowchart is the one of even_odd.py above, with its table of boxes and lines.'),
    ('q9', 'hand-q7', None, None, None),
    ('q10a', 'hand', None, None, None), ('q10b', 'hand', None, None, None), ('q11', 'hand', None, None, None),
    ('q12', 'hand', None, None, None),
    ('q13', 'ast', ('Q13: the corrected program', 'src', Q13, [['8'], ['5'], ['0']]),
     'Q13 [2]. Find the errors and correct them: `x = int(input("x: "))`, `IF x % 4 = 0:`, `print(x * 4)`, `Else:`, '
     '`print(x + 3)` (the third and fifth lines indented).',
     'The keywords are small letters (`if`, `else`) and the comparison needs `==`. The flowchart is of the corrected '
     'program: one decision, two outputs. For 8, `8 % 4 == 0` is true, so box 4 prints 32.'),
    ('q21', 'ast', ('Q14: a vowel or not', 'label', 'vowel.py', [['e'], ['K'], ['U']]),
     'Q14 [2]. Write a program that reads a letter and says whether it is a vowel.',
     'One decision with the membership operator `in`. For `e` it says Yes. (The empty string is in every string, so '
     'pressing Enter alone also says "vowel": the book\'s trap.)'),
    ('q15', 'ast', ('Q15: the traffic signal typed as Red', 'label', 'signal.py', [['Red'], ['red'], ['GREEN'], ['orange']]),
     'Q15 [2]. (a) What does this program print when the user types `Red`? Why? (b) Change it so that it also tells the '
     'user when the colour is not one of the three.',
     '(a) Nothing after the input line: `"Red"` is neither `"red"` nor `"RED"`, so all three decisions say No and the '
     'path goes to Stop (the orange path). (b) An `else` at the end, with `print("Not a signal colour")`, is one more '
     'output box on the last No.'),
    ('q16', 'ast', ('Q16: the grade table with gaps, fixed', 'label', 'grade_table.py', [[]]),
     "Q16 [3]. A school's grade table says: above 85: A; below 85 and from 75: B; below 75 and from 50: C; above 30 and "
     'up to 50: D; below 30: Reappear. (a) Which percentages get no grade from this table? (b) Write the ladder in Python '
     'so that every percentage gets exactly one grade.',
     '(a) 85 and 30 get no grade; 50 is in two slabs. (b) A ladder from the top with `>=`: the orange path is 85, which '
     'gets A at the first decision.'),
    ('q17', 'ast', ('Q17: the driving licence', 'label', 'licence.py', [['Riya', '16'], ['Arjun', '18'], ['Meena', '25']]),
     "Q17 [2]. Write a program that reads a person's name and age, and says whether the person may apply for a driving "
     'licence (18 years or older) or how many years they must wait.',
     'One two-way decision. For Riya, 16: `16 >= 18` is `False`, so box 5 prints the years still to wait.'),
    ('q18', 'ast', ('Q18: average or the larger', 'label', 'two_numbers.py', [['12', '30'], ['4', '30'], ['9', '5'], ['7', '7']]),
     'Q18 [3]. Write a program that reads two numbers. If both are greater than 10, it prints their average; otherwise it '
     'prints the larger of the two.',
     'The first decision joins two tests with `and`; the second is asked only when the first said No. For 12 and 30 both '
     'are above 10, so box 4 prints the average.'),
    ('q20', 'ast', ('Q19: the kind of triangle', 'label', 'kind.py', [['5', '5', '8'], ['6', '6', '6'], ['4', '5', '6']]),
     'Q19 [3]. Three sides a, b and c make a triangle. Write a program that says whether it is equilateral (all sides '
     'equal), isosceles (two sides equal) or scalene (no two equal).',
     'The equilateral test comes first: three equal sides also have two equal sides. For 5, 5, 8 the second decision '
     'says Yes.'),
    ('q19', 'ast', ('Q20: socks in a slab', 'label', 'socks.py', [['120'], ['99'], ['100']]),
     'Q20 [2]. The store sells socks at ₹100 a pair, but at ₹70 a pair for an order of 100 pairs or more. Write a program '
     'that reads the number of pairs and prints the cost.',
     'The decision chooses the price (box 4 or 5); the cost is worked out once, in box 6. For 120 pairs: 120 × 70 = 8400.'),
    ('q14', 'ast', ('Q21: the positive difference', 'label', 'difference.py', [['5', '7'], ['9', '4'], ['3', '3']]),
     'Q21 [3]. Write a program that reads two whole numbers and prints their positive difference: the larger minus the '
     'smaller. Draw its flowchart.',
     'One decision, two ways, and the print once after them: line 3 is box 3, line 4 box 4 (Yes), line 6 box 5 (No), '
     'line 7 box 6. It is the flowchart printed beside Q21 in the book. For 5 and 7, `5 > 7` is `False`, so box 5 gives 2.'),
    ('cy-free', 'hand', None, None, None), ('cy-stock', 'hand', None, None, None), ('cy-heater', 'hand', None, None, None),
    ('cy-pass', 'hand', None, None, None), ('cy-and', 'hand', None, None, None),
]


def ast_item(key, spec):
    title, how, what, examples = spec
    src = block_label(what) if how == 'label' else block_after(what) if how == 'after' else what
    src = strip_answers(src)
    it = A.make(key, title, src, examples)
    ok(A.verify(it) > 0, key)
    return it


def render_ast(anchor, it, statement, answer):
    p = A.draw(it)
    t = f'### {it.title} {{#{anchor}}}\n\n{statement}\n\n'
    t += f'![Flowchart of {it.title}](../../assets/images/ch09/{p.name}){{ width="480" }}\n\n'
    t += ('*The orange path is the input ' + ', '.join(it.path) + '.*\n\n' if it.path else
          '*The orange path is the run of the program with the values in its first line.*\n\n')
    t += code(QF.numbered(it.program), 'text') + '\n' + A.box_table(it)
    out = A.printed(it, it.path)
    t += f'**Answer.** {answer}\n\n*It prints:* ' + (' / '.join(f'`{o}`' for o in out) if out else 'nothing after the input') + '.\n\n'
    others = [f'{", ".join(x)} → ' + (' / '.join(f'`{o}`' for o in A.printed(it, x)) or 'nothing printed')
              for x in it.examples[1:]]
    if others:
        t += '*Other inputs:* ' + '; '.join(others) + '.\n\n'
    return t


def render_hand(anchor, it, title, statement, answer):
    ok(F.verify(it) > 0)
    if not it.path:
        it.path = it.examples[0]
    _, p = F.draw(it, path=True)
    t = f'### {title} {{#{anchor}}}\n\n' + (f'{statement}\n\n' if statement else '')
    t += (f'![Flowchart of {title}: the path of {", ".join(it.path)} in orange](../../assets/images/ch09/{p.name})'
          '{ width="480" }\n\n')
    t += (f'*The orange path is the input {", ".join(it.path)}.*\n\n' if it.mode != 'fixed' else
          f'*The orange path is the run with {", ".join(it.path)} in the first line.*\n\n')
    t += code(QF.numbered(it.program), 'text') + '\n' + QF.box_table(it)
    if answer:
        t += f'**Answer.** {answer}\n\n'
    elif it.hint:
        t += f'*Watch:* {it.hint}\n\n'
    others = []
    for typed in it.examples:
        if typed == it.path:
            continue
        out = F.run_py(it, typed)
        ok(out == it.algo.run(it.convert(typed))[0])
        others.append(f'{", ".join(typed)} → ' + (' / '.join(f'`{o}`' for o in out) if out else 'nothing printed'))
    if others:
        t += '*Other inputs* (' + ('the values in the first line' if it.mode == 'fixed' else 'what is typed') + '): ' + '; '.join(others) + '.\n\n'
    return t


def build():
    H = F.build()
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 9, in the sections and in the questions (the Check yourself answers included), '
             'with its flowchart, the program matched to the boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered; where the book prints a flowchart, the numbers are the '
          "book's. The path of one input is drawn in thick orange; the pale boxes and arrows are the branches that input "
          'did not take. The table under each program says which box is which line. To watch a program run box by box '
          'with your own inputs, open [Which branch runs?](see-it-which-branch-runs.md).\n\n'
          '**Drawing a flowchart in the exam.** Start and Stop in rounded boxes; input and output in parallelograms; '
          'work in rectangles; one diamond for every condition, with its two arrows labelled Yes and No. An `elif` chain '
          'is a ladder of diamonds, each No going down to the next; an `else` is the last No; a nested `if` is a diamond '
          'on a Yes (or No) branch of another. Number the boxes, and every branch must reach Stop.\n\n')
    body, toc = '', []
    body += '## The programs of the sections\n\n'
    for sec, entries in SECTIONS:
        for key, kind, spec, statement, answer in entries:
            if kind == 'ast':
                it = ast_item(key, spec)
                body += render_ast(key, it, f'*Section {sec}.* {statement}', answer)
                toc.append((key, it.title, f'section {sec}'))
            else:
                it = H[key]
                title = it.title if not statement else statement.split(' (')[0] + f' ({sec})'
                if key.startswith('cy-'):
                    lab, q, a = QTEXT[key]
                    body += render_hand(key, it, title, f'*{statement}* {q}', a)
                else:
                    body += render_hand(key, it, title, f'*Section {sec}.*', None)
                toc.append((key, title, f'section {sec}'))
    body += '## The questions\n\n'
    for key, kind, spec, statement, answer in QUESTIONS:
        if kind == 'ast':
            it = ast_item(key, spec)
            body += render_ast(key, it, f'*{statement.split(". ", 1)[0]}.* {statement.split(". ", 1)[1]}', answer)
            toc.append((key, it.title, statement.split('.')[0].split(' [')[0]))
        elif kind == 'link':
            body += (f'### Q7: the flowchart of even_odd.py {{#{key}}}\n\n*{statement.split(". ", 1)[0]}.* '
                     f'{statement.split(". ", 1)[1]}\n\n**Answer.** {answer} [Go to it](#{spec}).\n\n')
            toc.append((key, 'Q7: the flowchart of even_odd.py', 'Q7'))
        else:
            hk = 'q7' if kind == 'hand-q7' else key
            it = H[hk]
            lab, q, a = QTEXT[hk]
            lab = lab.replace('Q7 [3]', 'Q9 [3]')
            title = it.title.replace('Q7:', 'Q9:')
            body += render_hand(key, it, title, f'*{lab}.* {q}', a)
            toc.append((key, title, lab.split(' [')[0]))
    t += '| Program | In the book |\n|---|---|\n' + ''.join(f'| [{ti}](#{k}) | {w} |\n' for k, ti, w in toc) + '\n'
    t += body
    write('practice-flowcharts-of-the-programs.md', t)
    keys = [k for k, _, _ in toc]
    ok(len(keys) == len(set(keys)))
    for q in ['q1', 'q5', 'q6', 'q7', 'q9', 'q10a', 'q10b', 'q11', 'q12'] + [f'q{n}' for n in range(13, 22)]:
        ok(q in keys, q)
    print(len(toc), 'programs;', checks[0], 'checks')


if __name__ == '__main__':
    build()
