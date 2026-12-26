"""The practical workbook pages (Part D, Chapter 21; plan part-d-plan-v51-1.md, section 5; complete 26 Dec 2026):
the start page and one page for each of the 35 programs (22 of the syllabus's list, 8 more from the chapters, 5 case
programs). The programs and their fields come from book/assets/javascripts/workbook.js (read here with node), so the
pages and the script cannot disagree. The case programs' data, tasks and check values come from the project folder
(01-all-chapters-of-cbse-11/ch21-practical-file/tools/case_programs_v2.json, worked out there by model programs that
are never published). Run: py -3.12 tools/workbook_pages.py"""
import json, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'book' / 'practical' / '021-practical-file' / 'workbook'
JS = ROOT / 'book' / 'assets' / 'javascripts' / 'workbook.js'
CASES = ROOT.parents[1] / '01-all-chapters-of-cbse-11' / 'ch21-practical-file' / 'tools' / 'case_programs_v2.json'

progs = json.loads(subprocess.run(['node', '-e', "console.log(JSON.stringify(require(process.argv[1]).PROGRAMS))", str(JS)],
                                  capture_output=True, text=True, check=True).stdout)
cases = {c['id']: c for c in json.loads(CASES.read_text(encoding='utf-8'))}

# Hints: how to begin, never the program. Each names the idea, not the code.
HINTS = {
    'p01': 'One line reads the message with `input()`, one line prints it. Then add a comment at the top that says what the program does: that is the documentation mark.',
    'p02': 'Read both numbers with `float()`, so that 8.5 works too. One `if`–`else` decides the larger; the smaller is then the other one. What should the program say when the two are equal?',
    'p03': 'Keep a "largest so far" and a "smallest so far", both starting at the first number; let each other number replace them when it is larger, or smaller.',
    'p04': 'An outer loop for the rows; for row i, print i stars. Ask yourself: what does row 3 need, and how does `print()` stay on one line?',
    'p05': 'Row 1 has 5 numbers, row 5 has 1: the outer loop counts down. The inner loop prints 1 up to the row\'s length, all on one line.',
    'p06': 'Row i holds the first i letters. `chr(65)` is A, `chr(66)` is B: so the inner loop can make each letter from a number (Chapter 12).',
    'p07': 'A running total that starts at 0, and a loop over the powers 0 to n. Add one term each time round: the term is x raised to the loop\'s number.',
    'p08': 'As in program 7, but every odd power is taken away. A sign that changes each time (multiply it by −1), or a test on the power, decides add or take away.',
    'p09': 'The terms start at power 1, not 0, and each term is divided by its own power. Which `range()` gives 1 to n?',
    'p10': 'Keep the factorial of the power as you go: each time round, multiply it by the new power, then divide x to that power by it.',
    'p11': 'Add up the divisors of the number that are smaller than it (its proper divisors). The number is perfect when the sum equals it. Which numbers do you need to try as divisors?',
    'p12': 'Count the digits first; then take the digits off one by one with `% 10` and `// 10`, adding each raised to that count. Compare the total with the number.',
    'p13': 'Build the number reversed, digit by digit, with `% 10` and `// 10`, on a copy of the number; then compare the reverse with the number you kept.',
    'p14': 'Try the divisors from 2 upwards; one divisor is enough to say "composite", so the loop may stop there. Decide first what the program says for 1 and for numbers below 1.',
    'p15': 'Keep the last two terms in two names. Each new term is their sum; then move both names one step along. Print the first two terms before the loop, or let the loop print them.',
    'p16': 'Euclid\'s way (Chapter 5): replace the pair by the smaller number and the remainder until the remainder is 0. Once you have the GCD, the LCM follows from the product of the two numbers.',
    'p17': 'Four counters, all starting at 0, and one loop over the characters. For each one ask: is it a letter at all? Then, is it a vowel? And separately, is it a capital?',
    'p18': 'A palindrome reads the same backwards: compare the string with its reverse (a slice, or a loop). For the case, decide for each character which method or test changes it.',
    'p19': 'Start with the first item as both the largest and the smallest so far, then visit the rest. Do it with a loop first; then check your answer with `max()` and `min()`.',
    'p20': 'Python counts places from 0, so the even locations are 0, 2, 4 … Visit only those, and swap each with the place just after it. What happens to the last item when the count is odd?',
    'p21': 'Visit the items from the start; stop at the first match and print its position. If the loop ends without a match, say so: a flag, or `for`–`else` (Chapter 10).',
    'p22': 'Read n, then n records: the roll number is the key, the name and marks the value. A second loop over the dictionary prints the names whose marks are more than 75.',
    'm01': 'A year is a leap year when it is divisible by 4, except the years divisible by 100, which must also be divisible by 400. Write the rule as one condition with `and` and `or`, or as a ladder.',
    'm02': 'Check first that the percentage is from 0 to 100; then an `if`–`elif`–`else` ladder from the highest grade down. Test each cut-off: is 90 an A or a B?',
    'm03': 'A product that starts at 1, multiplied by every whole number from 1 to n. Why must it start at 1 and not at 0? Decide what a negative number should give.',
    'm04': 'On a copy of the number, take the last digit with `% 10` and drop it with `// 10`, until nothing is left. Add each digit to a sum, and add it to the end of the reversed number.',
    'm05': 'Splitting the sentence at its spaces gives a list of words; its length is the count. Try the method with no argument and with `" "` on the sentence with two spaces: which is right?',
    'm06': 'Go through the list; for each item not yet printed, print it with its count. Keep a list of the items already printed, so that none is printed twice.',
    'm07': 'An empty dictionary; for each character, add 1 to its count, starting it at 0 the first time it is met (`get()` helps). Print the dictionary, or each key with its value.',
    'm08': 'Import `random` and pick the number once, before the loop. The loop keeps asking until the guess is right, and counts the tries. Decide what a guess outside 1 to 100 should do.',
    'k01': 'Do the tasks one at a time, each under a comment with its number. A loop over the keys, `len()`, `in`, and `max()` with the prices compared: Chapter 15 has each of them.',
    'k02': 'Every task is one or two lines on the same string: slicing, `split()`, `count()` or a loop, `startswith()`, `replace()`. Write the number of each task in a comment above its lines.',
    'k03': 'A tuple cannot be changed, but every task except one only reads it. The two tuples go together: the day at a position belongs with the footfall at the same position.',
    'k04': 'Task 4 changes the list, and task 6 needs the list as it was: keep the original, and make the changes of task 4 on a copy. A copy is made with `copy()` or a slice (Chapter 13).',
    'k05': 'The value of each name is a tuple: position 0 is the items, 1 the amount, 2 full-time. Write it down before you start, and name the parts when you unpack a record.',
}

