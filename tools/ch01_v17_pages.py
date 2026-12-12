"""Chapter 1 online pages for the printed v17 (12 Dec 2026; Anurag: "v17 approved, start the chapter 1 website update").
v15-v17 moved these topics out of print, each with a printed signpost "Online · ..." or a promise in its section's
"Online for 1.x" paragraph; this script makes the pages that keep those promises:
  1.1  beyond-kinds-of-data.md (new)              structured, semi-structured, unstructured data; capture, storage,
                                                   retrieval, deletion, recovery; twelve examples to sort
       beyond-types-and-history.md (edited)       the full timeline: Hollerith, Turing, von Neumann, the transistor,
                                                   the IC, Moore's law, the PC, the Web
  1.3  beyond-colour-printing.md (new)            CMYK, with a picture of the inks mixing drawn by program
  1.4  sometimes-asked-word-size-and-buses.md     rewritten: word size at work, memory size as powers of 2, the three
                                                   buses with NCERT's directions (the control bus is one-way: the
                                                   page said "both ways"), the memory controller, Mbps and MBps
       beyond-microprocessors-and-microcontrollers.md (new)  NCERT's generations table with the memory sizes as
                                                   powers of 2; the microcontroller, where it is used, the comparison
  1.6  helps-tracks-and-sectors.md (new)          the printed v14 text and figure (Helps you understand)
  1.7  EB, ZB, YB: in tools/ch01_sections.py (the 1.7 page)
Facts: the NCERT textbook (reprint 2026-27), Chapter 1, and the printed v14/v15 text. Every number is computed and
asserted. Run from the repository:  py -3.12 tools/ch01_v17_pages.py   (then tools/ch01_sections.py)"""
import re
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
CH = REPO / 'book' / 'unit-1' / '001-ch01-computer-system-organisation'
IMG = REPO / 'book' / 'assets' / 'images' / 'ch01'
BOOK = Path(r'C:\One-Drive-2025\OneDrive\Python-CBSE\01-all-chapters-of-cbse-11\ch01-computer-system-organisation')
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + msg)
    N_OK += 1


def write(name, text):
    ok(not re.findall(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), name)
    ok(not re.search(r'\b(M\d{1,2}|N\d|BM\d+|K\d)\b', text), 'internal code in ' + name)
    (CH / name).write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def num(n):
    return f'{n:,}'.replace(',', ' ')


def answer(text):
    return '??? success "The answer (try first)"\n\n    ' + text + '\n\n'


# ---------------------------------------------------------------- 1.1 kinds of data
DATA12 = [
    ('The attendance of a class, kept in a spreadsheet', 'Structured', 'rows and columns, the same fields for every student'),
    ('A voice note sent on a chat app', 'Unstructured', 'sound has no fields at all'),
    ('A web page (HTML)', 'Semi-structured', 'no table, but tags such as a heading tag or a paragraph tag mark each part'),
    ('A cricket scorecard', 'Structured', 'the same columns (runs, balls, fours, sixes) for every batter'),
    ('A photo taken on a phone', 'Unstructured', 'a picture is only coloured dots; nothing in it is labelled'),
    ('An e-mail', 'Semi-structured', 'labelled parts (To, Subject, Date) and then free text'),
    ('A newspaper article', 'Unstructured', 'running text with no fixed fields'),
    ('The records of patients in a hospital database', 'Structured', 'every record has the same fields: name, age, ward'),
    ('An order sent by a shopping app to the store\'s server, as name–value pairs', 'Semi-structured',
     'each value carries its name ("item", "size", "price"), but orders need not have the same parts'),
    ('A video of the school function', 'Unstructured', 'moving pictures and sound, with no fields'),
    ('A bank passbook\'s entries', 'Structured', 'date, details, withdrawal, deposit and balance in every row'),
    ('A letter to the principal, typed as a document', 'Unstructured', 'free text, no fields'),
]


