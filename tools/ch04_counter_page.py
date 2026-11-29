"""(One-time edit script, 29 Nov 2026: running it again stops at its first assertion.)
Chapter 4 website after the meter was removed from the book (Anurag "25"-"31", R4): the interactive page
see-it-trays-and-meter.md becomes see-it-trays-and-counter.md ("meter"/"wheel" -> "counter"/"place"); the index row
updated and the auto-rickshaw picture removed; one sentence of the binary-arithmetic page (in tools/ch04_pages.py);
QR 0402: label "Trays and counter", new target, the old address forwarded (qr/moved.md).
Run from the repository root, after `git mv` of the page:  python tools/ch04_counter_page.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-1' / '004-ch04-number-systems-and-encoding'


def edit(path, pairs):
    s = path.read_text(encoding='utf-8')
    for a, b, n in pairs:
        assert s.count(a) == n, (path.name, s.count(a), a[:60])
        s = s.replace(a, b)
    path.write_text(s, encoding='utf-8')


page = D / 'see-it-trays-and-counter.md'
assert page.exists() and not (D / 'see-it-trays-and-meter.md').exists()
edit(page, [
    ('# See it: cake trays and the meter', '# See it: cake trays and the counter', 1),
    ('and the auto-rickshaw meter (section 4.2).', 'and counting with roll-over (section 4.2).', 1),
    ('## 2. The meter', '## 2. The counter', 1),
    ('Press **+1** and watch the wheels. A wheel that passes its top digit rolls over to 0 and pushes the next wheel: the orange wheels are the ones that changed.',
     'Press **+1** and watch the places. A place that passes its top digit rolls over to 0, and the next place goes up by 1: the orange places are the ones that changed.', 1),
    ('(wheels 0–', '(digits 0–', 4),
    ('every wheel is at its top digit; one more and all four roll over.', 'every place is at its top digit; one more and all four roll over.', 1),
    ('- On the binary meter, start at 0', '- On the binary counter, start at 0', 1),
    ('- On the hexadecimal meter, go from 00FF to 0100: two wheels roll over at once.',
     '- On the hexadecimal counter, go from 00FF to 0100: two places roll over at once.', 1),
])
idx = D / 'index.md'
s = idx.read_text(encoding='utf-8')
i = s.index('**The auto-rickshaw meter** (section 4.2)')
j = s.index('colour-an-odometer.jpg)\n', i) + len('colour-an-odometer.jpg)\n')
s = s[:i] + s[j:].lstrip('\n')
s = s.replace('| [See it: cake trays and the meter](see-it-trays-and-meter.md) |', '| [See it: cake trays and the counter](see-it-trays-and-counter.md) |')
assert 'meter' not in s.lower(), 'meter left on the index'
idx.write_text(s, encoding='utf-8')
edit(ROOT / 'tools' / 'ch04_pages.py', [
    ('the meter rolling over (section 4.2).', 'a place rolling over (section 4.2): 1 + 1 fills the units place, so it goes back to 0 and carries 1.', 1)])
edit(ROOT / 'book' / 'assets' / 'javascripts' / 'ch04-numbase.js', [('see-it-trays-and-meter', 'see-it-trays-and-counter', 1)])
edit(ROOT / 'qr' / 'register.md', [
    ('| 0402 | See it | Trays and meter |', '| 0402 | See it | Trays and counter |', 1),
    ('| unit-1/004-ch04-number-systems-and-encoding/see-it-trays-and-meter.md |', '| unit-1/004-ch04-number-systems-and-encoding/see-it-trays-and-counter.md |', 1)])
mv = ROOT / 'qr' / 'moved.md'
m = mv.read_text(encoding='utf-8').rstrip('\n')
mv.write_text(m + '\n| `unit-1/004-ch04-number-systems-and-encoding/see-it-trays-and-meter.md` | `unit-1/004-ch04-number-systems-and-encoding/see-it-trays-and-counter.md` |\n', encoding='utf-8')
print('Chapter 4 counter page, index, generator, register and forwarding edited')
