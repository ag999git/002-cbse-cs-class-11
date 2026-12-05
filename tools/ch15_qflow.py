"""Chapter 15, O15 (QR 1512): the flowchart of every printed question that has a program (5 Dec 2026; rule 6.33,
decision (b) of 2 Dec; online plan ch15-online-plan-v4-1.md, O-D approved). Each question is stated in full (rule 6.31)
and shown with its flowchart (made from the program by tools/ch15_flow.py, boxes numbered, the path of one input in
orange), the program with a table of which box is which line, the screen, the answer and what other inputs give.
render() is shared with tools/ch15_pages.py. Run from the repository root:  python tools/ch15_qflow.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch15_flow as F  # noqa: E402
from ch15_common import checks, code, head, numbered, ok, screen, write  # noqa: E402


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


NOTE_INPUT = ('*Box note:* a line such as `pay[name] = int(input("Salary: "))` is drawn as two boxes: the input, which '
              'the flowchart calls `salary`, then `pay[name] = salary`.')
NOTE_LOOP = ('*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for '
             '`items()`), *a key left?*, and *the next key*. The flowchart\'s run takes a list of the keys first, because '
             'a dictionary has no positions; Python\'s own loop gives the same keys in the same order.')


def render(it, lab, question, answer, level='##'):
    ok(F.verify(it) > 0)
    _, p = F.draw(it)
    typed = it.path or []
    boxes, _, err, stop = F.walk(it, typed)
    t = f'{level} {it.title} {{#{it.key}}}\n\n*{lab}.* {question}\n\n'
    alt = f'the path of {typed_text(typed)} in orange' if typed else 'its path in orange'
    t += f'![Flowchart of {it.title.replace("`", "")}: {alt}](../../assets/images/ch15/{p.name}){{ width="480" }}\n\n'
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
    if any(getattr(x, 'text', '').startswith('Input') for x in it.algo.nodes) and '] = int(input(' in it.program:
        t += NOTE_INPUT + '\n\n'
    if any('Take the keys' in x.text or 'Take the pairs' in x.text for x in it.algo.nodes):
        t += NOTE_LOOP + '\n\n'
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
    ('q5', 'Q5 [2]', 'Predict the output: `kit = {"pen": 20, "pencil": 5, "eraser": 3}` / `kit["ruler"] = 15` / '
     '`print(kit.pop("pencil"))` / `print(kit)` / `print(len(kit), "pen" in kit)`.',
     'A program without a loop or a decision is one straight column. Box 2 adds `"ruler"` at the end; `pop("pencil")` '
     'removes that pair and gives back its value, 5. Three pairs remain, and `"pen"` is a key.'),
    ('q6', 'Q6 [2]', 'Predict the output: `d1 = {"a": 1, "b": 2}` / `d2 = {"b": 5, "c": 7}` / `d1.update(d2)` / '
     '`print(d1)` / `for k, v in d1.items(): print(k, v * 2)`.',
     '`update()` changes `"b"` to 5 and adds `"c"`. The loop takes the pairs of `d1.items()`; box 6 unpacks each pair '
     'into `k` and `v`, and box 7 prints the key with its value doubled.'),
    ('q7', 'Q7 [2]', 'Predict the output: `d1 = {"Cap": 299, "Socks": 149}` / `d2 = {"Socks": 149, "Cap": 299}` / '
     '`d3 = {"Cap": 249, "Socks": 149}` / `print(d1 == d2, d1 == d3)` / `print("Cap" in d3, 249 in d3)`.',
     '`d1` and `d2` hold the same pairs, so they are equal, though the order differs; `d3` has another price for '
     '`"Cap"`. `in` tests the keys, so `249 in d3` is `False`.'),
    ('q10', 'Q10 [2]', 'The program `prices = {"Cap": 299, "Socks": 149}` / `print(prices[Socks])` should print the '
     'price of the socks, but stops with an error. Find it and correct it.',
     'The orange path ends at box 3: without quotes, `Socks` is a name, and no name `Socks` exists. A string key needs '
     'its quotes: `print(prices["Socks"])` prints 149.'),
    ('q11', 'Q11 [3]', 'The dictionary `result = {"Aman": 45, "Geet": 28, "Riya": 67, "Kabir": 31}` holds marks out of '
     '100. Write a program that prints the names of the students with marks less than 33.',
     'The loop gives each key, a name; the test reads its marks. Geet (28) and Kabir (31) are below 33.'),
    ('q12', 'Q12 [3]', 'Write a program that counts the frequency of each word in the sentence `"Python is fun and Python '
     'is easy"` using a dictionary, and prints the dictionary.',
     '`split()` (Chapter 13) gives the list of words; each word is counted as Program 1 counts characters: '
     '`freq.get(word, 0)` is the count so far, or 0 for a new word.'),
    ('q13', 'Q13 [4]', 'The store\'s app keeps each member of staff\'s user name and PIN in the dictionary `users = '
     '{"alice": "4821", "bob": "7365", "carol": "1094"}`. Write a program that reads a user name and a PIN and prints '
     '"Not a valid user" if the user name is not in `users`, "Wrong PIN" if the PIN does not match, and "Logged in" '
     'otherwise.',
     'The PIN is kept as a string, as `input()` gives one. The first decision tests the key, so the second never reads a '
     'missing key.'),
    ('q14', 'Q14 [4]', 'The items sold in two weeks are `week1 = {"Cap": 12, "Socks": 30, "Jeans": 5}` and `week2 = '
     '{"Socks": 25, "Jeans": 8, "Scarf": 6}`. Write a program that makes a third dictionary `total` with the items sold '
     'in the two weeks together, and prints it.',
     '`total` starts as a copy of `week1`, so `week1` is not changed. Each pair of `week2` is added: an item already in '
     '`total` gets the sum (Socks 30 + 25 = 55), a new item (Scarf) its own count.'),
]


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the questions', 'Practice, all sections',
             'Every printed question of Chapter 15 that has a program, with its flowchart, the program matched to the '
             'boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. Several lines that run one after another without a decision may share one process box.\n\n'
          '**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a '
          'value or an explanation (such as `len(d)` or "what is a key-value pair?"); they have no program to draw.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n'
                                                                    for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer)
    ok(F.run_py(items['q7'].program, [])[0] == 'True False\nTrue False\n')
    ok(F.run_py(items['q11'].program, [])[0] == 'Geet\nKabir\n')
    ok(F.run_py(items['q10'].program, [])[1] == "NameError: name 'Socks' is not defined")
    ok(F.run_py(items['q13'].program, ['bob', '1234'])[0] == 'Wrong PIN\n')
    ok(F.run_py(items['q14'].program, [])[0] == "{'Cap': 12, 'Socks': 55, 'Jeans': 13, 'Scarf': 6}\n")
    write('practice-question-flowcharts.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
