"""Chapter 15: every flowchart of the online pages, made from its Python program (5 Dec 2026; online plan
ch15-online-plan-v4-1.md, O-D approved: the programs of the text on their section pages O3 (15.1), O7 (15.4, the third
dictionary, BM3), O8 (15.5, the reverse lookup, the cure for deleting in a loop, swapping keys and values, BM8), O9
(15.6), O10 (15.7), O11 (15.8), O12 (15.9, the four programs and the more programs, BM17); the questions' on O15).

The drawing and the box-by-box run are Chapter 14's (tools/ch14_flow.py, itself Chapter 13's, 12's and 10's). What is
new for dictionaries:
- a `for` over a dictionary or a view: the run takes `list(...)` of it first (a dictionary has no positions), and the
  box says "Take the keys of prices" for a dictionary, "Take the pairs of prices.items()" for items();
- `d[k] = v` and `del d[k]` are ordinary process boxes.
Programs of the book are taken from the printed chapter (the newest ch15-dictionaries-vN.md) by their label.
Run from the repository root:  python tools/ch15_flow.py"""
import ast
import copy
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F10  # noqa: E402
import ch12_flow as F12  # noqa: E402
import ch14_flow as F14  # noqa: E402
from ch15_common import IMG, chapter_md  # noqa: E402

MD = chapter_md()
GAP = F10.GAP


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


class Builder(F14.Builder):
    """Chapter 14's builder; a for loop over a dictionary or a view takes list(...) of it first."""
    dicts = set()

    def _words(self, seq):
        if seq.endswith('.items()'):
            return 'pairs'
        if seq.endswith('.values()'):
            return 'values'
        if seq in self.dicts or seq.endswith('.keys()') or seq.startswith('list('):
            return 'keys'
        return 'items'

    def _expand(self, stmts):
        """pay[name] = int(input("Salary: "))  ->  an input box `salary = int(input(...))`, then `pay[name] = salary`."""
        out = []
        for st in super()._expand(stmts):
            v = getattr(st, 'value', None)
            if isinstance(st, ast.Assign) and isinstance(st.targets[0], ast.Subscript) and isinstance(v, ast.Call):
                inner = v.args[0] if (getattr(v.func, 'id', '') in ('int', 'float') and v.args) else v
                if isinstance(inner, ast.Call) and getattr(inner.func, 'id', '') == 'input':
                    tmp = re.sub(r'\W', '', inner.args[0].value.split(':')[0].strip().lower().split()[-1]) \
                        if inner.args and isinstance(inner.args[0], ast.Constant) else 'value'
                    a = ast.Assign(targets=[ast.Name(tmp, ast.Store())], value=v)
                    a.lineno = st.lineno
                    b = ast.Pass()
                    b.lineno = st.lineno
                    b._ch12 = f'{ast.get_source_segment(self.src, st.targets[0])} = {tmp}'
                    out += [a, b]
                    continue
            out.append(st)
        return out

    def simple(self, st):
        if isinstance(st, ast.Delete):
            text = ast.get_source_segment(self.src, st)
            return ('process', F10.pretty(text), text, [st.lineno])
        return super().simple(st)

    def loop_for(self, st, x, ytop):
        it = st.iter
        if isinstance(st.target, ast.Name) and isinstance(it, ast.Call) and getattr(it.func, 'id', '') == 'range':
            return super().loop_for(st, x, ytop)
        return self.loop_any(st, x, ytop)

    def loop_any(self, st, x, ytop):
        self._loops += 1
        s_, k_ = f'_s{self._loops}', f'_k{self._loops}'
        seq = getattr(st, '_iter_text', None) or ast.get_source_segment(self.src, st.iter) or ast.unparse(st.iter)
        v = ast.get_source_segment(self.src, st.target) if not isinstance(st.target, ast.Name) else st.target.id
        w = self._words(seq)
        init = self.box('process', f'Take the {w}\nof {F10.pretty(seq)}', x, ytop, [st.lineno],
                        do=f'{s_} = list({seq})\n{k_} = 0')
        one = {'pairs': 'pair', 'values': 'value', 'keys': 'key', 'items': 'item'}[w]
        art = 'An' if one == 'item' else 'A'
        D = self.new('decision', f'{art} {one}\nleft?', x, init.bottom - GAP, [st.lineno], test=f'{k_} < len({s_})')
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        label = f'{v} = the\nnext {one}' if len(v) <= 12 else f'{v}\n= the next {one}'
        nxt = self.box('process', label, x, D.at[1] - hD / 2 - GAP, [st.lineno], do=f'{v} = {s_}[{k_}]\n{k_} = {k_} + 1')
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
    examples: list
    where: str
    section: str
    hint: str = ''
    path: list | None = None
    algo: object = None
    lines: dict = field(default_factory=dict)
    kinds: dict = field(default_factory=dict)


