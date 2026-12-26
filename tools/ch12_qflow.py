"""Chapter 12, O14 (QR 1211): the flowchart of every printed question that has a program (3 Dec 2026; rule 6.33, decision
(b) of 2 Dec; online plan ch12-online-plan-v3-1.md, O-D approved). 20 Dec 2026 (book v6; online plan
ch12-online-plan-v6-1.md, O-E): the page becomes practice-flowcharts-of-the-programs.md, "Flowcharts of the programs":
every program of the chapter. The programs of 12.7 and 12.9 are linked to their section pages; the short programs of the
other sections and the questions (under v6's numbers) are drawn here. Each question is stated in full (rule 6.31) and shown
with its flowchart (made from the program by tools/ch12_flow.py, boxes numbered, the path of one input in orange), the
program with a table of which box is which line, the screen, the answer and what other inputs give.
render() is shared with tools/ch12_pages.py. Run from the repository root:  python tools/ch12_qflow.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch12_flow as F  # noqa: E402
from ch12_common import D, checks, code, head, numbered, ok, screen, write  # noqa: E402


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
    ('q9', 'Q9 [2]', 'Predict the output: `s = "HAL 9000"` / `r = ""` / `for ch in s:` / `if ch.isalpha():` '
     '`r = r + chr(ord(ch) + 1)` / `else:` `r = r + ch` / `print(r)`.',
     '`IBM 9000`. Each letter takes the Yes arrow, where `chr(ord(ch) + 1)` is the next character in the code list: H, A, '
     'L become I, B, M. The space and the digits take the No arrow and are copied as they are.'),
    ('q10', 'Q10 [2]', 'Predict the output: `s = "PROGRAM"` / `i = 0` / `r = ""` / `while i < len(s) - 3:` '
     '`r = r + s[i] * 2` / `i = i + 2` / `print(r)`.',
     '`PPOO`. `len(s) - 3` is 4, so the decision says Yes for `i` = 0 (`PP`) and `i` = 2 (`OO`); when `i` is 4 it says No, '
     'and the loop ends before the end of the string.'),
    ('q12', 'Q12 [2]', 'Write a program that reads a string and prints a new string made of its characters at even '
     'positions followed by those at odd positions. For `ABCDEFG` it prints `ACEGBDF`.',
     'The decision `i % 2 == 0` sends each character to `even` or to `odd`; the two are joined once, after the loop. '
     '`s[::2] + s[1::2]` gives the same.'),
    ('q13', 'Q13 [2]', 'Write a program that reads a string and prints each character with its forward and its backward '
     'position.',
     'One output box inside the loop: `i` is the forward position, `i - n` the backward one (the position minus the '
     'length).'),
    ('q16', 'Q16 [3]', 'Without using `title()`, write a program that reads a line and makes the first letter of every '
     'word a capital.',
     '`prev` holds the character before `ch`. It starts as a space, so the first letter takes the Yes arrow too. After a '
     'space the letter is made a capital; every other character is copied as it is. Unlike `title()`, the program does not '
     'make the letter after an apostrophe a capital: `riya\'s` stays `Riya\'s`.'),
    ('q17', 'Q17 [3]', 'Write a program that reads a string and a character, and prints the string with every occurrence '
     'of the character removed.',
     'Every character that is **not** `c` takes the Yes arrow and is copied into the new string `r`; a `c` takes the No '
     'arrow and is left out. `s.replace(c, "")` gives the same.'),
    ('q18', 'Q18 [3]', 'Write a program that reads a string and prints the sum of the digits in it.',
     'Only a digit takes the Yes arrow, where `int(ch)` turns it into its number before it is added: 2 + 0 + 2 + 6 + 7 '
     'is 17. A string without digits gives 0.'),
    ('q19', 'Q19 [2]', 'Write a program that reads a line and prints it with every blank (space) replaced by a hyphen, in '
     'two ways: with a method, and with a loop.',
     'Box 3, the first output, is `replace()` in one step; the loop after it builds the same string a character at a time. '
     'The two output boxes print the same line.'),
    ('q20', 'Q20 [3]', 'Without using `split()`, write a program that counts the words of a sentence that start with a '
     'capital letter.',
     'Two decisions in a row: is the character a capital? Is it the first character, or after a space? Only a Yes to both '
     'counts. `i == 0` is tested first, so `s[i - 1]` is never asked for the first character.'),
    ('q21', 'Q21 [3]', 'Write a program that reads a password and prints `Strong` if it has at least 8 characters, at least '
     'one capital letter and at least one digit, and `Weak` otherwise.',
     'The loop only sets the two flags `cap` and `digit`; the one decision after the loop asks all three conditions with '
     '`and`.'),
    ('q23', 'Q23 [4]', 'Write a program that reads a sentence and prints how many capital letters, small letters, digits '
     'and words it has. Show its output for `My 2 Cats Sleep`.',
     'Line 1 is drawn as two boxes: the input box, then `s = s.strip()`, which makes the new string without spaces at '
     'the ends. A space takes the No arrow of all three decisions: it is not counted. The words are the spaces plus 1, '
     'worked out once after the loop, in the last line; this works when the words are separated by single spaces.'),
    # 26 Dec 2026 (website for v51, W3): Q24, new in print in v51.
    ('q24', 'Q24 [3]', 'Without using `split()`, write a program that reads a full name and prints its initials: for '
     '`riya kumari sharma` it prints `R. K. S.`',
     'A word starts at position 0 and after every space. The box before the loop takes the first letter; inside the loop '
     'the decision asks whether the character **before** position `i` is a space, and only a Yes adds `name[i]` as a '
     'capital with a dot. A one-word name never takes the Yes arrow: `Aman` gives `A.`'),
]

LINKED = [('each', '12.7', 'more-12-7-traversing.md'), ('pos-for', '12.7', 'more-12-7-traversing.md'),
          ('pos-while', '12.7', 'more-12-7-traversing.md'), ('count-digits', '12.7', 'more-12-7-traversing.md'),
          ('first-digit', '12.7', 'more-12-7-traversing.md'),
          ('transform', '12.9', 'more-12-9-programs.md'), ('stats', '12.9', 'more-12-9-programs.md'),
          ('vowels', '12.9', 'more-12-9-programs.md'), ('words', '12.9', 'more-12-9-programs.md'),
          ('reverse', '12.9, Program 5, Way 1', 'more-12-9-programs.md'),
          ('reverse2', '12.9, Program 5, Way 2', 'more-12-9-programs.md'),
          ('palindrome1', '12.9', 'more-12-9-programs.md'), ('palindrome2', '12.9', 'more-12-9-programs.md'),
          ('order', '12.9', 'more-12-9-programs.md')]


def build():
    items = F.items()
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 12, in the sections and in the questions, with its flowchart, the program matched '
             'to the boxes, the screen and what other inputs give.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. A `for` loop over a string is drawn as three boxes: *take the items*, *an item left?*, and *ch = the next '
          'item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). A line such as '
          '`s = input("Sentence: ").strip()` is drawn as **two** boxes: the input, then the method that makes the tidied '
          'new string. Lines that follow each other with no decision between them may share one box. When a program '
          'stops with an error, the orange path ends at the box whose line Python could not carry out.\n\n')
    t += ('## The programs of the sections\n\n**Sections 12.7 and 12.9.** Their programs are drawn on the page of their '
          'section; each link opens the flowchart.\n\n| Program | Where in the book |\n|---|---|\n' + ''.join(
              f'| [{items[k].title}]({pg}#{k}) | Section {w} |\n' for k, w, pg in LINKED) + '\n')
    t += ('**The short programs of 12.1 to 12.6 and 12.8.** These programs show one idea each, line after line, without '
          'a loop or a decision, so each flowchart is one straight column; some stop with the error the section is '
          'about. One program, *' + F.NO_CHART[0][0] + '* (section ' + F.NO_CHART[0][1] + '), has a syntax error: Python '
          'runs none of its lines, so it has no path to draw.\n\n'
          '| Program | Where in the book |\n|---|---|\n' + ''.join(
              f'| [{items[k].title}](#{k}) | Section {sec} |\n' for _, k, sec in F.DEMOS) + '\n')
    for lab, k, sec in F.DEMOS:
        t += render(items[k], f'Section {sec}', f'The program *{lab}*, as printed in section {sec}.', '', level='###')
    t += ('## The programs of the questions\n\nEvery question with a program, under the numbers of the book, the Check '
          'yourself question first. The other questions ask for a value or an explanation (such as `code[-4]` or "what '
          'is slicing?"); they have no program to draw.\n\n')
    t += '| Question | Where in the book |\n|---|---|\n' + ''.join(f'| [{items[k].title}](#{k}) | {lab} |\n'
                                                                    for k, lab, _, _ in Q) + '\n'
    for key, lab, question, answer in Q:
        t += render(items[key], lab, question, answer, level='###')
    ok(F.run_py(items['q6'].program, [])[0] == 'cb*22-\n')
    ok(F.run_py(items['q9'].program, [])[0] == 'IBM 9000\n')
    ok(F.run_py(items['q10'].program, [])[0] == 'PPOO\n')
    ok(F.run_py(items['q12'].program, ['ABCDEFG'])[0].endswith('ACEGBDF\n'))
    ok(F.run_py(items['q16'].program, ["riya's blue cap"])[0].endswith("Riya's Blue Cap\n"))
    ok(F.run_py(items['q18'].program, ['Order 2026 item 7'])[0].endswith('17\n'))
    ok(F.run_py(items['q18'].program, ['no digits'])[0].endswith(' 0\n'))
    ok(F.run_py(items['q20'].program, ['Riya ordered Two Blue shirts'])[0].endswith(' 3\n'))
    ok(F.run_py(items['q23'].program, ['My 2 Cats Sleep'])[0] == 'Sentence: My 2 Cats Sleep\nCapitals: 3\nSmall letters: 8\nDigits: 1\nWords: 4\n'
       or F.run_py(items['q23'].program, ['My 2 Cats Sleep'])[0].endswith('Capitals: 3\nSmall letters: 8\nDigits: 1\nWords: 4\n'))
    ok(F.run_py(items['cy-even'].program, [])[0] == 'S\nI\nT\n')
    # every program of the book is drawn: 15 short programs + 14 of 12.7 and 12.9 + 16 questions (13 more are online only)
    ok((len(F.DEMOS), len(LINKED), len(Q), len(items)) == (15, 14, 17, 59), (len(F.DEMOS), len(LINKED), len(Q), len(items)))
    write('practice-flowcharts-of-the-programs.md', t)
    old = D / 'practice-question-flowcharts.md'
    if old.exists():
        old.unlink()
        print('removed practice-question-flowcharts.md (it forwards: qr/moved.md)')
    print(checks[0], 'checks')


if __name__ == '__main__':
    build()
