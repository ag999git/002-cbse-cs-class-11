// Run from the repository root:  node tools/ch10_page_test.js
// Run the "Watch the loop" page's own script against a small fake page: choose every program, press Next step,
// Run to the end and Start again, type a wrong input and too few inputs, and report any error, missing frame,
// line mark, trace-table row or output.
const fs = require('fs');
const path = require('path');
const md = fs.readFileSync(path.join('book/unit-2/010-ch10-loops/see-it-watch-the-loop.md'), 'utf8');
const data = JSON.parse(/<script id="lp-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
const els = {};
const doc = { getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', textContent: '', onclick: null, onchange: null }); } };
global.document = doc;
global.window = global;
const Ch10 = require(path.resolve('book/assets/javascripts/ch10-loop.js'));
const ids = { select: 's', inputs: 'i', picture: 'p', code: 'c', message: 'm', table: 't', trace: 'tr', vars: 'v', output: 'o',
              next: 'n', all: 'a', reset: 'r', where: 'w' };
doc.getElementById('s').value = Object.keys(data)[0];
function fill(k) { if (data[k].names.length) doc.getElementById('i-0').value = data[k].example.join(', '); }
Ch10.page(data, ids);
let bad = 0;
for (const k of Object.keys(data)) {
  els.s.value = k; els.s.onchange(); fill(k);
  if (data[k].names.length && !els.i.innerHTML.includes('id="i-0"')) { console.log('no input field', k); bad++; }
  if (!data[k].names.length && !/reads nothing/.test(els.i.innerHTML)) { console.log('no "reads nothing" note', k); bad++; }
  els.n.onclick(); els.n.onclick(); els.n.onclick();
  if (!/<td>/.test(els.t.innerHTML) || !/border:4px/.test(els.p.innerHTML) || !/ch09-line-(now|run)/.test(els.c.innerHTML)) {
    console.log('no row, frame or line mark', k); bad++;
  }
  els.a.onclick();
  if (!/Stop reached/.test(els.m.innerHTML)) { console.log('not finished', k, els.m.innerHTML); bad++; }
  if (!/<td>/.test(els.tr.innerHTML)) { console.log('no trace-table row', k); bad++; }
  if (/nothing printed/.test(els.o.innerHTML) && !['q2'].includes(k)) { console.log('no output', k); bad++; }
  if (/<b>_[sk]<\/b>/.test(els.v.innerHTML) || /<th>_[sk]<\/th>/.test(els.tr.innerHTML)) { console.log('helper name shown', k); bad++; }
  els.r.onclick();
  if (/<td>/.test(els.t.innerHTML)) { console.log('reset left rows', k); bad++; }
  if (!els.w.innerHTML.startsWith('In the book')) { console.log('no place in the book', k); bad++; }
}
els.s.value = 'day'; els.s.onchange(); els['i-0'].value = '450, eighty, 0'; els.a.onclick();
if (!/could not convert string to float: 'eighty'/.test(els.m.innerHTML)) { console.log('wrong input not refused', els.m.innerHTML); bad++; }
els.s.value = 'factorial'; els.s.onchange(); els['i-0'].value = '2.5'; els.a.onclick();
if (!/invalid literal for int\(\)/.test(els.m.innerHTML)) { console.log('int() message missing'); bad++; }
els.s.value = 'extremes'; els.s.onchange(); els['i-0'].value = '3, 10, 20'; els.a.onclick();
if (!/EOFError/.test(els.m.innerHTML)) { console.log('EOFError missing'); bad++; }
console.log(JSON.stringify({ programs: Object.keys(data).length, bad }));
process.exit(bad ? 1 : 0);
