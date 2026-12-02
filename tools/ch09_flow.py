"""Chapter 9: every flowchart of the online pages, with its program (2 Dec 2026; online plan ch09-online-plan-v7-1.md,
O9 "Which branch runs?" and O10 the question flowcharts; approved "O-A to O-G approved, build the online pages").

ITEMS[key] = Item: the flowchart (an algo_lib Algo), the Python program as printed (taken from the chapter's markdown
where the chapter prints it, so the online copy cannot drift), how its inputs arrive (input() lines or fixed values in
the first lines), which program lines each box is, and inputs that take every branch.
  * The flowcharts of the chapter's own programs are the printed ones: they are taken from the chapter's figure
    scripts (figures_v1, figures_v2, figures_v7), only the output text of a box is made to match the program's print().
  * The flowcharts of the questions (G8, rule B15) are drawn here with the same helpers and the same sizes.
verify() runs every flowchart and its program (a fresh Python for each run) on inputs that take every branch, and
asserts: the same printed lines; every decision box's condition appears in the program line it is matched to.
Used by tools/ch09_player.py (O9) and tools/ch09_qflow.py (O10)."""
import importlib.util
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT.parent.parent
CH = PROJECT / '01-all-chapters-of-cbse-11' / 'ch09-conditional-statements'
MD = (CH / 'ch09-conditional-statements-v7.md').read_text(encoding='utf-8')
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch09'
sys.path.insert(0, str(PROJECT / '50-tools'))
sys.path.insert(0, str(CH / 'tools'))
from algo_lib import Algo, Edge, Node  # noqa: E402

CAP = {}


def _capture(al, *args, **kw):
    CAP[al.name] = al
    al.test()
    assert not al.crossings(), (al.name, al.crossings())


def _load(name):
    s = importlib.util.spec_from_file_location(name, CH / 'tools' / f'{name}.py')
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


F1 = _load('figures_v1')
F1.finish = _capture
F1.py_agrees = lambda *a: None          # verify() below runs every program itself
F2 = _load('figures_v2')
F2.finish = _capture
F7 = _load('figures_v7')                # its finish_capture calls F2's finish of import time: _capture
F7.py_agrees = lambda *a: None

DS, OS, PS = F2.DS, F2.OS, (1.05, 0.42)


# ------------------------------------------------------------------ the programs
def block(start):
    """The code of the chapter's fenced block whose fence line (or first code line) contains `start`."""
    lines = MD.split('\n')
    for i, ln in enumerate(lines):
        if ln.startswith('```python') and (start in ln or (i + 1 < len(lines) and lines[i + 1].startswith(start))):
            j = lines.index('```', i + 1)
            return '\n'.join(lines[i + 1:j]) + '\n'
    raise KeyError(start)


@dataclass
class Item:
    key: str
    title: str
    algo: Algo
    program: str
    kinds: dict                      # variable -> 'int' | 'float' | 'str' | 'bool'
    lines: dict                      # box number -> [program line numbers]
    examples: list                   # lists of typed inputs (strings), the first is the page's example
    mode: str = 'input'              # 'input': input() lines; 'fixed': the values are written in line `fixed[0]`
    fixed: tuple = ()                # (line number, [names]) for mode 'fixed'
    where: str = ''                  # where it is in the book
    hint: str = ''
    path: list = field(default_factory=list)   # the input whose path is drawn in orange (O10)

    def names(self):
        return [v for x in self.algo.nodes if x.kind == 'input' for v in x.reads]

    def convert(self, typed):
        out = []
        for v, s in zip(self.names(), typed):
            k = self.kinds[v]
            out.append(int(s) if k == 'int' else float(s) if k == 'float' else (s == 'True') if k == 'bool' else s)
        return out

    def runnable(self, typed):
        """The program with its inputs: prompts removed (they would mix into the printed lines) or fixed values put in."""
        py = self.program
        if self.mode == 'fixed':
            ls = py.split('\n')
            vals = dict(zip(self.names(), self.convert(typed)))
            for ln, names in ([self.fixed] if isinstance(self.fixed[0], int) else self.fixed):
                ls[ln - 1] = f"{', '.join(names)} = {', '.join(repr(vals[v]) for v in names)}"
            return '\n'.join(ls), ''
        return re.sub(r'input\("[^"]*"\)', 'input()', py), ''.join(s + '\n' for s in typed)


def run_py(item, typed):
    src, stdin = item.runnable(typed)
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], input=stdin, capture_output=True, text=True,
                       encoding='utf-8')
    assert r.returncode == 0, (item.key, typed, r.stderr)
    return [ln for ln in r.stdout.split('\n') if ln != '']


ITEMS = {}


def add(item):
    assert item.key not in ITEMS, item.key
    ITEMS[item.key] = item
    return item


def show(text):
    """print(a, "b", c) -> the show expression of an output box (str() of each part, joined by spaces)."""
    return text


