"""Chapter 15, O15 (QR 1512): the flowchart of every printed question that has a program (5 Dec 2026; rule 6.33,
decision (b) of 2 Dec; online plan ch15-online-plan-v4-1.md, O-D approved). Each question is stated in full (rule 6.31)
and shown with its flowchart (made from the program by tools/ch15_flow.py, boxes numbered, the path of one input in
orange), the program with a table of which box is which line, the screen, the answer and what other inputs give.
render() is shared with tools/ch15_pages.py. Run from the repository root:  python tools/ch15_qflow.py
Book v7 (21 Dec 2026, plan ch15-online-plan-v6-1.md, O-E): the page becomes practice-flowcharts-of-the-programs.md,
every program of the chapter (the sections and the questions, under v7's numbers); the old address forwards."""
import re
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
        rows += (f'| {x.num} | {re.sub(" {2,}", " ", x.text.replace(chr(10), " ")).replace("|", chr(92) + "|")} | '
                 + '; '.join(whole_line(plines, n).replace('|', '\\|') for n in ls) + ' |\n')
    for x in it.algo.nodes:                 # while True: no box of its own, only the arrow back
        h = getattr(x, 'head', None)
        if h and x.kind != 'decision':
            rows += f'| – | The arrow back to box {x.num} (no box: there is no test) | {h}: `{plines[h - 1].strip()}` |\n'
    return rows + '\n'


def whole_line(plines, n):
    """Line n of the program as `n: text`; a statement written over several lines (a dictionary split after a comma,
    book v6) is given whole, as `n–m: text`."""
    s, m = plines[n - 1].strip(), n
    while s.count('{') + s.count('(') + s.count('[') > s.count('}') + s.count(')') + s.count(']') and m < len(plines):
        s, m = s + ' ' + plines[m].strip(), m + 1
    return f'{n}: `{s}`' if m == n else f'{n}–{m}: `{s}`'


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


# Book v7 (plan v6-1, O-E): the answers written for the flowcharts, under v7's numbers (v5's Q5-Q7 are Q6-Q8, Q10 is
# Q15, Q11 is Q17, Q12 is Q18, Q13 is Q22, Q14 is Q23); the other questions take the answer printed in the book
RENUMBER = {'q5': 'q6', 'q6': 'q7', 'q7': 'q8', 'q10': 'q15', 'q11': 'q17', 'q12': 'q18', 'q13': 'q22', 'q14': 'q23'}
CHART_ANSWERS = {RENUMBER[k]: a for k, _, _, a in Q}
# the programs of the sections drawn on their section pages (linked from here, not drawn twice)
LINKED = [('searched', '15.1', 'more-15-1-why-a-dictionary.md'), ('with-elif', '15.1', 'more-15-1-why-a-dictionary.md'),
          ('with-dict', '15.1', 'more-15-1-why-a-dictionary.md'), ('reverse', '15.5', 'more-15-5-traversing.md'),
          ('cure', '15.5', 'more-15-5-traversing.md'), ('dearest', '15.6', 'more-15-6-functions.md'),
          ('sale', '15.7', 'more-15-7-copying.md'), ('records', '15.8', 'more-15-8-records.md'),
          ('count', '15.9', 'more-15-9-programs.md'), ('count2', '15.9', 'more-15-9-programs.md'),
          ('salaries', '15.9', 'more-15-9-programs.md'), ('above75', '15.9', 'more-15-9-programs.md'),
          ('mode', '15.9', 'more-15-9-programs.md'), ('words', '15.9', 'more-15-9-programs.md')]
LINKED_LABELS = {'Searched', 'With elif', 'With a dictionary', 'Reverse lookup', 'The dearest item', 'The sale', 'Records',
                 'count.py', 'count2.py', 'salaries.py', 'above75.py', 'mode.py', 'words.py'}


