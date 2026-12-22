"""Chapter 18 online pages: what every generator shares (7 Dec 2026; adapted from ch17_common.py). Pages go to
book/unit-3/018-ch18-intellectual-property-and-open-source/. No programs in print: the checks here are on the text (no
company, brand or app names; open-source projects only as in print: Python, Linux, LibreOffice; example addresses only;
every answer with its reason; no printed question repeated) and on the outside facts: in_source() asserts that a quoted
phrase is in the official text saved in the chapter folder (the Acts' PDFs; ch18-facts-checked-v1-1.md and -v4-1.md
for the web pages read on 6-7 Dec)."""
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-3' / '018-ch18-intellectual-property-and-open-source'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch18'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch18-intellectual-property-and-open-source'
PYV = sys.version.split()[0]
REL = '../../assets/images/ch18'
CHECKED = '7 December 2026'
FOOT = ('\n---\n\n*Chapter 18 names no company, brand or app; the only software named are open-source projects (Python, '
        'Linux, LibreOffice). Every law quoted on this page was checked against its official text on ' + CHECKED +
        '; this page explains the law for a student and is not legal advice.*\n')
checks = [0]

BANNED = ['Google', 'Facebook', 'Instagram', 'WhatsApp', 'YouTube', 'Twitter', 'Chrome', 'Firefox', 'Safari', 'Amazon',
          'Flipkart', 'Snapchat', 'Telegram', 'Dropbox', 'OneDrive', 'Yahoo', 'Microsoft', 'Apple', 'Android', 'iPhone',
          'Skype', 'LinkedIn', 'TikTok', 'Zoom', 'Gmail', 'Netflix', 'Paytm', 'Nike', 'Adidas', 'Adobe', 'Photoshop',
          'Acrobat', 'Windows', 'Tally', 'Quick Heal', 'Quickheal', 'Ubuntu', 'Fedora', 'MySQL', 'Norton', 'Disney',
          'Kipling', 'Wikipedia', 'GitHub', 'Oracle', 'IBM', 'Netscape']
SOURCES = {'copyright': 'source-copyright-act-1957-ipindia.pdf', 'trademarks': 'source-trade-marks-act-1999-ipindia.pdf',
           'designs': 'source-designs-act-2000-ipindia.pdf', 'gi': 'source-gi-act-1999-ipindia.pdf'}


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


@lru_cache(None)
def source_text(key):
    out = subprocess.run(['pdftotext', str(CH / SOURCES[key]), '-'], capture_output=True, check=True).stdout
    t = out.decode('utf-8', 'replace')
    # the official PDFs mark amended words with the editors' brackets: "4[sixty years]", "3[***]"; the words are kept
    t = re.sub(r'\d*\[\*+\]', '', t)
    t = re.sub(r'\d+\[', '', t).replace(']', '')
    t = re.sub(r'(\w)-[ \t]*\r?\n\s*(\w)', r'\1-\2', t)     # "sub-" at a line end + "inspector": "sub-inspector"
    return flat(t)


@lru_cache(None)
def facts_text():
    return flat((CH / 'ch18-facts-checked-v1-1.md').read_text(encoding='utf-8') + ' ' +
                (CH / 'ch18-facts-checked-v4-1.md').read_text(encoding='utf-8'))


def in_source(key, phrase):
    """A quoted phrase must be in the official text: an Act's PDF ('copyright', 'trademarks', 'designs', 'gi'), or the
    facts files ('facts': the web pages read on 6-7 Dec, quoted there word for word)."""
    hay = facts_text() if key == 'facts' else source_text(key)
    # a hyphen at a line end is dropped by pdftotext ("subinspector"): compare with hyphens ignored on both sides too
    ok(flat(phrase) in hay or flat(phrase).replace('-', '') in hay.replace('-', ''), f'not in {key}: {phrase}')
    return phrase


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 18 · {label}. {intro}*\n\n'


def page_check(name, text):
    """No banned name; only example web addresses besides the official sites cited; no internal codes."""
    body = re.sub(r'\(https?://[^)]*\)|`https?://[^`]*`|https?://\S+', '', text)
    for b in BANNED:
        # a long name is also caught inside a longer word ("YouTuber"); a short one only as a word ("Zoom", not "zooming")
        pat = re.escape(b) if len(b) >= 6 else r'(?<![A-Za-z])' + re.escape(b) + r'(?![A-Za-z])'
        ok(not re.search(pat, body), f'{name}: banned name {b!r}')
    for addr in re.findall(r'\bwww\.[a-z0-9.-]+\.[a-z]+\b', body):
        ok(addr.endswith('.example'), f'{name}: web address {addr} is not an example name')
    ok(not re.search(r'\b(BM\d|O-[A-J]\b|D1\d\b|A[23][0-9]\b|J1?\d\b|N-[a-g]\b|W[1-4]\b)', body), f'{name}: internal code')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), f'{name}: control character')


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    full = text + (FOOT if foot else '')
    page_check(name, full)
    p.write_text(full, encoding='utf-8')
    print('wrote', name)


def pic(name, alt, width=680):
    ok((IMG / name).exists(), f'missing picture {name}: run tools/ch18_pictures.py first')
    return f'![{alt}]({REL}/{name}){{ width="{width}" }}\n\n'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


def page_note(md):
    """The opening note of a whole Sometimes-asked or Further-study page (the site's banner already marks it)."""
    return md.strip() + '\n\n'


def sometimes_box(md):
    return ('<div class="syl-box syl-box--sometimes" markdown="1">\n<p class="syl-box__label">Sometimes asked</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def further_box(md):
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def answer_box(md, title='The answer (try first)'):
    return f'??? success "{title}"\n\n' + ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n')) + '\n'


def try_it(title, md):
    return f'!!! example "Try it: {title}"\n\n' + ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n')) + '\n'


def chapter_md():
    """The newest printed chapter, ch18-intellectual-property-and-open-source-vN.md."""
    v = max(CH.glob('ch18-intellectual-property-and-open-source-v*.md'),
            key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


def printed_questions():
    """The printed questions' text (for the no-repeat check, rule 6.37)."""
    t = chapter_md()
    t = t[t.index('## Exam Corner'):]
    qs = []
    for ln in t.split('\n'):
        m = re.match(r'\*\*(?:Q?\d+\.|Define\.|Differentiate\.|Explain\.|Expand\.|Short note\.)\*\*\s*(.*)', ln)
        if m:
            qs.append(re.sub(r'\s*\[\d\]$', '', m.group(1)).strip())
    t = chapter_md()
    for m in re.finditer(r'^\(([12])\) (.+)$', t[:t.index('## Exam Corner')], re.M):
        qs.append(m.group(2).strip())
    return qs


def norm(s):
    return re.sub(r'[^a-z0-9 ]', '', re.sub(r'\*|`|_', '', s.lower())).strip()


def not_printed(q, printed):
    n = norm(q)
    for p in printed:
        ok(n != norm(p) and not (len(norm(p)) > 30 and norm(p) in n), f'repeats a printed question: {q!r}')