# ------------------------------------------------------------------ a ladder with any boxes (questions)
def ladder2(name, reads, input_text, conds, else_box, after, tests_typed=None, x2=2.25, dsize=DS, gap=0.78,
            first=None):
    """F2.ladder generalised: each Yes box may be an output or a process; after the chain, boxes in a column down
    the left (the chain's ends join the first of them); then Stop. A box is ('output', text, show, size) or
    ('process', text, do, size). first: process boxes between the input and the first decision."""
    x0 = 0.75
    nodes = [Node(1, 'start', 'Start', (x0, 0.0), next=2),
             Node(2, 'input', input_text, (x2, 0.0), reads=reads, next=3, size=(1.15, 0.42))]
    edges = [Edge(1, 2)]
    k = 3
    y = -0.92
    if first:
        edges.append(Edge(2, 3, out='bottom', into='right', via=[(x2, -0.75)]))
        for i, (text, do, size) in enumerate(first):
            nodes.append(Node(k, 'process', text, (x0, -0.75 - 0.62 * i), do=do, next=k + 1, size=size))
            edges.append(Edge(k, k + 1, out='bottom', into='top'))
            k += 1
        y = -0.75 - 0.62 * len(first) - 0.2
    else:
        edges.append(Edge(2, 3, out='bottom', into='top', via=[(x2, -0.4), (x0, -0.4)]))
    branch, ys = [], []

    def make(num, box, at, nxt):
        kind, text, act, size = box
        if kind == 'output':
            return Node(num, 'output', text, at, show=act, next=nxt, size=size)
        return Node(num, 'process', text, at, do=act, next=nxt, size=size)

    for dtext, test, box in conds:
        nodes.append(Node(k, 'decision', dtext, (x0, y), test=test, yes=k + 1, no=None, size=dsize))
        nodes.append(make(k + 1, box, (x2, y), None))
        edges.append(Edge(k, k + 1, 'Yes', out='right', into='left'))
        branch.append(k + 1)
        ys.append(y)
        k += 2
        y -= gap
    wmax = max(n.wh[0] for n in nodes if n.num in branch)
    xr = x2 + wmax / 2 + 0.18
    n_else = None
    if else_box:
        n_else = k
        nodes.append(make(k, else_box, (x0, y + 0.05), None))
        k += 1
        y_join = y - 0.62
    else:
        y_join = y + 0.1
    seq = []
    for box in after:
        seq.append(k)
        nodes.append(make(k, box, (x0, y_join - 0.66 * len(seq[:-1])), None))
        k += 1
    stop = k
    y_stop = y_join - 0.66 * len(after) if after else y_join
    nodes.append(Node(stop, 'stop', 'Stop', (x0, y_stop)))
    join = seq[0] if seq else stop
    for i, b in enumerate(seq):
        nd = next(n for n in nodes if n.num == b)
        nd.next = seq[i + 1] if i + 1 < len(seq) else stop
        edges.append(Edge(b, nd.next, out='bottom', into='top'))
    decs = [n for n in nodes if n.kind == 'decision']
    for i, dn in enumerate(decs):
        dn.no = decs[i + 1].num if i + 1 < len(decs) else (n_else or join)
        edges.append(Edge(dn.num, dn.no, 'No', out='bottom', into='top'))
    for i, b in enumerate(branch):
        nd = next(n for n in nodes if n.num == b)
        nd.next = join
        if i == 0:
            edges.append(Edge(b, join, out='right', into='right', via=[(xr, ys[0]), (xr, y_join)]))
        else:
            edges.append(Edge(b, (xr, ys[i]), out='right', goes_to=join))
    if n_else:
        next(n for n in nodes if n.num == n_else).next = join
        edges.append(Edge(n_else, join, out='bottom', into='top'))
    al = Algo(name=name, title=name, nodes=nodes, edges=edges, tests=[])
    _capture(al)
    return al


def out(text, show_, w=1.05):
    return ('output', text, show_, (w, 0.46))


def proc(text, do, w=1.05):
    return ('process', text, do, (w, 0.42))


def oneway(name, reads, input_text, steps, last, first=None):
    F2.one_way_ifs(name, reads, input_text, steps, last, [], None, 9, first=first)
    return CAP[name]


