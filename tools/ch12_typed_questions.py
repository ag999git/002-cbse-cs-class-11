"""Chapter 12 questions by type, online (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O19; benchmark BM4, BM8,
BM11, BM14, BM16). About 250 questions on 10 pages in book/unit-2/012-ch12-strings/questions/.
Every value, every output and every error message is made here by running Python (a fresh interpreter, ch12_common):
an option, a blank or a true/false answer that names a value is checked against what Python gives. None repeats a
printed question of Chapter 12 v3 (rule 6.37): the strings are new ones (the store's other products, Indian cities,
festivals), not the book's. 20 Dec 2026 (online plan ch12-online-plan-v6-1.md, O-F): the questions that book v6
now prints were replaced by new ones of the same type (tools/ch12_repeats.py finds them).
Run from the repository root:  py -3.12 tools/ch12_typed_questions.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch12_common import D, PYV, checks, evals, last_line, ok, run_file, traceback_of  # noqa: E402

Q = D / 'questions'
Q.mkdir(parents=True, exist_ok=True)
TOTAL = [0]


def page(name, title, intro, body, n):
    head = (f'# Chapter 12: Strings: {title} ({n})\n\n*Chapter 12 · Questions (online). {intro} The difficulty '
            f'(E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and '
            f'error message on this page was made by running Python {PYV}.*\n\n')
    (Q / name).write_text(head + body, encoding='utf-8')
    TOTAL[0] += n
    print('wrote', name, n)
    return n


def tag(d, s):
    return f' *({d} · {s})*'


def value(expr, setup=''):
    """('value', repr) or ('error', 'Name: message')."""
    return evals(setup, [expr])[0]


def show(r):
    return f'`{r[1]}`' if r[0] == 'value' else f'`{r[1].split(":")[0]}`'


def screen(src, typed=()):
    """The screen (prompts and typed values) and the error's last line, as one text block."""
    src = src if src.endswith('\n') else src + '\n'
    out, err = run_file(src, typed)
    msg = last_line(err)
    return (out + (msg + '\n' if msg else '')).rstrip('\n') or '(nothing is printed)', msg


def fence(src, lang='python'):
    return f'```{lang}\n{src.rstrip()}\n```\n'


# ------------------------------------------------------------------ 1. multiple choice
# (question words, expression or None, setup, options, the right option if not decided by Python, why, d, section)
MCQ = [
    ('`len("New Delhi")` is:', 'len("New Delhi")', '', ['8', '9', '10', '`Error`'], None,
     'Eight letters and one space: a space is a character.', 'E', '12.1'),
    ('Which of these is the empty string?', None, '', ['`" "`', '`""`', '`"0"`', '`None`'], 1,
     '`""` has no characters; `" "` has one, a space; `"0"` has one, a digit; `None` is not a string.', 'E', '12.1'),
    ('`"500" + "50"` gives:', '"500" + "50"', '', ["`'550'`", "`'50050'`", '`550`', '`TypeError`'], None,
     '`+` joins two strings; it does not add the numbers they show.', 'E', '12.5'),
    ('For `city = "KOLKATA"`, `city[3]` is:', 'city[3]', 'city = "KOLKATA"', ["`'L'`", "`'K'`", "`'A'`", "`'O'`"], None,
     'Positions start at 0: K 0, O 1, L 2, K 3.', 'E', '12.2'),
    ('For `city = "KOLKATA"`, `city[-3]` is:', 'city[-3]', 'city = "KOLKATA"', ["`'K'`", "`'A'`", "`'T'`", "`'L'`"], None,
     '−1 is the last A, −2 is T, −3 is the A before it (position 7 − 3 = 4).', 'E', '12.2'),
    ('For `city = "KOLKATA"`, which gives an error?', None, 'city = "KOLKATA"',
     ['`city[6]`', '`city[-7]`', '`city[7]`', '`city[0:7]`'], 2,
     'Seven characters have the positions 0 to 6 and −7 to −1; there is no position 7. A slice never gives an error.',
     'M', '12.2'),
    ('`fest = "Diwali"`. What happens at `fest[0] = "d"`?', 'exec("fest[0] = \'d\'")', 'fest = "Diwali"',
     ['`fest` becomes `"diwali"`', '`TypeError`', '`IndexError`', '`ValueError`'], 1,
     'A string is immutable: no character of it can be given a new value.', 'E', '12.3'),
    ('Which of these types is immutable, like a string?', None, '',
     ['list', 'dictionary', 'tuple', 'none of these'], 2,
     'A tuple cannot be changed either (Chapter 14); lists and dictionaries can.', 'M', '12.3'),
    ('`len("Rs\\t500\\n")` is:', 'len("Rs\\t500\\n")', '', ['7', '9', '6', '8'], None,
     '`\\t` and `\\n` are one character each: R, s, tab, 5, 0, 0, new line.', 'M', '12.4'),
    ('Which prints a single backslash?', None, '',
     ['`print("\\")`', '`print("\\\\")`', '`print("/")`', "`print('\\'')`"], 1,
     '`\\\\` is the escape sequence for one backslash; `"\\"` does not even end the string.', 'M', '12.4'),
    ('`"-" * 3 + ">"` gives:', '"-" * 3 + ">"', '', ["`'--->'`", "`'->->->'`", "`'-3>'`", '`TypeError`'], None,
     '`*` is done before `+`: `"---"`, then `">"` is joined.', 'E', '12.5'),
    ('`"Hi" * 2.0` gives:', '"Hi" * 2.0', '', ["`'HiHi'`", '`TypeError`', "`'Hi2.0'`", '`ValueError`'], None,
     'A string can be repeated only a whole number of times.', 'M', '12.5'),
    ('`"pune" in "PUNE CITY"` gives:', '"pune" in "PUNE CITY"', '', ['`True`', '`False`', '`1`', '`TypeError`'], None,
     'Capitals and small letters are different characters.', 'E', '12.5'),
    ('`5 in "2025"` gives:', '5 in "2025"', '', ['`True`', '`False`', '`TypeError`', '`ValueError`'], None,
     'The left side of `in` with a string must be a string: `"5" in "2025"` is True.', 'H', '12.5'),
    ('Which is `True`?', None, '', ['`"Apple" > "apple"`', '`"b" < "B"`', '`"Mango" < "mango"`', '`"9" < "10"`'], 2,
     '`"M"` (77) is smaller than `"m"` (109): every capital comes before every small letter.', 'M', '12.5'),
    ('`chr(ord("C") + 2)` gives:', 'chr(ord("C") + 2)', '', ["`'E'`", "`'C2'`", "`'D'`", '`69`'], None,
     '`ord("C")` is 67; 67 + 2 = 69; `chr(69)` is `"E"`.', 'M', '12.5'),
    ('`ord("z") - ord("a")` is:', 'ord("z") - ord("a")', '', ['26', '25', '`TypeError`', '1'], None,
     '122 − 97 = 25: z is 25 places after a.', 'M', '12.5'),
    ('For `w = "MUMBAI"`, `w[1:4]` is:', 'w[1:4]', 'w = "MUMBAI"', ["`'UMB'`", "`'UMBA'`", "`'MUM'`", "`'MBA'`"], None,
     'Positions 1, 2 and 3; the stop, 4, is left out.', 'E', '12.6'),
    ('For `w = "MUMBAI"`, `w[-2:]` is:', 'w[-2:]', 'w = "MUMBAI"', ["`'AI'`", "`'BA'`", "`'I'`", "`'MUMBA'`"], None,
     'From the second last character to the end.', 'E', '12.6'),
    ('For `w = "MUMBAI"`, `w[::2]` is:', 'w[::2]', 'w = "MUMBAI"', ["`'MMA'`", "`'UBI'`", "`'MUM'`", "`'MBI'`"], None,
     'Positions 0, 2 and 4: M, M, A.', 'M', '12.6'),
    ('For `w = "MUMBAI"`, `w[4:1:-1]` is:', 'w[4:1:-1]', 'w = "MUMBAI"', ["`'ABM'`", "`'AB'`", "`'MBA'`", "`''`"], None,
     'From position 4 walking left: 4, 3, 2; it stops before 1.', 'H', '12.6'),
    ('For `w = "MUMBAI"`, `w[2:20]` is:', 'w[2:20]', 'w = "MUMBAI"', ["`'MBAI'`", '`IndexError`', "`''`", "`'MBA'`"], None,
     'A stop beyond the end is no error: the slice ends at the end.', 'M', '12.6'),
    ('For `w = "MUMBAI"`, `w[4:2]` is:', 'w[4:2]', 'w = "MUMBAI"', ["`''`", "`'AB'`", '`IndexError`', "`'BA'`"], None,
     'With step 1, a start after the stop takes nothing.', 'M', '12.6'),
    ('`s[:k] + s[k:]` is always:', None, '', ['`s`', '`s` without position k', '`s` reversed', 'an error for some k'], 0,
     'The two slices meet at the same cut line k, so nothing is lost or taken twice.', 'M', '12.6'),
    ('How many times does the body of `for ch in "Goa 2025":` run?', 'len("Goa 2025")', '', ['7', '8', '4', '3'], None,
     'Once for each character: 3 letters, 1 space and 4 digits.', 'E', '12.7'),
    ('`range(len("ODISHA"))` gives the numbers:', None, '', ['1 to 6', '0 to 6', '0 to 5', '1 to 5'], 2,
     'Six characters have the positions 0 to 5, and `range(6)` gives exactly these.', 'E', '12.7'),
    ('`"chennai express".title()` gives:', '"chennai express".title()', '',
     ["`'Chennai express'`", "`'Chennai Express'`", "`'CHENNAI EXPRESS'`", "`'chennai Express'`"], None,
     '`title()` gives a capital to the first letter of each word.', 'E', '12.8'),
    ('`"KERALA".capitalize()` gives:', '"KERALA".capitalize()', '',
     ["`'KERALA'`", "`'Kerala'`", "`'kERALA'`", "`'kerala'`"], None,
     '`capitalize()` keeps the first letter a capital and makes all the rest small.', 'M', '12.8'),
    ('`"assam".find("s")` gives:', '"assam".find("s")', '', ['1', '2', '1 and 2', '−1'], None,
     'The position of the first match only.', 'E', '12.8'),
    ('`"assam".index("z")` gives:', '"assam".index("z")', '', ['−1', '`ValueError`', '`IndexError`', '0'], None,
     '`index()` stops the program when there is no match; `find()` would give −1.', 'E', '12.8'),
    ('`"ass am".count("a")` gives:', '"ass am".count("a")', '', ['1', '2', '3', '0'], None,
     'Two `a`s; the space does not matter.', 'E', '12.8'),
    ('`"2026".isdigit()` and `"20.26".isdigit()` give:', None, '',
     ['`True`, `True`', '`True`, `False`', '`False`, `True`', '`False`, `False`'], 1,
     'The point is not a digit.', 'E', '12.8'),
    ('Which gives `True`?', None, '', ['`"Goa2025".isalpha()`', '`"Goa 2025".isalnum()`', '`"Goa2025".isalnum()`',
                                       '`"".isalnum()`'], 2,
     'Letters and digits only, and at least one character.', 'M', '12.8'),
    ('`"ABC123".isupper()` gives:', '"ABC123".isupper()', '', ['`True`', '`False`', '`TypeError`', '`None`'], None,
     'It has letters and all of them are capitals; the digits are ignored.', 'M', '12.8'),
    ('`"--Sale--".strip("-")` gives:', '"--Sale--".strip("-")', '',
     ["`'Sale'`", "`'--Sale'`", "`'Sale--'`", "`'--Sale--'`"], None,
     'Given an argument, `strip()` removes those characters from both ends.', 'M', '12.8'),
    ('`"  Jaipur  ".rstrip()` gives:', '"  Jaipur  ".rstrip()', '',
     ["`'Jaipur'`", "`'  Jaipur'`", "`'Jaipur  '`", "`'  Jaipur  '`"], None,
     '`rstrip()` removes white space at the right (the end) only.', 'E', '12.8'),
    ('`"banana".replace("an", "")` gives:', '"banana".replace("an", "")', '',
     ["`'ba'`", "`'bana'`", "`'banan'`", "`'b'`"], None,
     'Both `an`s are removed: b + an + an + a → b + a.', 'M', '12.8'),
    ('After `t = "goa"` and `t.upper()`, `t` is:', 't', 't = "goa"\nt.upper()',
     ["`'GOA'`", "`'goa'`", "`'Goa'`", '`None`'], None,
     'The new string `"GOA"` is not assigned to any name; `t` itself cannot change.', 'M', '12.8'),
    ('A method that gives back `True` or `False` is:', None, '', ['`find()`', '`endswith()`', '`count()`', '`title()`'], 1,
     '`find()` and `count()` give numbers; `title()` gives a string.', 'E', '12.8'),
    ('Which of these is a function, not a method?', None, '', ['`upper()`', '`len()`', '`strip()`', '`find()`'], 1,
     '`len()` takes the string inside its brackets; methods are written after a string with a dot.', 'E', '12.8'),
]


