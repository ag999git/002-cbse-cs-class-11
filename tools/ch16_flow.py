"""Chapter 16: every flowchart of the online pages, made from its Python program (5 Dec 2026; online plan
ch16-online-plan-v8-1.md, O-D approved: the programs of the text on their section pages O7 (16.4), O8 (16.5), O12 (16.7);
the possible-outputs shapes on O10 (16.6, BM2); the questions' on O14).

The drawing and the box-by-box run are Chapter 15's (tools/ch15_flow.py, itself Chapters 14, 12 and 10's). What is new
for modules:
- `import math`, `import random as r`, `from math import sqrt` are process boxes ("Import math");
- a program that uses random is run with random.seed(SEED) first, both by the flowchart's walk (in this process) and by
  the real Python (a fresh interpreter), so the orange path is one real run and the two can be compared.
Programs of the book are taken from the printed chapter (the newest ch16-python-modules-vN.md) by their label.
Run from the repository root:  python tools/ch16_flow.py"""
import ast
import copy
import random
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F10  # noqa: E402
import ch12_flow as F12  # noqa: E402
import ch15_flow as F15  # noqa: E402
from ch16_common import IMG, SEED, chapter_md, uses_random  # noqa: E402

MD = chapter_md()


def block(label):
    """The fenced python block of the chapter whose fence ends with label=<label> (answer comments dropped)."""
    for m in re.finditer(r'```python \{([^}]*)\}\n(.*?)\n```', MD, re.S):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            lines = [re.sub(r'\s+# .*$', '', ln) for ln in m.group(2).split('\n') if not ln.startswith('# Prints')]
            return '\n'.join(lines) + '\n'
    raise KeyError(label)


def fence_input(label):
    for m in re.finditer(r'```python \{([^}]*)\}', MD):
        if re.search(r'label=' + re.escape(label) + r'$', m.group(1)):
            i = re.search(r'input=(.*?) label=', m.group(1))
            return i.group(1).split('|') if i else []
    raise KeyError(label)


class Builder(F15.Builder):
    """Chapter 15's builder + import statements as process boxes."""

    def simple(self, st):
        if isinstance(st, (ast.Import, ast.ImportFrom)):
            text = ast.get_source_segment(self.src, st)
            return ('process', F10.pretty(text), text, [st.lineno])
        return super().simple(st)

    def build(self):
        """Chapter 10's build; when a `break` at the end of an `else` must pass the loop's back line (guess.py's
        `while True`), the break's line, the one that does not go back, is drawn with a hop over it."""
        F10_Algo = F10.Algo
        found = {}

        class Algo(F10_Algo):
            def crossings(al):
                cr = F10_Algo.crossings(al)
                for a, b, _ in cr:
                    ea, eb = self.edges[a], self.edges[b]
                    if (ea.goes_to is None) != (eb.goes_to is None):
                        (ea if ea.goes_to is None else eb).hop = True
                        found[a, b] = True
                return [c for c in cr if not (self.edges[c[0]].hop or self.edges[c[1]].hop)]
        F10.Algo = Algo
        try:
            return super().build()
        finally:
            F10.Algo = F10_Algo


def run_py(program, typed):
    """A fresh Python, seeded as the walk is: (stdout, last line of stderr or '')."""
    src = re.sub(r'input\("[^"]*"\)', 'input()', program)
    if uses_random(program):
        src = f'import random as _r\n_r.seed({SEED})\n' + src
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', src], input=''.join(s + '\n' for s in typed),
                       capture_output=True, text=True, encoding='utf-8', timeout=20)
    err = r.stderr.strip().splitlines()
    return r.stdout, (err[-1] if err else '')


@dataclass
class Item:
    key: str
    title: str
    program: str
    examples: list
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
    Builder.dicts = F15.dict_names(program)
    b = Builder('c16-web-' + key, program)
    al = b.build()
    ITEMS[key] = Item(key, title, program, examples, where, section, hint, examples[0], al, b.lines, b.kinds)
    return ITEMS[key]


def reroute_right(item, head, lane_gap=0.24):
    """A `while True` whose break ends the last branch (guess.py): the branches' lines go back up a lane on the right
    into the side of the loop's first box, so the break can drop straight down to Stop with no line beside it."""
    al = item.algo
    hd = al.node(head)
    back = [e for e in al.edges if e.goes_to == head]
    xr = max(al.node(e.src).at[0] + al.node(e.src).wh[0] / 2 for e in back) + lane_gap
    first = None
    for e in sorted(back, key=lambda e: -al.node(e.src).at[1]):
        s = al.node(e.src)
        yb = s.at[1] - s.wh[1] / 2 - 0.14
        if first is None:
            e.dst, e.into, e.goes_to = head, 'right', None
            e.via = [(s.at[0], yb), (xr, yb), (xr, hd.at[1])]
            first = (xr, yb)
        else:
            e.dst, e.into = first, ''
            e.via = [(s.at[0], yb), (xr, yb)]
    for e in al.edges:
        if e.hop:
            e.hop, e.via = False, []
    cr = al.crossings()
    assert not cr, (item.key, cr)