def kinds_of_data():
    kinds = [k for _, k, _ in DATA12]
    ok(len(DATA12) == 12 and [kinds.count(x) for x in ('Structured', 'Semi-structured', 'Unstructured')] == [4, 3, 5],
       'data counts')
    t = ('# Beyond syllabus: kinds of data, and what happens to data\n\n'
         '*Chapter 1 · Beyond the syllabus (in NCERT). The printed book (section 1.1) explains data, information, '
         'instructions and programs. The CBSE syllabus does not name the kinds of data, and no recent paper has asked '
         'them, but the NCERT textbook has them: this page explains them and gives twelve examples to sort.*\n\n'
         '## Three kinds of data\n\n'
         '**Is a photo data in the same way as a marks list?** Both are data, but they are kept in very different '
         'forms, and the form decides how easily a computer can search and sort them.\n\n'
         '| Kind | What it looks like | Examples |\n|---|---|---|\n'
         '| **Structured** | Rows and columns, every row with the same fields | A class\'s attendance in a spreadsheet; '
         'a hospital\'s patient records; a cricket scorecard |\n'
         '| **Semi-structured** | No fixed table, but labels (tags) tell what each part is | A web page (HTML); an e-mail '
         '(To, Subject, then the message); an order sent by a shopping app |\n'
         '| **Unstructured** | No fixed form at all | A photo, a voice note, a video, a newspaper article |\n\n'
         '**Why it matters.** A computer finds "every student absent on Monday" in a structured table in a moment, '
         'because it knows where to look. In a photo of the attendance register it can find nothing until a program '
         'first reads the handwriting. Semi-structured data lies between: the labels tell the computer what each part '
         'is, even though the parts are not in a table.\n\n'
         '**The question to ask:** is there a table (structured), only labels (semi-structured), or no form at all '
         '(unstructured)?\n\n'
         '## What happens to data\n\n'
         'Every piece of data passes through the same stages.\n\n'
         '1. **Capture:** it is gathered in digital form: typed into a form, read by a barcode scanner or a sensor, '
         'taken by a camera.\n'
         '2. **Storage:** it is kept, on a disk, a phone or a server, so that it can be used later.\n'
         '3. **Retrieval:** it is found and read back when it is needed, as when you search your photos for a name.\n'
         '4. **Deletion:** it is removed when it is no longer needed.\n'
         '5. **Recovery:** a deleted file is usually not wiped at once: its place is only marked as free, so it can '
         'often be brought back until new data is written over it.\n\n'
         'That last stage is why a phone being sold should be reset **with its storage erased**: otherwise a buyer '
         'with a recovery program may see your photos and messages.\n\n'
         '## Twelve examples to sort\n\n'
         'Structured, semi-structured or unstructured? Decide for each, then open the answer.\n\n')
    for k, (thing, kind, why) in enumerate(DATA12, 1):
        t += f'**{k}. {thing}**\n\n' + answer(f'**{kind}**: {why}.')
    t += ('## Questions with answers\n\n'
          '**Q1.** What is structured data? Give two examples.\n\n'
          '**Answer.** Data kept in rows and columns, with the same fields in every row, such as the attendance of a '
          'class in a spreadsheet and a cricket scorecard.\n\n'
          '**Q2.** Why is a photo called unstructured data?\n\n'
          '**Answer.** It has no fields or labels: it is only coloured dots, so a computer cannot search it for a fact '
          'without a program that first works out what the picture shows.\n\n'
          '**Q3.** Name the stages that data passes through, from the moment it is gathered.\n\n'
          '**Answer.** Capture, storage, retrieval and, in the end, deletion; a deleted file can often be recovered '
          'until it is written over.\n\n'
          '**Q4.** Why can a deleted file often be recovered?\n\n'
          '**Answer.** Deleting usually only marks the file\'s place on the storage as free; the data stays until new '
          'data is written over it.\n')
    write('beyond-kinds-of-data.md', t)


