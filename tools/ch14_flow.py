"""Chapter 14: every flowchart of the online pages, made from its Python program (4 Dec 2026; online plan
ch14-online-plan-v4-1.md, O-D approved: the programs of the text on their section pages O11 (14.7), O13 (14.8, the
e-mail problem, BM11) and O14 (14.9, the four programs and the more programs, BM12, Y7, NCERT's problem 2); the
questions' on O16).

The drawing and the box-by-box run are Chapter 13's (tools/ch13_flow.py, itself Chapter 12's and Chapter 10's). What is
new for tuples:
- a `for` whose target is several names (`for roll, name, mark in students:`) unpacks each item: the box says
  "roll, name, mark = the next item", and the run unpacks as Python does;
- `T = T + (int(w),)` is an ordinary process box: a new tuple each time.
Programs of the book are taken from the printed chapter (the newest ch14-tuples-vN.md) by their label.
Run from the repository root:  python tools/ch14_flow.py"""
import ast
import copy
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F10  # noqa: E402
import ch12_flow as F12  # noqa: E402
import ch13_flow as F13  # noqa: E402
from ch14_common import IMG, chapter_md  # noqa: E402

MD = chapter_md()
GAP = F10.GAP


def block(label):
    """The fenced python block of the chapter whose fence ends with label=<label>."""
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return m.group(2) + '\n'
    raise KeyError(label)


def fence_input(label):
    """The typed inputs printed with a program (input=a|b|c on its fence)."""
    for m in re.finditer(r'```python \{([^}]*)\}', MD):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            i = re.search(r'input=(.*?) label=', m.group(1))
            return i.group(1).split('|') if i else []
    raise KeyError(label)


def qblock(n):
    """Book v8 (plan v6-1, O-E): the program of question Qn, found by its "**Qn.**" line (not by its label), and its
    typed inputs."""
    part = MD.split(f'\n**Q{n}.**', 1)[1]
    part = re.split(r'\n\*\*Q\d+\.\*\*', part, 1)[0]
    m = re.search(r'```python \{([^}]*)\}\n(.*?)\n```', part, re.S)
    assert m, f'Q{n} has no program'
    inp = re.search(r'input=(.*?)(?: label=|$)', m.group(1))
    return m.group(2) + '\n', (inp.group(1).split('|') if inp else [])


def section_of(label):
    """The section (14.x) in which the block labelled `label` is printed."""
    for m in re.finditer(r'```python \{([^}]*)\}\n', MD):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            return re.findall(r'(?m)^## (14\.\d+) ', MD[:m.start()])[-1]
    raise KeyError(label)


# Book v8 (plan v6-1, O-E): the short programs of the sections, one idea each; their flowcharts on the 1412 page.
DEMOS = [('A placed order', 'd-placed-order'), ('Changing the price', 'd-changing-price'), ('tuple()', 'd-tuple'),
         ('Commas', 'd-commas'), ('Positions and slices', 'd-positions'), ('Position 4', 'd-position-4'),
         ('Operations', 'd-operations'), ('Three loops', 'd-three-loops'), ('del sizes', 'd-del'),
         ('A new tuple', 'd-new-tuple'), ('Through a list', 'd-through-list'), ('By slicing', 'd-by-slicing'),
         ('A list inside a tuple', 'd-list-inside'), ('sorted()', 'd-sorted'),
         ('Unpacking a placed order', 'd-unpack-order'), ('Unpacking a list', 'd-unpack-list'),
         ('Expressions on the right', 'd-right-side'), ('The swap', 'd-swap'), ('divmod()', 'd-divmod'),
         ('Two indices', 'd-two-indices'), ('partition()', 'd-partition'), ('Three names', 'd-three-names')]

# Book v8: the questions with a program, under v8's numbers: number, title, one more input (Q17 is three lines, each
# run on its own after line 1, so it is not one program with a path)
QUESTIONS = [(6, 'slices, len(), max() and min(), repetition', None), (7, 'a tuple of characters', None),
             (8, '"update" the last mark, with the error', None), (9, 'a position with a decimal point', None),
             (10, 'a tuple into a list without methods', None), (11, 'total, percentage and highest', None),
             (12, 'index(), count(), + and the functions', None), (15, 'a new tuple, the same list: is', None),
             (16, 't = (5) and len()', None), (18, 'expressions on the right, then a swap', None),
             (19, 'positions and slices with a step', None), (20, 'the mean and the grade', None),
             (21, 'descending order, "update" the last item, count', ['5 3 9']),
             (22, 'positive and negative numbers', None), (23, 'the sizes without repeats', None),
             (24, 'user names and domains of e-mail IDs', ['1', 'admin']), (25, 'a nested tuple of marks, read from input', ['1', '40 50 60'])]