def mcq():
    body, n = '', 0
    for i, (qtext, expr, setup, opts, right, why, d, sec) in enumerate(MCQ, 1):
        if expr is not None:
            r = value(expr, setup)
            want = show(r) if r[0] == 'error' else f'`{r[1]}`'
            plain = [o.replace('−', '-') for o in opts]
            hits = [k for k, o in enumerate(plain) if o == want or (o.strip('`') == r[1] and r[0] == 'value')]
            if r[0] == 'error' and right is None:
                hits = [k for k, o in enumerate(opts) if o == want]
            if right is None:
                ok(len(hits) == 1, (qtext, r, opts))
                right = hits[0]
            elif r[0] == 'error':
                ok(r[1].startswith(opts[right].strip('`')) or 'Error' in r[1], (qtext, r))
            else:
                ok(f'`{r[1]}`' in opts[right] or r[1] in opts[right], (qtext, r, opts[right]))
        letters = 'abcd'
        o = ' '.join(f'({letters[k]}) {x}' for k, x in enumerate(opts))
        body += (f'**Q{i}.** {qtext} {o}{tag(d, sec)}\n\n**Answer.** ({letters[right]}) {opts[right]}. *Why:* {why}\n\n')
        n += 1
    return page('01-mcq.md', 'Multiple-choice questions', 'One mark each. Try each one first.', body, n)


# ------------------------------------------------------------------ 2. fill in the blanks
# (sentence with ______, answer, expression whose value is the answer or None, setup, d, section)
FILL = [
    ('A string is a row of ______ written between quotes.', 'characters', None, '', 'E', '12.1'),
    ('`len("  ")` is ______.', '2', 'len("  ")', '', 'E', '12.1'),
    ('The code of the capital letter A is ______.', '65', 'ord("A")', '', 'E', '12.1'),
    ('The code of the digit 0 is ______.', '48', 'ord("0")', '', 'M', '12.1'),
    ('The position of a character in a string is also called its ______ (or subscript).', 'index', None, '', 'E', '12.2'),
    ('The first character of a string is at position ______.', '0', None, '', 'E', '12.2'),
    ('In a string of length 9, the last character is at position ______ and at position −1.', '8', 'len("ABCDEFGHI") - 1', '', 'E', '12.2'),
    ('For `s = "RAJASTHAN"`, `s[-9]` is ______.', "'R'", 's[-9]', 's = "RAJASTHAN"', 'M', '12.2'),
    ('Asking for a position that does not exist gives an ______.', '`IndexError`', None, '', 'E', '12.2'),
    ('A string cannot be changed after it is made: it is ______.', 'immutable', None, '', 'E', '12.3'),
    ('`del s[0]` for a string `s` gives a ______.', '`TypeError`', 'exec("del s[0]")', 's = "abc"', 'E', '12.3'),
    ('The escape sequence for a tab is ______.', '`\\t`', None, '', 'E', '12.4'),
    ('`len("\\\\")` is ______.', '1', 'len("\\\\")', '', 'M', '12.4'),
    ('Repeating a string with `*` is called ______.', 'repetition', None, '', 'E', '12.5'),
    ('The operators `in` and `not in` test ______.', 'membership', None, '', 'E', '12.5'),
    ('`chr(97)` is ______.', "'a'", 'chr(97)', '', 'E', '12.5'),
    ('`"Mango" < "apple"` is ______ because capitals come first.', 'True', '"Mango" < "apple"', '', 'M', '12.5'),
    ('`s[a:b]` has ______ characters when 0 ≤ a ≤ b ≤ `len(s)`.', 'b − a', None, '', 'M', '12.6'),
    ('For `s = "HYDERABAD"`, `s[:5]` is ______.', "'HYDER'", 's[:5]', 's = "HYDERABAD"', 'E', '12.6'),
    ('For `s = "HYDERABAD"`, `s[5:]` is ______.', "'ABAD'", 's[5:]', 's = "HYDERABAD"', 'E', '12.6'),
    ('For `s = "HYDERABAD"`, `s[::-3]` is ______.', "'DAD'", 's[::-3]', 's = "HYDERABAD"', 'H', '12.6'),
    ('In a slice, the third number is the ______.', 'step', None, '', 'E', '12.6'),
    ('Going through a string one character at a time is called ______ the string.', 'traversing', None, '', 'E', '12.7'),
    ('In `for ch in "abc":`, the body runs ______ times.', '3', 'len("abc")', '', 'E', '12.7'),
    ('`"lucknow".upper()` gives ______.', "'LUCKNOW'", '"lucknow".upper()', '', 'E', '12.8'),
    ('`"lucknow".find("now")` gives ______.', '4', '"lucknow".find("now")', '', 'M', '12.8'),
    ('`"lucknow".startswith("Luck")` gives ______.', 'False', '"lucknow".startswith("Luck")', '', 'M', '12.8'),
    ('`"   ".isspace()` gives ______.', 'True', '"   ".isspace()', '', 'E', '12.8'),
    ('`"A-B-C".replace("-", "")` gives ______.', "'ABC'", '"A-B-C".replace("-", "")', '', 'E', '12.8'),
    ('A function written after a value, with a dot, is called a ______.', 'method', None, '', 'E', '12.8'),
]


