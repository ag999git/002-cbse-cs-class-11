"""The "What is online" section of book/how-to-use.md (26 Dec 2026, website for v51, W5).

The printed "How to use this book" v2 (01-all-chapters-of-cbse-11/front-matter/how-to-use-this-book-v2.md) has a table of
what is online for each chapter. This script reads that table, asserts that every number in it equals the count made from
the site by tools/online_counts_fm9.py (run that first), and writes the same table on the site, with every chapter number
linked to its chapter's home page and the other items linked to their pages. The section sits between two marker
comments, so a rerun replaces it and leaves the rest of the page as it is.
Run from the repository root:  python tools/how_to_use_page.py
"""
import glob
import json
import os
import re

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC = os.path.join(REPO, '..', '..', '01-all-chapters-of-cbse-11', 'front-matter', 'how-to-use-this-book-v2.md')
COUNTS = os.path.join(REPO, 'tools', 'online_counts_fm9.json')
OUT = os.path.join(REPO, 'book', 'how-to-use.md')
START, END = '<!-- what-is-online: start (tools/how_to_use_page.py) -->', '<!-- what-is-online: end -->'

CH = {}
for d in glob.glob(os.path.join(REPO, 'book', 'unit-*', '0*-ch*')):
    n = int(re.match(r'(\d+)-', os.path.basename(d)).group(1))
    CH[n] = os.path.relpath(os.path.join(d, 'index.md'), os.path.join(REPO, 'book')).replace('\\', '/')
assert sorted(CH) == list(range(1, 21)), sorted(CH)

src = open(SRC, encoding='utf-8').read().replace('\r\n', '\n')
sec = src.split('## What is online\n', 1)[1].split('\n## ', 1)[0]
rows = {}
for line in sec.splitlines():
    if line.startswith('| ') and not line.startswith('| Chapter'):
        cells = [c.strip() for c in line.strip('|').split('|')]
        rows[cells[0]] = [int(c) for c in cells[1:]]
assert set(rows) == {'Questions', 'Flashcards', '*See it*'}, rows.keys()

counts = {c['ch']: c for c in json.load(open(COUNTS, encoding='utf-8'))}
for name, key in (('Questions', 'questions'), ('Flashcards', 'cards'), ('*See it*', 'interactive')):
    site = [counts[n][key] for n in range(1, 21)]
    assert rows[name] == site, (name, rows[name], site)
tq, tc, ti = (sum(rows[k]) for k in ('Questions', 'Flashcards', '*See it*'))
assert (tq, tc, ti) == (5258, 1188, 47), (tq, tc, ti)
for t, word in ((tq, '5,258 questions'), (tc, '1,188 flashcards'), (ti, '47 *See it* pages')):
    assert word in sec, word          # the printed sentence says the same totals

lines = [START, '', '## What is online for each chapter', '',
         '*The same table is printed in "How to use this book" at the front of the book. Click a chapter number to open '
         'its home page, which lists all its pages.*', '',
         '| Chapter | Questions | Flashcards | *See it* pages |', '|:-:|:-:|:-:|:-:|']
for n in range(1, 21):
    lines.append(f'| [{n}]({CH[n]}) | {rows["Questions"][n - 1]} | {rows["Flashcards"][n - 1]} | {rows["*See it*"][n - 1]} |')
lines.append(f'| **All** | **{tq:,}** | **{tc:,}** | **{ti}** |')
lines += ['', 'Questions come in every type, each with its answer and the reason below it. A *See it* page lets you change '
          'a value and watch what happens. Every chapter also has a glossary and its Exam Bytes, and many have the '
          'flowcharts of their programs, a cheat sheet, homework sheets and a Colab notebook.', '',
          'Also on the site: [Get started](get-started/index.md) (setting up Python), [the syllabus and its chapters]'
          '(syllabus-and-chapters.md), [the model papers](model-papers/index.md) (four more model papers and two '
          'half-yearly papers, with Model paper 1\'s answers), [the practical workbook](practical/021-practical-file/workbook/index.md) and '
          '[the flashcards of every chapter](flashcards/README.md).',
          '', END]
block = '\n'.join(lines)
for t in re.findall(r'\]\(([^)]+)\)', block):
    assert os.path.exists(os.path.join(REPO, 'book', t)), t
assert not re.search(r'\b(BM|D|W|PD)\d+\b', block), 'internal code'

page = open(OUT, encoding='utf-8').read().replace('\r\n', '\n')
if START in page:
    page = page.split(START)[0].rstrip('\n') + '\n\n' + block + page.split(END, 1)[1]
else:
    page = page.rstrip('\n') + '\n\n' + block + '\n'
open(OUT, 'w', encoding='utf-8', newline='\n').write(page)
print('written', OUT, f'{tq} questions, {tc} cards, {ti} See it pages; all equal to the site counts')
