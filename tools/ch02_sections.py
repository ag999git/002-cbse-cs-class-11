"""Chapter 2 online pages for the printed v11 (9 Dec 2026; Anurag: K5 "one QR code per section", "v11 approved, start
the chapter 2 website update"):
  more-2-1 ... more-2-6   one page per section, opened by the section's printed code (0202, 0204, 0206, 0207, 0203,
                          0216); each links every page of its section and adds what the printed "Online for" paragraph
                          promises and no page had yet (2.3: ten apps to sort; 2.6: punched cards);
  revise-remember-it.md   every memory aid of the chapter, the pictures in colour (M2, M4) and M3;
  index.md                every page, section by section (the printed 0201 paragraph says so).
The colour memory pictures come from the chapter folder (tools/compose_memory_v10_2.py there).
12 Dec 2026: E6 of the NCERT exercise check, a "Try it on your computer" list on the 2.2 and 2.5 pages.
Run from the repository:  py -3.12 tools/ch02_sections.py"""
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CH = REPO / 'book' / 'unit-1' / '002-ch02-software-and-os'
IMG = REPO / 'book' / 'assets' / 'images' / 'ch02'
SRC = REPO.parent.parent / '01-all-chapters-of-cbse-11' / 'ch02-software-and-operating-systems' / 'images'
N_OK = 0


def ok(cond, msg=''):
    global N_OK
    if not cond:
        raise SystemExit('CHECK FAILED: ' + msg)
    N_OK += 1


def write(name, text):
    (CH / name).write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')
    print('wrote', name)


PICS = {'c02-col-m2-os-functions.png': 'c02-mem-m2-colour-v10-2.png',
        'c02-col-m4-language-staircase.png': 'c02-mem-m4-colour-v10-2.png',
        'c02-m3-five-interfaces.png': 'c02-mem-m3-line-v10-2.png'}


def pic(name, alt, width=900):
    ok((IMG / name).exists(), name)
    return f'![{alt}](../../assets/images/ch02/{name}){{ width="{width}" }}\n'


def table(rows):
    for link, _ in rows:
        ok((CH / link.split('#')[0]).exists(), link)
    t = '| Online page | What you will find |\n|---|---|\n'
    return t + ''.join(f'| [{TITLE[l]}]({l}) | {w} |\n' for l, w in rows)


def head(sec, title, book, adds):
    return f'# Online for {sec}: {title}\n\n*Chapter 2 · section {sec}. {book} This page {adds}*\n\n'


TITLE = {}
for f in CH.glob('*.md'):
    first = f.read_text(encoding='utf-8').splitlines()[0]
    if first.startswith('# '):
        TITLE[f.name] = first[2:].split(': ', 1)[-1]
TITLE['questions/index.md'] = 'Questions with answers, by type'

SPA = ('**The three groups of software: S·P·A**, a spa day for your computer: **S**ystem software, **P**rogramming '
       'tools and language translators, **A**pplication software.')
CI = ('**Compiler vs interpreter:** **C**ompiler = **C**omplete first (the whole program, all the errors, one '
      'object-code file); **I**nterpreter = **I**nstantly, one statement at a time (it stops at the first error, '
      'and no file is made).')
STAIR = ('**Remember it: three steps from the CPU up to you.** On the lowest step, beside the CPU, **machine** '
         'language, the 0s and 1s the CPU runs. One step up, **assembly** language: one code word for each machine '
         'instruction. On the top step, **high-level** language: `total = a + b`. The ladder is the **assembler** '
         '(one for one). From the top there are two ways down: the **interpreter** takes the tiny steps, one '
         'statement at a time; the **compiler** takes the slide, the whole program at once.')
PMF = ('**Remember it: "Please Make Files Digitally Secure for Us".** The six functions of the OS, in the order of '
       'the numbers: **1 P**rocess management (the apps take turns on the CPU, and the stopwatch shows a turn '
       'running out), **2 M**emory, **3 F**ile and **4 D**evice management, **5 S**ecurity and **6** the **U**ser '
       'interface.')
UI = ('**Remember it: follow the body part, from the first interface to the latest:** **keys** (command) → **a hand '
      'on the mouse** (graphical) → **a finger** (touch) → **the mouth** (voice) → **a hand in the air** (gesture).')


