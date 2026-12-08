"""Chapter 19 online pages: what every generator shares (7 Dec 2026; adapted from ch18_common.py). Pages go to
book/unit-3/019-ch19-cyber-crime-safety-and-it-act/. No programs in print (D9 (a)); the one program online is the shift
cipher on the Try-it page, run here. The checks are on the text:
  - no company, brand or app names (6.18); example addresses only (.example, 198.51.100.x, 203.0.113.x, 192.0.2.x),
    besides the official cybercrime.gov.in;
  - **no section numbers of the IT Act anywhere (F6)**: "section 19.5" (the book's sections) is allowed, "section 66"
    or "66C" is not;
  - no Major System (F6); no internal codes; every answer with its reason; no printed question repeated (6.37);
  - outside facts: in_source() asserts that a quoted phrase is in the official text saved in the chapter folder (the IT
    Act from India Code; ch19-facts-checked-v1-1.md for I4C and the portal, read on 7 Dec)."""
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
D = ROOT / 'book' / 'unit-3' / '019-ch19-cyber-crime-safety-and-it-act'
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch19'
IMG.mkdir(parents=True, exist_ok=True)
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch19-cyber-crime-safety-malware-and-it-act'
PYV = sys.version.split()[0]
REL = '../../assets/images/ch19'
CHECKED = '7 December 2026'
FOOT = ('\n---\n\n*Chapter 19 names no company, brand or app; every web address is an example (ending `.example`) '
        'except the official cybercrime.gov.in. Every fact about the law on this page was checked against the official '
        'text of the Information Technology Act, 2000 (India Code) on ' + CHECKED + '; this page explains the law for a '
        'student and is not legal advice. If you have lost money to a fraud, call 1930 at once.*\n')
checks = [0]

BANNED = ['Google', 'Facebook', 'Instagram', 'WhatsApp', 'YouTube', 'Twitter', 'Chrome', 'Firefox', 'Safari', 'Amazon',
          'Flipkart', 'Snapchat', 'Telegram', 'Dropbox', 'OneDrive', 'Yahoo', 'Microsoft', 'Apple', 'Android', 'iPhone',
          'Skype', 'LinkedIn', 'TikTok', 'Zoom', 'Gmail', 'Netflix', 'Paytm', 'PhonePe', 'GPay', 'BHIM', 'AnyDesk',
          'TeamViewer', 'Windows', 'Quick Heal', 'Quickheal', 'Norton', 'McAfee', 'Kaspersky', 'Avast', 'WannaCry',
          'Tor', 'Truecaller', 'SBI', 'HDFC', 'ICICI', 'Wikipedia', 'GitHub', 'Oracle', 'IBM', 'Major System']
SOURCES = {'itact': 'source-it-act-2000-indiacode.pdf'}


def ok(cond, msg=''):
    assert cond, msg
    checks[0] += 1


def flat(s):
    return re.sub(r'\s+', ' ', s).strip()


@lru_cache(None)
def source_text(key):
    out = subprocess.run(['pdftotext', str(CH / SOURCES[key]), '-'], capture_output=True, check=True).stdout
    t = out.decode('utf-8', 'replace')
    t = re.sub(r'\d*\[\*+\]', '', t)
    t = re.sub(r'\d+\[', '', t).replace(']', '')
    t = re.sub(r'(\w)-[ \t]*\r?\n\s*(\w)', r'\1-\2', t)
    return flat(t)


@lru_cache(None)
def facts_text():
    return flat((CH / 'ch19-facts-checked-v1-1.md').read_text(encoding='utf-8'))


def in_source(key, phrase):
    """A quoted phrase must be in the official text: 'itact' (the Act's PDF), or 'facts' (the I4C page and the
    portal, quoted word for word in the facts file)."""
    hay = facts_text() if key == 'facts' else source_text(key)
    ok(flat(phrase) in hay or flat(phrase).replace('-', '') in hay.replace('-', ''), f'not in {key}: {phrase}')
    return phrase


def head(title, label, intro):
    return f'# {title}\n\n*Chapter 19 · {label}. {intro}*\n\n'


SECTION_NO = re.compile(r'(?i)\b(?:sections?|s\.)\s*\d+[A-Z]?\b(?!\.\d)|\b6[5-7][A-F]\b|\b70B\b|\b72A\b')


def page_check(name, text):
    """No banned name; only example addresses; no section number of the Act (F6); no internal codes."""
    body = re.sub(r'\(https?://[^)]*\)|`https?://[^`]*`|https?://\S+', '', text)
    body_nojs = re.sub(r'<script[\s\S]*?</script>', '', body)
    for b in BANNED:
        pat = re.escape(b) if len(b) >= 6 else r'(?<![A-Za-z])' + re.escape(b) + r'(?![A-Za-z])'
        ok(not re.search(pat, body), f'{name}: banned name {b!r}')
    for addr in re.findall(r'\b(?:www\.)?[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|in|net|org|co|io|info|gov\.in)\b', body):
        ok(addr.endswith('cybercrime.gov.in') or addr.endswith('indiacode.nic.in'), f'{name}: real web address {addr}')
    for ip in re.findall(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', body):
        ok(ip.startswith(('198.51.100.', '203.0.113.', '192.0.2.')), f'{name}: not an example IP {ip}')
    m = SECTION_NO.search(body_nojs) or SECTION_NO.search(body)
    ok(not m, f'{name}: a section number of the Act: {m.group(0) if m else ""!r}')
    ok(not re.search(r'\b(BM\d|O-[A-H]\b|D1\d\b|A2[0-9]\b|F[1-7]\b|E[1-9]\b)', body_nojs), f'{name}: internal code')
    ok(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', text), f'{name}: control character')


def write(name, text, foot=True):
    p = D / name
    p.parent.mkdir(parents=True, exist_ok=True)
    full = text + (FOOT if foot else '')
    page_check(name, full)
    p.write_text(full, encoding='utf-8')
    print('wrote', name)


def pic(name, alt, width=680):
    ok((IMG / name).exists(), f'missing picture {name}: run tools/ch19_pictures.py first')
    return f'![{alt}]({REL}/{name}){{ width="{width}" }}\n\n'


def links(rows):
    return '| Online page | What you will find |\n|---|---|\n' + ''.join(f'| [{t}]({f}) | {w} |\n' for f, t, w in rows) + '\n'


def page_note(md):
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


def indent(md):
    return ''.join(('    ' + ln if ln else '') + '\n' for ln in md.strip('\n').split('\n'))


def answer_box(md, title='The answer (try first)'):
    return f'??? success "{title}"\n\n' + indent(md) + '\n'


def try_it(title, md):
    return f'!!! example "Try it: {title}"\n\n' + indent(md) + '\n'


def chapter_md():
    """The newest printed chapter, ch19-cyber-crime-safety-malware-and-it-act-vN.md."""
    v = max(CH.glob('ch19-cyber-crime-safety-malware-and-it-act-v*.md'),
            key=lambda p: int(re.search(r'-v(\d+)\.md$', p.name).group(1)))
    return v.read_text(encoding='utf-8')


def printed_questions():
    """The printed questions' text (for the no-repeat check, rule 6.37)."""
    t = chapter_md()
    t2 = t[t.index('## Exam Corner'):]
    qs = []
    for ln in t2.split('\n'):
        m = re.match(r'\*\*(?:Q?\d+\.|Define\.|Differentiate\.|Explain\.|List\.)\*\*\s*(.*)', ln)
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
