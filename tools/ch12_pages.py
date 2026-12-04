"""Chapter 12 online pages (3 Dec 2026; online plan ch12-online-plan-v3-1.md, approved "yes to all": O-A to O-G).
  more-12-1-strings.md              O3  four ways to write a string, strings over several lines, the empty string, str(),
                                        "str as a name" (BM8), the codes of common characters (QR 1202)
  more-12-2-indexing.md             O4  positions both ways, positions as expressions, IndexError, how a string is stored
                                        (BM12, Sometimes box), "position" in other books (BM16) (QR 1203)
  more-12-3-immutable.md            O5  the proof on more strings, the name that moves (picture), every "change" a new
                                        string, the link to Chapter 13 (QR 1204)
  more-12-4-escape-sequences.md     O6  each escape run, a quote three ways, the Windows path, raw strings (blue box) (QR 1205)
  more-12-5-operations.md           O7  + and * with every pair (BM4), in with a number (BM14), ten comparisons, the codes,
                                        dictionary order with lower() (QR 1206)
  more-12-6-slicing.md              O8  slices on three strings, s[:n] + s[n:] for any n (BM18), negative steps (QR 1207)
  more-12-7-traversing.md           O10 the flowcharts of 12.7, NCERT's reverse (BM9), the counter mistake run (QR 1208)
  more-12-8-methods.md              O11 the 19 methods on more strings, start and end (BM17), rfind (BM7), the strip()
                                        and replace() traps (BM13, Sometimes box) (QR 1209)
  more-12-9-programs.md             O13 the flowcharts of 12.9, nine more programs (BM10), NCERT's five problems (QR 1210)
  sometimes-asked-more-methods.md   O15 swapcase, istitle, rfind/rindex, two decimal places (A4), NCERT exercises 1 and 2
  beyond-more-about-strings.md      O16 raw strings, f-strings, isdecimal, rjust/ljust/center/zfill, "नमस्ते"
  challenge-strings.md              O17 the secret code, the longest run of consonants
  index.md                          O1  every page in three groups (H4), NCERT's order, the order-form picture (QR 1201)
  practise-and-revise.md            O24 the end page (QR 1212)
Every value, output and message is made by a fresh Python 3.12 (ch12_common.evals, screen, message_of).
Run from the repository root:  python tools/ch12_pages.py"""
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch12_flow as F  # noqa: E402
from ch12_common import (D, PYV, c, checks, code, evals, further_box, head, links, message_of, numbered, ok,  # noqa: E402
                         run, screen, shown, sometimes_box, table, val, write)
from ch12_qflow import render  # noqa: E402


def prog(src, typed=(), label='The screen'):
    """A program and what the screen shows (prompts and typed values; the error's last line if it stops)."""
    out, err = screen(src, typed)
    return (code(numbered(src), 'text') + f'\n*{label}' + (f' for {", ".join(repr(t) for t in typed)}' if typed else '')
            + ':*\n\n' + code(out + (err + '\n' if err else '') or '(nothing printed)', 'text') + '\n')


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def flows(keys, intro):
    items = F.items()
    t = '## The flowcharts of this section\'s programs\n\n' + intro + (
        'Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the '
        'screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.\n\n')
    for k in keys:
        it = items[k]
        t += render(it, f'In the book: {it.where}' if it.where.startswith('section') else it.where.capitalize(),
                    PROBLEMS[k], it.hint or ANSWERS.get(k, ''), level='###')
    return t


PROBLEMS = {
    'each': 'Print each character of `"BLU"` with its code.',
    'pos-for': 'Print each position of `size = "XL"` with the character there, using `for` and `range(len(size))`.',
    'pos-while': 'The same with a `while` loop.',
    'count-digits': 'Count the digits in the product code `"TSH-BLU-M-0499"`.',
    'first-digit': 'Find the position of the first digit in the product code `"TSH-BLU-M-0499"` (−1 if there is none).',
    'counter-wrong': 'Count the digits in a product code, **with the common mistake**: the counter is given its first value '
                     'inside the loop.',
    'ncert-reverse': 'Read a string and print it backwards **without making a new string**, using negative positions.',
    'transform': 'Read a string. Make a new string in which every capital becomes small, every small letter becomes a '
                 'capital, every digit is replaced by that digit plus 1, and every other character by `#`.',
    'stats': 'Read a line and count its capitals, small letters, digits, spaces and other characters.',
    'vowels': 'Read a string and count its vowels and consonants (capital or small).',
    'words': 'Read a sentence and count its words (single spaces between words).',
    'reverse': 'Read a string and make its reverse with a loop.',
    'palindrome1': 'Read a word and say whether it is a palindrome (the same backwards), using a slice.',
    'palindrome2': 'The same, comparing the first and last characters, then the next pair inwards, with two positions.',
    'order': 'The order form: read a name, a phone number (until it has exactly 10 digits), a coupon and a product code; '
             'tidy and check each, and print the order.',
    'digit-sum': 'Read a string and print the sum of the digits in it (the other characters are skipped).',
    'positions-of': 'Read a string and a character; print every position where the character occurs, or say that it '
                    'is not there.',
    'double': 'Read a string and print it with every character doubled (`"Hi"` becomes `"HHii"`).',
    'alternate': 'Read a word and print it with the characters at odd positions (1, 3, 5 …) made capitals.',
    'has-zero': 'Read a whole number and say whether it contains the digit 0.',
    'capitalise': 'Read a sentence and print it with the first letter of each word made a capital, with a loop '
                  '(not `title()`).',
    'pin': 'Read an address and pick out its 6-digit PIN code (the first six digits in a row).',
    'find-count': 'Read a text and a part to look for; count how often the part appears, using `find()` in a loop '
                  '(not `count()`).',
    'ncert-1': 'Read lines of text until Enter is pressed on an empty line. Count all the characters (spaces included), '
               'the letters, the digits, the special symbols and the words (one space between words).',
    'ncert-3': 'Read a string and a character; make a new string with every copy of that character deleted.',
    'ncert-5': 'Read a sentence and replace each space by a hyphen.',
    'secret': 'Read a message and a shift k; print the message with every letter moved k places along the alphabet '
              '(after Z comes A again); other characters stay as they are.',
    'consonants': 'Read a word and print the length of its longest run of consonants (letters that are not vowels) '
                  'one after another.',
}
ANSWERS = {
    'transform': 'The trace table of the book follows the same five runs round the loop. The digit 9 becomes `10`, two '
                 'characters: `str(int(ch) + 1)`.',
    'stats': 'Every character takes exactly one branch, so the five counts add up to the length of the line.',
    'vowels': 'The loop runs over `s.lower()`, a new string in small letters, so one test `ch in "aeiou"` catches both '
              'kinds; a digit or a space is neither vowel nor consonant (the `elif` asks `isalpha()`).',
    'words': 'With only spaces, `strip()` leaves the empty string, the decision says No, and the count stays 0.',
    'reverse': '`rev = ch + rev` puts each new character **in front**: B, LB, ULB, EULB.',
    'palindrome1': '`w[::-1]` is the reverse; `lower()` first, so that "Level" counts.',
    'palindrome2': 'The loop stops at the first pair that differs (`break`), or when `i` and `j` meet in the middle.',
    'order': 'The arrow back (`while True`) has no box: the only way out is the `break` when the phone has 10 digits.',
}


