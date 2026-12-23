"""Chapter 6 online pages for the printed v17 (19 Dec 2026; Anurag: "exam byte look approved, all website decisions
approved, build the pages"; plan 01-all-chapters-of-cbse-11/ch06-getting-started-with-python/ch06-online-plan-v17-1.md,
O-A, O-B, O-G, O-I; model tools/ch05_sections.py):
  more-6-1 ... more-6-8    one page per section, opened by the section's printed code (0602, 0605, 0609, 0612, 0613,
                           0616, 0617, 0619). Each keeps every promise of the printed "Online for 6.x" paragraph
                           (rule 6.43), item by item with its label, links every older page of its section, shows the
                           section's new drawing of v17, links the flowcharts of the section's programs, and holds the
                           section's Exam Byte;
  revise-exam-bytes.md     every Exam Byte of the chapter on one page;
  revise-online.md         the cheat sheet, flashcards, glossary, the whole map, Exam Bytes (printed 0621);
  index.md                 every page, section by section (the printed 0601 paragraph says so).
Run after tools/ch06_flow.py.  Run from the repository:  py -3.12 -X utf8 tools/ch06_sections.py"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch06_flow as FL  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
PROJECT = REPO.parent.parent
CHAP = PROJECT / '01-all-chapters-of-cbse-11' / 'ch06-getting-started-with-python'
CH = REPO / 'book' / 'unit-2' / '006-ch06-getting-started-with-python'
IMG = REPO / 'book' / 'assets' / 'images' / 'ch06'
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + str(msg))
    N_OK += 1


def write(name, text):
    ok('\t' not in text and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), 'control characters in ' + name)
    ok(not re.search(r'\b(BM|D|K|L|R|N|M|C|V|P|G|O)\d+\b', text), 'an internal code in ' + name)
    ok(not re.search(r'\b(WhatsApp|Telegram|Instagram|ChatGPT|Gemini|Copilot)\b', text), 'a company name in ' + name)
    for link in re.findall(r'\]\(([^)#]+\.md)', text):
        ok((CH / link).resolve().exists(), f'{name}: link {link}')
    for img in re.findall(r'\]\((\.\./\.\./assets/images/[^)]+)\)', text):
        ok((CH / img).resolve().exists(), f'{name}: picture {img}')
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
    for f in (REPO / 'book' / 'get-started').glob('*.md'):
        first = next(x for x in f.read_text(encoding='utf-8').splitlines() if x.startswith('# '))
        TITLE['../../get-started/' + f.name] = first[2:]


def table(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for link, what in rows:
        ok((CH / link.split('#')[0]).resolve().exists(), link)
        t += f'| [{TITLE[link.split("#")[0]]}]({link}) | {what} |\n'
    return t


def head(sec, title, book, adds):
    return f'# Online for {sec}: {title}\n\n*Chapter 6 · section {sec}. {book} This page {adds}*\n\n'


# --------------------------------------------------------------- the nine drawings of v17 (V1-V9), on their pages
DRAW = {'6.1': [('c06-v5-features.png', 'The features of Python at a glance', 680)],
        '6.3': [('c06-v3-error-parts.png', 'Reading an error message: where, what and why', 420)],
        '6.4': [('c06-v9-read-line.png', 'How Python reads a line: characters, tokens, kinds, run', 680)],
        '6.5': [('c06-v4-names.png', 'Keywords, built-in names and your own names', 680)],
        '6.6': [('c06-v1-anatomy.png', 'Anatomy of a program: every part has a name', 680)],
        '6.7': [('c06-v2-typing-grid.png', 'The two questions about types: when they are checked (static or dynamic) '
                 'and whether they are mixed quietly (strong or weak)', 420),
                ('c06-v6-balance.png', '= in mathematics is a balance; = in Python is an arrow from right to left', 420),
                ('c06-v7-glasses-v2.png', 'The swap as three glasses: x, y and an empty t; each pour is one line of '
                 'the program', 680)],
        '6.8': [('c06-v8-comments.png', 'Three kinds of comment on one program', 680)]}


def drawings(sec):
    t = f'\n## The drawing{"s" if len(DRAW[sec]) > 1 else ""} of section {sec}\n\n'
    for f, alt, px in DRAW[sec]:
        src = CHAP / 'images' / f
        ok(src.exists(), f)
        shutil.copyfile(src, IMG / f)
        t += f'![{alt}](../../assets/images/ch06/{f}){{ width="{px}" }}\n\n*{alt}.*\n\n'
    return t


# --------------------------------------------------------------- the Exam Bytes (look approved 19 Dec)
BYTES = {'6.5': ('Identifiers: where the marks are',
                 'In "identify the valid identifiers", write the reason beside every invalid name ("begins with a '
                 'digit", "a keyword"): the reason earns the mark, not the list. Two names that surprise: `_` alone '
                 'is a valid name, and so is `NONE`, because only `None` is a keyword.'),
         '6.7': ('Which error comes first?',
                 'A `SyntaxError` means Python cannot read a line, so it stops **before running anything**: not even '
                 'line 1 prints. A `NameError` or `TypeError` comes only when the faulty line runs, so every line '
                 'before it has already printed. In a "find the errors" question, name the syntax errors first.'),
         '6.8': ('A `#` inside quotes is not a comment',
                 '`print("#5")  # 5` prints `#5`. The first `#` is inside a string, so it is text; only the second '
                 '`#`, outside the quotes, starts a comment.')}


def check_bytes():
    import keyword
    ok('_'.isidentifier() and 'NONE'.isidentifier() and not keyword.iskeyword('NONE') and keyword.iskeyword('None'))
    r = FL.run('print("line 1")\nprint("Hi"')
    ok(r['syntax'] and r['output'] == '', 'a SyntaxError prints nothing')
    r = FL.run('print("line 1")\nprint(total)')
    ok(r['error'].startswith('NameError') and r['output'] == 'line 1\n', 'a NameError after line 1')
    r = FL.run('print("#5")  # 5')
    ok(r['output'] == '#5\n')
    sample = (CHAP / 'ch06-exam-byte-sample-v17-1.md').read_text(encoding='utf-8')
    for name, (title, text) in BYTES.items():
        stop = '' if title.endswith('?') else '.'
        ok(f'**{title}{stop}** {text}' in sample, f'byte {title} as printed')


def byte(sec):
    title, text = BYTES[sec]
    return (f'\n!!! tip "Exam Byte: {title.replace("`", "")}"\n\n    {text}\n\n    *The same Exam Byte is printed in '
            f'section {sec} of the book.*\n')


# --------------------------------------------------------------- the flowcharts of each section's programs
PROGS = []


def flows(sec):
    mine = [(n, p) for n, p in enumerate(PROGS, 1) if p['sec'] == sec]
    if not mine:
        return ''
    t = (f'\n## The flowcharts of the programs of section {sec}\n\nEvery program printed in section {sec}, drawn as a '
         f'flowchart whose boxes carry the program\'s line numbers, with what Python does at each line:\n\n')
    for n, p in mine:
        t += f'- [{p["title"]}]({FL.PAGE}#p{n:02d})\n'
    return t


def items(rows):
    """The printed promise, item by item: (label, what) -> a list."""
    return ''.join(f'- *{lab}:* {what}\n' for lab, what in rows) + '\n'


# ================================================================= the eight section pages
def s61():
    t = head('6.1', 'meet Python',
             'The book explains what a programming language is, how an interpreter differs from a compiler, the '
             'features of Python and how it compares with C, C++ and Java.',
             'links Python\'s story and versions, and its limits.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Exam (★)', 'the story of Python, from Guido van Rossum\'s holiday project to Python 3 today, and why '
                 'a Python 2 line such as `print "Hi"` fails now: [Python\'s story and versions]'
                 '(helps-story-and-versions.md).'),
                ('Beyond the syllabus', 'where Python is slow, and why programmers use it anyway: '
                 '[Python\'s limits](helps-python-limits.md).')])
    ok('print "Hi"' in body('helps-story-and-versions.md') and 'Slower than C' in body('helps-python-limits.md'))
    t += table([('helps-story-and-versions.md', '*Exam (★):* who developed Python and when, Python 2 and Python 3, '
                 'and what changed between them (`print` became a function)'),
                ('helps-python-limits.md', '*Beyond the syllabus:* the limits of Python (slower than C or C++ for heavy '
                 'calculation, fewer libraries for some jobs, not easy to convert), why each exists, and why it rarely '
                 'matters at school')])
    t += ('\n*Remember for the exam:* the features of Python to write in an answer are all **printed** in section 6.1 '
          '(free and open source, high-level, interpreted, simple syntax, large standard library, indentation marks '
          'blocks, case-sensitive, used everywhere). These pages add the story behind them.\n')
    t += drawings('6.1')
    write('more-6-1-meet-python.md', t)


def s62():
    gs = '../../get-started/'
    t = head('6.2', 'your Python workshop',
             'The book names the places where you can write Python (IDLE, VS Code, Jupyter, Google Colab) and '
             'explains why an IDE helps.',
             'links the website\'s Get started section, step by step, and the good-practice page on AI assistants.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Setup', 'installing Python on Windows step by step, with pictures: '
                 f'[Install Python on Windows]({gs}install-python.md).'),
                ('Setup', f'first programs in IDLE, VS Code, Jupyter and Google Colab: [IDLE]({gs}first-program-in-idle.md)'
                 f' · [VS Code]({gs}vs-code.md) · [Jupyter]({gs}jupyter.md) · [Google Colab]({gs}google-colab.md).'),
                ('Setup', f'where your code runs: [Where does my code run?]({gs}where-does-my-code-run.md).'),
                ('Setup', f'what to do when something goes wrong: [When things go wrong]({gs}when-things-go-wrong.md).'),
                ('Good practice', 'using an AI assistant without losing the learning: '
                 '[AI assistants: learn first](good-practice-ai-assistants.md).')])
    t += table([(gs + 'index.md', '*Setup:* which tool to choose, and the order to set them up in'),
                (gs + 'install-python.md', '*Setup:* every step of the installer, each with its picture, and the '
                 'mistakes to avoid (the "Add to PATH" box)'),
                (gs + 'first-program-in-idle.md', '*Setup:* the shell, a new file, save, run with F5'),
                (gs + 'vs-code.md', '*Setup:* install, the Python extension, a folder, run'),
                (gs + 'jupyter.md', '*Setup:* install and open a notebook; cells and their outputs'),
                (gs + 'google-colab.md', '*Setup:* Python in a browser, with nothing to install'),
                (gs + 'where-does-my-code-run.md', '*Setup:* on your computer or on a computer far away (the cloud)'),
                (gs + 'when-things-go-wrong.md', '*Setup:* the problems beginners meet, each with its cure'),
                ('set-up-python.md', '*Setup:* a short guide to the Get started pages, from this chapter'),
                ('good-practice-ai-assistants.md', '*Good practice:* what an AI assistant is good for, what it gets '
                 'wrong, and how to use it so that you still learn')])
    t += ('\n*None of this page is asked in the exam.* Scan it before you install Python at home, or when IDLE will not '
          'start.\n')
    write('more-6-2-your-python-workshop.md', t)


def s63():
    t = head('6.3', 'your first program and the two modes',
             'The book explains interactive mode (the shell) and script mode (a program in a file), when to use each, '
             'and what Python does when it finds a mistake.',
             'links twelve programs run both ways, error messages of several lines, statements over several lines, '
             'and the four notebooks of the chapter.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Exam (★★)', 'twelve short programs run both ways, in the shell and as a script, so you can see what '
                 'each mode shows: [Interactive or script?](see-it-interactive-or-script.md).'),
                ('Sometimes asked', 'how to read an error message of several lines: '
                 '[Reading an error message](explained-reading-an-error-message.md).'),
                ('Sometimes asked', 'statements over several lines, with brackets and with `\\`: '
                 '[Statements over several lines](helps-statements-over-several-lines.md).'),
                ('Practice', 'four Colab notebooks for this chapter, which run in a browser: '
                 '[Four Colab notebooks](practice-colab-notebooks.md).')])
    ok(body('see-it-interactive-or-script.md').count('<option value=') == 12, 'twelve programs')
    ok(body('practice-colab-notebooks.md').count('colab.research.google.com') >= 4, 'four notebooks')
    t += table([('see-it-interactive-or-script.md', '*See it · Exam (★★):* choose a program, type it into the shell '
                 'one line at a time, then run it as a script: the shell shows the value of a bare expression, the '
                 'script only what you print'),
                ('explained-reading-an-error-message.md', '*Explained · Sometimes asked:* a whole error message part by '
                 'part, and the eight errors beginners meet first'),
                ('helps-statements-over-several-lines.md', '*Sometimes asked:* physical and logical lines, a statement '
                 'continued inside brackets or after `\\`, and why `;` is poor style'),
                ('practice-colab-notebooks.md', '*Practice:* four notebooks: first steps, a tokens lab, names and '
                 'objects, and practice with self-checks')])
    t += drawings('6.3')
    t += flows('6.3')
    write('more-6-3-first-program-and-two-modes.md', t)


def s64():
    t = head('6.4', "Python's alphabet",
             'The book explains the character set and the five kinds of token: keywords, identifiers, literals, '
             'operators and punctuators.',
             'links the token explorer.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Exam (★★)', 'the token explorer: type any line of Python and see it cut into tokens, each with its '
                 'kind, exactly as Python cuts it: [Token explorer](see-it-token-explorer.md).')])
    t += table([('see-it-token-explorer.md', '*See it · Exam (★★):* type a line and press the button; every token is '
                 'shown with its kind. Tested against Python\'s own tokenizer on 2,010 lines')])
    t += ('\n*Practise this before a test:* "how many tokens are in this line?" is the commonest question of this '
          'section. Count with the explorer, then check that you cut the line the same way.\n')
    t += drawings('6.4')
    t += flows('6.4')
    write('more-6-4-character-set-and-tokens.md', t)


def s65():
    t = head('6.5', 'keywords and identifiers',
             'The book lists the 35 keywords by purpose and the rules for an identifier, with the reason for each '
             'rule.',
             'links the identifier checker, all 35 keywords with examples, and the PEP 8 conventions for names.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Exam (★★)', 'the identifier checker: type a name, and Python\'s own rules say whether it is valid, '
                 'and why not: [Identifier checker](see-it-identifier-checker.md).'),
                ('Exam (★★)', 'all 35 keywords, each with a one-line example and the chapter that teaches it: '
                 '[All 35 keywords](helps-all-35-keywords.md).'),
                ('Good practice', 'PEP 8\'s conventions for names, each with a good and a poor example: '
                 '[PEP 8 for Class XI](good-practice-pep8-and-peps.md).')])
    ok(body('helps-all-35-keywords.md').count('\n| `') >= 35, '35 keyword rows')
    t += table([('see-it-identifier-checker.md', '*See it · Exam (★★):* the checker (tested on 5,007 names against '
                 'Python), and the difference between a variable and an identifier'),
                ('helps-all-35-keywords.md', '*Exam (★★):* each keyword with what it does, a tiny example and the '
                 'chapter where you meet it'),
                ('good-practice-pep8-and-peps.md', '*Good practice:* fifteen conventions with a poor and a good example '
                 'each, and what a PEP is')])
    t += byte('6.5')
    t += drawings('6.5')
    t += flows('6.5')
    write('more-6-5-keywords-and-identifiers.md', t)


def s66():
    t = head('6.6', 'literals, operators and punctuators',
             'The book explains each kind of literal, operators and operands, and punctuators, and looks closely at '
             'literals: numbers in other bases, the exponent form, and `1,234`.',
             'links thirty literals to judge, each decided by Python itself.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Sometimes asked', 'thirty literals to judge valid or invalid, each decided by Python itself, with '
                 'numbers in binary, octal and hexadecimal and in the exponent form: '
                 '[Literals up close](sometimes-asked-literals-up-close.md#30-drills-valid-or-invalid-what-type).')])
    lit = body('sometimes-asked-literals-up-close.md')
    ok('## 30 drills: valid or invalid? what type?' in lit and 'hexadecimal' in lit and '`e`' in lit)
    t += table([('sometimes-asked-literals-up-close.md', '*Sometimes asked:* escape sequences, the size of a string, '
                 'numbers written other ways (`0b`, `0o`, `0x`, `e`, `_`) and the 30 drills')])
    t += '\n*Operators are taught fully in Chapter 8;* this section only names them.\n'
    t += drawings('6.6')
    t += flows('6.6')
    write('more-6-6-literals-operators-punctuators.md', t)


def s67():
    t = head('6.7', 'variables, L-value and R-value',
             'The book explains an object, assignment one line at a time, static and dynamic typing, strong typing, '
             'L-value and R-value, and multiple assignment.',
             'links names and objects drawn line by line, 25 tricky assignments, and two comparisons with Java and '
             'JavaScript.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Exam (★★)', 'names and objects, drawn line by line for ten short programs, with `id()` and `type()` '
                 'after every line: [Names and objects, step by step](see-it-names-and-objects.md).'),
                ('Exam (★★)', '25 tricky assignments to predict, with several names on the left and `None`: '
                 '[Tricky assignments and None](practice-tricky-assignments-and-none.md).'),
                ('Beyond the syllabus', 'the four lines of this section written in Java, with the compiler\'s own '
                 'messages: [Python and Java, step by step](compare-python-and-java.md).'),
                ('Beyond the syllabus', 'strong and weak typing in Python and JavaScript, side by side: '
                 '[Strong and weak typing](compare-strong-and-weak-typing.md).')])
    ok(body('see-it-names-and-objects.md').count('<option value=') == 10, 'ten programs')
    t += table([('see-it-names-and-objects.md', '*See it · Exam (★★):* choose a program, press Next line, and see '
                 'every name (tag) and the object it points to'),
                ('practice-tricky-assignments-and-none.md', '*Practice · Exam (★★):* the one rule (the whole right side '
                 'first) and 25 assignments to predict, every output made by Python'),
                ('compare-python-and-java.md', '*Beyond the syllabus:* the same program in Java: declared types, and '
                 'the error Java gives where Python moves the tag'),
                ('compare-strong-and-weak-typing.md', '*Beyond the syllabus:* `"5" + 3` in Python (an error) and in '
                 'JavaScript (`"53"`)')])
    t += byte('6.7')
    t += drawings('6.7')
    t += flows('6.7')
    write('more-6-7-variables-l-value-r-value.md', t)


def s68():
    t = head('6.8', 'comments',
             'The book explains single-line and inline comments, notes over several lines, and the comments that '
             'help.',
             'links notes for people on real programs.')
    t += '**What the printed code promised, and where it is:**\n\n'
    t += items([('Good practice', 'notes for people: comments that help and comments that do not, on real programs, '
                 'and how a note at the top tells a user what the program does: '
                 '[Notes for people](good-practice-notes-for-people.md).')])
    ok('docstring' in body('good-practice-notes-for-people.md'))
    t += table([('good-practice-notes-for-people.md', '*Good practice:* comments that help, comments that only repeat '
                 'the code, the note at the top of a program (its docstring), and triple quotes kept as a string')])
    t += ('\n*Why it matters:* in the lab test, documentation earns 20% of the marks of the program. Write the note at '
          'the top of every program of your practical file.\n')
    t += byte('6.8')
    t += drawings('6.8')
    t += flows('6.8')
    write('more-6-8-comments.md', t)


# ================================================================= revise
def exam_bytes():
    # 23 Dec 2026: the page is now made from the printed v50 by the shared tools/exam_bytes_v50.py (website plan
    # website-update-for-v50-plan-v1.md, W1 and W2 approved); the code below made the page of the earlier version.
    import exam_bytes_v50
    return exam_bytes_v50.build(6)
    t = ('# Revise: Exam Bytes of Chapter 6\n\n*Chapter 6 · Revise. The book prints short exam tips in boxes marked '
         '**Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*\n\n')
    for sec, (title, text) in BYTES.items():
        t += f'## Section {sec}: {title}\n\n{text}\n\n'
    write('revise-exam-bytes.md', t)


def revise():
    t = ('# Revise online: cheat sheet, flashcards, glossary, the whole map\n\n*Chapter 6 · Revise. Use these the day '
         'before a test, and again a week later. Every term is also in the book glossary at the end of the book.*\n\n')
    t += table([('revise-cheat-sheet.md', 'The chapter on one printable A4 page; every example on it was run in Python'),
                ('flashcards.md', 'Every term of the chapter on a card: say the meaning aloud, then turn it over'),
                ('glossary.md', 'Every term of the chapter, in alphabetical order, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map, section by section, with the key points of every '
                 'concept'),
                ('revise-exam-bytes.md', 'The Exam Bytes of the chapter: short tips on where marks are won or lost'),
                ('questions/index.md', 'About 300 more questions with answers, by type'),
                (FL.PAGE, 'Every program of the chapter as a flowchart, line by line')])
    write('revise-online.md', t)


def link_questions():
    """The questions index (written by ch06_typed_questions.py) links the flowcharts page; add the line if missing."""
    qi = CH / 'questions' / 'index.md'
    s = qi.read_text(encoding='utf-8')
    line = '- [The flowcharts of every program of the chapter, line by line: 35](../practice-flowcharts-of-the-programs.md)'
    if line not in s:
        anchor = 'More: [Tricky assignments and `None` (25)](../practice-tricky-assignments-and-none.md)'
        ok(anchor in s, 'questions index anchor')
        s = s.replace(anchor, line + '\n\n' + anchor)
        qi.write_text(s, encoding='utf-8', newline='\n')
        print('linked from questions/index.md')


# ================================================================= index
SEC = [('6.1', 'Meet Python', 'more-6-1-meet-python.md', ['helps-story-and-versions.md', 'helps-python-limits.md']),
       ('6.2', 'Your Python workshop', 'more-6-2-your-python-workshop.md',
        ['set-up-python.md', 'good-practice-ai-assistants.md']),
       ('6.3', 'Your first program and the two modes', 'more-6-3-first-program-and-two-modes.md',
        ['see-it-interactive-or-script.md', 'explained-reading-an-error-message.md',
         'helps-statements-over-several-lines.md', 'practice-colab-notebooks.md']),
       ('6.4', "Python's alphabet: the character set and tokens", 'more-6-4-character-set-and-tokens.md',
        ['see-it-token-explorer.md']),
       ('6.5', 'Keywords and identifiers', 'more-6-5-keywords-and-identifiers.md',
        ['see-it-identifier-checker.md', 'helps-all-35-keywords.md', 'good-practice-pep8-and-peps.md']),
       ('6.6', 'Literals, operators and punctuators: a first look', 'more-6-6-literals-operators-punctuators.md',
        ['sometimes-asked-literals-up-close.md']),
       ('6.7', 'Variables, L-value and R-value', 'more-6-7-variables-l-value-r-value.md',
        ['see-it-names-and-objects.md', 'practice-tricky-assignments-and-none.md', 'compare-python-and-java.md',
         'compare-strong-and-weak-typing.md']),
       ('6.8', 'Comments', 'more-6-8-comments.md', ['good-practice-notes-for-people.md'])]


def tag(name):
    if name.startswith('sometimes-'):
        return '<span class="syl-tag syl-tag--sometimes">Sometimes asked</span>'
    if name.startswith('compare-') or name == 'helps-python-limits.md':
        return '<span class="syl-tag syl-tag--further">Beyond the syllabus</span>'
    if name in ('set-up-python.md', 'more-6-2-your-python-workshop.md'):
        return '<span class="syl-tag syl-tag--setup">Setup</span>'
    return '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'


def index():
    t = ('# Chapter 6: Getting Started with Python\n\nThe online pages of Chapter 6 of *Computer Science with Python, '
         'CBSE Class XI*, section by section. The code printed at the end of each section opens its "Online for" '
         'page, which links every page of that section. The tag says whether a page is for the exam; "Good '
         'practice" pages are not asked, but every good programmer follows them.\n\n')
    used = set()
    for sec, title, page, pages in SEC:
        t += f'## {sec} {title}\n\n| Online page | Tag |\n|---|---|\n'
        for p in [page] + pages:
            ok((CH / p).exists(), p)
            t += f'| [{"Online for " + sec if p == page else TITLE[p]}]({p}) | {tag(p)} |\n'
            used.add(p)
        t += '\n'
    end = [('questions/index.md', 'Questions with answers, by type'),
           (FL.PAGE, 'The flowcharts of the programs'),
           ('revise-online.md', 'Revise online: cheat sheet, flashcards, glossary, the whole map'),
           ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)'),
           ('revise-exam-bytes.md', 'Exam Bytes'),
           ('flashcards.md', 'Flashcards'), ('glossary.md', 'Glossary'),
           ('revise-chapter-map.md', 'The whole chapter map')]
    t += '## The whole chapter\n\n| Online page | Tag |\n|---|---|\n'
    for p, name in end:
        ok((CH / p).exists(), p)
        t += f'| [{name}]({p}) | {tag(p)} |\n'
        used.add(p)
    t += ('\nEvery output, error message and answer on these pages was made by running Python, and the interactive '
          'pages were tested against Python itself.\n')
    pages = {f.name for f in CH.glob('*.md')} - {'index.md'}
    ok(pages <= used, 'pages missing from the index: %s' % sorted(pages - used))
    write('index.md', t)


if __name__ == '__main__':
    PROGS.extend(FL.programs())
    check_bytes()
    read_titles()
    s61(); s62(); s63(); s64(); s65(); s66(); s67(); s68()
    exam_bytes()
    read_titles()
    revise()
    read_titles()
    index()
    link_questions()
    print(N_OK, 'checks, 0 wrong')