# ------------------------------------------------------------------ the chapter's own programs (printed flowcharts)
def chapter_items():
    F1.flow_abs()
    al = CAP['c09-flow-abs-v1']
    al.node(5).show = "'Absolute value: ' + str(n)"
    add(Item('abs', 'absolute.py (9.3): the one-way if', al, block('n = int(input("Enter a number: "))'), {'n': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4]}, [['-7'], ['7'], ['0']], where='section 9.3',
             hint='Try a negative number, then a positive one: the No side skips box 4.'))
    F2.ladder('c09-flow-evenodd-v2', ['n'], 'Input n', [('Is n % 2\n== 0?', 'n % 2 == 0', 'Print:\nn is even', "f'{n} is even'")],
              ('Print:\nn is odd', "f'{n} is odd'"), [], None, 9)
    add(Item('evenodd', 'even_odd.py (9.4): if–else', CAP['c09-flow-evenodd-v2'], block('```python {lines predict input=7 label=even_odd.py}'[10:]),
             {'n': 'int'}, {2: [1], 3: [2], 4: [3], 5: [5]}, [['7'], ['8'], ['-7'], ['0']], where='section 9.4',
             hint='Exactly one of boxes 4 and 5 runs, never both.'))
    F2.ladder('c09-flow-first-v2', ['n'], 'Input n',
              [('Is n > 0?', 'n > 0', 'Print\npositive', "'positive'"), ('Is n > −5?', 'n > -5', 'Print\n-4 to 0', "'-4 to 0'"),
               ('Is n % 2\n== 0?', 'n % 2 == 0', 'Print\neven', "'even'")], ('Print\nother', "'other'"), [], None, 9)
    add(Item('first', 'Only the first true condition counts (9.5)', CAP['c09-flow-first-v2'], block('n = -2'), {'n': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]}, [['-2'], ['8'], ['-8'], ['-7']],
             mode='fixed', fixed=(1, ['n']), where='section 9.5',
             hint='For −2 two conditions are true (n > −5 and n % 2 == 0), but only box 6 prints.'))
    F2.ladder('c09-flow-grade-v2', ['per'], 'Input per',
              [('per ≥ 90?', 'per >= 90', 'Print\nGrade A', "'Grade A'"), ('per ≥ 75?', 'per >= 75', 'Print\nGrade B', "'Grade B'"),
               ('per ≥ 60?', 'per >= 60', 'Print\nGrade C', "'Grade C'")], ('Print\nGrade D', "'Grade D'"), [], None, 9)
    add(Item('grade', 'grade.py (9.5): the grade ladder', CAP['c09-flow-grade-v2'], block('per = float(input("Percentage: "))\nif per >= 90:  # box 3'[:34]),
             {'per': 'float'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]},
             [['80'], ['95'], ['75'], ['60'], ['59.9'], ['-5']], where='section 9.5',
             hint='Try exactly 75: the >= gives the boundary to the higher grade. Then try −5.'))
    F2.ladder('c09-flow-wrong-v2', ['per'], 'Input per',
              [('per > 50?', 'per > 50', 'Print\nPass', "'Pass'"), ('per > 90?', 'per > 90', 'Print A', "'A'")], None, [], None, 9)
    add(Item('wrong', 'The wrong order (9.5): per > 50 first', CAP['c09-flow-wrong-v2'],
             'per = float(input("Percentage: "))\nif per > 50:\n    print("Pass")\nelif per > 90:\n    print("A")\n',
             {'per': 'float'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5]}, [['95'], ['70'], ['30']], where='section 9.5',
             hint='No number reaches box 6: try 95, 99, 100. Every mark above 90 is also above 50.'))
    F2.ladder('c09-flow-right-v2', ['per'], 'Input per',
              [('per > 90?', 'per > 90', 'Print A', "'A'"), ('per > 50?', 'per > 50', 'Print\nPass', "'Pass'")],
              ('Print\nFail', "'Fail'"), [], None, 9)
    add(Item('right', 'The right order (9.5): per > 90 first', CAP['c09-flow-right-v2'],
             'per = float(input("Percentage: "))\nif per > 90:\n    print("A")\nelif per > 50:\n    print("Pass")\nelse:\n    print("Fail")\n',
             {'per': 'float'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [7]}, [['95'], ['70'], ['30']], where='section 9.5',
             hint='Now 95 gets A. Compare with the wrong order.'))
    F2.one_way_ifs('c09-flow-twoifs-v2', ['m'], 'Input m',
                   [('m ≥ 90?', 'm >= 90', 'output', 'Print A', "'A'"), ('m ≥ 75?', 'm >= 75', 'output', 'Print B', "'B'")],
                   None, [], None, 9)
    add(Item('twoifs', 'Two separate ifs (9.5)', CAP['c09-flow-twoifs-v2'], block('```python {lines answers label=Two separate ifs}'[10:]),
             {'m': 'int'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5]}, [['95'], ['80'], ['50']], mode='fixed', fixed=(1, ['m']),
             where='section 9.5', hint='For 95 both A and B are printed: two statements, two questions.'))
    F2.ladder('c09-flow-chain-v2', ['m'], 'Input m',
              [('m ≥ 90?', 'm >= 90', 'Print A', "'A'"), ('m ≥ 75?', 'm >= 75', 'Print B', "'B'")], None, [], None, 9)
    add(Item('chain', 'One chain (9.5)', CAP['c09-flow-chain-v2'], block('```python {lines answers label=One chain}'[10:]),
             {'m': 'int'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5]}, [['95'], ['80'], ['50']], mode='fixed', fixed=(1, ['m']),
             where='section 9.5', hint='For 95 only A: after box 4 the chain is over.'))
    F2.nested()
    add(Item('nested', 'nested.py (9.6): a nested if', CAP['c09-flow-nested-v2'], block('```python {lines predict input=7|6 label=nested.py}'[10:]),
             {'a': 'int', 'b': 'int'}, {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [8], 8: [10], 9: [11], 10: [12], 11: [14]},
             [['7', '6'], ['4', '6'], ['4', '9'], ['7', '9']], where='section 9.6',
             hint='The inner question "Is b even?" is asked in both branches, but only one of them runs.'))
    F2.ladder('c09-flow-flat-v2', ['a', 'b'], 'Input a, b',
              [('a and b\neven?', 'a % 2 == 0 and b % 2 == 0', 'Print\nboth even', "'both even'"),
               ('Is a even?', 'a % 2 == 0', 'Print: first\neven, second odd', "'first even, second odd'"),
               ('Is b even?', 'b % 2 == 0', 'Print: first\nodd, second even', "'first odd, second even'")],
              ('Print\nboth odd', "'both odd'"), [], None, 9, osize=(1.2, 0.5), x2=2.3)
    add(Item('flat', 'flat.py (9.6): the same without nesting', CAP['c09-flow-flat-v2'], block('```python {lines predict input=7|6 label=flat.py}'[10:]),
             {'a': 'int', 'b': 'int'}, {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [7], 8: [8], 9: [10]},
             [['7', '6'], ['4', '6'], ['4', '9'], ['7', '9']], where='section 9.6',
             hint='One ladder of three questions; compare the number of steps with nested.py.'))
    import itertools
    F2.one_way_ifs('c09-flow-sort3-v2', ['a', 'b', 'c'], 'Input a, b, c',
                   [('Is a > b?', 'a > b', 'process', 'Swap a, b', 'a, b = b, a'),
                    ('Is b > c?', 'b > c', 'process', 'Swap b, c', 'b, c = c, b'),
                    ('Is a > b?', 'a > b', 'process', 'Swap a, b', 'a, b = b, a')],
                   ('Print a, b, c', "'In order: ' + str(a) + ' ' + str(b) + ' ' + str(c)"), [], None, 9)
    perms = [list(map(str, p)) for p in sorted(set(itertools.permutations((9, 4, 7))))] + [['3', '2', '1'], ['5', '5', '2']]
    add(Item('sort3', 'sort3.py (9.8): three numbers in order', CAP['c09-flow-sort3-v2'],
             block('```python {lines predict input=9|4|7 label=sort3.py}'[10:]), {'a': 'int', 'b': 'int', 'c': 'int'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [6], 6: [7], 7: [8], 8: [9], 9: [10]},
             [['9', '4', '7']] + perms, where='section 9.8, Program 1',
             hint='Try 3, 2, 1: all three swaps run. Try 1, 2, 3: none does.'))
    F2.divisible_strip()
    al = CAP['c09-flow-divisible-v2']
    al.node(6).show = "str(n) + ' is divisible by ' + str(d)"
    al.node(7).show = "str(n) + ' is not divisible by ' + str(d)"
    add(Item('divisible', 'divisible.py (9.8): divisibility', al, block('```python {lines predict input=119|7 label=divisible.py}'[10:]),
             {'n': 'int', 'd': 'int'}, {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [8]},
             [['119', '7'], ['119', '3'], ['119', '0'], ['-12', '4']], where='section 9.8, Program 2',
             hint='Type 0 as the divisor: box 3 catches it before % could stop the program.'))
    F2.one_way_ifs('c09-flow-largest-v2', ['a', 'b', 'c'], 'Input a, b, c',
                   [('Is b > big?', 'b > big', 'process', 'big = b', 'big = b'), ('Is c > big?', 'c > big', 'process', 'big = c', 'big = c')],
                   ('Print big', "'Largest: ' + str(big)"), [], None, 9, first=('big = a', 'big = a'))
    add(Item('largest', 'largest.py (9.8): the largest of three', CAP['c09-flow-largest-v2'],
             block('```python {lines predict input=12|45.5|30 label=largest.py}'[10:]), {'a': 'float', 'b': 'float', 'c': 'float'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [6], 6: [7], 7: [8], 8: [9]},
             [['12', '45.5', '30'], ['5', '5', '2'], ['-4', '-9', '-1'], ['1', '2', '3']], where='section 9.8, Program 3',
             hint='Try 5, 5, 2: two equal largest numbers.'))
    F2.ladder('c09-flow-leap-v2', ['y'], 'Input y',
              [('y % 400\n== 0?', 'y % 400 == 0', 'Print:\nleap year', "str(y) + ' is a leap year'"),
               ('y % 100\n== 0?', 'y % 100 == 0', 'Print: not\na leap year', "str(y) + ' is not a leap year'"),
               ('y % 4\n== 0?', 'y % 4 == 0', 'Print:\nleap year', "str(y) + ' is a leap year'")],
              ('Print: not\na leap year', "str(y) + ' is not a leap year'"), [], None, 9)
    add(Item('leap', 'leap.py (9.8): leap year', CAP['c09-flow-leap-v2'], block('```python {lines predict input=1900 label=leap.py}'[10:]),
             {'y': 'int'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]},
             [['1900'], ['2000'], ['2024'], ['2026']], where='section 9.8, Program 4',
             hint='1900 and 2000 are both divisible by 100; only one is a leap year.'))
    F7.quadratic()
    add(Item('quadratic', 'quadratic.py (9.8): the roots of a quadratic', CAP['c09-flow-quadratic-v7'],
             block('```python {lines predict input=1|-3|2 label=quadratic.py}'[10:]), {'a': 'float', 'b': 'float', 'c': 'float'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [7], 6: [8], 7: [9, 10, 11], 8: [12], 9: [13, 14], 10: [16]},
             [['1', '-3', '2'], ['1', '2', '1'], ['1', '1', '1'], ['0', '2', '1'], ['2', '-7', '3']], where='section 9.8, Program 5',
             hint='Try 1, 2, 1 (equal roots) and 1, 1, 1 (no real roots).'))
    F7.triangle()
    add(Item('triangle', 'triangle.py (9.8): a triangle from three sticks', CAP['c09-flow-triangle-v7'],
             block('```python {lines predict input=1|1|12 label=triangle.py}'[10:]), {'a': 'float', 'b': 'float', 'c': 'float'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [7]}, [['1', '1', '12'], ['4', '5', '6'], ['6', '2', '3'], ['1', '2', '3']],
             where='section 9.8, Program 6', hint='One decision box, one condition joined by or.'))