def fill_in():
    body, n = '', 0
    for i, (sent, ans, expr, setup, d, sec) in enumerate(FILL, 1):
        if expr is not None:
            r = value(expr, setup)
            if r[0] == 'error':
                ok(ans.strip('`') == r[1].split(':')[0], (sent, r))
            else:
                ok(r[1] == ans, (sent, r, ans))
        a = ans if ans.startswith('`') or not expr else f'`{ans}`'
        body += f'**Q{i}.** {sent}{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('02-fill-in.md', 'Fill in the blanks', 'One mark each.', body, n)


# ------------------------------------------------------------------ 3. true or false
# (statement, True/False, expression that must give the stated truth or None, setup, why, d, section)
TF = [
    ('`"Python"` and `\'Python\'` are the same string.', True, '"Python" == \'Python\'', '', 'The quotes only mark the ends.', 'E', '12.1'),
    ('`len("")` is 1.', False, 'len("") == 1', '', 'The empty string has no characters: its length is 0.', 'E', '12.1'),
    ('The quotes are part of the string.', False, None, '', 'They only show where the string starts and ends: `len("ab")` is 2.', 'E', '12.1'),
    ('For `s = "GOA"`, `s[3]` is `"A"`.', False, 's[3] == "A"' if False else None, '', 'The positions are 0, 1, 2: `s[3]` is an `IndexError`.', 'E', '12.2'),
    ('For any non-empty string `s`, `s[0]` and `s[-len(s)]` are the same character.', True, 'all(s[0] == s[-len(s)] for s in ["a", "Kochi", "RAJASTHAN"])', '', 'Both name the first position: counted backward, the first character is at `-len(s)`.', 'M', '12.2'),
    ('`s[2.0]` gives the character at position 2.', False, None, '', 'A position must be a whole number (`int`): `TypeError`.', 'M', '12.2'),
    ('Every character of a string has a forward and a backward position.', True, None, '', 'They differ by the length.', 'E', '12.2'),
    ('`s = s + "!"` changes the string `s` was tied to.', False, None, '', 'It makes a new string and ties `s` to it; the old string is unchanged.', 'M', '12.3'),
    ('`len("a\\nb")` is 4.', False, 'len("a\\nb") == 4', '', '`\\n` is one character: the length is 3.', 'M', '12.4'),
    ('`print("It\'s")` works without a backslash.', True, None, '', 'The outside quotes are double, so the single quote is a character.', 'E', '12.4'),
    ('`"ab" + "cd" == "abcd"` is `True`.', True, '"ab" + "cd" == "abcd"', '', '`+` joins with nothing between.', 'E', '12.5'),
    ('`"ab" * -1` gives an error.', False, None, '', 'A negative number gives the empty string, not an error.', 'H', '12.5'),
    ('`"ab" - "b"` gives `"a"`.', False, None, '', '`-` does not work on strings: `TypeError`.', 'E', '12.5'),
    ('`"" in "abc"` is `True`.', True, '"" in "abc"', '', 'The empty string is a part of every string.', 'H', '12.5'),
    ('`"apple" < "apples"` is `True`.', True, '"apple" < "apples"', '', 'Everything is equal until `"apple"` runs out, so it is smaller.', 'M', '12.5'),
    ('`"100" > "99"` is `True`.', False, '"100" > "99"', '', 'Compared as strings, `"1"` (49) is smaller than `"9"` (57).', 'M', '12.5'),
    ('A slice can give an `IndexError`.', False, None, '', 'A slice cuts what is there; a stop beyond the end is no error.', 'E', '12.6'),
    ('`s[::-1]` gives `s` reversed.', True, '"abc"[::-1] == "cba"', '', 'Step −1 walks from the right to the left.', 'E', '12.6'),
    ('`s[1:4]` has 4 characters.', False, 'len("abcdef"[1:4]) == 4', '', 'It has 4 − 1 = 3: positions 1, 2 and 3.', 'E', '12.6'),
    ('`s[:]` gives the whole string.', True, '"abc"[:] == "abc"', '', 'No start and no stop: from the beginning to the end.', 'E', '12.6'),
    ('`for ch in s:` gives the positions of `s`.', False, None, '', 'It gives the characters; `range(len(s))` gives the positions.', 'E', '12.7'),
    ('A `while` loop can traverse a string.', True, None, '', 'With a counter from 0 while it is less than `len(s)`.', 'E', '12.7'),
    ('`"ab".upper()` changes the string `"ab"`.', False, None, '', 'It gives a new string, `"AB"`.', 'E', '12.8'),
    ('`find()` and `index()` give the same result when the text is found.', True, '"abc".find("c") == "abc".index("c")', '', 'They differ only when it is not there.', 'E', '12.8'),
    ('`"2026".isdigit()` is `True` and `"20 26".isdigit()` is `False`.', True, '"2026".isdigit() and not "20 26".isdigit()', '', 'The space is not a digit.', 'E', '12.8'),
    ('`"NEW DELHI".capitalize()` gives `"New delhi"`.', True, '"NEW DELHI".capitalize() == "New delhi"', '', '`capitalize()` makes the first character a capital and every other letter small, in every word.', 'E', '12.8'),
    ('`"".isalpha()` is `True`.', False, '"".isalpha()', '', 'Every test is `False` for the empty string.', 'M', '12.8'),
    ('`strip()` removes all the spaces of a string.', False, '" a b ".strip() == "ab"', '', 'Only at the two ends; `" a b ".strip()` is `"a b"`.', 'E', '12.8'),
    ('`"Jaipur".count("j")` is 1.', False, '"Jaipur".count("j") == 1', '', 'Capital `J` is not small `j`: the count is 0.', 'M', '12.8'),
    ('`"Abc".islower()` is `False`.', True, 'not "Abc".islower()', '', '`A` is a capital.', 'E', '12.8'),
]


def true_false():
    body, n = '', 0
    for i, (st, truth, expr, setup, why, d, sec) in enumerate(TF, 1):
        if expr is not None:
            r = value(expr, setup)
            ok(r == ('value', str(truth)), (st, r))     # the expression is the statement: its value is the answer
        body += f'**Q{i}.** {st}{tag(d, sec)}\n\n**Answer.** {"True" if truth else "False"}. *Why:* {why}\n\n'
        n += 1
    return page('03-true-false.md', 'True or false', 'One mark each. Give the reason too.', body, n)


