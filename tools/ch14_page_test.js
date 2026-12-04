// Run by tools/ch14_seeit.py:  node tools/ch14_page_test.js
// The three "See it" pages of Chapter 14, run against a small fake page:
//  Changed or new?: choose every program, press Next through every line and Back to the start; each step must show
//    every name with its value letter, every value's type and items, Python's == and is for the pair, or the error.
//  Pack and unpack: choose every left side and every right side; the page must show what each name gets (or the error)
//    and the reason stored for it.
//  Choose a row and a column: choose every tuple, row and column; the page must show the expression, Python's value or
//    error, the row shaded and the item ringed where Python found them.
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch14-tuples.js'));
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) {
    if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', onclick: null, onchange: null }); } };
}
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const D = 'book/unit-2/014-ch14-tuples/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);

// ---------------------------------------------------------------- Changed or new?
let steps = 0;
{
  const md = fs.readFileSync(D + 'see-it-changed-or-new.md', 'utf8');
  const data = dataOf(md, 'c14');
  const doc = fakeDoc('c14', ['prog', 'prev', 'next', 'answer'], md);
  S.changedPage(data, doc);
  const $ = (id) => doc.els['c14-' + id];
  data.forEach((p, i) => {
    $('prog').value = String(i); $('prog').onchange();
    for (let k = 0; k < p.steps.length; k++) {
      if (k) $('next').onclick();
      steps++;
      const html = unesc($('answer').innerHTML.replace(/<\/?code>/g, '`'));
      const st = p.steps[k];
      if (st.error) {
        if (!html.includes('Line ' + (k + 1) + ' stops the program') || !html.includes(st.error)) fail('error', p.title, k);
      } else if (!html.includes('After line ' + (k + 1) + ' of ' + p.lines.length)) fail('step', p.title, k);
      for (const [n, l] of st.tied) if (!html.includes('`' + n + '`</td><td>value ' + l)) fail('tied', p.title, k, n);
      for (const [l, ty, items] of st.values) {
        if (!html.includes('value ' + l + '</td><td>' + ty + '</td><td>`' + items + '`')) fail('items', p.title, k, l);
      }
      if (st.cmp) {
        const [a, b] = p.pair;
        if (!html.includes('`' + a + ' == ' + b + '` is `' + st.cmp[0] + '`') ||
            !html.includes('`' + a + ' is ' + b + '` is `' + st.cmp[1] + '`')) fail('cmp', p.title, k);
      } else if (!html.includes('cannot be compared')) fail('no cmp', p.title, k);
      if ((k === p.steps.length - 1) !== html.includes('What it shows.')) fail('note', p.title, k);
    }
    $('next').onclick();   // stays on the last step
    if (!$('answer').innerHTML.includes('What it shows.')) fail('next past end', p.title);
    for (let k = 0; k < p.lines.length + 2; k++) $('prev').onclick();
    if (!$('answer').innerHTML.includes('After line 1 of')) fail('back to start', p.title);
  });
}

// ---------------------------------------------------------------- Pack and unpack
let packs = 0;
{
  const md = fs.readFileSync(D + 'see-it-pack-and-unpack.md', 'utf8');
  const data = dataOf(md, 'p14');
  const doc = fakeDoc('p14', ['left', 'right', 'answer'], md);
  S.packPage(data, doc);
  const $ = (id) => doc.els['p14-' + id];
  if ((($('left').innerHTML.match(/<option/g)) || []).length !== data.lefts.length) fail('left options');
  if ((($('right').innerHTML.match(/<option/g)) || []).length !== data.rights.length) fail('right options');
  data.lefts.forEach((L) => data.rights.forEach((R) => {
    $('left').value = L; $('right').value = R; $('right').onchange();
    packs++;
    const html = unesc($('answer').innerHTML.replace(/<\/?code>/g, '`'));
    const r = data.results[R].lefts[L];
    if (!html.includes('`' + L + ' = ' + R + '`')) fail('expr', L, R);
    if (r.kind === 'error') {
      if (!html.includes(r.text) || !html.includes('stops the program') || html.includes('<th>Gets')) fail('error', L, R);
    } else {
      for (const [n, v] of r.names) if (!html.includes('`' + n + '`</td><td>`' + v + '`')) fail('name', L, R, n);
    }
    if (!html.includes('Why.') || /`/.test($('answer').innerHTML)) fail('why or backtick', L, R);
  }));
}

// ---------------------------------------------------------------- Choose a row and a column
let cells = 0;
{
  const md = fs.readFileSync(D + 'see-it-row-and-column.md', 'utf8');
  const data = dataOf(md, 'g14');
  const doc = fakeDoc('g14', ['table', 'row', 'col', 'answer'], md);
  S.gridPage(data, doc);
  const $ = (id) => doc.els['g14-' + id];
  data.tables.forEach((tb, t) => {
    $('table').value = String(t); $('table').onchange();
    data.rows.forEach((r) => data.cols.forEach((c) => {
      const cs = c === null ? '' : String(c);
      $('row').value = String(r); $('col').value = cs; $('col').onchange();
      cells++;
      const raw = $('answer').innerHTML;
      const html = unesc(raw.replace(/<\/?code>/g, '`'));
      const res = tb.results[r + ',' + cs];
      const expr = tb.name + '[' + r + ']' + (cs === '' ? '' : '[' + cs + ']');
      if (!html.includes('`' + expr + '`')) fail('expr', expr);
      if (res.kind === 'error') {
        if (!html.includes(res.text) || !html.includes('stops the program')) fail('error', expr);
      } else if (!html.includes('gives `' + res.text + '`')) fail('value', expr);
      const shaded = (raw.match(/class="ch14-row"/g) || []).length;
      if (shaded !== (res.r === null ? 0 : 1)) fail('row shading', expr);
      const ringed = (raw.match(/class="ch14-cell"/g) || []).length;
      if (ringed !== (res.kind === 'item' ? 1 : 0)) fail('cell ring', expr);
      if (res.kind === 'item') {
        const m = /<tr class="ch14-row"><th>(\d+)<\/th>([\s\S]*?)<\/tr>/.exec(raw);
        const tds = m ? m[2].split('</td>') : [];
        const at = tds.findIndex((x) => x.includes('ch14-cell'));
        if (!m || Number(m[1]) !== res.r || at !== res.c || !unesc(tds[at]).includes(res.text)) fail('ring place', expr);
      }
      if (!html.includes('Why.')) fail('why', expr);
    }));
  });
}
console.log(JSON.stringify({ changed_steps: steps, pack_results: packs, grid_choices: cells, bad }));
process.exit(bad ? 1 : 0);