# ================================================================ O3: 12.1
def page_121():
    t = head('Online for 12.1: strings', 'section 12.1',
             'Every way to write a string, strings over several lines, the empty string and the space, `str()`, the '
             'mistake of naming a variable `str`, and the codes of common characters.')
    ways = ["'Riya'", '"Riya"', "'''Riya'''", '"""Riya"""']
    tb, rs = table('', ways + [f'len({w})' for w in ways[:1]] + [' == '.join(ways)])
    ok(rs[-1] == ('value', 'True') and all(r == ('value', "'Riya'") for r in rs[:4]))
    t += ('## Four ways to write a string\n\nA string can be written between single quotes, double quotes, three single '
          'quotes or three double quotes. All four make **the same** string: the quotes only mark where it starts and '
          'ends, and are not part of it. The shell always shows a string between single quotes, however it was '
          'written.\n\n' + tb)
    tb, rs = table('', ['"Riya\'s cap"', '\'She said "Yes"\'', '"""She said "Riya\'s" """', 'len("Riya\'s")'])
    t += ('## A quote inside a string\n\nUse the **other** kind of quote around the string: double quotes round a string '
          'that has an apostrophe, single quotes round one that has double quotes. Three quotes allow both kinds '
          'inside. (Section 12.4 shows the fourth way: a backslash before the quote.)\n\n' + tb)
    note = 'note = """Size M\nColour blue"""\nprint(note)\nprint(len(note))\n'
    out = run(note)
    ok(out == 'Size M\nColour blue\n18\n')
    ok(val('"""Size M\nColour blue"""') == "'Size M\\nColour blue'")
    bad = 'note = "Size M\nColour blue"\n'
    msg = message_of(bad)
    t += ('## Strings over several lines\n\nOnly a string in **three** quotes may run over several lines. The line break '
          'you type inside it becomes part of the string: it is one character, the **newline**, written `\\n` (section '
          '12.4). So the string below has 6 + 1 + 11 = 18 characters:\n\n' + prog(note) +
          'The shell shows the same string on one line, with the newline written as `\\n`: '
          f'`{val(chr(34) * 3 + "Size M" + chr(10) + "Colour blue" + chr(34) * 3)}`.\n\n'
          'A string in single or double quotes must end on the line where it starts:\n\n' + code(numbered(bad), 'text') +
          f'\n*What Python says:* `{msg}`. It stops before running anything (a syntax error, Chapter 11).\n\n'
          'Chapter 6 used three quotes for notes in a program: a string on a line of its own, used for nothing, is '
          'ignored when the program runs, so it serves as a note of several lines.\n\n')
    tb, rs = table('', ['len("")', 'len(" ")', '"" == " "', '"" + "Riya"', '" " + "Riya"', '"Riya" * 0'])
    ok([r[1] for r in rs] == ['0', '1', 'False', "'Riya'", "' Riya'", "''"])
    t += ('## The empty string and the space\n\n`""` is the **empty string**: no character at all, length 0. `" "` is a '
          'string of one character, the space, length 1. They are different strings, and adding the empty string to '
          'another string changes nothing.\n\n' + tb)
    tb, rs = table('', ['str(499)', 'str(4.5)', 'str(True)', 'str(None)', 'len(str(2026))', 'str(499) + "!"', '"Rs " + str(499)'])
    t += ('## Turning a value into a string: `str()`\n\n`str()` makes a string of the way a value is written. It is needed '
          'whenever a number must be joined to a string with `+` (section 12.5).\n\n' + tb)
    wrong = 'str = "TSH-BLU"\nprice = 499\nprint("Price: " + str(price))\n'
    out, err = screen(wrong)
    ok(err == "TypeError: 'str' object is not callable")
    right = 'code = "TSH-BLU"\nprice = 499\nprint("Price: " + str(price))\n'
    ok(run(right) == 'Price: 499\n')
    t += three_parts('thinking that `str` is a good name for a string',
                     'a variable that holds a string may be called `str`.',
                     '`str` is not a keyword, so Python allows the name, but the name then refers to your string instead '
                     'of the function `str()`. The next `str(price)` tries to call a string as if it were a function:',
                     'choose a name that says what the string holds, such as `code`, `name` or `text`. The same '
                     'holds for `len`, `input`, `print`, `int` and `list`.')
    t += code(numbered(wrong), 'text') + f'\n*What Python says:* `{err}` (on line 3).\n\n'
    t += ('Four recent school papers name a variable `str` (or `Str`) in their questions. That is legal, and their programs '
          'work as long as they never call `str()` after it. Read such a question as it is written; in your own programs, '
          'choose another name.\n\n')
    chars = ['"A"', '"Z"', '"a"', '"z"', '"0"', '"9"', '" "', '"₹"', '"अ"']
    rs = evals('', [f'ord({x})' for x in chars])
    ok([r[1] for r in rs[:7]] == ['65', '90', '97', '122', '48', '57', '32'] and rs[8][1] == '2309')
    t += ('## The codes of common characters\n\n`ord()` gives the code of one character; `chr()` gives the character of a '
          'code. The code is the character\'s number in **Unicode**, the code of every character of every language '
          '(Chapter 4). For the first 128 characters it is the same as the ASCII code.\n\n| Character | `ord()` gives |\n|---|---|\n'
          + ''.join(f'| {c(x)} | `{r[1]}` |\n' for x, r in zip(chars, rs)) + '\n')
    tb, rs = table('', ['chr(65)', 'chr(97)', 'chr(48)', 'chr(8377)', 'chr(ord("A") + 2)', 'ord("ab")'])
    t += tb + ('The last line: `ord()` takes **one** character only. `ord()` and `chr()` are borderline for the exam '
               '(sometimes asked); the [Challenge page](challenge-strings.md) uses them for a secret code.\n\n')
    write('more-12-1-strings.md', t)


# ================================================================ O4: 12.2
def positions_table(s):
    n = len(s)
    rs = evals(f's = {s!r}', [f's[{i}]' for i in range(n)])
    ok(all(r[1] == repr(ch) for r, ch in zip(rs, s)))
    back = evals(f's = {s!r}', [f's[{i - n}]' for i in range(n)])
    ok(back == rs)
    return (f'`s = {s!r}`, `len(s)` is {n}:\n\n| Character | ' + ' | '.join(c(ch) for ch in s) + ' |\n|---|'
            + '---|' * n + '\n| From the start | ' + ' | '.join(str(i) for i in range(n)) + ' |\n| From the end | '
            + ' | '.join(str(i - n) for i in range(n)) + ' |\n\n')


