"""Chapter 13: every flowchart of the online pages, made from its Python program (4 Dec 2026; online plan
ch13-online-plan-v4-1.md, O-D approved: the programs of the text on their section pages O4, O9, O12, O13, O14; the more
programs (BM14), the median (BM6), NCERT's programming problems on O14; the menu program and the prefixes on O16; the
challenge on O18; the questions' on O15).

The drawing and the box-by-box run are Chapter 12's (tools/ch12_flow.py, itself Chapter 10's Builder with Chapter 11's
walk). What is new for lists:
- a method call on a line of its own (`cart.append(item)`, `nums.sort()`) is a process box;
- `nums.append(int(input("Number: ")))` is drawn as TWO boxes tied to that line: "Input number", then
  "nums.append(number)" (the name `number` is the flowchart's, and the box table says so);
- `for w in input("First: ").split():` is drawn as an input box "Input line", then the loop over `line.split()`;
- every `for` over a list has its own hidden helper names, so that nested loops (a table of rows) run right. The helper
  keeps the list itself, not a copy, so a loop that removes items from the list it walks skips one, as Python does.
Programs of the book are taken from the printed chapter (the newest ch13-lists-vN.md) by their label.
Run from the repository root:  python tools/ch13_flow.py"""
import ast
import copy
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F10  # noqa: E402
import ch12_flow as F12  # noqa: E402
from ch13_common import IMG, chapter_md  # noqa: E402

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


def _is_input(node):
    return isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'input'


