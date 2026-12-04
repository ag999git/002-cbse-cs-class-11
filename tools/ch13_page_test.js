// Run by tools/ch13_seeit.py:  node tools/ch13_page_test.js
// The two "See it" pages of Chapter 13, run against a small fake page:
//  List lab: choose every list and every operation; the page must show the list before, the operation, Python's
//    value (or its error, or "statement"), the list after (unless it stopped) and the reason stored for it.
//  Two names or a copy?: choose every program and press Next through every line and Back to the start; each step must
//    show every name with its list letter, every list's items, and Python's == and is for the pair.
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch13-lists.js'));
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
const D = 'book/unit-2/013-ch13-lists/';

// ---------------------------------------------------------------- List lab
let results = 0;
{
  const md = fs.readFileSync(D + 'see-it-list-lab.md', 'utf8');
  const data = JSON.parse(/<script id="l13-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
  const doc = fakeDoc('l13', ['list', 'op', 'answer'], md);
  S.labPage(data, doc);
  const $ = (id) => doc.els['l13-' + id];
  const all = data.groups.flatMap((g) => g.ops);
  if ((($('op').innerHTML.match(/<option/g)) || []).length !== all.length) fail('op options');
  if ((($('list').innerHTML.match(/<option/g)) || []).length !== data.lists.length) fail('list options');
  data.lists.forEach((L, k) => all.forEach((op) => {
    $('list').value = String(k); $('op').value = op; $('op').onchange();
    results++;
    const html = unesc($('answer').innerHTML.replace(/<\/?code>/g, '`'));
    const r = data.results[k][op];
    if (!html.includes('Before: `L = ' + L + '`')) fail('before', L, op);
    if (!html.includes('`' + op + '`')) fail('op', L, op);
    if (r.kind === 'error') {
      if (!html.includes(r.text) || !html.includes('stops the program') || html.includes('After:')) fail('error', L, op);
    } else {
      if (!html.includes('After: `L = ' + r.after + '`')) fail('after', L, op);
      if (r.kind === 'value' && !html.includes('gives `' + r.text + '`')) fail('value', L, op);
      if (r.kind === 'statement' && !html.includes('gives nothing back')) fail('statement', L, op);
      if (!html.includes(r.changed ? 'the list changed' : 'the list is unchanged')) fail('changed', L, op);
    }
    if (!html.includes('Why.') || /`/.test($('answer').innerHTML)) fail('why or backtick', L, op);
  }));
}

// ---------------------------------------------------------------- Two names or a copy?
let steps = 0;
{
  const md = fs.readFileSync(D + 'see-it-two-names-or-a-copy.md', 'utf8');
  const data = JSON.parse(/<script id="n13-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
  const doc = fakeDoc('n13', ['prog', 'prev', 'next', 'answer'], md);
  S.namesPage(data, doc);
  const $ = (id) => doc.els['n13-' + id];
  data.forEach((p, i) => {
    $('prog').value = String(i); $('prog').onchange();
    for (let k = 0; k < p.lines.length; k++) {
      if (k) $('next').onclick();
      steps++;
      const html = unesc($('answer').innerHTML.replace(/<\/?code>/g, '`'));
      const st = p.steps[k];
      if (!html.includes('After line ' + (k + 1) + ' of ' + p.lines.length)) fail('step', p.title, k);
      for (const [n, l] of st.tied) if (!html.includes('`' + n + '`</td><td>list ' + l)) fail('tied', p.title, k, n);
      for (const [l, items] of st.lists) if (!html.includes('list ' + l + '</td><td>`' + items + '`')) fail('items', p.title, k, l);
      if (st.cmp) {
        const [a, b] = p.pair;
        if (!html.includes('`' + a + ' == ' + b + '` is `' + st.cmp[0] + '`') ||
            !html.includes('`' + a + ' is ' + b + '` is `' + st.cmp[1] + '`')) fail('cmp', p.title, k);
      } else if (!html.includes('cannot be compared')) fail('no cmp', p.title, k);
      if ((k === p.lines.length - 1) !== html.includes('What it shows.')) fail('note', p.title, k);
    }
    $('next').onclick();   // stays on the last line
    if (!$('answer').innerHTML.includes('After line ' + p.lines.length + ' of')) fail('next past end', p.title);
    for (let k = 0; k < p.lines.length + 2; k++) $('prev').onclick();
    if (!$('answer').innerHTML.includes('After line 1 of')) fail('back to start', p.title);
  });
}
console.log(JSON.stringify({ list_lab_results: results, program_steps: steps, bad }));
process.exit(bad ? 1 : 0);