def page_122():
    t = head('Online for 12.2: positions', 'section 12.2',
             'Positions in both directions on more strings, a position written as an expression, the positions that do '
             'not exist, how a string is kept in memory, and what other books mean by "position".')
    t += ('## Positions in both directions\n\nEach character has two positions: counted from the start (0, 1, 2 …) and '
          'from the end (−1 is the last). For any character, the position from the end is the position from the start '
          'minus the length. Every cell below was checked by Python.\n\n')
    for s in ('PYTHON', 'Riya S', '₹499'):
        t += positions_table(s)
    t += 'A space is a character with its own position, and so is `₹`.\n\n'
    tb, rs = table('s = "SHIRTS"', ['s[len(s) - 1]', 's[len(s) // 2]', 's[-len(s)]', 's[2 * 2]', 's[0] + s[-1]', 's[1] * 3'])
    t += ('## A position can be an expression\n\nBetween the square brackets any expression that gives a whole number may '
          'stand: Python works it out first, then takes the character. For `s = "SHIRTS"`:\n\n' + tb)
    tb, rs = table('s = "SHIRTS"', ['s[6]', 's[len(s)]', 's[-7]', 's[1.5]', 's["1"]', 's[5 // 2]', 's[int("1")]'])
    ok(rs[0][1] == 'IndexError: string index out of range' and rs[3][0] == 'error')
    t += ('## Positions that do not exist\n\n`s = "SHIRTS"` has the positions 0 to 5, and −1 to −6. Any other whole number '
          'gives an `IndexError`; a position that is not a whole number gives a `TypeError`, even a float such as 1.5 or a '
          'digit in quotes.\n\n' + tb)
    tb, rs = table('s = "SHIRTS"', ['type(s[0])', 'len(s[0])', 's[0][0]', 's[0] == "S"'])
    t += ('## One character is a string too\n\nPython has no separate type for one character: `s[0]` is a string of '
          'length 1, so the position of its own first character is again itself.\n\n' + tb)
    t += sometimes_box(
        '**How is a string stored?** Python keeps the characters of a string **side by side** in the computer\'s memory, '
        'one after the other, in the order of their positions. The index of a character says how far it is from the '
        'first one: `s[0]` is the first place, `s[3]` the place three steps further on.\n\n'
        '| Memory place | 1st | 2nd | 3rd | 4th | 5th | 6th |\n|---|---|---|---|---|---|---|\n'
        '| Character of `"SHIRTS"` | `S` | `H` | `I` | `R` | `T` | `S` |\n| Index | 0 | 1 | 2 | 3 | 4 | 5 |\n\n'
        'This is why the first index is 0 (the first character is 0 steps from the start), and why `s[i]` is found at '
        'once, for any `i`, without walking through the characters before it. One paper asks: "How are strings stored '
        'internally?" Answer: *as a sequence of characters in consecutive memory places, each with an index, starting '
        'from 0 (and from −1 at the end).*')
    t += ('## "Position" in other books\n\nThis book uses **position** and **index** for the same number, counted from 0, '
          'as section 12.2 says. Some books count positions the way people do, from 1 ("the first character is in '
          'position 1"), and use the word index for the number from 0. In those books the character in position 1 has '
          'index 0. If a question says **index**, it always means the number from 0.\n\n'
          '*Assertion–reason, in this kind:* **A:** The character at index 2 of `"SHIRTS"` is `"I"`. **R:** Indexes of a '
          'string start from 0. *Answer:* A and R are both true, and R explains A: index 0 is `"S"`, 1 is `"H"`, 2 is '
          '`"I"`.\n\n')
    ok('SHIRTS'[2] == 'I')
    write('more-12-2-indexing.md', t)


# ================================================================ O5: 12.3
def page_123():
    t = head('Online for 12.3: a string cannot change', 'section 12.3',
             'The proof on more strings, the name that moves to a new string, every "change" that is really a new '
             'string, and the link to lists, which can change.')
    rows = []
    for src in ('s = "TSH"\ns[0] = "P"\n', 's = "m"\ns[0] = "M"\n', 's = "SHIRT"\ns[-1] = "S"\n', 's = "SHIRTS"\ndel s[5]\n'):
        rows.append((src, message_of(src)))
    ok(rows[0][1] == "TypeError: 'str' object does not support item assignment")
    ok(rows[3][1] == "TypeError: 'str' object doesn't support item deletion")
    t += ('## The proof on more strings\n\nNo character of a string can be replaced, and none can be removed. Each '
          'program below stops at its second line:\n\n| Program | What Python says |\n|---|---|\n'
          + ''.join(f'| {c(s.strip().replace(chr(10), " ⏎ "))} | {c(m)} |\n' for s, m in rows) +
          '\n`⏎` marks a new line. `del` (delete) is a Python keyword that removes something; it works on a list, not on '
          'a string.\n\n')
    t += ('## The name moves; the string stays\n\nWhen you write `code = "PSH-BLU-M-0499"` after `code = "TSH-BLU-M-0499"`, '
          'no string is changed. Python makes the new string and ties the name `code` to it; the old string is still there, '
          'unchanged, as long as another name is tied to it:\n\n'
          '![The name code moves from the old string to the new one; the name old still shows the old string, unchanged]'
          '(../../assets/images/ch12/c12-col-name-moves.png){ width="620" }\n\n')
    demo = 'code = "TSH-BLU-M-0499"\nold = code\ncode = "P" + code[1:]\nprint(old)\nprint(code)\n'
    ok(run(demo) == 'TSH-BLU-M-0499\nPSH-BLU-M-0499\n')
    t += prog(demo) + ('Line 3 builds a **new** string from `"P"` and a slice of the old one, and moves the name `code` '
                       'to it. `old` still shows the old string: nothing in it changed.\n\n')
    exprs = ['s.upper()', 's.replace("t", "p")', 's + "-M"', 's[1:]', 's * 2', 's.strip("t")']
    rs = evals('s = "tsh"', exprs + ['s'])
    ok(rs[-1] == ('value', "'tsh'"))
    t += ('## Every "change" is a new string\n\nEach expression below gives a **new** string. After all of them, `s` is '
          'still `"tsh"`:\n\n| Expression (`s = "tsh"`) | The new string |\n|---|---|\n'
          + ''.join(f'| {c(e)} | {shown(r)} |\n' for e, r in zip(exprs, rs)) + f'| `s` afterwards | {shown(rs[-1])} |\n\n'
          'To keep a new string, tie a name to it: `s = s.upper()`. The name `s` then refers to `"TSH"`; the string '
          '`"tsh"` itself was never changed.\n\n')
    lst = 'sizes = ["S", "M", "L"]\nsizes[0] = "XS"\nprint(sizes)\n'
    ok(run(lst) == "['XS', 'M', 'L']\n")
    t += ('## Lists can change (Chapter 13)\n\nA list, met in Chapter 7, can be changed in place: an item can be '
          'replaced.\n\n' + prog(lst) + 'Chapter 13 shows lists in full, and why the difference matters.\n\n')
    write('more-12-3-immutable.md', t)


# ================================================================ O6: 12.4
def page_124():
    t = head('Online for 12.4: escape sequences', 'section 12.4',
             'Each escape sequence run, a quote inside a string three ways, why a Windows path breaks, and raw strings.')
    lines = [r'print("Size:\tM")', r'print("Line 1\nLine 2")', r'print("Riya\'s cap")', r"print('Riya\'s cap')",
             r'print("She said \"Yes\"")', r'print("C:\\Users")', r'print("A\tB\nC\tD")']
    t += ('## Each escape sequence, run\n\nA backslash `\\` inside a string starts an **escape sequence**: the backslash and '
          'the character after it stand for **one** character. Each line below was run; the screen is shown under it.\n\n')
    for ln in lines:
        out = run(ln + '\n')
        t += code(ln, 'python') + code(out, 'text') + '\n'
    tb, rs = table('', [r'len("\t")', r'len("\n")', r'len("\\")', r'len("Size:\tM")', r'len("C:\\Users")'])
    ok([r[1] for r in rs] == ['1', '1', '1', '7', '8'])
    t += '**Each escape is one character.** The lengths show it:\n\n' + tb
    tb, rs = table('', ['"Riya\'s"', "'Riya\\'s'", '"""Riya\'s"""'])
    ok(len({r[1] for r in rs}) == 1)
    t += ('## A quote inside a string, three ways\n\nAll three give the same string:\n\n' + tb)
    path = 'print("C:\\new\\table")\n'
    out = run(path)
    ok(out == 'C:\n' + 'ew\table\n')
    t += ('## Why a Windows path breaks\n\nIn `"C:\\new\\table"` Python reads `\\n` as a new line and `\\t` as a tab, so the '
          'path is broken in two places:\n\n' + code(path, 'python') + code(out, 'text') +
          '\nTwo cures in the syllabus: double every backslash, `"C:\\\\new\\\\table"`, or write forward slashes, '
          '`"C:/new/table"`, which Python accepts on Windows too.\n\n')
    ok(run('print("C:\\\\new\\\\table")\n') == 'C:\\new\\table\n')
    raw = 'print(r"C:\\new\\table")\n'
    ok(run(raw) == 'C:\\new\\table\n')
    t += further_box('**Raw strings.** An `r` before the opening quote makes a **raw string**: its backslashes are kept as '
                     'they are, and no escape sequence is made.\n\n' + code(raw, 'python') + code(run(raw), 'text') +
                     '\nMore on the [Further study page](beyond-more-about-strings.md).')
    write('more-12-4-escape-sequences.md', t)


