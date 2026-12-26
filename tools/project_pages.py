"""The project pages (Part D, Chapter 22; promised by "Online for 22.2"; 26 Dec 2026): the worked project in full
(counter.py with every run of its test table, its flowchart), its report written out as a model under the headings of
section 22.4, a report template, and the twelve ideas, each with the data to keep and the first two steps of its plan.
counter.py is read from the printed chapter (ch22-project-guide-v1.md); every run shown here is made by running it in
Python 3.12 with the typed values echoed as the screen shows them, and asserted against the test table.
Run: py -3.12 -X utf8 tools/project_pages.py"""
import importlib.util, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROJ = ROOT.parents[1]
CH22 = PROJ / '01-all-chapters-of-cbse-11' / 'ch22-project-guide' / 'ch22-project-guide-v1.md'
OUT = ROOT / 'book' / 'practical' / '022-project-guide'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch22'

src = CH22.read_text(encoding='utf-8')
m = re.search(r'```python \{lines input=([^ ]+) label=counter.py\}\n(.*?)```\n\n```output\n(.*?)```', src, re.S)
MAIN_IN, CODE, PRINTED = m.group(1).split('|'), m.group(2), m.group(3)
assert CODE.count('\n') == 42, CODE.count('\n')

ECHO = "import builtins as _b\n_i = _b.input\ndef input(p=''):\n    v = _i(p)\n    print(v)\n    return v\n"

def run(inputs):
    r = subprocess.run(['py', '-3.12', '-I', '-X', 'utf8', '-c', ECHO + CODE], input='\n'.join(inputs) + '\n',
                       capture_output=True, text=True, encoding='utf-8', timeout=60)
    out = r.stdout
    if r.returncode:
        out += [l for l in r.stderr.splitlines() if l.strip()][-1] + '\n'
    return out

assert run(MAIN_IN) == PRINTED, 'the printed run is not what counter.py prints'

# The test table (Table 22.1), one run each; 'expect' must appear in the output.
TESTS = [
    ('Code `j02`', 'Found as `J02`', ['2', 'j02', '1', '3', '5'], 'Jeans 1 x 1299 = 1299'),
    ('Code `X99`', '`No such item`', ['2', 'X99', '5'], 'No such item'),
    ('Quantity 5 of 2 caps', 'Refused', ['2', 'C03', '5', '5'], 'Not possible: in stock 2'),
    ('Quantity 0', 'Refused', ['2', 'T01', '0', '5'], 'Not possible: in stock 12'),
    ('Choice `7`', '`Choose 1 to 5`', ['7', '5'], 'Choose 1 to 5'),
    ('Choice 3 with an empty bill', 'Total 0', ['3', '5'], 'Total: 0 GST: 0.0 To pay: 0.0'),
]
LIMIT = ('A word as the quantity (the limit the report names)', ['2', 'T01', 'two'], 'ValueError')
runs = []
for name, exp, inp, must in TESTS + [(LIMIT[0], 'The program stops', LIMIT[1], LIMIT[2])]:
    out = run(inp)
    assert must in out, (name, out)
    runs.append((name, exp, inp, out))
for name in ('Code `j02`', 'Code `X99`', 'Quantity 5 of 2 caps', 'Quantity 0', 'Choice `7`', 'Choice 3 with an empty bill'):
    assert f'| {name} |' in src, name                  # the same rows as the printed Table 22.1