# ------------------------------------------------------------------ the questions (G8: their flowcharts online)
def question_items():
    al = ladder2('c09-q-sign', ['n'], 'Input n',
                 [('Is n > 0?', 'n > 0', out('Print\nPositive', "'Positive'")),
                  ('Is n < 0?', 'n < 0', out('Print\nNegative', "'Negative'"))], out('Print\nZero', "'Zero'"), [])
    add(Item('q-sign', 'Exam Corner: positive, negative or zero', al, block('n = float(input("Enter a number: "))'),
             {'n': 'float'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [7]}, [['-12'], ['5'], ['0']],
             where='Exam Corner', path=['-12'], hint='Zero needs no condition: it is what is left.'))
    py = ('per = float(input("Percentage: "))\nif per >= 90:\n    print("A")\nelif per > 80:\n    print("B")\nelif per > 60:\n'
          '    print("C")\nelif per > 50:\n    print("D")\nelif per > 33:\n    print("E")\nelse:\n    print("Needs improvement")\n')
    al = ladder2('c09-q-grade5', ['per'], 'Input per',
                 [('per ≥ 90?', 'per >= 90', out('Print A', "'A'")), ('per > 80?', 'per > 80', out('Print B', "'B'")),
                  ('per > 60?', 'per > 60', out('Print C', "'C'")), ('per > 50?', 'per > 50', out('Print D', "'D'")),
                  ('per > 33?', 'per > 33', out('Print E', "'E'"))], out('Print: Needs\nimprovement', "'Needs improvement'", 1.25), [])
    add(Item('q-grade5', 'Exam Corner: five grades and "Needs improvement"', al, py, {'per': 'float'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [8], 10: [9], 11: [10], 12: [11], 13: [13]},
             [['80'], ['95'], ['90'], ['81'], ['61'], ['51'], ['34'], ['33']], where='Exam Corner', path=['80'],
             hint='Exactly 80 is not "above 80": it gets C.'))
    py = 'marks = 33\nif marks > 33:\n    print("Pass")\nelse:\n    print("Fail")\n'
    al = ladder2('c09-q-q1', ['marks'], 'Input marks', [('marks > 33?', 'marks > 33', out('Print Pass', "'Pass'"))],
                 out('Print Fail', "'Fail'"), [])
    add(Item('q1', 'Q1: pass or fail with > 33', al, py, {'marks': 'int'}, {2: [1], 3: [2], 4: [3], 5: [5]},
             [['33'], ['34'], ['20']], mode='fixed', fixed=(1, ['marks']), where='Q1', path=['33'],
             hint='33 > 33 is False: the boundary needs >=.'))
    py = 'n = int(input("n: "))\nif n % 2 == 0:\n    print("even")\nelse:\n    print("odd")\n'
    al = ladder2('c09-q-q5', ['n'], 'Input n', [('Is n % 2\n== 0?', 'n % 2 == 0', out('Print even', "'even'"))],
                 out('Print odd', "'odd'"), [])
    add(Item('q5', 'Q5: the corrected program', al, py, {'n': 'int'}, {2: [1], 3: [2], 4: [3], 5: [5]},
             [['7'], ['10']], where='Q5', path=['7'], hint='One decision; else needs no condition.'))
    py = ('n = int(input())\nif n % 3 == 0 and n % 5 == 0:\n    print("both")\nelif n % 3 == 0:\n    print("three")\n'
          'elif n % 5 == 0:\n    print("five")\nelse:\n    print("neither")\n')
    assert py == block('{norun lines}'), block('{norun lines}')
    al = ladder2('c09-q-q6', ['n'], 'Input n',
                 [('n % 3 == 0 and\nn % 5 == 0?', 'n % 3 == 0 and n % 5 == 0', out('Print both', "'both'")),
                  ('n % 3\n== 0?', 'n % 3 == 0', out('Print three', "'three'")),
                  ('n % 5\n== 0?', 'n % 5 == 0', out('Print five', "'five'"))], out('Print\nneither', "'neither'"), [],
                 dsize=(1.3, 0.66), gap=0.84)
    add(Item('q6', 'Q6: both, three, five or neither', al, py, {'n': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]}, [['15'], ['6'], ['7'], ['10']],
             where='Q6', path=['15'], hint='15 is divisible by 3 too, but the first condition catches it.'))
    al = ladder2('c09-q-q7', ['bill'], 'Input bill',
                 [('bill ≥ 1000?', 'bill >= 1000', proc('delivery = 0', 'delivery = 0', 1.15)),
                  ('bill ≥ 500?', 'bill >= 500', proc('delivery = 49', 'delivery = 49', 1.15))],
                 proc('delivery = 79', 'delivery = 79', 1.15),
                 [out('Print\ndelivery', "'Delivery: ' + str(delivery)", 1.15),
                  out('Print bill +\ndelivery', "'Total: ' + str(bill + delivery)", 1.15)])
    add(Item('q7', 'Q7: the delivery charge', al, block('bill = float(input("Bill: "))'), {'bill': 'float'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [7], 8: [8], 9: [9]}, [['650'], ['1000'], ['499.5'], ['500']],
             where='Q7', path=['650'], hint='Every branch sets delivery, so boxes 8 and 9 can always print it.'))
    # Q10 (a): nested, drawn as nested.py is
    py_a = block('```python {lines answers label=(a) nested}'[10:])
    yt, yb = 1.85, 0.75
    nodes = [Node(1, 'start', 'Start', (0.6, 2.55), next=2),
             Node(2, 'input', 'Input\nmember, bill', (0.6, 1.85), reads=['member', 'bill'], next=3, size=(1.05, 0.5)),
             Node(3, 'decision', 'member?', (2.0, 1.85), test='member', yes=4, no=7, size=DS),
             Node(4, 'decision', 'bill > 2000?', (3.65, 2.6), test='bill > 2000', yes=5, no=6, size=(1.25, 0.6)),
             Node(5, 'process', 'points = 100', (5.35, 3.15), do='points = 100', next=8, size=(1.15, 0.42)),
             Node(6, 'process', 'points = 20', (5.35, 2.15), do='points = 20', next=8, size=(1.15, 0.42)),
             Node(7, 'process', 'points = 0', (3.65, 1.1), do='points = 0', next=8, size=(1.15, 0.42)),
             Node(8, 'output', 'Print points', (5.35, 1.1), show='points', next=9, size=(1.15, 0.46)),
             Node(9, 'stop', 'Stop', (5.35, 0.35))]
    edges = [Edge(1, 2), Edge(2, 3), Edge(3, 4, 'Yes', out='top', into='left', via=[(2.0, 2.6)]),
             Edge(3, 7, 'No', out='bottom', into='left', via=[(2.0, 1.1)]),
             Edge(4, 5, 'Yes', out='top', into='left', via=[(3.65, 3.15)]),
             Edge(4, 6, 'No', out='bottom', into='left', via=[(3.65, 2.15)], label_at=(3.47, 2.1)),
             Edge(5, 8, out='right', into='right', via=[(6.12, 3.15), (6.12, 1.1)]),
             Edge(6, (6.12, 2.15), out='right', goes_to=8),
             Edge(7, 8), Edge(8, 9)]
    al = Algo(name='c09-q-q10a', title='q10a', nodes=nodes, edges=edges, tests=[])
    _capture(al)
    add(Item('q10a', 'Q10 (a): points with a nested if', al, py_a, {'member': 'bool', 'bill': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [6], 7: [8], 8: [9]},
             [['True', '2500'], ['True', '1500'], ['False', '2500'], ['True', '2000']], mode='fixed', fixed=(1, ['member', 'bill']),
             where='Q10', path=['True', '2500'], hint='For a non-member the bill is never asked about.'))
    al = ladder2('c09-q-q10b', ['member', 'bill'], 'Input\nmember, bill',
                 [('member and\nbill > 2000?', 'member and bill > 2000', proc('points = 100', 'points = 100', 1.15)),
                  ('member?', 'member', proc('points = 20', 'points = 20', 1.15))],
                 proc('points = 0', 'points = 0', 1.15), [out('Print points', 'points', 1.15)], dsize=(1.3, 0.66), gap=0.84)
    add(Item('q10b', 'Q10 (b): points without nesting', al, block('```python {lines answers label=(b) flat}'[10:]),
             {'member': 'bool', 'bill': 'int'}, {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [7], 8: [8]},
             [['True', '2500'], ['True', '1500'], ['False', '2500'], ['True', '2000']], mode='fixed', fixed=(1, ['member', 'bill']),
             where='Q10', path=['True', '1500'], hint='elif member: is reached only when the first condition failed.'))
    al = ladder2('c09-q-q11', ['ch'], 'Input ch',
                 [('"A" ≤ ch ≤ "Z"?', '"A" <= ch <= "Z"', out('Print: Capital\nletter', "'Capital letter'", 1.2)),
                  ('"a" ≤ ch ≤ "z"?', '"a" <= ch <= "z"', out('Print: Small\nletter', "'Small letter'", 1.2)),
                  ('"0" ≤ ch ≤ "9"?', '"0" <= ch <= "9"', out('Print Digit', "'Digit'", 1.2))],
                 out('Print: Some-\nthing else', "'Something else'", 1.2), [], dsize=(1.4, 0.62), gap=0.82, x2=2.4)
    add(Item('q11', 'Q11: what kind of character?', al, block('```python {lines norun label=character.py}'[10:]), {'ch': 'str'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9]}, [['g'], ['Q'], ['7'], ['#'], [' ']],
             where='Q11', path=['g'], hint='Characters are compared by their codes: capitals 65–90, small 97–122, digits 48–57.'))
    # Q12, the calculator: a chain on the choice; inside the fourth branch, a decision on b
    py12 = block('```python {lines input=12|5|4 label=calculator.py}'[10:])
    x0, x2, x3 = 0.75, 2.3, 3.95
    ys = [-2.2, -3.0, -3.8, -4.6]
    y_end, y_q = -6.15, -5.45
    O2 = (1.25, 0.5)
    nodes = [Node(1, 'start', 'Start', (x0, 0.0), next=2),
             Node(2, 'input', 'Input a, b', (x2, 0.0), reads=['a', 'b'], next=3, size=(1.16, 0.42)),
             Node(3, 'output', 'Print\nthe menu', (x0, -0.75), show="'1. Add  2. Subtract  3. Multiply  4. Divide'", next=4,
                  size=(1.16, 0.5)),
             Node(4, 'input', 'Input choice', (x0, -1.42), reads=['choice'], next=5, size=(1.16, 0.42))]
    texts = [('Print a + b', "'Sum: ' + str(a + b)"), ('Print a − b', "'Difference: ' + str(a - b)"),
             ('Print a × b', "'Product: ' + str(a * b)")]
    k = 5
    for i in range(4):
        nodes.append(Node(k, 'decision', f'choice\n== {i + 1}?', (x0, ys[i]), test=f'choice == {i + 1}', yes=k + 1,
                          no=k + 2 if i < 3 else 14, size=DS))
        if i < 3:
            nodes.append(Node(k + 1, 'output', texts[i][0], (x2, ys[i]), show=texts[i][1], next=16, size=O2))
        k += 2
    nodes += [Node(12, 'decision', 'Is b == 0?', (x2, ys[3]), test='b == 0', yes=13, no=15, size=DS),
              Node(13, 'output', 'Print: cannot\ndivide by 0', (x3, ys[3]), show="'Cannot divide by 0'", next=16, size=O2),
              Node(14, 'output', 'Print: not a\nchoice', (x0, y_q), show="'Not a choice on the menu'", next=16, size=O2),
              Node(16, 'stop', 'Stop', (x3, y_end)),
              Node(15, 'output', 'Print a / b', (x2, y_q), show="'Quotient: ' + str(a / b)", next=16, size=O2)]
    for x in nodes:
        if x.num == 11:
            x.yes = 12
    xr = x3 + O2[0] / 2 + 0.2
    edges = [Edge(1, 2), Edge(2, 3, out='bottom', into='right', via=[(x2, -0.75)]), Edge(3, 4, out='bottom', into='top'),
             Edge(4, 5, out='bottom', into='top'),
             Edge(5, 6, 'Yes', out='right', into='left'), Edge(7, 8, 'Yes', out='right', into='left'),
             Edge(9, 10, 'Yes', out='right', into='left'), Edge(11, 12, 'Yes', out='right', into='left'),
             Edge(5, 7, 'No', out='bottom', into='top'), Edge(7, 9, 'No', out='bottom', into='top'),
             Edge(9, 11, 'No', out='bottom', into='top'), Edge(11, 14, 'No', out='bottom', into='top'),
             Edge(12, 13, 'Yes', out='right', into='left'),
             Edge(12, 15, 'No', out='bottom', into='top'),
             Edge(6, 16, out='right', into='right', via=[(xr, ys[0]), (xr, y_end)]),
             Edge(8, (xr, ys[1]), out='right', goes_to=16), Edge(10, (xr, ys[2]), out='right', goes_to=16),
             Edge(13, (xr, ys[3]), out='right', goes_to=16), Edge(15, (xr, y_q), out='right', goes_to=16),
             Edge(14, 16, out='bottom', into='left', via=[(x0, y_end)])]
    al = Algo(name='c09-q-q12', title='calculator', nodes=nodes, edges=edges, tests=[])
    _capture(al)
    add(Item('q12', 'Q12: the menu-driven calculator', al, py12, {'a': 'int', 'b': 'int', 'choice': 'int'},
             {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [7], 8: [8], 9: [9], 10: [10], 11: [11], 12: [12], 13: [13],
              15: [15], 14: [17]},
             [['12', '5', '4'], ['12', '5', '1'], ['12', '5', '2'], ['12', '5', '3'], ['12', '0', '4'], ['12', '5', '7']],
             where='Q12', path=['12', '5', '4'], hint='Try 12, 0, 4: the inner decision refuses division by 0.'))
    # Check yourself programs
    py = 'bill = 999\ndelivery = 49\nif bill > 999:\n    delivery = 0\nprint(bill + delivery)\n'
    al = oneway('c09-q-cy-free', ['bill'], 'Input bill',
                [('bill > 999?', 'bill > 999', 'process', 'delivery = 0', 'delivery = 0')],
                ('Print bill +\ndelivery', 'bill + delivery'), first=('delivery = 49', 'delivery = 49'))
    add(Item('cy-free', 'Check yourself 9.3 (1): free delivery for 999?', al, py, {'bill': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5]}, [['999'], ['1250'], ['1000']], mode='fixed', fixed=(1, ['bill']),
             where='Check yourself, section 9.3', path=['999'], hint='999 > 999 is False: the ₹49 stays.'))
    py = 'qty = int(input("Quantity: "))\nif qty == 0:\n    print("Out of stock")\n'
    al = oneway('c09-q-cy-stock', ['qty'], 'Input qty',
                [('qty == 0?', 'qty == 0', 'output', 'Print: Out\nof stock', "'Out of stock'")], None)
    add(Item('cy-stock', 'Check yourself 9.3 (2): out of stock', al, py, {'qty': 'int'}, {2: [1], 3: [2], 4: [3]},
             [['0'], ['5']], where='Check yourself, section 9.3', path=['0'], hint='A one-way if: for 5 nothing is printed.'))
    py = 'temp = float(input("Room temperature: "))\nif temp < 20:\n    heater = "on"\nelse:\n    heater = "off"\nprint("Heater", heater)\n'
    al = ladder2('c09-q-cy-heater', ['temp'], 'Input temp', [('temp < 20?', 'temp < 20', proc('heater = "on"', 'heater = "on"', 1.15))],
                 proc('heater = "off"', 'heater = "off"', 1.15), [out('Print heater', "'Heater ' + heater", 1.15)])
    add(Item('cy-heater', 'Check yourself 9.3 (3): the smart heater', al, py, {'temp': 'float'},
             {2: [1], 3: [2], 4: [3], 5: [5], 6: [6]}, [['18.5'], ['20'], ['25']], where='Check yourself, section 9.3',
             path=['18.5'], hint='Exactly 20 is not below 20: the heater stays off.'))
    py = block('```python {lines answers label=Member price or normal price}'[10:])
    al = ladder2('c09-q-cy-member', ['price', 'member'], 'Input\nprice, member',
                 [('member?', 'member', proc('pay = price × 0.9', 'pay = price * 0.9', 1.35))], proc('pay = price', 'pay = price', 1.15),
                 [out('Print pay', 'pay', 1.15)], x2=2.4)
    add(Item('cy-member', 'Check yourself 9.4 (1): the member price', al, py, {'price': 'int', 'member': 'bool'},
             {2: [1, 2], 3: [3], 4: [4], 5: [6], 6: [7]}, [['1000', 'True'], ['1000', 'False']], mode='fixed',
             fixed=[(1, ['price']), (2, ['member'])], where='Check yourself, section 9.4', path=['1000', 'True'],
             hint='price * 0.9 is a float: 900.0.'))
    py = 'marks = int(input("Marks: "))\nif marks >= 33:\n    print("Pass")\nelse:\n    print("Fail")\n'
    al = ladder2('c09-q-cy-pass', ['marks'], 'Input marks', [('marks ≥ 33?', 'marks >= 33', out('Print Pass', "'Pass'"))],
                 out('Print Fail', "'Fail'"), [])
    add(Item('cy-pass', 'Check yourself 9.4 (2): pass or fail with >= 33', al, py, {'marks': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [5]}, [['33'], ['32'], ['70']], where='Check yourself, section 9.4', path=['33'],
             hint='Compare with Q1: here 33 passes.'))
    py = block('```python {lines answers label=The discount slabs}'[10:])
    al = ladder2('c09-q-cy-discount', ['bill'], 'Input bill',
                 [('bill ≥ 5000?', 'bill >= 5000', proc('d = 20', 'd = 20')), ('bill ≥ 2000?', 'bill >= 2000', proc('d = 10', 'd = 10')),
                  ('bill ≥ 1000?', 'bill >= 1000', proc('d = 5', 'd = 5'))], proc('d = 0', 'd = 0'),
                 [proc('pay = bill −\nbill × d / 100', 'pay = bill - bill * d / 100', 1.35), out('Print d, pay', "str(d) + ' ' + str(pay)", 1.15)])
    add(Item('cy-discount', 'Check yourself 9.5 (1): the discount for 999', al, py, {'bill': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [6], 8: [7], 9: [9], 10: [10], 11: [11]},
             [['999'], ['2400'], ['5000'], ['1000']], mode='fixed', fixed=(1, ['bill']),
             where='Check yourself, section 9.5', path=['999'], hint='All three conditions are false for 999.'))
    py = 'bill, member = 1200, True\npoints = 0\nif bill > 999 and member:\n    points = 50\nprint(points)\n'
    al = oneway('c09-q-cy-and', ['bill', 'member'], 'Input\nbill, member',
                [('bill > 999\nand member?', 'bill > 999 and member', 'process', 'points = 50', 'points = 50')],
                ('Print points', 'points'), first=('points = 0', 'points = 0'))
    add(Item('cy-and', 'Check yourself 9.6 (2): one header with and', al, py, {'bill': 'int', 'member': 'bool'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5]}, [['1200', 'True'], ['1200', 'False'], ['500', 'True']], mode='fixed',
             fixed=(1, ['bill', 'member']), where='Check yourself, section 9.6', path=['1200', 'True'],
             hint='Both parts must be true; no nesting is needed.'))


