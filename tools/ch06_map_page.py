"""Chapter 6: the online chapter map (QR 0626; P1 decided by Anurag, 29 Nov 2026).
The opening map of the book at the top; then, for each section, a left-to-right map: section -> concepts -> everything
about each concept (the idea in one line, key points, analogy, common mistake, how often the exam asks it, where to
read more). No space limit online; split into one map per section. Every fact is taken from Chapter 6 (v17; 19 Dec 2026: map v2, three concepts added, no opening-map picture: v17 prints no map).
Checks: every link points to a page that exists; every concept of the book's map table (ch06-map-v1.md) is here, in
the same order (ch06-map-v2.md). Run from the repository:  python tools/ch06_map_page.py"""
import re
import shutil
from html import escape
from pathlib import Path

from chapter_map_page import built_url  # 19 Dec 2026: links inside raw HTML need the built address

REPO = Path(__file__).resolve().parent.parent
BOOK = REPO / 'book'
PAGE = BOOK / 'unit-2' / '006-ch06-getting-started-with-python' / 'revise-chapter-map.md'
CH = REPO.parent.parent / '01-all-chapters-of-cbse-11' / 'ch06-getting-started-with-python'
GS = '../../get-started/'

# exam frequency: the chapter's question map (Table 6.1): ★★ = in 4-7 of the 20 recent papers, ★ = in 1-3
EX = {'feat': '★ (in 1–3 of the 20 recent papers) · 1–2 marks: four features; who developed Python',
      'idle': '★★ (in 4–7 of the 20 recent papers) · 1–3 marks: what IDLE stands for; the two modes',
      'tok': '★★ · 1–3 marks: define a token; name the five kinds; identify them',
      'kw': '★ · 1–2 marks: name a keyword; keyword vs identifier',
      'id': '★★ · 1–2 marks: which of these names are valid, and why',
      'var': '★★ · 1–3 marks: dynamic typing; swapping; L-value and R-value',
      'com': '★★ · 1–2 marks: which symbol starts a comment; why comment'}

