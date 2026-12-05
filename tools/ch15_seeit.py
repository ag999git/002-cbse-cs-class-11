"""Chapter 15: the two "See it" pages (5 Dec 2026; online plan ch15-online-plan-v4-1.md, O4 and O13; O-B and O-H
approved):
  see-it-mapping-explorer.md   Dictionary lab: three starting dictionaries x nineteen operations x their keys; for each,
                               the statement, what it gives back (or Python's error), the dictionary afterwards drawn as
                               key -> value with the new, changed, removed or read pair marked, and why
  see-it-count-as-you-go.md    Count as you go: the counting dictionary of the book's Program 1 drawn after each
                               character, for seven texts (states made by Python) or a text the reader types (the page
                               follows the book's one-line rule; tested against Python on thousands of texts)
Every stored result is made here by a fresh Python 3.12; nothing runs as Python in the browser. Then node runs
tools/ch15_page_test.js, which presses every choice and every step and compares what the page shows with the results made
by Python, and runs the counting rule on random texts against Python's own dictionaries.
Run from the repository root:  python tools/ch15_seeit.py"""
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch15_common import ROOT, checks, head, ok, run, write  # noqa: E402


def script_block(prefix, data, call, controls, cls='ch12-lab'):
    return (f'<div class="{cls}" markdown="0">\n{controls}\n<div id="{prefix}-answer"></div>\n</div>\n'
            f'<script id="{prefix}-data" type="application/json">' + json.dumps(data, separators=(',', ':')) + '</script>\n'
            '<script>\ndocument.addEventListener(\'DOMContentLoaded\', function () {\n'
            f'  Ch15Dicts.{call}(JSON.parse(document.getElementById(\'{prefix}-data\').textContent));\n}});\n</script>\n\n')


# ------------------------------------------------------------------ Dictionary lab
DICTS = [('prices', '{"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}', ['"Cap"', '"Hat"', '0'], '249',
          '{"Jeans": 1199, "Scarf": 349}'),
         ('stock', '{("T-shirt", "M"): 12, ("T-shirt", "L"): 9, ("Jeans", "M"): 5}',
          ['("Jeans", "M")', '("Jeans", "L")', '["Jeans", "M"]'], '7', '{("Jeans", "M"): 6, ("Cap", "Free"): 4}'),
         ('cart', '{}', ['"Cap"'], '1', '{"Cap": 1, "Socks": 2}')]
OPS = [('index', 'd[k]: read a value', '{d}[{k}]', True, 'expr'),
       ('assign', 'd[k] = v: add or modify', '{d}[{k}] = {v}', True, 'stmt'),
       ('get', 'd.get(k)', '{d}.get({k})', True, 'expr'),
       ('get0', 'd.get(k, 0)', '{d}.get({k}, 0)', True, 'expr'),
       ('in', 'k in d', '{k} in {d}', True, 'expr'),
       ('del', 'del d[k]', 'del {d}[{k}]', True, 'stmt'),
       ('pop', 'd.pop(k)', '{d}.pop({k})', True, 'expr'),
       ('popnone', 'd.pop(k, None)', '{d}.pop({k}, None)', True, 'expr'),
       ('popitem', 'd.popitem()', '{d}.popitem()', False, 'expr'),
       ('clear', 'd.clear()', '{d}.clear()', False, 'expr'),
       ('update', 'd.update(…)', '{d}.update({u})', False, 'expr'),
       ('setdefault', 'd.setdefault(k, v)', '{d}.setdefault({k}, {v})', True, 'expr'),
       ('keys', 'd.keys()', '{d}.keys()', False, 'expr'),
       ('values', 'd.values()', '{d}.values()', False, 'expr'),
       ('items', 'd.items()', '{d}.items()', False, 'expr'),
       ('len', 'len(d)', 'len({d})', False, 'expr'),
       ('max', 'max(d)', 'max({d})', False, 'expr'),
       ('sorted', 'sorted(d)', 'sorted({d})', False, 'expr'),
       ('copy', 'd.copy()', '{d}.copy()', False, 'expr')]
