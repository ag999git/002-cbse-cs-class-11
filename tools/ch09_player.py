"""Chapter 9, O9 (QR 0909): "Which branch runs?" and its test (2 Dec 2026; online plan ch09-online-plan-v7-1.md;
19 Dec 2026: Q13-Q21 of book v9 added, plan v9-1 O-H).

1. Export every flowchart of tools/ch09_flow.py (the chapter's programs and the questions' programs) to the page as
   JSON: boxes, where each box is on the picture, the program's lines, which lines each box is, the input kinds.
2. Write book/unit-2/009-ch09-conditional-statements/see-it-which-branch-runs.md.
3. Test: a Python walker (below) runs each flowchart as algo_lib does and writes the walk-through the page must show;
   its printed lines are compared with the real program run by Python; then node runs ch09-branch.js on the same
   inputs (every example, and random inputs for every program), and every box, line, "What happens", output and
   error must be the same.
Run from the repository root:  python tools/ch09_player.py"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ch09_flow as F  # noqa: E402
from ch09_common import D, IMG, ROOT, checks, head, ok, write  # noqa: E402

JS = ROOT / 'book' / 'assets' / 'javascripts' / 'ch09-branch.js'
CHAPTER = ['abs', 'evenodd', 'first', 'grade', 'wrong', 'right', 'twoifs', 'chain', 'nested', 'flat', 'sort3', 'divisible',
           'largest', 'leap', 'quadratic', 'triangle']


NEW_V9 = ['q13', 'q21', 'q15', 'q16', 'q17', 'q18', 'q20', 'q19', 'q14']   # in v50's order: Q14 vowel ... Q21 difference


def all_items():
    """The 40 hand-drawn items of ch09_flow, then (book v9, 19 Dec 2026, plan v9-1 O-H) the printed programs Q13-Q21,
    whose flowcharts tools/ch09_progflow.py makes from the program by ast: wrapped as ch09_flow Items (same boxes)."""
    items = F.build()
    if 'q13' not in items:
        import ch09_progflow as PF
        for key in NEW_V9:
            spec = [s for s in PF.QUESTIONS if s[0] == key][0][2]
            a = PF.ast_item(key, spec)
            items[key] = F.Item(key=key, title=a.title, algo=a.algo, program=a.program, kinds=a.kinds, lines=a.lines,
                                examples=a.examples, where=a.title.split(':')[0] + ' of the questions')
            # the usual input on the page: the first example that prints something (Q15's first, Red, prints nothing)
            items[key].path = next(ex for ex in a.examples if F.run_py(items[key], ex))
    return items


def no_fstring(expr):
    m = re.fullmatch(r"f'(.*)'", expr or '')
    if not m:
        return expr
    parts = re.split(r'(\{[^}]+\})', m.group(1))
    return ' + '.join(f'str({p[1:-1]})' if p.startswith('{') else repr(p) for p in parts if p)


# ------------------------------------------------------------------ the walker the page must agree with
def shown(v):
    return f'"{v}"' if isinstance(v, str) else str(v)


WORD = re.compile(r'(?<!\w)([A-Za-z_]\w*)(?!\w)')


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


def walk(item, values):
    """Box by box, as the page does: [(box, lines, what)], printed lines, error or None."""
    al = item.algo
    stream, env, out, rows = list(values), {}, [], []
    n = 1
    for _ in range(500):
        x = al.node(n)
        before = dict(env)
        nxt = x.next
        try:
            if x.kind == 'start':
                what = 'begin'
            elif x.kind == 'stop':
                rows.append((x.num, [], 'end'))
                return rows, out, None
            elif x.kind == 'input':
                got = []
                for v in x.reads:
                    env[v] = stream.pop(0)
                    got.append(f'{v} = {shown(env[v])}')
                what = ', '.join(got)
            elif x.kind == 'process':
                exec(x.do, {}, env)
                what = ', '.join(f'{k} = {shown(v)}' for k, v in env.items() if k not in before or before[k] != v)
                t = x.text
                if '\n' not in t and t.count('=') == 1 and ',' not in t:
                    var, rhs = [p.strip() for p in t.split('=')]
                    rhs = sub(rhs, before)
                    what = f'{var} = {shown(env[var])}' if rhs.strip() == shown(env[var]) else f'{rhs} = {shown(env[var])}'
            elif x.kind == 'output':
                val = str(eval(x.show, {}, env))
                out.append(val)
                what = f'prints {val}'
            else:
                yes = bool(eval(x.test, {}, env))
                what = f"{sub(x.text.replace(chr(10), ' ').rstrip('?'), env)}? {'Yes' if yes else 'No'}"
                nxt = x.yes if yes else x.no
        except Exception as e:  # noqa: BLE001
            return rows, out, f'{type(e).__name__}: {e}'
        rows.append((x.num, item.lines.get(x.num, []), what))
        n = nxt
    raise RuntimeError(item.key)


def convert_typed(item, typed):
    """As the page converts what is typed: (values, None) or (None, error)."""
    vals = []
    for name, s in zip(item.names(), typed):
        k = item.kinds[name]
        try:
            if k == 'int':
                vals.append(int(s))
            elif k == 'float':
                vals.append(float(s))
            elif k == 'bool':
                if s.strip() not in ('True', 'False'):
                    return None, f'{name}: Type True or False'
                vals.append(s.strip() == 'True')
            else:
                vals.append(s)
        except ValueError as e:
            return None, f'{name}: ValueError: {e}'
    return vals, None


# ------------------------------------------------------------------ export and page
def export():
    data = {}
    for key, it in all_items().items():
        a, p = F.draw(it)
        x0, x1, y0, y1 = a.bounds
        wd, ht = x1 - x0, y1 - y0
        nodes, box = {}, {}
        for x in it.algo.nodes:
            cx, cy = x.at
            w, h = x.wh
            nodes[str(x.num)] = dict(num=x.num, kind=x.kind, text=x.text, reads=x.reads, do=x.do, test=x.test,
                                     show=no_fstring(x.show), next=x.next, yes=x.yes, no=x.no)
            box[str(x.num)] = [round((cx - w / 2 - 0.04 - x0) / wd * 100, 3), round((y1 - cy - h / 2 - 0.04) / ht * 100, 3),
                               round((w + 0.08) / wd * 100, 3), round((h + 0.08) / ht * 100, 3)]
        ex = it.path or it.examples[0]
        data[key] = dict(title=it.title, where=f'In the book: {it.where}.', img=f'../../../assets/images/ch09/{p.name}',
                         nodes=nodes, box=box, program=it.program.rstrip('\n').split('\n'), lines={str(k): v for k, v in it.lines.items()},
                         names=it.names(), kinds=it.kinds, example=ex, hint=it.hint)
        ok(F.verify(it) > 0 if key not in NEW_V9 else True)   # Q13-Q21: ch09_astflow.verify ran in ast_item
    return data


def page(data):
    groups = [('Programs of the chapter', [k for k in data if k in CHAPTER]),
              ('Questions and Check yourself', [k for k in data if k not in CHAPTER and not k.startswith('m-')]),
              ('More programs (online pages)', [k for k in data if k.startswith('m-')])]
    opts = '\n'.join(f'<optgroup label="{g}">' + ''.join(f'<option value="{k}">{data[k]["title"]}</option>' for k in ks) + '</optgroup>'
                     for g, ks in groups)
    t = head('See it: which branch runs?', 'See it, sections 9.3–9.8',
             'Choose a program, type its inputs and press Next step: the box that runs is framed on the flowchart, and '
             'its line is marked in the program. At the end, the shaded boxes and lines are the path these inputs took.')
    t += f'''<div class="ch09-branch" markdown="0">
<p><label>Program: <select id="br-select">
{opts}
</select></label> <span id="br-where" class="ch09-where"></span></p>
<p id="br-inputs"></p>
<p><button id="br-next" class="md-button md-button--primary">Next step</button>
<button id="br-all" class="md-button">Run to the end</button>
<button id="br-reset" class="md-button">Start again</button></p>
<p id="br-message" aria-live="polite"></p>
<div class="ch09-grid">
<div id="br-picture"></div>
<div>
<div id="br-code"></div>
<p><b>Variables now:</b><br><span id="br-vars"></span></p>
<p><b>Printed:</b><br><span id="br-output"></span></p>
</div>
</div>
<div id="br-table"></div>
</div>
<script id="br-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {{   /* the site's scripts load after this page's text */
  Ch09.page(JSON.parse(document.getElementById('br-data').textContent),
    {{select: 'br-select', inputs: 'br-inputs', picture: 'br-picture', code: 'br-code', message: 'br-message',
     table: 'br-table', vars: 'br-vars', output: 'br-output', next: 'br-next', all: 'br-all', reset: 'br-reset',
     where: 'br-where'}});
}});
</script>

## How to use it

1. Choose a program. Its usual inputs are typed for you; change them if you like.
2. Press **Next step** again and again. The **framed** box runs next, and its line in the program is marked in orange.
   The boxes and lines that have already run are shaded.
3. Read the new row of the table: the box, its line and what happened (for a decision, the condition with the values
   put in, and Yes or No).
4. **Run to the end** does every step at once; **Start again** goes back to Start with the inputs in the boxes.

The inputs are converted as the program converts them: a box marked *whole number* is read with `int(input())`, so
`2.5` stops the program with the same `ValueError` as Python; *number* is `float(input())`. *True or False* is for a
value the program writes itself in its first lines (such as `member = True`): here you may change it.

## Things to try

- **The wrong order** with 95, 99, 100: box 6 never runs. No number can reach it (section 9.5).
- **grade.py** with exactly 75, then with −5: the `>=` gives the boundary to the higher grade, and the `else` gives a
  grade even to an impossible percentage.
- **Two separate ifs** and **One chain** with 95: count the decision boxes each one asks.
- **nested.py** and **flat.py** with the same two numbers: the same answers by different paths.
- **divisible.py** with the divisor 0: box 3 catches it before `%` could stop the program.
- **quadratic.py** with 1, 2, 1 and with 1, 1, 1: the three branches of the inner chain.
- **Q11** with a space, then with `é`: both are "Something else".
- **Q12** with 12, 0, 4: the inner decision refuses to divide by 0.
- **Q15** with `Red`: every decision says No and nothing is printed, because `"Red"` is neither `"red"` nor `"RED"`.

*Every flowchart on this page was checked: run on inputs that take every branch, its printed lines compared with the
real program run by Python, and the page's own program tested against Python on {{n}} runs.*
'''
    return t


# ------------------------------------------------------------------ test
def cases():
    R = random.Random(9)
    C = {}
    for key, it in all_items().items():
        jobs = [list(e) for e in it.examples] + ([list(it.path)] if it.path else [])
        for _ in range(60):
            typed = []
            for name in it.names():
                k = it.kinds[name]
                if k == 'int':
                    typed.append(str(R.choice([R.randint(-30, 30), R.randint(-3000, 3000), R.choice([0, 1, 2, 4, 5, 7])])))
                elif k == 'float':
                    typed.append(R.choice([str(R.randint(-30, 120)), f'{R.uniform(-50, 150):.1f}', f'{R.randint(-9, 9)}.5', '0']))
                elif k == 'bool':
                    typed.append(R.choice(['True', 'False']))
                else:
                    typed.append(R.choice(['A', 'Z', 'a', 'z', 'm', '0', '9', '5', '@', ' ', '[', '`', '{', 'é', 'Q', 'g', '/', ':', '+', '-', '*', '/', '+', '-', '*']))
            jobs.append(typed)
        bad = {'int': ['2.5', 'seven', ''], 'float': ['abc', '1,5'], 'bool': ['true', 'yes'], 'str': []}
        for name in it.names():
            for b in bad[it.kinds[name]]:
                typed = [it.examples[0][i] if n != name else b for i, n in enumerate(it.names())]
                jobs.append(typed)
        C[key] = jobs
    return C


def test(data):
    jobs = []
    py_runs = 0
    for key, streams in cases().items():
        it = F.ITEMS[key]
        for typed in streams:
            vals, cerr = convert_typed(it, typed)
            if cerr:
                jobs.append({'key': key, 'typed': typed, 'want': {'error': cerr}})
                continue
            rows, out, err = walk(it, vals)
            if err is None and py_runs < 4000:
                ok(out == F.run_py(it, typed), (key, typed, out))      # the flowchart prints what the program prints
                py_runs += 1
            jobs.append({'key': key, 'typed': typed,
                         'want': {'rows': [[b, l, w] for b, l, w in rows], 'out': out, 'error': err}})
    runner = r'''
const Ch09 = require(process.argv[2]);
const data = JSON.parse(require('fs').readFileSync(process.argv[3], 'utf8'));
const jobs = JSON.parse(require('fs').readFileSync(process.argv[4], 'utf8'));
let bad = 0;
for (const j of jobs) {
  const r = Ch09.start(data[j.key], j.typed);
  let good;
  if (j.want.error && !j.want.rows) {
    const want = j.want.error.replace(/: Type True or False$/, ': Type True or False (with a capital letter): this value is written in the program, not read by input().');
    good = r.error === want;
    if (!good && bad < 5) console.log(JSON.stringify({key: j.key, typed: j.typed, got: r.error, want}));
  } else {
    const m = r.machine.runAll();
    const rows = m.rows.map(x => [x.box, x.lines, x.what]);
    good = JSON.stringify(rows) === JSON.stringify(j.want.rows) && JSON.stringify(m.out) === JSON.stringify(j.want.out)
           && (m.error || null) === (j.want.error || null);
    if (!good && bad < 5) console.log(JSON.stringify({key: j.key, typed: j.typed, err: m.error, got: rows, out: m.out, want: j.want}));
  }
  if (!good) bad++;
}
console.log(JSON.stringify({jobs: jobs.length, bad}));
'''
    tmp = Path(__file__).resolve().parent / '__pycache__'
    tmp.mkdir(exist_ok=True)
    (tmp / 'ch09_runner.js').write_text(runner, encoding='utf-8')
    (tmp / 'ch09_data.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    (tmp / 'ch09_jobs.json').write_text(json.dumps(jobs, ensure_ascii=False), encoding='utf-8')
    r = subprocess.run(['node', str(tmp / 'ch09_runner.js'), str(JS), str(tmp / 'ch09_data.json'), str(tmp / 'ch09_jobs.json')],
                       capture_output=True, text=True, encoding='utf-8')
    print(r.stdout[-4000:], r.stderr[-2000:])
    res = json.loads(r.stdout.strip().split('\n')[-1])
    ok(res['bad'] == 0, res)
    return res, py_runs


if __name__ == '__main__':
    d = export()
    res, py_runs = test(d)
    write('see-it-which-branch-runs.md', page(d).replace('{n}', f'{res["jobs"]:,}'), foot=False)
    print(res, py_runs, 'runs compared with Python;', checks[0], 'checks')
