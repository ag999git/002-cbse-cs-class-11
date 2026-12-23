"""Chapter 4 online pages for the printed v10 (12 Dec 2026; Anurag: "yes, start the chapter 4 website update with E6";
M9 "one QR code per section", as Chapters 1-3):
  more-4-1 ... more-4-5   one page per section, opened by the section's printed code (0404, 0402, 0403, 0405, 0407);
                          each links every page of its section, keeps every promise of the printed "Online for 4.x"
                          paragraph (rule 6.43), and holds what v10 took out of print: the place values as powers of
                          the base (4.2); NCERT's uses of hexadecimal, a 16-bit address and colour codes (4.3); the
                          encoding flowchart, the ASCII-ISCII table, the whole Devanagari block and NCERT's
                          exercises 15 and 16 (4.5);
  revise-online.md        flashcards, glossary, the whole map, questions, a cover-and-recall card (printed 0411);
  index.md                every page, section by section (the printed 0401 paragraph says so);
  three NCERT pages       UTF-16, the Indian-script code points and typing Indian languages are relabelled
                          "Beyond the syllabus (in NCERT)" (rule 6.41 point 6), front matter `syllabus: further`.
Run after tools/ch04_pages.py (which writes the older pages).  Every number is computed with numbase_lib and asserted.
Run from the repository:  py -3.12 tools/ch04_sections.py"""
import re
import shutil
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO.parent.parent / '50-tools'))
import numbase_lib as nb  # noqa: E402

CH = REPO / 'book' / 'unit-1' / '004-ch04-number-systems-and-encoding'
IMG = REPO / 'book' / 'assets' / 'images' / 'ch04'
SRC = REPO.parent.parent / '01-all-chapters-of-cbse-11' / 'ch04-number-systems-and-encoding'
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + msg)
    N_OK += 1


def write(name, text):
    ok('\t' not in text and not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), 'control characters in ' + name)
    ok(not re.search(r'\b(BM|D|K|L|R|N|M|C|V|P)\d+\b', text), 'an internal code in ' + name)
    (CH / name).write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def body(f):
    t = (CH / f).read_text(encoding='utf-8')
    if t.startswith('---\n'):
        t = t[t.index('\n---\n', 4) + 5:]
    return t


TITLE = {}


def read_titles():
    for f in CH.glob('*.md'):
        first = next((x for x in body(f.name).splitlines() if x.startswith('# ')), '')
        if first:
            t = first[2:].split(': ', 1)[-1]
            TITLE[f.name] = t[0].upper() + t[1:]
    TITLE['questions/index.md'] = 'Questions with answers, by type'