# ================================================================ O7: 12.5
def page_125():
    t = head('Online for 12.5: operations on strings', 'section 12.5',
             '`+` and `*` with every kind of operand, `in` and `not in`, ten more comparisons, the codes behind them, and '
             'dictionary order with `lower()`.')
    exprs = ['"ab" + "cd"', '"ab" + ""', '"ab" * 3', '3 * "ab"', '"ab" * 0', '"ab" * -1', '"5" + "5"', '5 + 5',
             '"ab" * "2"', '"ab" * 2.0', '"ab" - "b"', '"ab" / 2', '"Rs " + 499', '"Rs " + str(499)']
    tb, rs = table('', exprs)
    ok(rs[8] == ('error', "TypeError: can't multiply sequence by non-int of type 'str'"))
    ok(rs[10] == ('error', "TypeError: unsupported operand type(s) for -: 'str' and 'str'"))
    t += ('## `+` and `*` with every pair\n\nOnly two arithmetic signs work on strings: `+` joins two strings, and `*` '
          'repeats a string a whole number of times (the number may come first or second). Every other sign, and `*` '
          'with two strings or with a float, stops the program with a `TypeError`. A zero or negative count gives the '
          'empty string.\n\n' + tb +
          '**Reading the messages.** *non-int* means "a number that is not a whole number" (or not a number at all); '
          '*operand* is a value on either side of the sign.\n\n')
    exprs = ['"BLU" in code', '"blu" in code', '"" in code', '"TSH-" not in code', '"5" in "12345"', '5 in "12345"',
             'str(5) in "12345"']
    tb, rs = table('code = "TSH-BLU-M-0499"', exprs)
    ok(rs[5] == ('error', "TypeError: 'in <string>' requires string as left operand, not int"))
    t += ('## `in` and `not in`\n\n`in` asks whether one string appears inside another, and gives `True` or `False`. '
          'Both sides must be strings: a number on the left stops the program.\n\n' + tb +
          'The empty string is inside every string. To look for a number, make it a string first: `str(5) in "12345"`.\n\n')
    pairs = ['"apple" < "banana"', '"Apple" < "apple"', '"Zebra" < "apple"', '"10" < "9"', '"abc" < "abcd"',
             '"shirt" > "shirts"', '"abc" == "ABC"', '"abc".lower() == "ABC".lower()', '" a" < "a"', '"a" < "B"']
    tb, rs = table('', pairs)
    t += ('## Ten more comparisons\n\nStrings are compared character by character, from the left, by their codes; the '
          'first pair that differs decides. If one string runs out first, the shorter one is smaller.\n\n' + tb)
    groups = [('"0"', '"9"'), ('"A"', '"Z"'), ('"a"', '"z"')]
    rs = evals('', [f'ord({a})' for a, _ in groups] + [f'ord({b})' for _, b in groups] + ['ord(" ")'])
    ok([r[1] for r in rs] == ['48', '65', '97', '57', '90', '122', '32'])
    t += ('## The codes behind the comparisons\n\n| Characters | Codes |\n|---|---|\n| The space | 32 |\n'
          f'| `"0"` to `"9"` | {rs[0][1]} to {rs[3][1]} |\n| `"A"` to `"Z"` | {rs[1][1]} to {rs[4][1]} |\n'
          f'| `"a"` to `"z"` | {rs[2][1]} to {rs[5][1]} |\n\n'
          'So a space comes before every digit, every digit before every capital, and every capital before every small '
          'letter.\n\n')
    tb, rs = table('', ['"aman" < "Riya"', '"aman".lower() < "Riya".lower()'])
    ok([r[1] for r in rs] == ['False', 'True'])
    t += ('## Dictionary order with `lower()`\n\nIn a dictionary "aman" comes before "Riya", but Python says the opposite, '
          'because the small `a` (97) has a larger code than the capital `R` (82). Compare the small-letter forms '
          'instead:\n\n' + tb)
    write('more-12-5-operations.md', t)


# ================================================================ O8: 12.6
def page_126():
    t = head('Online for 12.6: slicing', 'section 12.6',
             'Slices on three more strings, why `s[:n] + s[n:]` is always `s`, negative steps worked out, and more '
             'changed copies.')
    t += ('Try any slice yourself on the [Slice explorer](see-it-slice-explorer.md): choose a string, a start, a stop and a '
          'step, and see which characters are taken.\n\n')
    for s, ex in (('ORDER2026', ['s[0:5]', 's[5:]', 's[-4:]', 's[:-4]', 's[2:7]', 's[::2]', 's[1::2]', 's[::-1]']),
                  ('computer', ['s[1:4]', 's[:3]', 's[3:]', 's[-3:]', 's[1:6:2]', 's[::3]', 's[10:]', 's[-20:3]']),
                  ('Riya Sharma', ['s[:4]', 's[5:]', 's[4]', 's[4:5]', 's[-6:-1]', 's[::-1]', 's[0] + s[5]', 's[:4] + "!"'])):
        tb, _ = table(f's = {s!r}', ex, (f'For `s = {s!r}`', 'Python gives'))
        t += tb
    ok('Riya Sharma'[4:5] == ' ')
    t += ('Look at `s[4]` and `s[4:5]` for `"Riya Sharma"`: both give the space, but `s[4]` is a position (an error if '
          'it does not exist) and `s[4:5]` is a slice (the empty string if it does not exist).\n\n')
    s = 'PYTHON'
    ns = [-20, -3, 0, 2, 6, 50]
    rs = evals(f's = {s!r}', [f's[:{n}] + s[{n}:] == s' for n in ns] + [f'all(s[:n] + s[n:] == s for n in range(-50, 51))'])
    ok(all(r == ('value', 'True') for r in rs))
    t += ('## `s[:n] + s[n:]` is `s`, for every `n`\n\nCut a string at any place `n`: the part before the cut and the part '
          'after it, joined, give the whole string back. This holds for **every** whole number `n`, even a negative one or '
          'one past the end, because a slice never gives an error: a cut outside the string is moved to its nearer end.\n\n'
          '| `n` | `s[:n]` | `s[n:]` | Joined equals `s`? |\n|---|---|---|---|\n')
    parts = evals(f's = {s!r}', [x for n in ns for x in (f's[:{n}]', f's[{n}:]')])
    for i, n in enumerate(ns):
        t += f'| {n} | {shown(parts[2 * i])} | {shown(parts[2 * i + 1])} | `True` |\n'
    t += f'\n(`s = "PYTHON"`; checked by Python for every `n` from −50 to 50.)\n\n'
    ex = ['s[::-1]', 's[5:1:-1]', 's[-1:-4:-1]', 's[4::-1]', 's[:2:-1]', 's[1:5:-1]', 's[::-2]']
    tb, rs = table(f's = {s!r}', ex)
    ok(rs[5] == ('value', "''"))
    t += ('## Negative steps\n\nWith a negative step the slice walks **to the left**: it starts at `start`, takes a '
          'character, moves `step` places left, and stops **before** reaching `stop`. So `start` must be to the right of '
          '`stop`, or the slice is empty. A missing start means "from the last character", a missing stop "up to and '
          'including the first".\n\n' + tb +
          '`s[5:1:-1]` takes positions 5, 4, 3, 2 (`NOHT`) and stops before 1. `s[1:5:-1]` is empty: walking left from 1, '
          'position 5 is never reached.\n\n')
    ex = ['code[:4] + "RED" + code[7:]', 'code[:8] + "L" + code[9:]', 'code[:-4] + "0599"', '"P" + code[1:]']
    tb, rs = table('code = "TSH-BLU-M-0499"', ex)
    t += ('## Changed copies\n\nA slice and `+` make a copy with a part replaced; the old string stays as it was (section '
          '12.3).\n\n' + tb)
    write('more-12-6-slicing.md', t)


