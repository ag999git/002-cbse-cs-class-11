"""(One-time edit script, 29 Nov 2026: running it again stops at its first assertion.)
Chapter 2's website without analogies (rule 6.17; Anurag "21"-"23"; Chapter 2 v8): edits the generators
tools/ch02_pages.py, tools/ch02_typed_questions.py and 50-tools/publish_glossary.py, and the QR files:
  - the airport page is replaced by "The OS at work: see it in Task Manager" (QR 0203 opens it; the old address forwards)
  - the airport, washing machine, universal remote, self-driving car and dubbed-film text, columns and pictures removed
  - the questions built on the analogies rewritten about the real thing
Run from the repository root:  python tools/ch02_no_analogies.py   (then run the three generators)"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / 'tools' / 'ch02_pages.py'
QUES = ROOT / 'tools' / 'ch02_typed_questions.py'
GLOSS = ROOT.parent.parent / '50-tools' / 'publish_glossary.py'


def edit(path, pairs):
    s = path.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (path.name, s.count(a), a[:70])
        s = s.replace(a, b)
    path.write_text(s, encoding='utf-8')


# ------------------------------------------------------------------ ch02_pages.py
s = PAGES.read_text(encoding='utf-8')
i = s.index('# ================================================================= 0203\ndef airport():')
j = s.index('# ================================================================= 0204')
TASK = '''# ================================================================= 0203
def task_manager():
    """The OS at work, seen in Task Manager (replaces the airport page, 29 Nov 2026): a simplified drawing of the
    Processes tab made here, and each part mapped to the OS function it shows."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    rows = [('WhatsApp', '3.1 %', '412 MB', '0.1 MB/s', '0.2 Mbps'), ('Spotify', '1.8 %', '268 MB', '0 MB/s', '0.6 Mbps'),
            ('Microsoft Edge', '6.4 %', '905 MB', '0.3 MB/s', '1.4 Mbps'), ('Windows Explorer', '0.5 %', '98 MB', '0 MB/s', '0 Mbps')]
    fig = plt.figure(figsize=(6.4, 2.25))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 6.4); ax.set_ylim(0, 2.25); ax.axis('off')
    ax.add_patch(Rectangle((0.05, 0.05), 6.3, 2.15, fc='white', ec='#262626', lw=1.2))
    ax.add_patch(Rectangle((0.05, 1.9), 6.3, 0.3, fc='#F8CBAD', ec='#262626', lw=1.2))
    ax.text(0.15, 2.05, 'Task Manager', va='center', fontsize=10, weight='bold')
    tabs = ['Processes', 'Performance', 'App history', 'Startup apps', 'Users', 'Details', 'Services']
    x = 0.15
    for k, tb in enumerate(tabs):
        ax.text(x, 1.72, tb, va='center', fontsize=8.5, weight='bold' if k == 0 else 'normal',
                color='#C55A11' if k == 0 else '#262626')
        x += 0.1 + 0.075 * len(tb)
    cols = [('Name', 0.15), ('CPU', 2.55), ('Memory', 3.3), ('Disk', 4.2), ('Network', 5.15)]
    for name, cx in cols:
        ax.text(cx, 1.45, name, va='center', fontsize=8.5, weight='bold')
    ax.plot([0.1, 6.3], [1.33, 1.33], color='#7F7F7F', lw=0.8)
    for r, row in enumerate(rows):
        y = 1.15 - r * 0.27
        for (name, cx), v in zip(cols, row):
            ax.text(cx, y, v, va='center', fontsize=8.5)
    ax.text(6.25, 0.12, 'a simplified drawing; the numbers are an example', ha='right', fontsize=7.5, style='italic',
            color='#7F7F7F')
    p = IMG / 'c02-taskmanager.png'
    fig.savefig(p, dpi=300, facecolor='white'); plt.close(fig)
    ok(p.exists())
    t = head('The OS at work: see it in Task Manager', 'Explained',
             'The printed chapter lists the functions of an operating system, with where you can see each one. Here is '
             'the clearest place to see them all at once: Task Manager on a Windows computer, and the same things on a '
             'phone.')
    t += """## Open it yourself

On a Windows computer, press **Ctrl + Shift + Esc**: Task Manager opens. (On a Mac, the same tool is **Activity
Monitor**; on an Android phone, the nearest are **Settings → Apps**, **Settings → Battery** and **Settings → Storage**.)

""" + pic('c02-taskmanager.png', 'Task Manager, Processes tab (a simplified drawing)', 1.1) + """

## What each part shows

| In Task Manager | What you see | The OS function it shows |
|---|---|---|
| **Processes** tab, the list | every program running now (each one is a **process**) | **process management**: the OS starts and ends programs and keeps track of each |
| **CPU** column | the share of the CPU each program is using now | **process management**: the OS gives each program its turns on the CPU |
| **Memory** column | how much RAM each program holds | **memory management**: the OS gives RAM to each program and takes it back when the program ends |
| **Disk** column | how fast each program reads and writes files | **file management**: the OS reads and writes every file for the programs |
| **Network** column, **Performance** tab | Wi-Fi, the GPU, the disks, each drawn as a graph | **device management**: the OS works every device through its driver |
| **Users** tab | who is signed in | **security**: only allowed users get in, and each user's files are kept apart |
| the window itself, the buttons, the right-click menu | how you give commands and see results | **user interface** |

**Try it.** Open Task Manager, then open a big program such as a browser with many tabs: watch its CPU and Memory
numbers rise. Close it: they drop, because the OS took its RAM back. Select a program and press **End task**: the OS
stops it (use this only for a program that has stopped responding, and never for one you do not know).

## Several cores

On the **Performance** tab, the CPU graph can be split into one small graph for each **core**. A processor with 8 cores
can really run 8 programs at the same instant, one on each core, and each core still shares its time among many
programs in turns.

## Humanware: the people

Some books say a computer system has four parts: **hardware**, the **operating system**, **application programs** and
**humanware**, the people who use it. Task Manager's **Users** tab is where the OS shows the humanware: the people
signed in to this computer.
"""
    write('explained-os-in-task-manager.md', t)


