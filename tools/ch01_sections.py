"""Chapter 1 online pages for the printed v13 (9 Dec 2026; Anurag: "chapter 1 latest version is excellent, approved",
"start the chapter 1 website update"; K5 "one QR code per section"):
  more-1-1 ... more-1-7   one page per section, opened by the section's printed code (0102, 0105, 0103, 0104, 0106,
                          0107, 0108); each links every page of its section and adds what the printed "Online for"
                          paragraph promises and no page had yet (1.2: sort into hardware, software, firmware;
                          firmware in machines; 1.3: twenty devices to sort; 1.5: each part with its unit, a photo
                          from the camera to storage; 1.6: how a phone's storage keeps your photos; 1.7: photos on a
                          64 GB card);
  revise-online.md        flashcards, glossary, the whole map and cover and recall (the printed 0110 paragraph);
  index.md                every page, section by section (the printed 0101 paragraph says so).
Every number is computed here and asserted.
Run from the repository:  py -3.12 tools/ch01_sections.py"""
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CH = REPO / 'book' / 'unit-1' / '001-ch01-computer-system-organisation'
COLAB = ('https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/'
         'ch01-units-of-memory.ipynb')
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + msg)
    N_OK += 1


def write(name, text):
    (CH / name).write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


def num(n):
    """1 234 567, as the question pages write numbers."""
    return f'{n:,}'.replace(',', ' ')


TITLE = {}


def read_titles():
    for f in CH.glob('*.md'):
        first = next((x for x in f.read_text(encoding='utf-8').splitlines() if x.startswith('# ')), '')
        if first:
            t = first[2:].split(': ', 1)[-1]
            TITLE[f.name] = t[0].upper() + t[1:]
    TITLE['questions/index.md'] = 'Questions with answers, by type'
    for f in (CH / 'questions').glob('*.md'):
        first = next((x for x in f.read_text(encoding='utf-8').splitlines() if x.startswith('# ')), '# ?')
        TITLE['questions/' + f.name] = first[2:].split(': ')[-1]


def table(rows):
    t = '| Online page | What you will find |\n|---|---|\n'
    for link, what in rows:
        if link.startswith('http'):
            t += f'| [Units of memory: converter and self-quiz (opens in Google Colab)]({link}) | {what} |\n'
            continue
        ok((CH / link.split('#')[0]).exists(), link)
        t += f'| [{TITLE[link.split("#")[0]]}]({link}) | {what} |\n'
    return t


def head(sec, title, book, adds):
    return f'# Online for {sec}: {title}\n\n*Chapter 1 · section {sec}. {book} This page {adds}*\n\n'


def answer(text):
    return '??? success "The answer (try first)"\n\n    ' + text + '\n\n'


def s11():
    t = head('1.1', 'what is a computer system?',
             'The book explains data, instructions, programs and information, and input, process, output and '
             'storage.',
             'links the kinds of computers and, beyond the syllabus but in the NCERT textbook, how computers grew '
             'and the three kinds of data.')
    t += table([('beyond-types-and-history.md', 'Computers by size and use (supercomputer, mainframe, desktop, '
                 'laptop, phone, embedded) and by how they work. *Beyond the syllabus (in NCERT):* how computers '
                 'grew, from the abacus and Babbage\'s Analytical Engine to the microprocessor and the smartphone; '
                 'the generations of computers; the computers made in India'),
                ('beyond-kinds-of-data.md', '*Beyond the syllabus (in NCERT):* structured, semi-structured and '
                 'unstructured data; what happens to data (capture, storage, retrieval, deletion, recovery); twelve '
                 'examples to sort')])
    t += ('\n**In one line:** a **computer system** takes **input**, **processes** it by following a stored '
          'program, gives **output**, and **stores** data and programs for later.\n')
    write('more-1-1-what-is-a-computer-system.md', t)