def walk(item, typed):
    """The box-by-box run, seeded as the real program is."""
    random.seed(SEED)
    boxes, text, err, stop = F12.walk(item, typed)
    if err and err.startswith('NameError'):    # Python 3.12 adds "Did you forget to import ...?" when it prints
        _, perr = run_py(item.program, typed)
        if perr.startswith(err + '. Did you'):
            err = perr
    return boxes, text, err, stop


# ------------------------------------------------------------------ programs written for the online pages
MORE = {
    # 16.4 (O7): BM6
    'circle': ('import math\nr = float(input("Radius: "))\narea = math.pi * r * r\ncircum = 2 * math.pi * r\n'
               'print("Area:", round(area, 2))\nprint("Circumference:", round(circum, 2))\n'),
    'sphere': ('import math\nr = float(input("Radius: "))\narea = 4 * math.pi * r * r\n'
               'volume = 4 / 3 * math.pi * math.pow(r, 3)\nprint("Surface area:", round(area, 2))\n'
               'print("Volume:", round(volume, 2))\n'),
    'energy': ('import math\nm = float(input("Mass in kg: "))\nc = 3 * math.pow(10, 8)\ne = m * c * c\n'
               'print("Energy in joules:", e)\n'),
    # 16.5 (O8): BM6
    'by-five': ('import random\nfor i in range(3):\n    n = random.randrange(100, 1000, 5)\n    print(n)\n'),
    'six-stats': ('import random\nimport statistics\nnums = []\nfor i in range(6):\n'
                  '    nums.append(random.randint(1, 10))\nprint(nums)\nprint("Mean:", statistics.mean(nums))\n'
                  'print("Median:", statistics.median(nums))\nprint("Mode:", statistics.mode(nums))\n'),
    'until-six': ('import random\nthrows = 0\nn = 0\nwhile n != 6:\n    n = random.randint(1, 6)\n'
                  '    throws = throws + 1\n    print("Throw", throws, ":", n)\nprint("A 6 after", throws, "throws")\n'),
    'quiz': ('import random\nqs = ["Capital of India?", "5 x 6?", "Largest planet?"]\nans = ["Delhi", "30", "Jupiter"]\n'
             'score = 0\nwhile len(qs) > 0:\n    i = random.randrange(len(qs))\n    print(qs[i])\n'
             '    reply = input("Answer: ")\n'
             '    if reply == ans[i]:\n        score = score + 1\n    qs.pop(i)\n    ans.pop(i)\n'
             'print("Score:", score, "out of 3")\n'),
    # 16.6 (O10): BM2, every shape the papers use (rewritten)
    'shape-loop': ('import random\ncolours = ["Red", "Blue", "Green", "Black", "White"]\nx = random.randint(1, 2)\n'
                   'y = random.randint(2, 4)\nfor i in range(x, y + 1):\n    print(colours[i], end="#")\nprint()\n'),
    'shape-count': ('import random\nitems = ["Cap", "Belt", "Socks"]\npick = random.randint(0, 3)\n'
                    'for item in items:\n    for j in range(1, pick):\n        print(item, end=" ")\n    print()\n'),
    'shape-while': ('import random\ntext = "SUMMERSALE"\nk = random.randint(0, 3)\nn = 9\nwhile text[n] != "S":\n'
                    '    print(text[n] + text[k] + "#", end="")\n    k = k + 1\n    n = n - 1\nprint()\n'),
    'shape-prints': ('import random\nprint(200 + random.randint(3, 8), end=" ")\n'
                     'print(200 + random.randint(3, 8), end=" ")\nprint(200 + random.randint(3, 8))\n'),
    'shape-step': ('import random\nprint(random.randrange(10, 50, 8), end=" ")\n'
                   'print(random.randrange(10, 50, 8), end=" ")\nprint(random.randrange(10, 50, 8))\n'),
    'shape-scaled': ('import random\nprint(int(20 + random.random() * 5), end=" ")\n'
                     'print(int(20 + random.random() * 5), end=" ")\nprint(int(20 + random.random() * 5))\n'),
    # 16.7 (O12): the three values without the module (16.7's table, A19)
    'no-module': ('sales = [12, 7, 15, 9, 15, 4, 11]\nmean = sum(sales) / len(sales)\ns = sorted(sales)\n'
                  'median = s[len(s) // 2]\ncounts = {}\nfor x in sales:\n    counts[x] = counts.get(x, 0) + 1\n'
                  'mode = sales[0]\nfor x in counts:\n    if counts[x] > counts[mode]:\n        mode = x\n'
                  'print(mean, median, mode)\n'),
}

# Book v12 (21 Dec 2026): the circle and the three multiples of 5 are printed now, as Q16 and Q18 (rule 6.37), so they
# are drawn with the questions and no longer among the online pages' own programs.
for _k in ('circle', 'by-five'):
    MORE.pop(_k)