# (section, title, [(concept, idea, [points], analogy, mistake, exam key, [(link text, target)])])
S = [
    ('6.1', 'Meet Python', [
        ('High-level language', 'A language close to the way people write, far from the 0s and 1s of the machine.',
         ['One line of Python, such as `total = price * 2`, stands for many machine steps.',
          'The program you write is the source code; a translator turns it into machine language.',
          'Every statement has exactly one meaning, so Python refuses to guess: every bracket and quote matters.'],
         None, None, None, [('The story and versions of Python', 'helps-story-and-versions.md')]),
        ('Interpreter', 'Python is run by an interpreter: it translates one statement and runs it at once.',
         ['You see each result straight away; nothing is translated as a whole first.',
          'Chapter 2 (section 2.4) compares the interpreter with a compiler.'],
         None, None, None, [("Python's limits", 'helps-python-limits.md')]),
        ('Features', 'Python is free and open source, high-level, interpreted, cross-platform and case-sensitive.',
         ['Created by Guido van Rossum; first released in 1991; this book uses Python 3.12 or later.',
          'The name comes from the comedy show Monty Python\'s Flying Circus, not from the snake.',
          'It manages memory by itself.'],
         None, None, 'feat', [('The story and versions of Python', 'helps-story-and-versions.md')])]),
    ('6.2', 'Your Python workshop', [
        ('IDE', 'An IDE (integrated development environment) is one program with everything needed to write, run and '
         'correct programs.',
         ['Notepad would work, but it gives no colours for keywords, no Run button and no pointer to the mistake.',
          'IDLE is a small IDE; VS Code is a large one used by professionals.'],
         None, None, None, [('Which tool? Start here', GS + 'index.md'), ('Where your code runs', GS + 'where-does-my-code-run.md'),
                            ('AI assistants: learn first', 'good-practice-ai-assistants.md')]),
        ('IDLE', "IDLE is Python's own simple IDE: the shell and an editor; the tool for school and the exam.",
         ['It comes with Python.', 'Later: Thonny, VS Code, Colab.'],
         None, None, 'idle', [('Install Python, step by step', GS + 'install-python.md')])]),
    ('6.3', 'First program, two modes', [
        ('Interactive mode', 'The shell (`>>>`): you type one statement and see the answer at once; nothing is saved.',
         ['Good for trying one line.', 'The shell shows the value of a bare expression, such as `7 + 5`.'],
         None, None, 'idle', [('See it: interactive or script', 'see-it-interactive-or-script.md')]),
        ('Script mode', 'A program saved in a `.py` file and run as a whole with F5; the output appears in the shell.',
         ['First IDLE prints its RESTART line, then the output.', 'The program is saved and can be run again.'],
         None, 'A line such as `7 + 5` alone prints nothing in a script: a script shows a value only through `print`.',
         'idle', []),
        ('Error messages', "Python's report of a mistake: read the line number and the last line.",
         ['The last line names the error and its cause.', 'Correct that line, save, and run again.',
          'Chapter 11 is all about errors.'],
         None, 'Reading only the first lines of a long message: they say where Python was; the last line says what '
         'went wrong.', None, [('Reading an error message', 'explained-reading-an-error-message.md'),
                               ('When things go wrong', GS + 'when-things-go-wrong.md'),
                               ('Statements over several lines', 'helps-statements-over-several-lines.md')]),
        ('Physical, logical line', 'Each line you see in the file is a physical line; one complete statement, even '
         'over several physical lines, is one logical line.',
         ['A statement continues onto the next line inside brackets: `total = (90 + 85` … `+ 88)` is two physical '
          'lines and one logical line.', 'A `#` comment lasts only to the end of its own physical line.'],
         None, None, None, [('Statements over several lines', 'helps-statements-over-several-lines.md')])]),
    ('6.4', 'Character set, tokens', [
        ('Character set', 'The characters Python accepts: letters, digits, special symbols, white space; Unicode in '
         'strings and comments.',
         ['नमस्ते and வணக்கம் print correctly inside strings.',
          'The characters that build the program (quotes, brackets, operators) must be the plain keyboard ones.'],
         None, 'Pasting code from a word processor or a chat app: they change straight quotes " into curly quotes “ ”, and Python '
         'stops. Type the quotes again.', None, []),
        ('Tokens (5 kinds)', 'A token is the smallest meaningful unit of a program: keyword, identifier, literal, '
         'operator, punctuator.',
         ['A comment is not a token: Python skips it before it makes tokens.'],
         None, None, 'tok', [('See it: token explorer', 'see-it-token-explorer.md')])]),
    ('6.5', 'Keywords, identifiers', [
        ('Keywords (35)', 'Words reserved by Python for its own jobs.',
         ['There are 35; only `True`, `False` and `None` begin with a capital letter.',
          'A keyword has a job, so it cannot be a name.'],
         None, None, 'kw', [('All 35 keywords', 'helps-all-35-keywords.md')]),
        ('Identifier rules', 'An identifier is a name chosen by the programmer.',
         ['Starts with a letter or `_`.', 'Only letters, digits and `_`: no spaces or symbols.',
          'Not a keyword.', 'Case counts (`Marks` and `marks` differ); any length.'],
         None, 'Starting a name with a digit (`2nd_rank`): Python reads a token that begins with a digit as a '
         'number, so the name is invalid.',
         'id', [('See it: identifier checker', 'see-it-identifier-checker.md'),
                ('PEP 8 for Class XI', 'good-practice-pep8-and-peps.md')])]),
    ('6.6', 'Literals, operators, punctuators', [
        ('Literal', 'A fixed value written in a program: `92`, `3.5`, `"Hello"`, `True`, `None`.',
         ['`"price"` (in quotes) is a literal: text; `price` (no quotes) is a name.'],
         None, None, None, [('Literals up close', 'sometimes-asked-literals-up-close.md')]),
        ('Operator', 'A symbol or word that works on values, its operands: `+` in `a + b`.',
         ['Chapter 8 teaches all the operators.'], None, None, None, []),
        ('Punctuator', 'A symbol that groups or separates: brackets, colon, comma, quotes.',
         ['In `print("Pass")`, the brackets and quotes are punctuators.'], None, None, None, []),
        ('Literals up close', 'A number can be written in other bases and in exponent form.',
         ['`0b101`, `0o17`, `0x1F` are 5, 15 and 31 (binary, octal, hexadecimal; Chapter 4).',
          '`2.5e3` is 2.5 × 10³ = 2500.0: a literal in exponent form is always a `float`.',
          '`1,234` is not a number: the comma makes a tuple, `(1, 234)`. `1_000_000` is one million; `_` only helps you read.'],
         None, '`0o28` is an error: 8 is not an octal digit.', None,
         [('Literals up close', 'sometimes-asked-literals-up-close.md')])]),
    ('6.7', 'Variables', [
        ('Object', 'Every value is kept in memory as an object, with an identity, a type and a value.',
         ['Identity: a number that tells this object apart from every other (`id()`).',
          'Type: what kind of value it is (`type()`).', 'Value: the data itself.'],
         'An order from a shopping app: order ID (identity), category (type), the item inside (value).',
         None, 'var', []),
        ('Variable', 'A name tied to an object, not a box that holds a value. `=` ties the name on the left to the '
         'object on the right.',
         ['`marks = 92` ties the name `marks` to the object `92`.',
          '`score = marks` ties a second name to the same object; nothing is copied.'],
         'A price tag on a shirt: the tag is not the shirt, and it can be tied to another shirt.',
         'Reading `=` as "equals": it is the assignment operator. Python tests equality with `==` (Chapter 8).',
         'var', [('See it: names and objects', 'see-it-names-and-objects.md')]),
        ('Implicit declaration', 'In Python the first assignment to a name makes the name; no line announces it '
         'or its type first.',
         ['`marks = 92` is enough: Python makes the name `marks` and ties it to 92.',
          'C++ and Java need a declaration first, which gives the name and its type: `int marks;`.'],
         None, None, 'var', []),
        ('Dynamic typing', 'A Python name has no type; the object it is tied to has one.',
         ['The same name may be tied to an `int`, then to a `str`.',
          'Static typing (C++, Java): the variable has a type, fixed when the program is written.',
          'Python is strongly typed: `"5" + 3` is a TypeError.'],
         'A price tag ties to any shirt; a phone cover made for one model fits no other phone.',
         '"Python is weakly typed." Wrong: dynamic is not weak. Python is dynamic and strong.',
         'var', [('Compare: Python and Java', 'compare-python-and-java.md'),
                 ('Compare: strong and weak typing', 'compare-strong-and-weak-typing.md')]),
        ('L-value, R-value', 'L-value: what may stand on the left of `=` (a name: where). R-value: what stands on '
         'the right (anything that gives a value: what).',
         ['A name may also stand on the right: in `b = a`, `a` is an R-value.'],
         None, 'Writing `92 = marks`: the left side must be a name, so Python stops with SyntaxError.', 'var', []),
        ('More assignments', 'Several names in one line, and swapping.',
         ['Swap with a third variable, or with `a, b = b, a`.'],
         None, 'Using a name before a value is assigned to it: `NameError` (often a misspelt name).',
         'var', [('Tricky assignments', 'practice-tricky-assignments-and-none.md')])]),
    ('6.8', 'Comments', [
        ('# comments', 'A comment starts with `#` and runs to the end of the line; Python skips it.',
         ['A comment is for people.'],
         None, 'Writing `// note` as in C or Java: in Python `//` is floor division, so the line gives an error.',
         'com', []),
        ('Triple quotes', 'A note over several lines can be written in triple quotes.',
         ['Strictly, triple quotes make a string, not a comment; Python ignores it in the same way.',
          'Or put `#` at the start of each line.',
          'Exam tip: for "how do you write a multi-line comment?", write both ways.'],
         None, 'Using triple quotes for a one-line note: legal, but `#` is the right tool; keep triple quotes for '
         'notes of several lines.', 'com', []),
        ('Good practice', 'A comment should say why the code does something, not repeat what it does.',
         ['A comment that repeats the code (`x = x + 1  # add 1 to x`) adds nothing.'],
         None, None, 'com', [('Notes for people', 'good-practice-notes-for-people.md')])]),
]