# ---------------------------------------------------------------- the flowchart of the main loop
spec = importlib.util.spec_from_file_location('algo_lib', PROJ / '50-tools' / 'algo_lib.py')
A = importlib.util.module_from_spec(spec); sys.modules['algo_lib'] = A; spec.loader.exec_module(A)
N, E = A.Node, A.Edge
X2, LANE = 2.15, 3.35
nodes = [
    N(1, 'start', 'Start', (0, 0), next=2),
    N(2, 'process', 'items, GST, LOW\nbill = [ ]', (0, -0.8), do='', next=3),
    N(3, 'output', 'Show the menu', (0, -1.6), show='"menu"', next=4),
    N(4, 'input', 'Read choice', (0, -2.4), reads=['choice'], next=5),
    N(5, 'decision', 'choice\n= "1"?', (0, -3.35), test='choice == "1"', yes=6, no=7),
    N(6, 'process', 'Show each item\nwith its stock', (X2, -3.35), next=3, size=(1.45, 0.55)),
    N(7, 'decision', 'choice\n= "2"?', (0, -4.45), test='choice == "2"', yes=8, no=9),
    N(8, 'process', 'Add code and qty\nto the bill if\nin stock', (X2, -4.45), next=3, size=(1.45, 0.62)),
    N(9, 'decision', 'choice\n= "3"?', (0, -5.55), test='choice == "3"', yes=10, no=11),
    N(10, 'process', 'Print the bill,\nGST and to pay', (X2, -5.55), next=3, size=(1.45, 0.55)),
    N(11, 'decision', 'choice\n= "4"?', (0, -6.65), test='choice == "4"', yes=12, no=13),
    N(12, 'process', 'Print the items\nwith low stock', (X2, -6.65), next=3, size=(1.45, 0.55)),
    N(13, 'decision', 'choice\n= "5"?', (0, -7.75), test='choice == "5"', yes=14, no=15),
    N(14, 'output', 'Thank you', (0, -8.75), show='"Thank you"', next=16),
    N(15, 'output', 'Choose 1 to 5', (X2, -7.75), show='"Choose 1 to 5"', next=3, size=(1.45, 0.55)),
    N(16, 'stop', 'Stop', (0, -9.55)),
]
edges = [E(1, 2), E(2, 3), E(3, 4), E(4, 5),
         E(5, 6, 'Yes'), E(5, 7, 'No'), E(7, 8, 'Yes'), E(7, 9, 'No'), E(9, 10, 'Yes'), E(9, 11, 'No'),
         E(11, 12, 'Yes'), E(11, 13, 'No'), E(13, 15, 'No'), E(13, 14, 'Yes'), E(14, 16),
         E(15, 3, out='right', into='right', via=[(LANE, -7.75), (LANE, -1.6)]),
         E(6, (LANE, -3.35), out='right', goes_to=3), E(8, (LANE, -4.45), out='right', goes_to=3),
         E(10, (LANE, -5.55), out='right', goes_to=3), E(12, (LANE, -6.65), out='right', goes_to=3)]
flow = A.Algo('ch22-main-loop', 'counter.py: the main loop', nodes, edges)
flow.check()
assert not flow.crossings(), flow.crossings()
IMG.mkdir(parents=True, exist_ok=True)
flow.draw(IMG)

# ---------------------------------------------------------------- the pages
def fence(code, lang=''):
    return f'```{lang}\n{code.rstrip()}\n```'

GOT = dict(re.findall(r'^\| (.+?) \| .+? \| (.+?) \|$', src.split('Table: The project')[1].split('|||')[0], re.M))
ROWS = '\n'.join(f'| {n} | {e} | {GOT.get(n, "Stops with `ValueError`")} |' for n, e, _, _ in runs)
assert sum(n in GOT for n, *_ in runs) == len(TESTS), GOT
RUNS = '\n\n'.join(f'**{i}. {n}.** Typed: {", ".join(f"`{v}`" for v in inp)}. Expected: {e}.\n\n{fence(out)}'
                   for i, (n, e, inp, out) in enumerate(runs, 1))
pic = [p.name for p in IMG.glob('ch22-main-loop*.png') if 'grey' not in p.name][0]

WORKED = f"""# The worked project in full: the store's billing and stock counter

*Chapter 22 · Section 22.2 in full: the program, the flowchart of its main loop, its run from the book, and every run of its test table. Each run below was made by running counter.py in Python 3.12; what you type is shown after each prompt, as the screen shows it.*

## The program

The program as the book prints it (section 22.2), 42 lines. Type it into IDLE yourself and run it: the runs below tell you what to expect.

{fence(CODE, 'python')}

## The flowchart of the main loop

The menu repeats until choice 5: each other choice does its work and goes back to box 3. The work of each choice (boxes 6, 8, 10 and 12) is a small program of its own; draw its flowchart the same way when you plan your own project (Chapter 5).

![The main loop of counter.py](../../assets/images/ch22/{pic}){{ width="460" }}

## The run printed in the book

{fence(PRINTED)}

## The test table, run by run

Table 22.1 of the book, with one more row: the limit that the report names under "What we would add next".

| Input | Expected | Got |
|---|---|---|
{ROWS}

{RUNS}

**Why the last run stops.** `int("two")` cannot make a whole number, so Python stops with a `ValueError` (section 11.3). Choosing `try`–`except` to catch it is beyond the Class XI syllabus; the project's report says so honestly instead, and a viva question may ask how you would stop the user typing a word.
"""

