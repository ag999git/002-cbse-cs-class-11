// Run by tools/ch18_seeit.py:  node tools/ch18_page_test.js
// The three "See it" pages of Chapter 18, run against a small fake page:
//  Name the violation: every case answered right (all must say Right, the score full), then every case answered wrong
//    (all must say Not quite, with the stored reason); Start again keeps every case once.
//  Build a CC licence: every one of the 16 combinations and CC0 ticked; the page must show the stored title; with CC0
//    ticked the four boxes are disabled; Start again leaves BY ticked.
//  Which licence?: every path through the questions; each ends in its stored licence; Back and Start again work.
//  The script must not use fetch, XMLHttpRequest, sendBeacon or images.
const fs = require('fs');
const path = require('path');
const JS = path.resolve('book/assets/javascripts/ch18-licences.js');
const S = require(JS);
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const D = 'book/unit-3/018-ch18-intellectual-property-and-open-source/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const plain = (h) => unesc(h.replace(/<\/?code>/g, '`').replace(/<\/?b>/g, '**'));
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', disabled: false, checked: false }); } };
}

// ---------------------------------------------------------------- Name the violation
let answered = 0;
{
  const md = fs.readFileSync(D + 'see-it-name-the-violation.md', 'utf8');
  const data = dataOf(md, 'nv18');
  const doc = fakeDoc('nv18', ['count', 'item', 'choices', 'next', 'again', 'answer'], md);
  const q = S.quizPage('nv18', data, doc);
  const $ = (id) => doc.els['nv18-' + id];
  for (const wrong of [false, true]) {
    $('again').onclick();
    const seen = new Set();
    for (let k = 0; k < data.items.length; k++) {
      const it = data.items[q.order[k]];
      seen.add(q.order[k]);
      if (!plain($('item').innerHTML).includes(it.text)) fail('case text', k);
      const right = data.choices.indexOf(it.answer);
      const pick = wrong ? (right + 1) % data.choices.length : right;
      q.choose(pick);
      answered++;
      const h = plain($('answer').innerHTML);
      if (!h.includes(wrong ? 'Not quite' : 'Right') || !h.includes(it.why)) fail('answer', wrong, k);
      if (k < data.items.length - 1) $('next').onclick();
    }
    if (seen.size !== data.items.length) fail('every case once');
    if (!plain($('answer').innerHTML).includes('Done: ' + (wrong ? 0 : data.items.length) + ' of ' + data.items.length)) fail('score', wrong);
  }
}

// ---------------------------------------------------------------- Build a CC licence
let combos = 0;
{
  const md = fs.readFileSync(D + 'see-it-build-a-cc-licence.md', 'utf8');
  const data = dataOf(md, 'cc18');
  const doc = fakeDoc('cc18', ['BY', 'SA', 'NC', 'ND', 'zero', 'again', 'answer'], md);
  const p = S.ccPage(data, doc);
  const $ = (id) => doc.els['cc18-' + id];
  if (!plain($('answer').innerHTML).includes('**CC BY**')) fail('start: CC BY');
  const E = ['BY', 'SA', 'NC', 'ND'];
  for (let m = 0; m < 16; m++) {
    E.forEach((e, i) => { $(e).checked = !!(m & (1 << i)); });
    $('zero').checked = false;
    $('BY').onchange();
    const key = E.filter((e) => $(e).checked).join(',');
    const r = data.results[key];
    if (!r) { fail('no result for', key); continue; }
    if (!plain($('answer').innerHTML).includes('**' + r.title + '**')) fail('title', key);
    combos++;
  }
  $('zero').checked = true; $('zero').onchange();
  if (!plain($('answer').innerHTML).includes('CC0') || !$('BY').disabled) fail('CC0');
  combos++;
  $('again').onclick();
  if (!$('BY').checked || $('zero').checked || !plain($('answer').innerHTML).includes('**CC BY**')) fail('again');
}

// ---------------------------------------------------------------- Which licence?
let paths = 0;
{
  const md = fs.readFileSync(D + 'see-it-which-licence.md', 'utf8');
  const data = dataOf(md, 'wl18');
  const doc = fakeDoc('wl18', ['options', 'back', 'again', 'answer'], md);
  const t = S.treePage(data, doc);
  const $ = (id) => doc.els['wl18-' + id];
  function walk(node, picks) {
    data.nodes[node].options.forEach((o, i) => {
      $('again').onclick();
      for (const p of picks.concat([i])) doc.els['wl18-o' + p] ? doc.els['wl18-o' + p].onclick() : fail('no option', p);
      if (o.next in data.nodes) { walk(o.next, picks.concat([i])); return; }
      const r = data.results[o.next];
      const h = plain($('answer').innerHTML);
      if (!h.includes('**' + r.name + '**') || !h.includes(r.why.slice(0, 40))) fail('result', o.next);
      if ($('back').disabled) fail('back disabled at a result');
      $('back').onclick();
      if (!plain($('answer').innerHTML).includes(data.nodes[node].q)) fail('back', o.next);
      paths++;
    });
  }
  walk(data.start, []);
}

const src = fs.readFileSync(JS, 'utf8');
for (const w of ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'new Image', 'import(']) if (src.includes(w)) fail('network use:', w);
console.log(`cases answered ${answered}, CC combinations ${combos}, licence paths ${paths}; bad ${bad}`);
process.exit(bad ? 1 : 0);