def md_inline(s):
    """`code` -> <code>; everything else escaped."""
    parts = re.split(r'(`[^`]+`)', s)
    return ''.join(f'<code>{escape(p[1:-1])}</code>' if p.startswith('`') else escape(p) for p in parts)


def concept_html(c, idea, points, analogy, mistake, exam, links, sec):
    rows = [f'<p class="cm-idea">{md_inline(idea)}</p>']
    if points:
        rows.append('<ul>' + ''.join(f'<li>{md_inline(p)}</li>' for p in points) + '</ul>')
    if analogy:
        rows.append(f'<p><span class="cm-tag cm-a">A</span> <b>Analogy:</b> {md_inline(analogy)}</p>')
    if mistake:
        rows.append(f'<p><span class="cm-tag cm-p">!</span> <b>Common mistake:</b> {md_inline(mistake)}</p>')
    if exam:
        rows.append(f'<p><b>Exam:</b> {escape(EX[exam])}</p>')
    more = [f'book, section {sec}'] + [f'<a href="{built_url(t)}">{escape(n)}</a>' for n, t in links]
    rows.append('<p class="cm-more"><b>Read more:</b> ' + ' · '.join(more) + '</p>')
    return (f'<div class="cm-row"><div class="cm-concept">{escape(c)}</div>'
            f'<div class="cm-detail">{"".join(rows)}</div></div>')


