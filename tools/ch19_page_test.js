// Run by tools/ch19_seeit.py:  node tools/ch19_page_test.js
// The three "See it" pages of Chapter 19, run against a small fake page:
//  Name the crime and Spot the phish: every item answered right (all must say Right, the score full), then every item
//    answered wrong (all must say Not quite, with the stored reason and signs); Start again keeps every item once.
//  How strong is this password?: estimate() compared with the Python model (tools/ch19_seeit.py) on every password of
//    tools/ch19_pw_cases.json (label, time, notes, log10 to 6 places); every example button pressed.
//  The script must not use fetch, XMLHttpRequest, sendBeacon, images or storage.
const fs = require('fs');
const path = require('path');
const JS = path.resolve('book/assets/javascripts/ch19-safety.js');
const S = require(JS);
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const D = 'book/unit-3/019-ch19-cyber-crime-safety-and-it-act/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const plain = (h) => unesc(h.replace(/<\/?code>/g, '`').replace(/<\/?b>/g, '**'));
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', disabled: false, checked: false }); } };
}

let answered = 0;
for (const [file, p] of [['see-it-name-the-crime.md', 'nc19'], ['see-it-spot-the-phish.md', 'sp19']]) {
  const md = fs.readFileSync(D + file, 'utf8');
  const data = dataOf(md, p);
  const doc = fakeDoc(p, ['count', 'item', 'choices', 'next', 'again', 'answer'], md);
  const q = S.quizPage(p, data, doc);
  const $ = (id) => doc.els[p + '-' + id];
  for (const wrong of [false, true]) {
    $('again').onclick();
    const seen = new Set();
    for (let k = 0; k < data.items.length; k++) {
      const it = data.items[q.order[k]];
      seen.add(q.order[k]);
      if (!plain($('item').innerHTML).includes(it.text)) fail('item text', p, k);
      if (it.from && !plain($('item').innerHTML).includes(it.from)) fail('sender', p, k);
      const right = data.choices.indexOf(it.answer);
      if (right < 0) fail('answer not a choice', p, it.answer);
      const pick = wrong ? (right + 1) % data.choices.length : right;
      q.choose(pick);
      answered++;
      const h = plain($('answer').innerHTML);
      if (!h.includes(wrong ? 'Not quite' : 'Right') || !h.includes(it.why)) fail('answer', p, wrong, k);
      for (const s of it.signs || []) if (!h.includes(s)) fail('sign', p, s);
      if (k < data.items.length - 1) $('next').onclick();
    }
    if (seen.size !== data.items.length) fail('every item once', p);
    if (!plain($('answer').innerHTML).includes('Done: ' + (wrong ? 0 : data.items.length) + ' of ' + data.items.length)) fail('score', p, wrong);
  }
}

let compared = 0;
{
  const C = JSON.parse(fs.readFileSync('tools/ch19_pw_cases.json', 'utf8'));
  C.cases.forEach((pw, i) => {
    const got = S.estimate(pw, C.data);
    const want = C.want[i];
    for (const key of ['length', 'kinds', 'label', 'time']) if (got[key] !== want[key]) fail('password', JSON.stringify(pw), key, got[key], want[key]);
    if (Math.abs(got.log10 - want.log10) > 2e-6) fail('password log10', JSON.stringify(pw), got.log10, want.log10);
    if (JSON.stringify(got.notes) !== JSON.stringify(want.notes)) fail('password notes', JSON.stringify(pw), got.notes, want.notes);
    compared++;
  });
  const md = fs.readFileSync(D + 'see-it-how-strong-is-this-password.md', 'utf8');
  const data = dataOf(md, 'pw19');
  const doc = fakeDoc('pw19', ['input', 'answer'].concat(data.examples.map((_, i) => 'ex' + i)), md);
  S.passwordPage(data, doc);
  const $ = (id) => doc.els['pw19-' + id];
  if (!plain($('answer').innerHTML).includes('made-up')) fail('empty prompt');
  data.examples.forEach((ex, i) => {
    $('ex' + i).onclick();
    const e = S.estimate(ex, data);
    if ($('input').value !== ex || !plain($('answer').innerHTML).includes('**' + e.label + '**') ||
        !plain($('answer').innerHTML).includes(e.time)) fail('example', ex);
  });
  $('input').value = 'tile river cup 9 lamp'; $('input').oninput();
  if (!plain($('answer').innerHTML).includes('guesses')) fail('typing');
}

const src = fs.readFileSync(JS, 'utf8');
for (const w of ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'new Image', 'import(', 'localStorage', 'sessionStorage', 'document.cookie'])
  if (src.includes(w)) fail('network or storage use:', w);
console.log(`items answered ${answered}, passwords compared with Python ${compared}; bad ${bad}`);
process.exit(bad ? 1 : 0);
