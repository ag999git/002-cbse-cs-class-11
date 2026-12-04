"""Chapter 13: the two "See it" pages (4 Dec 2026; online plan ch13-online-plan-v4-1.md, O7 and O11; D12 approved):
  see-it-list-lab.md             eight lists x thirty-six operations (methods, functions, del, +, *, in, positions and
                                 slices): the list before and after, what came back (or the error), and a reason
  see-it-two-names-or-a-copy.md  ten short programs, stepped line by line: every name, the list it is tied to (lists
                                 are called list A, list B ... in the order they were made; no id numbers), the items,
                                 and what == and is say about two of the names
Every result is made here by a fresh Python 3.12 (one run per page) and stored in the page; nothing runs as Python in
the browser. Then node runs tools/ch13_page_test.js, which chooses every list and operation and steps every program,
and compares what the page shows with the stored results made by Python.
Run from the repository root:  py -3.12 tools/ch13_seeit.py"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch13_common import ROOT, checks, head, ok, run, write  # noqa: E402

# ------------------------------------------------------------------ List lab
LISTS = ['["T-shirt", "Jeans", "Cap"]', '[12, 7, 15, 9, 15, 4, 11]', '[]', '["M", "L", "M", "S"]',
         '[3, -2, 8.5, 0]', '[[1, 2], [3]]', '["Cap", 499]', '["cap", "Belt", "jeans"]']
# op, group, what it does (written once for the operation; the result decides the rest of the reason)
OPS = [
    ('L.append("Belt")', 'Add', '`append(x)` adds `x` at the end, as one item.'),
    ('L.append([1, 2])', 'Add', '`append()` adds whatever it is given as **one** item: here a list, which becomes a list inside the list.'),
    ('L.extend([1, 2])', 'Add', '`extend()` adds each item of the list it is given, one by one, at the end.'),
    ('L.extend("ab")', 'Add', '`extend()` with a string adds each character as an item.'),
    ('L.insert(0, "x")', 'Add', '`insert(0, x)` puts `x` first; every item moves one place right.'),
    ('L.insert(99, "x")', 'Add', '`insert()` with a position past the end adds the item at the end: no error.'),
    ('L.insert(-1, "x")', 'Add', '`insert(-1, x)` puts `x` before the item now at position −1, the last one.'),
    ('L.remove("Cap")', 'Remove', '`remove(x)` removes the **first** item equal to `x`.'),
    ('L.remove(15)', 'Remove', '`remove(x)` removes the **first** item equal to `x`, not the item at a position.'),
    ('L.pop()', 'Remove', '`pop()` with no position removes the **last** item and gives it back.'),
    ('L.pop(0)', 'Remove', '`pop(0)` removes the first item and gives it back.'),
    ('L.pop(10)', 'Remove', '`pop(i)` removes the item at position `i` and gives it back.'),
    ('del L[0]', 'Remove', '`del L[0]` is a statement: it removes the first item and gives nothing back.'),
    ('del L[-1]', 'Remove', '`del L[-1]` removes the last item.'),
    ('del L[1:3]', 'Remove', '`del L[1:3]` removes the items at positions 1 and 2 (the stop, 3, is left out).'),
    ('L.clear()', 'Remove', '`clear()` removes every item; the list stays, empty.'),
    ('L.sort()', 'Order', '`sort()` sorts the list itself, smallest first, and gives back `None`.'),
    ('L.sort(reverse=True)', 'Order', '`sort(reverse=True)` sorts the list itself, largest first.'),
    ('L.reverse()', 'Order', '`reverse()` turns the order of the items round, in place.'),
    ('sorted(L)', 'Order', '`sorted()` is a function: it gives a **new** sorted list and leaves `L` as it was.'),
    ('L.index("Cap")', 'Tell', '`index(x)` gives the position of the first item equal to `x`.'),
    ('L.index(15)', 'Tell', '`index(x)` gives the position of the first item equal to `x`.'),
    ('L.count("M")', 'Tell', '`count(x)` gives how many items are equal to `x`.'),
    ('L.count(15)', 'Tell', '`count(x)` gives how many items are equal to `x`.'),
    ('len(L)', 'Tell', '`len()` gives the number of items; a list inside the list counts as one.'),
    ('max(L)', 'Tell', '`max()` gives the largest item.'),
    ('min(L)', 'Tell', '`min()` gives the smallest item.'),
    ('sum(L)', 'Tell', '`sum()` gives the total of the items, which must be numbers.'),
    ('"Cap" in L', 'Tell', '`in` asks whether a value is one of the items (whole items only).'),
    ('15 not in L', 'Tell', '`not in` asks whether a value is **not** one of the items.'),
    ('L + [9]', 'New list', '`+` joins two lists into a **new** list; `L` is unchanged.'),
    ('L * 2', 'New list', '`* 2` repeats the items into a **new** list; `L` is unchanged.'),
    ('L[0]', 'Position or slice', '`L[0]` is the first item.'),
    ('L[-1]', 'Position or slice', '`L[-1]` is the last item.'),
    ('L[1:3]', 'Position or slice', '`L[1:3]` is a **new** list of the items at positions 1 and 2; a slice is never an error.'),
    ('L[::-1]', 'Position or slice', '`L[::-1]` is a **new** list, reversed; `L` is unchanged.'),
]


def err_hint(op, msg):
    """Why the operation stopped: one sentence from the error Python gave."""
    if msg.startswith('IndexError'):
        if 'pop from empty' in msg:
            return 'An empty list has no item to pop.'
        return 'This list has no item at that position.'
    if msg.startswith('ValueError'):
        if 'empty' in msg:
            return 'An empty list has no largest or smallest item.'
        return 'The value is not an item of this list, so it has no position and cannot be removed.'
    if msg.startswith('TypeError'):
        if "'<' not supported" in msg or "'>' not supported" in msg:
            return 'The items cannot all be compared with each other (a number and a string, or a number and a list), so there is no order.'
        if 'unsupported operand' in msg:
            return '`sum()` adds the items with `+`, and these items cannot be added to numbers.'
        return 'These items cannot be used this way.'
    return ''


def lab_results():
    ops = [o for o, _, _ in OPS]
    prog = ('import json\nres = []\nfor Ls in ' + repr(LISTS) + ':\n    row = {}\n    for op in ' + repr(ops) + ':\n'
            '        L = eval(Ls)\n        before = repr(L)\n        try:\n'
            '            if op.startswith("del "):\n                exec(op)\n                row[op] = ["statement", "", "", before, repr(L)]\n'
            '            else:\n                r = eval(op)\n                row[op] = ["value", repr(r), type(r).__name__, before, repr(L)]\n'
            '        except Exception as x:\n            row[op] = ["error", type(x).__name__ + ": " + str(x), "", before, repr(L)]\n'
            '    res.append(row)\nprint(json.dumps(res))\n')
    return json.loads(run(prog)), ops


def lab_page():
    res, ops = lab_results()
    desc = {o: d for o, _, d in OPS}
    results = []
    for Ls, row in zip(LISTS, res):
        out = {}
        for op in ops:
            kind, text, typ, before, after = row[op]
            # the same operation done here must agree with the stored result
            L = eval(Ls)
            try:
                if op.startswith('del '):
                    exec(op)
                    mine = ('statement', '')
                else:
                    mine = ('value', repr(eval(op)))
            except Exception as x:
                mine = ('error', type(x).__name__ + ': ' + str(x))
            ok(mine == (kind, text) and repr(L) == after, (Ls, op))
            why = desc[op]
            if kind == 'error':
                why += ' ' + err_hint(op, text)
                ok(err_hint(op, text) != '', (Ls, op, text))
            out[op] = {'kind': kind, 'text': text, 'type': typ, 'after': after, 'why': why,
                       'changed': after != before}
        results.append(out)
    at = lambda Ls, op: results[LISTS.index(Ls)][op]  # noqa: E731
    ok(at('[12, 7, 15, 9, 15, 4, 11]', 'L.remove(15)')['after'] == '[12, 7, 9, 15, 4, 11]')
    ok(at('[]', 'L.pop()')['text'] == 'IndexError: pop from empty list')
    ok(at('[]', 'max(L)')['text'] == 'ValueError: max() iterable argument is empty')
    ok(at('["Cap", 499]', 'L.sort()')['text'] == "TypeError: '<' not supported between instances of 'int' and 'str'")
    ok(at('["cap", "Belt", "jeans"]', 'sorted(L)')['text'] == "['Belt', 'cap', 'jeans']")
    ok(at('[[1, 2], [3]]', 'len(L)')['text'] == '2' and at('[[1, 2], [3]]', 'max(L)')['text'] == '[3]')
    ok(at('["T-shirt", "Jeans", "Cap"]', 'L.insert(-1, "x")')['after'] == "['T-shirt', 'Jeans', 'x', 'Cap']")
    ok(at('[12, 7, 15, 9, 15, 4, 11]', 'L.index(15)')['text'] == '2')
    ok(at('["T-shirt", "Jeans", "Cap"]', 'L.append("Belt")')['text'] == 'None')
    groups = []
    for _, g, _ in OPS:
        if g not in groups:
            groups.append(g)
    page = {'lists': LISTS, 'groups': [{'name': g, 'ops': [o for o, gg, _ in OPS if gg == g]} for g in groups],
            'results': results}
    n = len(LISTS) * len(ops)
    t = head('See it: the List lab', 'See it, section 13.7',
             f'Choose a list and an operation, and see the list before and after, what came back, and why. '
             f'{len(LISTS)} lists × {len(ops)} operations = {n} results, every one made by Python when this page was '
             'made')
    t += ('**How it works.** Choose a list, then an operation. The operations are in groups: those that **add**, '
          '**remove** or **order** items change the list in place; those that **tell** you something, and those that '
          'make a **new list**, leave it as it was. The page shows the list before and after, what the operation gave '
          'back (a method that changes the list gives back `None`), or the error if it stops the program, and the '
          'reason.\n\n'
          '**Look out for (section 13.7):** `append([1, 2])` against `extend([1, 2])`; `remove(15)` (a value, not a '
          'position); `pop()` on the empty list; `sort()` on `["Cap", 499]`; `sorted()` on `["cap", "Belt", "jeans"]`; '
          '`len()` of a nested list; `insert(99, "x")`.\n\n'
          '*Each operation starts again from the list as chosen. Nothing runs in your browser.*\n\n')
    t += ('<div class="ch12-lab" markdown="0">\n'
          '<p><label>List: <select id="l13-list"></select></label> '
          '<label>Operation: <select id="l13-op"></select></label></p>\n'
          '<div id="l13-answer"></div>\n</div>\n'
          '<script id="l13-data" type="application/json">' + json.dumps(page, separators=(',', ':')) + '</script>\n'
          '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
          '  Ch13Lists.labPage(JSON.parse(document.getElementById(\'l13-data\').textContent));\n});\n</script>\n\n')
    t += ('**After the lab.** Each method step by step, `insert()` at every kind of position and the two traps are on '
          'the [13.7 page](more-13-7-functions-and-methods.md); the [questions](questions/index.md) ask about the methods '
          'by type.\n')
    write('see-it-list-lab.md', t)
    return n


# ------------------------------------------------------------------ Two names or a copy?
PROGRAMS = [
    ('One list, two names', 'cart = ["T-shirt"]\nwish = cart\nwish.append("Cap")', ('cart', 'wish'),
     '`wish = cart` makes no list: one list has two names, so the item added through `wish` is seen through `cart`.'),
    ('Two lists with the same items', 'cart = ["T-shirt"]\nwish = ["T-shirt"]\nwish.append("Cap")', ('cart', 'wish'),
     'Two lists are made; `==` is `True` until one of them changes; `is` is `False` throughout.'),
    ('A copy with a slice', 'cart = ["T-shirt", "Jeans"]\nwish = cart[:]\nwish.append("Cap")', ('cart', 'wish'),
     '`cart[:]` is a new list with the same items: a real copy.'),
    ('A copy with list() and copy()', 'cart = ["T-shirt"]\na = list(cart)\nb = cart.copy()\ncart.append("Cap")',
     ('a', 'b'), '`list(cart)` and `cart.copy()` each make a new list; neither gets the `"Cap"` added to `cart`.'),
    ('A new value moves the name', 'cart = ["T-shirt"]\nwish = cart\ncart = ["Belt"]', ('cart', 'wish'),
     '`cart = ["Belt"]` makes a new list and moves the name `cart` to it; `wish` keeps the old list (figure (a) of 13.4).'),
    ('A change in place', 'cart = ["T-shirt"]\nwish = cart\ncart.append("Belt")', ('cart', 'wish'),
     '`cart.append("Belt")` changes the one list; both names show it (figure (b) of 13.4).'),
    ('+= and x = x + y', 'a = ["T-shirt"]\nb = a\na += ["Cap"]\na = a + ["Belt"]', ('a', 'b'),
     '`+=` adds to the same list (`b` sees it); `a = a + …` makes a new list and moves `a` (`b` keeps the old one).'),
    ('sort() and sorted()', 's = [12, 7, 15]\nt = s\nu = sorted(s)\ns.sort()', ('s', 'u'),
     '`sorted(s)` makes a new list; `s.sort()` sorts the one list that `s` and `t` both name.'),
    ('A list inside a list', 'a = [1, 2]\nc = [a, a]\nd = a * 2\na[0] = 9', ('c', 'd'),
     '`[a, a]` holds the list `a` itself twice, so the change shows twice in `c`; `a * 2` copied the numbers into a new list.'),
    ('del of a name', 'cart = ["Cap"]\nwish = cart\ndel cart', ('cart', 'wish'),
     '`del cart` removes the name, not the list: the list still has the name `wish`.'),
]


def names_results():
    """For each program: after each line, the names tied to lists (in order of first use), the lists (labelled A, B ...
    in the order they were first seen; an item that is one of these lists is shown by its label) and == / is of the
    pair. Made by one fresh Python."""
    prog = r'''
import json
out = []
for title, src, pair in PROGS:
    g = {}
    labels = {}
    order = []
    steps = []
    for line in src.split("\n"):
        exec(line, g)
        names = [n for n in g if not n.startswith("__")]
        for n in names:
            if n not in order:
                order.append(n)
        def label(obj):
            if id(obj) not in labels:
                labels[id(obj)] = "ABCDEFGH"[len(labels)]
            return labels[id(obj)]
        tied = []
        lists = {}
        for n in order:
            if n in g and isinstance(g[n], list):
                tied.append([n, label(g[n])])
                lists[label(g[n])] = g[n]
        for k in list(lists):
            for x in lists[k]:
                if isinstance(x, list):
                    lists[label(x)] = x
        shown = {}
        for k, L in lists.items():
            shown[k] = "[" + ", ".join(("list " + label(x)) if isinstance(x, list) and id(x) in labels else repr(x) for x in L) + "]"
        a, b = pair
        if a in g and b in g:
            cmp = [repr(g[a] == g[b]), repr(g[a] is g[b])]
        else:
            cmp = None
        steps.append({"line": line, "tied": tied, "lists": sorted(shown.items()), "cmp": cmp})
    out.append(steps)
print(json.dumps(out))
'''
    progs = [(ti, src, pair) for ti, src, pair, _ in PROGRAMS]
    return json.loads(run('PROGS = ' + repr(progs) + '\n' + prog))


def names_page():
    res = names_results()
    # spot checks against the book (section 13.4) and the Exam Corner
    last = lambda k: res[k][-1]  # noqa: E731
    ok(last(0)['cmp'] == ['True', 'True'] and last(0)['lists'] == [['A', "['T-shirt', 'Cap']"]])
    ok(last(1)['cmp'] == ['False', 'False'] and res[1][1]['cmp'] == ['True', 'False'])
    ok(last(4)['tied'] == [['cart', 'B'], ['wish', 'A']])
    ok(last(6)['lists'] == [['A', "['T-shirt', 'Cap']"], ['B', "['T-shirt', 'Cap', 'Belt']"]])
    ok(last(8)['lists'] == [['A', '[9, 2]'], ['B', '[list A, list A]'], ['C', '[1, 2, 1, 2]']])
    ok(last(9)['cmp'] is None and last(9)['tied'] == [['wish', 'A']])
    steps = 0
    data = []
    for (title, src, pair, note), st in zip(PROGRAMS, res):
        ok(len(st) == len(src.split('\n')))
        steps += len(st)
        data.append({'title': title, 'lines': src.split('\n'), 'pair': list(pair), 'note': note, 'steps': st})
    t = head('See it: two names or a copy?', 'See it, section 13.4',
             f'Step through {len(PROGRAMS)} short programs, line by line, and see which list each name is tied to, the '
             f'items of every list, and what `==` and `is` say ({steps} steps, every one made by Python when this page '
             'was made)')
    t += ('**How to read it.** Each list that the program makes is given a letter, **list A**, **list B** …, in the order '
          'it was made. After each line you see every name with the list it is tied to (its tag), and the items of each '
          'list. Two names with the same letter are two names for **one** list: a change through one is seen through '
          'the other. Under the lists, `==` asks "the same items?" and `is` asks "the same list?" for the two names the '
          'program is about.\n\n'
          '*Python itself gave every state; the page only shows them. The letters stand in for the identity numbers '
          'that `id()` would print, which differ from one run to the next.*\n\n')
    t += ('<div class="ch12-lab ch13-names" markdown="0">\n'
          '<p><label>Program: <select id="n13-prog"></select></label> '
          '<button type="button" id="n13-prev">◀ Back</button> <button type="button" id="n13-next">Next line ▶</button></p>\n'
          '<div id="n13-answer"></div>\n</div>\n'
          '<script id="n13-data" type="application/json">' + json.dumps(data, separators=(',', ':')) + '</script>\n'
          '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
          '  Ch13Lists.namesPage(JSON.parse(document.getElementById(\'n13-data\').textContent));\n});\n</script>\n\n')
    t += ('**After stepping.** More programs, and how a list is kept in memory, are on the '
          '[13.4 page](more-13-4-names-and-copies.md).\n')
    write('see-it-two-names-or-a-copy.md', t)
    return steps


def page_test():
    r = subprocess.run(['node', 'tools/ch13_page_test.js'], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0, 'page test failed')


if __name__ == '__main__':
    n_lab = lab_page()
    n_steps = names_page()
    page_test()
    print(f'list-lab results {n_lab}, program steps {n_steps}; checks: {checks[0]}')