# ================================================================ O10: 12.7
def page_127():
    t = head('Online for 12.7: traversing a string', 'section 12.7',
             'The flowchart of every program of the section, NCERT\'s way of printing a string backwards, and the counter '
             'mistake run.')
    t += flows(['each', 'pos-for', 'pos-while', 'count-digits', 'first-digit'], '')
    t += ('## The counter mistake, run\n\nSection 12.7 warns: the counter must get its first value **before** the loop. '
          'Here the mistake is made on purpose. The line `digits = 0` is inside the loop, so it runs on every iteration '
          'and wipes out the count. At the end the count is 1 if the **last** character is a digit, otherwise 0, '
          'whatever the code holds.\n\n')
    t += render(F.items()['counter-wrong'], 'Section 12.7, Common mistake', PROBLEMS['counter-wrong'],
                'Box 5 (`digits = 0`) is inside the loop: the orange path passes it on every iteration.', level='###')
    ok(F.run_py(F.MORE['counter-wrong'], ['TSH-BLU-M-0499'])[0] == 'Digits: 1\n')
    ok(F.run_py(F.MORE['counter-wrong'], ['0499-TSH'])[0] == 'Digits: 0\n')
    t += ("## NCERT's way: backwards by negative positions\n\nNCERT prints a string backwards with a loop over the "
          'positions −1, −2, …, `-len(s)`: `range(-1, -len(s) - 1, -1)` starts at −1, steps by −1, and stops **before** '
          '`-len(s) - 1`. Nothing new is built: each character is printed as it is reached, with `end=""` so that they '
          'stay on one line (`end` is taught in Chapter 10). The last `print()` ends the line.\n\n')
    t += render(F.items()['ncert-reverse'], "NCERT Program 8-3, in this book's words", PROBLEMS['ncert-reverse'],
                F.items()['ncert-reverse'].hint, level='###')
    write('more-12-7-traversing.md', t)


# ================================================================ O11: 12.8
NOARG = ['len', 'capitalize', 'title', 'lower', 'upper', 'islower', 'isupper', 'isalnum', 'isalpha', 'isdigit', 'isspace',
         'strip', 'lstrip', 'rstrip']


def page_128():
    t = head('Online for 12.8: string methods', 'section 12.8',
             'The nineteen methods of the syllabus on more strings, `start` and `end` together, `rfind()`, and two traps.')
    t += ('Choose any string and any method on the [Method lab](see-it-method-lab.md) and see what Python gives.\n\n')
    strs = ['"riya sharma"', '"SAVE10"', '"  Hi 5  "', '"2026"', '""']
    t += ('## The fourteen methods that need nothing in the brackets\n\n`len()` is a function, written in front; the others '
          'are methods, written after a dot. Each cell was made by Python.\n\n| Method | ' + ' | '.join(c(s) for s in strs)
          + ' |\n|---|' + '---|' * len(strs) + '\n')
    for m in NOARG:
        exprs = [f'len({s})' if m == 'len' else f'{s}.{m}()' for s in strs]
        rs = evals('', exprs)
        t += f'| `{m}()` | ' + ' | '.join(shown(r) for r in rs) + ' |\n'
    t += ('\nThe last column: every test (`is…()`) gives `False` for the empty string. `"2026".islower()` is `False` too: '
          'a string with no letters has no small letters.\n\n')
    exprs = ['s.count("an")', 's.find("an")', 's.index("an")', 's.startswith("ban")', 's.endswith("na")',
             's.replace("an", "AN")', 's.count("x")', 's.find("x")', 's.index("x")', 's.startswith("")']
    tb, rs = table('s = "banana"', exprs, ('For `s = "banana"`', 'Python gives'))
    t += '## The five methods that need something in the brackets\n\n' + tb
    s = 'Hello World! Hello Hello'
    exprs = ['s.count("Hello")', 's.count("Hello", 12, 25)', 's.count("Hello", 12, 20)', 's.find("Hello", 1)',
             's.find("Hello", 1, 10)', 's[12:20]']
    tb, rs = table(f's = {s!r}', exprs)
    ok(all(s.count('Hello', a, b) == s[a:b].count('Hello') for a in range(-30, 30) for b in range(-30, 30)))
    t += ('## `start` and `end` together\n\n`count()`, `find()` and `index()` may take a `start` and an `end` after the '
          'part to look for. They then look only at `s[start:end]`: from `start` up to, **but not including**, `end`, as '
          'in a slice. The position that `find()` gives is still counted from the start of the whole string.\n\n'
          f'For `s = "{s}"`:\n\n' + tb +
          '`s.count("Hello", 12, 20)` is 1: `s[12:20]` holds only one whole `"Hello"`; the second one is cut by the end.\n\n')
    s2 = 'this is it, is it?'
    exprs = ['s.find("is")', 's.rfind("is")', 's.find("is", 3)', 's.rfind("is", 0, 6)', 's.find("is", 10, 0)',
             's.rfind("x")']
    tb, rs = table(f's = {s2!r}', exprs)
    ok(rs[4] == ('value', '-1'))
    t += ('## `rfind()`: the last match\n\n`rfind()` is `find()` from the right: it gives the position of the **last** '
          'match, and −1 when there is none. It takes `start` and `end` the same way. (Not in the syllabus, but one '
          'recent paper gave six lines of `find()` and `rfind()` with `start` and `end`.)\n\n'
          f'For `s = "{s2}"`:\n\n' + tb +
          '`s.find("is", 10, 0)` is −1: a search that starts after its end finds nothing.\n\n')
    tb1, r1 = table('', ['"Hello".lstrip("He")', '"Hello".lstrip("eH")', '"Hello".lstrip("Hel")', '"**SALE!**".strip("*!")'])
    ok(r1[0] == r1[1] == ('value', "'llo'") and r1[2] == ('value', "'o'"))
    tb2, r2 = table('', ['"banana".replace("a", "o")', '"banana".replace("a", "o", 2)', '"banana".replace("a", "o", 0)'])
    ok(r2[1] == ('value', "'bonona'"))
    t += sometimes_box(
        '**`strip()` takes a set of characters, not a word.** The characters inside the brackets are a **set**: '
        '`strip()` removes any of them, in any order, from the ends, and stops at the first character that is not in the '
        'set. So `"He"` and `"eH"` do the same, and `"Hel"` removes both `l`s too:\n\n' + tb1 +
        '**`replace()` with a count.** A third value says how many of the matches, from the left, are replaced:\n\n' + tb2)
    write('more-12-8-methods.md', t)


