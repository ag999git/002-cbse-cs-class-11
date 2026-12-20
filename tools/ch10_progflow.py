"""Chapter 10, book v8 (20 Dec 2026: pyramid.py and gcd.py added); book v7 (20 Dec 2026; online plan ch10-online-plan-v7-1.md, O-D approved: "O-A to O-I approved, build
the online pages"): the page "Practice: the flowcharts of the programs" (QR 1011, "Program flowcharts"), which replaces
the page of the question flowcharts of 3 Dec (practice-question-flowcharts.md, now forwarding here).

v7's paragraph promises: "Every program of this chapter, in the sections and in the questions (the Check yourself
answers included), has its flowchart online: the boxes numbered, the path of one input in orange, the program with its
lines matched to the boxes, the answer and other inputs." So the page has
  * the programs of sections 10.1-10.9: a link to the chart on its section page where it is drawn there (so that no chart
    is drawn twice), and here the four that have no page of their own (One loop, With while, the two rewrite pairs);
  * the Exam Corner and Q1-Q30 in v7's numbering, every one tagged "flowchart online" in the book (and Q14, Q19);
  * the Check yourself programs.
Every chart is made from its program by tools/ch10_flow.py and run on every example against a fresh Python.
Run from the repository root:  python tools/ch10_progflow.py"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F  # noqa: E402
import ch10_qflow as QF  # noqa: E402
from ch10_common import checks, head, ok, write  # noqa: E402

V7 = F.MD
QTEXT = {k: (lab, q, a) for k, lab, q, a in QF.Q}

# section programs: (key, section, page where its chart is drawn, or None = drawn here)
SECTIONS = [
    ('oneloop', '10.1', None), ('withwhile', '10.2', None), ('squares', '10.2', 'more-10-2-while.md'),
    ('day', '10.2', 'more-10-2-while.md'), ('factorial', '10.3', 'more-10-3-counting.md'),
    ('series', '10.3', 'more-10-3-counting.md'), ('extremes', '10.3', 'more-10-3-counting.md'),
    ('count', '10.5', 'more-10-5-for.md'), ('receipt', '10.5', 'more-10-5-for.md'),
    ('rw-while', '10.6', None), ('rw-for', '10.6', None),
    ('break', '10.7', 'more-10-7-break-continue.md'), ('continue', '10.7', 'more-10-7-break-continue.md'),
    ('middle', '10.7', 'more-10-7-break-continue.md'), ('last', '10.7', 'more-10-7-break-continue.md'),
    ('calculator', '10.7', 'more-10-7-break-continue.md'), ('twoloops', '10.8', 'more-10-8-patterns.md'),
    ('pattern1', '10.8', 'more-10-8-patterns.md'), ('pattern2', '10.8', 'more-10-8-patterns.md'),
    ('pattern3', '10.8', 'more-10-8-patterns.md'), ('pyramid', '10.8', 'more-10-8-patterns.md'),
    ('series2', '10.9', 'more-10-9-programs.md'),
    ('fibonacci', '10.9', 'more-10-9-programs.md'), ('prime', '10.9', 'more-10-9-programs.md'),
    ('digits', '10.9', 'more-10-9-programs.md'), ('armstrong', '10.9', 'more-10-9-programs.md'),
    ('perfect', '10.9', 'more-10-9-programs.md'), ('gcd', '10.9', 'more-10-9-programs.md'),
]
SEC_PROBLEM = {
    'oneloop': 'Print Note 1 to Note 4 with one loop instead of four print() lines.',
    'withwhile': 'The four lines of the if program with while instead of if: Hello is printed three times.',
    'rw-while': 'Print 1, 3, 5, 7, 9 with a while loop (the book rewrites it with for: range(1, 10, 2)).',
    'rw-for': 'Print 10, 7, 4, 1 with for k in range(10, 0, -3) (the book rewrites it with while: k = 10, while k > 0).',
}
SEC_ANSWER = {
    'oneloop': '`note` starts at 1; the test `note <= 4` is Yes four times, and each iteration prints one note and adds 1.',
    'withwhile': 'The `if` of the book asks once and goes on; the `while` goes back to the test after the body: three Yes '
                 'answers (spam = 0, 1, 2), then No at 3.',
    'rw-while': 'Start 1, test `i <= 9`, update `i = i + 2`: the `for` form has the same boxes (start, stop 10, step 2).',
    'rw-for': 'A negative step: the test is `k > 0` and the update `k = k − 3`; 1 − 3 = −2 makes the test No.',
}

# questions in v7's order: (key, label) — the statements and answers come from the book's text
QUESTIONS = ['q-ec-sum', 'q-ec-table', 'q-ec-rewrite', 'q1', 'q2', 'q5', 'q6', 'q7', 'q8', 'q10', 'q11', 'q12',
             'q14', 'q15', 'q16', 'q17', 'q18', 'q19', 'q20a', 'q20b', 'q21', 'q22', 'q23', 'q24', 'q25', 'q26',
             'q27', 'q28', 'q29', 'q30']
CY = [('cy-x10', '10.2'), ('cy-sum100', '10.3'), ('cy-range', '10.5'), ('cy-rewrite', '10.6'), ('cy-continue', '10.7'),
      ('cy-nested', '10.8'), ('cy-count0', '10.9')]


def book_q(n):
    """The question line and the answer paragraph of printed Qn (v7)."""
    m = re.search(rf'(?m)^\*\*Q{n}\.\*\* (.+?) \[(\d)\]$', V7)
    ok(m, n)
    a = V7.index('**Answer.**', m.end())
    end = min(i for i in (V7.find('\n:::', a), V7.find('\n\n', a)) if i > 0)
    ans = V7[a + len('**Answer.** '):end].strip()
    return m.group(1), m.group(2), ans


def build():
    H = F.build()
    ok(F.run_py(H['cy-sum100'], []).strip() == '5050' == str(100 * 101 // 2))
    t = head('Practice: the flowcharts of the programs', 'Practice, all sections',
             'Every program of Chapter 10, in the sections and in the questions (the Check yourself answers included), '
             'with its flowchart, the program matched to the boxes, the answer and other inputs.')
    t += ('**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale '
          'boxes and arrows are the ones that input did not use. The table under each program says which box is which '
          'line. A `for` loop over a range is drawn in its `while` form (section 10.6): the start, the test, the update; a '
          '`for` over a string takes "the next item" while an item is left. To watch any program run box by box with your '
          'own inputs, open [Watch the loop](see-it-watch-the-loop.md).\n\n'
          '**Drawing a loop in the exam.** One diamond for the test, with Yes going into the body and No leaving the loop; '
          'after the last box of the body, an arrow goes **back up** to the line just above the diamond. A `break` is an '
          'arrow from inside the body to the first box after the loop; a `continue` goes back to the test (in a `for` over '
          'a range, to the update first). For `while True:` there is no diamond at the top: the arrow back goes to the '
          'first box of the body, and the only way out is the `break`. Number the boxes, and make sure every path can '
          'reach Stop.\n\n')
    toc, body = [], '## The programs of the sections\n\n'
    links = '| Program | Section | Its flowchart |\n|---|:-:|---|\n'
    for key, sec, page in SECTIONS:
        it = H[key]
        if page:
            links += f'| {it.title} | {sec} | [on the 10.{sec[-1]} page]({page}#{key}) |\n'
            ok((F.ROOT / 'book' / 'unit-2' / '010-ch10-loops' / page).read_text(encoding='utf-8').count(f'{{#{key}}}') == 1, key)
        else:
            links += f'| {it.title} | {sec} | [below](#{key}) |\n'
            body += QF.render(it, f'Section {sec}', SEC_PROBLEM[key], SEC_ANSWER[key], level='###')
    t += ('**The programs of the sections.** Most are drawn on their own section page, beside the rest of that section; '
          'the table links to each. The four that have no section page of their own are drawn below.\n\n' + links + '\n')
    t += body
    t += '## The questions\n\n'
    for key in QUESTIONS:
        it = H[key]
        if key in QTEXT:
            lab, q, a = QTEXT[key]
        else:
            n = int(re.match(r'q(\d+)', key).group(1))
            q, marks, a = book_q(n)
            lab = f'Q{n} [{marks}]'
            if q in ('Predict the output.', 'Can this loop be rewritten as a `for` loop over a range? Give the reason.'):
                q = q[:-1] + ' (the program is under the flowchart, its lines numbered).' if q.startswith('Predict') else \
                    q.replace('this loop', 'the loop under the flowchart')
            if key == 'q20a':
                q, a = q + ' (a): `for i in range(15, 0, -4): print(i)`.', a.split('\n')[0]
            if key == 'q20b':
                b = V7.index('(b) `n = 0`', V7.index('**Q20.**'))
                q, a = q + ' (b): `for n in range(1, 8):` with `if n % 2 == 0: continue` and `print(n)`.', \
                    V7[b + 4:V7.index('\n', b)].strip()
            if key == 'q30':
                a = ("The book's Figure 10.10, larger, is first; below it the same program is drawn from its lines, with "
                     'the path of 5 in orange. ' + a)
        if key == 'q30':
            body_q = ('![The book\'s Figure 10.10: the sum of the first n natural numbers](../../assets/images/ch10/'
                      'c10-q30-sum-flow-v6.png){ width="420" }\n\n')
        else:
            body_q = ''
        r = QF.render(it, lab, q, a, level='###')
        if body_q:                                   # the book's figure under the statement, before the drawn chart
            i = r.index('\n\n![Flowchart of')
            r = r[:i] + '\n\n' + body_q.rstrip('\n') + r[i:]
        t += r
        toc.append(key)
    t += '## Check yourself\n\n'
    for key, sec in CY:
        it = H[key]
        if key in QTEXT:
            lab, q, a = QTEXT[key]
        else:
            lab, q, a = (f'Check yourself, section {sec}', 'A loop adds 1 to 100 into `total`. Which answer tells you the '
                         'loop is right?', '5050: the sum 1 + 2 + … + 100 is 100 × 101 ÷ 2. Test a loop with an input '
                         'whose answer you know.')
        t += QF.render(it, lab, q, a, level='###')
        toc.append(key)
    t += ('*Check yourself 10.3 (3), series.py for x = 1 and n = 5, is one of the other inputs of '
          '[its flowchart](more-10-3-counting.md#series).*\n\n')
    ok('1, 5 → `Sum: 6`' in (F.ROOT / 'book' / 'unit-2' / '010-ch10-loops' / 'more-10-3-counting.md').read_text(encoding='utf-8'))
    ok(len(toc) == len(set(toc)))
    tagged = [int(m.group(1)) for m in re.finditer(r'(?m)^\*\*Q(\d+)\.\*\*[^\n]*\n\nTags:[^\n]*flowchart online', V7)]
    for n in tagged:
        ok(any(k == f'q{n}' or k.startswith(f'q{n}') and not k[len(f"q{n}"):].isdigit() for k in toc), n)
    write('practice-flowcharts-of-the-programs.md', t)
    print(len(SECTIONS), 'section programs,', len(toc), 'question and Check yourself charts;', checks[0], 'checks')


if __name__ == '__main__':
    build()