# ---------------------------------------------------------------- 1.1 history (edited)
def history():
    p = CH / 'beyond-types-and-history.md'
    t = p.read_text(encoding='utf-8')
    t = t.replace('**Beyond syllabus** · not in the CBSE syllabus · Chapter 1, section 1.1',
                  '**Beyond syllabus** · not in the CBSE syllabus, but in the NCERT textbook · Chapter 1, section 1.1')
    old_row = ('| 1840s | **Ada Lovelace** | Wrote steps for the Analytical Engine: often called the first computer program |')
    ok(t.count(old_row) == 1, 'Ada row')
    if '**Tabulating machine**' not in t:
        t = t.replace(old_row, old_row + '\n'
                      '| 1890 | **Tabulating machine** (Herman Hollerith) | Counted and summarised data punched as holes in cards, for the census of the USA: a step towards programming |\n'
                      '| 1936–37 | **Turing machine** (Alan Turing) | An idea, not a machine: one general-purpose machine that can solve any problem that can be solved step by step, by following a stored list of instructions |\n'
                      '| 1945 | **Stored-program computer** (John von Neumann) | Program and data kept together in one memory: the plan of every computer since (section 1.5 of the book). The ENIAC and the EDVAC were built in those years |')
    if '## From the microprocessor to the smartphone' not in t:
        anchor = '*Hook:* **T**ubes, **T**ransistors, **I**Cs, **M**icroprocessors, **A**I.'
        ok(t.count(anchor) == 1, 'hook')
        t = t.replace(anchor, anchor + '\n\n'
                      '## From the microprocessor to the smartphone\n\n'
                      '| When | Step | What it changed |\n|---|---|---|\n'
                      '| 1947 | The **transistor** | Replaced the vacuum tube: smaller, cooler, more reliable |\n'
                      '| 1958 | The **integrated circuit** (IC) | A whole circuit on one small silicon chip |\n'
                      '| 1965 | **Moore\'s law** (Gordon Moore) | Predicted that the number of transistors on a chip would double about every two years; it held for decades |\n'
                      '| 1970s | The **microprocessor** | A complete CPU on one chip (Large Scale Integration, LSI) |\n'
                      '| 1980s | **VLSI** (Very Large Scale Integration) | Millions of components on one chip |\n'
                      '| 1981 | The **personal computer** (PC) | A computer for one person at a desk; menus and windows on the screen followed |\n'
                      '| 1990s | The **World Wide Web** | Pages linked across the internet, open to everyone |\n'
                      '| 2000s onward | Laptops, **smartphones**, smartwatches | A computer in every pocket and on every wrist |\n\n'
                      'The microprocessors themselves, generation by generation, are on the page '
                      '[Microprocessors and microcontrollers](beyond-microprocessors-and-microcontrollers.md).')
    if '**Q7.**' not in t:
        t = t.rstrip() + ('\n\n**Q7.** What did Moore\'s law predict?\n\n'
                          '**Answer.** That the number of transistors on a chip would double about every two years '
                          '(Gordon Moore, 1965).\n\n'
                          '**Q8.** What was new in the stored-program computer described by John von Neumann?\n\n'
                          '**Answer.** The program was kept in the same memory as the data, so a new job needed only '
                          'a new program loaded into memory, not a rebuilt machine.\n')
    ok(t.count('Tabulating machine') == 1 and t.count('Moore\'s law') >= 2)
    write('beyond-types-and-history.md', t)


