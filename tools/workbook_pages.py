"""The practical workbook pages (Part D, Chapter 21; plan part-d-plan-v51-1.md, section 5). Sample of 25 Dec 2026:
the start page and five program pages. The programs and their fields come from book/assets/javascripts/workbook.js
(read here with node), so the pages and the script cannot disagree. Run: py -3.12 tools/workbook_pages.py"""
import json, pathlib, re, subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'book' / 'practical' / '021-practical-file' / 'workbook'
JS = ROOT / 'book' / 'assets' / 'javascripts' / 'workbook.js'

progs = json.loads(subprocess.run(['node', '-e', "console.log(JSON.stringify(require(process.argv[1]).PROGRAMS))", str(JS)],
                                  capture_output=True, text=True, check=True).stdout)

# Hints: how to begin, never the program. Each names the idea, not the code.
HINTS = {
    'p01': 'One line reads the message with `input()`, one line prints it. Then add a comment at the top that says what the program does: that is the documentation mark.',
    'p03': 'Keep a "largest so far" and a "smallest so far", both starting at the first number; let each other number replace them when it is larger, or smaller.',
    'p04': 'An outer loop for the rows; for row i, print i stars. Ask yourself: what does row 3 need, and how does `print()` stay on one line?',
    'p12': 'Count the digits first; then take the digits off one by one with `% 10` and `// 10`, adding each raised to that count. Compare the total with the number.',
    'p20': 'Python counts places from 0, so the even locations are 0, 2, 4 … Visit only those, and swap each with the place just after it. What happens to the last item when the count is odd?',
}

def page(p):
    return f"""# Program {p['num']}: {p['short']}

*The practical workbook · Chapter 21 · Program {p['num']} of the Suggested Practical List. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](../).*

<div class="wb-aim" data-wb="{p['id']}" markdown="0"></div>

**Before you start.** {HINTS[p['id']]}

<div class="wb-entry" data-wb="{p['id']}" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
"""

INDEX = """# The practical workbook

*Chapter 21 · The online form of your report file (7 marks of the practical exam). A sample: five of the 22 programs of the syllabus are here now; the rest follow.*

**How it works.** Each program has its own page, with boxes in which you type your steps, your program, its output (at least two runs) and what you learnt. What you type is **saved in this browser only**, as you type: there is no sign-in, and nothing is sent to any website. **Print my file** below makes your file, with a cover, a certificate page, an index and one page for each program you wrote; in the print window choose *Save as PDF* to keep it as a PDF, or a printer to print it.

**Three things to know.**

- **Another computer or browser does not see your work.** Press **Export my work** to save a small file (my-practical-file.json), and **Import** it on the other computer.
- **Clearing the browser's history and site data deletes your work.** Export a copy now and then.
- **Ask your teacher first** whether your school wants the file handwritten or printed. If handwritten, use these pages to plan and test each program, then copy it neatly into your file.

<div class="wb-start" markdown="0"></div>
"""

PAGES = """title: "Practical workbook"
nav:
  - index.md
"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'index.md').write_text(INDEX, encoding='utf-8')
    names = []
    for p in progs:
        assert p['id'] in HINTS, p['id']
        assert not re.search(r'```', HINTS[p['id']]), 'a hint must not hold a program'
        (OUT / (p['page'] + '.md')).write_text(page(p), encoding='utf-8')
        names.append(p['page'] + '.md')
    (OUT / '.pages').write_text(PAGES + ''.join(f'  - {n}\n' for n in names), encoding='utf-8')
    for f in OUT.glob('*.md'):
        t = f.read_text(encoding='utf-8')
        assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', t), f
        assert not re.search(r'\((?:BM|PD|FM|D)\d+\)', t), f            # no internal codes
    print(len(names), 'program pages and the start page in', OUT)

main()
