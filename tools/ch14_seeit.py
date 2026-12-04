"""Chapter 14: the three "See it" pages (4 Dec 2026; online plan ch14-online-plan-v4-1.md, O7, O10, O12; O-B approved):
  see-it-changed-or-new.md     eight short programs on a tuple and on a list, stepped line by line: every name, the value
                               it is tied to (tuples and lists are called value A, value B ... in the order they were
                               first seen; no id numbers), their items, and what == and is say about two of the names;
                               a line Python refuses ends the program, as on the screen
  see-it-pack-and-unpack.md    six left sides (one to five names) x eight right sides: what each name gets, or the error,
                               and why
  see-it-row-and-column.md     two nested tuples drawn as grids: choose a row and a column (or the whole row) and see
                               t[r], t[r][c], or the IndexError
Every result is made here by a fresh Python 3.12 (one run per page) and stored in the page; nothing runs as Python in the
browser. Then node runs tools/ch14_page_test.js, which presses every choice and every step and compares what the page
shows with the stored results made by Python.
Run from the repository root:  py -3.12 tools/ch14_seeit.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch14_common import ROOT, checks, head, ok, run, write  # noqa: E402


def script_block(prefix, data, call, controls, cls='ch12-lab ch13-names'):
    return (f'<div class="{cls}" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':')) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch14Tuples.{call}(JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n</script>\n\n')


# ------------------------------------------------------------------ Changed or new?
PROGRAMS = [
    ('A new tuple with +', 'marks = (65, 70, 80)\nold = marks\nmarks = marks + (90,)', ('marks', 'old'),
     '`+` makes a **new** tuple (value B) and `=` moves `marks` to it; `old` keeps the first tuple, value A, untouched.'),
    ('+= on a tuple', 't = (1, 2)\nu = t\nt += (3,)', ('t', 'u'),
     'For a tuple, `t += (3,)` is `t = t + (3,)`: a new tuple, and only `t` moves to it.'),
    ('+= on a list', 'c = [1, 2]\nd = c\nc += [3]', ('c', 'd'),
     'For a list, `+=` adds to the **same** list: there is still one list, and both names show the 3.'),
    ('append(): a list has it, a tuple has not', 'c = [1, 2]\nc.append(3)\nt = (1, 2)\nt.append(3)', ('c', 't'),
     '`append()` changes the list in place. A tuple has no `append()`: Python stops at line 4.'),
    ('A slice is a new tuple', 'sizes = ("S", "M", "L", "XL")\nsmall = sizes[:2]\nbig = sizes[2:]', ('sizes', 'small'),
     'Each slice is a new tuple with some of the items; `sizes` is unchanged.'),
    ('"Changing" through a list', 'marks = (65, 70, 80)\nold = marks\ntemp = list(marks)\ntemp[-1] = 90\nmarks = tuple(temp)',
     ('marks', 'old'),
     '`list()` makes a list (value B) that can change; `tuple()` makes a new tuple (value C) from it. Value A, the first '
     'tuple, was never changed.'),
    ('A list inside a tuple', 'item = ("T-shirt", ["S", "M"])\nold = item\nitem[1].append("L")\nitem[1] = ["M"]',
     ('item', 'old'),
     'Line 3 changes the list (value B) **inside** the tuple: the tuple still holds the same list, so both names show '
     'the `"L"`. Line 4 tries to put a different list into the tuple: refused.'),
    ('del of a name', 'week = (12, 7, 15)\nkept = week\ndel week', ('week', 'kept'),
     '`del week` removes the name, not the tuple: the tuple still has the name `kept`.'),
]


def changed_results():
    """After each line: the names tied to a tuple or a list (in order of first use), each such value (labelled A, B ...
    in the order first seen; an item that is a labelled value is shown by its label) and == / is of the pair; a line that
    fails ends the program with Python's message. Made by one fresh Python."""
    prog = r'''
import json
out = []
for title, src, pair in PROGS:
    g = {}
    labels = {}
    order = []
    steps = []
    for line in src.split("\n"):
        err = ""
        try:
            exec(line, g)
        except Exception as e:
            err = type(e).__name__ + ": " + str(e)
        names = [n for n in g if not n.startswith("__")]
        for n in names:
            if n not in order:
                order.append(n)
        def label(obj):
            if id(obj) not in labels:
                labels[id(obj)] = "ABCDEFGH"[len(labels)]
            return labels[id(obj)]
        tied = []
        vals = {}
        for n in order:
            if n in g and isinstance(g[n], (list, tuple)):
                tied.append([n, label(g[n])])
                vals[label(g[n])] = g[n]
        for k in list(vals):
            for x in vals[k]:
                if isinstance(x, (list, tuple)):
                    vals[label(x)] = x
        shown = []
        for k, v in sorted(vals.items()):
            parts = [("value " + label(x)) if isinstance(x, (list, tuple)) else repr(x) for x in v]
            if isinstance(v, tuple):
                text = "(" + ", ".join(parts) + ("," if len(parts) == 1 else "") + ")"
            else:
                text = "[" + ", ".join(parts) + "]"
            shown.append([k, type(v).__name__, text])
        a, b = pair
        cmp = [repr(g[a] == g[b]), repr(g[a] is g[b])] if a in g and b in g else None
        steps.append({"line": line, "tied": tied, "values": shown, "cmp": cmp, "error": err})
        if err:
            break
    out.append(steps)
print(json.dumps(out))
'''
    progs = [(ti, src, pair) for ti, src, pair, _ in PROGRAMS]
    return json.loads(run('PROGS = ' + repr(progs) + '\n' + prog))


