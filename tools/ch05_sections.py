"""Chapter 5 online pages for the printed v8 (13 Dec 2026; Anurag: "O-A to O-H approved, build the online pages";
plan 01-all-chapters-of-cbse-11/ch05-problem-solving/ch05-online-plan-v8-1.md; model tools/ch04_sections.py):
  more-5-1 ... more-5-9   one page per section, opened by the section's printed code (0504, 0502, 0503, 0505, 0506,
                          0509, 0510, 0512, 0513); each keeps every promise of the printed "Online for 5.x" paragraph
                          (rule 6.43), links every page of its section, and holds what v8 took out of print: the apps
                          as input, steps and output (5.1); Polya's steps, the moth, choosing a language (NCERT 4.8)
                          (5.2); Knuth's list (5.3); three PIN tries and the fewest notes (5.4); halving from 1 to 1,000,
                          Euclid against listing divisors, the sum of 1 to n (5.8); stepwise refinement (5.9);
  questions/12-...        the flowcharts of the printed questions Q22 and Q24-Q34 (tools/ch05_exercises.py, rule 6.33);
  revise-online.md        flashcards, glossary, the whole map, questions, a cover-and-recall card (printed 0515);
  index.md                every page, section by section (the printed 0501 paragraph says so).
Run after tools/ch05_pages.py, ch05_pages2.py, ch05_player.py and ch05_typed_questions.py (they write the older pages;
ch05_pages2's index is replaced by this one). Every number is computed and asserted.
Run from the repository:  py -3.12 -X utf8 tools/ch05_sections.py"""
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch05_pages2 as P2  # noqa: E402  (pic, drawn, walk_md, grid2: the helpers of the older pages)
import ch05_exercises as EX  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
CH = REPO / 'book' / 'unit-2' / '005-ch05-problem-solving'
IMG = REPO / 'book' / 'assets' / 'images' / 'ch05'
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + msg)
    N_OK += 1


def write(name, text):
    ok('\t' not in text and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), 'control characters in ' + name)
    ok(not re.search(r'\b(BM|D|K|L|R|N|M|C|V|P|G|O)\d+\b', text), 'an internal code in ' + name)
    ok(not re.search(r'\b(Google(?! Colab)|PageRank|Paytm|PhonePe|IRCTC|Zomato|Swiggy|WhatsApp)\b', text), 'a company name in ' + name)
    (CH / name).write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def body(f):
    t = (CH / f).read_text(encoding='utf-8')
    if t.startswith('---\n'):
        t = t[t.index('\n---\n', 4) + 5:]
    return t


TITLE = {}


def read_titles():
    for f in list(CH.glob('*.md')) + list((CH / 'questions').glob('*.md')):
        rel = f.relative_to(CH).as_posix()
        first = next((x for x in body(rel).splitlines() if x.startswith('# ')), '')
        if first:
            t = first[2:].split(': ', 1)[-1]
            TITLE[rel] = t[0].upper() + t[1:]
    TITLE['questions/index.md'] = 'Questions with answers, by type'


