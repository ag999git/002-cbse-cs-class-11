"""Chapter 9, book v9 (19 Dec 2026; online plan ch09-online-plan-v9-1.md, O-A to O-I approved): flowcharts made FROM a
program, for the programs that tools/ch09_flow.py does not draw by hand (the new questions Q13-Q21 of v9, the short
programs of the sections, the online programs added for v9).

It uses Chapter 10's builder (tools/ch10_flow.py: Python's ast, one box per statement or per run of assignments, the
branches at the side), with one addition: `pass` is a box "pass: nothing is done". For every item:
  * algo_lib's own checks (every box reachable, each decision with Yes and No) and no crossing arrows;
  * the flowchart is RUN on every example (ch10_flow.walk) and its printed text compared with the program run by a
    fresh Python (ch10_flow.run_py);
  * every decision's condition is in the program line it is matched to.
Pictures go to book/assets/images/ch09/ as c09-ast-<key>.png and c09-ast-<key>-path.png (the path of the first example
in orange)."""
import ast
import copy
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as T  # noqa: E402

IMG = T.ROOT / 'book' / 'assets' / 'images' / 'ch09'


class Builder(T.Builder):
    def simple(self, st):
        if isinstance(st, ast.Pass):
            return ('process', 'pass:\nnothing is done', 'pass', [st.lineno])
        return super().simple(st)


@dataclass
class Item:
    key: str
    title: str
    program: str
    examples: list                 # lists of typed inputs; the first one's path is drawn in orange
    where: str = ''
    algo: object = None
    lines: dict = field(default_factory=dict)
    kinds: dict = field(default_factory=dict)

    @property
    def path(self):
        return self.examples[0]


def make(key, title, program, examples, where=''):
    b = Builder('c09-ast-' + key, program)
    al = b.build()
    assert not al.crossings(), (key, al.crossings())
    return Item(key, title, program, examples, where, al, b.lines, b.kinds)


def verify(it):
    n = 0
    plines = it.program.split('\n')
    for x in it.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        assert x.num in it.lines, (it.key, 'box without a line', x.num)
        if x.kind == 'decision':
            ln = ' '.join(plines[i - 1] for i in it.lines[x.num])
            cond = ln.split('#')[0].strip().removeprefix('elif ').removeprefix('if ').removeprefix('while ').rstrip(':')
            assert x.test in ln or ast.unparse(ast.parse(x.test)) == ast.unparse(ast.parse(cond)), (it.key, x.num, x.test, ln)
        n += 1
    for typed in it.examples:
        rows, text, err = T.walk(it.algo, typed, kinds=it.kinds)
        assert err is None, (it.key, typed, err)
        want = T.run_py(it, typed)
        assert text == want, (it.key, typed, text, want)
        n += 1
    return n


def printed(it, typed):
    """The lines the program prints for these inputs (prompts removed), from a fresh Python."""
    return [ln for ln in T.run_py(it, typed).split('\n') if ln != '']


def draw(it, path=True):
    a = copy.copy(it.algo)
    a.name = 'c09-ast-' + it.key + ('-path' if path else '')
    steps = None
    if path:
        rows, _, _ = T.walk(it.algo, it.path, kinds=it.kinds)
        steps = [b for b, _ in rows]
    p, wd, ht = a.draw(IMG, path=steps)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return p


def box_table(it):
    rows = '| Box | What it does | Line of the program |\n|:-:|---|---|\n'
    plines = it.program.split('\n')
    for x in it.algo.nodes:
        if x.kind in ('start', 'stop'):
            continue
        rows += (f'| {x.num} | {x.text.replace(chr(10), " ")} | '
                 + '; '.join(f'{n}: `{plines[n - 1].split("  #")[0].strip()}`' for n in it.lines[x.num]) + ' |\n')
    return rows + '\n'