READS = {'index', 'get', 'get0', 'in', 'setdefault'}

LAB = r'''
import json
out = []
for name, src, keys, v, u in DICTS:
    res = {}
    for oi, (op, label, tmpl, uses, kind) in enumerate(OPS):
        for ki, k in (list(enumerate(keys)) if uses else [('', None)]):
            stmt = tmpl.format(d=name, k=k, v=v, u=u)
            env = {}
            exec(name + ' = ' + src, env)
            before = dict(env[name])
            r = {'stmt': stmt, 'op': op, 'k': k}
            try:
                r['had'] = (eval(k, {}) in before) if k is not None else None
            except TypeError:
                r['had'] = None
            try:
                if kind == 'stmt':
                    exec(stmt, env)
                    r['statement'] = True
                else:
                    val = eval(stmt, env)
                    r['value'] = repr(val)
                    r['type'] = type(val).__name__
            except Exception as e:
                r['error'] = type(e).__name__ + ': ' + str(e)
            after = env[name]
            rows = []
            readkey = eval(k, {}) if (op in READS and r['had'] and 'error' not in r) else object()
            for bk, bv in before.items():
                if bk in after:
                    if after[bk] != bv:
                        rows.append({'k': repr(bk), 'v': repr(after[bk]), 'old': repr(bv), 'mark': 'changed'})
                    else:
                        rows.append({'k': repr(bk), 'v': repr(bv), 'mark': 'read' if bk == readkey else ''})
                else:
                    rows.append({'k': repr(bk), 'v': repr(bv), 'mark': 'removed'})
            for ak, av in after.items():
                if ak not in before:
                    rows.append({'k': repr(ak), 'v': repr(av), 'mark': 'new'})
            r['rows'] = rows
            r['after'] = repr(after)
            r['changed'] = list(before.items()) != list(after.items())
            res[str(oi) + ',' + str(ki)] = r
    out.append({'name': name, 'src': name + ' = ' + src, 'keys': keys, 'results': res})
print(json.dumps(out))
'''


def lab_results():
    return json.loads(run('DICTS = ' + repr(DICTS) + '\nOPS = ' + repr(OPS) + '\nREADS = ' + repr(READS) + '\n' + LAB))