# ---------------------------------------------------------------- 1.3 colour printing
def cmyk_picture():
    W, H = 1500, 1000
    base = Image.new('RGB', (W, H), 'white')
    r = 250
    centres = {'Cyan': (600, 400), 'Magenta': (900, 400), 'Yellow': (750, 640)}
    ink = {'Cyan': (0, 255, 255), 'Magenta': (255, 0, 255), 'Yellow': (255, 255, 0)}
    # subtractive mixing: each ink multiplies the light that is left
    px = base.load()
    for y in range(H):
        for x in range(W):
            c = [255, 255, 255]
            for name, (cx, cy) in centres.items():
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                    c = [c[i] * ink[name][i] // 255 for i in range(3)]
            if c != [255, 255, 255]:
                px[x, y] = tuple(c)
    ok(px[400, 400] == (0, 255, 255) and px[750, 330] == (0, 0, 255), 'cyan alone; cyan + magenta = blue')
    ok(px[750, 480] == (0, 0, 0), 'all three = black in theory')
    d = ImageDraw.Draw(base)
    try:
        f = ImageFont.truetype('segoeui.ttf', 40); fb = ImageFont.truetype('segoeuib.ttf', 44)
    except OSError:
        f = fb = ImageFont.load_default()
    for text, (x, y), font, fill in [('Cyan', (215, 375), fb, 'black'), ('Magenta', (1168, 375), fb, 'black'),
                                     ('Yellow', (700, 900), fb, 'black'), ('Blue', (712, 300), f, 'white'),
                                     ('Green', (600, 560), f, 'black'), ('Red', (850, 560), f, 'white'),
                                     ('Black', (705, 440), f, 'white')]:
        d.text((x, y), text, font=font, fill=fill)
    d.text((60, 30), 'Inks take colours away from white paper: where two inks overlap, only the colour both let through is left.',
           font=ImageFont.truetype('segoeui.ttf', 30) if f is not ImageFont.load_default() else f, fill='black')
    IMG.mkdir(parents=True, exist_ok=True)
    base.save(IMG / 'c01-cmyk-mix.png')
    print('wrote c01-cmyk-mix.png')


def colour_printing():
    cmyk_picture()
    t = ('# Beyond syllabus: how a colour printer makes every colour\n\n'
         '*Chapter 1 · Beyond the syllabus. The printed book (section 1.3) explains printers, impact and non-impact; '
         'this page shows how a colour printer makes thousands of colours from only four inks.*\n\n'
         '## Four inks: CMYK\n\n'
         'A colour printer uses four inks: **cyan** (a light blue), **magenta** (a pinkish red), **yellow** and '
         '**black**, written **CMYK** (K for black, because B could be confused with blue).\n\n'
         '![Cyan, magenta and yellow inks overlapping on white paper](../../assets/images/ch01/c01-cmyk-mix.png)\n\n'
         '**Reading the picture:** each ink takes some colours out of the white light that the paper reflects. Cyan '
         'and magenta together leave only **blue**; magenta and yellow leave **red**; cyan and yellow leave **green**. '
         'Where all three overlap, in theory nothing is left: **black**. The picture was drawn by a program that '
         'mixes the inks exactly this way.\n\n'
         '## Why a fourth ink, black?\n\n'
         '- Real inks are not perfect: cyan, magenta and yellow printed together make a **muddy dark brown**, not a '
         'deep black.\n'
         '- Black text is printed far more than anything else; making it from three inks would use three times the '
         'ink and could leave coloured edges on the letters.\n'
         '- So black has its own ink, the **K**.\n\n'
         '## Screens mix light; printers mix ink\n\n'
         '| | Screen | Printer |\n|---|---|---|\n'
         '| Starts from | Black (no light) | White paper |\n'
         '| Mixes | Light: **red, green, blue** (RGB) | Ink: **cyan, magenta, yellow**, plus black (CMYK) |\n'
         '| All of them together give | White | Black (in theory) |\n'
         '| Why | Each colour of light **adds** to what you see | Each ink **takes away** some of the light the paper reflects |\n\n'
         'That is why a photo can look a little different on paper from how it looked on the screen: the two make '
         'their colours in opposite ways.\n\n'
         '## Questions with answers\n\n'
         '**Q1.** What does CMYK stand for?\n\n'
         '**Answer.** Cyan, magenta, yellow and black (K, so that it is not confused with blue).\n\n'
         '**Q2.** Why does a colour printer need a black ink when cyan, magenta and yellow together should make '
         'black?\n\n'
         '**Answer.** Real inks together make a muddy dark brown, and black text is printed so often that a black ink '
         'saves ink and gives sharp letters.\n\n'
         '**Q3.** Which colour do cyan and yellow inks make together?\n\n'
         '**Answer.** Green.\n')
    write('beyond-colour-printing.md', t)


# ---------------------------------------------------------------- 1.4 word size and buses
def word_size_and_buses():
    big = 2 ** 64 - 1
    ok(big == 18446744073709551615)
    ok(2 ** 32 == 4 * 1024 ** 3 and 2 ** 64 == 16 * 1024 ** 6)
    mbps = 80
    ok(mbps / 8 == 10)
    t = ('# Sometimes asked: word size, buses and Mbps\n\n'
         '**Sometimes asked** · asked in a few school papers; word size and the buses are also in the NCERT textbook · '
         'Chapter 1, section 1.4\n\n'
         '*The printed book (sections 1.4 and 1.5) explains word size and memory size, and the three buses with their '
         'directions. This page shows word size at work, the memory sizes as powers of 2, how the buses carry one '
         'read and one write, and the difference between Mbps and MBps.*\n\n'
         '## Word size at work\n\n'
         'The **word size** of a processor is the number of bits it can work on in one step. Most phones and laptops '
         'today are **64-bit**; older computers were 8-, 16- or 32-bit.\n\n'
         f'**What a 64-bit processor does in one step.** It can add two whole numbers of up to 64 bits each, that is '
         f'up to {num(big)}, in **one** step. A 32-bit processor can hold only 32 bits at a time, so it adds such '
         'numbers in **two** steps: first the lower 32 bits of each, then the upper 32 bits with the carry from the '
         'first step. The same work, done in half the steps: that is what a bigger word size buys.\n\n'
         '**Word size and memory size.** A memory address is a number, and the processor can use only as many '
         'addresses as its address can count. A 32-bit address can count 2³² bytes:\n\n'
         '2³² = 2² × 2³⁰ = 4 × (1024 × 1024 × 1024) bytes = **4 GB**\n\n'
         'so a 32-bit computer cannot use more than 4 GB of RAM. A 64-bit address can count 2⁶⁴ bytes = 16 × 1024⁶ '
         'bytes = **16 EB** (exabytes): far more than any computer has.\n\n'
         '## The three buses\n\n'
         'A **bus** is a set of shared wires that carries signals between the CPU, memory and the other units. The '
         'three together are the **system bus**.\n\n'
         '| Bus | Carries | Direction | Why |\n|---|---|---|---|\n'
         '| **Data bus** | The data itself | **Two-way** (bidirectional) | The CPU both reads data from memory and writes data into it |\n'
         '| **Address bus** | The address: which memory location to use | **One-way** (unidirectional): CPU → memory | Only the CPU chooses the location; memory never sends an address back |\n'
         '| **Control bus** | Control signals such as "read" and "write" | **One-way** (unidirectional): CPU → memory and devices | The CPU gives the orders |\n\n'
         '**One read, step by step.**\n\n'
         '1. The CPU puts the **address** on the address bus.\n'
         '2. It puts the signal **"read"** on the control bus.\n'
         '3. A circuit called the **memory controller** places the content of that address on the **data bus**.\n'
         '4. The CPU takes the data from the data bus.\n\n'
         '**One write, step by step.**\n\n'
         '1. The CPU puts the **address** on the address bus.\n'
         '2. It puts the **data** on the data bus.\n'
         '3. It puts the signal **"write"** on the control bus, and the data is written into that location.\n\n'
         '## Mbps and MBps\n\n'
         '- **Mbps** = mega**bits** per second (small b): used for internet speeds.\n'
         '- **MBps** = mega**bytes** per second (capital B): used for copying files.\n'
         f'- 8 bits = 1 byte, so **divide Mbps by 8 to get MBps**: an {mbps} Mbps connection moves at most '
         f'{mbps} ÷ 8 = {mbps // 8} MB per second.\n\n'
         '## Questions with answers\n\n'
         '**Q1.** What is meant by the word size of a computer?\n\n'
         '**Answer.** The number of bits the processor can work on in one step, for example 64 bits.\n\n'
         '**Q2.** Why can a 32-bit computer not use more than 4 GB of RAM?\n\n'
         '**Answer.** Its addresses have 32 bits, so it can number only 2³² bytes, which is 4 GB.\n\n'
         '**Q3.** Name the three buses and say which of them is bidirectional.\n\n'
         '**Answer.** Data bus, address bus and control bus; only the data bus is bidirectional, because data goes '
         'both into and out of the CPU.\n\n'
         '**Q4.** What does the memory controller do in a read?\n\n'
         '**Answer.** It places the content of the address given by the CPU on the data bus.\n\n'
         f'**Q5.** A connection is {mbps} Mbps. What is that in MBps?\n\n'
         f'**Answer.** {mbps} ÷ 8 = {mbps // 8} MBps.\n')
    write('sometimes-asked-word-size-and-buses.md', t)


# ---------------------------------------------------------------- 1.4 microprocessors and microcontrollers
GENS = [  # NCERT Table 1.2 (reprint 2026-27): era, chip, word size, maximum memory, clock, cores; examples standard
    ('First', '1971–73', 'LSI', '4/8 bit', ('1 KB', 10), '108 kHz–200 kHz', 'Single', 'Intel 4004, 8008'),
    ('Second', '1974–78', 'LSI', '8 bit', ('1 MB', 20), 'Up to 2 MHz', 'Single', 'Intel 8080, 8085; Motorola 6800'),
    ('Third', '1979–80', 'VLSI', '16 bit', ('16 MB', 24), '4 MHz–6 MHz', 'Single', 'Intel 8086'),
    ('Fourth', '1981–95', 'VLSI', '32 bit', ('4 GB', 32), 'Up to 133 MHz', 'Single', 'Intel 80386; Motorola 68030'),
    ('Fifth', '1995 till date', 'SLSI', '64 bit', ('64 GB', 36), '533 MHz and above (a few GHz today)', 'Multicore',
     'Pentium, Celeron, Xeon; today\'s laptop and phone processors'),
]
UNIT = {'KB': 10, 'MB': 20, 'GB': 30}

MC_USES = [('Washing machine', 'Runs the washing cycle: fills water, soaks and washes, drains, spins dry'),
           ('Microwave oven', 'Reads the keypad, counts down the time, switches the heating on and off'),
           ('TV remote', 'Reads the button pressed and sends its code to the TV'),
           ('Keyboard and mouse', 'Turn key presses and movements into codes for the computer'),
           ('Digital camera', 'Controls the lens, the shutter and saving the picture'),
           ('Pen drive', 'Manages where each file is kept in its flash chips'),
           ('Smart bulb, smartwatch', 'Follow commands from a phone app; count steps; switch on and off')]


def micro():
    rows = ''
    for g, era, chip, word, (mem, p), clock, cores, ex in GENS:
        n, unit = int(mem.split()[0]), mem.split()[1]
        ok(n * 2 ** UNIT[unit] == 2 ** p, f'{mem} = 2^{p}')
        sup = str(p).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))
        rows += f'| {g} | {era} | {chip} | {word} | {mem} = 2{sup} bytes | {clock} | {cores} |\n'
        exs = globals().setdefault('_EXS', [])
        exs.append(f'| {g} | {ex} |\n')
    ok(len(GENS) == 5)
    t = ('# Beyond syllabus: microprocessors and microcontrollers\n\n'
         '*Chapter 1 · Beyond the syllabus (in NCERT). The printed book (section 1.4) explains the CPU, cores, clock '
         'speed and word size, and that the CPU of a phone or a PC is a microprocessor. The CBSE syllabus does not '
         'name the generations of microprocessors or the microcontroller, and no recent paper has asked them, but the '
         'NCERT textbook has both: they are here.*\n\n'
         '## The generations of microprocessors\n\n'
         'A **microprocessor** is a whole CPU on one chip. Since the first one in 1971, each generation has worked '
         'on more bits at a time, used more memory and run faster. The table follows the NCERT textbook; the memory '
         'sizes are also written as powers of 2 (an activity in NCERT).\n\n'
         '| Generation | Era | Chip type | Word size | Maximum memory | Clock speed | Cores |\n'
         '|---|---|---|---|---|---|---|\n' + rows +
         '\nA few well-known examples of each generation:\n\n| Generation | Examples |\n|---|---|\n' +
         ''.join(globals()['_EXS']) +
         '\n**How to read it.** LSI, VLSI and SLSI (Large, Very Large and Super Large Scale Integration) say how many '
         'components fit on one chip. Every column grows from top to bottom: word size from 4 to 64 bits, memory from '
         '1 KB to 64 GB, clock speed from kilohertz to gigahertz, and from one core to many.\n\n'
         '**Which generation?** A processor\'s word size places it: a 64-bit, multicore processor, like the one in '
         'your phone, is fifth generation.\n\n'
         '## The microcontroller\n\n'
         'A **microcontroller** is a small computer on one chip: a CPU **with** a fixed amount of RAM and ROM, a '
         'clock and input and output ports, all on the same chip. A microprocessor has only the CPU on its chip; its '
         'memory and devices are outside.\n\n'
         'A microcontroller is built into another machine to do **one job**, over and over, without anyone touching '
         'it. Because it does one job, it is small, cheap and uses little power.\n\n'
         '| Where | What its microcontroller does |\n|---|---|\n' +
         ''.join(f'| {w} | {d} |\n' for w, d in MC_USES) +
         '\n| Basis of difference | Microprocessor | Microcontroller |\n|---|---|---|\n'
         '| On the chip | The CPU only | CPU, RAM, ROM, clock and ports |\n'
         '| Memory and devices | Outside the chip, chosen by the maker of the computer | Fixed, on the same chip |\n'
         '| Used for | Many jobs: it runs any program | One fixed job |\n'
         '| Size, cost, power | Larger, costlier, uses more power | Small, cheap, uses little power |\n'
         '| Example | A laptop\'s or phone\'s processor | A washing machine, a smart bulb |\n\n'
         '## Questions with answers\n\n'
         '**Q1.** How is a microcontroller different from a microprocessor?\n\n'
         '**Answer.** A microprocessor has only the CPU on its chip and can run any program; a microcontroller has '
         'the CPU, RAM, ROM and input and output ports on one chip and does one fixed job.\n\n'
         '**Q2.** Why do smart home appliances have a microcontroller instead of a microprocessor?\n\n'
         '**Answer.** An appliance such as a smart bulb or a washing machine needs only one job done, so a '
         'microcontroller is enough, and it is smaller, cheaper and uses less power.\n\n'
         '**Q3.** A computer has a 64-bit, quad-core processor. Which generation of microprocessor is it?\n\n'
         '**Answer.** The fifth: 64-bit word size and more than one core.\n\n'
         '**Q4.** Write the maximum memory size of a fourth-generation microprocessor as a power of 2.\n\n'
         '**Answer.** 4 GB = 4 × 2³⁰ bytes = 2³² bytes.\n')
    write('beyond-microprocessors-and-microcontrollers.md', t)