SORT12 = [('The screen of your phone', 'Hardware', 'it is a physical part: it can be touched, and it can crack'),
          ('A web browser', 'Software', 'it is a program: you install it, update it and delete it'),
          ('The program in a washing machine that runs its "quick wash" cycle', 'Firmware',
           'it is instructions, kept permanently in a chip of the machine'),
          ('A pen drive', 'Hardware', 'it is a device you can hold; what it stores is another matter'),
          ('The photos saved on that pen drive', 'Neither: data',
           'photos are data, not instructions; software is the programs that show or edit them'),
          ('Android', 'Software', 'it is the operating system, the main program of the phone'),
          ('The start-up program of a laptop (BIOS or UEFI)', 'Firmware',
           'it is a program kept in a chip on the motherboard, there from the moment the power comes on'),
          ('The cable of a printer', 'Hardware', 'it is a physical part that carries data and power'),
          ('A game you downloaded', 'Software', 'it arrived as instructions; nothing physical was delivered'),
          ('The program inside a TV remote that sends a different code for each button', 'Firmware',
           'it is built into the remote\'s chip; the remote has no other program'),
          ('The processor chip', 'Hardware', 'it is hidden inside, but it can be held and weighed'),
          ('An update to a chat app', 'Software', 'it changes the program\'s instructions, not any part')]

FIRMWARE = [('Washing machine', 'Runs each wash programme: lets water in up to the right level, turns the drum '
             'for the right time, drains the water and spins'),
            ('TV remote', 'Reads which button is pressed and sends that button\'s code to the TV as flashes of '
             'invisible (infrared) light'),
            ('Car', 'A modern car has many small computers, each with its own firmware: one controls the fuel for '
             'the engine, one works the anti-lock brakes (ABS), one fires the airbags in a crash'),
            ('Microwave oven', 'Reads the keypad, counts down the time, and switches the heating on and off for the '
             'power level chosen'),
            ('Wi-Fi router', 'Passes data between your devices and the internet'),
            ('Laptop or phone', 'The start-up program that checks the hardware and starts loading the operating '
             'system (booting, section 1.6)')]


def s12():
    t = head('1.2', 'hardware, software and firmware',
             'The book explains hardware, software and firmware, and why each needs the other.',
             'gives twelve things to sort into hardware, software and firmware, each with the reason, and shows '
             'where firmware is hidden in the machines around you.')
    t += ('## Twelve things to sort\n\nDecide for each: **hardware**, **software** or **firmware**? Then open the '
          'answer. The test: can you **touch** it (hardware)? Is it a **program** you can install, update or '
          'delete (software)? Is it a program **built into a chip** of a machine, there from the moment the power '
          'comes on (firmware)? One of the twelve is a trap.\n\n')
    for k, (thing, kind, why) in enumerate(SORT12, 1):
        t += f'**{k}. {thing}**\n\n' + answer(f'**{kind}**: {why}.')
    kinds = [k for _, k, _ in SORT12]
    ok(len(SORT12) == 12 and kinds.count('Hardware') == 4 and kinds.count('Software') == 4
       and kinds.count('Firmware') == 3 and kinds.count('Neither: data') == 1, 'sort counts')
    t += ('## Where firmware is hidden\n\nEvery machine with a chip that follows instructions has firmware, even if '
          'it has no screen and you never install anything on it.\n\n| Machine | What its firmware does |\n'
          '|---|---|\n')
    t += ''.join(f'| {m} | {w} |\n' for m, w in FIRMWARE)
    ok(len(FIRMWARE) == 6)
    t += ('\n**Can firmware be changed?** Yes, but rarely, and only by a **firmware update** from the maker (your '
          'router or TV may ask you to install one). That is possible because most firmware today is kept not in '
          'a chip written once in the factory but in **flash** memory, a kind of ROM that can be rewritten: see '
          'the page on ')
    ok((CH / 'sometimes-asked-types-of-rom-ram.md').exists())
    t += ('[EPROM, flash and the other types of RAM and ROM](sometimes-asked-types-of-rom-ram.md).\n\n'
          '**In one line:** **hardware** is the physical parts of a computer; **software** is the programs that '
          'make the hardware do useful work; **firmware** is software kept permanently in a chip of the '
          'hardware.\n')
    write('more-1-2-hardware-and-software.md', t)