def why(r, name, v):
    op, k, e, had = r['op'], r['k'], r.get('error', ''), r['had']
    if 'unhashable' in e:
        return (f'A list can change, so it can never be a key: Python cannot even look for `{k}`, and stops with a '
                f'`TypeError`.')
    if op == 'index':
        if had:
            return f'`{k}` is a key: its value comes back, and the dictionary does not change.'
        if k == '0':
            return ('A dictionary has no positions: `0` is looked for as a **key**, there is none, so Python stops with a '
                    '`KeyError`.')
        return (f'`{k}` is not a key of `{name}`, so `{name}[{k}]` stops with a `KeyError`. `get()`, or a test with `in` '
                f'first, avoids the error.')
    if op == 'assign':
        if had:
            return f'`{k}` is already a key: only its value changes, to {v}, and the pair keeps its place.'
        if k == '0':
            return '`0` is not a position here: it becomes a new **key**, and the pair is added at the end.'
        return f'`{k}` is a new key: the pair is added at the end.'
    if op in ('get', 'get0'):
        if had:
            return f'`{k}` is a key: its value comes back. `get()` only reads.'
        d = '`None`' if op == 'get' else 'the default, `0`,'
        return f'`{k}` is not a key: `get()` gives {d} instead of an error, and adds nothing.'
    if op == 'in':
        if r['value'] == 'True':
            return f'`in` looks at the keys, and `{k}` is one of them.'
        return f'`in` looks at the keys only, and `{k}` is not one of them.'
    if op == 'del':
        if had:
            return '`del` removes the pair. It is a statement, so nothing comes back.'
        return f'`{k}` is not a key: `del` stops with a `KeyError`.'
    if op == 'pop':
        if had:
            return '`pop()` removes the pair and gives back its value.'
        return f'`{k}` is not a key, and no default is given: `pop()` stops with a `KeyError`.'
    if op == 'popnone':
        if had:
            return '`pop()` removes the pair and gives back its value; the default is not needed.'
        return f'`{k}` is not a key: the default `None` comes back, and nothing is removed.'
    if op == 'popitem':
        if e:
            return 'An empty dictionary has no pair to remove: `popitem()` stops with a `KeyError`.'
        return '`popitem()` takes no key: it removes the pair added last and gives it back as a tuple.'
    if op == 'clear':
        if not r['rows']:
            return f'There were no pairs to remove. `clear()` gives back `None`, and `{name}` is still `{{}}`.'
        return (f'`clear()` removes every pair; the empty dictionary stays under the name `{name}`. It gives back '
                f'`None`.')
    if op == 'update':
        new = [x['k'] for x in r['rows'] if x['mark'] == 'new']
        chg = [x['k'] for x in r['rows'] if x['mark'] == 'changed']
        parts = []
        if chg:
            parts.append(' and '.join(f'`{c}`' for c in chg) + (' gets' if len(chg) == 1 else ' get') + ' a new value')
        if new:
            parts.append(' and '.join(f'`{c}`' for c in new) + (' is a new key' if len(new) == 1 else ' are new keys')
                         + ', added at the end')
        return (f'Every pair of the dictionary given is put into `{name}`: ' + '; '.join(parts) + '. `update()` changes '
                f'`{name}` in place and gives back `None`.')
    if op == 'setdefault':
        if had:
            return f'`{k}` is a key: its value comes back and nothing changes; the {v} is not used.'
        return f'`{k}` is missing: the pair `{k}: {v}` is added at the end, and {v} comes back.'
    if op in ('keys', 'values', 'items'):
        what = {'keys': 'the keys', 'values': 'the values', 'items': 'the pairs, each as a tuple'}[op]
        return (f'A **view** of {what}: not a list. It has no positions, and it shows later changes to `{name}`. '
                f'`list()` makes a list of it.')
    if op == 'len':
        n = r['value']
        return (f'{"No pairs" if n == "0" else n + (" pair" if n == "1" else " pairs")}: `len()` counts the pairs '
                f'(items), not the keys and the values separately.')
    if op == 'max':
        if e:
            return 'An empty dictionary has no key to compare: `max()` stops with a `ValueError`.'
        if name == 'stock':
            return ('`max()` compares the **keys**. They are tuples, compared item by item (Chapter 14): the item names '
                    'first, then the sizes.')
        return (f'`max()` compares the **keys**, here strings, and gives the last in alphabetical order: not the dearest '
                f'item. `max({name}.values())` gives the highest value.')
    if op == 'sorted':
        if r['value'] == '[]':
            return 'No keys to sort: an empty list.'
        return f'`sorted()` gives a **list** of the keys in ascending order; `{name}` itself is not changed.'
    if op == 'copy':
        return f'A **new** dictionary with the same pairs: a change to the copy will not change `{name}`.'
    raise AssertionError(op)


