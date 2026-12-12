"""Test book/assets/javascripts/ch03-logic.js against the book's own tool, 50-tools/boolean_lib.py (10 Dec 2026).
Random expressions, written in every way the book allows (· * . or letters side by side for AND, + OR, ⊕ XOR, primes
on letters and brackets, 0 and 1, lowercase), are read by both; the JavaScript must give the same expression back
(show), the same step columns, and the same value in every row; the Venn regions and the gate rules are checked too.
Then strings that are not expressions must be refused by the JavaScript.
Run from the repository:  py -3.12 tools/ch03_js_test.py"""
import itertools
import json
import random
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO.parent.parent / '50-tools'))
import boolean_lib as bl  # noqa: E402

JS = REPO / 'book' / 'assets' / 'javascripts' / 'ch03-logic.js'
rnd = random.Random(3)


def gen(depth, letters):
    """A random expression as text, in a random one of the book's spellings."""
    r = rnd.random()
    if depth == 0 or r < 0.25:
        x = rnd.choice(letters + ['0', '1'] if rnd.random() < 0.1 else letters)
        if rnd.random() < 0.15:
            x = x.lower()
        return x + "'" * (rnd.random() < 0.3) + "'" * (rnd.random() < 0.05)
    op = rnd.choice(['+', '·', '*', '.', '', '⊕', '+', '·'])
    parts = [gen(depth - 1, letters) for _ in range(rnd.choice([2, 2, 3]))]
    if op == '':
        parts = ['(' + p + ')' if any(c in p for c in '+⊕') else p for p in parts]
    sep = {'+': ' + ', '⊕': ' ⊕ ', '·': '·', '*': ' * ', '.': '.', '': ''}[op]
    if op in ('·', '*', '.'):
        parts = ['(' + p + ')' if any(c in p for c in '+⊕') else p for p in parts]
    t = sep.join(parts)
    if rnd.random() < 0.3:
        t = '(' + t + ")" + ("'" if rnd.random() < 0.6 else '')
    return t


def expected(s):
    e = bl.parse(s)
    vs = sorted(bl.names(e))
    st = [bl.parse(x) for x in bl.steps(e)]
    rows = []
    for c in itertools.product((0, 1), repeat=len(vs)):
        env = dict(zip(vs, c))
        rows.append({'inputs': list(c), 'values': [bl.ev(x, env) for x in st] if st else [bl.ev(e, env)],
                     'out': bl.ev(e, env)})
    venn = None
    if set(vs) <= {'A', 'B'}:
        venn = [bl.ev(e, {'A': a, 'B': b}) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))]
    return {'s': s, 'show': bl.show(e), 'letters': vs, 'columns': bl.steps(e) or [bl.show(e)], 'rows': rows,
            'venn': venn}


cases, seen = [], set()
while len(cases) < 3000:
    letters = rnd.choice([['A', 'B'], ['A', 'B', 'C'], ['A', 'B', 'C', 'D'], ['P', 'Q', 'R']])
    s = gen(rnd.choice([1, 2, 3]), letters)
    try:
        e = bl.parse(s)
    except Exception:
        continue
    if len(bl.names(e)) > 5 or s in seen:
        continue
    seen.add(s)
    cases.append(expected(s))
# the book's own expressions
for s in ["(A·B + C')'", "A + B'C", "(A + B)(A' + C)", "AB + A'C + BC", "(X + Y)'·Z", "D·B + K", "(F + P)·L'",
          "T'·W + S", "A ⊕ B ⊕ C", "(A ⊕ B)'", "A''", "1 + A", "A·0", "A", "(A)'", "((A·B)')'"]:
    cases.append(expected(s))

bad = ['', 'A +', '+ A', 'A & B', '(A + B', 'A + B)', "'A", 'A + + B', '()', 'A ⊕', 'A = B', '2A', 'A·', '·A']

test = r"""
const L = require(process.argv[2]);
const data = JSON.parse(require('fs').readFileSync(0, 'utf8'));
let fails = 0, n = 0;
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
for (const c of data.cases) {
  n++;
  let t;
  try { t = L.table(c.s); } catch (e) { fails++; console.log('REFUSED', c.s, e.message); continue; }
  if (t.expr !== c.show || !eq(t.letters, c.letters) || !eq(t.columns, c.columns) || !eq(t.rows, c.rows)) {
    fails++; if (fails < 10) console.log('DIFF', c.s, JSON.stringify(t).slice(0, 300), '|', c.show, c.columns);
  }
  if (c.venn) { n++; if (!eq(L.vennRegions(c.s), c.venn)) { fails++; console.log('VENN', c.s); } }
  if (L.show(L.parse(c.show)) !== c.show) { fails++; console.log('ROUND', c.s); }
}
for (const s of data.bad) {
  n++;
  try { L.parse(s); fails++; console.log('ACCEPTED', JSON.stringify(s)); } catch (e) {
    if (!e.message || e.message.length < 10) { fails++; console.log('NO MESSAGE', s); }
  }
}
// gates against their expressions
for (const g of Object.keys(L.GATES)) for (const k of (g === 'NOT' ? [1] : [2, 3])) {
  const ex = L.gateExpr(g, k), letters = 'ABC'.slice(0, k).split('');
  const col = L.column(ex, letters), byRule = L.combos(k).map(c => L.GATES[g].fn(c));
  n++; if (!eq(col, byRule)) { fails++; console.log('GATE', g, k, col, byRule); }
}
// typed columns
n++; if (!eq(L.readColumn('0, 1 1;1', 4), [0, 1, 1, 1])) { fails++; console.log('READCOL'); }
for (const s of ['012', '011', '0a11']) { n++; try { L.readColumn(s, 4); fails++; console.log('READCOL accepted', s); } catch (e) {} }
console.log(JSON.stringify({ n: n, fails: fails }));
"""
tmp = REPO / 'tools' / '_ch03_js_test.js'
tmp.write_text(test, encoding='utf-8')
try:
    out = subprocess.run(['node', str(tmp), str(JS)], input=json.dumps({'cases': cases, 'bad': bad}),
                         capture_output=True, text=True, encoding='utf-8')
finally:
    tmp.unlink()
print(out.stdout[-3000:], out.stderr[-2000:])
res = json.loads(out.stdout.strip().splitlines()[-1])
# Python must refuse the bad strings too (or at least not read them as something else silently), except those its
# tokenizer skips (it drops unknown characters): listed so that the difference is known
py_refuses = []
for s in bad:
    try:
        bl.parse(s)
    except Exception:
        py_refuses.append(s)
print(len(cases), 'expressions;', res['n'], 'checks,', res['fails'], 'failures; boolean_lib also refuses',
      len(py_refuses), 'of', len(bad), 'bad strings (it skips unknown characters such as & and =)')
sys.exit(1 if res['fails'] else 0)