DEV20 = [('Keyboard', 'Input', 'key presses go into the computer'),
         ('Mouse', 'Input', 'movements and clicks go in'),
         ('Scanner', 'Input', 'a page goes in as a picture'),
         ('Microphone', 'Input', 'sound goes in'),
         ('Webcam', 'Input', 'pictures go in'),
         ('Barcode reader', 'Input', 'the code of the product goes in'),
         ('Fingerprint sensor', 'Input', 'the fingerprint goes in as data'),
         ('Monitor', 'Output', 'pictures and text come out as light'),
         ('Printer', 'Output', 'results come out as ink on paper'),
         ('Speaker', 'Output', 'sound comes out'),
         ('Projector', 'Output', 'pictures come out, thrown on a wall'),
         ('Plotter', 'Output', 'large line drawings come out on paper'),
         ('3D printer', 'Output', 'a solid object comes out, built layer by layer'),
         ('Touchscreen', 'Both', 'your touch goes in, and the picture comes out, through one glass'),
         ('Headset with a microphone', 'Both', 'your voice goes in; sound comes out'),
         ('A printer that also scans (all-in-one)', 'Both', 'pages go in through its scanner; prints come out'),
         ('Hard disk', 'Storage', 'it keeps programs and data for later; data goes in and comes back out'),
         ('SSD', 'Storage', 'it keeps data for later, in flash chips'),
         ('Pen drive', 'Storage', 'it keeps files for later and carries them to another computer'),
         ('Memory card', 'Storage', 'it keeps the photos of a camera or phone for later')]


def s13():
    t = head('1.3', 'input and output devices',
             'The book explains input and output devices, with a table of where you meet each one, and sorts them '
             'into four groups.',
             'links the device gallery, gives twenty devices to sort into input, output, both and storage, and, '
             'beyond the syllabus, shows how a colour printer mixes its four inks.')
    t += table([('see-it-device-gallery.md', 'Every device of the table drawn large, in full colour, with what it '
                 'does and where you meet it'),
                ('beyond-colour-printing.md', '*Beyond the syllabus:* how a colour printer makes every colour from '
                 'four inks (CMYK), with a picture of the inks mixing')])
    t += ('\n## Twenty devices: input, output, both or storage?\n\nDecide for each, then open the answer. The test '
          'is the one in the book: **which way does the data flow?** Into the computer (input), out of it '
          '(output), both ways (both), or **kept for later** (storage).\n\n')
    for k, (dev, kind, why) in enumerate(DEV20, 1):
        t += f'**{k}. {dev}**\n\n' + answer(f'**{kind}**: {why}.')
    kinds = [k for _, k, _ in DEV20]
    ok(len(DEV20) == 20 and [kinds.count(x) for x in ('Input', 'Output', 'Both', 'Storage')] == [7, 6, 3, 4],
       'device counts')
    t += ('**In one line:** an **input device** sends data **into** the computer and an **output device** takes '
          'results **out of** it; to classify a device, ask **which way the data flows**.\n')
    write('more-1-3-input-and-output-devices.md', t)


