"""(One-time edit script: already applied on 28 Nov 2026; running it again stops at its first assertion.)
Chapter 1 online pages without the kitchen (28 Nov 2026; BOOK-METHOD v15 rule 6.17; Chapter 1 v11): every kitchen
line replaced by the student's own phone or by plain wording; the cache keeps its approved analogy (the phone's recent
and frequent contacts). The website copies are edited (they are the current ones); the same replacements are applied to
the source copies in the chapter's online\\ folder wherever the same text is still there. Every website replacement is
asserted. Run from the repository root:  python tools/ch01_no_kitchen.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-1' / '001-ch01-computer-system-organisation'
SRC = ROOT.parent.parent / '01-all-chapters-of-cbse-11' / 'ch01-computer-system-organisation' / 'online'

EDITS = {
    'beyond-memory-hierarchy.md': [
        ('| Level | Typical size | Time to reach it (roughly) | Made of | In the kitchen |',
         '| Level | Typical size | Time to reach it (roughly) | Made of | Where it is |'),
        ('| Registers | A few hundred bytes | Less than 1 nanosecond | Circuits inside the CPU | Plate in the hand |',
         '| Registers | A few hundred bytes | Less than 1 nanosecond | Circuits inside the CPU | Inside each core |'),
        ('| L1 cache | 32–64 KB per core | About 1 nanosecond | SRAM | Masala dabba |',
         '| L1 cache | 32–64 KB per core | About 1 nanosecond | SRAM | Inside each core |'),
        ('| L2 cache | About 1 MB per core | A few nanoseconds | SRAM | Spice rack beside the stove |',
         '| L2 cache | About 1 MB per core | A few nanoseconds | SRAM | Beside each core |'),
        ('| L3 cache | 8–32 MB, shared | 10–20 nanoseconds | SRAM | The shelf above the counter |',
         '| L3 cache | 8–32 MB, shared | 10–20 nanoseconds | SRAM | On the processor chip, shared by the cores |'),
        ('| RAM | 8–32 GB | 50–100 nanoseconds | DRAM | The kitchen shelf |',
         '| RAM | 8–32 GB | 50–100 nanoseconds | DRAM | Separate chips beside the processor |'),
        ('| SSD | 256 GB–2 TB | Tens of microseconds | Flash | The store room next door |',
         '| SSD | 256 GB–2 TB | Tens of microseconds | Flash | A separate drive or chip |'),
        ('| HDD | 1–4 TB | Several milliseconds | Magnetic platters | The godown down the road |',
         '| HDD | 1–4 TB | Several milliseconds | Magnetic platters | A separate drive |'),
        ('*In the kitchen:* when you cook dal, you take out the haldi, and you also take out the salt and the mirch kept beside it,\nbecause you will need them in a minute.',
         '*Why this works:* programs use data that sit next to each other (the letters of a word, the items of a list) one\n'
         'after another, so the bytes next to the one just used are very likely to be needed next.'),
    ],
    'sometimes-asked-types-of-rom-ram.md': [
        ('| In the kitchen | The masala dabba: small, always ready | The big shelf: holds a lot, but someone keeps tidying it |',
         '| In short | Small, fast, always ready | Big, cheap, refreshed again and again |'),
    ],
    'sometimes-asked-word-size-and-buses.md': [
        ("*In the kitchen:* the size of the cook's plate. A bigger plate holds more in one go.",
         '*In short:* a 64-bit processor handles twice as many bits in one step as a 32-bit one.'),
    ],
    'index.md': [
        ('![kitchen](../../assets/images/ch01/colour-kitchen.jpg)\n\n', ''),
    ],
    'questions/01-mcq.md': [
        ('*Why:* like the head chef, it reads each instruction and tells every part what to do and when.',
         '*Why:* it reads each instruction and tells every part what to do and when.'),
        ("*Why:* they are inside the CPU itself, the plate in the cook's hand.",
         '*Why:* they are inside the CPU itself, closest to the ALU.'),
    ],
    'questions/02-fill-in.md': [
        ('*Why:* data is raw; processing turns it into information, as raw milk and tea leaves become chai.',
         '*Why:* data is raw; processing turns it into information, as 40 students\' marks become the class average.'),
    ],
    'questions/04-assertion-reason.md': [
        ("*Why:* nothing is closer to the work than the plate in the cook's hand.",
         '*Why:* registers are inside the CPU, so nothing is closer to the work.'),
    ],
    'questions/06-long-answer.md': [
        ('**Q9.** Using a kitchen as an example, explain how a computer works.',
         '**Q9.** Using a phone\'s specification sheet as an example, explain the parts of a computer system.'),
    ],
    'questions/12-more-practice.md': [
        ('*Why it works:* the masala dabba on the counter saves a walk to the shelf for every pinch of salt.',
         '*Why it works:* like the "Recent" contacts at the top of a phone\'s dialler, the most-used items are kept one step away.'),
        ('*Why it works:* the masala dabba and the shelf.',
         '*Why it works:* small and fast close to the CPU, big and slower farther away.'),
        ('stove / recipe', 'screen, chip / apps, Android'),
        ('*Why:* it directs every unit (the head chef); the ALU only calculates and compares.',
         '*Why:* it directs every unit; the ALU only calculates and compares.'),   # found by the final check; applied 28 Nov
    ],
}
Q9_ANSWER_START = '**Answer.** The order window is the input unit;'
Q9_NEW = ('**Answer.** A typical phone\'s sheet names every part. *Input devices:* the touch screen (when touched), the '
          'cameras, the microphone, the fingerprint sensor. *Processing:* the "octa-core processor": each core has a '
          'control unit (reads each instruction and directs the other parts), an ALU (calculates and compares) and '
          'registers (hold what is being worked on now), with cache close by. *Primary memory:* the "8 GB RAM" (programs '
          'and data in use; lost without power) and a small ROM (the start-up program). *Secondary memory:* the "128 GB '
          'storage" (photos and apps, kept without power). *Output devices:* the screen, the speakers, the vibration motor. '
          '*Software:* Android and the apps tell all this hardware what to do. Data goes in, is processed by following a '
          'program, comes out as a result, and is stored for later.')

changed = 0
for name, edits in EDITS.items():
    p = D / name
    s = p.read_text(encoding='utf-8')
    for a, b in edits:
        assert s.count(a) == 1, (name, s.count(a), a[:70])
        s = s.replace(a, b)
    if name == 'questions/06-long-answer.md':
        i = s.index(Q9_ANSWER_START)
        j = s.index('\n', i)
        s = s[:i] + Q9_NEW + s[j:]
    p.write_text(s, encoding='utf-8')
    changed += 1
    src = SRC / Path(name).name
    if src.exists():
        t = src.read_text(encoding='utf-8')
        n = 0
        for a, b in edits:
            if a in t:
                t = t.replace(a, b); n += 1
        src.write_text(t, encoding='utf-8')
        print(f'source copy {src.name}: {n} of {len(edits)} replacements applied')
for p in D.rglob('*.md'):
    left = re.findall(r'kitchen|masala|dabba|\bchef\b|the cook|store room|godown', p.read_text(encoding='utf-8'), re.I)
    assert not left, (p.name, left)
print(changed, 'website pages changed; no kitchen word left on any Chapter 1 page')