REPORT = f"""# The model report: the store's billing and stock counter

*Chapter 22 · The report of the worked project, written out under the headings of section 22.4. Yours is about your own project, in your own words: use this to see what each heading holds, not as text to copy.*

## Title page

**The store's billing and stock counter.** A Class XI Computer Science (083) project. Made by: *your names, class, section and roll numbers*. School: *your school*. Session: *the session*.

## The problem

A clothing store needs a program at its counter. The person at the counter must see the items with their prices and stock, make a bill of the items a customer buys, add GST to it, and see which items are running low, so that the owner can order more. The program must refuse to sell more than the store has.

## The plan

**The data.** The items are found by their code, so they are kept in a dictionary with the code as the key. Each value is a list `[name, price, stock]`: a list, not a tuple, because the stock changes with every sale. The bill is a list of `(code, quantity)` tuples: a pair does not change once it is added, so a tuple is the right type for it. The GST rate and the "low stock" limit are two names at the top of the program, so the owner can change each in one place.

**The menu.** 1 Items, 2 Add, 3 Bill, 4 Low stock, 5 Exit. The menu repeats in a `while True:` loop; choice 5 ends it with `break`.

**The steps of choice 2, Add.** (1) Read the code and make it capitals. (2) If the code is not in the dictionary, say "No such item" and show the menu again. (3) Read the quantity. (4) If it is 0 or less, or more than the stock, refuse it and show the stock. (5) Otherwise take the quantity off the stock and add the pair to the bill.

**The flowchart of the main loop** is on the [worked project](worked-project.md) page.

## The program

The program in full, 42 lines, with comments, is on the [worked project](worked-project.md) page.

## Test runs

| Input | Expected | Got |
|---|---|---|
{ROWS}

The run from the book:

{fence(PRINTED)}

## Who did what

*In a group of two, for example:* Member 1 wrote the menu and choices 1 and 4, and drew the flowchart; Member 2 wrote choices 2 and 3, and made the test table. Both tested every choice and wrote the report together.

## What we would add next

- A word typed as the quantity stops the program with a `ValueError`. We would check the text with `isdigit()` before `int()`.
- A way to take an item off the bill, putting its quantity back in stock.
- Keeping the stock after the program ends: that needs a file, which comes in Class XII.

## Sources

The plan and the program follow the method of Chapters 5 and 22 of our textbook. No code was taken from a website or another student. *(Name here any book, website or person whose idea you used: section 18.4.)*
"""

TEMPLATE = """# The project report template

*Chapter 22 · The headings of section 22.4, each with what to write under it. Copy them into your report (typed or handwritten, as your school asks), and fill in each part about your own project. Four to eight pages is enough.*

| Heading | What to write | Length |
|---|---|---|
| Title page | The project's name; the names, class, section and roll numbers of the group; the school; the session | A page |
| The problem | Who needs the program, and what it does for them | Two or three sentences |
| The plan | The data the program keeps, and why each type (list, tuple, dictionary, string) was chosen; the menu or the steps; a flowchart of the main loop | A page or two |
| The program | The program in full, with a comment at the top and comments where a line needs one | As long as it is |
| Test runs | A test table (Input · Expected · Got), with a normal, a boundary and a wrong input for each choice; one or two runs copied from the screen | A page or two |
| Who did what | In a group, each member's part, one line each | A few lines |
| What we would add next | The limits you know of, and what you would add with more time | Three to five points |
| Sources | Any book, website or person whose idea you used | A few lines |

**Before you hand it in.** Every run in the report came from your program, not from what it "should" print. The program in the report is the program you will show at the viva. Each member of a group can explain every line, not only their own part.

See the [model report](model-report.md) of the worked project for an example of each heading.
"""

