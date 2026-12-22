"""Chapter 16: every possible output of a "What possible outputs?" program (5 Dec 2026; online plan
ch16-online-plan-v8-1.md, O10 and O11, and the questions).

How it works. The program is run again and again in this process with a fake `random` module that does not choose:
each call to randint(), randrange() or random() takes the next value from a list given in advance (a "forced
choice"). When a call comes for which no value was given, the run stops and every value that call could give is tried
in turn (a depth-first search). So every combination of values the program can meet is run once, and its output is
kept. randint(a, b) can give a to b; randrange() the numbers of range(); random() cannot be listed (it has about 2**53
values), so it is tried at the middle of each tenth, (i + 0.5) / 10: enough for the papers' int(a + random() * n)
shapes, whose results change only at whole steps (the page says so, and the end of the range is BM11's subject).

The list is then checked against the real module: the program is run with 400 different seeds by a fresh Python, and
every output seen must be in the list; when the list is short, every output of the list must also be seen.
Run from the repository root:  python tools/ch16_outputs.py   (checks the programs of ch16_flow.MORE and the book)"""
import contextlib
import io
import json
import subprocess
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch16_common import checks, ok  # noqa: E402

RANDOM_TRIES = [(i + 0.5) / 10 for i in range(10)]


class _Need(Exception):
    def __init__(self, options):
        self.options = options


def _fake(prefix, calls):
    m = types.ModuleType('random')

    def take(name, options, shown):
        i = len(calls)
        if i >= len(prefix):
            raise _Need(options)
        v = prefix[i]
        calls.append((shown, v))
        return v

    def randint(a, b):
        return take('randint', list(range(a, b + 1)), f'randint({a}, {b})')

    def randrange(*args):
        return take('randrange', list(range(*args)), 'randrange(' + ', '.join(map(str, args)) + ')')

    def random():
        return take('random', RANDOM_TRIES, 'random()')
    m.randint, m.randrange, m.random = randint, randrange, random
    return m


def _run_forced(src, prefix):
    calls = []
    saved = sys.modules.get('random')
    sys.modules['random'] = _fake(prefix, calls)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, 'program.py', 'exec'), {'__name__': '__main__'})
        err = ''
    except _Need:
        raise
    except Exception as e:  # a value that makes the program fail is an output too
        err = f'{type(e).__name__}: {e}'
    finally:
        if saved is not None:
            sys.modules['random'] = saved
        else:
            del sys.modules['random']
    return buf.getvalue(), err, calls


def enumerate_runs(src, limit=5000):
    """Every run: a list of (calls, output, error), calls = [(shown call, value), ...] in the order made."""
    runs = []
    stack = [[]]
    while stack:
        prefix = stack.pop()
        try:
            out, err, calls = _run_forced(src, prefix)
        except _Need as n:
            for v in reversed(n.options):
                stack.append(prefix + [v])
            continue
        runs.append((calls, out, err))
        assert len(runs) <= limit, 'too many runs'
    return runs


def outputs(src):
    """The set of different outputs (the text printed), in the order first met."""
    seen = []
    for _, out, err in enumerate_runs(src):
        if out not in seen:
            seen.append(out)
    return seen