ITEMS = {}


def dict_names(program):
    """Names bound to a dictionary somewhere in the program (a literal, {}, dict(...), .copy())."""
    out = set()
    for n in ast.walk(ast.parse(program)):
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            v = n.value
            if (isinstance(v, ast.Dict) or (isinstance(v, ast.Call) and (getattr(v.func, 'id', '') == 'dict' or
                                                                        getattr(v.func, 'attr', '') == 'copy'))):
                out.add(n.targets[0].id)
    return out


def add(key, title, program, examples, where, section, hint=''):
    assert key not in ITEMS, key
    Builder.dicts = dict_names(program)
    b = Builder('c15-web-' + key, program)
    al = b.build()
    ITEMS[key] = Item(key, title, program, examples, where, section, hint, examples[0], al, b.lines, b.kinds)
    return ITEMS[key]


def walk(item, typed):
    return F12.walk(item, typed)


CURE = ('prices = {"T-shirt": 499, "Jeans": 1299,\n          "Cap": 299, "Socks": 149}\nfor item in list(prices):\n'
        '    if prices[item] < 300:\n        del prices[item]\nprint(prices)\n')
MORE = {
    'third': ('week1 = {"Cap": 3, "Socks": 5}\nweek2 = {"Socks": 2, "Belt": 4}\ntotal = dict(week1)\n'
              'for k, v in week2.items():\n    if k in total:\n        total[k] = total[k] + v\n    else:\n'
              '        total[k] = v\nprint(total)\n'),
    'invert': ('prices = {"T-shirt": 499, "Cap": 299, "Belt": 299}\nby_price = {}\nfor item, price in prices.items():\n'
               '    by_price[price] = item\nprint(by_price)\n'),
    'highest-two': ('marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}\nfirst = None\nsecond = None\n'
                    'for name in marks:\n    if first is None or marks[name] > marks[first]:\n        second = first\n'
                    '        first = name\n    elif second is None or marks[name] > marks[second]:\n        second = name\n'
                    'print(first, marks[first])\nprint(second, marks[second])\n'),
    'words': ('names = {"0": "Zero", "1": "One", "2": "Two", "3": "Three", "4": "Four",\n'
              '         "5": "Five", "6": "Six", "7": "Seven", "8": "Eight", "9": "Nine"}\n'
              'number = input("Number: ")\nresult = ""\nfor d in number:\n    result = result + names[d] + " "\n'
              'print(result.strip())\n'),
    'votes': ('votes = input("Votes: ").split()\ncount = {}\nfor v in votes:\n    count[v] = count.get(v, 0) + 1\n'
              'winner = votes[0]\nfor v in count:\n    if count[v] > count[winner]:\n        winner = v\n'
              'print(count)\nprint("Elected:", winner)\n'),
    'group': ('sold = [("Cap", "M"), ("Jeans", "L"), ("Cap", "S"), ("T-shirt", "M")]\nby_size = {}\n'
              'for item, size in sold:\n    if size not in by_size:\n        by_size[size] = []\n'
              '    by_size[size].append(item)\nprint(by_size)\n'),
    'phone': ('book = {"Alice": "98100 11111", "Bob": "98100 22222"}\nname = input("Name: ")\n'
              'if name in book:\n    print(name, book[name])\nelse:\n    number = input("New number: ")\n'
              '    book[name] = number\n    print("Added:", name, number)\nprint(len(book), "friends")\n'),
    'two-lists': ('items = ["T-shirt", "Jeans", "Cap"]\nprices = [499, 1299, 299]\nlist_dict = {}\n'
                  'for i in range(len(items)):\n    list_dict[items[i]] = prices[i]\nprint(list_dict)\n'),
}