IDEAS = [
    ('Quiz with a score', 'A dictionary of questions and their answers; the score', [
        'Write ten questions and their answers as a dictionary, question as the key.',
        'Plan the loop: ask each question, compare the answer (ignoring capitals), add 1 to the score when it is right.']),
    ('Report card', 'A dictionary of students; for each, a list of five marks', [
        'Decide the key (the roll number) and the value (the name and a list of marks), and write two students by hand.',
        'Write the steps for one student first: the total, the percentage, the grade from a ladder of `if`–`elif`.']),
    ('Library register', 'A dictionary of books by code: title and who has it (or nobody)', [
        'Write five books as a dictionary, with the value a list `[title, borrower]`, the borrower an empty string when the book is in.',
        'Plan the menu: list, issue (check the book is in), return (check it is out), books not returned.']),
    ('Number converter', 'The number, the base, and the list of remainders', [
        'Write the division method of Chapter 4 as numbered steps for base 2, then see what changes for 8 and 16.',
        'Plan how to show each step: keep the remainders in a list, and print them in reverse order at the end.']),
    ('Truth-table maker', 'The chosen gate and the input values', [
        'Write each gate as an expression in Python\'s `and`, `or` and `not` (NAND is `not (a and b)`), and check two rows by hand.',
        'Plan nested loops over 0 and 1, two for two inputs and three for three, and print one row of the table at each turn.']),
    ('Password checker', 'The password, and four counters or flags', [
        'Write the rules of a strong password: a length, a capital, a small letter, a digit, a symbol.',
        'Plan one loop over the characters that sets a flag for each rule, then a message for each rule that is not met.']),
    ('Word guess', 'A list of words, the chosen word, the letters guessed, the tries left', [
        'Write a list of ten words and pick one with `random.choice()`.',
        'Plan how the word is shown: a letter guessed is shown, any other letter as `_`; the loop ends when no `_` is left or the tries run out.']),
    ('Noughts and crosses', 'A 3 × 3 nested list; whose turn it is', [
        'Write the empty board as a nested list and print it as three rows.',
        'List the eight ways to win (three rows, three columns, two diagonals) before writing the check.']),
    ('Expense tracker', 'A list of a month\'s daily expenses; the day of each', [
        'Write a week of expenses as a list, and work out the total and the mean by hand.',
        'Plan the menu: add a day, show the total and mean, the median and mode with `statistics`, the costliest day.']),
    ('Electricity bill', 'The units, the slabs and their rates; the bills of the year', [
        'Write the slabs as a table (for example 0–100, 101–200, above 200) with a rate for each, and work out one bill by hand.',
        'Plan the steps for one bill as an `if`–`elif` ladder, then keep each month\'s bill in a list for the year\'s total.']),
    ('Secret messages', 'The message, the shift, the encoded text', [
        'Write the rule for one letter: its place in the alphabet, plus the shift, wrapping round after Z (`%` 26).',
        'Plan the loop over the message: change a letter, keep a space or a digit as it is; decoding shifts the other way.']),
    ('Dice race', 'The two players\' scores; whose turn it is', [
        'Write the rules: each roll is `random.randint(1, 6)`, added to the player\'s score; the first to 50 wins.',
        'Plan the loop that changes the turn after each roll, and the check for a winner after every roll, not only at the end.']),
]
printed = re.findall(r'^\| ([^|]+?) \| [^|]+ \| [\d, ]+ \|$', src, re.M)
assert [i[0] for i in IDEAS] == printed, (printed, [i[0] for i in IDEAS])
IDEAS_PAGE = """# Twelve project ideas, with the first steps

*Chapter 22 · The twelve ideas of section 22.3 (Table 22.2), each with the data the program keeps and the first two steps of its plan. Choose one you understand, ask your teacher, then plan the rest yourself.*

""" + '\n\n'.join(f"## {i}. {n}\n\n**The data to keep:** {d}.\n\n**The first two steps of the plan:**\n\n1. {s[0]}\n2. {s[1]}"
                  for i, (n, d, s) in enumerate(IDEAS, 1)) + """

**After the first two steps:** build one choice at a time, run it, and test it with a normal, a boundary and a wrong input (section 22.1, steps 3 and 4).
"""

INDEX = """# Chapter 22 Project Guide: online

*The online pages of Chapter 22 (the project, 8 marks of the practical exam).*

| Page | What it has |
|---|---|
| [The worked project in full](worked-project.md) | counter.py, the flowchart of its main loop, the run from the book, and every run of its test table |
| [The model report](model-report.md) | The worked project's report, written out under the headings of section 22.4 |
| [The report template](report-template.md) | The headings, with what to write under each and how long |
| [Twelve ideas, with the first steps](twelve-ideas.md) | For each idea of Table 22.2: the data to keep and the first two steps of its plan |
"""

OUT.mkdir(parents=True, exist_ok=True)
pages = {'index.md': INDEX, 'worked-project.md': WORKED, 'model-report.md': REPORT, 'report-template.md': TEMPLATE, 'twelve-ideas.md': IDEAS_PAGE}
for name, text in pages.items():
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), name
    assert 'eval(' not in text, name
    (OUT / name).write_text(text, encoding='utf-8')
(OUT / '.pages').write_text('title: "Project Guide"\nnav:\n' + ''.join(f'  - {n}\n' for n in pages), encoding='utf-8')
print(len(pages), 'pages;', len(runs), 'test runs; flowchart', pic)