def changed_page():
    res = changed_results()
    last = lambda k: res[k][-1]  # noqa: E731
    ok(last(0)['tied'] == [['marks', 'B'], ['old', 'A']] and last(0)['cmp'] == ['False', 'False'])
    ok(last(0)['values'] == [['A', 'tuple', '(65, 70, 80)'], ['B', 'tuple', '(65, 70, 80, 90)']])
    ok(last(1)['tied'] == [['t', 'B'], ['u', 'A']])
    ok(last(2)['tied'] == [['c', 'A'], ['d', 'A']] and last(2)['cmp'] == ['True', 'True'])
    ok(last(3)['error'] == "AttributeError: 'tuple' object has no attribute 'append'" and len(res[3]) == 4)
    ok(last(5)['values'][0] == ['A', 'tuple', '(65, 70, 80)'] and last(5)['values'][2] == ['C', 'tuple', '(65, 70, 90)'])
    ok(res[6][2]['values'] == [['A', 'tuple', "('T-shirt', value B)"], ['B', 'list', "['S', 'M', 'L']"]])
    ok(last(6)['error'] == "TypeError: 'tuple' object does not support item assignment")
    ok(last(7)['cmp'] is None and last(7)['tied'] == [['kept', 'A']])
    steps = 0
    data = []
    for (title, src, pair, note), st in zip(PROGRAMS, res):
        steps += len(st)
        data.append({'title': title, 'lines': src.split('\n'), 'pair': list(pair), 'note': note, 'steps': st})
    t = head('See it: changed or new?', 'See it, section 14.4',
             f'Step through {len(PROGRAMS)} short programs on tuples and lists, line by line, and see which value each '
             f'name is tied to, the items of every value, and what `==` and `is` say ({steps} steps, every one made by '
             'Python when this page was made)')
    t += ('**How to read it.** Each tuple or list the program makes is given a letter, **value A**, **value B** …, in the '
          'order it was made, with its type. After each line you see every name with the value it is tied to, and the '
          'items of each value. A **new** letter means a new tuple or list was made; the **same** letter with different '
          'items means that value was changed in place, which only a list can be. Under them, `==` asks "the same '
          'items?" and `is` asks "the same value?" for the two names the program is about. A line Python refuses ends '
          'the program, as it does on the screen.\n\n'
          '*Python itself gave every state; the page only shows them. The letters stand in for the identity numbers that '
          '`id()` would print, which differ from one run to the next.*\n\n')
    t += script_block('c14', data, 'changedPage',
                      '<p><label>Program: <select id="c14-prog"></select></label> '
                      '<button type="button" id="c14-prev">◀ Back</button> '
                      '<button type="button" id="c14-next">Next line ▶</button></p>')
    t += ('**After stepping.** Every refused change, a third way to "change" a tuple and NCERT\'s exercise 7 are on the '
          '[14.4 page](more-14-4-a-tuple-cannot-change.md).\n')
    write('see-it-changed-or-new.md', t)
    return steps


# ------------------------------------------------------------------ Pack and unpack
LEFTS = ['a', 'a,', 'a, b', 'a, b, c', 'a, b, c, d', 'a, b, c, d, e']
RIGHTS = ['("ORD-1027", "T-shirt", "M")', '(499, 1299)', '"XL"', '"Cap"', '[10, 20, 30, 40]', 'divmod(29, 6)', '5',
          '("S",)']