# ================================================================ O13: 12.9
def page_129():
    items = F.items()
    t = head('Online for 12.9: programs with strings', 'section 12.9',
             'The flowcharts of the eight programs of the section, nine more programs, and NCERT\'s five programming '
             'problems answered.')
    t += ('| Program | Where |\n|---|---|\n' + ''.join(
        f'| [{items[k].title}](#{k}) | {w} |\n' for k, w in
        [('transform', 'book'), ('stats', 'book'), ('vowels', 'book'), ('words', 'book'), ('reverse', 'book'),
         ('palindrome1', 'book'), ('palindrome2', 'book'), ('order', 'book'), ('digit-sum', 'online'),
         ('positions-of', 'online'), ('double', 'online'), ('alternate', 'online'), ('has-zero', 'online'),
         ('capitalise', 'online'), ('pin', 'online'), ('find-count', 'online'), ('ncert-1', 'NCERT problem 1'),
         ('ncert-3', 'NCERT problem 3'), ('ncert-5', 'NCERT problem 5')]) + '\n')
    t += flows(['transform', 'stats', 'vowels', 'words', 'reverse', 'palindrome1', 'palindrome2', 'order'],
               'The first input of each is the one printed in the book. ')
    t += ('## Nine more programs\n\nEight are here; the ninth, the longest run of consonants, is on the '
          '[Challenge page](challenge-strings.md). Each uses only what Chapters 6 to 12 teach.\n\n')
    for k in ['digit-sum', 'positions-of', 'double', 'alternate', 'has-zero', 'capitalise', 'pin', 'find-count']:
        t += render(items[k], 'Online', PROBLEMS[k], NOTES.get(k, ''), level='###')
    ok(run('print("riya\'s cap".title())\n') == "Riya'S Cap\n")
    ok(F.run_py(F.MORE['capitalise'], ["riya's cap"])[0] == "Riya's Cap\n")
    ok(val('"banana".count("ana")') == '1' and F.run_py(F.MORE['find-count'], ['banana', 'ana'])[0] == 'ana appears 1 times\n')
    t += ("## NCERT's five programming problems\n\nNCERT asks for problems 2 to 5 to be written as **functions** of your "
          'own (`def`), which the CBSE syllabus leaves to Class XII. Here each is answered as a program that reads its '
          'input; the working is the same.\n\n'
          '- **Problem 1** (count the characters of lines of text): below.\n'
          '- **Problem 2** (title case: the first letter of each word a capital): the program '
          '[Capitalise each word with a loop](#capitalise) above; `s.title()` does it in one step.\n'
          '- **Problem 3** (delete every copy of a character): below.\n'
          '- **Problem 4** (the sum of the digits in a string): the program [The sum of the digits in a string](#digit-sum) '
          'above.\n- **Problem 5** (a hyphen for every space): below; `s.replace(" ", "-")` does it in one step.\n\n')
    for k in ['ncert-1', 'ncert-3', 'ncert-5']:
        t += render(items[k], items[k].where.capitalize(), PROBLEMS[k], NOTES.get(k, ''), level='###')
    ok(run('print("two blue shirts".replace(" ", "-"))\n') == 'two-blue-shirts\n')
    write('more-12-9-programs.md', t)


NOTES = {
    'digit-sum': '`int(ch)` turns the digit character into its number before it is added; the letters and spaces take '
                 'the No arrow.',
    'positions-of': '`found` remembers whether the character was met at least once; the last decision uses it after the '
                    'loop.',
    'double': '`ch * 2` repeats one character. With the empty string the loop body never runs and an empty line is printed.',
    'alternate': '`i % 2 == 1` is True at the odd positions 1, 3, 5 …',
    'has-zero': '`str(n)` turns the number into a string, so that `in` can look for the character `"0"`. (`0 in n` would be '
                'an error: `in` needs strings.)',
    'capitalise': '`prev` holds the character before `ch`; it starts as a space, so the first letter counts as the start of '
                  "a word. Unlike `title()`, this loop makes capitals only after spaces: `\"riya's cap\".title()` gives "
                  "`\"Riya'S Cap\"`, the loop gives `\"Riya's Cap\"`.",
    'pin': 'The slice `s[i:i + 6]` is six characters long; the loop stops at the first slice of six digits '
           '(`break`). It goes only up to `len(s) - 6`, so the slice never runs past the end.',
    'find-count': 'Each search starts **after** the last match (`pos + len(sub)`), so a match is never counted twice. For '
                  '`"ana"` in `"banana"` this gives 1, as `count()` does: the second `"ana"` shares a letter with the first.',
    'ncert-1': 'The program asks again and again (`while True`) and stops when the line typed is empty. Each line adds its '
               'characters, and its spaces plus 1 to the words; the `for` loop inside sorts its characters. A special '
               'symbol is any character that is not a letter, a digit or a space.',
    'ncert-3': 'Every character except `c` is copied into the new string; the old string is not changed.',
    'ncert-5': 'A space is copied as `-`, every other character as it is.',
}


