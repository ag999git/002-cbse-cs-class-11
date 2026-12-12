// node tools/ch03_page_test.js   (10 Dec 2026)
// The five See-it pages of Chapter 3, run against a small fake page, every button pressed:
//  switches and rows: add to four switches and back, every row shown, 2, 4, 8, 16 rows; count 0000 to 1111 and round;
//  gate player: every gate, two and three inputs, every combination of inputs reached by pressing the input buttons,
//    the output and the lit row equal to the gate's column (worked out from its expression by the expression reader);
//  staircase: every combination of two and of three switches, the light equal to the parity of the switches up;
//  truth-table maker: the book's expressions made column by column to the end, a right column checked as all right,
//    a column with one row changed checked as one row wrong, bad input refused with a message;
//  De Morgan Venn: the five steps forward and back, the six pairs (four equal, two not), and an expression with C
//    refused. The script must not use fetch, XMLHttpRequest, sendBeacon or storage.
const fs = require('fs');
const path = require('path');
const JS = path.resolve('book/assets/javascripts/ch03-logic.js');
const L = require(JS);
const D = 'book/unit-1/003-ch03-boolean-logic/';
let bad = 0, n = 0;
function check(cond, ...a) { n++; if (!cond) { if (bad < 20) console.log('FAIL', ...a); bad++; } }

function fakeDoc(prefix, ids, md) {
  for (const id of ids) check(md.includes(`id="${prefix}-${id}"`), 'page has no element', prefix, id);
  const els = {};
  return { els, getElementById(id) {
    return els[id] || (els[id] = { id, value: '', innerHTML: '', textContent: '', disabled: false, src: '', alt: '' });
  } };
}
const rowsIn = (html) => (html.match(/<tr/g) || []).length - 1;
const onRow = (html) => {
  const trs = html.split('<tr').slice(2);
  return trs.findIndex((t) => t.startsWith(' class="ch03-on'));
};

// ---------------------------------------------------------------- switches and rows
{
  const md = fs.readFileSync(D + 'see-it-switches-and-rows.md', 'utf8');
  const doc = fakeDoc('sw31', ['add', 'remove', 'next', 'all', 'switches', 'say', 'table', 'up', 'reset', 'count'], md);
  const $ = (id) => doc.getElementById('sw31-' + id);
  let s = L.switchRows('sw31', doc);
  check(s.n === 1 && s.total === 2 && rowsIn($('table').innerHTML) === 2, 'one switch', s);
  for (let k = 2; k <= 4; k++) {
    s = $('add').onclick();
    check(s.n === k && s.total === 2 ** k && s.shown === 1, 'add', k, s);
    for (let r = 2; r <= 2 ** k; r++) { s = $('next').onclick(); check(s.shown === r && rowsIn($('table').innerHTML) === r, 'next', k, r); }
    check($('next').disabled && $('all').disabled, 'buttons off when full', k);
  }
  check($('add').disabled, 'no fifth switch');
  s = $('remove').onclick(); check(s.n === 3 && s.shown === 8, 'remove', s);
  s = $('add').onclick(); s = $('all').onclick(); check(s.shown === 16 && $('say').innerHTML.includes('= 16 rows'), 'all rows');
  const tb = $('table').innerHTML;
  check(tb.includes('<td>1</td><td>1</td><td>1</td><td>1</td>') && tb.includes('<td>0</td><td>0</td><td>0</td><td>0</td>'), 'rows 0000 and 1111');
  for (let k = 1; k <= 16; k++) {
    const bits = $('up').onclick();
    check(bits === k.toString(2).padStart(4, '0').slice(-4) || (k === 16 && bits === '0000'), 'count', k, bits);
  }
  $('up').onclick(); check($('reset').onclick() === '0000', 'reset');
}

// ---------------------------------------------------------------- gate player
{
  const md = fs.readFileSync(D + 'see-it-gate-player.md', 'utf8');
  const doc = fakeDoc('gp32', ['gate', 'n', 'inputs', 'out', 'rule', 'table'], md);
  const $ = (id) => doc.getElementById('gp32-' + id);
  let st = L.gatePlayer('gp32', doc);
  check(st.gate === 'AND' && st.out === 0, 'start', st);
  for (const g of Object.keys(L.GATES)) {
    for (const k of (g === 'NOT' ? [1] : [2, 3])) {
      $('gate').value = g; st = $('gate').onchange();
      if (g !== 'NOT') { $('n').value = String(k); st = $('n').onchange(); }
      check($('n').disabled === (g === 'NOT'), 'inputs menu', g);
      const letters = 'ABC'.slice(0, k).split('');
      const colm = L.column(L.gateExpr(g, k), letters);
      for (let r = 0; r < 2 ** k; r++) {
        const want = r.toString(2).padStart(k, '0').split('').map(Number);
        for (let i = 0; i < k; i++) if (st.inputs[i] !== want[i]) st = doc.getElementById('gp32-in' + i).onclick();
        check(st.inputs.join('') === want.join(''), 'inputs', g, k, r);
        check(st.out === colm[r], 'output', g, k, r, st.out, colm[r]);
        check(st.row === r && onRow($('table').innerHTML) === r, 'lit row', g, k, r);
        check(rowsIn($('table').innerHTML) === 2 ** k, 'rows', g, k);
        check($('out').innerHTML.includes('<b>' + colm[r] + '</b>'), 'lamp text', g, k, r);
      }
      // back to all 0s for the next gate
      for (let i = 0; i < k; i++) if (st.inputs[i]) st = doc.getElementById('gp32-in' + i).onclick();
    }
  }
}

