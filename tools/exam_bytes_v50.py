"""The Exam Bytes page of every chapter, from the printed v50 (23 Dec 2026; website plan
01-all-chapters-of-cbse-11/website-update-for-v50-plan-v1.md, section 2, approved "w1 to w5 approved").

v50 is the book at the printer's size (8.5 x 11 in): every chapter corrected, and Exam Bytes added, moved or taken out
to fill the page bottoms (231 in all). Each chapter's page `revise-exam-bytes.md` lists the `::: byte` blocks of its
v50 chapter, in the book's order, each under the place where it is printed: "Section N.x", "Questions" (questions with
answers, quick practice, the Exam Corner), "Start of the chapter" or "End of the chapter". The text is the printed
text; each byte was checked by Python when it was written into the book (lists of corrections, batches 1-4).

Chapters 1-5 had no such page before v50 (they had no Exam Bytes); it is new there (W2).
The page generators of Chapters 6-20 call build(N) from their own exam_bytes(), so that a later run of a generator gives
this page and not the old one.
Run from the repository root:  python tools/exam_bytes_v50.py   (all twenty)   or   python tools/exam_bytes_v50.py 16"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
BOOK = PROJECT / '01-all-chapters-of-cbse-11'
SITE = ROOT / 'book'


def chapter_file(n):
    hit = [d for d in BOOK.glob(f'ch{n:02d}-*') if d.is_dir() and (d / f'{d.name}-v50.md').exists()]
    assert len(hit) == 1, n
    return hit[0] / f'{hit[0].name}-v50.md'


def site_folder(n):
    hit = [d for d in SITE.glob(f'unit-*/{n:03d}-ch{n:02d}-*') if d.is_dir()]
    assert len(hit) == 1, n
    return hit[0]


def blocks(n):
    """(where, title, body) of every byte of the v50 chapter, in order."""
    md = chapter_file(n).read_text(encoding='utf-8')
    sec, out = '', []
    for m in re.finditer(r'(?m)^## ([^\n]+)$|^::: byte\n(.*?)\n:::', md, re.S):
        if m.group(1):
            sec = m.group(1).strip()
            continue
        b = m.group(2).strip()
        mt = re.match(r'\*\*(.+?)\*\*[ \u00a0]?(.*)', b, re.S)
        assert mt, (n, b[:50])
        if re.match(rf'{n}\.\d+ ', sec):
            where = f'Section {sec.split()[0]}'
        elif sec.startswith(('Questions', 'Quick practice', 'Exam Corner')):
            where = 'Questions'
        elif sec.startswith('What the exam asks') or not sec:
            where = 'Start of the chapter'
        else:
            where = 'End of the chapter'
        title, body = mt.group(1).rstrip('.:,?'), mt.group(2).strip()
        if body[:1].islower() or body[:1] in ',;':
            body = f'**{mt.group(1)}**' + ('' if body[:1] in ',;' else ' ') + body
        assert '{qr:' not in body and ':::' not in body, (n, title)
        out.append((where, title, body))
    return out


def count(n):
    return len(blocks(n))


def build(n):
    """Since 26 Dec 2026 (website for v51, W1): the page is made from v51 by exam_bytes_v51.build(), which marks the
    bytes v51 no longer prints; the v50 page writer stays below as build_v50()."""
    import exam_bytes_v51
    return exam_bytes_v51.build(n)


def build_v50(n):
    """Write the chapter's revise-exam-bytes.md from v50 (23 Dec 2026); return the number of bytes."""
    B = blocks(n)
    assert B, n
    t = (f'# Revise: Exam Bytes of Chapter {n}\n\n*Chapter {n} · Revise. The book prints short exam tips in boxes '
         f'marked **Exam Byte**: where marks are won or lost. Here are all {len(B)} of them, with their sections.*\n\n')
    for where, title, body in B:
        t += f'## {where}: {title}\n\n{body}\n\n'
    t += 'Each Exam Byte is also a card on the [flashcards page](flashcards.md).\n'
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t)
    (site_folder(n) / 'revise-exam-bytes.md').write_text(t, encoding='utf-8', newline='\n')
    return len(B)


if __name__ == '__main__':
    todo = [int(a) for a in sys.argv[1:]] or list(range(1, 21))
    total = 0
    for n in todo:
        k = build_v50(n)
        total += k
        print(f'Chapter {n}: {k} Exam Bytes')
    print('total', total)
