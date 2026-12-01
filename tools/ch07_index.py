"""Chapter 7 index page (QR 0701; online plan ch07-online-plan-v9-1.md, O1; no colour pictures, O7).
Lists every online page of the chapter with its label and the section of the book, checks that each linked file
exists, and shows the opening map of the printed chapter (the same picture as the whole-map page).
Run from the repository root:  python tools/ch07_index.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07'

PAGES = [  # (file, title, label, section)
    ('revise-chapter-map.md', 'The whole chapter map', 'Revise', 'page 1'),
    # v12 of the chapter (30 Nov 2026): one page per section, each opened by the section's QR code
    ('more-7-1-functions.md', 'Online for 7.1: functions', 'More', '7.1'),
    ('more-7-3-numbers.md', 'Online for 7.3: numbers', 'More', '7.3'),
    ('more-7-5-collections.md', 'Online for 7.5: collections', 'More', '7.5'),
    ('more-7-6-mutable.md', 'Online for 7.6: mutable and immutable types', 'More', '7.6'),
    ('more-7-9-conversion.md', 'Online for 7.9: type conversion', 'More', '7.9'),
    ('practise-and-revise.md', 'Practise and revise', 'Practice', 'end of the chapter'),
    ('helps-why-0-1-plus-0-2.md', 'Why 0.1 + 0.2 is not 0.3', 'Helps you understand', '7.3'),
    ('sometimes-asked-big-ints-big-floats.md', 'Big ints and big floats', 'Sometimes asked', '7.3'),
    ('sometimes-asked-complex-numbers.md', 'Complex numbers: .real, .imag, complex()', 'Sometimes asked', '7.3'),
    ('compare-types-in-java-and-javascript.md', 'Types in Python, Java and JavaScript', 'Compare', '7.3, 7.4, 7.6'),
    ('beyond-sets.md', 'Sets', 'Beyond syllabus', '7.5'),
    ('explained-two-names-one-list.md', 'Two names, one list', 'Explained', '7.6'),
    ('see-it-type-detective.md', 'Type detective', 'See it', '7.9'),
    ('sometimes-asked-more-conversions.md', 'More conversions: int() with a base, chr(), ord(), eval()', 'Sometimes asked', '7.9'),
    # 1 Dec 2026: section 7.10 (complete programs) and its pages moved to Chapter 8, section 8.8
    ('../008-ch08-operators-and-expressions/more-8-8-programs.md', 'Complete programs (now Chapter 8, section 8.8)', 'Moved', 'Chapter 8'),
    ('practice-colab-notebook.md', 'Colab notebook', 'Practice', 'the whole chapter'),
    ('questions/index.md', 'About 300 questions with answers, by type', 'Practice', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 7 cheat sheet (printable A4)', 'Revise', 'the whole chapter'),
    # 1 Dec 2026, after the benchmark of book v14 (tools/ch07_more.py)
    ('before-chapter-10-sep-and-end.md', 'print() with sep and end (before Chapter 10)', 'Sometimes asked', '7.7'),
    ('homework-sheets.md', 'Homework sheets (questions without answers)', 'Practice', 'the whole chapter'),
    ('homework-answer-key.md', 'Answer key to the homework sheets', 'Practice', 'the whole chapter'),
]

# O5 (1 Dec 2026): NCERT Class XI chapter 5 (sections read from kecs105) and where this book teaches each
NCERT = [
    ('5.6 Everything is an object (`id()`)', 'Chapter 6, section 6.7; the `id()` test in 7.6'),
    ('5.7 Data types', '7.2 (why types; `type()`)'),
    ('5.7.1 Number (int, float, complex; bool)', '7.3; `bool` in 7.4'),
    ('5.7.2 Sequence (string, list, tuple)', '7.5 (a first look; Chapters 12 to 14 in full)'),
    ('5.7.3 Set', 'Online only (not in the syllabus): the 7.5 page'),
    ('5.7.4 None', '7.4'),
    ('5.7.5 Mapping (dictionary)', '7.5 (a first look; Chapter 15 in full)'),
    ('5.7.6 Mutable and immutable data types', '7.6'),
    ('5.7.7 Deciding usage of data types', '7.5, the table of the four collections ("Choose it when")'),
    ('5.11 Input and output', '7.7 `print()`, 7.8 `input()`; `sep` and `end` in Chapter 10 (online now: this chapter\'s page)'),
    ('5.12.1 Explicit conversion', '7.9'),
    ('5.12.2 Implicit conversion', 'Named in 7.9; taught in Chapter 8 with the operators'),
    ('(not a section in NCERT) Calling a function', '7.1, first, because every section uses `type()`, `print()`, `input()`'),
    ('(examples throughout NCERT) Complete programs', 'Chapter 8, section 8.8: six programs with steps (after the operators)'),
]


def main():
    pic = max(IMG.glob('c07-map-open-v*.png'), key=lambda p: int(p.stem.split('-v')[-1]))
    t = ('# Chapter 7: Data Types, Input and Output\n\nThe online pages of Chapter 7 of *Computer Science with Python, '
         'CBSE Class XI*. The label under each QR code in the printed book says what you will find:\n\n'
         '- **More** ("Online for 7.3" and so on): everything online for one section of the book, on one page;\n'
         '- **Helps you understand**, **Explained**: more explanation of a topic of the book;\n'
         '- **See it**: interactive: type a value and watch what Python makes of it;\n'
         '- **Sometimes asked**: beyond the syllabus wording, but set now and then in school papers;\n'
         '- **Compare**: the same programs in another language, in words in the book and run here;\n'
         '- **Beyond syllabus**: for the curious;\n'
         '- **Practice**, **Revise**: programs, a notebook, questions with answers, the cheat sheet, flashcards and the '
         'glossary.\n\n| Page | Label | Section of the book |\n|---|---|---|\n')
    for f, title, label, sec in PAGES:
        assert (D / f).exists(), f
        t += f'| [{title}]({f}) | {label} | {sec} |\n'
    assert (D / 'flashcards.md').exists() and (D / 'glossary.md').exists()
    t += '| [Flashcards](flashcards.md) and [glossary](glossary.md) | Revise | the whole chapter |\n'
    t += ('\nEvery output, error message and answer on these pages was made by running Python; the Type detective was '
          'tested against Python itself on more than 2,500 values.\n\n'
          '## For teachers: this chapter in NCERT\'s order\n\nThe book teaches functions first and gives a first look at '
          'all the collections, so its order differs from NCERT\'s chapter 5. This table shows where each NCERT section '
          'is taught.\n\n| NCERT Class XI, chapter 5 | In this book |\n|---|---|\n'
          + ''.join(f'| {a} | {b} |\n' for a, b in NCERT) +
          '\n## The chapter at a glance\n\n'
          f'![The opening map of Chapter 7](../../assets/images/ch07/{pic.name}){{ width="720" }}\n')
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md:', len(PAGES) + 1, 'rows')


if __name__ == '__main__':
    main()