def items():
    if ITEMS:
        return ITEMS
    # ---------------- 15.1 (O3)
    add('searched', 'Searching a list of pairs (15.1)', block('Searched'), [[]], 'section 15.1', '15.1',
        'The loop looks at each pair in turn until it finds the cap; the dictionary goes straight to it.')
    add('with-elif', 'A size name with `if`–`elif` (15.1)', block('With elif'), [[]], 'section 15.1', '15.1',
        'Every new size needs one more decision box; the dictionary version needs only one more pair.')
    add('with-dict', 'A size name with a dictionary (15.1)', block('With a dictionary'), [[]], 'section 15.1', '15.1',
        'No decision at all: the key leads straight to the value.')
    # ---------------- 15.4 (O7)
    add('third', 'A third dictionary from two (the common keys added)', MORE['third'], [[]], 'online (BM3)', '15.4')
    # ---------------- 15.5 (O8)
    add('reverse', 'Finding a key from a value (15.5)', block('Reverse lookup'), [[]], 'section 15.5', '15.5')
    add('cure', 'Removing the cheap items: the cure (15.5)', CURE, [[]], 'section 15.5, the cure', '15.5',
        'The loop runs over `list(prices)`, a list of the keys made before it starts, so deleting from the dictionary '
        'does not disturb it.')
    add('invert', 'Swapping keys and values', MORE['invert'], [[]], 'online (BM8)', '15.5',
        '299 is the price of the cap and of the belt: the belt comes later and replaces the cap.')
    # ---------------- 15.6 (O9)
    add('dearest', 'The dearest item (15.6)', block('The dearest item'), [[]], 'section 15.6', '15.6')
    add('highest-two', 'The two highest marks (NCERT exercise 3)', MORE['highest-two'], [[]], 'online', '15.6')
    # ---------------- 15.7 (O10)
    add('sale', 'Sale prices on a copy (15.7)', block('The sale'), [[]], 'section 15.7', '15.7')
    # ---------------- 15.8 (O11)
    add('records', 'The names of the students above 75 (15.8)', block('Records'), [[]], 'section 15.8', '15.8')
    # ---------------- 15.9 (O12)
    for lab, key, title, more in (
            ('count.py', 'count', 'Count each character (15.9, `count.py`)', []),
            ('count2.py', 'count2', 'Count each character with `get()` (15.9, `count2.py`)', []),
            ('salaries.py', 'salaries', 'Employees and their salaries (15.9, `salaries.py`)', [['2', 'Alice', '32000', 'Bob', '28000', 'Bob']]),
            ('above75.py', 'above75', 'Students with marks above 75 (15.9, `above75.py`)', []),
            ('mode.py', 'mode', 'The size sold most (15.9, `mode.py`)', [])):
        add(key, title, block(lab), [fence_input(lab)] + more, 'section 15.9', '15.9')
    add('words', 'A number in words, digit by digit', MORE['words'], [['876'], ['2025']], 'online (BM17)', '15.9')
    add('votes', 'Votes for the class representative', MORE['votes'], [['a b a c b a'], ['c b b']], 'online', '15.9')
    add('group', 'The items of each size (grouping)', MORE['group'], [[]], 'online', '15.9')
    add('phone', 'A phone book: find a friend, or add one', MORE['phone'], [['Bob'], ['Carol', '98100 33333']], 'online', '15.9')
    add('two-lists', 'A dictionary from two lists', MORE['two-lists'], [[]], 'online', '15.9')
    # ---------------- the questions (O15)
    for lab, title in (('Q5', 'Q5: add, pop() and in'), ('Q6', 'Q6: update() and a loop over items()'),
                       ('Q7', 'Q7: == and in'), ('Q10', 'Q10: a key without quotes, with the error'),
                       ('Q11', 'Q11: the students below 33'), ('Q12', 'Q12: the frequency of each word'),
                       ('Q13', 'Q13: a staff login check'), ('Q14', 'Q14: the total of two weeks')):
        more = [['carol', '1094'], ['dave', '1111']] if lab == 'Q13' else []
        add(lab.lower(), title, block(lab), [fence_input(lab)] + more, lab, 'Q')
    return ITEMS


def verify(item):
    """Every box has a line; for every example the flowchart's run prints what Python prints and stops with the same
    error."""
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
    a.name = 'c15-web-' + item.key + '-path'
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