# ------------------------------------------------------------------ 4. assertion and reason
AR_KEY = ('*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the '
          'correct explanation. (c) A is true, R is false. (d) A is false, R is true.*\n\n')
AR = [
    ('`s[-len(s) - 1]` gives an `IndexError` for any string `s`.', 'Counted backward, the first position of a string is `-len(s)`.', 'a', '', 'M', '12.2'),
    ('`"Kochi"[-1]` is `"i"`.', 'Negative positions count from the end, −1 being the last.', 'a', '', 'E', '12.2'),
    ('`"Kochi"[1:3]` is `"och"`.', 'A slice leaves out the character at the stop.', 'd', 'The slice is `"oc"`; R is true.', 'E', '12.6'),
    ('A string\'s methods never change the string.', 'A string is immutable.', 'a', '', 'E', '12.8'),
    ('`"Rs " + 100` gives an error.', '`+` cannot join a string and a number.', 'a', '', 'E', '12.5'),
    ('`"B" < "a"` is `True`.', 'Every capital letter has a smaller code than every small letter.', 'a', '', 'M', '12.5'),
    ('`len("a\\nb\\n")` is 4.', 'An escape sequence is two characters in the program but one in the string.', 'a', '', 'M', '12.4'),
    ('`"save".find("x")` stops the program.', '`find()` gives −1 when the text is not there.', 'd', '`find()` gives −1; it is `index()` that stops.', 'E', '12.8'),
    ('`"abc"[1:100]` is `"bc"`.', 'A slice whose stop is beyond the end ends at the end of the string.', 'a', '', 'M', '12.6'),
    ('`for i in range(len(s)):` never gives an `IndexError` for `s[i]`.', '`range(len(s))` gives 0 to `len(s) - 1`.', 'a', '', 'M', '12.7'),
    ('`"2026".isnumeric()` is in the syllabus.', '`isdigit()` is in the syllabus.', 'd', '`isnumeric()` is not in the syllabus list; `isdigit()` is.', 'M', '12.8'),
    ('Position and index mean the same thing for a string.', 'Both name the place of a character, counted from 0.', 'a', '', 'E', '12.2'),
    ('`"ab" * 3` gives `"ababab"`.', '`*` with a string and a whole number joins that many copies.', 'a', '', 'E', '12.5'),
    ('`"Level"` is a palindrome by `w == w[::-1]`.', 'Capital and small letters are different characters.', 'd', '`"Level"[::-1]` is `"leveL"`: the test says no until the word is made small; R is true and is why.', 'H', '12.9'),
    ('`capitalize()` and `title()` give the same result for a one-word string.', 'Both give a capital to the first letter and make the other letters small.', 'a', '', 'M', '12.8'),
]


def ar_check():
    """The assertions that name a value are checked with Python."""
    t = [('"Kochi"[-1] == "i"', True), ('"Kochi"[1:3] == "och"', False), ('"B" < "a"', True), ('len("a\\nb\\n") == 4', True),
         ('"abc"[1:100] == "bc"', True), ('"ab" * 3 == "ababab"', True), ('"Level" == "Level"[::-1]', False),
         ('"mumbai".capitalize() == "mumbai".title()', True), ('"save".find("x") == -1', True)]
    for e, want in t:
        ok(value(e) == ('value', str(want)), e)


def assertion_reason():
    ar_check()
    body, n = AR_KEY, 0
    for i, (a, r, k, why, d, sec) in enumerate(AR, 1):
        body += (f'**Q{i}.** **A:** {a} **R:** {r}{tag(d, sec)}\n\n**Answer.** ({k}).'
                 + (f' *Why:* {why}' if why else '') + '\n\n')
        n += 1
    return page('04-assertion-reason.md', 'Assertion and reason', 'One mark each.', body, n)


# ------------------------------------------------------------------ 5. short answer
SHORT = [
    ('What is a string? Give two ways to write the same string.', 'A row of characters between quotes. `\'Agra\'` and `"Agra"` are the same string: single or double quotes, as long as both ends match.', 'E', '12.1'),
    ('Is `"2026"` a number? How do you calculate with it?', 'No: it is a string of four digit characters. `int("2026")` turns it into the number 2026.', 'E', '12.1'),
    ('What is the difference between `""` and `" "`?', '`""` is the empty string, with no characters (length 0); `" "` holds one character, a space (length 1).', 'E', '12.1'),
    ('Explain forward and backward positions with `s = "AGRA"`.', 'Forward positions count from 0: A 0, G 1, R 2, A 3. Backward positions count from −1 at the end: A −1, R −2, G −3, A −4. Each character\'s two positions differ by the length, 4.', 'E', '12.2'),
    ('Why do positions start at 0?', 'A position says how far a character is from the start of the string; the first character is at distance 0.', 'M', '12.2'),
    ('What does "string index out of range" mean? Give an example.', 'It is the message of an `IndexError`: the program asked for a position that does not exist. `"AGRA"[4]` gives it: the positions are 0 to 3.', 'E', '12.2'),
    ('What does "immutable" mean? Is a string immutable?', 'Immutable means it cannot be changed after it is made. A string is immutable: `name[0] = "R"` gives a `TypeError`.', 'E', '12.3'),
    ('`name = "ravi"`. Write one statement so that `name` gives `"Ravi"`, without using a method.', '`name = "R" + name[1:]`: a new string is built from `"R"` and the rest of the old one, and `name` is tied to it.', 'M', '12.3'),
    ('Name the escape sequences for a new line, a tab and a backslash.', '`\\n`, `\\t` and `\\\\`.', 'E', '12.4'),
    ('Write the string *Don\'t stop* in two ways.', '`"Don\'t stop"` (double quotes outside) or `\'Don\\\'t stop\'` (a backslash before the inner quote).', 'E', '12.4'),
    ('What do `+` and `*` do with strings? Give an example of each.', '`+` joins two strings (concatenation): `"Sale" + "!"` is `"Sale!"`. `*` repeats a string a whole number of times (repetition): `"=" * 5` is `"====="`.', 'E', '12.5'),
    ('What is a substring? How do you test for one?', 'A part of a string, its characters next to each other in the same order. `x in s` is `True` when `x` is a substring of `s`.', 'E', '12.5'),
    ('How are two strings compared with `<`?', 'Character by character from the left, by their codes; at the first position where they differ, the one with the smaller code is smaller. If one runs out first, it is smaller.', 'M', '12.5'),
    ('What do `ord()` and `chr()` do?', '`ord()` gives the code of one character: `ord("B")` is 66. `chr()` gives the character of a code: `chr(66)` is `"B"`.', 'E', '12.5'),
    ('What is a slice? What does `s[2:6]` give for `s = "BHOPAL CITY"`?', 'A part of a string cut out by a start and a stop, the stop left out. `s[2:6]` is `"OPAL"`.', 'E', '12.6'),
    ('Why is `s[a:b]` exactly `b − a` characters long (for a ≤ b within the string)?', 'The start and stop are cut lines between characters; from line a to line b there are b − a characters.', 'M', '12.6'),
    ('Why does a slice never give an `IndexError`?', 'A slice only marks where to cut; Python cuts what is there. A stop beyond the end simply ends at the end.', 'M', '12.6'),
    ('Give two ways to reverse a string `s`.', '`s[::-1]`, or a loop: `r = ""` then `for ch in s: r = ch + r`.', 'E', '12.6'),
    ('When would you use `for i in range(len(s))` instead of `for ch in s`?', 'When the position matters too: even positions, or comparing a character with the next one.', 'E', '12.7'),
    ('What is the difference between a function and a method? Give one example of each.', 'A function takes the value in its brackets: `len(s)`. A method belongs to a type and is written after the value with a dot: `s.upper()`.', 'E', '12.8'),
    ('Differentiate between `capitalize()` and `title()` with an example.', '`capitalize()` makes only the first character of the whole string a capital and the rest small; `title()` makes the first letter of each word a capital. For `"new delhi"`: `"New delhi"` and `"New Delhi"`.', 'E', '12.8'),
    ('Differentiate between `strip()`, `lstrip()` and `rstrip()`.', 'All remove white space: `strip()` at both ends, `lstrip()` at the left (start) only, `rstrip()` at the right (end) only. None touches a space in the middle.', 'E', '12.8'),
    ('Why is `"4.99".isdigit()` `False`? How else could you test it?', 'The point is not a digit. For a number with a point, `float()` can try it (Chapter 11: it gives a `ValueError` if the text is not a number).', 'M', '12.8'),
    ('Why does `coupon.upper()` alone not change `coupon`?', 'A string is immutable; `upper()` gives back a new string. To keep it: `coupon = coupon.upper()`.', 'E', '12.8'),
    ('Name the four groups of string methods of section 12.8, with one method of each.', 'Changing case (`upper()`), searching (`find()`), testing (`isdigit()`), trimming and replacing (`strip()`).', 'E', '12.8'),
]