class Builder(F12.Builder):
    """Chapter 12's builder + method-call lines, input inside append() and inside a for header, nested item loops."""

    def __init__(self, name, src):
        super().__init__(name, src)
        self._loops = 0

    def _expand(self, stmts):
        out = []
        for st in super()._expand(stmts):
            v = getattr(st, 'value', None)
            # nums.append(int(input("Number: ")))  ->  number = int(input(...)) ; nums.append(number)
            if (isinstance(st, ast.Expr) and isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute)
                    and len(v.args) == 1 and isinstance(v.args[0], ast.Call)):
                a0 = v.args[0]
                inner = a0.args[0] if (getattr(a0.func, 'id', '') in ('int', 'float') and a0.args) else a0
                if _is_input(inner):
                    a = ast.Assign(targets=[ast.Name('number', ast.Store())], value=a0)
                    a.lineno = st.lineno
                    b = ast.Pass()
                    b.lineno = st.lineno
                    b._ch12 = f'{ast.unparse(v.func)}(number)'
                    out += [a, b]
                    continue
            # for w in input("First: ").split():  ->  line = input(...) ; for w in line.split():
            if isinstance(st, ast.For) and not isinstance(st.iter, ast.Name):
                found = [n for n in ast.walk(st.iter) if _is_input(n)]
                if found:
                    a = ast.Assign(targets=[ast.Name('line', ast.Store())], value=found[0])
                    a.lineno = st.lineno
                    new = copy.copy(st)
                    seg = ast.get_source_segment(self.src, st.iter).replace(ast.get_source_segment(self.src, found[0]), 'line')
                    new.iter = ast.parse(seg, mode='eval').body
                    new._iter_text = seg
                    out += [a, new]
                    continue
            out.append(st)
        return out

    def simple(self, st):
        if isinstance(st, ast.Expr) and isinstance(st.value, ast.Call) and isinstance(st.value.func, ast.Attribute):
            text = ast.get_source_segment(self.src, st)
            return ('process', F10.pretty(text), text, [st.lineno])
        return super().simple(st)

    def loop_items(self, st, x, ytop):
        """As Chapter 10's, with helper names of its own for each loop (_s1/_k1, _s2/_k2 …)."""
        self._loops += 1
        s_, k_ = f'_s{self._loops}', f'_k{self._loops}'
        seq, v = getattr(st, '_iter_text', None) or ast.unparse(st.iter), st.target.id
        init = self.box('process', f'Take the items\nof {F10.pretty(seq)}', x, ytop, [st.lineno], do=f'{s_} = {seq}\n{k_} = 0')
        D = self.new('decision', 'An item\nleft?', x, init.bottom - GAP, [st.lineno], test=f'{k_} < len({s_})')
        self.extra.setdefault(D.num, {})['head'] = st.lineno
        wD, hD = D.wh
        nxt = self.box('process', f'{v} = the\nnext item', x, D.at[1] - hD / 2 - GAP, [st.lineno],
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
    b = Builder('c13-web-' + key, program)
    al = b.build()
    ITEMS[key] = Item(key, title, program, examples, where, section, hint, examples[0], al, b.lines, b.kinds)
    return ITEMS[key]


def walk(item, typed):
    return F12.walk(item, typed)


READ = 'line = input("Numbers: ")\nnums = []\nfor w in line.split():\n    nums.append(int(w))\n'
MORE = {
    'second': READ + ('big = max(nums[0], nums[1])\nsecond = min(nums[0], nums[1])\nfor n in nums[2:]:\n    if n > big:\n'
                      '        second = big\n        big = n\n    elif n > second:\n        second = n\n'
                      'print("Largest:", big, "Second largest:", second)\n'),
    'second-wrong': READ + ('big = nums[0]\nsecond = nums[0]\nfor n in nums[1:]:\n    if n > big:\n        second = big\n'
                            '        big = n\n    elif n > second:\n        second = n\nprint("Second largest:", second)\n'),
    'repeated': ('items = input("Items: ").split()\nseen = []\nfor s in items:\n    if s not in seen:\n        seen.append(s)\n'
                 'print(seen)\n'),
    'remove-all': ('items = input("Items: ").split()\nx = input("Remove: ")\nkept = []\nfor s in items:\n    if s != x:\n'
                   '        kept.append(s)\nprint(kept)\n'),
    'swap': ('items = input("Items: ").split()\nfor i in range(0, len(items) - 1, 2):\n'
             '    items[i], items[i + 1] = items[i + 1], items[i]\nprint(items)\n'),
    'even': ('items = input("Items: ").split()\neven = []\nfor i in range(len(items)):\n    if i % 2 == 0:\n'
             '        even.append(items[i])\nprint(even)\n'),
    'zeros': READ + ('others = []\nzeros = 0\nfor n in nums:\n    if n == 0:\n        zeros = zeros + 1\n    else:\n'
                     '        others.append(n)\nresult = others + [0] * zeros\nprint(result)\n'),
    'divisible': READ + ('m = int(input("M: "))\nk = int(input("N: "))\nboth = []\nfor x in nums:\n'
                         '    if x % m == 0 and x % k == 0:\n        both.append(x)\nprint(both)\n'),
    'smallest-pos': READ + ('small = nums[0]\npos = 0\nfor i in range(1, len(nums)):\n    if nums[i] < small:\n'
                            '        small = nums[i]\n        pos = i\nprint("Smallest:", small, "at position", pos)\n'),
    'by-sorting': READ + 'nums.sort()\nprint("Smallest:", nums[0], "Largest:", nums[-1])\n',
    'median': READ + ('nums.sort()\nk = len(nums)\nif k % 2 == 1:\n    median = nums[k // 2]\nelse:\n'
                      '    median = (nums[k // 2 - 1] + nums[k // 2]) / 2\nprint("Median:", median)\n'),
    'ncert-1': ('items = input("Items: ").split()\nx = input("Count: ")\nn = 0\nfor s in items:\n    if s == x:\n'
                '        n = n + 1\nprint(x, "occurs", n, "times")\n'),
    'ncert-3': READ + 'big = nums[0]\nfor n in nums:\n    if n > big:\n        big = n\nprint("Largest:", big)\n',
    'ncert-7': ('items = input("Items: ").split()\nx = input("New item: ")\npos = int(input("Position: "))\n'
                'items.insert(pos, x)\nprint(items)\n'),
    'ncert-8a': ('items = input("Items: ").split()\npos = int(input("Position to delete: "))\nif 0 <= pos < len(items):\n'
                 '    gone = items.pop(pos)\n    print("Deleted", gone, "->", items)\nelse:\n    print("No item at position", pos)\n'),
    'ncert-8b': ('items = input("Items: ").split()\nx = input("Value to delete: ")\nif x in items:\n    items.remove(x)\n'
                 '    print(items)\nelse:\n    print(x, "is not in the list")\n'),
    'ncert-9': ('items = input("Items: ").split()\ni = 0\nj = len(items) - 1\nwhile i < j:\n'
                '    items[i], items[j] = items[j], items[i]\n    i = i + 1\n    j = j - 1\nprint(items)\n'),
    'prefixes': ('items = input("Items: ").split()\nfor i in range(1, len(items) + 1):\n    print(items[:i])\n'),
    'suffixes': ('items = input("Items: ").split()\nfor i in range(len(items)):\n    print(items[i:])\n'),
    'menu': ('cart = ["T-shirt", "Jeans"]\nch = ""\nwhile ch != "6":\n'
             '    print("1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End")\n'
             '    ch = input("Choice: ")\n    if ch == "1":\n        x = input("Item: ")\n        cart.append(x)\n'
             '    elif ch == "2":\n        pos = int(input("Position: "))\n        x = input("Item: ")\n'
             '        cart.insert(pos, x)\n    elif ch == "3":\n'
             '        x = input("Item: ")\n        if x in cart:\n            cart.remove(x)\n        else:\n'
             '            print(x, "is not in the cart")\n    elif ch == "4":\n        cart.sort()\n    elif ch == "5":\n'
             '        print(cart)\n    elif ch != "6":\n        print("Choose 1 to 6")\n'),
    'cubes': READ + ('found = []\nfor x in nums:\n    total = 0\n    d = x\n    while d > 0:\n'
                     '        total = total + (d % 10) ** 3\n        d = d // 10\n    if total == x:\n        found.append(x)\n'
                     'print(found)\n'),
    'rise': READ + ('best = 1\nrun = 1\nfor i in range(1, len(nums)):\n    if nums[i] > nums[i - 1]:\n        run = run + 1\n'
                    '        if run > best:\n            best = run\n    else:\n        run = 1\nprint("Longest rise:", best, "days")\n'),
}


def items():
    if ITEMS:
        return ITEMS
    # ---------------- 13.2 (O4)
    add('position3', 'A position that does not exist (13.2)', block('Position 3'), [[]], 'section 13.2', '13.2',
        'The output box cannot be carried out: `cart` has no position 3.')
    add('check-position', 'Check a position before using it (13.2, `check_position.py`)', block('check_position.py'),
        [fence_input('check_position.py'), ['1'], ['-1'], ['-4']], 'section 13.2', '13.2',
        'The decision `0 <= pos < len(cart)` lets only 0, 1 and 2 through; −1 is a real position of Python, but this '
        'program asks for positions counted from the start.')
    # ---------------- 13.6 (O9)
    add('by-item', 'By item (13.6)', block('By item'), [[]], 'section 13.6', '13.6',
        '`for item in cart` is drawn as three boxes: take the items, an item left?, item = the next item.')
    add('by-position', 'By position, to change items (13.6)', block('By position, to change items'), [[]], 'section 13.6',
        '13.6', '`range(len(prices))` is drawn in its `while` form: `i` from 0 while `i < len(prices)`.')
    add('with-while', 'With `while` (13.6)', block('With while'), [[]], 'section 13.6', '13.6',
        'The start, the test and the update of `i` are written by hand.')
    add('read-count', 'Reading a count, then the items (13.6, `read_count.py`)', block('read_count.py'),
        [fence_input('read_count.py'), ['0'], ['1', 'Belt']], 'section 13.6', '13.6',
        'Start empty, loop, append: the loop runs exactly `n` times, so a count of 0 gives the empty list.')
    add('read-until-empty', 'Reading until an empty line (13.6, `read_until_empty.py`)', block('read_until_empty.py'),
        [fence_input('read_until_empty.py'), ['']], 'section 13.6', '13.6',
        'The arrow back (`while True`) has no test: the only way out is the `break` when an empty line is typed.')
    add('removing', 'Removing items while looping over the same list (13.6)', block('Removing while looping'), [[]],
        'section 13.6, the trap', '13.6',
        'The helper position goes on to the next place after each removal, but the items have moved one place left: the '
        'second 0 is never looked at.')
    # ---------------- 13.8 (O12)
    add('row-totals', 'The total of each row (13.8)', block('Total of each row'), [[]], 'section 13.8', '13.8',
        'Two loops, one inside the other: the outer takes a row, the inner the marks of that row. `total = 0` is inside '
        'the outer loop, so each row starts again from 0.')
    add('print-table', 'Print the table (13.8)', block('Print the table'), [[]], 'section 13.8', '13.8',
        'The inner loop prints the marks of one row on one line (`end=" "`); the empty `print()` after it ends the line.')
    # ---------------- 13.9 (O13)
    add('sales-line', 'Reading a list in one line (13.9, `sales_line.py`)', block('sales_line.py'),
        [fence_input('sales_line.py'), ['499']], 'section 13.9', '13.9',
        '`line.split()` gives the words of the line as strings; `int(word)` turns each into a number before it is added.')
    add('longest', 'The longest word (13.9, `longest.py`)', block('longest.py'),
        [fence_input('longest.py'), ['Cap']], 'section 13.9', '13.9',
        '"The largest so far" on word lengths: `best` starts at the first word; `>` keeps the first of two equally long words.')
    # ---------------- 13.10 (O14)
    for lab, key, title, more in (
            ('stats.py', 'stats', 'Maximum, minimum and mean (13.10, `stats.py`)', []),
            ('search.py', 'search', 'Linear search (13.10, `search.py`)', [['15'], ['8']]),
            ('frequency.py', 'frequency', 'The frequency of each item (13.10, `frequency.py`)', []),
            ('common.py', 'common', 'The items common to two lists (13.10, `common.py`)', []),
            ('two_lists.py', 'two-lists', 'Positive and negative numbers into two lists (13.10, `two_lists.py`)', [])):
        add(key, title, block(lab), [fence_input(lab)] + more, 'section 13.10', '13.10')
    # ---------------- more programs (BM14), the median (BM6), NCERT's problems (O14)
    add('second', 'The second largest number', MORE['second'], [['12 7 15 9 15 4'], ['9 3 5'], ['3 9']], 'online', '13.10')
    add('second-wrong', 'The second largest, the trap', MORE['second-wrong'], [['9 3 5'], ['3 9 5']],
        'online, the common mistake', '13.10')
    add('repeated', 'Remove the repeated items of a list', MORE['repeated'], [['M L M S M L'], ['S']],
        'online, NCERT problem 6', '13.10')
    add('remove-all', 'Remove every copy of a value', MORE['remove-all'], [['M L M S M', 'M'], ['M L', 'XL']], 'online', '13.10')
    add('swap', 'Swap neighbours', MORE['swap'], [['A B C D E F'], ['A B C']], 'online', '13.10')
    add('even', 'The items at even positions', MORE['even'], [['A B C D E'], ['A']], 'online', '13.10')
    add('zeros', 'Move the zeros to the end', MORE['zeros'], [['3 0 5 0 2'], ['0 0'], ['4 5']], 'online', '13.10')
    add('divisible', 'The numbers divisible by both M and N', MORE['divisible'], [['6 8 11 6 12 7 16', '6', '2'],
        ['5 7', '2', '3']], 'online', '13.10')
    add('smallest-pos', 'The smallest number and its position', MORE['smallest-pos'], [['12 7 15 4 9 4'], ['3']], 'online',
        '13.10')
    add('by-sorting', 'The smallest and largest by sorting', MORE['by-sorting'], [['12 7 15 9'], ['5']], 'online', '13.10')
    add('median', 'The median of a list', MORE['median'], [['12 7 15 9 15 4 11'], ['12 7 15 9'], ['5']],
        'online, NCERT problem 5', '13.10')
    add('ncert-1', 'NCERT problem 1: how many times an item occurs', MORE['ncert-1'], [['M L M S M', 'M'], ['M L', 'XL']],
        'NCERT problem 1, our words', '13.10')
    add('ncert-3', 'NCERT problem 3: the largest item, without `max()`', MORE['ncert-3'], [['12 7 15 9'], ['-4 -9']],
        'NCERT problem 3, our words, without a function', '13.10')
    add('ncert-7', 'NCERT problem 7: insert an item at a position', MORE['ncert-7'], [['T-shirt Jeans Cap', 'Belt', '1'],
        ['T-shirt Jeans', 'Belt', '9']], 'NCERT problem 7, our words, without a function', '13.10')
    add('ncert-8a', 'NCERT problem 8(a): delete the item at a position', MORE['ncert-8a'], [['T-shirt Jeans Cap', '1'],
        ['T-shirt Jeans Cap', '3']], 'NCERT problem 8(a), our words, without a function', '13.10')
    add('ncert-8b', 'NCERT problem 8(b): delete an item by its value', MORE['ncert-8b'], [['T-shirt Jeans Cap', 'Jeans'],
        ['T-shirt Jeans Cap', 'Belt']], 'NCERT problem 8(b), our words, without a function', '13.10')
    add('ncert-9', 'NCERT problem 9: reverse a list in place', MORE['ncert-9'], [['A B C D E'], ['A B C D'], ['A']],
        'NCERT problem 9, our words, without a function', '13.10')
    # ---------------- O16 and O18
    add('prefixes', 'Every prefix of a list', MORE['prefixes'], [['A B C']], 'online, Sometimes asked', 'S')
    add('suffixes', 'Every suffix of a list', MORE['suffixes'], [['A B C']], 'online, Sometimes asked', 'S')
    add('menu', 'The menu program: every list operation', MORE['menu'],
        [['1', 'Cap', '2', '0', 'Belt', '3', 'Jeans', '4', '5', '6'], ['3', 'Socks', '9', '5', '6']],
        'online, Sometimes asked (NCERT Program 9-3, our words)', 'S')
    add('cubes', 'Numbers equal to the sum of the cubes of their digits', MORE['cubes'],
        [['67 153 311 96 370 4050 371 955 407'], ['10 20']], 'online, Challenge', 'C')
    add('rise', 'The longest run of rising sales', MORE['rise'], [['12 7 9 15 4 11 13 14'], ['9 8 7']],
        'online, Challenge', 'C')
    # ---------------- the questions (O15)
    for lab, title, more in (('Q5', 'Q5: three slices of one list', []),
                             ('Q6', 'Q6: append, insert, pop, remove, extend', []),
                             ('Q7', 'Q7: a second name and a copy', []),
                             ('Q8', 'Q8: from the last item to the first, with the error', []),
                             ('Q9', 'Q9: the numbers in both lists', [['1 2 3', '4 5']]),
                             ('Q10', 'Q10: every position of a product code', [['TSH JNS', 'CAP']]),
                             ('Q11', 'Q11: the mean, and how many are greater', [['3', '10', '20', '30']])):
        add(lab.lower(), title, block(lab), [fence_input(lab)] + more, lab, 'Q')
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
    a.name = 'c13-web-' + item.key + '-path'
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