# ================================================================ O15: sometimes asked
def page_sometimes():
    t = head('More string methods: sometimes asked', 'sections 12.8 and 12.9',
             '`swapcase()`, `istitle()`, `rfind()` and `rindex()`, a price with two decimal places, and NCERT\'s two '
             'exercises answered.')
    tb, _ = table('', ['"Riya Sharma".swapcase()', '"SAVE10 now".swapcase()', '"Riya Sharma".istitle()',
                       '"Riya sharma".istitle()', '"TSH Blue".istitle()', '"2026".istitle()'])
    t += ('## `swapcase()` and `istitle()`\n\n`swapcase()` gives a new string in which every capital is small and every '
          'small letter a capital. `istitle()` gives `True` when every word starts with a capital and has only small '
          'letters after it, as `title()` would write it.\n\n' + tb)
    tb, rs = table('s = "banana"', ['s.find("a")', 's.rfind("a")', 's.index("a")', 's.rindex("a")', 's.rfind("x")',
                                    's.rindex("x")'])
    ok(rs[5] == ('error', 'ValueError: substring not found'))
    t += ('## `rfind()` and `rindex()`\n\nThey search from the **right** and give the position of the last match. Like '
          '`find()` and `index()`, they differ only when there is no match: `rfind()` gives −1, `rindex()` stops the '
          'program with a `ValueError`.\n\n' + tb)
    tb, rs = table('price = 499', ['str(price)', 'format(price, ".2f")', 'f"{price:.2f}"', 'format(22999, ".2f")',
                                   'format(499.5, ".2f")', 'format(2.345, ".2f")', 'str(round(499.0, 2))',
                                   '"Rs " + format(price, ".2f")'])
    ok(rs[1] == ('value', "'499.00'") and rs[6] == ('value', "'499.0'"))
    t += ('## A price with two decimal places\n\nA bill shows `499.00`, not `499`. `format(value, ".2f")` gives a '
          '**string** with exactly two digits after the point: `.2` means two places, `f` means a fixed-point (decimal) '
          'number. An **f-string**, a string with `f` before its quote, does the same inside the braces `{}`: '
          '`f"{price:.2f}"`. Both are shown in papers; neither is in the syllabus.\n\n' + tb +
          '`round(499.0, 2)` does not help: it gives the number `499.0`, and a number shows no zeros it does not need. '
          'Only `format()` or an f-string gives the string `"499.00"`.\n\n')
    my = 'Computer Science'
    parts = ['mySubject[0:len(mySubject)]', 'mySubject[-7:-1]', 'mySubject[::2]', 'mySubject[len(mySubject)-1]',
             '2*mySubject', 'mySubject[::-2]', 'mySubject[:3] + mySubject[3:]', 'mySubject.swapcase()',
             "mySubject.startswith('Comp')", 'mySubject.isalpha()']
    rs = evals(f'mySubject = {my!r}', parts)
    t += (f"## NCERT's exercise 1\n\n`mySubject = \"{my}\"`. What does each line print?\n\n| Part | `print(…)` of | Prints |\n"
          '|---|---|---|\n')
    roman = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x']
    outs = run(f'mySubject = {my!r}\n' + ''.join(f'print({p})\n' for p in parts)).split('\n')
    for i, p in enumerate(parts):
        t += f'| ({roman[i]}) | {c(p)} | {c(outs[i])} |\n'
    t += ('\n(x) is `False` because of the space: `isalpha()` needs every character to be a letter.\n\n')
    ok(outs[9] == 'False')
    addr = 'WZ-1,New Ganga Nagar,New Delhi'
    parts2 = [('i', 'myAddress.lower()'), ('ii', 'myAddress.upper()'), ('iii', "myAddress.count('New')"),
              ('iv', "myAddress.find('New')"), ('v', "myAddress.rfind('New')"), ('vi', "myAddress.split(',')"),
              ('vii', "myAddress.split(' ')"), ('viii', "myAddress.replace('New','Old')"), ('ix', "myAddress.partition(',')"),
              ('x', "myAddress.index('Agra')")]
    t += (f"## NCERT's exercise 2\n\n`myAddress = \"{addr}\"`. NCERT prints its parts in two columns that are easy to "
          'misread; here they are in order. `split()` is taught in Chapter 13 and `partition()` in Chapter 14.\n\n'
          '| Part | `print(…)` of | Prints |\n|---|---|---|\n')
    for r, p in parts2:
        out, err = screen(f'myAddress = {addr!r}\nprint({p})\n')
        t += f'| ({r}) | {c(p)} | ' + (c(out.strip()) if not err else f'error: {c(err)}') + ' |\n'
    ok(screen(f'myAddress = {addr!r}\nprint(myAddress.index("Agra"))\n')[1] == 'ValueError: substring not found')
    t += '\n(x) stops the program: `"Agra"` is not in the address, and `index()` gives a `ValueError` where `find()` would give −1.\n\n'
    write('sometimes-asked-more-methods.md', t)


# ================================================================ O16: further study
def page_beyond():
    t = head('More about strings: further study', 'sections 12.1, 12.4 and 12.8',
             'Not in the syllabus: raw strings, f-strings, `isdecimal()`, lining text up, and why `len("नमस्ते")` is 6.')
    tb, rs = table('', ['r"C:\\new\\table"', 'len(r"\\n")', 'len("\\n")', 'r"\\t" == "\\\\t"'])
    ok([r[1] for r in rs[1:]] == ['2', '1', 'True'])
    t += ('## Raw strings\n\nAn `r` before the quote keeps every backslash as it is: `r"\\n"` is two characters, a backslash '
          'and `n`, not a new line. Raw strings are used for Windows paths and for the search patterns of Class XII and '
          'beyond.\n\n' + tb)
    tb, rs = table('name = "Riya"\nqty = 2\nprice = 499', ['f"{name} ordered {qty} shirts"', 'f"Total: {qty * price}"',
                                                           'f"{price:.2f}"', 'f"{name:>8}|"', 'f"{name:<8}|"'])
    t += ('## f-strings\n\nA string with `f` before its quote may hold expressions in braces `{}`; Python works each out and '
          'puts its value, as a string, in its place. After a colon, a **format** says how: `.2f` two decimal places, '
          '`>8` right-aligned in 8 places, `<8` left-aligned.\n\n' + tb)
    tb, rs = table('', ['"2026".isdigit()', '"2026".isdecimal()', '"²".isdigit()', '"²".isdecimal()', '"٣".isdecimal()',
                        'int("٣")'])
    ok(rs[2][1] == 'True' and rs[3][1] == 'False' and rs[5][1] == '3')
    t += ('## `isdecimal()`\n\n`isdigit()` is `True` also for characters such as the small raised `²`, which `int()` '
          'cannot turn into a number. `isdecimal()` is `True` only for the digits of a number system (0–9 in any script, '
          'such as the Arabic-Indic `٣`, three), the ones `int()` accepts.\n\n' + tb)
    tb, rs = table('s = "499"', ['s.rjust(7)', 's.ljust(7) + "|"', 's.center(9, "*")', 's.zfill(6)', '"-5".zfill(4)'])
    ok(rs[3] == ('value', "'000499'") and rs[4] == ('value', "'-005'"))
    t += ('## Lining text up: `rjust()`, `ljust()`, `center()`, `zfill()`\n\nEach gives a new string of the width asked, '
          'filled with spaces (or the character given); `zfill()` fills with zeros on the left, after a minus sign.\n\n' + tb)
    word = 'नमस्ते'
    ok(len(word) == 6)
    t += ('## Why `len("नमस्ते")` is 6\n\nYou see four letters, नमस्ते, but Python counts **code points**, the characters of '
          'Unicode. Some of what you see as one letter is made of two code points: a consonant and a vowel sign, or a '
          'consonant and the halant ् that joins it to the next.\n\n| Position | Character | `ord()` | Unicode name |\n'
          '|---|---|---|---|\n')
    rs = evals(f's = {word!r}', [f'ord(s[{i}])' for i in range(len(word))])
    for i, (ch, r) in enumerate(zip(word, rs)):
        t += f'| {i} | {ch} | {r[1]} | {unicodedata.name(ch)} |\n'
    t += f'\n`len("नमस्ते")` is {val(repr(word) + ".__len__()")}. (Chapter 4, Further study: joining characters.)\n\n'
    write('beyond-more-about-strings.md', t)


# ================================================================ O17: challenge
def page_challenge():
    items = F.items()
    t = head('Challenge: strings', 'sections 12.1 and 12.9',
             'Two harder programs: a secret code made with `ord()` and `chr()`, and the longest run of consonants.')
    ok(F.run_py(F.MORE['secret'], ['Meet at 5', '3'])[0] == 'Phhw dw 5\n')
    t += ('## The secret code\n\nTo hide a message, move every letter k places along the alphabet: with k = 3, A becomes D, '
          'B becomes E, and X, Y, Z go round to A, B, C. To read it, move back: k = −3.\n\n'
          '**How the program moves a capital.** `ord(ch) - 65` is the letter\'s place in the alphabet (A is 0, Z is 25). '
          'Add k; `% 26` brings a place past 25 back to the start (and a negative one up from the end); `+ 65` and '
          '`chr()` turn the place back into a letter. Small letters do the same with 97, the code of `"a"`.\n\n')
    t += render(items['secret'], 'Challenge', PROBLEMS['secret'],
                'The first run hides the message; the second, with −3, reads it again.', level='###')
    t += '## The longest run of consonants\n\n'
    t += render(items['consonants'], 'Challenge', PROBLEMS['consonants'],
                '`run` counts the consonants in the current run and goes back to 0 at a vowel or any other character; '
                '`best` keeps the largest `run` seen so far. In "strengths", "str" is a run of 3 and "ngths" of 5.',
                level='###')
    ok(F.run_py(F.MORE['consonants'], ['Strengths'])[0] == 'Longest run of consonants: 5\n')
    write('challenge-strings.md', t)