def s21():
    t = head('2.1', 'why software is needed, and its three groups',
             'The book explains why hardware needs software and sorts software into three groups.',
             'adds more pieces of software, each sorted with its reason, and why some books group them differently.')
    t += table([('sometimes-asked-grouping-software.md',
                 'Why some books put the translators under system software; how to answer in the exam')]) + '\n'
    rows = [('Windows, Android', 'System software', 'it runs the computer itself'),
            ('A disk cleanup tool', 'System software (a utility)', 'it looks after the computer'),
            ('The printer\'s driver', 'System software (a driver)', 'it lets the OS work one device'),
            ('Python\'s interpreter', 'Programming tools and translators', 'it runs programs that people write'),
            ('IDLE, a code editor', 'Programming tools and translators', 'it helps people write programs'),
            ('A chat app', 'Application software', 'it does a job for you: sending messages'),
            ('A spreadsheet', 'Application software', 'it does a job for you: tables and sums'),
            ('Your school\'s fee app', 'Application software', 'it does a job for the user, made for one school')]
    t += '## More pieces of software, sorted\n\n| Software | Group | Why |\n|---|---|---|\n'
    t += ''.join(f'| {a} | {b} | {c} |\n' for a, b, c in rows)
    ok(len(rows) == 8)
    t += '\n## Remember it\n\n' + SPA + '\n'
    write('more-2-1-why-software-and-its-groups.md', t)


def s22():
    t = head('2.2', 'system software: the OS, utilities and device drivers',
             'The book explains the operating system, the five utilities and device drivers.',
             'links the utilities already on your phone and a printer being installed, step by step.')
    t += table([('explained-utilities-on-your-phone.md', 'Where each utility is on a phone and a laptop; why a '
                 'defragmenter does not help a phone; the cyber links in full'),
                ('step-by-step-installing-a-printer.md', 'What happens when a new printer is connected: the OS '
                 'looks for its driver, installs it and prints a test page')])
    t += ('\n**In one line:** **system software** runs the computer: the **OS** manages everything, **utilities** '
          'look after the computer, and **device drivers** let the OS work each device.\n')
    t += ('\n## Try it on your computer\n\n'
          '1. **Find two device drivers.** On a Windows computer, right-click the Start button and open **Device '
          'Manager**. Open "Display adapters" or "Network adapters", double-click a device and open the **Driver** '
          'tab: it shows the driver\'s provider, date and version. Do the same for one more device.\n'
          '2. **Find two utilities.** Search the Start menu for **Disk Clean-up** (it frees space) and open **Windows '
          'Security** (the virus scanner). On a phone, look in Settings for the storage cleaner and the security '
          'check.\n'
          '3. **Write down what you found:** two drivers (the device and the driver\'s version) and two utilities '
          '(what each does).\n')
    write('more-2-2-system-software.md', t)


APPS = [('A web browser', 'General-purpose', 'anyone can use it for any website'),
        ('A spreadsheet program', 'General-purpose', 'made once, used by millions for their own tables'),
        ('Your school\'s fee and results app', 'Customised', 'made for one school\'s own fees and marks'),
        ('A photo editor', 'General-purpose', 'anyone edits any photo with it'),
        ('A hospital\'s patient-record system', 'Customised', 'made for that hospital\'s wards, doctors and forms'),
        ('A video-calling app', 'General-purpose', 'ready-made for everyone'),
        ('A company\'s payroll program, written for it', 'Customised', 'it follows that company\'s own pay rules'),
        ('A word processor', 'General-purpose', 'anyone writes any document with it'),
        ('The railway\'s ticket-booking site (IRCTC)', 'Customised', 'made for one organisation: Indian Railways'),
        ('A music app', 'General-purpose', 'ready-made for everyone')]


def s23():
    t = head('2.3', 'application software',
             'The book explains general-purpose and customised application software.',
             'links the kinds of application software and gives ten apps to sort.')
    t += table([('helps-kinds-of-application-software.md', 'Word processors, spreadsheets, databases, photo and '
                 'video editors, games: what each does, with an example you may have used')])
    t += ('\n## Ten apps: general-purpose or customised?\n\nDecide for each, then open the answer. The test: was it '
          'made **once, for anyone** (general-purpose), or for **one organisation\'s own needs** (customised)?\n\n')
    for k, (app, kind, why) in enumerate(APPS, 1):
        t += f'**{k}. {app}**\n\n??? success "The answer (try first)"\n\n    **{kind}**: {why}.\n\n'
    ok(len(APPS) == 10 and {k for _, k, _ in APPS} == {'General-purpose', 'Customised'})
    write('more-2-3-application-software.md', t)