def build():
    data = (CH / 'ch06-map-v2.md').read_text(encoding='utf-8')
    book_concepts = [r.split('|')[3].strip() for r in data.splitlines()
                     if re.match(r'^\| (6\.\d)? *\|', r)]
    here = [c[0] for _, _, cs in S for c in cs]
    assert book_concepts == here, (book_concepts, here)
    for _, _, cs in S:
        for c in cs:
            for _, t in c[6]:
                assert (PAGE.parent / t).resolve().exists(), t
    out = ['---', 'hide:', '  - toc', '---', '', '# Chapter 6: the whole map', '',
           'This is the map of Chapter 6, with **everything about every concept**. Each section has its own map, '
           'read from left to right: the section, its concepts, and for each '
           'concept the idea in one line, the key points, the analogy (**A**), the common mistake (**!**), how often '
           'the exam asks it, and where to read more. Use it to revise before a test, or to find where something was '
           'explained.', '',
           '**Before you start**, from earlier chapters: RAM keeps data while a program runs (Chapter 1, section 1.6) · '
           'an interpreter runs one statement at a time (Chapter 2, section 2.4) · every character is stored as a code, '
           'Unicode (Chapter 4, section 4.5) · a program is an algorithm written in a language (Chapter 5, section 5.1).',
           '']
    for sec, title, cs in S:
        out.append(f'## {sec} {title}')
        out.append('')
        out.append(f'<div class="cm-map"><div class="cm-section">{sec}<br>{escape(title)}</div><div class="cm-list">'
                   + ''.join(concept_html(*c, sec) for c in cs) + '</div></div>')
        out.append('')
    PAGE.write_text('\n'.join(out), encoding='utf-8')
    print('wrote', PAGE.relative_to(REPO), f'({len(here)} concepts, links checked)')


if __name__ == '__main__':
    build()