def s14():
    t = head('1.4', 'the CPU',
             'The book explains the control unit, the ALU and the registers, fetch, decode and execute, cores and '
             'clock speed.',
             'links word size at work, the buses, Mbps against MBps and, beyond the syllabus but in the NCERT '
             'textbook, the generations of microprocessors and the microcontroller.')
    t += table([('sometimes-asked-word-size-and-buses.md', '*Sometimes asked:* word size at work (what a 64-bit '
                 'processor does in one step); memory size as a power of 2; the three buses, one read and one write '
                 'step by step, the memory controller; Mbps (megabits) against MBps (megabytes) per second'),
                ('beyond-microprocessors-and-microcontrollers.md', '*Beyond the syllabus (in NCERT):* the '
                 'generations of microprocessors in full, with their memory sizes and clock speeds; the '
                 'microcontroller and where it is used')])
    mbps = 100
    ok(mbps / 8 == 12.5)
    t += (f'\n**Mbps or MBps, in one example:** an internet plan of {mbps} Mbps (mega**bits** per second) moves '
          f'at most {mbps} ÷ 8 = 12.5 MBps (mega**bytes** per second), because 8 bits make a byte.\n\n'
          '**In one line:** the **CPU** carries out a program one instruction at a time (**fetch, decode, '
          'execute**): the **control unit** directs, the **ALU** calculates and compares, and the **registers** '
          'hold what is being worked on now.\n')
    write('more-1-4-the-cpu.md', t)


PARTS = [('CPU chip (processor)', 'CPU', 'The control unit, the ALU and the registers are all inside it'),
         ('RAM modules', 'Primary memory', 'The working memory: programs and data in use'),
         ('ROM chip on the motherboard', 'Primary memory', 'The start-up program (firmware)'),
         ('SSD', 'Secondary memory', 'Keeps programs and files in flash chips'),
         ('Hard disk (HDD)', 'Secondary memory', 'Keeps programs and files as magnetic spots'),
         ('Keyboard, mouse', 'Input unit', 'Plugged in from outside the cabinet'),
         ('Monitor', 'Output unit', 'Plugged in from outside the cabinet'),
         ('Graphics card', 'On the way to the output unit', 'Makes the picture that is sent to the monitor'),
         ('Motherboard', 'Not a unit: it joins them', 'Its copper tracks are the bus between the units'),
         ('Power supply, fans, cables', 'Not units', 'They give power, keep the parts cool and connect them')]

PHOTO = [('Input', 'The camera turns light into data and sends it to the CPU.'),
         ('Store', 'The CPU puts the picture into RAM.'),
         ('Process', 'The camera app, also in RAM, tells the CPU what to do: adjust the colours and the brightness, '
                     'then pack the picture into a file of a few MB (a JPEG).'),
         ('Output', 'The CPU sends the picture to the screen: you see the photo.'),
         ('Storage', 'The camera app saves the file from RAM into the phone\'s storage (secondary memory) at once, '
                     'so the photo is still there when the phone is switched off.')]


def s15():
    t = head('1.5', 'block diagram of a computer',
             'The book explains the functional units, the paths between them, the Von Neumann architecture and the '
             'bus, and follows one key press through the units.',
             'links the real parts in large full-colour drawings, puts each part in its unit of the block diagram, '
             'and follows a photo from the camera to the screen and into storage.')
    t += table([('see-it-inside-the-computer.md', 'The cabinet, the motherboard, the CPU, the RAM and the drives, in '
                 'large full-colour drawings, each part labelled')])
    t += ('\n## Each part in its unit\n\nThe block diagram is a plan; the cabinet is the real thing. This table puts '
          'each real part in the unit of the block diagram it belongs to.\n\n| Real part | Unit of the block '
          'diagram | Why |\n|---|---|---|\n')
    t += ''.join(f'| {p} | {u} | {w} |\n' for p, u, w in PARTS)
    ok(len(PARTS) == 10)
    t += ('\n## A photo, from the camera to storage\n\nThe book follows one key press through the units. A photo '
          'takes the same path, with one difference at the end.\n\n')
    t += ''.join(f'{k}. **{s}:** {w}\n' for k, (s, w) in enumerate(PHOTO, 1))
    ok([s for s, _ in PHOTO] == ['Input', 'Store', 'Process', 'Output', 'Storage'], 'same steps as the key press')
    t += ('\n**The difference:** a document reaches storage only when **you** save it (step 5 of the key press); a '
          'photo is saved by the camera app **at once**, without being asked. Both pass through the CPU and RAM on '
          'the way: no unit sends data straight to another.\n\n'
          '**In one line:** the **block diagram** shows the functional units (input, CPU, primary and secondary '
          'memory, output) and the paths between them; all data passes through the CPU and primary memory.\n')
    write('more-1-5-block-diagram.md', t)