// ---------------------------------------------------------------- staircase
{
  const md = fs.readFileSync(D + 'see-it-staircase-switches.md', 'utf8');
  const doc = fakeDoc('st34', ['switches', 'light', 'middle', 'table'], md);
  const $ = (id) => doc.getElementById('st34-' + id);
  let st = L.staircase('st34', doc);
  for (const k of [2, 3]) {
    if (k === 3) { st = $('middle').onclick(); check($('middle').textContent.startsWith('Take'), 'middle label'); }
    for (let r = 0; r < 2 ** k; r++) {
      const want = r.toString(2).padStart(k, '0').split('').map(Number);
      for (let i = 0; i < k; i++) if (st.switches[i] !== want[i]) st = doc.getElementById('st34-s' + i).onclick();
      const parity = want.reduce((a, b) => a + b, 0) % 2;
      check(st.light === parity, 'light', k, r);
      check(onRow($('table').innerHTML) === r, 'staircase row', k, r);
      check($('light').innerHTML.includes(parity ? 'an odd' : 'an even'), 'odd or even', k, r);
    }
  }
  st = $('middle').onclick(); check(st.switches.length === 2 && st.light === 0, 'middle away', st);
}

// ---------------------------------------------------------------- truth-table maker
{
  const md = fs.readFileSync(D + 'see-it-truth-table-maker.md', 'utf8');
  const doc = fakeDoc('tm35', ['expr', 'make', 'error', 'next', 'all', 'say', 'table', 'mine', 'check', 'check-say'], md);
  const $ = (id) => doc.getElementById('tm35-' + id);
  $('expr').value = "(A·B + C')'";
  L.tableMaker('tm35', doc);
  for (const ex of ["(A·B + C')'", "A + B'C", "(A + B)(A' + C)", "A·B + A'·C + B·C", "T'·W + S", 'A ⊕ B ⊕ C',
                    "a*b + c'", 'A ^ B', "p.q + r'"]) {
    $('expr').value = ex;
    let s = $('make').onclick();
    const t = L.table(ex);
    check(s && s.cols === 0 && s.total === t.columns.length && $('error').textContent === '', 'make', ex);
    for (let c = 1; c <= t.columns.length; c++) { s = $('next').onclick(); check(s.cols === c, 'next column', ex, c); }
    check($('next').disabled && $('say').innerHTML.startsWith('Done'), 'done', ex);
    const right = t.rows.map((r) => r.out).join(', ');
    $('mine').value = right;
    check($('check').onclick() === 0 && $('check-say').innerHTML.includes('All'), 'right column', ex);
    const wrong = t.rows.map((r, i) => (i === 1 ? 1 - r.out : r.out)).join('');
    $('mine').value = wrong;
    check($('check').onclick() === 1 && (($('table').innerHTML.match(/ch03-bad/g) || []).length === 1), 'one wrong row', ex);
    $('mine').value = '01';
    check($('check').onclick() === null && $('check-say').textContent.includes('rows'), 'too few values', ex);
  }
  for (const badx of ['A &', '(A + B', 'A + + B', '', 'ABCDEF']) {
    $('expr').value = badx;
    check($('make').onclick() === null && $('error').textContent.length > 10, 'refused', badx);
  }
}

// ---------------------------------------------------------------- De Morgan Venn
{
  const md = fs.readFileSync(D + 'see-it-de-morgan-venn.md', 'utf8');
  const data = JSON.parse(/<script id="vn36-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
  const doc = fakeDoc('vn36', ['pic', 'cap', 'prev', 'nextstep', 'eL', 'eR', 'cL', 'cR', 'rL', 'rR', 'errL', 'errR',
                               'compare', 'verdict'], md);
  const $ = (id) => doc.getElementById('vn36-' + id);
  $('eL').value = "(A + B)'"; $('eR').value = "A'·B'";
  check(L.vennPage('vn36', data, doc) === true, 'first law shaded the same');
  check($('prev').disabled && $('pic').src.endsWith(data.steps[0].img), 'step 1');
  for (let k = 1; k < data.steps.length; k++) {
    check($('nextstep').onclick() === k && $('pic').src.endsWith(data.steps[k].img), 'step', k + 1);
    check(fs.existsSync(path.resolve('book/assets/images/ch03/' + data.steps[k].img)), 'picture file', k);
  }
  check($('nextstep').disabled && $('nextstep').onclick() === data.steps.length - 1, 'last step');
  check($('prev').onclick() === data.steps.length - 2, 'back one');
  data.pairs.forEach((p, i) => {
    const same = doc.getElementById('vn36-pair' + i).onclick();
    check(same === !(i === 2 || i === 3), 'pair', p, same);
    check(md.includes(`id="vn36-pair${i}"`), 'pair button', i);
  });
  $('eL').value = 'A·C';
  check($('compare').onclick() === null && $('errL').textContent.includes('only A and B'), 'C refused');
  $('eL').value = 'A'; $('eR').value = "A·B + A·B'";
  check($('compare').onclick() === true && $('rL').textContent.includes('only in A') && $('rL').textContent.includes('in both'), 'A shaded');
}

const src = fs.readFileSync(JS, 'utf8');
for (const w of ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'localStorage', 'sessionStorage']) check(!src.includes(w), 'uses', w);
console.log(JSON.stringify({ checks: n, fails: bad }));
process.exit(bad ? 1 : 0);
