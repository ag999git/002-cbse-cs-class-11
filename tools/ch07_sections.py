"""Chapter 7 section pages (30 Nov 2026; chapter v12, ch07-trim-list-v11-1.md D2 and A1-A10).
One QR code per section in the printed chapter: each opens a section page that lists the online pages of that
section and holds, word for word, the asides that v12 moved out of print (taken from the chapter's v11 text, so
nothing is retyped). Also a page for section 7.1 (no code; linked from the index page).
  more-7-1-functions.md        (linked from the index)  the voice assistant, the three kinds of function
  more-7-3-numbers.md          QR 0716
  more-7-5-collections.md      QR 0717
  more-7-6-mutable.md          QR 0718
  more-7-9-conversion.md       QR 0719
  more-7-10-programs.md        QR 0720
  practise-and-revise.md       QR 0721
Run from the repository root:  python tools/ch07_sections.py"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch07'
CH = ROOT.parent.parent / '01-all-chapters-of-cbse-11' / 'ch07-data-types-input-output'
V11 = (CH / 'ch07-data-types-input-output-v11.md').read_text(encoding='utf-8')
checks = 0


def ok(cond, msg=''):
    global checks
    assert cond, msg
    checks += 1


def para(start):
    """A paragraph of the v11 chapter, word for word, without its QR mark."""
    ok(V11.count('\n' + start) == 1, start)
    i = V11.index('\n' + start) + 1
    return re.sub(r'^\{qr:\d+\}\s*', '', V11[i:V11.index('\n', i)])


def block(start, end):
    """Lines of the v11 chapter from `start` up to (not including) `end`."""
    i = V11.index('\n' + start) + 1
    return V11[i:V11.index('\n' + end, i)].rstrip()


def boxed(start):
    """A '> **Title**' box of the v11 chapter as an admonition."""
    i = V11.index('\n' + start) + 1
    lines = []
    for ln in V11[i:].split('\n'):
        if not ln.startswith('>'):
            break
        lines.append(ln[1:].lstrip())
    title = lines[0].strip('*')
    body = '\n'.join('    ' + ln if ln else '' for ln in lines[2:])
    return f'!!! note "{title}"\n\n{body}\n'


def pic(name, alt, width=640):
    shutil.copy(CH / 'images' / name, IMG / name)
    return f'![{alt}](../../assets/images/ch07/{name}){{ width="{width}" }}\n'


def links(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for f, title, what in rows:
        ok((D / f).exists(), f)
        t += f'| [{title}]({f}) | {what} |\n'
    return t + '\n'


def head(sec, title, intro):
    return f'# Online for {sec}: {title}\n\n*Chapter 7 · section {sec}. {intro}*\n\n'


def write(name, text):
    text = re.sub(r'(?m)^## (\w)', lambda m: '## ' + m.group(1).upper(), text)
    (D / name).write_text(text, encoding='utf-8')
    print('wrote', name)


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    # ---- 7.1 ----
    t = head('7.1', 'functions', 'More on functions and how to call one.')
    t += '## where functions come from\n\n'
    t += pic('c07-fig-kinds-functions.png', 'The three kinds of function, and where the book teaches each') + '\n'
    t += '## a voice assistant and a function call\n\n' + para('You use the same idea every day when you ask a voice assistant') + '\n\n'
    t += block('Table: A voice assistant and a function call', '![A function call').replace('Table: ', '**Table.** ') + '\n'
    write('more-7-1-functions.md', t)
    # ---- 7.3 ----
    t = head('7.3', 'numbers', 'Everything online for int, float and complex.')
    t += links([('helps-why-0-1-plus-0-2.md', 'Why 0.1 + 0.2 is not 0.3', '0.1 worked out in binary, step by step, and how much the error is'),
                ('sometimes-asked-big-ints-big-floats.md', 'Big ints and big floats', 'How far an int and a float go, and the float that does overflow'),
                ('sometimes-asked-complex-numbers.md', 'Complex numbers', '`.real`, `.imag` and `complex()`, with questions')])
    t += '## overflow and *Gangnam Style*\n\n' + para('{qr:0704} What does overflow mean?') + '\n\n'
    t += '## money is kept in paise\n\n' + para('Does this matter for the owner\'s amounts?') + '\n\n'
    t += '## complex numbers\n\n' + para('{qr:0705} The third kind of number') + '\n\n' + para('Why two parts? An `int` or a `float`') + '\n'
    write('more-7-3-numbers.md', t)
    # ---- 7.5 ----
    t = head('7.5', 'collections', 'More on the four collections, the mapping and the families of types.')
    t += links([('beyond-sets.md', 'Sets', 'The fifth collection, not in the syllabus: no order, no repeats')])
    t += '## why a dictionary is called a mapping\n\n' + para('Why does the syllabus call a dictionary a **mapping**?') + '\n\n'
    t += pic('c07-fig-map-two-way.png', 'A map links each place on the ground to one point on paper, and each point back to its place') + '\n'
    t += para('A **dictionary**, like `alice_dict`, is Python\'s mapping.') + '\n\n'
    lab = '```python {lines predict label=A dictionary: find a value by its key}'
    t += block(lab, 'Two things in the output').replace(lab, '```python').replace('```output', '```text') + '\n\n'
    t += para('Does a dictionary work both ways, like the paper map?') + '\n\n'
    t += pic('c07-fig-dict-arrows.png', 'Each key leads to one value; two keys may share a value', 360) + '\n'
    t += boxed('> **If you study Mathematics: a dictionary is a function**') + '\n'
    t += '## the families of types as sets\n\n'
    t += para('**Reading the figure, and the sets inside it.**').replace('**Reading the figure, and the sets inside it.** ', '') + '\n\n'
    t += pic('c07-fig-venn-numbers.png', 'The family Numbers as a set: bool inside int', 360) + '\n'
    t += '## why the names are in small letters\n\n' + boxed('> **Why the names are in small letters**') + '\n'
    t += '## Three sequences side by side\n\n'
    t += pic('c07-fig-three-sequences.png', 'Three sequences: each item in a numbered place, from 0') + '\n'
    t += para('**Reading the figure.** Each row is one of the three programs above.').replace(' above', ' of section 7.5') + '\n'
    write('more-7-5-collections.md', t)
    # ---- 7.6 ----
    t = head('7.6', 'mutable and immutable types', 'More on what "change" means in Python.')
    t += links([('explained-two-names-one-list.md', 'Two names, one list', 'Two names on one list, step by step with id(), and five predict-the-output questions')])
    t += '## other languages\n\n' + para('Is Python alone in making strings immutable?') + '\n'
    write('more-7-6-mutable.md', t)
    # ---- 7.9 ----
    t = head('7.9', 'type conversion', 'Everything online for converting one type into another.')
    t += links([('see-it-type-detective.md', 'Type detective', 'Type any value and see what int(), float(), str() and bool() give, or the error'),
                ('sometimes-asked-more-conversions.md', 'More conversions', 'int() with a base, chr(), ord(), eval()')])
    write('more-7-9-conversion.md', t)
    # ---- 7.10 ----
    t = head('7.10', 'complete programs', 'More programs to read, run and change.')
    t += links([('practice-ten-more-programs.md', 'Ten more programs', 'Input, process, output: each with its steps, flowchart and run'),
                ('practice-colab-notebook.md', 'Colab notebook', 'Run and change the programs of the chapter in your browser, with self-checks')])
    t += ('## Flowcharts of Programs 2 to 7\n\nThe book prints the flowcharts of Program 1 and of Program 7, which has a '
          'shape of its own; Programs 2 to 6 have the same shape as Program 1, five boxes from Start to Stop. Here are '
          'the flowcharts of Programs 2 to 7; the boxes have the numbers of the steps printed beside each program.\n\n')
    t += pic('c07-flow-programs.png', 'Programs 2, 3 and 4 as flowcharts', 720) + '\n'
    t += pic('c07-flow-programs-5-7.png', 'Programs 5, 6 and 7 as flowcharts', 720) + '\n'
    t += para('{qr:0712} **Reading the figure.** The three flowcharts have the same five boxes') + '\n'
    write('more-7-10-programs.md', t)
    # ---- end ----
    t = ('# Practise and revise: Chapter 7\n\n*Chapter 7 · the end of the chapter. Questions, revision sheets and '
         'flashcards for the whole chapter.*\n\n')
    t += links([('questions/index.md', 'About 300 questions with answers', 'By type: multiple choice, fill in the blanks, true or false, assertion and reason, short and long answers, predict the output, find the error'),
                ('revise-cheat-sheet.md', 'Cheat sheet (printable A4)', 'The whole chapter on one page, every example run in Python'),
                ('flashcards.md', 'Flashcards', 'Sixty cards that turn over when you click them'),
                ('glossary.md', 'Glossary', 'Every word of the chapter, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map', 'Concept by concept, with the key points and the common mistakes')])
    write('practise-and-revise.md', t)
    print('checks', checks)


if __name__ == '__main__':
    main()
