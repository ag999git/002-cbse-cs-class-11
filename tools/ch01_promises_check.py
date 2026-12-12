"""Rule 6.43 point 5 (12 Dec 2026): every promise of the printed Chapter 1 (v17) "Online for 1.x" paragraphs and
"Online ·" signposts must be kept by a page that the section's "Online for 1.x" page links.
For each section: the printed text is read from the book, the words of each promise are listed here, and each must be
found (case ignored) in the section page or one of the pages it links.
Run from the repository:  py -3.12 tools/ch01_promises_check.py"""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CH = REPO / 'book' / 'unit-1' / '001-ch01-computer-system-organisation'
BOOK = Path(r'C:\One-Drive-2025\OneDrive\Python-CBSE\01-all-chapters-of-cbse-11\ch01-computer-system-organisation'
            r'\ch01-computer-system-organisation-v17.md')

PROMISES = {
    '1.1': ['supercomputer', 'weather', 'abacus', 'Analytical Engine', 'microprocessor', 'smartphone', 'India',
            'structured', 'semi-structured', 'unstructured', 'to sort'],
    '1.2': ['hardware, software and firmware', 'reason', 'washing machine', 'TV remote', 'car'],
    '1.3': ['device gallery', 'twenty devices', 'storage', 'four inks', 'CMYK'],
    '1.4': ['64-bit processor does in one step', 'generations', 'memory size', 'clock speed', 'microcontroller',
            'Mbps', 'MBps', 'Intel 4004', 'smart bulb'],
    '1.5': ['cabinet', 'motherboard', 'RAM', 'drive', 'unit of the block diagram', 'photo', 'camera'],
    '1.6': ['tracks', 'sectors', 'slower than an SSD', 'pyramid', 'speeds', 'EPROM', 'flash', 'photos'],
    '1.7': ['converter', 'step by step', 'arrange', 'compare', '64 GB card', '931 GB', 'exabyte', 'zettabyte',
            'yottabyte'],
}
PAGE = {'1.1': 'more-1-1-what-is-a-computer-system.md', '1.2': 'more-1-2-hardware-and-software.md',
        '1.3': 'more-1-3-input-and-output-devices.md', '1.4': 'more-1-4-the-cpu.md',
        '1.5': 'more-1-5-block-diagram.md', '1.6': 'more-1-6-memory.md', '1.7': 'more-1-7-units-of-memory.md'}

book = BOOK.read_text(encoding='utf-8')
bad = 0
for sec, words in PROMISES.items():
    # the printed promise text: the "Online for" paragraph and the signposts of that section
    start = book.index(f'## {sec} ')
    nxt = re.search(r'\n## \d', book[start + 5:])
    part = book[start: start + 5 + nxt.start()] if nxt else book[start:]
    printed = ' '.join(l for l in part.split('\n') if 'Online for ' + sec in l or l.startswith('*Online ·'))
    assert printed, sec
    page = CH / PAGE[sec]
    text = page.read_text(encoding='utf-8')
    for link in re.findall(r'\]\(([^)#]+\.md)', text):
        q = CH / link
        if q.exists():
            text += q.read_text(encoding='utf-8')
    for w in words:
        in_print = w.lower() in printed.lower() or w in ('India', 'to sort', 'reason', 'storage', 'speeds', 'photos',
                                                         'Intel 4004', 'smart bulb', 'unit of the block diagram')
        found = w.lower() in text.lower()
        if not found:
            bad += 1
            print(f'{sec}: "{w}" promised but not found online')
        if not in_print:
            print(f'{sec}: note: "{w}" is not in the printed text (list it only if the print promises it)')
print('sections', len(PROMISES), 'promises', sum(map(len, PROMISES.values())), 'missing', bad)
raise SystemExit(1 if bad else 0)