def short_answer():
    # the values named in the answers, checked
    for e, want in [('"BHOPAL CITY"[2:6]', "'OPAL'"), ('"new delhi".capitalize()', "'New delhi'"),
                    ('"new delhi".title()', "'New Delhi'"), ('"=" * 5', "'====='"), ('ord("B")', '66'),
                    ('"4.99".isdigit()', 'False'), ('" a b ".strip()', "'a b'")]:
        ok(value(e) == ('value', want), e)
    ok(value('"AGRA"[4]')[1].startswith('IndexError'))
    body, n = '', 0
    for i, (q, a, d, sec) in enumerate(SHORT, 1):
        body += f'**Q{i}.** {q} [2]{tag(d, sec)}\n\n**Answer.** {a}\n\n'
        n += 1
    return page('05-short-answer.md', 'Short-answer questions', 'Two marks each.', body, n)


# ------------------------------------------------------------------ programs: run them
def prog_block(src, typed=()):
    out, msg = screen(src, typed)
    ok(msg == '', (src, msg))
    return fence(src) + '\n*A run:*\n\n' + fence(out, 'text')


# ------------------------------------------------------------------ 6. long answer
LONG = [
    ('Explain indexing and slicing of strings, with examples for `s = "SUNFLOWER"`. [4]', 'M', '12.2, 12.6',
     'setup', 's = "SUNFLOWER"', ['s[0]', 's[-1]', 's[3:7]', 's[:3]', 's[-5:]', 's[::2]', 's[::-1]'],
     '**Indexing** gives one character by its position: forward from 0, backward from −1. **Slicing** gives a part, '
     '`s[start:stop:step]`, from the start up to the stop, the stop left out. With `s = "SUNFLOWER"`:'),
    ('Explain, with an example of each, the four string operations of the syllabus: concatenation, repetition, '
     'membership and slicing. [4]', 'E', '12.5, 12.6', 'setup', 'a = "Ice"\nb = "cream"',
     ['a + b', 'a + " " + b', 'a * 2', '"cream" in b', '"Cream" in b', 'b[1:4]'],
     'Concatenation joins strings with `+`; repetition repeats a string with `*` and a whole number; membership tests '
     'for a substring with `in` and `not in`; slicing cuts out a part. With `a = "Ice"` and `b = "cream"`:'),
    ('Explain with examples six string methods: two that change case, two that search, two that test. [4]', 'E', '12.8',
     'setup', 's = "pani puri"', ['s.upper()', 's.title()', 's.find("p")', 's.count("p")', 's.isalpha()', 's.islower()'],
     'Case: `upper()`, `title()`. Search: `find()` (the first position, or −1), `count()`. Test (`True`/`False`): '
     '`isalpha()`, `islower()`. With `s = "pani puri"`:'),
]

LONG_PROGRAMS = [
    ('Write a program that reads a word and prints whether it begins and ends with the same letter, ignoring capitals. '
     'Show two runs. [3]', 'M', '12.2, 12.8',
     'w = input("Word: ").lower()\nif w[0] == w[-1]:\n    print("Same first and last letter")\nelse:\n    print("Different")\n',
     [('Kanak',), ('Delhi',)],
     '`lower()` makes `"K"` and `"k"` equal; `w[0]` is the first letter and `w[-1]` the last.'),
    ('Write a program that reads a string and prints it with the first and last characters swapped. [3]', 'M', '12.6',
     's = input("Text: ")\nif len(s) < 2:\n    print(s)\nelse:\n    print(s[-1] + s[1:-1] + s[0])\n',
     [('python',)],
     'A string cannot be changed, so a new one is built: the last character, the middle `s[1:-1]`, the first. A string of '
     'fewer than two characters is printed as it is.'),
    ('Write a program that reads a sentence and prints the longest word in it (words separated by single spaces), '
     'without `split()`. [4]', 'H', '12.7',
     's = input("Sentence: ") + " "\nword = ""\nlongest = ""\nfor ch in s:\n    if ch == " ":\n'
     '        if len(word) > len(longest):\n            longest = word\n        word = ""\n    else:\n'
     '        word = word + ch\nprint("Longest:", longest)\n',
     [('We sell cotton shirts',)],
     'A space is added at the end so the last word is also checked. `word` collects letters; at each space it is compared '
     'with the longest so far and then emptied.'),
    ('Write a program that reads a string and prints each character with its position, but only for the vowels. [3]',
     'E', '12.7', 's = input("Text: ")\nfor i in range(len(s)):\n    if s[i].lower() in "aeiou":\n        print(i, s[i])\n',
     [('Ooty hills',)],
     'The position is needed, so the loop runs over `range(len(s))`.'),
    ('Write a program that reads a product code and checks it: 14 characters, the first three capital letters, a '
     'hyphen at position 3, and the last four digits. Print each rule that is broken, or "Valid". [4]', 'H', '12.6, 12.8',
     'c = input("Code: ").strip()\nok = True\nif len(c) != 14:\n    print("Not 14 characters")\n    ok = False\n'
     'if not (c[:3].isalpha() and c[:3].isupper()):\n    print("The first three are not capitals")\n    ok = False\n'
     'if c[3:4] != "-":\n    print("No hyphen at position 3")\n    ok = False\nif not c[-4:].isdigit():\n'
     '    print("The last four are not digits")\n    ok = False\nif ok:\n    print("Valid")\n',
     [('KUR-GRN-L-0899',), ('kur-grn-0899',)],
     'Every rule is checked, so a code that breaks two rules shows both; `ok` remembers whether any rule was broken. '
     '`c[3:4]`, a slice, is used instead of `c[3]`, so a code shorter than four characters gives no `IndexError`.'),
    ('Write a program that reads a string and prints a new string in which every character appears twice: `"ab"` '
     'gives `"aabb"`. [2]', 'E', '12.7',
     's = input("Text: ")\nr = ""\nfor ch in s:\n    r = r + ch * 2\nprint(r)\n', [('Goa',)],
     '`ch * 2` repeats each character; the new string is built up in `r`.'),
    ('Write a program that reads a string and counts how many times each of the letters a, e, i, o, u appears '
     '(capital or small), printing only those that appear. [4]', 'M', '12.8',
     's = input("Text: ").lower()\nfor v in "aeiou":\n    n = s.count(v)\n    if n > 0:\n        print(v, n)\n',
     [('Amritsar Golden Temple',)],
     'The loop runs over the five vowels, not over the text; `count()` counts each one in the small-letter copy.'),
]


def long_answer():
    body, n = '', 0
    for i, (q, d, sec, _, setup, exprs, intro) in enumerate(LONG, 1):
        rs = evals(setup, exprs)
        rows = ''.join(f'| `{e}` | `{r[1]}` |\n' for e, r in zip(exprs, rs))
        ok(all(r[0] == 'value' for r in rs))
        body += (f'**Q{i}.** {q}{tag(d, sec)}\n\n**Answer.** {intro}\n\n| Expression | Gives |\n|---|---|\n{rows}\n')
        n += 1
    for j, (q, d, sec, src, runs, why) in enumerate(LONG_PROGRAMS, len(LONG) + 1):
        body += f'**Q{j}.** {q}{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n'
        for typed in runs:
            out, msg = screen(src, typed)
            ok(msg == '', (q, msg))
            body += f'*A run:*\n\n{fence(out, "text")}\n'
        body += f'*How it works:* {why}\n\n'
        n += 1
    return page('06-long-answer.md', 'Long-answer questions', 'Three or four marks each. Each program was run.', body, n)