class Builder(F13.Builder):
    """Chapter 13's builder + a for loop whose target is several names (unpacking each item); book v8 (Q23): an
    input() inside a longer expression, `ids = ids + (input("E-mail ID: "),)`, is drawn as an input box
    (`e_id = input(...)`) and a process box (`ids = ids + (e_id,)`), both tied to that line."""

    def _expand(self, stmts):
        out = []
        for st in super()._expand(stmts):
            v = getattr(st, 'value', None)
            if isinstance(st, ast.Assign) and v is not None and not F13._is_input(v):
                found = [n for n in ast.walk(v) if F13._is_input(n)]
                inner = v.args[0] if (isinstance(v, ast.Call) and getattr(v.func, 'id', '') in ('int', 'float')
                                      and v.args) else None
                if found and found[0] is not inner:
                    a = ast.Assign(targets=[ast.Name('e_id', ast.Store())], value=found[0])
                    a.lineno = st.lineno
                    b = ast.Pass()
                    b.lineno = st.lineno
                    b._ch12 = ast.get_source_segment(self.src, st).replace(ast.get_source_segment(self.src, found[0]),
                                                                           'e_id')
                    out += [a, b]
                    continue
            out.append(st)
        return out

    def simple(self, st):
        """Book v8 (O-C, NCERT's circle program on the 14.6 page): a `def` is one process box, "Define the function
        circle(r)", tied to all its lines; running the box defines the function, and a later box calls it."""
        if isinstance(st, ast.FunctionDef):
            args = ', '.join(a.arg for a in st.args.args)
            return ('process', f'Define the function\n{st.name}({args})', ast.get_source_segment(self.src, st),
                    list(range(st.lineno, st.end_lineno + 1)))
        return super().simple(st)

    def loop_for(self, st, x, ytop):
        if not isinstance(st.target, ast.Name):
            return self.loop_items(st, x, ytop)
        return super().loop_for(st, x, ytop)

    def loop_items(self, st, x, ytop):
        self._loops += 1
        s_, k_ = f'_s{self._loops}', f'_k{self._loops}'
        seq = getattr(st, '_iter_text', None) or ast.unparse(st.iter)
        v = ast.get_source_segment(self.src, st.target) if not isinstance(st.target, ast.Name) else st.target.id
        init = self.box('process', f'Take the items\nof {F10.pretty(seq)}', x, ytop, [st.lineno], do=f'{s_} = {seq}\n{k_} = 0')
        D = self.new('decision', 'An item\nleft?', x, init.bottom - GAP, [st.lineno], test=f'{k_} < len({s_})')
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        label = f'{v} = the\nnext item' if len(v) <= 12 else f'{v}\n= the next item'
        nxt = self.box('process', label, x, D.at[1] - hD / 2 - GAP, [st.lineno],
                       do=f'{v} = {s_}[{k_}]\n{k_} = {k_} + 1')
        body = self.seq(st.body, x, nxt.bottom - GAP)
        assert not body.conts
        f = F10.Frag(init.entry, [], ytop, body.bottom, min(body.xmin, x - wD / 2, init.xmin, nxt.xmin),
                     max(body.xmax, x + wD / 2, init.xmax, nxt.xmax), init.nums + [D.num] + nxt.nums + body.nums,
                     list(body.edges), list(body.breaks), [])
        self.connect(init.ends, D.num, f.edges)
        self.connect([F10.End(D.num, 'Yes', 'bottom')], nxt.entry, f.edges)
        self.connect(nxt.ends, body.entry, f.edges)
        self.back(body.ends, D.num, x, f, f.xmin - 0.25)
        return self.finish_loop(f, D.num, x, f.xmin, [F10.End(D.num, 'No', 'right')])


def run_py(program, typed):
    return F12.run_py(program, typed)


@dataclass
class Item:
    key: str
    title: str
    program: str
    examples: list                   # lists of typed inputs; the first is drawn in orange
    where: str
    section: str
    hint: str = ''
    path: list | None = None
    algo: object = None
    lines: dict = field(default_factory=dict)
    kinds: dict = field(default_factory=dict)