def table(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for link, what in rows:
        ok((CH / link.split('#')[0]).exists(), link)
        t += f'| [{TITLE[link.split("#")[0]]}]({link}) | {what} |\n'
    return t


def head(sec, title, book, adds):
    return f'# Online for {sec}: {title}\n\n*Chapter 4 · section {sec}. {book} This page {adds}*\n\n'


# ---------------- the three NCERT pages: relabelled ----------------
NCERT = {'sometimes-asked-utf16.md':
         ('UTF-16, the third way',
          'The CBSE syllabus names UTF-8 and UTF-32; the NCERT textbook also names UTF-16 and asks why a character takes '
          'more space in UTF-32 than in UTF-16 or UTF-8. No recent paper has asked it. The printed book points here '
          'from section 4.5.'),
         'sometimes-asked-unicode-indian-scripts.md':
         ('Unicode code points of Indian scripts',
          'The printed book gives the Devanagari block and a few of its code points (section 4.5); the NCERT textbook '
          'has a table of the Devanagari letters. No recent paper has asked it. The whole Devanagari block is on the '
          '"Online for 4.5" page; this page has every Indian script block and how to look up any character.'),
         'sometimes-asked-typing-indian-languages.md':
         ('typing Hindi and other Indian languages',
          'The NCERT textbook has an activity on it, and its exercises 15 and 16 ask about it (answered on the '
          '"Online for 4.5" page). No recent paper has asked it. The printed book points here from section 4.5.')}


def relabel():
    for f, (title, note) in NCERT.items():
        t = body(f)
        lines = t.split('\n')
        ok(lines[0].startswith('# ') and lines[2].startswith('*Chapter 4 · '), f)
        lines[0] = '# Beyond syllabus: ' + title
        lines[2] = '*Chapter 4 · Beyond the syllabus (in NCERT). ' + note + '*'
        write(f, '---\nsyllabus: further\n---\n' + '\n'.join(lines))


# ---------------- 4.1 ----------------
def s41():
    t = head('4.1', 'why a computer needs number systems and codes',
             'The book explains why a computer stores everything in binary, why octal and hexadecimal are used, and '
             'why letters need codes.',
             'links how many bits a list of values needs, the story of number systems from India to the computer, '
             'and where octal and hex can still be seen.')
    t += table([('helps-how-many-bits.md', '*Helps you understand:* n bits give 2ⁿ patterns, so how many bits a '
                 'number, a list of values or an alphabet needs'),
                ('beyond-history-and-india.md', '*Beyond the syllabus:* place value and zero in India, Pingala\'s '
                 'patterns of two, binary in Europe, other bases still with us, lakh and crore'),
                ('beyond-where-octal-and-hex.md', '*Beyond the syllabus:* colours, file permissions, memory and '
                 'network addresses, Unicode charts')])
    t += ('\n**For the exam,** what is printed in section 4.1 is enough: a switch has two states, so a computer stores '
          'everything as 0s and 1s; octal and hex are short forms of binary; every character is given a code.\n')
    t += ('\n**In one line:** a computer stores everything (numbers, letters, pictures, sound) as **numbers written in '
          'binary**: patterns of 0s and 1s.\n')
    write('more-4-1-why-number-systems.md', t)


# ---------------- 4.2 ----------------
def s42():
    t = head('4.2', 'number systems and place value',
             'The book explains place value, the roll-over, counting in four systems, MSB and LSB, and the cake trays.',
             'links the cake trays and the counter to click, and shows why the place values are the powers of the base.')
    t += table([('see-it-trays-and-counter.md', '*See it:* fill the cake trays, or add 1 on a counter in binary, '
                 'octal, decimal or hexadecimal, and watch the places change and roll over'),
                ('challenge-mind-reading-cards.md', '*Challenge:* the binary mind-reading cards'),
                ('challenge-puzzles-with-bases.md', '*Challenge:* puzzles with bases')])
    t += ('\n## Why the place values are the powers of the base\n\n**Why is the next place always worth b times '
          'the last one?** Because a place rolls over when it has counted b of the place to its right. The units '
          'place counts 0 to b − 1; one more makes 1 in the next place, so that place is worth b units. That place in '
          'turn counts up to b − 1; one more makes 1 in the place after it, worth b × b = b² units. Each step to the '
          'left multiplies by b once more, so the places are worth b⁰ = 1, b¹, b², b³ …\n\n')
    rows = '| Base | 1 (b⁰) | × b → b¹ | × b → b² | × b → b³ | × b → b⁴ |\n|---|:-:|:-:|:-:|:-:|:-:|\n'
    for b, name in ((2, 'Binary (2)'), (8, 'Octal (8)'), (10, 'Decimal (10)'), (16, 'Hexadecimal (16)')):
        vals = [b ** k for k in range(5)]
        ok(all(vals[k + 1] == vals[k] * b for k in range(4)))
        ok(all(nb.value('1' + '0' * k, b) == vals[k] for k in range(5)))
        rows += f'| {name} | ' + ' | '.join(f'{v:,}' for v in vals) + ' |\n'
    t += rows
    t += ('\n*Reading the table:* each row starts at 1 and is multiplied by its base at every step to the left. '
          'In every base, "10" is the base itself and "100" is the base squared: (100)₂ = 4, (100)₈ = 64, '
          '(100)₁₆ = 256.\n')
    ok(nb.value('100', 2) == 4 and nb.value('100', 8) == 64 and nb.value('100', 16) == 256)
    t += ('\n**In one line:** in base b, each place rolls over after the digit b − 1, so each place is worth **b '
          'times** the place to its right. **Value of a digit = digit × b^position.**\n')
    write('more-4-2-place-value.md', t)


# ---------------- 4.3 ----------------
COLOURS = [('Black', (0, 0, 0)), ('White', (255, 255, 255)), ('Red', (255, 0, 0)), ('Green', (0, 255, 0)),
           ('Blue', (0, 0, 255)), ('Yellow (red + green)', (255, 255, 0)), ('This book\'s orange', (197, 90, 17))]


def s43():
    t = head('4.3', 'converting between number systems',
             'The book explains the three methods (divide, place values, grouping), the six roads, and adding two '
             'binary numbers.',
             'links the step-by-step converter, why each method works, double dabble, binary subtraction with more '
             'sums, and, beyond the syllabus but in the NCERT textbook, where hexadecimal is used.')
    t += table([('see-it-converter.md', '*See it:* type a number and its base, choose the new base, and see every '
                 'step: the division ladder, the place values or the groups; then check by the return road'),
                ('helps-why-methods-work.md', '*Helps you understand:* why dividing gives the digits, and why bits '
                 'can be grouped for octal and hex but not for decimal'),
                ('sometimes-asked-double-dabble.md', '*Sometimes asked:* double dabble, a second way from binary to '
                 'decimal: double what you have, then add the next bit'),
                ('sometimes-asked-binary-arithmetic.md', '*Sometimes asked:* more binary sums, subtraction with '
                 'borrowing, and practice with answers'),
                ('beyond-where-octal-and-hex.md', '*Beyond the syllabus:* where octal and hex are seen: colours, '
                 'file permissions, memory and network addresses'),
                ('questions/index.md', 'More conversions to practise, each with its answer')])

    # NCERT 2.2.5: a 16-bit address and colour codes
    addr = '1100000011110001'
    ok(nb.convert(addr, 2, 16) == 'C0F1' and len(addr) == 16)
    groups = ' '.join(addr[i:i + 4] for i in range(0, 16, 4))
    t += ('\n## Where hexadecimal is used (in the NCERT textbook)\n\n*Beyond the syllabus (in NCERT):* no recent '
          'paper has asked it, but it shows why grouping makes hexadecimal handy.\n\n'
          f'**A memory address.** A computer with 16-bit addresses numbers each memory place with 16 bits, such as '
          f'{addr}. Grouped in fours, {groups}, it becomes **C0F1**: four symbols instead of sixteen, and nothing to '
          f'calculate.\n\n')
    ok(groups.split() == ['1100', '0000', '1111', '0001'])
    t += ('**A colour code.** A colour on a screen or a web page is made of red, green and blue light, each from 0 '
          '(none) to 255 (full): 8 bits each, 24 bits in all. Written in hexadecimal, each part takes exactly two '
          'digits, so a colour is six hex digits, written after a # sign.\n\n')
    t += '| Colour | Red, green, blue (decimal) | In binary (8 bits each) | In hex |\n|---|:-:|:-:|:-:|\n'
    for name, rgb in COLOURS:
        bins = ' '.join(nb.convert(str(v), 10, 2).zfill(8) if v else '00000000' for v in rgb)
        hx = ''.join((nb.convert(str(v), 10, 16) if v else '0').zfill(2) for v in rgb)
        ok(hx == '%02X%02X%02X' % rgb and bins == ' '.join(format(v, '08b') for v in rgb), name)
        t += f'| {name} | {rgb[0]}, {rgb[1]}, {rgb[2]} | {bins} | #{hx} |\n'
    t += ('\n*Reading the table:* each group of 8 bits is two groups of 4, so each becomes exactly two hex digits: '
          '11111111 = FF = 255. 2²⁴ = 16,777,216 colours can be written this way.\n')
    ok(2 ** 24 == 16777216 and nb.convert('11111111', 2, 16) == 'FF')
    t += ('\n**In one line:** to change decimal to base b, **divide by b** and read the remainders **up**; to change '
          'base b to decimal, **multiply by the place values and add**; binary to octal or hex, **group 3 or 4 bits** '
          'from the point. And 1 + 1 = (10)₂: write 0, carry 1.\n')
    write('more-4-3-conversions.md', t)


# ---------------- 4.4 ----------------
def s44():
    t = head('4.4', 'numbers with a fractional part',
             'The book explains converting a fraction by place values and by multiplying, when to stop, and grouping '
             'away from the point.',
             'links why multiplying finds the digits, the 1\'s and 2\'s complement, signed numbers, and why 0.1 + 0.2 '
             'does not give exactly 0.3 in Python.')
    t += table([('helps-why-methods-work.md#2-why-does-multiplying-give-the-fraction-digits', '*Helps you '
                 'understand:* why multiplying by the base finds the digits of a fraction, one place at a time, and '
                 'which fractions end in binary'),
                ('sometimes-asked-complements.md', '*Sometimes asked:* the 1\'s and 2\'s complement, subtraction by '
                 'adding, signed numbers in 8 bits'),
                ('beyond-signed-numbers.md', '*Beyond the syllabus:* how a computer stores −5'),
                ('beyond-floating-point.md', '*Beyond the syllabus:* why 0.1 + 0.2 is not exactly 0.3 in Python: '
                 '0.1 never ends in binary')])
    ok('## 2. Why does multiplying give the fraction digits?' in body('helps-why-methods-work.md'))
    t += ('\n**When do I stop?** When the fraction becomes 0 (the answer is exact), when a fraction part comes back '
          '(the digits repeat for ever), or after the number of places the question asks for.\n')
    t += ('\n**In one line:** convert the whole part by **dividing** (Road 1) and the fraction part by **multiplying '
          'it by the base again and again**; read the fraction digits **from the top to the bottom**.\n')
    write('more-4-4-fractions.md', t)


# ---------------- 4.5 ----------------
ASCII_ISCII = '''| Basis of difference | ASCII | ISCII |
|---|---|---|
| Full form | American Standard Code for Information Interchange | Indian Script Code for Information Interchange |
| Bits per character | 7 | 8 |
| Number of codes | 2⁷ = 128 (0 to 127) | 2⁸ = 256 (0 to 255) |
| Languages | English only | English + ten Indian scripts |
| Made in | USA, 1963 | India, 1980s (standard 1991) |
| Relation | — | Its codes 0 to 127 are the ASCII codes |
'''


def devanagari():
    out = ''
    for title, lo, hi in (('Vowels', 0x0905, 0x0914), ('Consonants', 0x0915, 0x0939), ('Digits', 0x0966, 0x096F)):
        cells = []
        for cp in range(lo, hi + 1):
            ch = chr(cp)
            try:
                unicodedata.name(ch)
            except ValueError:
                continue
            ok(nb.convert(str(cp), 10, 16) == '%X' % cp)
            cells.append(f'{ch} U+{cp:04X}')
        rows = [cells[i:i + 6] for i in range(0, len(cells), 6)]
        out += f'**{title}** ({len(cells)}):\n\n| | | | | | |\n|---|---|---|---|---|---|\n'
        for r in rows:
            out += '| ' + ' | '.join(r + [''] * (6 - len(r))) + ' |\n'
        out += '\n'
    ok('क U+0915' in out and '३ U+0969' in out and 'अ U+0905' in out)
    return out


def s45():
    t = head('4.5', 'encoding schemes: ASCII, ISCII and Unicode',
             'The book explains ASCII, ISCII, Unicode, code points, UTF-8 and UTF-32.',
             'links the letters-to-bytes page, the whole ASCII table, extended ASCII and garbled text, how UTF-8 '
             'packs its bits, other codes and, beyond the syllabus but in the NCERT textbook, UTF-16, the Devanagari '
             'block and typing Indian languages.')
    t += table([('see-it-letters-to-bytes.md', '*See it:* type any text, your own name too, and see its codes and '
                 'its bytes in ASCII, UTF-8 and UTF-32'),
                ('helps-full-ascii-table.md', '*Helps you understand:* all 128 ASCII codes, every control code '
                 'explained, and the patterns in the bits'),
                ('sometimes-asked-extended-ascii-garbled-text.md', '*Sometimes asked:* extended ASCII, and why text '
                 'sometimes comes out garbled'),
                ('beyond-utf8-bits.md', '*Beyond the syllabus:* how UTF-8 packs a code point into 1 to 4 bytes'),
                ('beyond-other-codes.md', '*Beyond the syllabus:* BCD, Excess-3, Gray code, EBCDIC and parity'),
                ('beyond-joining-characters.md', '*Beyond the syllabus:* why नमस्ते is 6 code points'),
                ('sometimes-asked-utf16.md', '*Beyond the syllabus (in NCERT):* UTF-16, which stores a character '
                 'in 2 or 4 bytes'),
                ('sometimes-asked-unicode-indian-scripts.md', '*Beyond the syllabus (in NCERT):* the block of every '
                 'Indian script, and how to look up any character'),
                ('sometimes-asked-typing-indian-languages.md', '*Beyond the syllabus (in NCERT):* typing Hindi and '
                 'other Indian languages: three ways, the InScript keyboard, an activity')])

    t += '\n## Encoding a word, as a flowchart\n\nThe five numbered steps of the book, drawn as a loop:\n\n'
    ok((IMG / 'c04-flow-ascii.png').exists())
    t += '![Flowchart: encoding a word in ASCII](../../assets/images/ch04/c04-flow-ascii.png){ width="600" }\n\n'
    t += '## ASCII and ISCII compared\n\n' + ASCII_ISCII
    t += ('\n## The whole Devanagari block (in the NCERT textbook)\n\n*Beyond the syllabus (in NCERT):* the block runs '
          'from U+0900 to U+097F. Here are its vowels, consonants and digits, each with its code point.\n\n')
    t += devanagari()
    for c in 'अकख३':
        ok(len(c.encode('utf-8')) == 3)
    t += ('## Typing in an Indian language with Unicode (NCERT exercises 15 and 16)\n\n*Beyond the syllabus (in '
          'NCERT):* no recent paper has asked these.\n\n'
          '**What is the advantage of preparing digital content in an Indian language using Unicode?** The text '
          'shows the same on every phone, computer and website, because every device uses the same code points; it '
          'can be searched, sorted, copied and read aloud by a screen reader; and one file can hold English, Hindi, '
          'Tamil and any other script together. With the old font-based methods, the text turned into wrong letters '
          'on a device without that font.\n\n'
          '**What are the steps to type in an Indian language using Unicode?**\n\n'
          '1. Add a keyboard or an input method for the language (on a computer in the language settings; on a phone '
          'in the keyboard settings).\n'
          '2. Use a Unicode font for the script: phones and computers already have them.\n'
          '3. Switch to that keyboard and type: in a word processor, a browser, any app.\n'
          '4. Save the file in UTF-8, so that every other device shows the same letters.\n')
    t += ('\n**In one line:** an **encoding scheme** gives every character a fixed number (its **code**); ASCII uses '
          '7 bits, ISCII 8 bits, and Unicode gives every character of every language a **code point**, stored in '
          '1 to 4 bytes by UTF-8 or always 4 by UTF-32.\n')
    write('more-4-5-encoding-schemes.md', t)


# ---------------- revise ----------------
CARD = [('The base of binary, octal, decimal, hex', '2, 8, 10, 16'),
        ('Hex digits A to F', '10 to 15'),
        ('"10" in any base', 'the base itself: (10)₂ = 2'),
        ('Decimal → base b', 'divide by b, read the remainders up'),
        ('Base b → decimal', 'multiply by the place values, add'),
        ('Binary → octal / hex', 'groups of 3 / 4 bits from the point'),
        ('Octal ↔ hex', 'through binary'),
        ('A decimal fraction → base b', 'multiply by b, read the whole parts down'),
        ('1 + 1 in binary', '(10)₂: write 0, carry 1'),
        ('ASCII', '7 bits, 128 codes; A = 65, a = 97, \'0\' = 48, space = 32'),
        ('ISCII', '8 bits, 256 codes; 0 to 127 = ASCII'),
        ('Code point of A', 'U+0041'),
        ('UTF-8 / UTF-32', '1 to 4 bytes / always 4 bytes')]


def revise():
    ok(nb.value('41', 16) == 65 and ord('A') == 65 and ord('a') == 97 and ord('0') == 48 and ord(' ') == 32)
    t = ('# Revise online: flashcards, glossary, the whole map, cover and recall\n\n*Chapter 4 · Revise. Use these the '
         'day before a test, and again a week later.*\n\n')
    t += table([('flashcards.md', 'Every term of the chapter on a card: say the meaning aloud, then turn it over'),
                ('glossary.md', 'Every term of the chapter, in alphabetical order, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map, section by section, with the key fact of every '
                 'concept'),
                ('revise-exam-bytes.md', 'The 18 exam tips printed in the chapter, in one place'),
                ('questions/index.md', 'More than 300 questions with answers, by type')])
    t += ('\n## Cover and recall: the one-page revision card\n\nCover the right-hand column, say the answer aloud, '
          'then uncover it.\n\n| Ask yourself | Answer |\n|---|---|\n')
    t += ''.join(f'| {a} | {b} |\n' for a, b in CARD)
    write('revise-online.md', t)


# ---------------- index ----------------
SEC = [('4.1', 'Why a computer needs number systems and codes', 'more-4-1-why-number-systems.md',
        ['helps-how-many-bits.md', 'beyond-history-and-india.md', 'beyond-where-octal-and-hex.md']),
       ('4.2', 'Number systems and place value', 'more-4-2-place-value.md',
        ['see-it-trays-and-counter.md', 'challenge-mind-reading-cards.md', 'challenge-puzzles-with-bases.md']),
       ('4.3', 'Converting between number systems', 'more-4-3-conversions.md',
        ['see-it-converter.md', 'helps-why-methods-work.md', 'sometimes-asked-double-dabble.md',
         'sometimes-asked-binary-arithmetic.md']),
       ('4.4', 'Numbers with a fractional part', 'more-4-4-fractions.md',
        ['sometimes-asked-complements.md', 'beyond-signed-numbers.md', 'beyond-floating-point.md']),
       ('4.5', 'Encoding schemes: ASCII, ISCII and Unicode', 'more-4-5-encoding-schemes.md',
        ['see-it-letters-to-bytes.md', 'helps-full-ascii-table.md', 'sometimes-asked-extended-ascii-garbled-text.md',
         'beyond-utf8-bits.md', 'beyond-other-codes.md', 'beyond-joining-characters.md', 'sometimes-asked-utf16.md',
         'sometimes-asked-unicode-indian-scripts.md', 'sometimes-asked-typing-indian-languages.md'])]


def tag(name):
    if name.startswith(('beyond-', 'challenge-', 'compare-')) or name in NCERT:
        return '<span class="syl-tag syl-tag--further">Not in syllabus</span>'
    if name.startswith('sometimes-'):
        return '<span class="syl-tag syl-tag--sometimes">Sometimes asked</span>'
    return '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'


def index():
    old = body('index.md')
    pics = old[old.index('## Full-colour pictures'):]
    for m in re.findall(r'\]\((\.\./\.\./assets/images/ch04/[^)]+)\)', pics):
        ok((CH / m).resolve().exists(), m)
    t = ('# Chapter 4: Number Systems and Encoding Schemes\n\nThe online pages of Chapter 4 of *Computer Science with '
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
    colab = ('https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/'
             'ch04-number-systems.ipynb')
    ok((REPO / 'notebooks' / 'ch04-number-systems.ipynb').exists())
    end = [('questions/index.md', 'Questions with answers, by type'), ('revise-online.md', 'Revise online: '
           'flashcards, glossary, the whole map, cover and recall'), ('flashcards.md', 'Flashcards'),
           ('glossary.md', 'Glossary'), ('revise-chapter-map.md', 'The whole chapter map'),
           ('revise-exam-bytes.md', 'Exam Bytes: the 18 exam tips of the chapter')]
    t += '## The whole chapter\n\n| Online page | Tag |\n|---|---|\n'
    for p, name in end:
        ok((CH / p).exists(), p)
        t += f'| [{name}]({p}) | {tag(p)} |\n'
        used.add(p)
    t += f'| [Number systems in Python (opens in Google Colab)]({colab}) | {tag("try")} |\n\n'
    pages = {f.name for f in CH.glob('*.md')} - {'index.md'}
    ok(pages <= used, 'pages missing from the index: %s' % sorted(pages - used))
    write('index.md', t + pics)


if __name__ == '__main__':
    shutil.copy(SRC / 'images' / 'c04-flow-ascii.png', IMG / 'c04-flow-ascii.png')
    relabel()
    read_titles()
    s41(); s42(); s43(); s44(); s45()
    revise()
    read_titles()
    index()
    print(N_OK, 'checks, 0 wrong')