def lab_page():
    res = lab_results()
    n = 0
    for d, (name, src, keys, v, u) in zip(res, DICTS):
        for r in d['results'].values():
            r['why'] = why(r, name, v)
            n += 1
    p = res[0]['results']
    ok(p['0,0']['value'] == '299' and p['0,1']['error'] == "KeyError: 'Hat'" and p['0,2']['error'] == 'KeyError: 0')
    ok(p['1,0']['rows'][2]['mark'] == 'changed' and p['1,1']['rows'][-1] == {'k': "'Hat'", 'v': '249', 'mark': 'new'})
    ok(p['8,']['value'] == "('Socks', 149)" and p['8,']['rows'][-1]['mark'] == 'removed')
    ok(p['10,']['after'] == "{'T-shirt': 499, 'Jeans': 1199, 'Cap': 299, 'Socks': 149, 'Scarf': 349}")
    ok(p['16,']['value'] == "'T-shirt'" and p['12,']['type'] == 'dict_keys')
    s = res[1]['results']
    ok(s['0,2']['error'] == "TypeError: unhashable type: 'list'" and s['4,2']['error'] == "TypeError: unhashable type: 'list'")
    ok(s['16,']['value'] == "('T-shirt', 'M')")
    c = res[2]['results']
    ok(c['8,']['error'] == "KeyError: 'popitem(): dictionary is empty'" and c['16,']['error'].startswith('ValueError'))
    ok(c['11,0']['value'] == '1' and c['11,0']['after'] == "{'Cap': 1}")
    data = {'dicts': [{'src': d['src'], 'keys': d['keys'], 'results': d['results']} for d in res],
            'ops': [{'label': lab, 'usesKey': uses} for _, lab, _, uses, _ in OPS]}
    t = head('Dictionary lab: the mapping explorer', 'See it, sections 15.1 to 15.7',
             f'Choose a dictionary, an operation and a key: see what it gives back, the dictionary afterwards, or '
             f'Python\'s error, and why. Three dictionaries, {len(OPS)} operations, {n} results, every one made by '
             f'Python when this page was made')
    t += ('**How it works.** Each operation is applied to the **starting** dictionary, so you can try them in any order. '
          'The dictionary afterwards is drawn key → value: a **new** pair and a **new value** are shaded, a **removed** '
          'pair is struck through, and a pair that was only **read** is outlined. The keys offered include one that is '
          'there, one that is not, and one that cannot be a key at all.\n\n'
          '**Try these:** `prices[0]` (a dictionary has no positions); `prices["Hat"] = 249` against `prices["Cap"] = 249`; '
          '`get()` and `pop()` of `"Hat"` with and without a default; `popitem()` and `max()` on the empty `cart`; any '
          'operation on `stock` with the list key.\n\n*Nothing runs in your browser.*\n\n')
    t += script_block('m15', data, 'mapPage',
                      '<p><label>Dictionary: <select id="m15-dict"></select></label></p>'
                      '<p><label>Operation: <select id="m15-op"></select></label> '
                      '<label>Key <code>k</code>: <select id="m15-key"></select></label></p>')
    t += ('**After the lab.** The rules behind every result are in sections 15.2 to 15.7 of the book; more examples are on '
          'the [15.3](more-15-3-reading.md) and [15.4](more-15-4-changing.md) pages.\n')
    write('see-it-mapping-explorer.md', t)
    return n


# ------------------------------------------------------------------ Count as you go
WORDS = ['good fit good price', 'banana', 'mississippi', 'Python is fun', 'aAbB', '2025-26', 'नमस्ते']
MAXLEN = 40
COUNT = r'''
import json
out = []
for text in WORDS:
    counts = {}
    states = []
    for ch in text:
        new = ch not in counts
        counts[ch] = counts.get(ch, 0) + 1
        states.append([ch, [[k, n] for k, n in counts.items()], 'new' if new else 'up'])
    out.append({'text': text, 'states': states, 'repr': repr(counts)})
print(json.dumps(out))
'''