ITEMS = {}


def add(key, title, program, examples, where, section, hint=''):
    assert key not in ITEMS, key
    b = Builder('c14-web-' + key, program)
    al = b.build()
    ITEMS[key] = Item(key, title, program, examples, where, section, hint, examples[0], al, b.lines, b.kinds)
    return ITEMS[key]


def walk(item, typed):
    return F12.walk(item, typed)


CIRCLE = ('def circle(r):\n    area = 3.14 * r * r\n    circumference = 2 * 3.14 * r\n    return area, circumference\n\n'
          'r = float(input("Radius: "))\na, c = circle(r)\nprint("Area:", round(a, 2))\n'
          'print("Circumference:", round(c, 2))\n')
READ = 'T = ()\nfor w in input("Numbers: ").split():\n    T = T + (int(w),)\n'
MORE = {
    'second': READ + ('big = max(T)\nsecond = None\nfor n in T:\n    if n != big:\n        if second is None or n > second:\n'
                      '            second = n\nif second is None:\n    print("No second largest: all items are", big)\n'
                      'else:\n    print("Largest:", big, "Second largest:", second)\n'),
    'second-sorted': READ + 'print("Second largest:", sorted(T)[-2])\n',
    'repeated': READ + ('found = False\nfor n in T:\n    if T.count(n) > 1:\n        found = True\n        break\n'
                        'if found:\n    print("Repeated item:", n)\nelse:\n    print("No item is repeated")\n'),
    'many-largest': READ + ('big = max(T)\nk = T.count(big)\nif k > 1:\n    print("The largest,", big, "appears", k, "times")\n'
                            'else:\n    print("Only one largest:", big)\n'),
    'first-half': READ + ('pos = T.index(min(T))\nif pos < len(T) // 2:\n    print("The smallest is in the first half, at", pos)\n'
                          'else:\n    print("The smallest is not in the first half; it is at", pos)\n'),
    'descending': READ + ('ok = True\nfor i in range(len(T) - 1):\n    if T[i] < T[i + 1]:\n        ok = False\n        break\n'
                          'if ok:\n    print("In descending order")\nelse:\n    print("Not in descending order")\n'),
    'all-same': READ + ('if T.count(T[0]) == len(T):\n    print("All the items are the same")\nelse:\n'
                        '    print("The items are not all the same")\n'),
    'in-range': READ + ('lo = int(input("From: "))\nhi = int(input("To: "))\ncount = 0\nfor n in T:\n    if lo <= n <= hi:\n'
                        '        count = count + 1\nprint(count, "items from", lo, "to", hi)\n'),
    'common': ('line = input("First: ")\na = tuple(line.split())\nline = input("Second: ")\nb = tuple(line.split())\nboth = ()\nfor x in a:\n'
               '    if x in b and x not in both:\n        both = both + (x,)\nprint(both)\n'),
    'ncert-2': ('names = ()\nn = int(input("How many students? "))\nfor i in range(n):\n    name = input("Name: ")\n    names = names + (name,)\n'
                'x = input("Name to find: ")\nif x in names:\n    print(x, "is in the tuple")\nelse:\n'
                '    print(x, "is not in the tuple")\n'),
}


