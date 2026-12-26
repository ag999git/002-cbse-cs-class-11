"""Chapter 21's own pages (Part D step 5): the start page, the file template, For teachers, the menu,
and the viva cards' row in the flashcards hub.

Run: py -3.12 -X utf8 tools/ch21_pages.py
The template files are made by 01-all-chapters-of-cbse-11/ch21-practical-file/tools/file_template_v1.py.
"""
import csv
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT / 'book'
PROJ = ROOT.parents[1]
SRC = PROJ / '01-all-chapters-of-cbse-11' / 'ch21-practical-file' / 'online'
CH = BOOK / 'practical' / '021-practical-file'
ASSETS = BOOK / 'assets' / 'practical'

TPL = [('practical-file-template-v2.docx', 'practical-file-template.docx'),
       ('practical-file-template-v2.pdf', 'practical-file-template.pdf')]

INDEX = """# Practical File

*Chapter 21 · The online pages of the practical file, the report file of 7 marks and the lab test of 12 marks. Each page below is promised by an "Online for" paragraph of the printed chapter.*

| Page | What it is | When to use it |
|---|---|---|
| [The practical workbook](workbook/index.md) | One page for each of 35 programs: the 22 of the syllabus list, 8 more from the chapters and 5 case programs. Each page has the aim, three inputs to test with, where the book works it, a hint that never gives the program, and boxes for the parts of an entry. **Print my file** makes your file as a PDF. | From the start of the year: one program a week, as you finish its chapter |
| [Predict, then run](predict/index.md) | For each Python chapter (6 to 16), 12 short programs the book does not print: predict the output, run it, compare | After each chapter, before its programs of the list |
| [The file template](file-template.md) | A cover, a certificate page, how to use it, an index naming the 22 programs, and a blank entry with the parts A to H (Part E with indent ticks), as a PDF and as a Word file | At the start of the year, before your first entry, if your school wants the file handwritten |
| [For teachers](for-teachers.md) | What the workbook is, what it keeps, what the printed file holds and how to check it | For your teacher; show it if they ask how the file was made |

**Also in Part D.** [The project guide](../022-project-guide/index.md) (Chapter 22) and [the viva question bank](../023-viva-question-bank/index.md) (Chapter 23).
"""

TEMPLATE = """# The file template

*Chapter 21 · Section 21.5 · Blank pages for the report file, the same pages that **Print my file** in the [practical workbook](workbook/index.md) makes from what you type.*

**What is in it (8 A4 pages).**

- **Page 1, a cover**: your name, class and section, roll number, school and session.
- **Page 2, a certificate page**, with lines for your teacher's and the examiner's signatures.
- **Page 3, how to use the template**: the three ways to make your file, by hand, on the computer, or with the practical workbook.
- **Pages 4 and 5, the index**, with the columns of Table 21.5 (S. No., Program, Page, Date, Remark, Teacher's sign): rows 1 to 22 name the programs of the syllabus list, rows 23 to 35 are for the other programs your teacher sets.
- **Pages 6 to 8, one blank entry**, for one program: parts A to D (the program's number, title and date; the aim; the input and output; the steps) on page 6; part E, the program, on page 7; parts F to H (the output of real runs; what you learnt; the teacher's remark and sign) on page 8.

**Part E shows the indent.** On the printed pages each line of Part E has small ticks below it, with a long tick after every four: a line inside a block starts at a long tick, one for each level (4 spaces), and a box at the top of the page shows a three-line example.

**Download.**

- [The template as a PDF](../../assets/practical/practical-file-template.pdf): print it and fill it in by hand. Print pages 1 to 5 once, and pages 6 to 8 once for each program.
- [The template as a Word file](../../assets/practical/practical-file-template.docx): fill it in on the computer. For each new program copy pages 6 to 8 to the end of the file. Part E has plain lines here: type the program in the font Consolas, with 4 spaces for each indent.

**Before you start.** Ask your teacher which form your school wants: handwritten or printed, with or without a certificate page. The template changes nothing in what each part holds: section 21.4 of the book shows one entry in full, and Table 21.4 says what each part holds and why the teacher looks for it.
"""