def count_page():
    words = json.loads(run('WORDS = ' + repr(WORDS) + '\n' + COUNT))
    ok(words[0]['repr'] == "{'g': 2, 'o': 4, 'd': 2, ' ': 3, 'f': 1, 'i': 2, 't': 1, 'p': 1, 'r': 1, 'c': 1, 'e': 1}")
    ok(words[1]['repr'] == "{'b': 1, 'a': 3, 'n': 2}" and words[4]['repr'] == "{'a': 1, 'A': 1, 'b': 1, 'B': 1}")
    ok(len(words[6]['states']) == 6)
    n = sum(len(w['states']) for w in words)
    data = {'words': words, 'maxLength': MAXLEN}
    t = head('See it: count as you go', 'See it, section 15.9',
             'The counting dictionary of Program 1 drawn after each character: the new key, or the count that goes up, '
             'in orange')
    t += ('**The rule.** Program 1 counts each character of a text with one line inside its loop (the `get()` form of '
          '`count2.py`):\n\n```python\ncounts = {}\nfor ch in text:\n    counts[ch] = counts.get(ch, 0) + 1\n'
          'print(counts)\n```\n\n`counts.get(ch, 0)` is the count so far, or 0 for a character that is not a key yet; '
          'adding 1 and storing it either **adds a new key** (count 1) or **puts the count up**.\n\n'
          '**How it works.** Choose a text, or type your own (up to 40 characters), and press *Next* to go through it '
          'one character at a time. Watch: a capital letter and a small letter are different keys; the space is a '
          'character too; the keys stay in the order they were first met.\n\n'
          f'*The {len(WORDS)} texts offered were counted by Python when this page was made ({n} steps). For a text you '
          'type, the page follows the same rule itself; it was tested against Python on thousands of texts.*\n\n')
    t += script_block('k15', data, 'countPage',
                      '<p><label>Text: <select id="k15-word"></select></label> '
                      f'<label>or type: <input id="k15-typed" type="text" maxlength="{MAXLEN}" size="24"></label></p>'
                      '<p><button id="k15-prev" class="md-button">Back</button> '
                      '<button id="k15-next" class="md-button md-button--primary">Next</button> '
                      '<button id="k15-end" class="md-button">To the end</button></p>')
    t += ('**After counting.** The four programs of section 15.9 with their flowcharts, and five more, are on the '
          '[15.9 page](more-15-9-programs.md).\n')
    write('see-it-count-as-you-go.md', t)
    return n


# ------------------------------------------------------------------ the test against Python on random texts
def random_texts(k=3000):
    rnd = random.Random(15)
    pool = (list('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,;:-!?') + ["'", '"', '\\', '\t',
            '\xa0', '‍', '\xad', '\x7f', '\x00', 'न', 'म', 'स', '्', 'त', 'े', 'é', 'ß', '€', '₹', '😀', '\U0001F44D',
            ' ', '　', 'ﬁ'])
    texts = [''.join(rnd.choice(pool) for _ in range(rnd.randint(0, 24))) for _ in range(k)]
    prog = ('import json, sys\ntexts = json.load(open(sys.argv[1], encoding="utf-8"))\nout = []\nfor text in texts:\n'
            '    counts = {}\n    for ch in text:\n        counts[ch] = counts.get(ch, 0) + 1\n'
            '    out.append([text, repr(counts)])\nprint(json.dumps(out))\n')
    with tempfile.TemporaryDirectory() as d:
        src, data = Path(d) / 'p.py', Path(d) / 't.json'
        src.write_text(prog, encoding='utf-8')
        data.write_text(json.dumps(texts), encoding='utf-8')
        r = subprocess.run([sys.executable, '-I', '-X', 'utf8', str(src), str(data)], capture_output=True, text=True,
                           encoding='utf-8')
    ok(r.returncode == 0, r.stderr)
    return json.loads(r.stdout)


def page_test():
    pairs = random_texts()
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / 'texts.json'
        f.write_text(json.dumps(pairs), encoding='utf-8')
        r = subprocess.run(['node', 'tools/ch15_page_test.js', str(f)], cwd=ROOT, capture_output=True, text=True,
                           encoding='utf-8')
    print(r.stdout.strip(), r.stderr.strip())
    ok(r.returncode == 0, 'page test failed')
    return len(pairs)


if __name__ == '__main__':
    a = lab_page()
    b = count_page()
    c = page_test()
    print(f'lab results {a}, count steps {b}, random texts {c}; checks: {checks[0]}')
