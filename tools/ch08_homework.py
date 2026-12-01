"""Chapter 8 homework sheets and their answer key (1 Dec 2026; online plan ch08-online-plan-v4-1.md, O11), as Chapter 7's:
three sheets without answers (A short answers; B evaluate and predict; C write the program), and the key on its own page,
so that a teacher can give the sheets and keep the key. The questions are drawn from tools/ch08_typed_questions.py (every
value, step and output there is made by Python), taking every third one so the sheets differ from the question pages' order.
Run from the repository root:  python tools/ch08_homework.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch08_typed_questions as T  # noqa: E402

D = T.ROOT / 'book' / 'unit-2' / '008-ch08-operators-and-expressions'


def main():
    short = [(q, a) for q, a, s in []]  # filled below from the short-answer page's list
    import inspect
    src = inspect.getsource(T.short_answer)
    ns = {}
    exec(src.split('    items = ')[1].split('\n    ok(')[0].join(['items = ', '']), {'S': T.S}, ns)
    short = ns['items'][1::3][:8]
    evals = [e for e, d, s in T.EXPRS][2::4][:8]
    progs = [p for p, d, s in T.PROGS][1::4][:8]
    writes = T.WRITE[0::4][:5]
    hw = ('# Homework sheets: Chapter 8\n\n*Chapter 8 · Practice. Three sheets without answers, to print or copy. The answers '
          'are on [their own page](homework-answer-key.md), so a teacher can keep them.*\n\n## Sheet A: short answers (2 marks each)\n\n')
    key = '# Answer key to the homework sheets: Chapter 8\n\n*Chapter 8 · Practice. Every value, step and output was made by running Python.*\n\n## Sheet A\n\n'
    for i, (q, a, s) in enumerate(short, 1):
        hw += f'{i}. {q} *({s})*\n'
        key += f'{i}. {a}\n'
    hw += '\n## Sheet B: evaluate, or predict the output (2 marks each)\n\n'
    key += '\n## Sheet B\n\n'
    k = 0
    for e in evals:
        k += 1
        hw += f'{k}. Evaluate as Python would, showing each step: `{e}`\n'
        key += f'{k}. ' + ' → '.join(f'`{x}`' for x in [e] + T.S.steps(e)) + '\n'
    for p in progs:
        k += 1
        out, err = T.run(p)
        T.ok(err == '', p)
        body = '\n'.join('   ' + ln for ln in p.split('\n'))
        hw += f'{k}. Predict the output.\n\n   ```python\n{body}\n   ```\n\n'
        key += f'{k}. `' + out.strip().replace('\n', '` / `') + '`\n'
    hw += '\n## Sheet C: write the program (3 marks each)\n\n'
    key += '\n## Sheet C\n\n'
    for i, (task, prog, stdin) in enumerate(writes, 1):
        hw += f'{i}. {task}\n'
        body = '\n'.join('   ' + ln for ln in prog.split('\n'))
        key += f'{i}. One answer (other correct programs are just as good):\n\n   ```python\n{body}\n   ```\n\n'
    (D / 'homework-sheets.md').write_text(hw, encoding='utf-8')
    (D / 'homework-answer-key.md').write_text(key, encoding='utf-8')
    print(f'wrote the homework sheets: {len(short)} + {k} + {len(writes)} questions; {T.checks} checks')


if __name__ == '__main__':
    main()
