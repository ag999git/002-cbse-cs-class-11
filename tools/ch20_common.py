"""Chapter 20 online pages: what every generator shares (8 Dec 2026; adapted from ch19_common.py; online plan
ch20-online-plan-v3-1.md, O-A to O-H approved). Pages go to book/unit-3/020-ch20-e-waste-technology-and-society/.
No code in this chapter. The checks are on the text:
  - no company, brand or app names (6.18); no web address except the official cybercrime.gov.in;
  - people-first words (plan D11): never "handicapped", "suffering from", "wheelchair-bound", "specially abled";
  - no "polluter pays", no Environment (Protection) Act, no right to repair (Anurag, 8 Dec: no official text that
    states them; not mentioned online);
  - no internal codes; no control characters; every answer with its reason; no printed question repeated (6.37);
  - outside facts: fact(code) asserts that the fact is in ch20-facts-checked-v1-1.md (each checked there against its
    official text in 095-e-waste: the E-Waste Rules 2022, CPCB, PIB, the CBSE circular, the RPwD Act, WHO, NCERT)."""
import re
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-3' / '020-ch20-e-waste-technology-and-society'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch20'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch20-e-waste-technology-and-society'
PYV = sys.version.split()[0]
REL = '../../assets/images/ch20'
CHECKED = '8 December 2026'
FOOT = ('\n---\n\n*Chapter 20 names no company, brand or app. Every fact from outside the book on this page was checked '
        'on ' + CHECKED + ' against its official text: the E-Waste (Management) Rules, 2022 (Gazette of India), the '
        'Central Pollution Control Board, the Press Information Bureau, CBSE Circular Acad-59/2026, the Rights of Persons '
        'with Disabilities Act, 2016, the World Health Organization and NCERT. This page explains them for a student and '
        'is not legal advice.*\n')
checks = [0]

BANNED = ['Google', 'Facebook', 'Instagram', 'WhatsApp', 'YouTube', 'Twitter', 'Chrome', 'Firefox', 'Safari', 'Amazon',
          'Flipkart', 'Apple', 'Android', 'iPhone', 'Microsoft', 'Windows', 'Samsung', 'Dell', 'Lenovo', 'Nokia', 'Sony',
          'Narrator', 'TalkBack', 'VoiceOver', 'NVDA', 'JAWS', 'Alexa', 'Siri', 'Cortana', 'Attero', 'Karo Sambhav',
          'Namo', 'Cerebra', 'Wikipedia', 'Scratch', 'Linux', 'Major System']
NOT_SAID = ['polluter pays', 'Polluter pays', 'Polluter Pays', 'Environment (Protection) Act', 'Environmental Protection Act',
            'right to repair', 'Right to repair', 'Right to Repair']
NOT_PEOPLE_FIRST = ['handicapped', 'suffering from', 'wheelchair-bound', 'confined to a wheelchair', 'specially abled',
                    'differently abled', 'the disabled', 'the blind ']


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


@lru_cache(None)
def facts():
    t = (CH / 'ch20-facts-checked-v1-1.md').read_text(encoding='utf-8')
    rows = {}
    for ln in t.splitlines():
        m = re.match(r'\| ([A-Z]\d+) \| (.+)', ln)
        if m:
            rows[m.group(1)] = flat(m.group(2))
    return rows


def fact(code, *needles):
    """The fact numbered `code` of the facts file must contain every needle (the number or words used on the page)."""
    row = facts().get(code)
    ok(row is not None, f'no fact {code}')
    for n in needles:
        ok(flat(n) in row, f'fact {code} does not say {n!r}')
    return ''


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 20 · {label}. {intro}*\n\n'


def page_check(name, text):
    body = re.sub(r'\(https?://[^)]*\)|`https?://[^`]*`|https?://\S+', '', text)
    body_nojs = re.sub(r'<script[\s\S]*?</script>', '', body)
    for b in BANNED:
        pat = r'(?<![A-Za-z])' + re.escape(b) + r'(?![A-Za-z])'   # whole words ("Cerebral palsy" is not "Cerebra")
        ok(not re.search(pat, body), f'{name}: banned name {b!r}')
    for w in NOT_SAID + NOT_PEOPLE_FIRST:
        ok(w not in body, f'{name}: must not say {w!r}')
    for addr in re.findall(r'\b(?:www\.)?[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|in|net|org|co|io|info|gov\.in)\b', body):
        ok(addr.endswith('cybercrime.gov.in'), f'{name}: real web address {addr}')
    ok(not re.search(r'\b(BM\d|O-[A-H]\b|D1\d\b|A2[0-9]\b|[EHCDG]\d\d?\b(?![.\d])|M[1-5]\b|V[1-8]\b|R[1-9]\b)',
                     body_nojs), f'{name}: internal code ' + str(re.search(
                         r'\b(BM\d|O-[A-H]\b|D1\d\b|A2[0-9]\b|[EHCDG]\d\d?\b(?![.\d])|M[1-5]\b|V[1-8]\b|R[1-9]\b)', body_nojs)))
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), f'{name}: control character')


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    full = text + (FOOT if foot else '')
    page_check(name, full)
    p.write_text(full, encoding='utf-8')
    print('wrote', name)


def pic(name, alt, width=680):
    ok((IMG / name).exists(), f'missing picture {name}: run tools/ch20_pictures.py first')
    return f'![{alt}]({REL}/{name}){{ width="{width}" }}\n\n'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


def sometimes_box(md):
    return ('<div class="syl-box syl-box--sometimes" markdown="1">\n<p class="syl-box__label">Sometimes asked</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def further_box(md):
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def indent(md):
    return ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n'))


def answer_box(md, title='The answer (try first)'):
    return f'??? success "{title}"\n\n' + indent(md) + '\n'


def try_it(title, md):
    return f'!!! example "Try it: {title}"\n\n' + indent(md) + '\n'


def chapter_md():
    """The newest printed chapter, ch20-e-waste-technology-and-society-vN.md."""
    v = max(CH.glob('ch20-e-waste-technology-and-society-v*.md'),
            key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


def in_chapter(phrase):
    """A phrase said to be the book's own words must be in the printed chapter."""
    ok(flat(phrase) in flat(re.sub(r'\*\*|\*', '', chapter_md())), f'not in the printed chapter: {phrase!r}')
    return phrase


def printed_questions():
    t = chapter_md()
    t2 = t[t.index('## Exam Corner'):]
    qs = []
    for ln in t2.split('\n'):
        m = re.match(r'\*\*(?:Q?\d+\.|Define and explain\.|Define\.|Short note\.|Explain\.|List\.)\*\*\s*(.*)', ln)
        if m:
            qs.append(re.sub(r'\s*\[\d\]$', '', re.sub(r'\s*\*\*Answer\.\*\*.*$', '', m.group(1))).strip())
    for m in re.finditer(r'^\(([12])\) (.+)$', t[:t.index('## Exam Corner')], re.M):
        qs.append(m.group(2).strip())
    return qs


def norm(s):
    return re.sub(r'[^a-z0-9 ]', '', re.sub(r'\*|`|_', '', s.lower())).strip()


def not_printed(q, printed):
    n = norm(q)
    for p in printed:
        ok(n != norm(p) and not (len(norm(p)) > 30 and norm(p) in n), f'repeats a printed question: {q!r}')
