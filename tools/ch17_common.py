"""Chapter 17 online pages: what every generator shares (6 Dec 2026; adapted from ch16_common.py). Pages go to
book/unit-3/017-ch17-digital-footprints-and-netiquette/. The chapter has no programs: the checks here are on the text
(no company, app or browser names; example addresses only; every answer with its reason; no printed question repeated).
The one Python program (a photo's location data, on the Beyond page) is run by a fresh Python 3.12 when the page is
built."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-3' / '017-ch17-digital-footprints-and-netiquette'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch17'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch17-digital-footprints-and-netiquette'
PYV = sys.version.split()[0]
REL = '../../assets/images/ch17'
CHECKED = '6 December 2026'
FOOT = ('\n---\n\n*Chapter 17 has no programs. Every example address on this page comes from the ranges kept for '
        'examples (198.51.100.x, 203.0.113.x, names ending in `.example`); no company, app or browser is named, '
        'except the official places to report a crime.*\n')
checks = [0]

# names that must never appear (rule 6.18: no company, app or browser names); checked on every page written
BANNED = ['Google', 'Facebook', 'Instagram', 'WhatsApp', 'YouTube', 'Twitter', 'Chrome', 'Firefox', 'Safari', 'Edge ',
          'Amazon', 'Flipkart', 'Snapchat', 'Telegram', 'Dropbox', 'OneDrive', 'Yahoo', 'Microsoft', 'Apple', 'Android',
          'iPhone', 'Skype', 'LinkedIn', 'Reddit', 'TikTok', 'Zoom', 'Gmail', 'Outlook', 'Bing', 'Netflix', 'Paytm',
          'PhonePe', 'Myntra', 'Meta ', 'Signal ', 'Incognito', 'incognito', 'DuckDuckGo', 'Tor ', 'Opera']
# IP addresses allowed on the pages: the documentation ranges (RFC 5737) and the private ranges named on Beyond
IP = re.compile(r'\b(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\b')
ALLOWED_IP = ('198.51.100.', '203.0.113.', '192.0.2.', '192.168.', '10.', '127.0.0.1')


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 17 · {label}. {intro}*\n\n'


def page_check(name, text):
    """No banned name; every dotted address an example or private one; no internal codes."""
    body = re.sub(r'\(https?://[^)]*\)|`https?://[^`]*`|https?://\S+', '', text)
    for b in BANNED:
        ok(not re.search(r'(?<![A-Za-z])' + re.escape(b.strip()) + r'(?![A-Za-z])', body), f'{name}: banned name {b!r}')
    for m in IP.finditer(body):
        a = m.group(0)
        if re.fullmatch(r'\d+\.\d+\.\d+\.\d+', a) and all(0 <= int(x) <= 255 for x in a.split('.')):
            ok(a.startswith(ALLOWED_IP), f'{name}: address {a} is not an example address')
    ok(not re.search(r'\b(BM\d|O-[A-H]\b|I\d\b|D1\d\b|A2[34]\b)', body), f'{name}: internal code')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), f'{name}: control character')


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    full = text + (FOOT if foot else '')
    page_check(name, full)
    p.write_text(full, encoding='utf-8')
    print('wrote', name)


def pic(name, alt, width=680):
    ok((IMG / name).exists(), f'missing picture {name}: run tools/ch17_pictures.py first')
    return f'![{alt}]({REL}/{name}){{ width="{width}" }}\n\n'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


def further_box(md):
    return ('<div class="syl-box" markdown="1">\n<p class="syl-box__label">Not in syllabus: further study</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def page_note(md):
    """The opening note of a whole Sometimes-asked or Further-study page: plain text, because the site's markers hook
    already puts the banner at the top of such pages (rule 6.36: the box is for a part inside an exam page)."""
    return md.strip() + '\n\n'


def sometimes_box(md):
    return ('<div class="syl-box syl-box--sometimes" markdown="1">\n<p class="syl-box__label">Sometimes asked</p>\n\n'
            + md.strip() + '\n\n</div>\n\n')


def three_parts(title, wrong, why, right):
    return (f'!!! warning "Common mistake: {title}"\n\n    **The wrong idea:** {wrong}\n\n    **Why it is wrong:** {why}\n\n'
            f'    **The right form:** {right}\n\n')


def answer_box(md, title='The answer (try first)'):
    return f'??? success "{title}"\n\n' + ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n')) + '\n'


def try_it(title, md):
    return f'!!! example "Try it: {title}"\n\n' + ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n')) + '\n'


def chapter_md():
    """The newest printed chapter, ch17-digital-footprints-and-netiquette-vN.md."""
    v = max(CH.glob('ch17-digital-footprints-and-netiquette-v*.md'),
            key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


def printed_questions():
    """The printed questions' text (for the no-repeat check, rule 6.37): every line of the chapter from Exam Corner on
    that starts with a question number or a bold type word."""
    t = chapter_md()
    t = t[t.index('## Exam Corner'):]
    qs = []
    for ln in t.split('\n'):
        m = re.match(r'\*\*(?:Q?\d+\.|Define\.|Differentiate\.|Explain\.)\*\*\s*(.*)', ln)
        if m:
            qs.append(re.sub(r'\s*\[\d\]$', '', m.group(1)).strip())
    return qs


def norm(s):
    return re.sub(r'[^a-z0-9 ]', '', re.sub(r'\*|`|_', '', s.lower())).strip()


def not_printed(q, printed):
    n = norm(q)
    for p in printed:
        ok(n != norm(p) and not (len(norm(p)) > 30 and norm(p) in n), f'repeats a printed question: {q!r}')