MORE = {}     # key -> program text, for the section pages


def more_items():
    """Programs of the online section pages (O4, O8), each with its flowchart; in the player as "More programs"."""
    py = ('a = float(input("a: "))\nb = float(input("b: "))\nif a > b:\n    print("Larger:", a)\nelif b > a:\n'
          '    print("Larger:", b)\nelse:\n    print("Both are equal")\n')
    al = ladder2('c09-m-larger', ['a', 'b'], 'Input a, b',
                 [('Is a > b?', 'a > b', out('Print a', "'Larger: ' + str(a)")), ('Is b > a?', 'b > a', out('Print b', "'Larger: ' + str(b)"))],
                 out('Print: both\nare equal', "'Both are equal'"), [])
    add(Item('m-larger', 'Online 9.4: the larger of two numbers', al, py, {'a': 'float', 'b': 'float'},
             {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [8]}, [['12', '7'], ['3', '9.5'], ['4', '4']],
             where='online page for 9.3 and 9.4', path=['12', '7'], hint='Try two equal numbers: the third answer.'))
    py = 'a = float(input("a: "))\nb = float(input("b: "))\nif a > b:\n    diff = a - b\nelse:\n    diff = b - a\nprint("Difference:", diff)\n'
    al = ladder2('c09-m-diff', ['a', 'b'], 'Input a, b', [('Is a > b?', 'a > b', proc('diff = a − b', 'diff = a - b', 1.15))],
                 proc('diff = b − a', 'diff = b - a', 1.15), [out('Print diff', "'Difference: ' + str(diff)", 1.15)])
    add(Item('m-diff', 'Online 9.4: the positive difference', al, py, {'a': 'float', 'b': 'float'},
             {2: [1, 2], 3: [3], 4: [4], 5: [6], 6: [7]}, [['3', '10'], ['10', '3'], ['5', '5']],
             where='online page for 9.3 and 9.4', path=['3', '10'], hint='The answer is never negative.'))
    py = ('a = float(input("a: "))\nop = input("Operator (+ - * /): ")\nb = float(input("b: "))\nif op == "+":\n    print(a + b)\n'
          'elif op == "-":\n    print(a - b)\nelif op == "*":\n    print(a * b)\nelif op == "/" and b != 0:\n    print(a / b)\n'
          'elif op == "/":\n    print("Cannot divide by 0")\nelse:\n    print("Unknown operator")\n')
    al = ladder2('c09-m-opcalc', ['a', 'op', 'b'], 'Input a, op, b',
                 [('op == "+"?', 'op == "+"', out('Print a + b', 'a + b', 1.2)), ('op == "-"?', 'op == "-"', out('Print a − b', 'a - b', 1.2)),
                  ('op == "*"?', 'op == "*"', out('Print a × b', 'a * b', 1.2)),
                  ('op == "/" and\nb != 0?', 'op == "/" and b != 0', out('Print a / b', 'a / b', 1.2)),
                  ('op == "/"?', 'op == "/"', out('Print: cannot\ndivide by 0', "'Cannot divide by 0'", 1.2))],
                 out('Print: unknown\noperator', "'Unknown operator'", 1.2), [], dsize=(1.3, 0.64), gap=0.82, x2=2.35)
    add(Item('m-opcalc', 'Online 9.8: a calculator with an operator symbol', al, py, {'a': 'float', 'op': 'str', 'b': 'float'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [6], 6: [7], 7: [8], 8: [9], 9: [10], 10: [11], 11: [12], 12: [13], 13: [15]},
             [['12', '/', '5'], ['12', '+', '5'], ['12', '-', '5'], ['12', '*', '5'], ['12', '/', '0'], ['12', '%', '5']],
             where='online page for 9.8', path=['12', '/', '0'], hint='Type % as the operator: it is not on the list.'))
    py = ('a = int(input("Angle 1: "))\nb = int(input("Angle 2: "))\nc = int(input("Angle 3: "))\n'
          'if a <= 0 or b <= 0 or c <= 0 or a + b + c != 180:\n    print("Not a triangle")\n'
          'elif a == 90 or b == 90 or c == 90:\n    print("Right-angled")\nelif a > 90 or b > 90 or c > 90:\n'
          '    print("Obtuse-angled")\nelse:\n    print("Acute-angled")\n')
    al = ladder2('c09-m-angles', ['a', 'b', 'c'], 'Input a, b, c',
                 [('a <= 0 or b <= 0 or\nc <= 0 or\na + b + c != 180?', 'a <= 0 or b <= 0 or c <= 0 or a + b + c != 180',
                   out('Print: not\na triangle', "'Not a triangle'", 1.2)),
                  ('a == 90 or\nb == 90 or\nc == 90?', 'a == 90 or b == 90 or c == 90', out('Print: right-\nangled', "'Right-angled'", 1.2)),
                  ('a > 90 or\nb > 90 or\nc > 90?', 'a > 90 or b > 90 or c > 90', out('Print: obtuse-\nangled', "'Obtuse-angled'", 1.2))],
                 out('Print: acute-\nangled', "'Acute-angled'", 1.2), [], dsize=(1.75, 0.9), gap=1.05, x2=2.7)
    add(Item('m-angles', 'Online 9.8: a triangle from three angles', al, py, {'a': 'int', 'b': 'int', 'c': 'int'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [6], 6: [7], 7: [8], 8: [9], 9: [11]},
             [['30', '60', '90'], ['60', '60', '60'], ['100', '50', '30'], ['90', '90', '0'], ['50', '50', '50']],
             where='online page for 9.8', path=['30', '60', '90'], hint='Try 90, 90, 0: the first decision catches the 0.'))
    py = ('weight = float(input("Weight in kg: "))\nheight = float(input("Height in m: "))\nbmi = weight / (height * height)\n'
          'if bmi < 18.5:\n    print("Underweight")\nelif bmi < 25:\n    print("Normal")\nelif bmi < 30:\n'
          '    print("Overweight")\nelse:\n    print("Obese")\n')
    al = ladder2('c09-m-bmi', ['weight', 'height'], 'Input\nweight, height',
                 [('bmi < 18.5?', 'bmi < 18.5', out('Print\nUnderweight', "'Underweight'")), ('bmi < 25?', 'bmi < 25', out('Print Normal', "'Normal'")),
                  ('bmi < 30?', 'bmi < 30', out('Print\nOverweight', "'Overweight'"))], out('Print Obese', "'Obese'"), [],
                 first=[('bmi = weight /\n(height × height)', 'bmi = weight / (height * height)', (1.45, 0.5))])
    add(Item('m-bmi', 'Online 9.8: BMI slabs', al, py, {'weight': 'float', 'height': 'float'},
             {2: [1, 2], 3: [3], 4: [4], 5: [5], 6: [6], 7: [7], 8: [8], 9: [9], 10: [11]},
             [['60', '1.7'], ['45', '1.7'], ['80', '1.7'], ['95', '1.7']], where='online page for 9.8', path=['60', '1.7'],
             hint='The slabs are "below 18.5", "below 25", "below 30": each elif is asked only when the one above said No.'))
    py = ('units = int(input("Units used: "))\nif units <= 100:\n    bill = units * 5\nelif units <= 200:\n'
          '    bill = 500 + (units - 100) * 7\nelse:\n    bill = 1200 + (units - 200) * 10\nprint("Bill:", bill)\n')
    al = ladder2('c09-m-electric', ['units'], 'Input units',
                 [('units ≤ 100?', 'units <= 100', proc('bill = units × 5', 'bill = units * 5', 1.6)),
                  ('units ≤ 200?', 'units <= 200', proc('bill = 500 +\n(units − 100) × 7', 'bill = 500 + (units - 100) * 7', 1.6))],
                 proc('bill = 1200 +\n(units − 200) × 10', 'bill = 1200 + (units - 200) * 10', 1.6), [out('Print bill', "'Bill: ' + str(bill)", 1.2)],
                 x2=2.55)
    add(Item('m-electric', 'Online 9.8: an electricity bill in slabs', al, py, {'units': 'int'},
             {2: [1], 3: [2], 4: [3], 5: [4], 6: [5], 7: [7], 8: [8]}, [['250'], ['80'], ['100'], ['150'], ['200']],
             where='online page for 9.8', path=['250'], hint='250 units: 100 at ₹5, 100 at ₹7, 50 at ₹10.'))
    py = ('a = int(input("a: "))\nb = int(input("b: "))\nc = int(input("c: "))\nif a == b == c:\n    total = 0\nelif a == b:\n'
          '    total = c\nelif b == c:\n    total = a\nelif a == c:\n    total = b\nelse:\n    total = a + b + c\n'
          'print("Sum of the numbers that are not repeated:", total)\n')
    al = ladder2('c09-m-unique', ['a', 'b', 'c'], 'Input a, b, c',
                 [('a == b == c?', 'a == b == c', proc('total = 0', 'total = 0', 1.2)), ('a == b?', 'a == b', proc('total = c', 'total = c', 1.2)),
                  ('b == c?', 'b == c', proc('total = a', 'total = a', 1.2)), ('a == c?', 'a == c', proc('total = b', 'total = b', 1.2))],
                 proc('total = a + b + c', 'total = a + b + c', 1.45), [out('Print total', "'Sum of the numbers that are not repeated: ' + str(total)", 1.2)],
                 dsize=(1.25, 0.6))
    add(Item('m-unique', 'Online 9.8: the sum of the numbers that are not repeated', al, py, {'a': 'int', 'b': 'int', 'c': 'int'},
             {2: [1, 2, 3], 3: [4], 4: [5], 5: [6], 6: [7], 7: [8], 8: [9], 9: [10], 10: [11], 11: [13], 12: [14]},
             [['4', '7', '4'], ['5', '5', '5'], ['2', '2', '9'], ['3', '8', '8'], ['1', '2', '3']], where='online page for 9.8',
             path=['4', '7', '4'], hint='4, 7, 4: the 4 is repeated, so only 7 counts.'))