# the short programs of the sections, drawn on the page of the flowcharts of the programs (key, label)
DEMOS = [('import math', 'd-import-math'), ('from math import', 'd-from-math'), ('Not known', 'd-not-known'),
         ('A name replaced', 'd-name-replaced'), ('copy.copy', 'd-copy'), ('Degrees or radians', 'd-radians'),
         ('The same seed', 'd-same-seed'), ('One run', 'd-one-run')]
DEMOS = [(lab, k) for lab, k in DEMOS]
DEMO_SECTION = {'import math': '16.2', 'from math import': '16.2', 'Not known': '16.2', 'A name replaced': '16.2',
                'copy.copy': '16.2', 'Degrees or radians': '16.4', 'The same seed': '16.5', 'One run': '16.5'}
# the questions with a program (number, title, other inputs)
QUESTIONS = [(7, '`ceil()`, `sqrt()` and a median', []),
             (8, '`ceil()`, `sqrt()` and `pow()`, one call inside another', []),
             (9, 'the mean, median and mode of a tuple', []),
             (10, 'three sizes picked separately', []),
             (11, 'a badge printed a random number of times', []),
             (12, 'the range of two random values', []),
             (13, 'a dice throw that stops with an error', []),
             (14, 'a name that was not imported', []),
             (15, 'the hypotenuse', [['5', '12']]),
             (16, 'the area and circumference of a circle', [['10.5']]),
             (17, 'the mean, median and mode of 7 numbers', [['4', '4', '6', '6', '6', '1', '9']]),
             (18, 'three random 3-digit multiples of 5', []),
             (19, 'three different winning tokens', []),
             (20, 'a random discount', [['499']])]


def items():
    if ITEMS:
        return ITEMS
    # ---------------- 16.4 (O7)
    add('roots', 'The roots of a quadratic equation (16.4, `roots.py`)', block('roots.py'),
        [fence_input('roots.py'), ['1', '2', '5'], ['1', '-4', '4']], 'section 16.4', '16.4')
    add('bags', 'Bags for 27 items (16.4, `bags.py`)', block('bags.py'), [[]], 'section 16.4', '16.4')
    add('sphere', 'The surface area and volume of a sphere', MORE['sphere'], [['7.5'], ['3']], 'online (BM6)', '16.4')
    add('energy', 'Energy from mass: E = mc²', MORE['energy'], [['0.5'], ['2']], 'online (BM6)', '16.4')
    # ---------------- 16.5 (O8)
    add('draw', 'The lucky draw and the OTP (16.5, `draw.py`)', block('draw.py'), [[]], 'section 16.5', '16.5')
    add('guess', 'Guess the number (16.5, `guess.py`)', block('guess.py'), [fence_input('guess.py'),
        ['47'], ['10', '90', '47']], 'section 16.5', '16.5')
    reroute_right(ITEMS['guess'], 3)
    add('six-stats', 'Six random numbers with their mean, median and mode', MORE['six-stats'], [[]], 'online (BM6)', '16.5')
    add('until-six', 'Throw a dice until a 6 comes', MORE['until-six'], [[]], 'online', '16.5')
    add('quiz', 'A quiz with the questions in random order', MORE['quiz'],
        [['30', 'Delhi', 'Mars'], ['Delhi', 'Jupiter', '30']], 'online (BM6, NCERT)', '16.5')
    # ---------------- 16.6 (O10)
    add('sizes', 'A range of sizes (16.6, `sizes.py`)', block('sizes.py'), [[]], 'section 16.6', '16.6')
    for k, t in (('shape-loop', 'A loop over a range of positions'), ('shape-count', 'A random count of turns'),
                 ('shape-while', 'A while loop over a string'), ('shape-prints', 'Three print() lines with randint()'),
                 ('shape-step', 'Three print() lines with randrange() and a step'),
                 ('shape-scaled', 'Three print() lines with int() of a scaled random()')):
        add(k, t, MORE[k], [[]], 'online (BM2)', '16.6')
    # ---------------- 16.7 (O12)
    add('week', 'The mean, median and mode of the week (16.7, `week.py`)', block('week.py'), [[]], 'section 16.7', '16.7')
    add('no-module', 'The same three without the module (16.7\'s table)', MORE['no-module'], [[]], 'section 16.7', '16.7')
    # ---------------- the short programs of the sections (book v12; plan ch16-online-plan-v11-1.md, O-E)
    for lab, k in DEMOS:
        sec = DEMO_SECTION[lab]
        add(k, f'{lab} ({sec})', block(lab), [fence_input(lab)], f'section {sec}', sec)
    # ---------------- the questions, under book v12's numbers (O-E)
    for n, title, more in QUESTIONS:
        lab = f'Q{n}'
        add(lab.lower(), f'{lab}: {title}', block(lab), [fence_input(lab)] + more, lab, 'Q')
    return ITEMS


def verify(item):
    """Every box has a line; for every example the flowchart's run prints what Python prints (seeded the same) and stops
    with the same error."""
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
    a = copy.copy(item.algo)
    typed = item.path if typed is None else typed
    a.name = 'c16-web-' + item.key + '-path'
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