def pack_results():
    prog = r'''
import json
out = {}
for R in RIGHTS:
    v = eval(R)
    try:
        k = len(v)
    except TypeError:
        k = None
    row = {"value": repr(v), "type": type(v).__name__, "count": k, "lefts": {}}
    for L in LEFTS:
        names = [n.strip() for n in L.split(",") if n.strip()]
        g = {}
        try:
            exec(L + " = " + R, g)
            row["lefts"][L] = {"kind": "ok", "names": [[n, repr(g[n])] for n in names]}
        except Exception as e:
            row["lefts"][L] = {"kind": "error", "text": type(e).__name__ + ": " + str(e), "names": []}
    out[R] = row
print(json.dumps(out))
'''
    return json.loads(run('LEFTS = ' + repr(LEFTS) + '\nRIGHTS = ' + repr(RIGHTS) + '\n' + prog))


def pack_why(left, row, r):
    n = len([x for x in left.split(',') if x.strip()])
    k = row['count']
    what = {'tuple': 'tuple', 'str': 'string', 'list': 'list', 'int': 'number'}[row['type']]
    items = 'characters' if row['type'] == 'str' else 'items'
    if ',' not in left:
        return f'One name and no comma: nothing is unpacked. `a` is tied to the **whole** value, the {what}.'
    if r['kind'] == 'error':
        if 'non-iterable' in r['text']:
            return 'A number is not a sequence: it has no items to give out to the names.'
        if 'too many' in r['text']:
            return (f'The {what} has {k} {items} and the left side {n} name{"s" if n > 1 else ""}: more {items} than '
                    'names.')
        if 'not enough' in r['text']:
            return (f'The {what} has {k} {items if k != 1 else items[:-1]} and the left side {n} names: fewer {items} '
                    'than names.')
        return ''
    if n == 1:
        return f'`a,` with its comma is a left side of **one** name: the {what} must have exactly one item, and it has.'
    return f'{n} names and {k} {items}: each name gets one, in order.'


def pack_page():
    res = pack_results()
    out = {}
    n = 0
    for R in RIGHTS:
        row = res[R]
        o = {'value': row['value'], 'type': row['type'], 'lefts': {}}
        for L in LEFTS:
            r = row['lefts'][L]
            why = pack_why(L, row, r)
            ok(why != '', (L, R))
            o['lefts'][L] = dict(r, why=why)
            n += 1
        out[R] = o
    ok(out['(499, 1299)']['lefts']['a, b']['names'] == [['a', '499'], ['b', '1299']])
    ok(out['"Cap"']['lefts']['a, b']['text'] == 'ValueError: too many values to unpack (expected 2)')
    ok(out['divmod(29, 6)']['lefts']['a, b, c']['text'] == 'ValueError: not enough values to unpack (expected 3, got 2)')
    ok(out['5']['lefts']['a, b']['text'] == "TypeError: cannot unpack non-iterable int object")
    ok(out['5']['lefts']['a']['names'] == [['a', '5']] and out['("S",)']['lefts']['a,']['names'] == [['a', "'S'"]])
    ok(out['[10, 20, 30, 40]']['lefts']['a, b, c, d']['names'][3] == ['d', '40'])
    data = {'lefts': LEFTS, 'rights': RIGHTS, 'results': out}
    t = head('See it: pack and unpack', 'See it, section 14.6',
             f'Choose a left side and a right side of `=`, and see what each name gets, or Python\'s error, and why. '
             f'{len(LEFTS)} left sides × {len(RIGHTS)} right sides = {n} results, every one made by Python when this page '
             'was made')
    t += ('**How it works.** The left side has one to five names. The right side is a tuple, a string, a list, a call of '
          '`divmod()` or a single number. Python gives the items of the right side to the names in order, so the counts '
          'must match; with **one** name and no comma, nothing is unpacked at all.\n\n'
          '**Look out for (section 14.6):** `a, b = "Cap"` (three characters, two names); `a, b, c = divmod(29, 6)`; '
          '`a, b = 5`; `a = ("ORD-1027", "T-shirt", "M")` against `a, = ("S",)`.\n\n'
          '*Nothing runs in your browser.*\n\n')
    t += script_block('p14', data, 'packPage',
                      '<p><label>Left side: <select id="p14-left"></select></label> <code>=</code> '
                      '<label>Right side: <select id="p14-right"></select></label></p>', cls='ch12-lab')
    t += ('**After the lab.** The right side worked out first, the swap traced line by line and `divmod()` on more '
          'numbers are on the [14.6 page](more-14-6-tuple-assignment.md).\n')
    write('see-it-pack-and-unpack.md', t)
    return n