def items():
    if ITEMS:
        return ITEMS
    # ---------------- 14.7 (O11)
    add('report', 'A loop that unpacks each record (14.7, `report.py`)', block('report.py'), [[]], 'section 14.7', '14.7',
        '`for roll, name, mark in students:` is drawn as three boxes; the third gives each of the three names its item '
        'of the record, as a tuple assignment does.')
    add('row-means', 'The mean of each row (14.7, `row_means.py`)', block('row_means.py'), [[]], 'section 14.7', '14.7',
        'Each `row` is a whole tuple of three marks; `sum(row) / len(row)` is its mean.')
    # ---------------- 14.6 (book v8, O-C): NCERT's Program 10-3 in our words, a function that gives back a tuple
    add('circle', "NCERT's circle program: a function that gives back a tuple", CIRCLE, [['5'], ['2.5']],
        "NCERT's Program 10-3, our words", '14.6')
    # ---------------- 14.8 (O13; book v8, O-D: drawn from the printed Q23, a count and then each ID)
    q23, typed = qblock(24)   # Q24 in v50 (Q23 in v8)
    add('email', "NCERT's problem 1: user names and domains of e-mail IDs (Q24)", q23,
        [typed, ['2', 'admin', 'meera@cs.org']], "NCERT's programming problem 1, printed as Q24", '14.8')
    # ---------------- 14.9 (O14)
    for lab, key, title, more in (
            ('stats.py', 'stats', 'Maximum, minimum and mean (14.9, `stats.py`)', []),
            ('search.py', 'search', 'Linear search (14.9, `search.py`)', [['ORD-1099'], ['ORD-1021']]),
            ('frequency.py', 'frequency', 'The frequency of each item (14.9, `frequency.py`)', []),
            ('read_prices.py', 'read-prices', 'Reading values into a tuple (14.9, `read_prices.py`)', [['0'], ['1', '349']])):
        add(key, title, block(lab), [fence_input(lab)] + more, 'section 14.9', '14.9')
    add('second', 'The second largest number', MORE['second'], [['40 25 40 10'], ['12 7 15 9'], ['5 5']], 'online', '14.9')
    add('second-sorted', 'The second largest by sorting: the trap', MORE['second-sorted'], [['40 25 40 10'], ['12 7 15 9']],
        'online, the common mistake', '14.9')
    add('repeated', 'Is any item repeated?', MORE['repeated'], [['12 7 15 7 4'], ['3 8 1']], 'online', '14.9')
    add('many-largest', 'Is the largest there more than once?', MORE['many-largest'], [['9 4 9 2'], ['3 8 1']], 'online', '14.9')
    add('first-half', 'Is the smallest in the first half?', MORE['first-half'], [['8 2 9 7 6 5'], ['8 9 7 2']], 'online', '14.9')
    add('descending', 'Is the tuple in descending order?', MORE['descending'], [['9 7 7 3'], ['9 4 6 1'], ['5']], 'online', '14.9')
    add('all-same', 'Are all the items the same?', MORE['all-same'], [['23 23 23 23'], ['23 23 32']], 'online', '14.9')
    add('in-range', 'How many items lie in a range?', MORE['in-range'], [['12 7 15 9 15 4 11', '9', '12'], ['1 2', '5', '9']],
        'online', '14.9')
    add('common', 'The items common to two tuples', MORE['common'], [['S M L XL', 'M XL XXL M'], ['S', 'M']], 'online', '14.9')
    add('ncert-2', "NCERT's problem 2: is the name in the tuple?", MORE['ncert-2'],
        [['3', 'Riya', 'Aman', 'Geet', 'Aman'], ['2', 'Riya', 'Aman', 'Ravi']], "NCERT's programming problem 2, our words",
        '14.9')
    # ---------------- book v8 (plan v6-1, O-E): the short programs of the sections and the questions, under v8's numbers
    for lab, key in DEMOS:
        sec = section_of(lab)
        add(key, f'{lab} ({sec})', block(lab), [fence_input(lab)], f'section {sec}', sec)
    for n, title, more in QUESTIONS:
        prog, typed = qblock(n)
        add(f'q{n}', f'Q{n}: {title}', prog, [typed] + ([more] if more else []), f'Q{n}', 'Q')
    return ITEMS


def verify(item):
    """Every box has a line; for every example the flowchart's run prints what Python prints and stops with the same error."""
    n = 0
    for x in item.algo.nodes:
        if x.kind not in ('start', 'stop'):
            assert x.num in item.lines, (item.key, 'box without a line', x.num)
            n += 1
    for typed in item.examples:
        boxes, text, err, stop_box = walk(item, typed)
        out, perr = run_py(item.program, typed)
        assert text == out, (item.key, typed, text, out)
        assert (err or '') == perr, (item.key, typed, err, perr)
        n += 1
    return n


def draw(item, typed=None):
    """The flowchart with the path of `typed` (default: the first example) in orange."""
    a = copy.copy(item.algo)
    typed = item.path if typed is None else typed
    a.name = 'c14-web-' + item.key + '-path'
    boxes, _, _, _ = walk(item, typed)
    p, wd, ht = a.draw(IMG, path=boxes)
    Path(str(p).replace('.png', '-grey.png')).unlink(missing_ok=True)
    return a, p


if __name__ == '__main__':
    total = 0
    for it in items().values():
        total += verify(it)
        draw(it)
    print(len(ITEMS), 'flowcharts;', total, 'checks')