TEACHERS = """# For teachers

*Chapter 21 · How the practical file of this book is made online, so that you can judge a file a student brings.*

**What the workbook is.** The [practical workbook](workbook/index.md) is a set of web pages, one for each of 35 programs: the 22 programs of the Suggested Practical List of the CBSE syllabus 2026–27, in its own words, 8 more from the chapters of the book, and 5 case programs (one set of data with several small tasks). Each page gives the aim, three inputs to test the program with (a normal, a boundary and a wrong one), where the book works the program, and a hint. **No page gives the program**: the hints say what to think about, never the code. On the case pages the expected output values are behind a box the student opens after running the program; the program itself is not shown.

**What it keeps, and where.** What a student types is saved in that student's own browser only (the browser's local storage), as it is typed. There is no sign-in, no form and no server: nothing is sent to any website, and neither the author nor anyone else can see it. A student who changes computer moves the work with **Export my work** and **Import** (a small file, my-practical-file.json). Clearing the browser's site data deletes it.

**What the printed file holds.** **Print my file** asks the student's name, class, section, roll number, school and session, then makes:

1. a cover;
2. a certificate page (left out if the student unticks it, when the school gives its own), with lines for your signature and the examiner's;
3. an index with the columns S. No., Program, Page, Date, Remark, Teacher's sign (the student writes each entry's first page in by hand);
4. one entry for each program the student wrote, each on a new page, with the parts A to H of section 21.4 of the book: A the number, title and date; B the aim in the student's words; C the input and output; D the steps; E the program; F the output of real runs; G what the student learnt; H an empty box for your remark and sign.

Only what the student typed is printed: no hint, no test inputs and no text of the book appear in the file. The browser saves it as a PDF or prints it.

**How you can check it.**

- **Ask for a run.** The output in part F was typed by the student; ask them to run the program in front of you on one of the test inputs of its page, and on one of your own.
- **Ask about a line.** The book tells students to copy nothing they cannot explain (section 21.1); the viva questions of Chapter 23 start from the file in the same way.
- **Compare with the book.** The workbook's page for each program names the section and page of the book that works it; a program copied from there is easy to see.
- **The handwritten file.** If your school wants it handwritten, students can use the [file template](file-template.md) (Word and PDF) and use the workbook only to plan and test.

**The other online pages of Part D.** [Predict, then run](predict/index.md) (12 short programs for each Python chapter), [the project guide](../022-project-guide/index.md) with a worked project and a model report, and [the viva question bank](../023-viva-question-bank/index.md) with its flashcards.
"""

PAGES = """title: "Practical File"
nav:
  - index.md
  - workbook
  - predict
  - file-template.md
  - for-teachers.md
"""


def hub_row():
    hub = BOOK / 'flashcards' / 'README.md'
    csvf = BOOK / 'flashcards' / 'ch23-viva.csv'
    with open(csvf, encoding='utf-8-sig', newline='') as f:
        n = sum(1 for _ in csv.reader(f))
    row = (f'| 23 Viva Question Bank | [{n} flashcards](../practical/023-viva-question-bank/flashcards.md)'
           f' | [ch23-viva.csv](ch23-viva.csv) |')
    t = hub.read_text(encoding='utf-8')
    t = re.sub(r'^\| 23 Viva Question Bank .*\n', '', t, flags=re.M)
    anchor = re.search(r'^\| 20 E-waste.*\n', t, re.M)
    assert anchor, 'Chapter 20 row not found'
    t = t[:anchor.end()] + row + '\n' + t[anchor.end():]
    hub.write_text(t, encoding='utf-8')
    return n


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    for a, b in TPL:
        shutil.copyfile(SRC / a, ASSETS / b)
    pages = {'index.md': INDEX, 'file-template.md': TEMPLATE, 'for-teachers.md': TEACHERS, '.pages': PAGES}
    for name, text in pages.items():
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), name
        assert not re.search(r'\((?:BM|PD|FM|O-|W)\d', text), name
        assert '@' not in text, name
        (CH / name).write_text(text, encoding='utf-8')
    # every relative link on the three pages exists
    for name in ('index.md', 'file-template.md', 'for-teachers.md'):
        for link in re.findall(r'\]\(([^)#]+)\)', pages[name]):
            assert (CH / link).resolve().exists(), (name, link)
    n = hub_row()
    print(f'3 pages, the menu, 2 template files; hub row with {n} viva cards')


if __name__ == '__main__':
    main()
