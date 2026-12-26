"""FM9 (26 Dec 2026): what is online for every chapter, counted from the website's own files.
Questions: the total the chapter's questions/index.md states, asserted to equal a count of the items: every **Qn.** item plus
the case studies, each counted once or by its parts, as its page title says (Chapters 1 and 3 count the parts in the index).
Flashcards: rows of book/flashcards/chNN.csv (no header row). Interactive: the see-it-*.md pages. Notebook: notebooks/chNN-*.ipynb.
Writes tools/online_counts_fm9.json; run: py -3.12 tools/online_counts_fm9.py"""
import csv, json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
B = R / 'book'
rows = []
for d in sorted(B.glob('unit-*/0[0-2][0-9]-ch*')):
    n = int(d.name[:3])
    q = cases = parts = 0
    for f in sorted((d / 'questions').glob('[01][0-9]-*.md')):
        t = f.read_text(encoding='utf-8')
        q += len(re.findall(r'^\*\*Q\d+\.', t, re.M))
        c = len(re.findall(r'^(?:## Case \d+|\*\*Case \d+\.\*\*)', t, re.M))
        cases += c
        m = (re.search(r'^# .*\((\d+)\)', t, re.M) or re.search(r'(\d+) questions', t)) if c else None   # its parts, if it says
        parts += int(m.group(1)) if m else c
    ix = (d / 'questions' / 'index.md').read_text(encoding='utf-8')
    m = re.search(r'^# .*\((\d+)\)', ix, re.M) or re.search(r'(\d+) questions', ix)
    stated = int(m.group(1))
    assert stated in (q + cases, q + parts), (n, stated, q, cases, parts)
    with open(B / 'flashcards' / f'ch{n:02d}.csv', encoding='utf-8', newline='') as fh:
        cards = sum(1 for row in csv.reader(fh) if row)
    see = len(list(d.glob('see-it-*.md')))
    nb = len(list((R / 'notebooks').glob(f'ch{n:02d}-*.ipynb')))
    flow = any(d.glob('*flowchart*'))
    rows.append(dict(ch=n, questions=stated, q=q, cases=cases, parts=parts, cards=cards, interactive=see, notebooks=nb,
                     flowcharts=flow, cheat=(d / 'revise-cheat-sheet.md').exists(), glossary=(d / 'glossary.md').exists(),
                     bytes=(d / 'revise-exam-bytes.md').exists(), homework=(d / 'homework-sheets.md').exists()))
assert [r['ch'] for r in rows] == list(range(1, 21))
for r in rows:
    print(r)
print('total questions', sum(r['questions'] for r in rows), 'cards', sum(r['cards'] for r in rows),
      'interactive', sum(r['interactive'] for r in rows), 'notebooks', sum(r['notebooks'] for r in rows))
(R / 'tools' / 'online_counts_fm9.json').write_text(json.dumps(rows, indent=1), encoding='utf-8')
