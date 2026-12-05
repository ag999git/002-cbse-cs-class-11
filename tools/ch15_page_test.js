// Run by tools/ch15_seeit.py:  node tools/ch15_page_test.js <texts.json>
// The two "See it" pages of Chapter 15, run against a small fake page:
//  Dictionary lab: choose every dictionary, every operation and every key; the page must show the statement, Python's
//    value (or "a statement", or the error), every pair of the dictionary afterwards with its mark, the dictionary as
//    Python prints it, and the reason stored for it.
//  Count as you go: choose every text offered and step through it (Next, Back, To the end); every step must show the
//    character, its count and the dictionary as Python printed it at that step. Then the page's own rule (countStates,
//    for typed texts) is run on the random texts made by tools/ch15_seeit.py and compared with Python's repr(counts);
//    a typed text is also entered in the fake page.
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch15-dictionaries.js'));
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) {
    if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', disabled: false, onclick: null, onchange: null, oninput: null }); } };
}
const unesc = (s) => s.replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const D = 'book/unit-2/015-ch15-dictionaries/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);
const plain = (h) => unesc(h.replace(/<\/?code>/g, '`').replace(/<\/?b>/g, '**'));

// ---------------------------------------------------------------- Dictionary lab
let labs = 0;
{
  const md = fs.readFileSync(D + 'see-it-mapping-explorer.md', 'utf8');
  const data = dataOf(md, 'm15');
  const doc = fakeDoc('m15', ['dict', 'op', 'key', 'answer'], md);
  S.mapPage(data, doc);
  const $ = (id) => doc.els['m15-' + id];
  if ((($('dict').innerHTML.match(/<option/g)) || []).length !== data.dicts.length) fail('dict options');
  if ((($('op').innerHTML.match(/<option/g)) || []).length !== data.ops.length) fail('op options');
  data.dicts.forEach((d, di) => {
    $('dict').value = String(di); $('dict').onchange();
    data.ops.forEach((o, oi) => {
      $('op').value = String(oi); $('op').onchange();
      const nk = (($('key').innerHTML.match(/<option/g)) || []).length;
      if (o.usesKey ? nk !== d.keys.length : nk !== 1 || !$('key').disabled) fail('key options', di, oi);
      const ks = o.usesKey ? d.keys.map((_, i) => String(i)) : [''];
      ks.forEach((ki) => {
        $('key').value = ki;
        if ($('key').onchange) $('key').onchange();
        labs++;
        const r = d.results[oi + ',' + ki];
        const h = plain($('answer').innerHTML);
        if (!h.includes('`' + r.stmt + '`')) fail('stmt', r.stmt);
        if (r.error) {
          if (!h.includes('Python stops the program') || !h.includes(r.error)) fail('error', r.stmt);
        } else if (r.statement) {
          if (!h.includes('A statement: it gives back nothing.')) fail('statement', r.stmt);
        } else if (!h.includes('Gives back `' + r.value + '` <span class="ch12-type">(' + r.type + ')')) fail('value', r.stmt);
        if (!h.includes('`' + r.after + '`')) fail('after', r.stmt);
        if (!h.includes('**Why.** ' + r.why)) fail('why', r.stmt);
        r.rows.forEach((row) => {
          const cell = '`' + row.k + '`</td><td class="ch15-arrow">→</td><td';
          if (!h.includes(cell)) fail('row', r.stmt, row.k);
          const note = { 'new': 'new pair', changed: 'new value', removed: 'removed', read: 'read' }[row.mark];
          if (note && !h.includes('<tr class="ch15-' + row.mark + '"><td>`' + row.k + '`')) fail('mark', r.stmt, row.k);
          if (row.mark === 'changed' && !h.includes('`' + row.old + '` → `' + row.v + '`')) fail('changed', r.stmt);
        });
        if (!r.rows.length && !h.includes('no pairs')) fail('empty', r.stmt);
        if (!r.error && (h.includes('(unchanged)') === r.changed)) fail('changed flag', r.stmt);
      });
    });
  });
}

// ---------------------------------------------------------------- Count as you go
let steps = 0;
{
  const md = fs.readFileSync(D + 'see-it-count-as-you-go.md', 'utf8');
  const data = dataOf(md, 'k15');
  const doc = fakeDoc('k15', ['word', 'typed', 'prev', 'next', 'end', 'answer'], md);
  S.countPage(data, doc);
  const $ = (id) => doc.els['k15-' + id];
  if ((($('word').innerHTML.match(/<option/g)) || []).length !== data.words.length + 1) fail('word options');
  data.words.forEach((w, i) => {
    if (JSON.stringify(S.countStates(w.text)) !== JSON.stringify(w.states)) fail('rule differs from Python', w.text);
    $('word').value = String(i); $('word').onchange();
    for (let k = 0; k < w.states.length; k++) {
      if (k) $('next').onclick();
      steps++;
      const h = plain($('answer').innerHTML);
      const st = w.states[k];
      const want = S.dictRepr(st[1]);
      if (!h.includes('Character ' + (k + 1) + ' of ' + w.states.length)) fail('step', w.text, k);
      if (!h.includes('`' + want + '`')) fail('dict', w.text, k);
      if (!h.includes(st[2] === 'new' ? 'new key' : 'count up')) fail('mark', w.text, k);
      if ((k === w.states.length - 1) !== h.includes('The end.')) fail('end note', w.text, k);
    }
    if (S.dictRepr(w.states[w.states.length - 1][1]) !== w.repr) fail('final repr', w.text);
    $('next').onclick();
    if (!$('answer').innerHTML.includes('The end.')) fail('next past end', w.text);
    for (let k = 0; k < w.states.length + 2; k++) $('prev').onclick();
    if (!$('answer').innerHTML.includes('Character 1 of')) fail('back to start', w.text);
    $('end').onclick();
    if (!$('answer').innerHTML.includes('The end.')) fail('to the end', w.text);
  });
  // a typed text
  $('typed').value = "it's a \\ test";
  $('typed').oninput();
  if ($('word').value !== 'typed') fail('typed choice');
  $('end').onclick();
  const h = plain($('answer').innerHTML);
  if (!h.includes(`{'i': 1, 't': 3, "'": 1, 's': 2, ' ': 3, 'a': 1, '\\\\': 1, 'e': 1}`)) fail('typed text', h);
  $('typed').value = ''; $('typed').oninput();
  if (!$('answer').innerHTML.includes('The text is empty')) fail('empty text');
  $('typed').value = 'x'.repeat(60); $('typed').oninput(); $('end').onclick();
  if (!$('answer').innerHTML.includes('Character ' + data.maxLength + ' of ' + data.maxLength)) fail('max length');
}

// ---------------------------------------------------------------- the rule against Python on random texts
let texts = 0;
{
  const pairs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  for (const [text, want] of pairs) {
    texts++;
    const st = S.countStates(text);
    const got = st.length ? S.dictRepr(st[st.length - 1][1]) : '{}';
    if (got !== want) fail('random text', JSON.stringify(text), got, want);
  }
}
console.log(`lab choices ${labs}, count steps ${steps}, random texts ${texts}: ${bad} faults`);
process.exit(bad ? 1 : 0);