def page(p):
    c = cases.get(p['id'])
    case_part = ''
    if c:
        data = '\n'.join(c['data'])
        tasks = '\n'.join(f'{i}. {t}' for i, t in enumerate(c['tasks'], 1))
        checks = '\n'.join(f'    {i}. {k}' for i, k in enumerate(c['checks'], 1))
        case_part = f"""## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
{data}
```

{tasks}

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

{checks}

"""
    return f"""# Program {p['num']}: {p['short']}

*The practical workbook · Chapter 21 · Program {p['num']}. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="{p['id']}" markdown="0"></div>

{case_part}**Before you start.** {HINTS[p['id']]}

## Your entry, parts A to H

<div class="wb-entry" data-wb="{p['id']}" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
"""

INDEX = """# The practical workbook

*Chapter 21 · The online form of your report file (7 marks of the practical exam): the 22 programs of the syllabus's Suggested Practical List, 8 more from the chapters, and 5 case programs, the shape many schools now set in the lab test.*

**How it works.** Each program has its own page: the aim, the inputs to test it with (a normal one, a boundary one and a wrong one), where the book works it, a hint that never gives the program, and boxes for the parts of an entry (Table 21.4 of the book): **B** the aim in your own words, **C** the input and output, **D** the steps, **E** the program, **F** the output of real runs, **G** what you learnt. Part **A**, the program's number, title and date, and part **H**, the teacher's remark, are put in by the file. What you type is **saved in this browser only**, as you type: there is no sign-in, and nothing is sent to any website. **Print my file** below makes your file, with a cover, a certificate page, an index with the columns of Table 21.5 and one entry for each program you wrote; in the print window choose *Save as PDF* to keep it as a PDF, or a printer to print it.

**Three things to know.**

- **Another computer or browser does not see your work.** Press **Export my work** to save a small file (my-practical-file.json), and **Import** it on the other computer.
- **Clearing the browser's history and site data deletes your work.** Export a copy now and then.
- **Ask your teacher first** whether your school wants the file handwritten or printed. If handwritten, use these pages to plan and test each program, then copy it neatly into your file; the [file template](../file-template.md) gives the blank pages.

<div class="wb-start" markdown="0"></div>
"""

PAGES = """title: "Practical workbook"
nav:
  - index.md
"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'index.md').write_text(INDEX, encoding='utf-8')
    names = []
    assert len(progs) == 35 and sum(p['group'] == 'list' for p in progs) == 22, len(progs)
    assert set(cases) == {p['id'] for p in progs if p['group'] == 'case'}, 'a case without its data'
    for p in progs:
        assert p['id'] in HINTS, p['id']
        assert not re.search(r'```', HINTS[p['id']]), 'a hint must not hold a program'
        (OUT / (p['page'] + '.md')).write_text(page(p), encoding='utf-8')
        names.append(p['page'] + '.md')
    assert set(HINTS) == {p['id'] for p in progs}, 'a hint for a program that is not there'
    for f in OUT.glob('*.md'):                                          # pages of programs no longer listed
        if f.name != 'index.md' and f.name not in names:
            f.unlink(); print('removed', f.name)
    (OUT / '.pages').write_text(PAGES + ''.join(f'  - {n}\n' for n in names), encoding='utf-8')
    for f in OUT.glob('*.md'):
        t = f.read_text(encoding='utf-8')
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t), f
        assert not re.search(r'\((?:BM|PD|FM|D)\d+\)', t), f            # no internal codes
        assert 'eval(' not in t, f
    print(len(names), 'program pages and the start page in', OUT)

main()
