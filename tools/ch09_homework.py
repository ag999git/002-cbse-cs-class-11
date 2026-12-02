"""Chapter 9 homework sheets and their answer key (2 Dec 2026; online plan ch09-online-plan-v7-1.md, O14), as Chapter 8's:
three sheets without answers (A short answers; B predict the output and which lines run; C write the program), and the
key on its own page, so that a teacher can give the sheets and keep the key. Sheet A and C are drawn from
tools/ch09_typed_questions.py (every third one, so the order differs from the question pages); sheet B's programs are
new, and every output is made by Python.
Run from the repository root:  python tools/ch09_homework.py"""
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch09_typed_questions as T  # noqa: E402
from ch09_common import D, checks, ok, run_script  # noqa: E402

PROGS = [
    'p = 45\nif p >= 50:\n    print("pass")\nelse:\n    print("try again")\nprint("checked")',
    'n = 18\nif n % 2 == 0 and n % 3 == 0:\n    print("six")\nelif n % 2 == 0:\n    print("two")\nelse:\n    print("other")',
    'x = 0\nif x:\n    print("set")\nelse:\n    print("empty")',
    'a, b = 4, 9\nif a > b:\n    big = a\nelse:\n    big = b\nprint(big * 2)',
    't = 31\nif t > 25:\n    print("warm")\nif t > 30:\n    print("hot")',
    'm = 70\nif m >= 90:\n    print("A")\nelif m >= 60:\n    if m >= 75:\n        print("B+")\n    else:\n        print("B")\nelse:\n    print("C")',
    'c = "K"\nif "a" <= c <= "z":\n    print("small")\nelif "A" <= c <= "Z":\n    print("capital")',
    'y = 2100\nif y % 400 == 0:\n    print("leap")\nelif y % 100 == 0:\n    print("not leap")\nelif y % 4 == 0:\n    print("leap")',
]


def lines_run(src):
    """The line numbers Python runs, in order (its line tracer), as for the "Which lines run?" questions."""
    import contextlib
    import io
    seen = []

    def tr(frame, event, arg):
        if frame.f_code.co_filename == '<hw>' and event == 'line':
            seen.append(frame.f_lineno)
        return tr
    sys.settrace(tr)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, '<hw>', 'exec'), {})
    finally:
        sys.settrace(None)
    return seen


def main():
    ns = {}
    src = inspect.getsource(T.short_answer)
    exec(src.split('    items = ')[1].split('\n    ok(')[0].join(['items = ', '']), {}, ns)
    short = ns['items'][1::3][:8]
    writes = T.WRITE[1::4][:5]
    hw = ('# Homework sheets: Chapter 9\n\n*Chapter 9 · Practice. Three sheets without answers, to print or copy. The answers '
          'are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n## Sheet A: short answers (2 marks each)\n\n')
    key = ('# Answer key to the homework sheets: Chapter 9\n\n*Chapter 9 · Practice. Every output was made by running Python '
           f'{T.PYV}.*\n\n## Sheet A\n\n')
    for i, (q, m, a, d, s) in enumerate(short, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    hw += '\n## Sheet B: predict the output (2 marks each)\n\nFor each program, write its output and the numbers of the lines that run.\n\n'
    key += '\n## Sheet B\n\n'
    for k, p in enumerate(PROGS, 1):
        out, err = run_script(p)
        ok(err == '', p)
        body = '\n'.join('   ' + ln for ln in p.split('\n'))
        hw += f'{k}. \n\n   ```python\n{body}\n   ```\n\n'
        key += f'{k}. ' + (' / '.join(f'`{x}`' for x in out.strip().split('\n')) if out.strip() else 'Nothing is printed.') + f' Lines that run: {", ".join(map(str, lines_run(p)))}.\n'
    ok(run_script(PROGS[4])[0].split() == ['warm', 'hot'] and run_script(PROGS[6])[0].strip() == 'capital')
    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += '\n## Sheet C\n\n'
    for i, (task, prog, ins, d, s) in enumerate(writes, 1):
        hw += f'{i}. {task}\n'
        body = '\n'.join('   ' + ln for ln in prog.rstrip().split('\n'))
        runs = '; '.join(f'{", ".join(t)} → ' + ' / '.join(f'`{x}`' for x in T.outlines(prog, t)) for t in ins)
        key += f'{i}. One answer (other correct programs are just as good):\n\n   ```python\n{body}\n   ```\n\n   *Runs:* {runs}.\n\n'
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(short)} + {len(PROGS)} + {len(writes)} questions; {checks[0]} checks')


if __name__ == '__main__':
    main()