# ------------------------------------------------------------------ Choose a row and a column
TABLES = [('students', '((101, "Aman", 85), (102, "Geet", 90), (103, "Ravi", 78), (104, "Meera", 92))'),
          ('sizes', '(("S", "M"), ("S", "M", "L", "XL"), ("M",))')]
ROWS = [0, 1, 2, 3, 4, -1, -3, -5]
COLS = [None, 0, 1, 2, 3, -1, -2]


def grid_results():
    prog = r'''
import json
out = []
for name, src in TABLES:
    T = eval(src)
    cells = [[repr(x) for x in row] for row in T]
    res = {}
    for r in ROWS:
        for c in COLS:
            key = str(r) + "," + ("" if c is None else str(c))
            try:
                row = T[r]
                if c is None:
                    res[key] = {"kind": "row", "text": repr(row), "r": r % len(T), "c": None}
                else:
                    res[key] = {"kind": "item", "text": repr(row[c]), "r": r % len(T), "c": c % len(row),
                                "row": repr(row)}
            except Exception as e:
                res[key] = {"kind": "error", "text": type(e).__name__ + ": " + str(e),
                            "r": (r % len(T)) if -len(T) <= r < len(T) else None, "c": None}
    out.append({"name": name, "src": src, "cells": cells, "len": len(T), "results": res})
print(json.dumps(out))
'''
    return json.loads(run('TABLES = ' + repr(TABLES) + '\nROWS = ' + repr(ROWS) + '\nCOLS = ' + repr(COLS) + '\n' + prog))


def row_items(ri, k, ci):
    if k == 1:
        return f'Row {ri} has only one item, at position 0 (or −1): there is no item {ci} in it.'
    return f'Row {ri} has only {k} items, at positions 0 to {k - 1} (or −1 to −{k}): there is no item {ci} in it.'


def grid_page():
    res = grid_results()
    n = 0
    for tb in res:
        for key, r in tb['results'].items():
            n += 1
            ri, ci = key.split(',')
            if r['kind'] == 'error':
                r['why'] = (f'`{tb["name"]}` has {tb["len"]} rows, at positions 0 to {tb["len"] - 1} (or −1 to '
                            f'−{tb["len"]}): there is no row {ri}.' if r['r'] is None else
                            row_items(ri, len(tb['cells'][r['r']]), ci))
            elif r['kind'] == 'row':
                r['why'] = f'One position picks a whole row: the record at position {ri}.'
            else:
                r['why'] = f'The first position picks row {ri}; the second picks item {ci} of that row.'
    s = res[0]['results']
    ok(s['1,2']['text'] == '90' and s['-1,1']['text'] == "'Meera'" and s['4,']['text'] == 'IndexError: tuple index out of range')
    ok(s['2,']['text'] == "(103, 'Ravi', 78)" and s['0,3']['kind'] == 'error' and s['0,3']['r'] == 0)
    z = res[1]['results']
    ok(z['1,3']['text'] == "'XL'" and z['2,1']['kind'] == 'error' and z['-3,-1']['text'] == "'M'")
    data = {'tables': res, 'rows': ROWS, 'cols': COLS}
    t = head('See it: choose a row and a column', 'See it, section 14.7',
             f'A nested tuple drawn as a grid: choose a row and a column, and see the item, the whole row, or Python\'s '
             f'error. Two tuples, {n} choices, every result made by Python when this page was made')
    t += ('**How it works.** Choose a tuple, a row position and a column position (or "the whole row"). The page shows '
          'the expression, `t[r]` or `t[r][c]`, what Python gives, and where it is in the grid: the row shaded, the item '
          'ringed. Positions may be negative, counted from the end. The second tuple has rows of different lengths, so '
          'a column that exists in one row may not exist in another.\n\n*Nothing runs in your browser.*\n\n')
    t += script_block('g14', data, 'gridPage',
                      '<p><label>Tuple: <select id="g14-table"></select></label> '
                      '<label>Row: <select id="g14-row"></select></label> '
                      '<label>Column: <select id="g14-col"></select></label></p>', cls='ch12-lab')
    t += ('**After choosing.** The flowcharts of the section\'s programs and more nested tuples are on the '
          '[14.7 page](more-14-7-nested-tuples.md).\n')
    write('see-it-row-and-column.md', t)
    return n


def page_test():
    r = subprocess.run(['node', 'tools/ch14_page_test.js'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0, 'page test failed')


if __name__ == '__main__':
    a = changed_page()
    b = pack_page()
    g = grid_page()
    page_test()
    print(f'changed-or-new steps {a}, pack-and-unpack results {b}, row-and-column choices {g}; checks: {checks[0]}')