# ------------------------------------------------------------------ 7. case studies
CASES = [
    ('The festival sale banner', 'A clothing store\'s website shows `banner = "DIWALI SALE: FLAT 40% OFF"`.',
     'banner = "DIWALI SALE: FLAT 40% OFF"',
     [('How many characters does the banner have?', 'len(banner)', 'Spaces, the colon and `%` all count.'),
      ('What is `banner[:6]`?', 'banner[:6]', 'Positions 0 to 5.'),
      ('Where does `"40"` start?', 'banner.find("40")', '`find()` gives the first position.'),
      ('What is `banner.title()`?', 'banner.title()', 'A capital for each word, the rest small; `40%` has no letters.'),
      ('Is `"sale" in banner`?', '"sale" in banner', 'Small letters: not found.')]),
    ('The train ticket code', 'A ticket has the code `t = "NDLS-BCT-12952-3A"`: from New Delhi (NDLS) to Mumbai '
     'Central (BCT), train 12952, class 3A.', 't = "NDLS-BCT-12952-3A"',
     [('Write a slice that gives the train number.', 't[9:14]', 'Positions 9 to 13.'),
      ('What is `t[-2:]`?', 't[-2:]', 'The class: the last two characters.'),
      ('How many hyphens are there?', 't.count("-")', '`count()` counts every match.'),
      ('What is `t[:4] + " to " + t[5:8]`?', 't[:4] + " to " + t[5:8]', 'Two slices joined with a string between.'),
      ('Is `t[9:14].isdigit()` True?', 't[9:14].isdigit()', 'Five digits.')]),
    ('The name on a certificate', 'A school prints names on certificates. A student typed her name as '
     '`n = "  aNANYA   iyer "`.', 'n = "  aNANYA   iyer "',
     [('What is `n.strip()`?', 'n.strip()', 'The spaces at the ends go; the three in the middle stay.'),
      ('What is `n.strip().title()`?', 'n.strip().title()', 'Each word: capital first, the rest small.'),
      ('What is `n.strip().capitalize()`?', 'n.strip().capitalize()', 'Only the very first letter is a capital.'),
      ('What is `len(n) - len(n.strip())`?', 'len(n) - len(n.strip())', 'The number of spaces removed at the ends.')]),
    ('The mobile number check', 'A form accepts `m = "+91 98100 12345"`.', 'm = "+91 98100 12345"',
     [('What is `m.replace(" ", "")`?', 'm.replace(" ", "")', 'Every space removed.'),
      ('Is `m.replace(" ", "").isdigit()` True?', 'm.replace(" ", "").isdigit()', 'The `+` is not a digit.'),
      ('What is `m.replace(" ", "")[-10:]`?', 'm.replace(" ", "")[-10:]', 'The last ten characters: the number itself.'),
      ('Does `m.startswith("+91")`?', 'm.startswith("+91")', 'The text starts with `+91`.')]),
    ('The secret word game', 'In a game, the hidden word is `w = "BANGALORE"` and the player sees it with the vowels as '
     'dashes.', 'w = "BANGALORE"\nshown = ""\nfor ch in w:\n    if ch in "AEIOU":\n        shown = shown + "-"\n'
     '    else:\n        shown = shown + ch',
     [('What does `shown` hold after the loop?', 'shown', 'Each vowel became `-`.'),
      ('How many vowels were hidden?', 'shown.count("-")', 'One dash per vowel.'),
      ('What is `w[::-1]`?', 'w[::-1]', 'The word reversed.'),
      ('Is `w` changed by the loop?', 'w', 'No: a new string `shown` was built.')]),
]


def case_study():
    body, n = '', 0
    for i, (title, story, setup, parts) in enumerate(CASES, 1):
        rs = evals(setup, [e for _, e, _ in parts])
        body += f'## Case {i}: {title}\n\n{story}\n\n' + (fence(setup) + '\n' if '\n' in setup else '')
        for k, ((q, e, why), r) in enumerate(zip(parts, rs), 1):
            ok(r[0] == 'value', (q, r))
            body += f'**{i}.{k}** {q} *(M · 12.1–12.8)*\n\n**Answer.** `{r[1]}`. *Why:* {why}\n\n'
            n += 1
    return page('07-case-study.md', 'Case studies', 'One mark each part. Read the story, then answer each part.',
                body, n)


