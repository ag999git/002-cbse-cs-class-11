"""The Exam Bytes page of every chapter, from the printed v51 (26 Dec 2026; website plan
01-all-chapters-of-cbse-11/website-update-for-v51-plan-v1.md, W1, approved "approved, start the website for v51").

v51 is the book at the printer's final size (printed area 7.4 x 9.75 in, 10.5 pt). The 231 Exam Bytes of v50 were placed
again by program; 75 found no gap and left print. They stay online. Each chapter's page `revise-exam-bytes.md` lists:
  - the bytes printed in v51, in the book's order, each under the place where it is printed (as exam_bytes_v50.py did);
  - then, under "Online only (not in the printed book)", the bytes of v50 that v51 does not print, each with the place
    where v50 printed it.
Asserted for every chapter: the printed bytes are exactly those of v51; printed + online-only are exactly the bytes of
v50 (none lost, none new), so the 231 flashcards of exam_byte_cards_v50.py still match.
exam_bytes_v50.build() now calls build() here, so the chapter generators that call it make this page.
Run from the repository root:  python tools/exam_bytes_v51.py   (all twenty)   or   python tools/exam_bytes_v51.py 16"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exam_bytes_v50 as E50  # noqa: E402

BOOK, SITE = E50.BOOK, E50.SITE


def chapter_file(n):
    hit = [d for d in BOOK.glob(f'ch{n:02d}-*') if d.is_dir() and (d / f'{d.name}-v51.md').exists()]
    assert len(hit) == 1, n
    return hit[0] / f'{hit[0].name}-v51.md'


def norm(t):
    return re.sub(r'\s+', ' ', t).strip()


def blocks(n):
    old = E50.chapter_file
    try:
        E50.chapter_file = chapter_file
        return E50.blocks(n)
    finally:
        E50.chapter_file = old


def split(n):
    """(printed in v51, online only) as lists of (where, title, body)."""
    b51, b50 = blocks(n), E50.blocks(n)
    k51 = [norm(t + ' ' + b) for _, t, b in b51]
    k50 = [norm(t + ' ' + b) for _, t, b in b50]
    assert len(set(k50)) == len(k50) and len(set(k51)) == len(k51), n
    assert set(k51) <= set(k50), (n, 'a byte in v51 that v50 does not have')
    online = [x for x, k in zip(b50, k50) if k not in set(k51)]
    assert len(b51) + len(online) == len(b50), n
    return b51, online


def build(n):
    """Write the chapter's revise-exam-bytes.md; return the number of bytes (printed + online only)."""
    P, O = split(n)
    total = len(P) + len(O)
    assert total, n
    if O:
        one = len(O) == 1
        intro = (f'Here are all {total} of them: the {len(P)} printed in the book, with their sections, and {len(O)} more '
                 + ('that is online only (the book had no room for it on the page).' if one else
                    'that are online only (the book had no room for them on the page).'))
    else:
        intro = f'Here are all {total} of them, with their sections.'
    t = (f'# Revise: Exam Bytes of Chapter {n}\n\n*Chapter {n} · Revise. The book prints short exam tips in boxes '
         f'marked **Exam Byte**: where marks are won or lost. {intro}*\n\n')
    for where, title, body in P:
        t += f'## {where}: {title}\n\n{body}\n\n'
    if O:
        t += '## Online only (not in the printed book)\n\n'
        for where, title, body in O:
            t += f'### {where}: {title}\n\n{body}\n\n'
    t += 'Each Exam Byte is also a card on the [flashcards page](flashcards.md).\n'
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t)
    (E50.site_folder(n) / 'revise-exam-bytes.md').write_text(t, encoding='utf-8', newline='\n')
    return total


if __name__ == '__main__':
    todo = [int(a) for a in sys.argv[1:]] or list(range(1, 21))
    tp = to = 0
    for n in todo:
        P, O = split(n)
        build(n)
        tp += len(P); to += len(O)
        print(f'Chapter {n}: {len(P)} printed, {len(O)} online only')
    print('printed', tp, 'online only', to, 'total', tp + to)
    if len(todo) == 20:
        assert (tp, to) == (156, 75), (tp, to)