'''
s = s[:i] + TASK + s[j:]
PAGES.write_text(s, encoding='utf-8')
edit(PAGES, [
    ('  Like the airport\'s security check, it checks everything that comes in.\n',
     '  It checks everything that comes in: downloads, attachments, files on a pen drive.\n'),
    ("\n*Where the universal remote fits:* steps 5–6 are like giving the remote the code set for your TV's brand.\n", '\n'),
    ('| Tool | What it does | Like … |\n|---|---|---|', '| Tool | What it does |\n|---|---|'),
    ('| **Editor** | lets you type and save the source code | a notebook |', '| **Editor** | lets you type and save the source code |'),
    ('| **Translator** (compiler) | turns source code into object code; lists syntax errors | the dubbing studio |',
     '| **Translator** (compiler) | turns source code into object code; lists syntax errors |'),
    ('| **Linker** | joins your object code with ready-made **library** code into one executable file | binding the chapters of a book with the printed glossary |',
     '| **Linker** | joins your object code with ready-made **library** code into one executable file |'),
    ('| **Loader** | a part of the OS: copies the executable file from storage into RAM and starts it | the usher who takes you to your seat |',
     '| **Loader** | a part of the OS: copies the executable file from storage into RAM and starts it |'),
    ('| **IDE** | the editor, translator and error messages in one window (IDLE for Python) | a whole studio in one room |',
     '| **IDE** | the editor, translator and error messages in one window (IDLE for Python) |'),
    ('| Way | What is shared | At the airport | In the computer |\n|---|---|---|---|',
     '| Way | What is shared | In the computer |\n|---|---|---|'),
    ('| **Time sharing** (time multiplexing) | one resource, used **in turns** | one runway: one plane after another | the CPU; a printer printing one job after another |',
     '| **Time sharing** (time multiplexing) | one resource, used **in turns** | the CPU; a printer printing one job after another |'),
    ('| **Space sharing** (space multiplexing) | a resource **divided** into parts used at the same time | gates: many planes parked at once | RAM divided among the running programs |',
     '| **Space sharing** (space multiplexing) | a resource **divided** into parts used at the same time | RAM divided among the running programs |'),
    ("'Android on an 8-core phone', 'an airport with several runways'),", "'Android on an 8-core phone', 'eight apps truly running at the same instant'),"),
    ("'washing machines, smart TVs, ATMs', 'the wash program of section 2.1')]", "'washing machines, smart TVs, ATMs', 'the program that runs a washing machine\\'s cycles')]"),
    ('| [The airport, part by part](explained-airport-part-by-part.md) | Explained | 2.2 |',
     '| [The OS at work: see it in Task Manager](explained-os-in-task-manager.md) | Explained | 2.5 |'),
    ('**The whole chapter at one airport** (end of the chapter): find each letter, then say what it is in a computer.\n\n![The whole chapter at one airport](../../assets/images/ch02/colour-airport-all.jpg)\n\n', ''),
    ('**Same machine, different programs** (section 2.1).\n\n![The washing machine](../../assets/images/ch02/colour-washing.jpg)\n\n', ''),
    ('**Five utilities** (section 2.2): compression, backup, antivirus, defragmenter, disk cleanup.\n\n![Five utilities](../../assets/images/ch02/colour-utilities.jpg)\n\n', ''),
    ("**The universal remote** (section 2.2): it needs each TV's codes, as the OS needs each device's driver.\n\n![The universal remote](../../assets/images/ch02/colour-remote.jpg)\n\n", ''),
    ('**Three ways to tell a car where to go** (section 2.4).\n\n![The self-driving car](../../assets/images/ch02/colour-car.jpg)\n\n', ''),
    ('**Dubbed before release, translated live** (section 2.4): the compiler and the interpreter.\n\n![Dubbed film and live commentary](../../assets/images/ch02/colour-translate.jpg)\n\n', ''),
    ('ALL = [grouping, airport, utilities,', 'ALL = [grouping, task_manager, utilities,'),
])

# ------------------------------------------------------------------ ch02_typed_questions.py
edit(QUES, [
    ("('like dubbing a whole film before release', 'compiler'), ('like live commentary translated ball by ball', 'interpreter'),",
     "('like Google Translate\\'s whole-document mode', 'compiler'), ('like Google Translate\\'s conversation mode', 'interpreter'),"),
    ("('like turning station codes into full names, one for one', 'assembler'),",
     "('turns LOAD, ADD and STORE into 0s and 1s, one for one', 'assembler'),"),
    ("('A washing machine does a Cotton or a Quick wash because of its:', ['motor', 'drum', 'program', 'pump'], 2, 'the parts are the same; only the program changes', 'E', '2.1'),",
     "('One phone can be a camera, a calculator or a map because of its:', ['screen', 'battery', 'software', 'processor'], 2, 'the hardware is the same; only the program (the app) changes', 'E', '2.1'),"),
    ("('The universal remote in the book stands for:', ['the operating system', 'a device driver', 'a compiler', 'a utility'], 0, 'the remote is the OS; each brand\\'s code set is a driver', 'H', '2.2'),",
     "('A new printer cannot print until the OS has its:', ['antivirus', 'device driver', 'compiler', 'backup'], 1, 'the driver knows that printer\\'s own signals', 'E', '2.2'),"),
    ("('In the airport analogy, the runway is the:', ['RAM', 'CPU', 'hard disk', 'printer'], 1, 'one plane at a time = one program at a time', 'E', '2.5'),",
     "('Programs taking turns on one CPU is the OS function called:', ['memory management', 'process management', 'file management', 'security'], 1, 'the OS decides which program uses the CPU, and when', 'E', '2.5'),"),
    ("('A phone with 8 cores is like an airport with:', ['8 gates', '8 runways', '8 towers', '8 counters'], 1, '8 programs can really run at the same instant', 'M', '2.5'),",
     "('On a phone with an 8-core processor, how many programs can run at the same instant?', ['1', '2', '8', 'any number'], 2, 'one on each core; each core still shares its time among many programs', 'M', '2.5'),"),
    ("('[2] Why is software needed? Use the washing machine.', 'Hardware cannot decide what to do; the program (Cotton, Quick wash) tells the same parts what to do and when.', '2.1'),",
     "('[2] Why is software needed? Use your phone as the example.', 'Hardware cannot decide what to do: a phone does nothing until Android and its apps tell each part what to do, and with a different app the same hardware is a camera, a calculator or a map.', '2.1'),"),
    ("('[4] What is a device driver? Explain with the universal remote, and give the steps of installing a printer.', 'A program that lets the OS work one device. The remote works a TV only with its brand\\'s codes. Steps: connect; OS notices; driver present? if not, download from the maker\\'s site and install; test page.'),",
     "('[4] What is a device driver? Explain with a printer, and give the steps of installing one.', 'A small program that lets the OS work one device: the OS knows \"print a page\", the driver knows that printer\\'s own signals and carries its messages back (\"paper jam\"). Steps: connect; the OS notices; driver present? if not, download it from the maker\\'s site and install it; print a test page.'),"),
    ("('[5] Explain machine, assembly and high-level languages with the self-driving car, and give one difference each.', 'High-level: one sentence (\"take me to India Gate\"); assembly: turn-by-turn steps, one code per instruction; machine: the exact signals (0s and 1s). High-level is easy and portable; low-level is hard and tied to one CPU.'),",
     "('[5] Explain machine, assembly and high-level languages with one small job, and give one difference each.', 'Machine: the job as 0s and 1s, the only language the CPU understands; assembly: a short code (LOAD, ADD, STORE) for each machine instruction, one for one; high-level: one English-like line, total = a + b. High-level is easy to write and works on any CPU once translated; low-level is hard and tied to one kind of CPU.'),"),
    ("('[5] Differentiate between a compiler and an interpreter (five points), with the dubbed film and live commentary.', 'Whole program vs one statement; all errors listed vs stops at the first; object file vs none; faster vs slower; needed once vs every run. Dubbed once and shown many times vs translated live every match.'),",
     "('[5] Differentiate between a compiler and an interpreter (five points).', 'Whole program vs one statement; all errors listed vs stops at the first; object file vs none; faster vs slower; needed once vs every run. Google Translate\\'s whole-document mode works like a compiler, its conversation mode like an interpreter.'),"),
    ("('[5] Explain the functions of an operating system with the airport.', 'Process (runway, planes in turn); memory (gates given and freed); file (records office); device (aerobridges, belts and their operators); security (security check). Plus the user interface (check-in counter).'),",
     "('[5] Explain the functions of an operating system, with where you can see each one.', 'Process management: the CPU shared in turns (Task Manager\\'s list of running programs); memory management: RAM given and taken back (its Memory column); file management: files in folders (File Explorer, the Files app); device management: devices through their drivers (a new printer installing its driver); security: only allowed users and programs (screen lock, app permissions). Plus the user interface (the home screen, \"Hey Google\").'),"),
    ("('**Case: the busy airport.** (i) Which part is the OS? (ii) What do planes waiting for one runway show? (iii) A second runway opens: what is that in a phone?', '(i) Air-traffic control. (ii) Programs taking turns on the CPU (process management). (iii) A second CPU core.'),",
     "('**Case: one phone, many apps.** Riya plays music, follows Maps and chats on WhatsApp at once. (i) Which software lets them share the phone? (ii) What do the apps taking turns on the CPU show? (iii) Her new phone has an 8-core processor: what changes?', '(i) The operating system. (ii) Process management: each app gets the CPU for a few thousandths of a second in turn. (iii) Eight apps can run at the same instant, one on each core.'),"),
    ("('What is an embedded OS? Give an example from Chapter 2.', 'A small OS inside a machine that does one job; the washing machine of section 2.1.')]",
     "('What is an embedded OS? Give an example.', 'A small OS inside a machine that does one job; for example, in a washing machine, a smart TV or an ATM.')]"),
])

# ------------------------------------------------------------------ publish_glossary.py (Chapter 2 extra cards)
edit(GLOSS, [
    ("('Why software?', 'the same hardware does different jobs with different programs (washing machine)'),",
     "('Why software?', 'the same hardware does different jobs with different programs (one phone: camera, calculator, map)'),"),
    ("('Device driver in one line', 'lets the OS work one particular device (the universal remote\\'s code set)'),",
     "('Device driver in one line', 'lets the OS work one particular device (a printer\\'s driver knows its own signals)'),"),
    ("('Time sharing vs space sharing', 'CPU in turns (runway) vs RAM divided (gates)'),",
     "('Time sharing vs space sharing', 'the CPU used in turns vs RAM divided among programs'),"),
    ("('8-core phone', 'an airport with 8 runways')],", "('8-core phone', '8 programs at the same instant, one on each core')],"),
])

# ------------------------------------------------------------------ QR register and the forwarding of the old page
reg = ROOT / 'qr' / 'register.md'
edit(reg, [
    ('| 0203 | Explained | The airport in full | 2.5 |', '| 0203 | Explained | OS in Task Manager | 2.5 |'),
    ('| unit-1/002-ch02-software-and-os/explained-airport-part-by-part.md |', '| unit-1/002-ch02-software-and-os/explained-os-in-task-manager.md |'),
    ('| 0204 | Explained | Utilities on a phone | 2.2 | *Cyber link (Chapter 18):* an antivirus |', '| 0204 | Explained | Utilities on a phone | 2.2 | *Cyber link (Chapter 19):* an antivirus |'),
    ('| *Where the analogy stops:* a remote\'s code set |', '| *A driver works both ways:* |'),
])
mv = ROOT / 'qr' / 'moved.md'
m = mv.read_text(encoding='utf-8').rstrip('\n')
assert 'explained-airport-part-by-part' not in m
mv.write_text(m + '\n| `unit-1/002-ch02-software-and-os/explained-airport-part-by-part.md` | `unit-1/002-ch02-software-and-os/explained-os-in-task-manager.md` |\n', encoding='utf-8')
print('generators, register and forwarding edited')
