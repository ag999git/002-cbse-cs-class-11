"""Chapter 16, rule 6.37 (online plan ch16-online-plan-v11-1.md, O-F, 21 Dec 2026; Chapter 15's check, tools/ch15_repeats.py): does any online question repeat a
question printed in the newest book version (v12)? An online item that only shows the flowchart of a printed program is
allowed (6.37); everything else that repeats is reported.

What counts as printed: the Exam Corner, the 28 objective questions, Check yourself, Q1-Q20, the Exam Bytes (from the newest
ch16-python-modules-vN.md). Two kinds of evidence:
  1. an expression with a literal in it (a quoted string or a number inside a call or brackets), at least 8 characters,
     printed as the subject of a question, found again in an online question block;
  2. a printed program (a labelled block of the question part) whose lines, without blanks and comments, appear in the
     same order in an online block.
Online blocks: every question of questions/*.md, the homework sheets, the notebook cells, the practice and challenge
pages, the Sometimes-asked page, the section pages and the See-it pages.
Run:  py -3.12 tools/ch16_repeats.py   (prints the hits; exit code 0 always: the hits are read by hand)"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch16_common import D, chapter_md  # noqa: E402

MD = chapter_md()
ROOT = D.parents[2]


def printed_part():
    """From 'Check yourself' blocks and the questions part (objective questions to the end)."""
    i = MD.index('## Exam Corner')
    cy = '\n'.join(m.group(0) for m in re.finditer(r'\*\*Check yourself\*\*.*?(?=\n## |\n### |\Z)', MD[:i], re.S))
    by = '\n'.join(re.findall(r'::: byte\n(.*?)\n:::', MD, re.S))
    return MD[i:] + '\n' + cy + '\n' + by


LIT = re.compile(r'"[^"]*"|\'[^\']*\'|\d')


def keys(text):
    out = set()
    for c in re.findall(r'`([^`\n]{8,})`', text):
        c = c.strip()
        if ('(' in c or '[' in c) and LIT.search(c) and not c.startswith(('print(', 'input(')):
            out.add(c)
    return out


def programs(text):
    progs = []
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', text, re.S):
        lines = [ln.split('  #')[0].rstrip() for ln in m.group(2).split('\n') if ln.strip() and not ln.strip().startswith('#')]
        if len(lines) >= 3:
            lab = re.search(r'label=(.*)$', m.group(1))
            progs.append((lab.group(1) if lab else '?', lines))
    return progs


def online_blocks():
    files = sorted((D / 'questions').glob('[01][0-9]-*.md')) + [D / f for f in (
        'homework-sheets.md', 'homework-answer-key.md', 'sometimes-asked-more-on-modules.md', 'see-it-import-visualiser.md',
        'see-it-random-lab.md', 'see-it-possible-outputs-explorer.md', 'see-it-mean-median-mode.md',
        'beyond-more-about-modules.md', 'bridge-to-class-xii.md')] + sorted(D.glob('more-16-*.md'))
    for f in files:
        t = f.read_text(encoding='utf-8')
        for b in re.split(r'(?m)^(?=\*\*Q\d+\.\*\*|\*\*\d+\.\*\*|#{2,3} )', t):
            if b.strip():
                yield f.name, b
    for nb in sorted((ROOT / 'notebooks').glob('ch16*.ipynb')):
        for cell in json.loads(nb.read_text(encoding='utf-8'))['cells']:
            yield nb.name, ''.join(cell['source'])


def norm(ln):
    return re.sub(r'\s+', ' ', ln.strip())


def main():
    P = printed_part()
    K = keys(P)
    progs = programs(P)
    hits = []
    for name, b in online_blocks():
        found = sorted(k for k in K if k in b)
        if found:
            hits.append((name, 'expr', found, b.strip().split('\n')[0][:110]))
        bl = [norm(x) for x in b.split('\n') if x.strip()]
        for lab, lines in progs:
            want = [norm(x) for x in lines]
            j = 0
            for x in bl:
                if j < len(want) and x.endswith(want[j]):
                    j += 1
            if j == len(want):
                hits.append((name, 'program', [lab], b.strip().split('\n')[0][:110]))
    for h in hits:
        print(' | '.join([h[0], h[1], '; '.join(h[2]), h[3]]))
    print(len(K), 'printed expressions,', len(progs), 'printed programs,', len(hits), 'hits')


if __name__ == '__main__':
    main()