def s16():
    sold = 128 * 10 ** 9
    shown = sold / 1024 ** 3
    ok(round(shown, 1) == 119.2, 'phone 128 GB in 1024s')
    t = head('1.6', 'memory',
             'The book explains why a computer has so many kinds of memory, RAM and ROM, booting, addresses, cache '
             'and secondary memory.',
             'links how a hard disk finds data, the memory pyramid with real speeds and sizes and the types of RAM '
             'and ROM, and explains how a phone\'s storage keeps your photos.')
    t += table([('helps-tracks-and-sectors.md', '*Helps you understand:* how a hard disk finds data on its tracks '
                 'and sectors, and why its moving arm and spinning platters make it slower than an SSD'),
('beyond-memory-hierarchy.md', 'The memory pyramid in full, with rough sizes and speeds; if one '
                 'nanosecond were one second; cache hit and miss; virtual memory'),
                ('sometimes-asked-types-of-rom-ram.md', 'EPROM, flash memory and the other types of RAM and ROM, '
                 'with where each is used')])
    t += ('\n## How a phone\'s storage keeps your photos\n\n'
          'Your phone\'s storage, the "128 GB" of its specification sheet, is **flash memory**: the same kind of '
          'chip as in an SSD, a pen drive and a memory card.\n\n'
          '1. **Saving.** When you take a photo, the picture is first in RAM; the camera app then writes the file '
          'into the flash chips. Flash keeps each bit as a tiny electric charge trapped in a memory cell.\n'
          '2. **Keeping.** The charge stays trapped when the power goes, so the photo stays when the phone is '
          'switched off, for years: flash is **non-volatile**. RAM is not: what was in RAM is gone.\n'
          '3. **Looking.** When you open the gallery, the photo is **copied** from storage into RAM, and the CPU '
          'sends it to the screen. Close the app and the copy in RAM is soon replaced; the copy in storage '
          'stays.\n'
          '4. **Wearing.** Each flash cell can be rewritten only a limited number of times, so the phone spreads '
          'its writing over all the cells, and no cell wears out early.\n\n'
          f'**Why the phone shows less than 128 GB.** The maker counts 1 GB as 1 000 000 000 bytes, so "128 GB" '
          f'is {num(sold)} bytes. A computer that counts 1 GB as 1024 × 1024 × 1024 bytes shows this as about '
          f'**{shown:.1f} GB**; and the operating system itself takes part of the storage before you save '
          'anything (the 1000-or-1024 question is on the page of section 1.7).\n\n'
          '**In one line:** memory close to the CPU is **fast, small and costly**; memory far from it is **big, '
          'slow and cheap**; a computer uses all of them, so that it is both fast and able to hold a lot.\n')
    write('more-1-6-memory.md', t)


def after_pb():
    """EB, ZB, YB (printed signpost in 1.7, v17: 'Beyond the syllabus (in NCERT)')."""
    sup = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')
    rows = ''
    for k, (name, short, before) in enumerate([('exabyte', 'EB', 'PB'), ('zettabyte', 'ZB', 'EB'),
                                               ('yottabyte', 'YB', 'ZB')]):
        p = 60 + 10 * k
        ok(1024 ** (6 + k) == 2 ** p)
        rows += f'| 1 {name} ({short}) | 1024 {before} | 2{str(p).translate(sup)} bytes | {num(2 ** p)} |\n'
    ok(2 ** 64 == 16 * 2 ** 60, '2^64 bytes = 16 EB')
    return ('## After PB: EB, ZB, YB\n\n*Beyond the syllabus (in NCERT).* The syllabus asks for the units up to '
            'PB; the NCERT textbook goes on to three more, each again 1024 times the one before.\n\n'
            '| Unit | Equal to | Power of 2 | Bytes |\n|---|---|---|---|\n' + rows +
            '\n**Where you meet them.** A 64-bit processor can address 2⁶⁴ bytes = 16 × 2⁶⁰ bytes = **16 EB** (section '
            '1.4 of the book); the data stored by all the world\'s computers together is counted in zettabytes.\n\n')