# ------------------------------------------------------------------ 8. predict the output (BM11: loops that slice)
PREDICT = [
    ('s = "Kolkata"\nprint(s[2:5], s[-2], len(s))', (), 'E', '12.6', '`s[2:5]` is positions 2–4; `s[-2]` the second last.'),
    ('s = "Shimla"\nprint(s[::-1].upper())', (), 'E', '12.6', 'Reversed first, then made capitals.'),
    ('s = "Mysore"\nprint(s[1::2], s[::3])', (), 'M', '12.6', 'Steps of 2 from position 1; steps of 3 from 0.'),
    ('a = "Rs"\nb = "250"\nprint(a + b, a + " " + b * 2)', (), 'M', '12.5', '`*` before `+`: `"250250"`.'),
    ('print("Goa" < "goa", "Goa" == "goa", "b" > "abc")', (), 'M', '12.5', 'By codes: capitals first; `"b"` beats `"a"` at the first character.'),
    ('print(ord("a") - ord("A"), chr(ord("m") - 32))', (), 'M', '12.5', 'Each small letter is 32 after its capital.'),
    ('s = "Pune"\nfor i in range(len(s)):\n    print(s[:i + 1])', (), 'M', '12.7', 'Each line one character longer.'),
    ('s = "Agra"\nfor i in range(len(s)):\n    print(s[i:])', (), 'M', '12.7', 'Each line starts one position later.'),
    ('s = "INDIA"\nfor i in range(len(s) - 1, -1, -1):\n    print(s[i], end="")\nprint()', (), 'M', '12.7',
     'Positions 4 down to 0. (`end=""` keeps the characters on one line: Chapter 10.)'),
    ('s = "cocoa"\nn = 0\nfor ch in s:\n    if ch == "o":\n        n = n + 1\nprint(n, s.count("o"))', (), 'E', '12.7', 'Both count the same `o`s.'),
    ('s = "Hello World"\nr = ""\nfor ch in s:\n    if ch.isupper():\n        r = r + ch\nprint(r)', (), 'E', '12.7', 'Only the capitals are kept.'),
    ('s = "a1b2c3"\nt = 0\nfor ch in s:\n    if ch.isdigit():\n        t = t + int(ch)\nprint(t)', (), 'M', '12.7', '1 + 2 + 3.'),
    ('s = "Python"\nr = ""\nfor i in range(0, len(s), 2):\n    r = r + s[i]\nprint(r)', (), 'M', '12.7', 'Positions 0, 2, 4.'),
    ('s = "ABCD"\nr = ""\nfor ch in s:\n    r = ch + r + ch\nprint(r)', (), 'H', '12.7', 'Each character goes on both sides of what is built.'),
    ('s = "Mango"\nr = ""\nfor ch in s:\n    if ch in "aeiou":\n        r = r + ch.upper()\n    else:\n        r = r + ch.lower()\nprint(r)',
     (), 'M', '12.7', 'Vowels become capitals, other letters small.'),
    ('s = "WeLCome"\nr = ""\nfor ch in s:\n    if ch.islower():\n        r = r + ch.upper()\n    else:\n        r = r + ch.lower()\nprint(r)',
     (), 'M', '12.7', 'Each letter changes case.'),
    ('s = "Ab1@Cd"\nr = ""\nfor i in range(len(s)):\n    if i % 2 == 0:\n        r = r + s[i].lower()\n    else:\n        r = r + "*"\nprint(r)',
     (), 'H', '12.7', 'Even positions small, odd positions `*`.'),
    ('w = input("Word: ")\nprint(w[0] + w[-1], w[1:-1])', ('Nagpur',), 'M', '12.6', 'First and last joined; the middle.'),
    ('w = input("Word: ")\nfor i in range(1, len(w) + 1):\n    print(w[-i:])', ('Ooty',), 'H', '12.7', 'The last 1, 2, 3, 4 characters.'),
    ('w = input("Word: ")\nwhile len(w) > 0:\n    print(w)\n    w = w[1:-1]', ('MADAM',), 'H', '12.7',
     'Each time the first and last characters are cut off, until nothing is left.'),
    ('s = input("Code: ")\nprint(s[:2] * 2 + s[-2:])', ('UP32',), 'M', '12.6', '`*` before `+`.'),
    ('s = "PATNA"\nprint(s.find("A"), s.find("A", 2), s.count("A"))', (), 'M', '12.8', 'The second `find()` looks from position 2.'),
    ('s = "  tea time  "\nprint("[" + s.strip() + "]", len(s.lstrip()))', (), 'M', '12.8', '`lstrip()` keeps the two spaces at the end.'),
    ('s = "kerala"\nprint(s.capitalize(), s.upper().isupper(), s.islower())', (), 'E', '12.8', ''),
    ('s = "chai-time"\nprint(s.replace("-", " ").title())', (), 'E', '12.8', 'Two methods, one after the other.'),
    ('s = "chai-time"\nprint(s.title(), s)', (), 'M', '12.8', '`s` itself is unchanged; `-` starts a new word for `title()`.'),
    ('s = "Delhi"\ns.upper()\nprint(s)\ns = s.upper()\nprint(s)', (), 'M', '12.8', 'The first result is thrown away.'),
    ('s = "Vizag"\nprint(s[10:], s[-10:2], s[5:1])', (), 'H', '12.6',
     'Slices beyond the ends are no error. `s[10:]` and `s[5:1]` are empty strings: `print()` shows nothing for them '
     'but still puts a space between its values, so the line starts with a space: ` Vi` and a space after it.'),
    ('s = "Chandigarh"\nprint(s[3:7], s[-4:-1], s[7:3:-1])', (), 'M', '12.6', 'The third slice walks left from 7 to 4.'),
    ('s = "Tirupati"\nprint(s[:4] + s[4:] == s, s[:4] + s[5:])', (), 'M', '12.6', 'The second leaves out position 4.'),
    ('s = "Kanpur"\nprint(s[len(s) // 2:], s[:len(s) // 2])', (), 'M', '12.6', '`len(s) // 2` is 3: the two halves.'),
    ('s = "Amritsar"\nprint(s[1:-1:2], s[-1:-4:-1])', (), 'H', '12.6', ''),
    ('a = "Kerala"\nb = a\na = a + "!"\nprint(a, b)', (), 'M', '12.3', '`a` is tied to a new string; `b` still gives the old one.'),
    ('s = "Leh"\nprint(s * 2, s + s[::-1], len(s * 3))', (), 'E', '12.5', ''),
    ('print("abc" < "abd", "abc" < "ab", "A1" < "a1")', (), 'M', '12.5', 'At the first difference: c < d; `"ab"` runs out first; A (65) < a (97).'),
    ('s = "Bhopal"\nc = 0\nfor ch in s:\n    if ch in "aeiouAEIOU":\n        c = c + 1\nprint(c, len(s) - c)', (), 'E', '12.7', 'Vowels, then the other letters.'),
    ('s = "Silchar"\nr = ""\nfor ch in s:\n    r = r + chr(ord(ch) + 1)\nprint(r)', (), 'H', '12.5', 'Each character is replaced by the next code.'),
    ('s = "Gaya"\ni = len(s) - 1\nwhile i >= 0:\n    print(s[i] * (i + 1))\n    i = i - 1', (), 'H', '12.7', 'The last character 4 times, then 3, 2, 1.'),
    ('s = "Ajmer2025"\nd = ""\nl = ""\nfor ch in s:\n    if ch.isdigit():\n        d = d + ch\n    else:\n        l = l + ch\nprint(l, d, int(d) + 1)', (), 'M', '12.7', 'Letters and digits sorted into two strings; `int()` makes the digits a number.'),
    ('s = "madam"\nprint(s == s[::-1], s.find("d"), s.count("ma"))', (), 'E', '12.8', ''),
    ('s = "Mangalore"\nprint(s.lower().find("g"), s.upper().count("A"), s.endswith("ore"))', (), 'M', '12.8', ''),
    ('t = input("Text: ")\nprint(t.strip().capitalize(), len(t))', ('  goa beach ',), 'M', '12.8', '`len(t)` counts the spaces typed; `t` itself is unchanged.'),
    ('s = "Surat"\nprint(s[5])', (), 'E', '12.2', 'There is no position 5.'),
    ('s = "Surat"\ns[0] = "s"\nprint(s)', (), 'E', '12.3', 'A string cannot be changed.'),
    ('n = 2026\nprint("Year " + n)', (), 'E', '12.5', '`+` cannot join a string and a number.'),
    ('print("Line\\tA\\nLine\\tB")', (), 'E', '12.4', '`\\t` a tab, `\\n` a new line.'),
]


def predict():
    body, n = ('Write exactly what the screen shows. If the program stops with an error, write the lines printed before '
               'it and the last line of the message. Where something is typed, it is given.\n\n'), 0
    for i, (src, typed, d, sec, why) in enumerate(PREDICT, 1):
        out, msg = screen(src, typed)
        typed_note = f' Typed: `{typed[0]}`.' if typed else ''
        body += (f'**Q{i}.**{typed_note}{tag(d, sec)}\n\n{fence(src)}\n**Answer.**\n\n{fence(out, "text")}\n'
                 + (f'*Why:* {why}\n\n' if why else '\n'))
        n += 1
    return page('08-predict-the-output.md', 'Predict the output or the error', 'One or two marks each.', body, n)


# ------------------------------------------------------------------ 9. find the error (BM4, BM8, BM14)
ERRORS = [
    ('s = "Indore"\ns[0] = "i"\nprint(s)', 's = "Indore"\ns = "i" + s[1:]\nprint(s)',
     'A string is immutable: build a new string and tie the name to it.', 'E', '12.3'),
    ('s = "Indore"\nprint(s[6])', 's = "Indore"\nprint(s[5])', 'Six characters: the last position is 5 (or −1).', 'E', '12.2'),
    ('s = "Indore"\nprint(s[1.0])', 's = "Indore"\nprint(s[1])', 'A position must be a whole number.', 'E', '12.2'),
    ('price = 450\nprint("Price: " + price)', 'price = 450\nprint("Price: " + str(price))', '`+` cannot join a string and a number: make the number a string.', 'E', '12.5'),
    ('print("ab" * "3")', 'print("ab" * 3)', '`*` needs a string and a whole number, not two strings.', 'E', '12.5'),
    ('print(4 in "1947")', 'print("4" in "1947")', 'The left side of `in` must be a string when the right side is.', 'M', '12.5'),
    ('str = "Nashik"\nprint(str(2026))', 'city = "Nashik"\nprint(str(2026))', 'Line 1 ties the name `str` to a string, so `str()` is no longer the function. Never use `str` as a name.', 'M', '12.1'),
    ('s = "Ranchi"\nprint(s.Upper())', 's = "Ranchi"\nprint(s.upper())', 'Method names are in small letters: there is no `Upper`.', 'E', '12.8'),
    ('s = "Ranchi"\nprint(s.find("x"), s.index("x"))', 's = "Ranchi"\nprint(s.find("x"), "x" in s)', '`index()` stops the program when there is no match; use `find()` or `in`.', 'M', '12.8'),
    ('s = "Ranchi"\nprint(len.s)', 's = "Ranchi"\nprint(len(s))', '`len()` is a function: the string goes inside its brackets.', 'E', '12.8'),
    ('s = "Ranchi"\nprint(s.upper(1))', 's = "Ranchi"\nprint(s.upper())', '`upper()` takes no argument: its brackets stay empty.', 'M', '12.8'),
    ('s = "Ranchi"\nfor i in range(len(s) + 1):\n    print(s[i])', 's = "Ranchi"\nfor i in range(len(s)):\n    print(s[i])', '`range(len(s) + 1)` reaches position 6, one past the end.', 'M', '12.7'),
    ('s = "Ranchi"\ni = 0\nwhile i <= len(s):\n    print(s[i])\n    i = i + 1', 's = "Ranchi"\ni = 0\nwhile i < len(s):\n    print(s[i])\n    i = i + 1', '`<=` lets `i` reach `len(s)`, a position that does not exist.', 'M', '12.7'),
    ("print('It's late')", 'print("It\'s late")', 'The inner quote ends the string: use double quotes outside, or `\\\'`.', 'E', '12.4'),
    ('print("Say "Hi"")', 'print("Say \\"Hi\\"")', 'The inner double quotes end the string: escape them with a backslash.', 'E', '12.4'),
    ('s = "Ranchi"\nprint(s[1:3:0])', 's = "Ranchi"\nprint(s[1:3:1])', 'A step of 0 would never move: `ValueError: slice step cannot be zero`.', 'H', '12.6'),
    ('s = "Ranchi"\nprint(s - "chi")', 's = "Ranchi"\nprint(s.replace("chi", ""))', '`-` does not work on strings; `replace()` with the empty string removes text.', 'M', '12.8'),
    ('w = "level"\nif w = w[::-1]:\n    print("Palindrome")', 'w = "level"\nif w == w[::-1]:\n    print("Palindrome")', '`=` gives a value; `==` compares.', 'E', '12.9'),
    ('s = "Ranchi"\nprint(chr("R"))', 's = "Ranchi"\nprint(ord("R"))', '`chr()` takes a number; `ord()` takes a character.', 'M', '12.5'),
    ('s = "Ranchi"\nprint(s.count())', 's = "Ranchi"\nprint(s.count("a"))', '`count()` needs the text to count as its argument.', 'M', '12.8'),
]


