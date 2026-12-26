"""The website copy of the front-matter table "Syllabus and chapters" (8 Dec 2026, Anurag D1: online copy).

Reads the printed source (made and checked by
01-all-chapters-of-cbse-11/front-matter/tools/make_syllabus_table_v1.py) and writes book/syllabus-and-chapters.md,
with every section number linked to its chapter's home page. Run that script first.
"""
import glob, os, re, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SRC = os.path.join(REPO, '..', '..', '01-all-chapters-of-cbse-11', 'front-matter', 'syllabus-to-chapters-v3.md')   # 26 Dec 2026: v3 (the marks, the examination at a glance; website for v51, W4)
OUT = os.path.join(REPO, 'book', 'syllabus-and-chapters.md')

CH = {}
for d in glob.glob(os.path.join(REPO, 'book', 'unit-*', '0*-ch*')) + glob.glob(os.path.join(REPO, 'book', 'practical', '0*')):
    n = int(re.match(r'(\d+)-', os.path.basename(d)).group(1))
    CH[n] = os.path.relpath(os.path.join(d, 'index.md'), os.path.join(REPO, 'book')).replace('\\', '/')
assert sorted(CH) == list(range(1, 24)), sorted(CH)

def link_where(cell):
    def one(m):
        if m.group(1):
            return f'[Chapter {m.group(1)}]({CH[int(m.group(1))]})'
        return f'[{m.group(0)}]({CH[int(m.group(2))]})'
    return re.sub(r'Chapter (\d+)|(\d+)\.\d+', one, cell)

src = open(SRC, encoding='utf-8').read()
lines = src.splitlines()
out = []
for line in lines:
    if line.startswith('{cols='):
        continue
    if line.startswith('# '):
        out.append('# Syllabus and chapters')
        out.append('')
        out.append('*This table is printed at the front of the book. Click a section number to open its chapter.*')
        continue
    if line.startswith('| ') and not line.startswith('| Syllabus') and not line.startswith('| **'):
        cells = line.strip('|').split(' | ')
        cells[1] = link_where(cells[1])
        line = '| ' + ' | '.join(c.strip() for c in cells) + ' |'
    m = re.match(r'- \*\*(\d+)\.(\d+)\*\* (.*)', line)
    if m:
        line = f'- **[{m.group(1)}.{m.group(2)}]({CH[int(m.group(1))]})** {m.group(3)}'
    out.append(line)
text = '\n'.join(out) + '\n'
# 26 Dec 2026 (W4): Model paper 1 linked to its online page
assert text.count('so does Model paper 1 at the end') == 1
text = text.replace('so does Model paper 1 at the end', 'so does [Model paper 1](model-papers/paper-1-answers.md) at the end')
# checks: every row kept, every link target exists, no internal codes
assert text.count('\n| ') == src.count('\n| ') - 0, 'rows lost'
for t in re.findall(r'\]\(([^)]+)\)', text):
    assert os.path.exists(os.path.join(REPO, 'book', t)), t
assert not re.search(r'\b(BM|D)\d+\b(?!\))', text), 'internal code'
open(OUT, 'w', encoding='utf-8').write(text)
print('written', OUT, len(re.findall(r'\]\(', text)), 'links')
