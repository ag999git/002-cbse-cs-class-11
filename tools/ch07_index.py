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
    ('more-7-10-programs.md', 'Online for 7.10: complete programs', 'More', '7.10'),
    ('practise-and-revise.md', 'Practise and revise', 'Practice', 'end of the chapter'),
    ('helps-why-0-1-plus-0-2.md', 'Why 0.1 + 0.2 is not 0.3', 'Helps you understand', '7.3'),
    ('sometimes-asked-big-ints-big-floats.md', 'Big ints and big floats', 'Sometimes asked', '7.3'),
    ('sometimes-asked-complex-numbers.md', 'Complex numbers: .real, .imag, complex()', 'Sometimes asked', '7.3'),
    ('compare-types-in-java-and-javascript.md', 'Types in Python, Java and JavaScript', 'Compare', '7.3, 7.4, 7.6'),
    ('beyond-sets.md', 'Sets', 'Beyond syllabus', '7.5'),
    ('explained-two-names-one-list.md', 'Two names, one list', 'Explained', '7.6'),
    ('see-it-type-detective.md', 'Type detective', 'See it', '7.9'),
    ('sometimes-asked-more-conversions.md', 'More conversions: int() with a base, chr(), ord(), eval()', 'Sometimes asked', '7.9'),
    ('practice-ten-more-programs.md', 'Ten more programs', 'Practice', '7.10'),
    ('practice-colab-notebook.md', 'Colab notebook', 'Practice', 'the whole chapter'),
    ('questions/index.md', 'About 300 questions with answers, by type', 'Practice', 'the whole chapter'),
    ('revise-cheat-sheet.md', 'Chapter 7 cheat sheet (printable A4)', 'Revise', 'the whole chapter'),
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
          'tested against Python itself on more than 2,500 values.\n\n## The chapter at a glance\n\n'
          f'![The opening map of Chapter 7](../../assets/images/ch07/{pic.name}){{ width="720" }}\n')
    (D / 'index.md').write_text(t, encoding='utf-8')
    print('wrote index.md:', len(PAGES) + 1, 'rows')


if __name__ == '__main__':
    main()
