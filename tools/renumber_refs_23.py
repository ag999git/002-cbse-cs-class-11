"""Chapter references on the website after the 23-chapter plan (28-29 Nov 2026): each old "Chapter N" on the pages of
Chapters 1-6 and Get started, judged by its topic (data types stay 7; operators -> 8; errors -> 11; strings 12, lists 13,
tuples 14, dictionaries 15, modules 16; Unit III 17-20). Each fix is applied to the page AND to the generator that
writes it (tools/*.py), so that running a generator again cannot bring the old number back. Every pair must be found
in at least one page. Run from the repository root:  python tools/renumber_refs_23.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [p for d in ('book/unit-1', 'book/unit-2/005-ch05-problem-solving', 'book/unit-2/006-ch06-getting-started-with-python',
                     'book/get-started') for p in (ROOT / d).rglob('*.md')]
TOOLS = [p for p in (ROOT / 'tools').glob('*.py') if p.name != Path(__file__).name]

FIX = [
    ('(digital footprints, Chapter 16)', '(digital footprints, Chapter 17)'),
    ('## Cyber links, in full (Chapter 18)', '## Cyber links, in full (Chapter 19)'),
    ('like the Trojan horse; Chapter 18.', 'like the Trojan horse; Chapter 19.'),
    ('Chapter 19 (technology and society)', 'Chapter 20 (technology and society)'),
    ('math, random, statistics (Chapter 15)', 'math, random, statistics (Chapter 16)'),
    ('Python modules are taught fully in Chapter 15.', 'Python modules are taught fully in Chapter 16.'),
    ('| Class XI syllabus (Chapter 15) |', '| Class XI syllabus (Chapter 16) |'),
    ('**run-time errors** (Chapter 8)', '**run-time errors** (Chapter 11)'),
    ('(Chapters 5 and 8)', '(Chapters 5 and 11)'),
    ('is a common way for a **trojan** to get in (Chapter 18)', 'is a common way for a **trojan** to get in (Chapter 19)'),
    ('Useful again in Chapter 11 (strings).', 'Useful again in Chapter 12 (strings).'),
    ('*Chapters 11, 12 and 14 print the string, list and di', '*Chapters 12, 13 and 15 print the string, list and di'),
    ('a syntax error breaks the grammar (Chapter 8)', 'a syntax error breaks the grammar (Chapter 11)'),
    ('Chapter 8 explains why, and the three k', 'Chapter 11 explains why, and the three k'),
    ('Chapter 11 (Strings) uses these strings.', 'Chapter 12 (Strings) uses these strings.'),
    ('equality is tested with `==` (Chapter 7)', 'equality is tested with `==` (Chapter 8)'),
    ('`=` assigns; `==` tests equality (Chapter 7)', '`=` assigns; `==` tests equality (Chapter 8)'),
    ('it is floor division (Chapter 7)', 'it is floor division (Chapter 8)'),
    ('Some use things you meet fully in Chapter 7', 'Some use things you meet fully in Chapters 7 and 8'),
    ('len() gives the number of characters (Chapter 11)', 'len() gives the number of characters (Chapter 12)'),
    ('A comparison gives True or False (Chapter 7)', 'A comparison gives True or False (Chapter 8)'),
    ('**Privacy note (Chapter 16).**', '**Privacy note (Chapter 17).**'),
]
EXPECT_PAGE_COUNT = {'| Class XI syllabus (Chapter 15) |': 3}

page_hits, tool_hits = {}, {}
for files, store in ((PAGES, page_hits), (TOOLS, tool_hits)):
    for p in files:
        s = p.read_text(encoding='utf-8')
        t = s
        for a, b in FIX:
            n = t.count(a)
            if n:
                store.setdefault(a, []).append((p.name, n))
                t = t.replace(a, b)
        if t != s:
            p.write_text(t, encoding='utf-8')
for a, _ in FIX:
    assert a in page_hits, ('not found on any page', a)
    want = EXPECT_PAGE_COUNT.get(a, 1)
    got = sum(n for _, n in page_hits[a])
    assert got == want, (a, got, want)
for a, _ in FIX:
    print(f'{a[:58]:60} pages {page_hits[a]}  tools {tool_hits.get(a, "-")}')
# what is left: only references that are right by topic
left = set()
for p in PAGES:
    for m in re.finditer(r'Chapters? (?:\d+(?:, | and )?)+', p.read_text(encoding='utf-8')):
        if any(7 <= int(x) <= 23 for x in re.findall(r'\d+', m.group(0))):
            left.add((p.name, m.group(0).strip()))
print('left (checked by topic: data types 7, decisions and loops 9-10):', sorted(left))