def s24():
    t = head('2.4', 'programming languages and language translators',
             'The book explains machine, assembly and high-level languages, and the assembler, compiler and '
             'interpreter.',
             'links the step-by-step compiler and interpreter, how Python runs a file, the linker and loader, '
             'libraries and the robot challenge, and shows the language staircase in colour.')
    t += table([('see-it-compiler-interpreter.md', 'A compiler and an interpreter working through the same program, '
                 'step by step'),
                ('beyond-how-python-runs.md', 'How Python itself runs a file: bytecode, then the virtual machine'),
                ('sometimes-asked-source-to-running-program.md', 'How a compiled program is joined to ready-made code '
                 'before it runs: the linker and the loader'),
                ('sometimes-asked-software-libraries.md', 'What a software library is'),
                ('challenge-robot-six-commands.md', 'Give orders to a robot that knows only six commands')])
    t += '\n## The language staircase\n\n'
    t += pic('c02-col-m4-language-staircase.png', 'The language staircase: machine, assembly and high-level '
             'language; the assembler, the interpreter and the compiler', 1000)
    t += '\n*Figure 2.2 of the book in colour.* ' + STAIR + '\n\n' + CI + '\n'
    write('more-2-4-languages-and-translators.md', t)


def s25():
    t = head('2.5', 'the operating system and its functions',
             'The book explains the six functions of the OS, with a table of where you can see each one.',
             'links Task Manager, the OS at work on your phone, tapping an app, the kinds of OS and how to report a '
             'cyber crime, and shows the memory picture in colour.')
    t += table([('explained-os-in-task-manager.md', 'Open Task Manager with these pictures and watch processes, the '
                 'CPU\'s share and memory'),
                ('explained-os-at-work.md', 'The OS at work on your phone'),
                ('step-by-step-tap-an-app.md', 'What the OS does, step by step, when you tap an app'),
                ('beyond-types-of-os.md', 'The kinds of operating system'),
                ('explained-report-a-cyber-crime.md', 'How to report a cyber crime: 1930 and cybercrime.gov.in')])
    t += '\n## The six functions, in one picture\n\n'
    t += pic('c02-col-m2-os-functions.png', 'Please Make Files Digitally Secure for Us: the six functions of the OS',
             800)
    t += '\n*Figure 2.7 of the book in colour.* ' + PMF + '\n'
    t += ('\n## Try it on your computer\n\n'
          '1. **Which OS, and which version?** On a Windows computer open **Settings → System → About**: under '
          '"Windows specifications" you see the edition and the version. On a phone open **Settings → About phone** '
          '(or About): it shows the OS version.\n'
          '2. **Two system programs and two application programs.** Open **Settings → Apps → Installed apps**: most '
          'of the list are application programs, such as a web browser and a word processor. Then open **Task '
          'Manager** (Ctrl + Shift + Esc) and scroll to **Windows processes**: these are parts of the operating '
          'system itself, which is system software, like the virus scanner and the printer driver.\n'
          '3. **Write two of each** in your notebook, with one line on what each one does.\n')
    write('more-2-5-os-and-its-functions.md', t)


def s26():
    t = head('2.6', 'the OS user interface',
             'The book explains the five kinds of user interface, and CUI against GUI.',
             'adds what came before typed commands, links the history of interfaces and ten safe commands to try.')
    t += table([('beyond-ui-timeline.md', 'The five interfaces in the order they came, and why each one came'),
                ('challenge-safe-commands.md', 'Ten safe commands to type in a command-line window, each with what '
                 'it shows and why it cannot harm your computer')])
    t += ('\n## Before typed commands: punched cards\n\nThe first computers had no screen to talk to. In the 1950s '
          'and 1960s a program and its data were punched as holes in stiff paper **punched cards**, one line to a '
          'card. The pile of cards was handed in, the computer read them in a batch, and the results came back '
          'later, printed on paper. There was no interface in the modern sense: you could not type a command and '
          'see an answer at once. The command line (CUI) was the first interface where you typed a command and '
          'saw the result straight away.\n\n## The five interfaces, in order\n\n')
    t += pic('c02-m3-five-interfaces.png', 'One task, five interfaces, in the order they came: follow the body part',
             1000)
    t += '\n*Figure 2.6 of the book.* ' + UI + '\n'
    write('more-2-6-user-interface.md', t)


