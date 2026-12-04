"""Chapter 12, O14 (QR 1211): the flowchart of every printed question that has a program (3 Dec 2026; rule 6.33, decision
(b) of 2 Dec; online plan ch12-online-plan-v3-1.md, O-D approved). Each question is stated in full (rule 6.31) and shown
with its flowchart (made from the program by tools/ch12_flow.py, boxes numbered, the path of one input in orange), the
program with a table of which box is which line, the screen, the answer and what other inputs give.
render() is shared with tools/ch12_pages.py. Run from the repository root:  python tools/ch12_qflow.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch12_flow as F  # noqa: E402
from ch12_common import checks, code, head, numbered, ok, screen, write  # noqa: E402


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


def render(it, lab, question, answer, level='##'):
    """One block: heading, question, flowchart with the orange path, program, box table, screen, answer, other inputs."""
    ok(F.verify(it) > 0)
    _, p = F.draw(it)
    typed = it.path or []
    boxes, _, err, stop = F.walk(it, typed)
    t = f'{level} {it.title} {{#{it.key}}}\n\n*{lab}.* {question}\n\n'
    alt = f'the path of {typed_text(typed)} in orange' if typed else 'its path in orange'
    t += f'![Flowchart of {it.title.replace("`", "")}: {alt}](../../assets/images/ch12/{p.name}){{ width="480" }}\n\n'
    if err:
        t += (f'*The orange path is the run with the input {typed_text(typed)}. It ends at box {stop}: Python cannot carry '
              f'out that line and stops with `{err}`.*\n\n')
    elif typed:
        t += f'*The orange path is the run with the input {typed_text(typed)}.*\n\n'
    else:
        t += '*The orange path is the run of the program (it reads nothing).*\n\n'
    t += code(numbered(it.program), 'text') + '\n' + box_table(it)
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
    ('cy-even', 'Check yourself 12.7 (1)', 'Write a program to print only the characters at even positions (0, 2, 4 …) of '
     '`s = "SHIRTS"`, one per line.',
     'The `for` over `range(len(s))` is drawn in its `while` form: `i` starts at 0, the test `i < len(s)`, the update '
     '`i = i + 1`. The decision `i % 2 == 0` lets only positions 0, 2 and 4 reach the output box: `S`, `I`, `T`.'),
    ('q5', 'Q5 [2]', 'Predict the output: `s = "Cbse2026"` / `print(s[:4].upper(), s[4:])` / `print(s[::-1], len(s))` / '
     '`print(s[-3:], s.isalnum())`.',
     'A program without a loop or a decision is one straight column: each box runs once, in order. `s[:4]` is `"Cbse"`, '
     'made capitals; `s[4:]` is `"2026"`; the reverse of the whole string and its length 8; the last three characters, '
     'and `True`, because every character is a letter or a digit.'),
    ('q6', 'Q6 [3]', 'Predict the output: `s = "Ab2#c"` / `r = ""` / `for ch in s:` / `if ch.isupper():` `r = r + "*"` / '
     '`elif ch.isdigit():` `r = r + ch * 2` / `elif ch.isalpha():` `r = ch + r` / `else:` `r = r + "-"` / `print(r)`.',
     '`cb*22-`. Follow the orange path five times round the loop: `A` takes the first branch (`*`), `b` the third, which '
     'puts it **in front** (`b*`), `2` the second (`b*22`), `#` the `else` (`b*22-`), `c` the third again (`cb*22-`).'),
    ('q7', 'Q7 [3]', 'Write a program that reads a string and prints it with every vowel replaced by `*`.',
     'The decision tests the small-letter form of each character, so capital vowels are caught too; the new string '
     '`r` is built up one character at a time, because the old one cannot be changed.'),
    ('q8', 'Q8 [3]', 'Write a program that reads a string and a character, and prints how many times the character '
     'appears in the string, without using `count()`.',
     'Pattern 1, count while you go: `n` starts at 0 before the loop and goes up by 1 each time the decision says Yes. '
     '`s.count(c)` gives the same number.'),
    ('q9', 'Q9 [4]', 'Write a program that reads a sentence and prints how many capital letters, small letters, digits '
     'and words it has. Show its output for `My 2 Cats Sleep`.',
     'Line 1 is drawn as two boxes: the input box, then `s = s.strip()`, which makes the new string without spaces at '
     'the ends. A space takes the No arrow of all three decisions: it is not counted. The words are the spaces plus 1, '
     'worked out once after the loop, in the last line; this works when the words are separated by single spaces.'),
]


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the questions', 'Practice, all sections',
             'Every printed question of Chapter 12 that has a program, with its flowchart, the program matched to the '
             'boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. A `for` loop over a string is drawn as three boxes: *take the items*, *an item left?*, and *ch = the next '
          'item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). A line such as '
          '`s = input("Sentence: ").strip()` is drawn as **two** boxes: the input, then the method that makes the tidied '
          'new string.\n\n'
          '**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a '
          'value or an explanation (such as `code[-4]` or "what is slicing?"); they have no program to draw.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n'
                                                                    for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer)
    ok(F.run_py(items['q6'].program, [])[0] == 'cb*22-\n')
    ok(F.run_py(items['q9'].program, ['My 2 Cats Sleep'])[0] == 'Capitals: 3\nSmall letters: 8\nDigits: 1\nWords: 4\n')
    ok(F.run_py(items['cy-even'].program, [])[0] == 'S\nI\nT\n')
    write('practice-question-flowcharts.md', t)
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