def table(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for link, what in rows:
        ok((CH / link.split('#')[0]).exists(), link)
        t += f'| [{TITLE[link.split("#")[0]]}]({link}) | {what} |\n'
    return t


def head(sec, title, book, adds):
    return f'# Online for {sec}: {title}\n\n*Chapter 5 · section {sec}. {book} This page {adds}*\n\n'


COLOUR = {'reportcard': ('The class teacher checks the report-card program against a printed report card',
                         'colour-reportcard.jpg'),
          'atm': ('A student at an ATM: the card in one hand, the PIN typed with the other', 'colour-atm.jpg'),
          'delivery': ('The parcel changes hands at the gate: many parts of the app worked together',
                       'colour-delivery.jpg')}


def colour(key, sec):
    alt, f = COLOUR[key]
    ok((IMG / f).exists(), f)
    return (f'\n## The picture of section {sec} in full colour\n\n'
            f'![{alt}](../../assets/images/ch05/{f}){{ width="560" }}\n\n*{alt}.*\n')


# ================================================================= 5.1
def gigo_cases():
    """Three wrong inputs, each worked out with the right and the wrong value (the algorithms of this chapter)."""
    marks = [93, 88, 76, 81, 90]
    typed = [39, 88, 76, 81, 90]
    right, wrong = sum(marks) / 5, sum(typed) / 5
    ok((right, wrong) == (85.6, 74.8))
    bill_right, bill_wrong = int(EX.ref_water(200)[0]), int(EX.ref_water(2000)[0])
    ok((bill_right, bill_wrong) == (1575, 37075))
    age_right, age_wrong = 2026 - 2001, 2026 - 2010
    ok((EX.ref_age(age_right), EX.ref_age(age_wrong)) == (['Adult'], ['Teenager']))
    return [('A teacher types 39 instead of 93 in one of five subjects', f'{right} per cent', f'{wrong} per cent',
             'the average of 93, 88, 76, 81 and 90'),
            ('A meter reader types 2000 units instead of 200', f'₹{bill_right:,}', f'₹{bill_wrong:,}',
             'the water bill of question Q33'),
            ('A user types the year of birth as 2010 instead of 2001', f'Adult (age {age_right} in 2026)',
             f'Teenager (age {age_wrong} in 2026)', 'the age classes of question Q26')]


APPS = [('UPI payment', 'Your PIN, the amount, the person to be paid',
         '1 check the PIN; 2 if it is wrong, refuse; 3 check the balance; 4 if it is too small, refuse; 5 take the '
         'amount from your account; 6 add it to the other account',
         '"Paid" or "Payment failed"; the money moved', 'sequence, selection'),
        ('A maps app', 'Where you are, where you want to go, the roads and the traffic now',
         '1 list the roads that join the two places; 2 work out the time for each route; 3 keep the fastest; '
         '4 show it; 5 as you move, check whether you are still on it, and work it out again if not',
         'The route on the map, the time to reach', 'sequence, repetition, selection'),
        ('Railway booking', 'The train, the date, the class, the number of passengers',
         '1 look for a free berth in that class; 2 if there is one, allot it and take the fare; 3 if not, put the '
         'passenger on the waiting list; 4 repeat for each passenger',
         'A ticket with the berth, or a waiting-list number', 'repetition, selection'),
        ('A search engine', 'The words you type',
         '1 find the pages that contain the words; 2 give each page a score: a page that many good pages link to '
         'scores higher; 3 sort the pages by score; 4 show the best first',
         'A list of pages, the best first', 'sequence, repetition'),
        ('Board results', 'The marks of every student in every subject',
         '1 for each student, add the marks; 2 work out the percentage; 3 decide pass or fail and the division; '
         '4 repeat for the next student; lakhs of students in a few hours',
         'The result of every student', 'repetition, selection')]


def s51():
    t = head('5.1', 'problems and algorithms around you',
             'The book explains what a problem, an algorithm and a program are, defines problem solving, lists five '
             'algorithms you use every day and explains garbage in, garbage out.',
             'writes each of those five algorithms out as its input, its steps and its output, and works out more '
             'cases of garbage in, garbage out.')
    t += ('*Explained.* **Every app you use is an algorithm with an input, exact steps and an output.** The book names '
          'five; here each is written out. The steps are simplified, but each one is exact: a computer could follow '
          'it without guessing.\n\n')
    t += '| Algorithm | Input | The exact steps (simplified) | Output | Building blocks |\n|---|---|---|---|---|\n'
    for row in APPS:
        t += '| ' + ' | '.join(row) + ' |\n'
    ok(len(APPS) == 5)
    t += ('\n*Reading the table:* the last column names the building blocks of section 5.4: a **sequence** of steps, '
          'a **selection** (a choice: "if it is wrong, refuse") and a **repetition** (a loop: "repeat for each '
          'passenger"). The search engine does not read your mind: it scores pages by the links other pages make to '
          'them.\n\n')
    t += ('## More garbage in, garbage out\n\n*Explained.* In each case the algorithm is right; only the input is '
          'wrong, so the output is wrong too.\n\n'
          '| What went wrong | The right output | The output with the wrong input | Worked out with |\n'
          '|---|---|---|---|\n')
    for row in gigo_cases():
        t += '| ' + ' | '.join(row) + ' |\n'
    t += ('\n**What protects against garbage in?** Checks on the input, written into the algorithm: "the marks must be '
          'from 0 to 100", "this month\'s reading cannot be ten times last month\'s", "ask the user to confirm the '
          'year". Question Q27 of the book improves exactly such a check.\n\n'
          '**For the exam,** what is printed in section 5.1 is enough: the meaning of problem solving, input, output, '
          'algorithm and program, and GIGO.\n\n'
          '**In one line:** **problem solving** means identifying a problem, developing an algorithm for it and '
          'implementing it as a program; a correct program still gives a wrong output for a wrong input (**garbage '
          'in, garbage out**).\n')
    write('more-5-1-problems-and-algorithms.md', t)


# ================================================================= 5.2
POLYA = [('Understand the problem', 'Analyse: what is given, what is asked'),
         ('Make a plan', 'Develop an algorithm'),
         ('Carry out the plan', 'Code'),
         ('Look back: check the answer', 'Test and debug')]

PLATFORM = [('A desktop application', 'A program installed on a computer, such as a word processor',
             'Written for one operating system (and its hardware); it must be changed to run on another'),
            ('A mobile application', 'An app installed on a phone',
             'Written for the phone\'s operating system; an app for one kind of phone is rebuilt for another'),
            ('A web application', 'Opened in a browser, such as online shopping or a school\'s result site',
             'Runs on any device that has a browser; it may use computers and storage on the cloud'),
            ('An embedded system', 'The program inside a digital watch, a music player, a traffic signal, a car, '
             'medical equipment or a washing machine',
             'Needs special programming tools; sometimes it is written in assembly language, so that it fits a small '
             'chip and runs fast')]


def s52():
    t = head('5.2', 'the steps of problem solving',
             'The book explains the steps analyse, algorithm, code, test and debug, the four kinds of testing, and '
             'testing against debugging with the report-card program.',
             'links the report-card program tested and debugged step by step, and holds, beyond the syllabus, Pólya\'s '
             'four steps, the moth of 1947 and, from the NCERT textbook, choosing a programming language.')
    t += table([('explained-testing-and-debugging.md', '*Explained:* the report-card program tested with marks whose '
                 'answers are known (0, 33, 100, 67 …), three bugs found by testing and removed by debugging, and the '
                 'four kinds of testing (unit, integration, system, acceptance) in the same program')])
    t += ('\n**Testing or debugging?** Testing **shows** that something is wrong: the program gives a wrong answer for '
          'a chosen input. Debugging **finds the cause and removes it**. A program is tested again after every '
          'correction, so the two take turns until every test passes.\n')
    t += ('\n## Pólya\'s four steps (beyond the syllabus)\n\n*Beyond the syllabus.* In 1945 the mathematician George '
          'Pólya wrote *How to Solve It* with four steps for solving any problem, long before computers were common. '
          'The steps of problem solving in the book are the same four, made for computers:\n\n'
          '| Pólya (1945) | The steps of problem solving |\n|---|---|\n')
    t += ''.join(f'| {a} | {b} |\n' for a, b in POLYA)
    ok(len(POLYA) == 4)
    t += ('\n*Reading the table:* "look back" is Pólya\'s name for checking the answer, which a programmer does by '
          'testing, and by debugging when a test fails.\n')
    t += ('\n## Why a fault is called a bug (beyond the syllabus)\n\n*Beyond the syllabus.* In 1947 the team of the '
          'Harvard Mark II computer found a **moth** stuck in one of its switches. They taped it into their logbook '
          'with the note "first actual case of bug being found". Engineers already called faults "bugs"; the moth made '
          'the word famous, and removing faults became **debugging**. The logbook page is in the Smithsonian museum in '
          'the USA.\n')
    t += ('\n## Choosing a programming language (in the NCERT textbook)\n\n*Beyond the syllabus (in NCERT).* No recent '
          'paper has asked it. The algorithm is written once; the language is chosen for where the program will run.\n\n'
          '| Where the program runs | Example | What it means for the language |\n|---|---|---|\n')
    t += ''.join('| ' + ' | '.join(r) + ' |\n' for r in PLATFORM)
    t += ('\n*Reading the table:* desktop and mobile programs are built for one operating system and its hardware; a '
          'web program reaches every device through a browser; an embedded program lives on one small chip.\n\n'
          '**Why not write everything in machine language?** Machine language (only 0s and 1s) is understood directly '
          'by the hardware but is very hard for people to read and change, and it runs on only one kind of computer. '
          'High-level languages such as Python, C, C++ and Java are close to English, easier to read, write and '
          'maintain, and **portable**: the same program runs on different computers with little or no change. Their '
          '**source code** is translated by a compiler or an interpreter (Chapter 2).\n')
    t += colour('reportcard', '5.2')
    t += ('\n**In one line:** analyse → algorithm → code → **test** (shows a fault) → **debug** (removes it) → test '
          'again; then the program is maintained.\n')
    write('more-5-2-steps-of-problem-solving.md', t)


# ================================================================= 5.3
KNUTH = [('Finiteness', 'It stops after a finite number of steps', 'Finiteness'),
         ('Definiteness', 'Every step is exact: only one meaning', 'Precision'),
         ('Input: zero or more', '"Print 1 to 10" needs no input at all', 'Input'),
         ('Output: one or more', 'An algorithm that gives nothing back solves nothing', 'Output'),
         ('Effectiveness', 'Every step can really be done, by hand if need be: "print tomorrow\'s Sensex" is exact '
          'but impossible', '(not in the book\'s list)')]


def s53():
    t = head('5.3', 'algorithms',
             'The book explains why an algorithm comes before the program, its five characteristics, the ATM '
             'algorithm and Euclid\'s method for the GCD.',
             'links the ATM algorithm run along every path and Euclid\'s method for more pairs, and holds, beyond the '
             'syllabus, Knuth\'s list of what every algorithm must have.')
    t += table([('explained-atm-algorithm.md', '*Explained:* the 13 steps of the ATM run along every path: the right '
                 'PIN at once, one wrong PIN, three wrong PINs, an amount more than the balance; the value of the wrong '
                 'tries after each step'),
                ('step-by-step-euclid-gcd.md', '*Step by step:* Euclid\'s method for more pairs (84 and 36, 1071 and '
                 '462, 17 and 5, 8 and 8, 12 and 18), each drawn with its tiles, why it works, and the LCM from the '
                 'GCD')])
    t += ('\n**Where do people get stuck?** At a jump such as "go back to step 4": the ATM page shows every step that '
          'runs, in order, so you can see the jump happen. In Euclid\'s method, at the swap when the smaller number '
          'comes first: the pair 12 and 18 shows it.\n')
    t += ('\n## Knuth\'s list (beyond the syllabus)\n\n*Beyond the syllabus.* The computer scientist **Donald Knuth** '
          'listed what every algorithm must have. His list and the book\'s five characteristics (precision, '
          'uniqueness, finiteness, input, output) say nearly the same:\n\n'
          '| Knuth | What it means | In the book |\n|---|---|---|\n')
    t += ''.join('| ' + ' | '.join(r) + ' |\n' for r in KNUTH)
    ok(len(KNUTH) == 5)
    t += ('\n*Reading the table:* Knuth adds **effectiveness**; the book adds **uniqueness** (the same input always '
          'gives the same result). So an algorithm **may have no input**, but it **always has an output**.\n')
    t += colour('atm', '5.3')
    t += ('\n**In one line:** an **algorithm** is a finite list of exact steps that turns the input into the output; '
          'it is written and checked **before** the program.\n')
    write('more-5-3-algorithms.md', t)


# ================================================================= 5.4
def fewest_notes(amount, notes=(500, 200, 100)):
    out, left = [], amount
    for n in notes:
        out.append(left // n)
        left %= n
    return out, left


def best_by_search(amount):
    best = None
    for a in range(amount // 500 + 1):
        for b in range(amount // 200 + 1):
            rest = amount - 500 * a - 200 * b
            if rest >= 0 and rest % 100 == 0:
                k = a + b + rest // 100
                best = k if best is None else min(best, k)
    return best


def s54():
    t = head('5.4', 'flowcharts: symbols, rules and the three building blocks',
             'The book explains the flowchart symbols, the rules, and sequence, selection and repetition.',
             'links more flowchart symbols that a few older papers ask, and holds, beyond the syllabus, why the ATM '
             'allows only three PIN tries and how it pays an amount in the fewest notes.')
    t += table([('sometimes-asked-more-symbols.md', '*Sometimes asked:* the document, predefined process, off-page '
                 'connector and other symbols, with where each is used')])
    t += ('\n**When to scan:** when a paper shows a symbol that is not in the symbols table of section 5.4.\n')
    tries = 10 ** 4
    ok(tries == 10 * 10 * 10 * 10 == 10000)
    hours, rest = divmod(tries, 3600)
    ok((hours, rest // 60, rest % 60) == (2, 46, 40))
    t += ('\n## Why only three PIN tries? (beyond the syllabus)\n\n*Beyond the syllabus.* A 4-digit PIN has '
          f'10 × 10 × 10 × 10 = **{tries:,}** possible values, from 0000 to 9999. A thief who could try one PIN a '
          f'second would try them all in {tries:,} seconds, about **{hours} hours {rest // 60} minutes**: trying every '
          'value is called **brute force**. With only three tries, the chance of guessing is 3 in 10,000, and then the '
          'card is blocked. The limit of three is a **repetition with a count**, the PIN loop of the ATM flowchart: it '
          'is part of the algorithm.\n')
    t += ('\n## The fewest notes for an amount (beyond the syllabus)\n\n*Beyond the syllabus.* The machine holds only '
          '₹500, ₹200 and ₹100 notes, so it can pay only a multiple of ₹100 (₹250 cannot be made): that is why the ATM '
          'algorithm checks the amount. To use the fewest notes, it takes **as many of the largest note as fit**, then '
          'the next, then the next:\n\n| Amount | ₹500 | ₹200 | ₹100 | Notes |\n|:-:|:-:|:-:|:-:|:-:|\n')
    for amt in (100, 300, 400, 900, 1600, 2800, 4700):
        (a, b, c), left = fewest_notes(amt)
        ok(left == 0 and 500 * a + 200 * b + 100 * c == amt)
        ok(a + b + c == best_by_search(amt), amt)
        t += f'| ₹{amt:,} | {a} | {b} | {c} | {a + b + c} |\n'
    ok(fewest_notes(2800) == ([5, 1, 1], 0))
    t += ('\n*Reading the table:* ₹2,800 = five ₹500 + one ₹200 + one ₹100, **7 notes**. Every row was checked against '
          'every other way of making the amount: none uses fewer notes. With these three notes, "largest first" '
          'always gives the fewest; with other notes it may not (₹600 from ₹500, ₹300 and ₹100 notes is two ₹300 '
          'notes, not ₹500 + ₹100).\n')
    ok(fewest_notes(600, (500, 300, 100)) == ([1, 0, 1], 0))
    t += colour('atm', '5.4')
    t += ('\n**In one line:** every flowchart is built from three blocks: **sequence** (do in order), **selection** '
          '(choose) and **repetition** (repeat); one Start, one Stop, and Yes and No on every diamond.\n')
    write('more-5-4-flowcharts.md', t)


# ================================================================= 5.5
def s55():
    t = head('5.5', 'drawing flowcharts: the five-step method and worked examples',
             'The book explains the five-step method (Read, Mark, List, Draw, Check) and ten worked examples, W1 to W10.',
             'links more questions worked through by the five-step method, the dry-run player and all 22 flowcharts of '
             'the CBSE practical programs.')
    t += table([('practice-five-step-method.md', '*Practice:* the five-step method on more questions, each worked '
                 'through Read, Mark, List, Draw, Check'),
                ('see-it-dry-run-player.md', '*See it:* the dry-run player: choose a worked example (or questions '
                 'Q26, Q28, Q30, Q33), type your own inputs and watch each box light up as its step runs'),
                ('practical-flowcharts.md', '*Practical:* all 22 flowcharts of the CBSE practical programs, each with '
                 'its pseudocode, its Python program and a walk-through'),
                ('questions/12-flowcharts-of-the-printed-questions.md', '*Practice:* the flowcharts of the book\'s '
                 'questions Q22 and Q24 to Q34, each with its walk-through')])
    t += ('\n**When to scan:** when you can follow the printed examples but get stuck on a new question. Read the '
          'question, mark what is given and what is asked, list the steps, draw, then check with the dry-run '
          'player.\n\n**In one line:** **Read, Mark, List, Draw, Check**: if the check fails, go back to the list.\n')
    write('more-5-5-drawing-flowcharts.md', t)


# ================================================================= 5.6
def s56():
    t = head('5.6', 'pseudocode',
             'The book explains pseudocode, its keywords, its benefits and how it differs from a flowchart.',
             'links every pseudocode of the chapter set beside its Python program, line for line.')
    t += table([('explained-pseudocode-to-python.md', '*Explained:* the keywords and the Python they become, then '
                 'W1 to W10 and the ATM, each pseudocode beside its Python program, and one algorithm in three '
                 'styles'),
                ('questions/12-flowcharts-of-the-printed-questions.md', 'The pseudocode of the book\'s questions Q22 '
                 'and Q24 to Q34, beside the Python program, made from the same flowchart')])
    t += ('\n**When to scan:** when you start writing Python in Chapters 6 to 10 and want to turn your pseudocode into '
          'a program: INPUT becomes `input()`, PRINT becomes `print()`, IF … ELSE … END IF becomes `if … else`, and '
          'WHILE … END WHILE becomes `while`.\n\n**In one line:** **pseudocode** is structured English with INPUT, '
          'PRINT, COMPUTE, IF … END IF and WHILE … END WHILE, written for people, not computers.\n')
    write('more-5-6-pseudocode.md', t)


# ================================================================= 5.7
def s57():
    t = head('5.7', 'verifying an algorithm: dry run and trace table',
             'The book explains a dry run, a trace table, and what a dry run finds.',
             'links more trace tables to fill in, each with its answer, and more algorithms with a bug to find by a '
             'dry run.')
    t += table([('practice-trace-tables.md', '*Practice:* how to make a trace table; W6 to W10 traced; the bug in '
                 'the time adder found by a dry run; ten trace tables to fill in, with answers'),
                ('questions/08-find-the-output.md', '*Practice:* 55 "find the output" questions, every answer found '
                 'by running the flowchart'),
                ('questions/09-spot-the-bug.md', '*Practice:* 15 algorithms, each with a bug to find')])
    t += ('\n**When to scan:** before a test, when "find the output" and "find the bug" questions need practice. Fill '
          'the trace table yourself first, then open the answer.\n\n**In one line:** a **dry run** follows the '
          'algorithm by hand with chosen inputs; a **trace table** records every variable after every step.\n')
    write('more-5-7-dry-run-and-trace-table.md', t)


# ================================================================= 5.8
def halving_guesses(target, lo=1, hi=1000):
    rows = []
    while True:
        mid = (lo + hi) // 2
        if mid == target:
            rows.append((lo, hi, mid, 'Yes: found'))
            return rows
        if target > mid:
            rows.append((lo, hi, mid, 'No: it is bigger'))
            lo = mid + 1
        else:
            rows.append((lo, hi, mid, 'No: it is smaller'))
            hi = mid - 1


def euclid_divisions(a, b):
    n = 0
    a, b = max(a, b), min(a, b)
    while b:
        a, b = b, a % b
        n += 1
    return n


def s58():
    t = head('5.8', 'comparing algorithms',
             'The book compares one-by-one search with halving, and four ways to test whether a number is prime, by '
             'time and by space.',
             'links the halving search look by look and the prime tests worked for many numbers, and holds halving '
             'for a number from 1 to 1,000, Euclid against listing divisors, and the sum of 1 to n by a loop and by '
             'the formula.')
    t += table([('step-by-step-halving-search.md', '*Step by step:* the halving search, look by look, for more names; '
                 'why 100 contacts need 7 looks, 1,000 need 10 and 1,00,000 need 17; the guessing game from 1 to 100'),
                ('explained-prime-tests.md', '*Helps you understand:* the four prime tests worked for many numbers, '
                 'and why each shorter test is still right'),
                ('step-by-step-euclid-gcd.md#6-why-not-just-list-the-divisors', '*Helps you understand:* Euclid '
                 'against listing all the divisors')])
    ok('## 6. Why not just list the divisors?' in body('step-by-step-euclid-gcd.md'))

    # halving from 1 to 1,000
    worst = max(len(halving_guesses(x)) for x in range(1, 1001))
    ok(worst == 10 == math.ceil(math.log2(1001)) and 2 ** 10 == 1024)
    rows = halving_guesses(737)
    ok(len(rows) <= 10 and rows[-1][2] == 737)
    t += ('\n## Halving: a number from 1 to 1,000\n\n*Helps you understand.* A friend thinks of a number from 1 to '
          '1,000 and answers only "bigger", "smaller" or "yes". Halving always guesses the middle of what is left. '
          'The friend\'s number is 737:\n\n| Look | Still possible | Guess (the middle) | Answer |\n|:-:|:-:|:-:|---|\n')
    for i, (lo, hi, mid, ans) in enumerate(rows, 1):
        t += f'| {i} | {lo} to {hi} | {mid} | {ans} |\n'
    t += (f'\n*Reading the table:* each "No" throws away half of what is left, so {len(rows)} looks found it. Tried for '
          f'every number from 1 to 1,000, halving never needed more than **{worst}** looks, because 2¹⁰ = 1,024 is '
          'more than 1,000. One by one, the number 1,000 would need 1,000 looks.\n')

    # Euclid against listing divisors
    t += ('\n## Euclid against listing divisors\n\n*Helps you understand.* To find the GCD by listing divisors, divide '
          'each number by 1, 2, 3 … up to itself (a trial division for every number up to it), then pick the largest '
          'common divisor. Euclid\'s method divides only until the remainder is 0.\n\n'
          '| Pair | GCD | Trial divisions, listing divisors | Divisions, Euclid |\n|:-:|:-:|:-:|:-:|\n')
    for a, b in ((30, 21), (84, 36), (1071, 462), (987, 610)):
        g = math.gcd(a, b)
        lst = a + b
        eu = euclid_divisions(a, b)
        t += f'| {a} and {b} | {g} | {lst:,} | {eu} |\n'
    ok(euclid_divisions(30, 21) == 3 and 30 + 21 == 51 and math.gcd(30, 21) == 3)
    ok(euclid_divisions(987, 610) == 14)
    t += ('\n*Reading the table:* the first row is the book\'s pair: 3 divisions against 51. 987 and 610 are two '
          'numbers of the Fibonacci series, the slowest pairs for Euclid\'s method, and it still needs only 14.\n')

    # the sum of 1 to n
    t += ('\n## The sum of 1 to n: a loop or the formula\n\n*Helps you understand.* A loop adds 1, 2, 3 … n one at a '
          'time: n additions. The formula n(n + 1) ÷ 2 needs one addition, one multiplication and one division, '
          'whatever n is.\n\n| n | Sum | Additions by the loop | Operations by the formula |\n|:-:|:-:|:-:|:-:|\n')
    for n in (10, 100, 1000, 100000):
        s = sum(range(1, n + 1))
        ok(s == n * (n + 1) // 2)
        t += f'| {n:,} | {s:,} | {n:,} | 3 |\n'
    t += ('\n*Reading the table:* both give the same sum (55 for n = 10), but the loop\'s work grows with n and the '
          'formula\'s does not. That is a difference in **time**; neither needs extra memory, so their **space** is '
          'the same.\n\n**In one line:** algorithms are compared by **time** (how many steps) and **space** (how much '
          'memory); halving needs a list **in order**.\n')
    write('more-5-8-comparing-algorithms.md', t)


# ================================================================= 5.9
REFINE = [('Level 1', 'Work out the result of a student'),
          ('Level 2', 'Input the five marks → find the lowest mark → decide pass or fail → if pass, find the grade → '
           'print the result'),
          ('Level 3', '"Decide pass or fail" becomes: is the lowest mark 33 or more? Yes: pass; No: fail. "Find the '
           'grade" becomes: work out the average; is it 90 or more? A; else is it 75 or more? B …')]


def s59():
    t = head('5.9', 'decomposition',
             'The book explains decomposition, the structure diagram, the food-delivery app and the railway '
             'reservation system, and computational thinking.',
             'links more systems decomposed, each with its structure diagram, and holds, beyond the syllabus, stepwise '
             'refinement and top-down and bottom-up design.')
    t += table([('explained-more-decompositions.md', '*Explained:* a school management system, a hospital system, a '
                 'school cricket tournament and a UPI payment, each decomposed with its structure diagram'),
                ('explained-more-decompositions.md#5-stepwise-refinement-the-report-card-from-one-line-to-boxes',
                 '*Beyond the syllabus:* stepwise refinement of the report card, from one line to boxes')])
    ok('## 5. Stepwise refinement: the report card, from one line to boxes' in body('explained-more-decompositions.md'))
    t += ('\n**When to scan:** before a long question that asks you to decompose a system you have not seen. Start '
          'from what the user does, make one part for each job, and join the parts at the end.\n')
    t += ('\n## Stepwise refinement, top-down and bottom-up (beyond the syllabus)\n\n*Beyond the syllabus.* '
          'Decomposition breaks a **problem** into parts. **Stepwise refinement** breaks an **algorithm** into '
          'smaller steps: a big step is written in one line, then each line is broken into smaller steps, again and '
          'again, until every step is simple enough to code. The report card of worked example W6, refined:\n\n'
          '| Level | The algorithm |\n|---|---|\n')
    t += ''.join(f'| {a} | {b} |\n' for a, b in REFINE)
    t += ('\n*Reading the table:* each level says the same as the one above it, in smaller steps; level 3 is close to '
          'the flowchart of W6.\n\nWorking from the whole down to the small steps is **top-down design**. Building '
          'a program up from small parts that are already made and tested (a part that finds the lowest mark, a part '
          'that finds the grade) is **bottom-up design**. Real programs use both.\n')
    t += colour('delivery', '5.9')
    t += ('\n**In one line:** **decomposition** breaks a big problem into parts that can be solved one at a time and '
          'joined; a **structure diagram** shows the parts as a tree.\n')
    write('more-5-9-decomposition.md', t)


# ================================================================= the printed questions' flowcharts
def exercises_page():
    t = ('# Practice: the flowcharts of the printed questions\n\n*Chapter 5 · Practice. The book prints questions Q22 and '
         'Q24 to Q34 (most of them NCERT\'s exercises) with their answers in words and says "the flowchart of every '
         'algorithm below, with its walk-through, is on the online question pages". Here they are. Every flowchart '
         'was run on many inputs and compared with a separate check; every number of the printed answers was checked '
         'against it.*\n\n*Every number on this page was computed by a program (`tools/ch05_exercises.py`, '
         '`tools/ch05_sections.py`) and checked.*\n\n')
    t += '| Question | Algorithm | Pattern |\n|:-:|---|---|\n'
    pat = {22: 'one choice', 24: 'sequence', 25: 'sequence', 26: 'choices in a ladder', 27: 'one choice',
           28: 'choices in a ladder', 29: 'choices in a row', 30: 'choices in a ladder', 31: 'loop until a total',
           32: 'choices, with actions', 33: 'choices in a ladder', 34: 'choices, with actions'}
    for n, slug, title, *_ in EX.Q:
        t += f'| Q{n} | [{title}](#q{n}-{slug}) | {pat[n]} |\n'
    t += ('\n*Question Q23 (a loop that runs a fixed number of times) is answered in the book with its pseudocode; the '
          'same kind of counted loop is drawn in worked examples W9 and W10.*\n\n')
    for n, slug, title, question, algo, walks, printed, note in EX.Q:
        actions = n in (32, 34)
        t += f'## Q{n}. {title} {{ #q{n}-{slug} }}\n\n*The question:* {question}\n\n'
        t += P2.pic(P2.drawn(algo), f'Flowchart of question Q{n}', 1.15, cap=640) + '\n\n'
        if actions:
            t += f'**Pseudocode**\n\n```text\n{algo.pseudocode_md()}\n```\n'
        else:
            t += P2.grid2(f'**Pseudocode**\n\n```text\n{algo.pseudocode_md()}\n```',
                          f'**Python**\n\n```python\n{algo.python.rstrip()}\n```')
        for w, p in zip(walks, printed):
            shown = ', '.join(map(str, w))
            if actions:
                ok(EX.actions_of(algo, w) == p)
                t += (f'\n**Walk-through for the answers {shown}**\n\n' + P2.walk_md(algo, list(w), telling=True)
                      + f'\n**What is done:** {"; ".join(p)}.\n\n')
            else:
                out, _ = algo.run(list(w))
                ok(out == p == algo.run_python(list(w)), (n, w))
                t += (f'\n**Walk-through for the input {shown}**\n\n' + P2.walk_md(algo, list(w), telling=True)
                      + f'\n**Output:** {" / ".join(out)}\n\n')
        if n == 30:
            t += ('**The old algorithm, dry run** (as in the book): IF n < 9 … ELSE IF n < 99 …\n\n'
                  '| n | The old algorithm prints | Right? |\n|:-:|---|---|\n')
            for v in EX.SIX:
                old = EX.old_digits(v)
                t += f'| {v} | {old} | {"yes" if old == EX.ref_digits(v)[0] else "**no**"} |\n'
            t += '\n'
        if note:
            t += f'*Note:* {note}\n\n'
        t += f'*Tested on {len(algo.tests)} inputs: the flowchart gave the expected answer every time.*\n\n'
    t = t.replace('](../../assets/images/', '](../../../assets/images/')   # the page is one folder deeper
    write('questions/12-flowcharts-of-the-printed-questions.md', t)
    # the questions index links the new page (ch05_typed_questions.py writes the index; add the line if missing)
    qi = CH / 'questions' / 'index.md'
    s = qi.read_text(encoding='utf-8')
    line = '- [The flowcharts of the printed questions Q22, Q24 to Q34: 12](12-flowcharts-of-the-printed-questions.md)'
    if line not in s:
        anchor = '- [Compare and choose: 20](11-compare-and-choose.md)'
        ok(anchor in s, 'questions index anchor')
        s = s.replace(anchor, anchor + '\n' + line)
        qi.write_text(s, encoding='utf-8', newline='\n')
        print('linked from questions/index.md')


# ================================================================= revise
CARD = [('Problem solving', 'identify the problem, develop an algorithm, implement it as a program'),
        ('The steps', 'analyse → algorithm → code → test → debug; then maintain'),
        ('Testing / debugging', 'testing shows a fault; debugging finds and removes it'),
        ('Algorithm', 'a finite list of exact steps: input → process → output'),
        ('Five characteristics', 'precision, uniqueness, finiteness, input, output'),
        ('Three building blocks', 'sequence, selection, repetition'),
        ('Input or output box', 'parallelogram; a decision: diamond; a process: rectangle'),
        ('Every diamond', 'one way in, two ways out: Yes and No'),
        ('Pseudocode keywords', 'INPUT, PRINT, COMPUTE, IF … END IF, WHILE … END WHILE'),
        ('Dry run / trace table', 'follow by hand / the value of every variable after every step'),
        ('Test data', 'normal, extreme, boundary, abnormal'),
        ('Time / space', 'how many steps / how much memory'),
        ('Halving needs', 'a list in order; 1,000 items in at most 10 looks'),
        ('Decomposition', 'big problem → parts → join; drawn as a structure diagram'),
        ('GIGO', 'garbage in, garbage out: a wrong input gives a wrong output')]


def revise():
    t = ('# Revise online: flashcards, glossary, the whole map, cover and recall\n\n*Chapter 5 · Revise. Use these the '
         'day before a test, and again a week later.*\n\n')
    t += table([('flashcards.md', 'Every term of the chapter on a card: say the meaning aloud, then turn it over'),
                ('glossary.md', 'Every term of the chapter, in alphabetical order, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map, section by section, with the key fact of every '
                 'concept'),
                ('revise-exam-bytes.md', 'The 18 exam tips printed in the chapter, in one place'),
                ('questions/index.md', 'About 300 questions with answers, by type, and the flowcharts of the printed '
                 'questions')])
    t += ('\n## Cover and recall: the one-page revision card\n\nCover the right-hand column, say the answer aloud, '
          'then uncover it.\n\n| Ask yourself | Answer |\n|---|---|\n')
    t += ''.join(f'| {a} | {b} |\n' for a, b in CARD)
    ok(max(len(halving_guesses(x)) for x in range(1, 1001)) == 10)
    write('revise-online.md', t)


# ================================================================= index
SEC = [('5.1', 'Problems and algorithms around you', 'more-5-1-problems-and-algorithms.md', []),
       ('5.2', 'The steps of problem solving', 'more-5-2-steps-of-problem-solving.md',
        ['explained-testing-and-debugging.md']),
       ('5.3', 'Algorithms', 'more-5-3-algorithms.md', ['explained-atm-algorithm.md', 'step-by-step-euclid-gcd.md']),
       ('5.4', 'Flowcharts: symbols, rules and the three building blocks', 'more-5-4-flowcharts.md',
        ['sometimes-asked-more-symbols.md']),
       ('5.5', 'Drawing flowcharts: the five-step method and worked examples', 'more-5-5-drawing-flowcharts.md',
        ['practice-five-step-method.md', 'see-it-dry-run-player.md', 'practical-flowcharts.md']),
       ('5.6', 'Pseudocode', 'more-5-6-pseudocode.md', ['explained-pseudocode-to-python.md']),
       ('5.7', 'Verifying an algorithm: dry run and trace table', 'more-5-7-dry-run-and-trace-table.md',
        ['practice-trace-tables.md']),
       ('5.8', 'Comparing algorithms', 'more-5-8-comparing-algorithms.md',
        ['step-by-step-halving-search.md', 'explained-prime-tests.md']),
       ('5.9', 'Decomposition', 'more-5-9-decomposition.md', ['explained-more-decompositions.md'])]


def tag(name):
    if name.startswith('sometimes-'):
        return '<span class="syl-tag syl-tag--sometimes">Sometimes asked</span>'
    return '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'


def index():
    old = body('index.md')
    pics = old[old.index('## Full-colour pictures'):]
    for m in re.findall(r'\]\((\.\./\.\./assets/images/ch05/[^)]+)\)', pics):
        ok((CH / m).resolve().exists(), m)
    t = ('# Chapter 5: Introduction to Problem Solving\n\nThe online pages of Chapter 5 of *Computer Science with '
         'Python, CBSE Class XI*, section by section. The code printed at the end of each section opens its "Online '
         'for" page, which links every page of that section. The tag says whether a page is for the exam.\n\n')
    used = set()
    for sec, title, page, pages in SEC:
        t += f'## {sec} {title}\n\n| Online page | Tag |\n|---|---|\n'
        for p in [page] + pages:
            ok((CH / p).exists(), p)
            t += f'| [{"Online for " + sec if p == page else TITLE[p]}]({p}) | {tag(p)} |\n'
            used.add(p)
        t += '\n'
    end = [('questions/index.md', 'Questions with answers, by type'),
           ('questions/12-flowcharts-of-the-printed-questions.md', 'The flowcharts of the printed questions'),
           ('explained-card-game.md', 'The card game of question Q13, in full'),
           ('revise-online.md', 'Revise online: flashcards, glossary, the whole map, cover and recall'),
           ('flashcards.md', 'Flashcards'), ('glossary.md', 'Glossary'),
           ('revise-chapter-map.md', 'The whole chapter map'),
           ('revise-exam-bytes.md', 'Exam Bytes: the 18 exam tips of the chapter')]
    t += '## The whole chapter\n\n| Online page | Tag |\n|---|---|\n'
    for p, name in end:
        ok((CH / p).exists(), p)
        t += f'| [{name}]({p}) | {tag(p)} |\n'
        used.add(p)
    t += '\nThe Python programs of this chapter can be run in Google Colab with Chapter 6, when you start Python.\n\n'
    pages = {f.name for f in CH.glob('*.md')} - {'index.md'}
    ok(pages <= used, 'pages missing from the index: %s' % sorted(pages - used))
    write('index.md', t + pics)


if __name__ == '__main__':
    exercises_page()
    read_titles()
    s51(); s52(); s53(); s54(); s55(); s56(); s57(); s58(); s59()
    revise()
    read_titles()
    index()
    print(N_OK, 'checks, 0 wrong')
