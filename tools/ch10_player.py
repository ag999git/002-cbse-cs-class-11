"""Chapter 10, O10 (QR 1010): "Watch the loop" and its test (2 Dec 2026; online plan ch10-online-plan-v4-1.md).

1. Export every flowchart of tools/ch10_flow.py (the chapter's programs and the questions' programs) to the page as
   JSON: boxes, where each box is on the picture, the program's lines, which lines each box is, the input kinds.
2. Write book/unit-2/010-ch10-loops/see-it-watch-the-loop.md.
3. Test: a Python walker (below) runs each flowchart box by box as the page must, and writes what the page must show
   (the rows, the trace table, the screen, the error); its screen is compared with the real program run by Python;
   then node runs ch10-loop.js on the same inputs (the examples, and random inputs for every program), and every box,
   line, "What happens", trace-table row, printed line and error must be the same.
Run from the repository root:  python tools/ch10_player.py"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch10_flow as F  # noqa: E402
from ch10_common import ROOT, checks, head, ok, write  # noqa: E402

JS = ROOT / 'book' / 'assets' / 'javascripts' / 'ch10-loop.js'
LIMIT = 3000


def shown(v):
    return f'"{v}"' if isinstance(v, str) else str(v)


WORD = re.compile(r'(?<![^\W])([A-Za-z_]\w*)(?!\w)')
WORD = re.compile(r'(?<![\w])([A-Za-z_]\w*)(?!\w)')


def sub(s, env):
    def one(m):
        name = m.group(1)
        if name not in env:
            return name
        v = env[name]
        t = shown(v)
        before = s[m.start() - 1] if m.start() > 0 else ' '
        neg = isinstance(v, (int, float)) and not isinstance(v, bool) and (v < 0 or str(v) == '-0.0')
        return f'({t})' if neg and not (before.isspace() or before == '(') else t
    return WORD.sub(one, s)


def convert(kind, s):
    """As the page converts one typed value: (value, None) or (None, error)."""
    t = s.strip()
    if kind == 'str':
        return s, None
    if kind == 'int':
        if re.fullmatch(r'[-+]?\d+(_\d+)*', t):
            return int(t.replace('_', '')), None
        return None, f"ValueError: invalid literal for int() with base 10: '{s}'"
    if re.fullmatch(r'[-+]?((\d+(_\d+)*)(\.(\d+(_\d+)*)?)?|\.\d+(_\d+)*)([eE][-+]?\d+(_\d+)*)?', t):
        return float(t.replace('_', '')), None
    return None, f"ValueError: could not convert string to float: '{s}'"


def visible(env):
    return [(k, v) for k, v in env.items() if not k.startswith('_')]


def walk(item, typed):
    """Box by box, as the page does: rows [(box, lines, what)], trace rows, screen lines, error or None."""
    al = item.algo
    stream, env, text, rows, iters, turns = list(typed), {}, '', [], [], {}
    n = 1
    for count in range(1, LIMIT + 2):
        if count > LIMIT:
            return rows, iters, lines_of(text), (f'Stopped after {LIMIT} boxes: this loop may never end (an infinite '
                                                 'loop). In IDLE you would press Ctrl+C.')
        x = al.node(n)
        before = dict(env)
        nxt = x.next
        try:
            if x.kind == 'start':
                what = 'begin'
            elif x.kind == 'stop':
                rows.append((x.num, [], 'end'))
                return rows, iters, lines_of(text), None
            elif x.kind == 'input':
                got = []
                for v in x.reads:
                    if not stream:
                        raise RuntimeError('EOFError: EOF when reading a line')
                    val, e = convert(item.kinds[v], stream.pop(0))
                    if e:
                        raise RuntimeError(e)
                    env[v] = val
                    got.append(f'{v} = {shown(val)}')
                what = ', '.join(got)
            elif x.kind == 'process':
                exec(x.do, {}, env)
                what = ', '.join(f'{k} = {shown(v)}' for k, v in env.items()
                                 if not k.startswith('_') and (k not in before or before[k] != v))
                t = x.text
                if '\n' not in t and t.count('=') == 1 and ',' not in t:
                    var, rhs = [p.strip() for p in t.split('=')]
                    rhs = sub(rhs, before)
                    what = f'{var} = {shown(env[var])}' if rhs.strip() == shown(env[var]) else f'{rhs} = {shown(env[var])}'
            elif x.kind == 'output':
                val = str(eval(x.show, {}, env))
                end = getattr(x, 'end', '\n')
                text += val + end
                what = 'prints ' + (val if val != '' else '(nothing)') + (', no new line' if end == '' else ', then a space' if end == ' ' else '')
            else:
                yes = bool(eval(x.test, {}, env))
                lead = 'An item left' if x.text == 'An item\nleft?' else sub(x.text.replace('\n', ' ').rstrip('?'), env)
                what = f"{lead}? {'Yes' if yes else 'No'}"
                nxt = x.yes if yes else x.no
        except RuntimeError as e:
            return rows, iters, lines_of(text), str(e)
        except Exception as e:  # noqa: BLE001
            return rows, iters, lines_of(text), f'{type(e).__name__}: {e}'
        rows.append((x.num, item.lines.get(x.num, []), what))
        h = getattr(x, 'head', None)
        if h:
            turns[h] = turns.get(h, 0) + 1
            iters.append((h, turns[h], ('Yes' if nxt == x.yes else 'No') if x.kind == 'decision' else '–',
                          [[k, shown(v)] for k, v in visible(env)]))
        n = nxt
    raise RuntimeError(item.key)


def lines_of(text):
    t = text.split('\n')
    if t and t[-1] == '':
        t.pop()
    return t


# ------------------------------------------------------------------ export and page
def export():
    data = {}
    for key, it in F.build().items():
        a, p = F.draw(it)
        x0, x1, y0, y1 = a.bounds
        wd, ht = x1 - x0, y1 - y0
        nodes, box = {}, {}
        for x in it.algo.nodes:
            cx, cy = x.at
            w, h = x.wh
            nd = dict(num=x.num, kind=x.kind, text=x.text, reads=x.reads, do=x.do, test=x.test, show=x.show,
                      next=x.next, yes=x.yes, no=x.no)
            if hasattr(x, 'end'):
                nd['end'] = x.end
            if getattr(x, 'head', None):
                nd['head'] = x.head
            nodes[str(x.num)] = nd
            box[str(x.num)] = [round((cx - w / 2 - 0.04 - x0) / wd * 100, 3), round((y1 - cy - h / 2 - 0.04) / ht * 100, 3),
                               round((w + 0.08) / wd * 100, 3), round((h + 0.08) / ht * 100, 3)]
        data[key] = dict(title=it.title, where=f'In the book: {it.where}.', img=f'../../../assets/images/ch10/{p.name}',
                         nodes=nodes, box=box, program=it.program.rstrip('\n').split('\n'), lines={str(k): v for k, v in it.lines.items()},
                         names=it.names(), kinds=it.kinds, example=it.examples[0], hint=it.hint)
        ok(F.verify(it) > 0)
    return data


def page(data):
    more = lambda k: k.startswith('m-')
    groups = [('Programs of the chapter', [k for k in data if F.ITEMS[k].section != 'Q' and not more(k)]),
              ('Questions and Check yourself', [k for k in data if F.ITEMS[k].section == 'Q']),
              ('More programs (online pages)', [k for k in data if more(k)])]
    opts = '\n'.join(f'<optgroup label="{g}">' + ''.join(f'<option value="{k}">{data[k]["title"]}</option>' for k in ks) + '</optgroup>'
                     for g, ks in groups)
    t = head('See it: watch the loop', 'See it, sections 10.2–10.9',
             'Choose a program, type its inputs and press Next step: the box that runs is framed on the flowchart, its '
             'line is marked in the program, and the trace table grows by one row each time a loop asks its test.')
    t += f'''<div class="ch09-branch" markdown="0">
<p><label>Program: <select id="lp-select">
{opts}
</select></label> <span id="lp-where" class="ch09-where"></span></p>
<p id="lp-inputs"></p>
<p><button id="lp-next" class="md-button md-button--primary">Next step</button>
<button id="lp-all" class="md-button">Run to the end</button>
<button id="lp-reset" class="md-button">Start again</button></p>
<p id="lp-message" aria-live="polite"></p>
<div class="ch09-grid">
<div id="lp-picture"></div>
<div>
<div id="lp-code"></div>
<p><b>Variables now:</b><br><span id="lp-vars"></span></p>
<p><b>On the screen:</b><br><span id="lp-output"></span></p>
</div>
</div>
<h3>The trace table</h3>
<div id="lp-trace"></div>
<h3>Every box, step by step</h3>
<div id="lp-table"></div>
</div>
<script id="lp-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {{   /* the site's scripts load after this page's text */
  Ch10.page(JSON.parse(document.getElementById('lp-data').textContent),
    {{select: 'lp-select', inputs: 'lp-inputs', picture: 'lp-picture', code: 'lp-code', message: 'lp-message',
     table: 'lp-table', trace: 'lp-trace', vars: 'lp-vars', output: 'lp-output', next: 'lp-next', all: 'lp-all',
     reset: 'lp-reset', where: 'lp-where'}});
}});
</script>

## How to use it

1. Choose a program. Its usual inputs are typed for you, **in the order the program reads them**, separated by
   commas; change them if you like.
2. Press **Next step** again and again. The **framed** box runs next, and its line in the program is marked in orange.
3. Watch **the trace table**: a new row each time a loop asks its test (for `while True:`, each time its body starts
   again), with every variable at that moment. The last row of a loop says **No**: that is how the loop ends.
4. **Run to the end** does every step at once; **Start again** goes back to Start with the inputs in the box.

A `for` loop over a range is drawn in its `while` form, as section 10.6 teaches: the start (`i = 1`), the test
(`i ≤ n?`) and the update (`i = i + 1`). A `for` over a string is drawn as in section 10.5: take the items, an item
left?, the next item.

The inputs are converted as the program converts them: a value read with `int(input())` must be a whole number, or the
program stops with the same `ValueError` as Python. If the program wants more inputs than you typed, it stops with
Python's `EOFError`.

## Things to try

- **day.py** with `0` alone: the test is false at the start, the body runs **0 times**, and the trace table has one row.
- **factorial.py** with `0`: `fact` stays 1, which is right (0! = 1).
- **extremes.py** with `3, -5, -2, -9`: starting `big` at 0 would have been wrong.
- **prime.py** with `91`: the loop stops at `d = 7` by `break`; with `97` it runs until `d × d` passes 97.
- **Pattern 3**: two loops in the trace table, the inner one ended by `break` each time.
- **calculator.py** with `3, 4, 6, 4, 9, 0, 5`: the menu comes back after every choice.
- **Check yourself 10.9 (1)** with `0`: the digit counter says 0 digits, which is wrong.

*Every flowchart on this page was checked: run on its examples, its screen compared with the real program run by
Python, and the page's own program tested against Python on {{n}} runs.*
'''
    return t


# ------------------------------------------------------------------ test
def variants(it, R):
    """Random inputs: each typed value replaced by another of its kind; 0 and negative values (the ends of input
    loops) are kept, so the loops still end."""
    out = []
    for ex in it.examples:
        for _ in range(25):
            v = []
            for s in ex:
                if s in ('0',) or s.startswith('-') or R.random() < 0.15:
                    v.append(s)
                elif re.fullmatch(r'\d+', s):
                    v.append(str(R.randint(0, 12) if int(s) <= 12 else R.randint(1, 3000)))
                elif re.fullmatch(r'\d+\.\d+', s):
                    v.append(f'{R.uniform(0, 2000):.1f}')
                else:
                    v.append(s)
            if R.random() < 0.1 and v:
                v = v[:-1]                      # one input too few: EOFError on both sides
            out.append(v)
    return out


def test(data):
    R = random.Random(10)
    jobs, py_runs = [], 0
    for key, it in F.build().items():
        streams = [list(e) for e in it.examples] + variants(it, R)
        if it.names():
            streams += [['2.5'] + list(it.examples[0][1:]), ['seven'] + list(it.examples[0][1:])]
        for typed in streams:
            rows, iters, out, err = walk(it, typed)
            if err is None:
                want = F.run_py(it, typed)
                ok(out == lines_of(want), (key, typed, out, want))
                py_runs += 1
            jobs.append({'key': key, 'typed': typed,
                         'want': {'rows': [[b, l, w] for b, l, w in rows], 'iters': [[h, t, s, v] for h, t, s, v in iters],
                                  'out': out, 'error': err}})
    runner = r'''
const Ch10 = require(process.argv[2]);
const data = JSON.parse(require('fs').readFileSync(process.argv[3], 'utf8'));
const jobs = JSON.parse(require('fs').readFileSync(process.argv[4], 'utf8'));
let bad = 0;
for (const j of jobs) {
  const m = Ch10.start(data[j.key], j.typed).machine.runAll();
  const rows = m.rows.map(x => [x.box, x.lines, x.what]);
  const iters = m.iters.map(x => [x.head, x.turn, x.test, x.vars]);
  const good = JSON.stringify(rows) === JSON.stringify(j.want.rows) && JSON.stringify(iters) === JSON.stringify(j.want.iters)
         && JSON.stringify(m.out) === JSON.stringify(j.want.out) && (m.error || null) === (j.want.error || null);
  if (!good) { bad++; if (bad < 4) console.log(JSON.stringify({key: j.key, typed: j.typed, err: m.error, out: m.out, want_err: j.want.error, want_out: j.want.out,
                 r: rows.slice(0, 40), w: j.want.rows.slice(0, 40)})); }
}
console.log(JSON.stringify({jobs: jobs.length, bad}));
'''
    tmp = Path(__file__).resolve().parent / '__pycache__'
    tmp.mkdir(exist_ok=True)
    (tmp / 'ch10_runner.js').write_text(runner, encoding='utf-8')
    (tmp / 'ch10_data.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    (tmp / 'ch10_jobs.json').write_text(json.dumps(jobs, ensure_ascii=False), encoding='utf-8')
    r = subprocess.run(['node', str(tmp / 'ch10_runner.js'), str(JS), str(tmp / 'ch10_data.json'), str(tmp / 'ch10_jobs.json')],
                       capture_output=True, text=True, encoding='utf-8')
    print(r.stdout[-6000:], r.stderr[-2000:])
    res = json.loads(r.stdout.strip().split('\n')[-1])
    ok(res['bad'] == 0, res)
    return res, py_runs


if __name__ == '__main__':
    d = export()
    res, py_runs = test(d)
    write('see-it-watch-the-loop.md', page(d).replace('{n}', f'{res["jobs"]:,}'), foot=False)
    print(res, py_runs, 'runs compared with Python;', checks[0], 'checks')