def find_error():
    body, n = 'Each program stops with an error. Name the error, say why, and correct the program.\n\n', 0
    for i, (bad, good, why, d, sec) in enumerate(ERRORS, 1):
        out, err = traceback_of(bad + '\n')
        msg = last_line(err)
        ok(msg != '', ('no error', bad))
        gout, gerr = traceback_of(good + '\n')
        ok(gerr == '', ('the correction fails', good, gerr))
        body += (f'**Q{i}.**{tag(d, sec)}\n\n{fence(bad)}\n**Answer.** Python stops with `{msg}`. *Why:* {why}\n\n'
                 f'*Corrected:*\n\n{fence(good)}\n*It prints:*\n\n{fence(gout or "(nothing)", "text")}\n')
        n += 1
    return page('09-find-the-error.md', 'Find the error', 'Two marks each.', body, n)


# ------------------------------------------------------------------ 10. write the program
WRITE = [
    ('Read a string and print it with its first character a capital and the rest unchanged (not `capitalize()`, '
     'which makes the rest small).', 'E', '12.6',
     's = input("Text: ")\nif s != "":\n    s = s[0].upper() + s[1:]\nprint(s)\n', ('iPhone case',)),
    ('Read a string and print how many characters are neither letters nor digits.', 'E', '12.8',
     's = input("Text: ")\nn = 0\nfor ch in s:\n    if not ch.isalnum():\n        n = n + 1\nprint("Others:", n)\n',
     ('Hi! Order #42, OK?',)),
    ('Read a string and a character, and print every position at which the character appears.', 'M', '12.7',
     's = input("Text: ")\nc = input("Character: ")\nfor i in range(len(s)):\n    if s[i] == c:\n        print(i)\n',
     ('Mississippi', 's')),
    ('Read a word and print it with its letters in alternating case, starting with a capital: `"mumbai"` gives '
     '`"MuMbAi"`.', 'M', '12.7',
     'w = input("Word: ")\nr = ""\nfor i in range(len(w)):\n    if i % 2 == 0:\n        r = r + w[i].upper()\n'
     '    else:\n        r = r + w[i].lower()\nprint(r)\n', ('mumbai',)),
    ('Read a sentence and print the first letter of each word, as capitals (an abbreviation), without `split()`.',
     'M', '12.7',
     's = input("Sentence: ").strip()\nr = ""\nfor i in range(len(s)):\n    if s[i] != " " and (i == 0 or s[i - 1] == " "):\n'
     '        r = r + s[i].upper()\nprint(r)\n', ('indian space research organisation',)),
    ('Read a string and remove every vowel from it.', 'E', '12.7',
     's = input("Text: ")\nr = ""\nfor ch in s:\n    if ch.lower() not in "aeiou":\n        r = r + ch\nprint(r)\n',
     ('Hyderabad Biryani',)),
    ('Read an email address and print the user name (before `@`) and the domain (after it); if there is no `@`, '
     'print "Not an email".', 'M', '12.8',
     'e = input("Email: ").strip()\nat = e.find("@")\nif at == -1:\n    print("Not an email")\nelse:\n'
     '    print("User:", e[:at])\n    print("Domain:", e[at + 1:])\n', ('meera.k@school.in',)),
    ('Read a string and print it with every digit hidden as `#`, the other characters as they are.', 'E', '12.7',
     's = input("Text: ")\nr = ""\nfor ch in s:\n    if ch.isdigit():\n        r = r + "#"\n    else:\n        r = r + ch\nprint(r)\n',
     ('Card 4321 8765',)),
    ('Read two words and say whether the second is the first written backwards.', 'E', '12.6',
     'a = input("First: ")\nb = input("Second: ")\nif b == a[::-1]:\n    print("Yes")\nelse:\n    print("No")\n',
     ('stressed', 'desserts')),
    ('Read a string and print the character that appears first twice (or "None" if every character is different).',
     'H', '12.7',
     's = input("Text: ")\nfound = "None"\nfor i in range(len(s)):\n    if s[i] in s[:i]:\n        found = s[i]\n        break\nprint(found)\n',
     ('kolkata',)),
    ('Read a string and print the largest digit in it, or "No digits" if it has none.', 'M', '12.8',
     's = input("Text: ")\nbig = ""\nfor ch in s:\n    if ch.isdigit() and ch > big:\n        big = ch\n'
     'if big == "":\n    print("No digits")\nelse:\n    print("Largest digit:", big)\n', ('Flat 27, Pin 560034',)),
    ('Read a product code such as `KUR-GRN-L-0899` (item, colour, size, price) and print each part, with the price as '
     'a number plus 18% GST.', 'M', '12.6',
     'c = input("Code: ").strip()\nprice = int(c[-4:])\nprint("Item:", c[:3])\nprint("Colour:", c[4:7])\n'
     'print("Size:", c[8])\nprint("Price with GST:", price * 118 / 100)\n', ('KUR-GRN-L-0899',)),
]


def write_program():
    body, n = 'Each answer is one possible program; each was run, and the run is shown.\n\n', 0
    for i, (q, d, sec, src, typed) in enumerate(WRITE, 1):
        out, msg = screen(src, typed)
        ok(msg == '', (q, msg))
        body += f'**Q{i}.** {q} [3]{tag(d, sec)}\n\n**Answer.**\n\n{fence(src)}\n*A run:*\n\n{fence(out, "text")}\n'
        n += 1
    return page('10-write-the-program.md', 'Write the program', 'Three marks each.', body, n)


def index_page(counts):
    rows = [('01-mcq.md', 'Multiple-choice questions'), ('02-fill-in.md', 'Fill in the blanks'),
            ('03-true-false.md', 'True or false'), ('04-assertion-reason.md', 'Assertion and reason'),
            ('05-short-answer.md', 'Short-answer questions'), ('06-long-answer.md', 'Long-answer questions'),
            ('07-case-study.md', 'Case studies'), ('08-predict-the-output.md', 'Predict the output or the error'),
            ('09-find-the-error.md', 'Find the error'), ('10-write-the-program.md', 'Write the program')]
    t = (f'# Chapter 12: Strings: questions\n\n*Chapter 12 · Questions (online). {sum(counts)} questions with answers, '
         'by type. None repeats a question printed in the book; the printed ones, with their flowcharts, are on '
         '[their own page](../practice-flowcharts-of-the-programs.md). Every value, output and error message was made by '
         f'running Python {PYV}.*\n\n| Page | Questions |\n|---|:-:|\n'
         + ''.join(f'| [{title}]({f}) | {c} |\n' for (f, title), c in zip(rows, counts))
         + f'| **All** | **{sum(counts)}** |\n')
    (Q / 'index.md').write_text(t, encoding='utf-8')
    print('wrote questions/index.md')


if __name__ == '__main__':
    counts = [mcq(), fill_in(), true_false(), assertion_reason(), short_answer(), long_answer(), case_study(),
              predict(), find_error(), write_program()]
    index_page(counts)
    print(f'{sum(counts)} questions; checks: {checks[0]}')
