"""The online "whole map" page of a chapter (P1, decided by Anurag on 29 Nov 2026), for Chapters 1-5 and later ones.
(Chapter 6's page was made first, by tools/ch06_map_page.py, in the same form.)

Reads, from the chapter folder of the book:
  chNN-map-vN.md          the map table (sections, concepts, markers): the order of the page
  chNN-map-details-vN.md  everything about each concept, in blocks:
        ## 1.1 Data, information
        Idea: the concept in one sentence.
        - a key point
        - another key point
        Analogy: ...            (optional)
        Mistake: ...            (optional)
        Exam: ...               (optional)
        Read: Link text -> page.md; Other text -> ../../get-started/x.md      (optional)
Writes book/<unit>/<chapter folder>/revise-chapter-map.md and copies the opening-map picture.
Checks: the details cover exactly the concepts of the map table, in order; every link points to a page that exists.
Run from the repository:  python tools/chapter_map_page.py 1   (add --nopicture for a chapter whose book prints no map)
"""
import re
import shutil
import sys
from html import escape
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BOOK = REPO / 'book'
CHAPTERS = REPO.parent.parent / '01-all-chapters-of-cbse-11'



def built_url(t):
    """19 Dec 2026: a link inside raw HTML is not converted by MkDocs, so "x.md" led nowhere on the built site.
    The page is served at .../revise-chapter-map/, so "x.md" becomes "../x/" and "a/index.md" becomes "../a/"."""
    path, _, frag = t.partition('#')
    if path.endswith('index.md'):
        path = path[:-len('index.md')]
    elif path.endswith('.md'):
        path = path[:-3] + '/'
    return '../' + path + ('#' + frag if frag else '')

def md_inline(s):
    parts = re.split(r'(`[^`]+`)', s)
    return ''.join(f'<code>{escape(p[1:-1])}</code>' if p.startswith('`') else escape(p) for p in parts)


def load_table(path):
    t = path.read_text(encoding='utf-8')
    title = re.search(r'^Title:\s*(.+)$', t, re.M).group(1).strip()
    rows, inward, part = [], [], None
    for line in t.splitlines():
        if line.startswith('## '):
            part = line[3:].strip()
        elif line.startswith('|') and not re.match(r'^\|\s*-', line) and not line.startswith('| Section') \
                and not line.startswith('| Concept'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if part == 'Before you start':
                inward.append(cells)
            elif part == 'Sections':
                rows.append(cells)
    sections = []
    for sec, ttl, concept, marks, fact in rows:
        if sec:
            sections.append((sec, ttl, []))
        sections[-1][2].append(concept)
    return title, inward, sections


def load_details(path):
    blocks, cur = {}, None
    for line in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'^## (\d+\.\d+) (.+)$', line)
        if m:
            cur = {'sec': m.group(1), 'points': [], 'links': []}
            blocks[m.group(2).strip()] = cur
            continue
        if cur is None or not line.strip():
            continue
        if line.startswith('- '):
            cur['points'].append(line[2:].strip())
        else:
            k, _, v = line.partition(':')
            k = k.strip()
            assert k in ('Idea', 'Analogy', 'Mistake', 'Exam', 'Read'), f'unknown line: {line}'
            if k == 'Read':
                for item in v.split(';'):
                    text, _, target = item.partition('->')
                    cur['links'].append((text.strip(), target.strip()))
            else:
                cur[k] = v.strip()
    return blocks