# ---------------------------------------------------------------- 1.6 tracks and sectors
def tracks():
    shutil.copy2(BOOK / 'images' / 'c01-fig-tracks.png', IMG / 'c01-fig-tracks.png')
    t = ('# Helps you understand: how a hard disk finds data\n\n'
         '*Chapter 1 · Helps you understand. The printed book (section 1.6) says that a hard disk keeps data as '
         'magnetic spots on spinning platters and is slower than an SSD; this page shows how it finds the data, and '
         'why that takes time.*\n\n'
         '![Tracks and sectors on a platter](../../assets/images/ch01/c01-fig-tracks.png)\n\n'
         '## Tracks and sectors\n\n'
         '- The surface of each platter is divided into rings called **tracks**, and each track into slices called '
         '**sectors**. A sector usually holds 512 or 4096 bytes.\n'
         '- To read a file, the arm moves the head to the right **track**, then waits for the right **sector** to '
         'spin under it.\n'
         '- This moving and waiting is why a hard disk (HDD) is far slower than an SSD, which has no moving parts: an '
         'SSD reaches any of its flash chips directly.\n\n'
         '**Reading the figure:** the rings are the tracks; one slice of a ring is a sector; the head on its arm moves '
         'across the tracks, and the platter spins the sectors under it.\n\n'
         '## Questions with answers\n\n'
         '**Q1.** What are tracks and sectors?\n\n'
         '**Answer.** Tracks are the rings into which the surface of a platter is divided; a sector is a slice of a '
         'track, holding usually 512 or 4096 bytes.\n\n'
         '**Q2.** Why is a hard disk slower than an SSD?\n\n'
         '**Answer.** Its arm must move the head to the right track and then wait for the right sector to spin under '
         'it; an SSD has no moving parts.\n')
    write('helps-tracks-and-sectors.md', t)


if __name__ == '__main__':
    kinds_of_data(); history(); colour_printing(); word_size_and_buses(); micro(); tracks()
    print(N_OK, 'checks, 0 wrong')
