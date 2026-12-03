"""Chapter 10 homework sheets and their answer key (3 Dec 2026; online plan ch10-online-plan-v4-1.md, O15), as Chapter
9's: three sheets without answers (A short answers; B predict the output and how many iterations; C write the program),
and the key on its own page, so that a teacher can give the sheets and keep the key. Sheets A and C are drawn from
tools/ch10_typed_questions.py (every third one, so the order differs from the question pages); sheet B's programs are
new, and every output and count is made by Python. Run from the repository root:  python tools/ch10_homework.py"""
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_typed_questions as T  # noqa: E402
from ch10_common import D, checks, ok, run_script  # noqa: E402

# (program, the line whose runs are counted)
PROGS = [
    ('k = 3\nwhile k <= 15:\n    print(k)\n    k = k + 4', 3),
    ('s = 0\nfor i in range(1, 5):\n    s = s + i * 2\nprint(s)', 3),
    ('for c in range(10, 0, -3):\n    print(c, end=" ")\nprint()', 2),
    ('n = 2\nwhile n < 50:\n    n = n * n\nprint(n)', 3),
    ('for i in range(1, 10):\n    if i % 3 == 0:\n        continue\n    print(i, end="")\nprint()', 4),
    ('for i in range(5):\n    if i == 3:\n        break\n    print(i)\nprint("out")', 4),
    ('for r in range(1, 4):\n    for c in range(r):\n        print(r, end="")\n    print()', 3),
    ('m = 9071\nc = 0\nwhile m > 0:\n    c = c + 1\n    m = m // 10\nprint(c)', 4),
]


def items_of(fn):
    """The `items` list written inside one of the question functions."""
    ns = {}
    src = inspect.getsource(fn)
    exec('items = ' + src.split('    items = ')[1].split('\n    ]\n')[0] + '\n]\n', {}, ns)
    return ns['items']


def main():
    short = items_of(T.short_answer)[1::3][:8]
    writes = items_of(T.write_code)[1::3][:5]
    hw = ('# Homework sheets: Chapter 10\n\n*Chapter 10 · Practice. Three sheets without answers, to print or copy. The answers '
          'are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 10\n\n*Chapter 10 · Practice. Every output and count was made by '
           f'running Python {T.PYV}.*\n\n## Sheet A\n\n')
    for i, (q, a, d, s) in enumerate(short, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    hw += ('\n## Sheet B: predict the output (2 marks each)\n\nFor each program, write its output, and how many times the '
           'marked line runs.\n\n')
    key += '\n## Sheet B\n\n'
    for k, (p, line) in enumerate(PROGS, 1):
        out, err = run_script(p + '\n')
        ok(err == '', p)
        cnt, out2 = T.body_runs(p + '\n', line)
        ok(out2 == out, p)
        body = '\n'.join(f'   {i:>2}{" ◀" if i == line else "  "} {ln}' for i, ln in enumerate(p.split('\n'), 1))
        hw += f'{k}. \n\n   ```text\n{body}\n   ```\n\n'
        lines = [x for x in out.split('\n') if x]
        key += f'{k}. ' + (' / '.join(f'`{x}`' for x in lines) if lines else 'Nothing is printed.') + f' Line {line} runs {cnt} times.\n'
    ok(run_script(PROGS[3][0])[0].strip() == '256' and run_script(PROGS[7][0])[0].strip() == '4')
    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += '\n## Sheet C\n\n'
    for i, (task, prog, ins) in enumerate(writes, 1):
        hw += f'{i}. {task}\n'
        body = '\n'.join('   ' + ln for ln in prog.rstrip().split('\n'))
        runs = ' / '.join(f'`{x}`' for x in T.outlines(prog, ins))
        key += (f'{i}. One answer (other correct programs are just as good):\n\n   ```python\n{body}\n   ```\n\n   *Output'
                + (f' (typed: {", ".join(ins)})' if ins else '') + f':* {runs}.\n\n')
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(short)} + {len(PROGS)} + {len(writes)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