def remember():
    t = ('# Revise: Remember it\n\n*Chapter 2 · Revise. Every memory aid of the chapter on one page, the pictures in '
         'colour. Say each one aloud, then cover it and say it again.*\n\n')
    t += '## The three groups of software\n\n' + SPA + '\n\n'
    t += '## The language staircase (section 2.4)\n\n'
    t += pic('c02-col-m4-language-staircase.png', 'The language staircase', 1000) + '\n' + STAIR + '\n\n' + CI + '\n\n'
    t += '## The six functions of the OS (section 2.5)\n\n'
    t += pic('c02-col-m2-os-functions.png', 'Please Make Files Digitally Secure for Us', 800) + '\n' + PMF + '\n\n'
    t += '## The five interfaces, in order (section 2.6)\n\n'
    t += pic('c02-m3-five-interfaces.png', 'The five interfaces in order', 1000) + '\n' + UI + '\n'
    write('revise-remember-it.md', t)


SEC = [('2.1', 'Why software is needed, and its three groups', 'more-2-1-why-software-and-its-groups.md',
        ['sometimes-asked-grouping-software.md']),
       ('2.2', 'System software: the OS, utilities and device drivers', 'more-2-2-system-software.md',
        ['explained-utilities-on-your-phone.md', 'step-by-step-installing-a-printer.md']),
       ('2.3', 'Application software', 'more-2-3-application-software.md',
        ['helps-kinds-of-application-software.md']),
       ('2.4', 'Programming languages and language translators', 'more-2-4-languages-and-translators.md',
        ['see-it-compiler-interpreter.md', 'beyond-how-python-runs.md', 'sometimes-asked-source-to-running-program.md',
         'sometimes-asked-software-libraries.md', 'challenge-robot-six-commands.md']),
       ('2.5', 'The operating system and its functions', 'more-2-5-os-and-its-functions.md',
        ['explained-os-in-task-manager.md', 'explained-os-at-work.md', 'step-by-step-tap-an-app.md',
         'beyond-types-of-os.md', 'explained-report-a-cyber-crime.md']),
       ('2.6', 'The OS user interface', 'more-2-6-user-interface.md',
        ['beyond-ui-timeline.md', 'challenge-safe-commands.md'])]


def tag(name):
    if name.startswith(('beyond-', 'challenge-', 'compare-')):
        return '<span class="syl-tag syl-tag--further">Not in syllabus</span>'
    if name.startswith('sometimes-'):
        return '<span class="syl-tag syl-tag--sometimes">Sometimes asked</span>'
    return '<span class="syl-tag syl-tag--syllabus">In syllabus</span>'


def index():
    t = ('# Chapter 2: Software and Operating Systems\n\nThe online pages of Chapter 2 of *Computer Science with '
         'Python, CBSE Class XI*, section by section. The code printed in each section opens its "Online for" '
         'page, which links every page of that section. The tag says whether a page is for the exam.\n\n')
    t += pic('c02-col-m2-os-functions.png', 'Please Make Files Digitally Secure for Us', 700)
    t += '\n*The six functions of the OS (section 2.5), in the order of the numbers.*\n\n'
    used = set()
    for sec, title, page, pages in SEC:
        t += f'## {sec} {title}\n\n| Online page | Tag |\n|---|---|\n'
        for p in [page] + pages:
            ok((CH / p).exists(), p)
            t += f'| [{TITLE[p] if p != page else "Online for " + sec}]({p}) | {tag(p)} |\n'
            used.add(p)
        t += '\n'
    end = [('questions/index.md', 'Questions with answers, by type'), ('revise-remember-it.md', 'Remember it: every '
           'memory aid, in colour'), ('flashcards.md', 'Flashcards'), ('glossary.md', 'Glossary'),
           ('revise-chapter-map.md', 'The whole chapter map'),
           ('revise-exam-bytes.md', 'Exam Bytes: the 3 exam tips of the chapter')]
    t += '## The whole chapter\n\n| Online page | Tag |\n|---|---|\n'
    for p, name in end:
        ok((CH / p).exists(), p)
        t += f'| [{name}]({p}) | {tag(p)} |\n'
        used.add(p)
    pages = {f.name for f in CH.glob('*.md')} - {'index.md'}
    ok(pages <= used, 'pages missing from the index: %s' % sorted(pages - used))
    write('index.md', t)


if __name__ == '__main__':
    for dst, src in PICS.items():
        shutil.copy(SRC / src, IMG / dst)
    s21(); s22(); s23(); s24(); s25(); s26()
    remember()
    TITLE.update({f.name: f.read_text(encoding='utf-8').splitlines()[0][2:].split(': ', 1)[-1]
                  for f in CH.glob('*.md') if f.read_text(encoding='utf-8').startswith('# ')})
    index()
    print(N_OK, 'checks, 0 wrong')
