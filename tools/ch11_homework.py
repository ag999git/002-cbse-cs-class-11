"""Chapter 11 homework sheets and their answer key (3 Dec 2026; online plan ch11-online-plan-v4-1.md, O16), as Chapters 9
and 10: three sheets without answers (A short answers; B which kind of error, and what the screen shows; C correct the
code), and the key on its own page, so that a teacher can give the sheets and keep the key. All programs are new (none is
on the question pages or in print); every screen, message and kind is made by Python, and every corrected program is run.
Run from the repository root:  py -3.12 tools/ch11_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch11_typed_questions as T  # noqa: E402
from ch11_common import D, PYV, checks, ok  # noqa: E402

SHORT = [
    ('Name the three kinds of error. For each, say whether any line runs.',
     'Syntax (no line runs), run-time (the lines before it run), logical (every line runs).', '11.1'),
    ('Why is a logical error harder to find than a run-time error?',
     'A run-time error stops the program and names the line; a logical error gives no message, so only a test with a '
     'known answer shows it.', '11.4'),
    ('Give one line that causes a `ValueError` and one that causes a `TypeError`.',
     '`int("12kg")` (the right type, a string, but not a number); `"12" + 3` (a string and a number cannot be added).',
     '11.3'),
    ('A program prints nothing at all and shows `SyntaxError` naming line 12. Why did lines 1 to 11 not run?',
     'Python checks the whole program before running any line; the error on line 12 stopped it at that check.', '11.2'),
    ('What is a test case? Why should a test include values at a limit?',
     'An input with the answer it should give. Mistakes such as `>` written for `>=` show only at the limit itself.',
     '11.7'),
    ('Give two ways of finding where a logical error enters a program.',
     'A trace table (code tracing) on paper; `print()` lines that show the values (and their types) at chosen places; '
     'IDLE\'s debugger, stepping line by line.', '11.7'),
    ('What is the difference between Step and Go in IDLE\'s debugger?',
     'Step runs one line and pauses; Go runs on until a breakpoint or the end.', '11.7'),
    ('Why may the mistake be on a line earlier than the one named in a traceback?',
     'The named line is where Python noticed the problem; a wrong value may have been made earlier (a count left at 0, '
     'then a division by it).', '11.6'),
]

# (meant, program, typed, corrected program for a logical error or None)
KIND = [
    ('print the price of 4 pens at ₹15', 'print("Cost:" 4 * 15)', [], None),
    ('print each item\'s share of ₹90', 'items = int(input("Items: "))\nprint(90 / items)', ['0'], None),
    ('print the even numbers 2 to 8', 'for n in range(2, 8, 2):\n    print(n)', [], 'for n in range(2, 9, 2):\n    print(n)'),
    ('print the first letter of "SALE"', 'word = "SALE"\nprint(word[0])', [], None),
    ('add the two numbers typed', 'a = input("a: ")\nb = int(input("b: "))\nprint(a + b)', ['3', '4'], None),
    ('print 20% of 450', 'print(450 * 20 % 100)', [], 'print(450 * 20 / 100)'),
    ('print "Done" after the loop', 'for i in range(2):\n    print(i)\nprint("Done"', [], None),
    ('print the stock of size M', 'stock = {"S": 2, "M": 5}\nprint(stock["M"])', [], None),
]

# (task, program with errors, corrected program, typed, corrections)
CORRECT = [
    ('Print "Adult" for 18 or more, else "Minor".',
     'age = input("Age: ")\nif age >= 18\n    print("Adult")\nelse:\n    print("Minor")',
     'age = int(input("Age: "))\nif age >= 18:\n    print("Adult")\nelse:\n    print("Minor")', ['20'],
     ['line 1: `int()` round `input()`', 'line 2: a colon after the `if` header']),
    ('Print the sum of 1 to 10.',
     'total = 0\nfor i in range(1, 10):\n    total = total + i\nPrint(total)',
     'total = 0\nfor i in range(1, 11):\n    total = total + i\nprint(total)', [],
     ['line 2: `range(1, 11)` (10 was left out)', 'line 4: `Print` → `print`']),
    ('Print the bill for a quantity at ₹250 each.',
     'qty = int(input("Qty: ")\nbill = qty * 250\nprint("Bill:", Bill)',
     'qty = int(input("Qty: "))\nbill = qty * 250\nprint("Bill:", bill)', ['3'],
     ['line 1: the bracket of `int(` closed', 'line 3: `Bill` → `bill`']),
    ('Count the vowels in a word.',
     'word = input("Word: ")\ncount = 0\nfor ch in word:\n    if ch in "aeiou"\n        count = count + 1\nprint(count)',
     'word = input("Word: ")\ncount = 0\nfor ch in word:\n    if ch in "aeiou":\n        count = count + 1\nprint(count)',
     ['education'], ['line 4: a colon after the `if` header']),
    ('Print the numbers typed until 0, then their count.',
     'count = 0\nwhile True:\n    n = int(input("n: "))\n    if n == 0\n        break\n    count = count + 1\nprint("Count:" count)',
     'count = 0\nwhile True:\n    n = int(input("n: "))\n    if n == 0:\n        break\n    count = count + 1\nprint("Count:", count)',
     ['4', '9', '0'], ['line 4: a colon after the `if` header', 'line 7: a comma between the two values']),
]


def main():
    hw = ('# Homework sheets: Chapter 11\n\n*Chapter 11 · Practice. Three sheets without answers, to print or copy. The '
          'answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n'
          '## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 11\n\n*Chapter 11 · Practice. Every screen and every message was '
           f'made by running Python {PYV}; every corrected program was run.*\n\n## Sheet A\n\n')
    for i, (q, a, s) in enumerate(SHORT, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    ok(T.result('int("12kg")')[2].startswith('ValueError') and T.result('"12" + 3')[2].startswith('TypeError'))
    hw += ('\n## Sheet B: which kind of error? (2 marks each)\n\nFor each program, say whether it has a syntax error, a '
           'run-time error, a logical error or no error, and write what the screen shows.\n\n')
    key += '\n## Sheet B\n\n'
    kinds = set()
    for i, (meant, src, typed, fix) in enumerate(KIND, 1):
        k, scr, msg, line = T.kind_of(src, typed, fix)
        kinds.add(k)
        body = '\n'.join('   ' + ln for ln in src.split('\n'))
        hw += (f'{i}. Meant to {meant}.' + (f' Typed: {", ".join(typed)}.' if typed else '') + f'\n\n   ```python\n{body}\n   ```\n\n')
        shown = '\n'.join('   ' + ln for ln in T.shown_result(src, typed).split('\n'))
        key += (f'{i}. **{T.NAMES[k].capitalize()}**' + (f' (line {line})' if line else '') + '. The screen:\n\n'
                f'   ```text\n{shown}\n   ```\n\n')
    ok(kinds == set(T.NAMES), kinds)
    hw += '\n## Sheet C: correct the code (3 marks each)\n\nRewrite each program after removing all its errors.\n\n'
    key += '\n## Sheet C\n\n'
    for i, (task, wrong, right, typed, fixes) in enumerate(CORRECT, 1):
        k, _, _, _ = T.result(wrong, typed)
        ok(k in ('syntax', 'run-time'), task)
        rk, rscr, rmsg, _ = T.result(right, typed)
        ok(rk == 'none', (task, rmsg))
        body = '\n'.join('   ' + ln for ln in wrong.split('\n'))
        hw += f'{i}. {task}\n\n   ```python\n{body}\n   ```\n\n'
        good = '\n'.join('   ' + ln for ln in right.split('\n'))
        scr = '\n'.join('   ' + ln for ln in rscr.rstrip('\n').split('\n'))
        key += (f'{i}. Corrections: ' + '; '.join(fixes) + '.\n\n' + f'   ```python\n{good}\n   ```\n\n'
                + (f'   *Typed: {", ".join(typed)}.*\n\n' if typed else '') + f'   ```text\n{scr}\n   ```\n\n')
    ok(T.result(CORRECT[1][2])[1] == '55\n' and T.result(CORRECT[3][2], ['education'])[1].endswith('5\n'))
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(SHORT)} + {len(KIND)} + {len(CORRECT)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