# ================================================================ O1 index and O24
PAGES = [  # file, title, group, section
    ('revise-chapter-map.md', 'The whole chapter map', 'syllabus', 'the whole chapter'),
    ('more-12-1-strings.md', 'Online for 12.1: four ways to write a string, strings over lines, `str` as a name', 'syllabus', '12.1'),
    ('more-12-2-indexing.md', 'Online for 12.2: positions both ways, how a string is stored', 'syllabus', '12.2'),
    ('more-12-3-immutable.md', 'Online for 12.3: the name moves, the string stays', 'syllabus', '12.3'),
    ('more-12-4-escape-sequences.md', 'Online for 12.4: every escape sequence run, the Windows path', 'syllabus', '12.4'),
    ('more-12-5-operations.md', 'Online for 12.5: `+`, `*`, `in` and comparisons with every pair', 'syllabus', '12.5'),
    ('more-12-6-slicing.md', 'Online for 12.6: slices on more strings, negative steps', 'syllabus', '12.6'),
    ('see-it-slice-explorer.md', 'Slice explorer', 'syllabus', '12.6'),
    ('more-12-7-traversing.md', 'Online for 12.7: the flowcharts, NCERT\'s reverse, the counter mistake', 'syllabus', '12.7'),
    ('more-12-8-methods.md', 'Online for 12.8: the nineteen methods on more strings, `rfind()`, two traps', 'syllabus', '12.8'),
    ('see-it-method-lab.md', 'Method lab', 'syllabus', '12.8'),
    ('more-12-9-programs.md', 'Online for 12.9: the flowcharts, nine more programs, NCERT\'s problems', 'syllabus', '12.9'),
    ('practice-question-flowcharts.md', 'The flowcharts of the questions', 'syllabus', 'questions'),
    ('questions/index.md', 'About 250 questions with answers, by type', 'syllabus', 'the whole chapter'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'syllabus', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'syllabus', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 12 cheat sheet (printable A4)', 'syllabus', 'the whole chapter'),
    ('practice-colab-notebook.md', 'Strings notebook', 'syllabus', 'the whole chapter'),
    ('flashcards.md', 'Flashcards', 'syllabus', 'the whole chapter'),
    ('glossary.md', 'Glossary', 'syllabus', 'the whole chapter'),
    ('practise-and-revise.md', 'Practise and revise', 'syllabus', 'end of the chapter'),
    ('sometimes-asked-more-methods.md', '`swapcase()`, `istitle()`, `rfind()`, two decimal places, NCERT\'s exercises', 'sometimes', '12.8, 12.9'),
    ('beyond-more-about-strings.md', 'Raw strings, f-strings, `isdecimal()`, lining text up, "नमस्ते"', 'further', '12.1, 12.4, 12.8'),
    ('challenge-strings.md', 'Challenge: the secret code, the longest run of consonants', 'further', '12.9'),
    ('compare-strings-in-java-and-c.md', 'Strings in Python, Java and C', 'further', '12.2, 12.3'),
]
GROUPS = [('syllabus', 'For the exam', 'In syllabus'), ('sometimes', 'Sometimes asked', 'Sometimes asked'),
          ('further', 'Further study (not in syllabus)', 'Not in syllabus')]
NCERT = [('8.1 Introduction', '12.1'), ('8.2 Strings: accessing characters', '12.2'), ('8.2.2 String is immutable', '12.3'),
         ('8.3 String operations: concatenation, repetition', '12.5'), ('8.3.3 Membership', '12.5'),
         ('8.3.4 Slicing', '12.6'), ('8.4 Traversing a string', '12.7'), ('8.5 String methods and built-in functions', '12.8'),
         ('8.6 Handling strings (Programs 8-1 to 8-5)', '12.9 (and the online 12.7 and 12.9 pages)'),
         ('Escape sequences (not in NCERT\'s chapter)', '12.4'), ('Comparing strings (not in NCERT\'s chapter)', '12.5')]


def index():
    t = ('# Chapter 12: Strings\n\nThe online pages of Chapter 12 of *Computer Science with Python, CBSE Class XI*, in three '
         'groups. The tag says whether a page is for the exam.\n\n'
         '![The order form of a shopping app on a phone: each box labelled with the string methods that tidy or check '
         'it](../../assets/images/ch12/c12-col-order-form.png){ width="680" }\n\n'
         '*The order form of section 12.9 on a phone. Each box is labelled with the methods that tidy it (`strip()`, '
         '`title()`, `replace()`, `upper()`) or check it (`isdigit()`, `len()`, `startswith()`), and with the slices that '
         'read the product code.*\n\n')
    for g, title, tag in GROUPS:
        rows = [(f, ti, s) for f, ti, gg, s in PAGES if gg == g]
        t += f'## <span class="syl-head syl-head--{g}"></span>{title}\n\n'
        t += '| Online page | Tag | In the book |\n|---|---|---|\n'
        for f, ti, s in rows:
            t += f'| [{ti}]({f}) | <span class="syl-tag syl-tag--{g}">{tag}</span> | {s} |\n'
        t += '\n'
    t += ("## For teachers: this chapter in NCERT's order\n\nNCERT teaches strings in its chapter 8. This book follows the "
          'same order, adds escape sequences and comparisons (both asked in school papers), and writes NCERT\'s '
          'function programs without `def` (user-defined functions are in the Class XII syllabus).\n\n'
          '| NCERT Class XI | This book |\n|---|---|\n' + ''.join(f'| {a} | {b} |\n' for a, b in NCERT))
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md')
    p = head('Practise and revise: Chapter 12', 'the end of the chapter',
             'Questions, flowcharts, homework, revision sheets and flashcards for the whole chapter.')
    p += links([('questions/index.md', 'About 250 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, case studies, predict the output, find the error, write the program'),
                ('see-it-slice-explorer.md', 'Slice explorer', 'Choose a string, a start, a stop and a step: see the characters taken'),
                ('see-it-method-lab.md', 'Method lab', 'Choose a string and a method: see what Python gives, and why'),
                ('practice-question-flowcharts.md', 'The flowcharts of the questions', 'Every printed question with a program: flowchart, program matched to the boxes, answer'),
                ('more-12-9-programs.md', 'Nine more programs', 'With their flowcharts, and NCERT\'s five problems'),
                ('homework-sheets.md', 'Homework sheets', 'Three sheets without answers; the key on its own page'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page'),
                ('practice-colab-notebook.md', 'Strings notebook', 'Slices, methods, loops; fix-it cells with self-checks'),
                ('flashcards.md', 'Flashcards', 'Cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    (D / 'practise-and-revise.md').write_text(p, encoding='utf-8')
    print('wrote practise-and-revise.md')


if __name__ == '__main__':
    page_121()
    page_122()
    page_123()
    page_124()
    page_125()
    page_126()
    page_127()
    page_128()
    page_129()
    page_sometimes()
    page_beyond()
    page_challenge()
    index()
    print(f'{checks[0]} checks (Python {PYV})')
