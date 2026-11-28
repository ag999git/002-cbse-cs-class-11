"""Renumber the placeholder chapters 7-22 to the approved 23-chapter plan (Anurag "16 Overall map", 28 Nov 2026):
old Ch 7 split into 7 Data Types, Input and Output + 8 Operators and Expressions; Errors and Debugging moved after Loops
(Ch 11); Strings 12, Lists 13, Tuples 14, Dictionaries 15, Python Modules 16; Unit III 17-20; Part D 21-23.
Only placeholder folders are touched (Chapters 1-6 are real and unchanged); every placeholder is checked to be one
before it is moved. Then the README table is rewritten and the menu files are rebuilt (tools/menu_build.py).
Run from the repository root:  python tools/renumber_23.py"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / 'book'
PLACEHOLDER = '*This page is being written. It will appear here with the printed chapter.*'

OLD = {  # old folder -> old title
    'unit-2/007-ch07-data-types-operators-expressions': 'Data Types, Operators and Expressions',
    'unit-2/008-ch08-errors-and-debugging': 'Errors and Debugging',
    'unit-2/009-ch09-conditional-statements': 'Conditional Statements',
    'unit-2/010-ch10-loops': 'Loops and Nested Loops',
    'unit-2/011-ch11-strings': 'Strings',
    'unit-2/012-ch12-lists': 'Lists',
    'unit-2/013-ch13-tuples': 'Tuples',
    'unit-2/014-ch14-dictionaries': 'Dictionaries',
    'unit-2/015-ch15-python-modules': 'Python Modules',
    'unit-3/016-ch16-digital-footprints-and-netiquette': 'Digital Footprints and Netiquette',
    'unit-3/017-ch17-intellectual-property-and-open-source': 'Intellectual Property and Open Source',
    'unit-3/018-ch18-cyber-crime-safety-and-it-act': 'Cyber Crime, Cyber Safety, Malware and the IT Act',
    'unit-3/019-ch19-e-waste-technology-and-society': 'E-waste, Technology and Society',
    'practical/020-practical-file': 'Practical File',
    'practical/021-project-guide': 'Project Guide',
    'practical/022-viva-question-bank': 'Viva Question Bank',
}
NEW = [  # (number, new folder, title, made from old folder)
    (7, 'unit-2/007-ch07-data-types-input-output', 'Data Types, Input and Output', 'unit-2/007-ch07-data-types-operators-expressions'),
    (8, 'unit-2/008-ch08-operators-and-expressions', 'Operators and Expressions', 'unit-2/007-ch07-data-types-operators-expressions'),
    (9, 'unit-2/009-ch09-conditional-statements', 'Conditional Statements', 'unit-2/009-ch09-conditional-statements'),
    (10, 'unit-2/010-ch10-loops', 'Loops and Nested Loops', 'unit-2/010-ch10-loops'),
    (11, 'unit-2/011-ch11-errors-and-debugging', 'Errors and Debugging', 'unit-2/008-ch08-errors-and-debugging'),
    (12, 'unit-2/012-ch12-strings', 'Strings', 'unit-2/011-ch11-strings'),
    (13, 'unit-2/013-ch13-lists', 'Lists', 'unit-2/012-ch12-lists'),
    (14, 'unit-2/014-ch14-tuples', 'Tuples', 'unit-2/013-ch13-tuples'),
    (15, 'unit-2/015-ch15-dictionaries', 'Dictionaries', 'unit-2/014-ch14-dictionaries'),
    (16, 'unit-2/016-ch16-python-modules', 'Python Modules', 'unit-2/015-ch15-python-modules'),
    (17, 'unit-3/017-ch17-digital-footprints-and-netiquette', 'Digital Footprints and Netiquette', 'unit-3/016-ch16-digital-footprints-and-netiquette'),
    (18, 'unit-3/018-ch18-intellectual-property-and-open-source', 'Intellectual Property and Open Source', 'unit-3/017-ch17-intellectual-property-and-open-source'),
    (19, 'unit-3/019-ch19-cyber-crime-safety-and-it-act', 'Cyber Crime, Cyber Safety, Malware and the IT Act', 'unit-3/018-ch18-cyber-crime-safety-and-it-act'),
    (20, 'unit-3/020-ch20-e-waste-technology-and-society', 'E-waste, Technology and Society', 'unit-3/019-ch19-e-waste-technology-and-society'),
    (21, 'practical/021-practical-file', 'Practical File', 'practical/020-practical-file'),
    (22, 'practical/022-project-guide', 'Project Guide', 'practical/021-project-guide'),
    (23, 'practical/023-viva-question-bank', 'Viva Question Bank', 'practical/022-viva-question-bank'),
]
OLDNUM = {f: int(re.search(r'/0(\d\d)-', f).group(1)) for f in OLD}

# 1. every old folder must be an untouched placeholder
for f in OLD:
    idx = (BOOK / f / 'index.md').read_text(encoding='utf-8')
    assert PLACEHOLDER in idx, f'{f} is not a placeholder: stop'

# 2. build the new folders in a staging area, from the old ones, with the new number and title in every file
STAGE = ROOT / '_renumber_stage'
assert not STAGE.exists()
for n, new, title, src in NEW:
    dst = STAGE / new
    shutil.copytree(BOOK / src, dst)
    old_n, old_t = OLDNUM[src], OLD[src]
    for p in dst.rglob('*'):
        if p.is_file():
            s = p.read_text(encoding='utf-8')
            s2 = s.replace(f'Chapter {old_n}: {old_t}', f'Chapter {n}: {title}').replace(f'Chapter {old_n} of', f'Chapter {n} of')
            assert f'Chapter {old_n}:' not in s2 or old_n == n, (p, 'old number left')
            p.write_text(s2, encoding='utf-8')

# 3. replace the old folders by the staged ones
for f in OLD:
    shutil.rmtree(BOOK / f)
for n, new, title, src in NEW:
    shutil.move(str(STAGE / new), str(BOOK / new))
shutil.rmtree(STAGE)

# 4. README table: rows 7-22 -> rows 7-23
readme = ROOT / 'README.md'
r = readme.read_text(encoding='utf-8')
rows = [l for l in r.split('\n') if re.match(r'\| (\d+) \| .* \| \[GitHub\]', l)]
keep = [l for l in rows if int(l.split('|')[1]) <= 6]
assert len(rows) == 22 and len(keep) == 6, len(rows)
gh, site = 'https://github.com/ag999git/002-cbse-cs-class-11/blob/main/book/', 'https://ag999git.github.io/002-cbse-cs-class-11/'
new_rows = keep + [f'| {n} | {t} | [GitHub]({gh}{f}/index.md) · [Website]({site}{f}/) |' for n, f, t, _ in NEW]
block_old = '\n'.join(rows)
assert block_old in r
readme.write_text(r.replace(block_old, '\n'.join(new_rows)), encoding='utf-8')

# 5. the menu files from the new index titles
subprocess.run([sys.executable, str(ROOT / 'tools' / 'menu_build.py')], check=True, cwd=ROOT)
print('renumbered:', len(NEW), 'chapter folders; README rows', len(new_rows))