def seeded_outputs(src, seeds=400):
    """What the real random module gives: the outputs of runs with the seeds 0 .. seeds-1, by a fresh Python."""
    prog = ('import random, io, contextlib, json\nsrc = ' + repr(src) + '\nres = []\nfor s in range(' + str(seeds) + '):\n'
            '    random.seed(s)\n    b = io.StringIO()\n    with contextlib.redirect_stdout(b):\n'
            '        exec(compile(src, "program.py", "exec"), {"__name__": "__main__"})\n    res.append(b.getvalue())\n'
            'print(json.dumps(res))\n')
    r = subprocess.run([sys.executable, '-I', '-X', 'utf8', '-c', prog], capture_output=True, text=True, encoding='utf-8',
                       timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def check_against_python(src, seeds=400, must_see_all=None):
    """Every output a real seeded run gives is in the list; with few outputs, every output of the list is seen."""
    listed = outputs(src)
    real = seeded_outputs(src, seeds)
    ok(set(real) <= set(listed), ('an output Python gave is not listed', set(real) - set(listed)))
    if must_see_all is None:
        must_see_all = len(listed) <= 30
    if must_see_all:
        ok(set(real) == set(listed), ('a listed output was never seen in', seeds, 'runs', set(listed) - set(real)))
    return listed, real


def shown(out):
    """An output as one line: each printed line without its trailing spaces, lines joined by ' / '."""
    if out == '':
        return '(nothing printed)'
    if out.strip() == '':
        return '(only empty lines)'
    return ' / '.join(ln.rstrip() for ln in out.rstrip('\n').split('\n'))


# ------------------------------------------------------------------ the shapes of the papers (BM2), rewritten
# key: (title, where, the variables as (name, how the value of the call becomes the variable), options as
# (letter, text, possible?), the reason for each impossible option, what the minimum and maximum part asks)
SHAPES = {
    'sizes': dict(
        title='A range of sizes (the book\'s `sizes.py`)', where='section 16.6', paper='as YTF',
        names=[('low', 'v'), ('high', 'v')],
        options=[('a', 'S#M#L#', True), ('b', 'XS#S#M#', False), ('c', 'M#L#XL#', True), ('d', 'L#XL#XXL#', False)],
        why={'b': '`"XS"` is at position 0, so it needs `low` = 0; but `low` is at least 1.',
             'd': '`"XXL"` is at position 5, so it needs `high` = 5; but `high` is at most 4.'},
        minmax='`low`: 1 and 3; `high`: 2 and 4.'),
    'q10': dict(
        title='Three sizes picked separately (the book\'s Q10)', where='Q10', paper='as SE471',
        names=[('a', 'v - 1'), ('b', 'v - 2'), ('c', 'v')],
        options=[('a', 'L#S#XS', True), ('b', 'S#XL#M', False), ('c', 'M#M#M', True), ('d', 'XS#S#M', False)],
        why={'b': '`"XL"` is at position 4, so it needs `b` = 4; but `b` is `randint(3, 5) - 2`, at most 3.',
             'd': '`"XS"` is at position 0, so it needs `a` = 0; but `a` is `randint(2, 4) - 1`, at least 1.'},
        minmax='`a`: 1 and 3; `b`: 1 and 3; `c`: 0 and 2.'),
    'shape-loop': dict(
        title='A loop over a range of positions', where='online', paper='as YTF',
        names=[('x', 'v'), ('y', 'v')],
        options=[('a', 'Red#Blue#', False), ('b', 'Green#Black#', True), ('c', 'Blue#Green#Black#White#', True),
                 ('d', 'Black#White#', False)],
        why={'a': '`"Red"` is at position 0, so it needs `x` = 0; but `x` is at least 1.',
             'd': 'starting at `"Black"`, position 3, needs `x` = 3; but `x` is at most 2.'},
        minmax='`x`: 1 and 2; `y`: 2 and 4.'),
    'shape-count': dict(
        title='A random count of turns', where='online', paper='as SE381',
        names=[('pick', 'v')],
        options=[('a', 'Cap / Belt / Socks', True), ('b', 'Cap Cap / Belt Belt / Socks Socks', True),
                 ('c', 'Cap Cap Cap / Belt Belt Belt / Socks Socks Socks', False), ('d', 'Cap / Belt Belt / Socks Socks Socks', False)],
        why={'c': 'three of each needs `range(1, pick)` to have 3 numbers, so `pick` = 4; but `pick` is at most 3.',
             'd': '`pick` is chosen once, before the loops, so every item is printed the same number of times.'},
        minmax='`pick`: 0 and 3 (0 and 1 print only empty lines).'),
    'shape-while': dict(
        title='A while loop over a string', where='online', paper='as the KV papers',
        names=[('k', 'v')],
        options=[('a', 'ES#LU#AM#', True), ('b', 'EU#LU#AU#', False), ('c', 'EM#LE#AR#', True), ('d', 'ES#LU#AM#SM#', False)],
        why={'b': '`k` goes up by 1 on every pass, so the second letters are neighbours in the text; `U`, `U`, `U` would '
                  'need `k` to stay the same.',
             'd': 'the loop stops when `text[n]` is `"S"`: `n` goes 9, 8, 7 and stops at 6, so there are always exactly '
                  'three parts.'},
        minmax='`k`: 0 and 3.'),
    'shape-prints': dict(
        title='Three `print()` lines with `randint()`', where='online', paper='as the DoE papers',
        names=[('first', '200 + v'), ('second', '200 + v'), ('third', '200 + v')],
        options=[('a', '203 208 205', True), ('b', '202 204 206', False), ('c', '208 208 208', True), ('d', '204 209 203', False)],
        why={'b': '202 needs `randint(3, 8)` to give 2; the smallest it gives is 3.',
             'd': '209 needs `randint(3, 8)` to give 9; the largest it gives is 8.'},
        minmax='each number: 203 and 208.'),
    'shape-step': dict(
        title='Three `print()` lines with `randrange()` and a step', where='online', paper='as the KVS papers',
        names=[('first', 'v'), ('second', 'v'), ('third', 'v')],
        options=[('a', '10 26 42', True), ('b', '18 34 50', False), ('c', '12 20 28', False), ('d', '42 42 10', True)],
        why={'b': '50 is the stop of `range(10, 50, 8)`, which is never included.',
             'c': '`range(10, 50, 8)` holds only 10, 18, 26, 34 and 42: 12, 20 and 28 are not among them.'},
        minmax='each number: 10 and 42.'),
    'shape-scaled': dict(
        title='Three `print()` lines with `int()` of a scaled `random()`', where='online', paper='as the KV papers',
        names=[('first', 'int(20 + v * 5)'), ('second', 'int(20 + v * 5)'), ('third', 'int(20 + v * 5)')],
        options=[('a', '20 24 22', True), ('b', '21 25 23', False), ('c', '24 24 24', True), ('d', '19 20 21', False)],
        why={'b': '`random() * 5` is less than 5, so `20 + random() * 5` is less than 25, and `int()` gives at most 24.',
             'd': '`random()` is at least 0.0, so `20 + random() * 5` is at least 20: 19 is impossible.'},
        minmax='each number: 20 and 24.'),
}


def program_of(key):
    import ch16_flow as F
    return F.block('sizes.py') if key == 'sizes' else F.block('Q10') if key == 'q10' else F.MORE[key]


def var_values(key, calls):
    """The variables' values in one run, from the values the calls gave."""
    names = SHAPES[key]['names']
    out = []
    for (name, rule), (_, v) in zip(names, calls):
        out.append((name, eval(rule, {'v': v, 'int': int})))
    return out


def analyse(key):
    """Every run of a shape: (variables, output shown), the different outputs, and the verdict of each option, checked
    against the options' stated verdicts and against 400 seeded runs of the real module."""
    src = program_of(key)
    sh = SHAPES[key]
    runs = []
    for calls, out, err in enumerate_runs(src):
        ok(err == '', (key, err))
        runs.append((var_values(key, calls), shown(out), [c for c, _ in calls]))
    listed, real = check_against_python(src)
    outs = [shown(o) for o in listed]
    verdicts = {}
    for letter, text, possible in sh['options']:
        verdicts[letter] = text in outs
        ok(verdicts[letter] == possible, (key, letter, text))
        ok(possible or letter in sh['why'], (key, letter, 'no reason'))
    return dict(src=src, runs=runs, outputs=outs, verdicts=verdicts)


if __name__ == '__main__':
    import ch16_flow as F
    for k in ('shape-loop', 'shape-count', 'shape-while', 'shape-prints', 'shape-step', 'shape-scaled'):
        listed, real = check_against_python(F.MORE[k])
        print(k, len(listed), 'outputs;', len(set(real)), 'seen in 400 seeded runs')
    for lab in ('sizes.py', 'Q10'):
        listed, real = check_against_python(F.block(lab))
        print(lab, len(listed), 'outputs;', len(set(real)), 'seen')
    for k in SHAPES:
        a = analyse(k)
        print(k, len(a['runs']), 'runs,', len(a['outputs']), 'outputs:', a['outputs'][:3])
    print(checks[0], 'checks')