def build():
    if not ITEMS:
        chapter_items()
        question_items()
        more_items()
    return ITEMS


def verify(item):
    """The flowchart and the program print the same lines for every example; each decision's condition is in its line."""
    n = 0
    plines = item.program.split('\n')
    for x in item.algo.nodes:
        if x.kind in ('start', 'stop'):
            assert x.num not in item.lines, (item.key, x.num)
            continue
        assert x.num in item.lines, (item.key, 'box without a line', x.num)
        if x.kind == 'decision':
            ln = ' '.join(plines[i - 1] for i in item.lines[x.num])
            assert x.test in ln, (item.key, x.num, x.test, ln)
        n += 1
    for typed in item.examples + ([item.path] if item.path else []):
        got, _ = item.algo.run(item.convert(typed))
        want = run_py(item, typed)
        assert got == want, (item.key, typed, got, want)
        n += 1
    return n


def draw(item, path=False):
    """The flowchart into book/assets/images/ch09/ (no grey copy: the website shows colour)."""
    import copy
    a = copy.copy(item.algo)
    a.name = 'c09-web-' + item.key + ('-path' if path else '')
    steps = None
    if path:
        _, trace = item.algo.run(item.convert(item.path))
        steps = [r['step'] for r in trace]
    p, wd, ht = a.draw(IMG, path=steps)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return a, p


if __name__ == '__main__':
    total = 0
    for it in build().values():
        total += verify(it)
    print(len(ITEMS), 'flowcharts;', total, 'checks')