def concept_html(name, d):
    rows = [f'<p class="cm-idea">{md_inline(d["Idea"])}</p>']
    if d['points']:
        rows.append('<ul>' + ''.join(f'<li>{md_inline(p)}</li>' for p in d['points']) + '</ul>')
    if 'Analogy' in d:
        rows.append(f'<p><span class="cm-tag cm-a">A</span> <b>Analogy:</b> {md_inline(d["Analogy"])}</p>')
    if 'Mistake' in d:
        rows.append(f'<p><span class="cm-tag cm-p">!</span> <b>Common mistake:</b> {md_inline(d["Mistake"])}</p>')
    if 'Exam' in d:
        rows.append(f'<p><b>Exam:</b> {md_inline(d["Exam"])}</p>')
    more = [f'book, section {d["sec"]}'] + [f'<a href="{built_url(t)}">{escape(n)}</a>' for n, t in d['links']]
    rows.append('<p class="cm-more"><b>Read more:</b> ' + ' · '.join(more) + '</p>')
    return (f'<div class="cm-row"><div class="cm-concept">{escape(name)}</div>'
            f'<div class="cm-detail">{"".join(rows)}</div></div>')


def build(n, picture=True):
    folder = next(CHAPTERS.glob(f'ch{n:02d}-*'))
    # 30 Nov 2026: the newest version by NUMBER (v10 after v9), and the opening-map picture of the same version
    vnum = lambda p: [int(x) for x in re.findall(r'\d+', p.stem.split('-v')[-1])]
    table = max(folder.glob(f'ch{n:02d}-map-v*.md'), key=vnum)
    details = max(folder.glob(f'ch{n:02d}-map-details-v*.md'), key=vnum)
    open_png = f'c{n:02d}-map-open-v{vnum(table)[0]}.png'
    if not (folder / 'images' / open_png).exists():
        open_png = f'c{n:02d}-map-open-v1.png'
    title, inward, sections = load_table(table)
    d = load_details(details)
    order = [c for _, _, cs in sections for c in cs]
    assert list(d) == order, f'details and map table differ:\n{list(d)}\n{order}'
    page_dir = next(BOOK.glob(f'unit-*/{n:03d}-ch{n:02d}-*'))
    page = page_dir / 'revise-chapter-map.md'
    for c in order:
        assert 'Idea' in d[c], c
        for _, t in d[c]['links']:
            assert (page_dir / t).resolve().exists(), f'{c}: link {t} does not exist'
    img_dir = BOOK / 'assets' / 'images' / f'ch{n:02d}'
    img_dir.mkdir(exist_ok=True)
    out = ['---', 'hide:', '  - toc', '---', '', f'# Chapter {n}: the whole map', '']
    rest = ('the section, its concepts, and for each concept the idea in one line, the key points, the analogy '
            '(**A**), the common mistake (**!**), how often the exam asks it, and where to read more. Use it to revise '
            'before a test, or to find where something was explained.')
    if picture:
        shutil.copy(folder / 'images' / open_png, img_dir / open_png)
        out += [f'This is the map from the first page of Chapter {n}, {escape(title)}, with **everything about every '
                'concept**. Below the picture, each section has its own map, read from left to right: ' + rest, '',
                f'![The opening map of Chapter {n}](../../assets/images/ch{n:02d}/{open_png})', '']
    else:
        # 19 Dec 2026: the book prints no map from this chapter's review on (rule 6.24; S1, S2); the map is online only
        out += [f'This is the map of Chapter {n}, {escape(title)}, with **everything about every concept**. Each '
                'section has its own map, read from left to right: ' + rest, '']
    if inward:
        items = []
        for concept, where in inward:
            m = re.match(r'Ch (\d+) · (\d+\.\d+)', where)
            items.append(f'{concept} (Chapter {m.group(1)}, section {m.group(2)})')
        out += ['**Before you start**, from earlier chapters: ' + ' · '.join(items) + '.', '']
    for sec, ttl, cs in sections:
        out += [f'## {sec} {ttl}', '',
                f'<div class="cm-map"><div class="cm-section">{sec}<br>{escape(ttl)}</div><div class="cm-list">'
                + ''.join(concept_html(c, d[c]) for c in cs) + '</div></div>', '']
    page.write_text('\n'.join(out), encoding='utf-8')
    print('wrote', page.relative_to(REPO), f'({len(order)} concepts, links checked)')


if __name__ == '__main__':
    build(int(sys.argv[1]), picture='--nopicture' not in sys.argv)
