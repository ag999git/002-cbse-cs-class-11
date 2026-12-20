"""Chapter 9, O10 (QR 0910): the flowchart of every printed question that has a program or a decision (2 Dec 2026;
G8 and rule B15, to be BOOK-METHOD 6.33: "give that question along with its answer and the flow chart on the GitHub pages").
Each question: stated in full (rule 6.31), its flowchart (algo_lib, boxes numbered, the path of one input in orange),
the program with a table of which box is which line, the answer, and what other inputs print (every value run here).
Run from the repository root:  python tools/ch09_qflow.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch09_flow as F  # noqa: E402
from ch09_common import checks, code, head, ok, write  # noqa: E402

Q = [
    ('q-sign', 'Exam Corner, write code [2]', 'Write a program to read a number and print whether it is positive, negative or zero.',
     'Three cases need `if`–`elif`–`else`. Zero needs no condition of its own: it is the only number neither above nor below 0, '
     'so the last box (the `else`) is exactly "zero".'),
    ('q-grade5', 'Exam Corner, write code [3]', 'Write a program that reads a percentage and prints the grade: A for 90 and above, '
     'B above 80, C above 60, D above 50, E above 33, and "Needs improvement" otherwise.',
     'One chain from the highest grade down, `else` last. Read the words exactly: "90 and above" is `>=`, "above 80" is `>`, '
     'so exactly 80 gets C (the orange path).'),
    ('q1', 'Q1 [1]', 'What is the output? `marks = 33`, then `if marks > 33: print("Pass")`, `else: print("Fail")`.',
     '`Fail`. Box 3 asks "33 > 33?", which is No, so the path goes down to box 5. The boundary 33 needs `>=`.'),
    ('q5', 'Q5 [2]', 'Find the errors in this program and correct them: `n = int(input("n: "))`, `if n % 2 = 0`, '
     '`print("even")`, `else n % 2 == 1:`, `print("odd")` (the second and fourth lines are indented as usual).',
     'Line 2 needs `==` and a colon: `if n % 2 == 0:`. Line 4: `else` takes no condition: `else:`. The flowchart is of the '
     'corrected program: one decision, two outputs.'),
    ('q6', 'Q6 [3]', 'Predict the output of the program for each input: (a) 15 (b) 6 (c) 7.',
     '(a) `both` (the orange path): 15 is divisible by 3 and by 5, and box 3 catches it. (b) `three`. (c) `neither`. If the '
     '`n % 3 == 0` test came first, 15 would print `three`: the order matters.'),
    ('q7', 'Q7 [3]', 'Write a program to read the bill amount and print the delivery charge: free for ₹1000 or more, ₹49 for '
     '₹500 to ₹999, ₹79 below ₹500. Print the total too.',
     'Three slabs, so a chain with the highest slab first; box 5 needs no `bill < 1000`, because it is asked only when box 3 '
     'said No. Every branch sets `delivery`, so boxes 8 and 9 can always print it.'),
    ('q10a', 'Q10 (a) [4]', 'The store gives points: a member with a bill above ₹2000 gets 100 points, a member with a smaller '
     'bill 20, and a non-member 0. Write it with a nested `if`.',
     'The outer decision (box 3) asks about membership; only for a member does the inner decision (box 4) ask about the bill.'),
    ('q10b', 'Q10 (b) [4]', 'The same points (member with a bill above ₹2000: 100; other members: 20; non-members: 0), '
     'written without nesting.',
     '`and` joins the two questions for the first case (box 3); box 5, `elif member:`, is reached only when box 3 said No, so '
     'it means "a member with a bill of ₹2000 or less". The orange path is a member with ₹1500.'),
    ('q11', 'Q11 [4]', 'Write a program that reads a character and says whether it is a capital letter, a small letter, a '
     'digit or something else. Why does the order of the conditions not matter here?',
     'Each range is a chain of comparisons of character codes (capitals 65–90, small letters 97–122, digits 48–57). The ranges '
     'do not overlap, so at most one decision can say Yes, and any order gives the same answer.'),
    ('q12', 'Q12 [4]', 'Write a menu-driven program for a simple calculator: it reads two whole numbers, shows the four '
     'operations as numbered choices, reads the user\'s choice and prints the result. It must refuse division by 0 and a '
     'choice that is not on the menu.',
     'One chain asks about the choice (boxes 5, 7, 9, 11): exactly one branch runs. Division has its own decision inside its '
     'branch (box 12, a nested `if`), so 0 is refused before `a / b` could stop the program. Box 14 is the `else`: any '
     'other choice.'),
    ('cy-free', 'Check yourself, section 9.3', 'What does the free-delivery program print when `bill` is exactly 999? '
     '(Delivery is ₹49, free when the bill is above ₹999.)',
     '1048. Box 4 asks "999 > 999?", which is No, so box 5 is skipped and the ₹49 stays. "Above ₹999" means 1000 or more.'),
    ('cy-stock', 'Check yourself, section 9.3', 'Write one `if` statement that prints "Out of stock" when `qty` is 0.',
     'A one-way `if`: for 0 the path goes through box 4; for any other quantity it goes straight to Stop and nothing is printed.'),
    ('cy-heater', 'Check yourself, section 9.3', 'A smart heater must switch on when the room is below 20 °C, and off at '
     '20 °C or more. Write it.',
     '`if temp < 20:` sets `heater = "on"`; the `else` (box 5) sets it to "off". Exactly 20 is not below 20.'),
    ('cy-member', 'Check yourself, section 9.4', 'In the member-price program (price ₹1000, members pay 90%), what is `pay` '
     'when `member` is `True`? Why is it a `float`?',
     '900.0. `price * 0.9` multiplies an `int` by a `float`, and the answer is a `float` (section 8.7).'),
    ('cy-pass', 'Check yourself, section 9.4', 'Write an `if`–`else` that prints "Pass" for `marks` of 33 or more, and "Fail" '
     'otherwise.',
     '`if marks >= 33:` then `print("Pass")`; `else:` then `print("Fail")`. Compare with Q1: with `>=`, 33 passes.'),
    ('cy-discount', 'Check yourself, section 9.5', 'In the discount program (20% from ₹5000, 10% from ₹2000, 5% from ₹1000, '
     'none below), what are `d` and the amount to pay for a bill of 999?',
     '0 and 999.0. All three decisions say No, so box 9, the `else`, sets `d = 0`.'),
    ('cy-and', 'Check yourself, section 9.6', 'Rewrite with `and`: `if bill > 999:` with, inside it, `if member:` and '
     '`points = 50`.',
     '`if bill > 999 and member:` with `points = 50` in its block: one decision box (box 4), no nesting.'),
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
        rows += f'| {x.num} | {x.text.replace(chr(10), " ")} | ' + '; '.join(f'{n}: `{plines[n - 1].strip()}`' for n in ls) + ' |\n'
    return rows + '\n'


def build():
    items = F.build()
    t = head('Practice: the flowcharts of the questions', 'Practice, all sections',
             'Every printed question of Chapter 9 that has a program or a decision, with its flowchart, the program '
             'matched to the boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered as in the book. The path of one input is drawn in thick '
          'orange; the pale boxes and arrows are the branches that input did not take. The table under each program says '
          'which box is which line. To watch any of them run box by box with your own inputs, open '
          '[Which branch runs?](see-it-which-branch-runs.md) and choose the question.\n\n'
          '**Drawing a flowchart in the exam.** Start and Stop in rounded boxes; input and output in parallelograms; '
          'work in rectangles; one diamond for every condition, with its two arrows labelled Yes and No. An `elif` chain '
          'is a ladder of diamonds, each No going down to the next; an `else` is the last No; a nested `if` is a diamond '
          'on a Yes (or No) branch of another. Number the boxes, and every branch must reach Stop.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(
        f'| [{items[k].title}](#{k}) | {lab} |\n' for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        it = items[key]
        ok(F.verify(it) > 0)
        _, p = F.draw(it, path=True)
        t += f'## {it.title} {{#{key}}}\n\n*{lab}.* {question}\n\n'
        t += (f'![Flowchart of {it.title}: the path of {", ".join(it.path)} in orange](../../assets/images/ch09/{p.name})'
              '{ width="480" }\n\n')
        t += f'*The orange path is the input {", ".join(it.path)}.*\n\n'
        t += code(numbered(it.program), 'text') + '\n' + box_table(it)
        t += f'**Answer.** {answer}\n\n'
        others = []
        for typed in it.examples:
            if typed == it.path:
                continue
            out = F.run_py(it, typed)
            ok(out == it.algo.run(it.convert(typed))[0])
            others.append(f'{", ".join(typed)} → ' + (' / '.join(f'`{o}`' for o in out) if out else 'nothing printed'))
        if others:
            t += '*Other inputs* (' + ('the values in the first line' if it.mode == 'fixed' else 'what is typed') + '): ' + '; '.join(others) + '.\n\n'
    write('practice-question-flowcharts.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    # From Chapter 9 v9 (19 Dec 2026) the page is made by ch09_progflow.py, which imports this file;
    # practice-question-flowcharts.md forwards there (qr/moved.md). build() is kept for the record.
    raise SystemExit('Run tools/ch09_progflow.py instead (Chapter 9 v9).')
