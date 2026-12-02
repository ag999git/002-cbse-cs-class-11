// Run from the repository root:  node tools/ch09_page_test.js
// Run the "Which branch runs?" page's own script against a small fake page: choose every program, press Next step,
// Run to the end and Start again, type a wrong input, and report any error, missing frame, line mark or output.
const fs = require('fs');
const path = require('path');
const md = fs.readFileSync(path.join('book/unit-2/009-ch09-conditional-statements/see-it-which-branch-runs.md'), 'utf8');
const data = JSON.parse(/<script id="br-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
const els = {};
const doc = { getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', textContent: '', onclick: null, onchange: null }); } };
global.document = doc;
global.window = global;
const Ch09 = require(path.resolve('book/assets/javascripts/ch09-branch.js'));
const ids = { select: 's', inputs: 'i', picture: 'p', code: 'c', message: 'm', table: 't', vars: 'v', output: 'o', next: 'n',
              all: 'a', reset: 'r', where: 'w' };
doc.getElementById('s').value = Object.keys(data)[0];
// the input fields are written as HTML; the fake page keeps their values in els['i-0'] ...
function fill(k) { data[k].names.forEach((n, i) => { doc.getElementById('i-' + i).value = data[k].example[i]; }); }
Ch09.page(data, ids);
let bad = 0;
for (const k of Object.keys(data)) {
  els.s.value = k; els.s.onchange(); fill(k);
  for (let i = 0; i < data[k].names.length; i++) {
    if (!els.i.innerHTML.includes('id="i-' + i + '"')) { console.log('no field', k, i); bad++; }
  }
  els.n.onclick(); els.n.onclick(); els.n.onclick();
  if (!/<td>/.test(els.t.innerHTML) || !/border:4px/.test(els.p.innerHTML) || !/ch09-line-(now|run)/.test(els.c.innerHTML)) {
    console.log('no row, frame or line mark', k); bad++;
  }
  els.a.onclick();
  if (!/Stop reached/.test(els.m.innerHTML)) { console.log('not finished', k, els.m.innerHTML); bad++; }
  if (/nothing printed/.test(els.o.innerHTML) && !['wrong', 'twoifs', 'chain', 'cy-stock'].includes(k)) { console.log('no output', k); bad++; }
  els.r.onclick();
  if (/<td>/.test(els.t.innerHTML)) { console.log('reset left rows', k); bad++; }
  if (!els.w.innerHTML.startsWith('In the book')) { console.log('no place in the book', k); bad++; }
}
els.s.value = 'grade'; els.s.onchange(); els['i-0'].value = 'eighty'; els.n.onclick();
if (!/could not convert string to float/.test(els.m.innerHTML)) { console.log('wrong input not refused'); bad++; }
els.s.value = 'divisible'; els.s.onchange(); els['i-0'].value = '2.5'; els.a.onclick();
if (!/invalid literal for int\(\)/.test(els.m.innerHTML)) { console.log('int() message missing'); bad++; }
els.s.value = 'q10a'; els.s.onchange(); els['i-0'].value = 'yes'; els.a.onclick();
if (!/True or False/.test(els.m.innerHTML)) { console.log('bool message missing'); bad++; }
console.log(JSON.stringify({ programs: Object.keys(data).length, bad }));
process.exit(bad ? 1 : 0);