def printed_question(n):
    """The question Qn as printed in the newest book version (rule 6.31: stated in full), its marks, and its answer."""
    part = re.split(r'\n\*\*Q\d+\.\*\*', F.MD.split(f'\n**Q{n}.**', 1)[1], 1)[0]
    first = part.strip().split('\n\n')[0]
    m = re.match(r'(.*?) \[(\d)(?: marks?)?\]$', first.strip(), re.S)
    ok(m, f'Q{n}')
    ans = re.search(r'\*\*Answer\.\*\* (.*?)(?:\n\n|\n:::|\n\|\|\||$)', part, re.S)
    ok(ans, f'Q{n} answer')
    return m.group(1).strip(), m.group(2), ans.group(1).strip()


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 15, in the sections and in the questions, with its flowchart, the program matched '
             'to the boxes, the screen and what other inputs give.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. ' + NOTE_LOOP.replace('*Box note:* ', '').replace('a `for` loop', 'A `for` loop', 1) + ' A `for` over '
          '`range()` is drawn in its `while` form (Chapter 10). When a program stops with an error, the orange path ends at '
          'the box whose line Python could not carry out.\n\n')
    t += ('## The programs of the sections\n\n**Sections 15.1 and 15.5 to 15.9.** Their programs are drawn on the page of '
          'their section; each link opens the flowchart.\n\n| Program | Where in the book |\n|---|---|\n'
          + ''.join(f'| [{items[k].title}]({pg}#{k}) | Section {w} |\n' for k, w, pg in LINKED) + '\n')
    t += ('**The short programs of 15.1 to 15.6.** These programs show one idea each, line after line, mostly without a '
          'loop or a decision, so most flowcharts are one straight column; some stop with the error the section is '
          'about.\n\n| Program | Where in the book |\n|---|---|\n'
          + ''.join(f'| [{items[k].title}](#{k}) | Section {items[k].section} |\n' for _, k in F.DEMOS) + '\n')
    for lab, k in F.DEMOS:
        sec = items[k].section
        t += render(items[k], f'Section {sec}', f'The program *{lab}*, as printed in section {sec}.', '', level='###')
    t += ('## The programs of the questions\n\nEvery question with a program, under the numbers of the book. In the book '
          'their tag line says "flowchart online" where the question asks you to write a program. The other questions ask '
          'for a value or an explanation (such as `len(d)` or "what is a key-value pair?"); they have no program to '
          'draw. **Q16** prints a program with three errors, one of them a missing colon, so Python cannot run it at all: '
          'its **corrected** program is drawn.\n\n')
    keys = [f'q{n}' for n, _, _, _ in F.QUESTIONS]
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(
        f'| [{items[k].title}](#{k}) | Questions with answers |\n' for k in keys) + '\n'
    for n, _, _, _ in F.QUESTIONS:
        q, marks, printed = printed_question(n)
        t += render(items[f'q{n}'], f'Q{n} [{marks}]', q, CHART_ANSWERS.get(f'q{n}', printed), level='###')
    ok(F.run_py(items['q8'].program, [])[0] == 'True False\nTrue False\n')
    ok(F.run_py(items['q17'].program, [])[0] == 'Geet\nKabir\n')
    ok(F.run_py(items['q15'].program, [])[1] == "NameError: name 'Socks' is not defined")
    ok(F.run_py(items['q22'].program, ['bob', '1234'])[0] == 'Wrong PIN\n')
    ok(F.run_py(items['q23'].program, [])[0] == "{'Cap': 12, 'Socks': 55, 'Jeans': 13, 'Scarf': 6}\n")
    ok(F.run_py(items['d-deleting'].program, [])[1] == 'RuntimeError: dictionary changed size during iteration')
    labels = re.findall(r'```python \{[^}]*label=([^}]*)\}', F.MD)
    drawn = {lab for lab, _ in F.DEMOS} | LINKED_LABELS | {lab for _, lab, _, _ in F.QUESTIONS} | {'Q16 (with errors)'}
    ok(set(labels) == drawn, set(labels) ^ drawn)
    ok((len(F.DEMOS), len(LINKED), len(keys)) == (21, 14, 16), (len(F.DEMOS), len(LINKED), len(keys)))
    write('practice-flowcharts-of-the-programs.md', t)
    from ch15_common import D
    old = D / 'practice-question-flowcharts.md'
    if old.exists():
        old.unlink()
        print('removed practice-question-flowcharts.md (it forwards: qr/moved.md)')
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