def s17():
    gb, photo = 64, 4
    mb = gb * 1024
    fits = mb // photo
    ok(mb == 65536 and fits == 16384, '64 GB card')
    sold_mb = gb * 10 ** 9 / 1024 ** 2
    sold_fits = int(sold_mb // photo)
    ok(int(sold_mb) == 61035 and sold_fits == 15258, '64 GB card as sold')
    shown_gb = gb * 10 ** 9 / 1024 ** 3
    ok(round(shown_gb, 1) == 59.6)
    tb = 10 ** 12 / 1024 ** 3
    ok(int(tb) == 931)
    t = head('1.7', 'units of memory',
             'The book explains bits and bytes, the units from KB to PB, and how to convert between them.',
             'links the converter, conversions step by step, arranging and comparing sizes, and the challenges; '
             'works out how many photos fit on a 64 GB card and, beyond the syllabus, gives the units after PB.')
    t += table([(COLAB, 'Type a size in any unit and see it in every other; a self-quiz with answers'),
                ('questions/08-unit-conversions.md', 'Conversions, each answer worked out step by step'),
                ('questions/09-arrange-and-compare.md', 'Sizes given in different units, arranged and compared'),
                ('questions/10-how-many-fit.md', 'How many photos, songs or films fit on a card, a pen drive or a '
                 'disk'),
                ('challenge-units-of-memory.md', '1000 or 1024? Why a disk sold as "1 TB" shows only about 931 '
                 'GB')])
    t += (f'\n## How many photos fit on a {gb} GB card?\n\nA phone photo is about {photo} MB. How many fit on a '
          f'{gb} GB memory card?\n\n'
          f'1. **Make the units the same.** GB is the bigger unit, so multiply: {gb} GB = {gb} × 1024 MB = '
          f'**{num(mb)} MB**.\n'
          f'2. **Divide by the size of one photo.** {num(mb)} ÷ {photo} = **{num(fits)} photos**.\n'
          f'3. **Check the answer is a whole number.** Only whole photos fit; here the division comes out exact. '
          f'If it did not, you would drop the fraction, never round up.\n\n'
          f'**The card you buy holds a little less.** The maker counts {gb} GB as {num(gb * 10 ** 9)} bytes, which '
          f'is about {num(int(sold_mb))} MB counted in 1024s (shown as about {shown_gb:.1f} GB), so about '
          f'**{num(sold_fits)} photos** fit. In the exam, use 1 GB = 1024 MB, as the book does, unless the '
          f'question says otherwise. The same reason makes a "1 TB" disk show about {int(tb)} GB.\n\n'
          + after_pb() +
          '**In one line:** **8 bits = 1 byte**, and every unit from KB to PB is **1024 times** the one before it; '
          'big unit → small unit: multiply; small unit → big unit: divide.\n')
    write('more-1-7-units-of-memory.md', t)


def revise():
    t = ('# Revise online: flashcards, glossary, the whole map, cover and recall\n\n*Chapter 1 · Revise. Use these '
         'the day before a test, and again a week later.*\n\n')
    t += table([('flashcards.md', 'Every term of the chapter on a card: say the meaning aloud, then turn it over'),
                ('glossary.md', 'Every term of the chapter, in alphabetical order, with its section'),
                ('revise-chapter-map.md', 'The whole chapter map, section by section, with the key fact of every '
                 'concept'),
                ('revise-exam-bytes.md', 'The 6 exam tips printed in the chapter, in one place'),
                ('questions/12-more-practice.md#cover-and-recall', 'Cover and recall: cover the right column, say '
                 'it aloud, then check')])
    write('revise-online.md', t)


SEC = [('1.1', 'What is a computer system?', 'more-1-1-what-is-a-computer-system.md',
        ['beyond-types-and-history.md', 'beyond-kinds-of-data.md']),
       ('1.2', 'Hardware and software', 'more-1-2-hardware-and-software.md', []),
       ('1.3', 'Input and output devices', 'more-1-3-input-and-output-devices.md', ['see-it-device-gallery.md', 'beyond-colour-printing.md']),
       ('1.4', 'The CPU', 'more-1-4-the-cpu.md', ['sometimes-asked-word-size-and-buses.md',
                                                  'beyond-microprocessors-and-microcontrollers.md']),
       ('1.5', 'Block diagram of a computer', 'more-1-5-block-diagram.md', ['see-it-inside-the-computer.md']),
       ('1.6', 'Memory', 'more-1-6-memory.md', ['helps-tracks-and-sectors.md', 'beyond-memory-hierarchy.md',
                                         'sometimes-asked-types-of-rom-ram.md']),
       ('1.7', 'Units of memory', 'more-1-7-units-of-memory.md', [COLAB, 'challenge-units-of-memory.md'])]


def tag(name):
    if name.startswith(('beyond-', 'challenge-', 'compare-')):
        return '<span class="syl-tag syl-tag--further">Not in syllabus</span>'
    if name.startswith('sometimes-'):
        return '<span class="syl-tag syl-tag--sometimes">Sometimes asked</span>'
    return '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'


def index():
    t = ('# Chapter 1: Computer System Organisation\n\nThe online pages of Chapter 1 of *Computer Science with '
         'Python, CBSE Class XI*, section by section. The code printed in each section opens its "Online for" '
         'page, which links every page of that section. The tag says whether a page is for the exam.\n\n')
    used = set()
    for sec, title, page, pages in SEC:
        t += f'## {sec} {title}\n\n| Online page | Tag |\n|---|---|\n'
        for p in [page] + pages:
            if p.startswith('http'):
                t += f'| [Units of memory: converter and self-quiz (opens in Google Colab)]({p}) | {tag(p)} |\n'
                continue
            ok((CH / p).exists(), p)
            t += f'| [{TITLE[p] if p != page else "Online for " + sec}]({p}) | {tag(p)} |\n'
            used.add(p)
        t += '\n'
    end = [('questions/index.md', 'Questions with answers, by type (about 350)'),
           ('revise-online.md', 'Revise online: flashcards, glossary, the whole map, cover and recall'),
           ('flashcards.md', 'Flashcards'), ('glossary.md', 'Glossary'),
           ('revise-chapter-map.md', 'The whole chapter map'),
           ('revise-exam-bytes.md', 'Exam Bytes: the 6 exam tips of the chapter')]
    t += '## The whole chapter\n\n| Online page | Tag |\n|---|---|\n'
    for p, name in end:
        ok((CH / p).exists(), p)
        t += f'| [{name}]({p}) | {tag(p)} |\n'
        used.add(p)
    pages = {f.name for f in CH.glob('*.md')} - {'index.md'}
    ok(pages <= used, 'pages missing from the index: %s' % sorted(pages - used))
    t += ('\nThe full-colour drawings of the devices and of the parts inside a computer are on the two See it '
          'pages: [the device gallery](see-it-device-gallery.md) and [inside the computer]'
          '(see-it-inside-the-computer.md).\n')
    write('index.md', t)


if __name__ == '__main__':
    read_titles()
    s11(); s12(); s13(); s14(); s15(); s16(); s17()
    revise()
    read_titles()
    index()
    import re
    qi = (CH / 'questions' / 'index.md').read_text(encoding='utf-8')
    n_q = int(re.search(r'\*\*(\d+) questions\*\*', qi).group(1))
    parts = [int(x) for x in re.findall(r'^\*\*.*\((\d+)\)\*\*$', qi, flags=re.M)]
    ok(n_q == 350 and sum(parts) == n_q, 'about 350 questions online: %d %s' % (n_q, parts))
    print(N_OK, 'checks, 0 wrong;', n_q, 'questions online')
