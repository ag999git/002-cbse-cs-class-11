// Run by tools/ch16_seeit.py:  node tools/ch16_page_test.js <data.json>
// The four "See it" pages of Chapter 16, run against a small fake page:
//  Import visualiser: choose every import line and press every try; the page must show the names Python found, and
//    for each try Python's value and type, or its error.
//  Random lab: press "Throw 600 times again" through every set; every count must be the one Python made.
//  Possible outputs explorer: choose every program; tick the right options (all must be marked right), then none
//    (only the impossible ones are right); "Show every output" must show every output Python made.
//  Mean, median, mode: the page's own rule (stats) is run on the random lists made by tools/ch16_seeit.py and compared
//    with Python's repr of statistics.mean, median and mode; pyFloat is compared with Python's repr of random floats;
//    every preset and a typed list are entered in the fake page, and wrong input gets a message.
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch16-modules.js'));
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) {
    if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', checked: false, disabled: false, onclick: null, onchange: null, oninput: null }); } };
}
const unesc = (s) => s.replace(/&nbsp;/g, ' ').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const D = 'book/unit-2/016-ch16-python-modules/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);
const plain = (h) => unesc(h.replace(/<\/?code>/g, '`').replace(/<\/?b>/g, '**'));
const count = (h, re) => ((h.match(re)) || []).length;

// ---------------------------------------------------------------- Import visualiser
let tries = 0;
{
  const md = fs.readFileSync(D + 'see-it-import-visualiser.md', 'utf8');
  const data = dataOf(md, 'i16');
  const doc = fakeDoc('i16', ['form', 'names', 'tries', 'answer'], md);
  S.importPage(data, doc);
  const $ = (id) => doc.els['i16-' + id];
  if (count($('form').innerHTML, /<option/g) !== data.forms.length) fail('form options');
  data.forms.forEach((f, fi) => {
    $('form').value = String(fi); $('form').onchange();
    const nh = plain($('names').innerHTML);
    if (f.error) {
      if (!nh.includes(f.error) || $('tries').innerHTML !== '') fail('error form', f.form);
      return;
    }
    if (f.shown) { if (!nh.includes(String(f.names.length) + ' names')) fail('star names'); }
    else f.names.forEach((n) => { if (!nh.includes('<span class="ch16-name">' + n + '</span>')) fail('name', f.form, n); });
    data.tries.forEach((t, ti) => {
      $('try' + ti).onclick();
      tries++;
      const r = f.tries[ti];
      const h = plain($('answer').innerHTML);
      if (!h.includes('`' + f.form + '`, then `' + t + '`')) fail('try line', f.form, t);
      if (r[0] === 'error') { if (!h.includes('Python stops') || !h.includes(r[1])) fail('try error', f.form, t); }
      else if (!h.includes('Python gives `' + r[1] + '` <span class="ch12-type">(' + r[2] + ')')) fail('try value', f.form, t);
    });
  });
}

// ---------------------------------------------------------------- Random lab
let sets = 0;
{
  const md = fs.readFileSync(D + 'see-it-random-lab.md', 'utf8');
  const data = dataOf(md, 'r16');
  const doc = fakeDoc('r16', ['again', 'seed', 'answer'], md);
  S.labPage(data, doc);
  const $ = (id) => doc.els['r16-' + id];
  data.runs.forEach((r, i) => {
    if (!$('seed').innerHTML.includes('(seed ' + r.seed + ')')) fail('seed', i);
    const h = $('answer').innerHTML;
    r.sets.forEach((s) => {
      const shown = [...h.matchAll(/<td class="ch16-count">([^<]*)<\/td>/g)].map((m) => m[1]);
      s.counts.forEach((n) => { if (!shown.includes(n === 0 ? 'never' : String(n))) fail('count', r.seed, n); });
      if (!h.includes('First 20 throws: ' + s.first.join(' '))) fail('first throws', r.seed);
      sets++;
    });
    $('again').onclick();
  });
  if (!$('seed').innerHTML.includes('(seed ' + data.runs[0].seed + ')')) fail('the lab does not go round');
}

// ---------------------------------------------------------------- Possible outputs explorer
let progs = 0;
{
  const md = fs.readFileSync(D + 'see-it-possible-outputs-explorer.md', 'utf8');
  const data = dataOf(md, 'p16');
  const doc = fakeDoc('p16', ['prog', 'code', 'options', 'check', 'all', 'answer'], md);
  S.explorerPage(data, doc);
  const $ = (id) => doc.els['p16-' + id];
  data.progs.forEach((p, pi) => {
    $('prog').value = String(pi); $('prog').onchange();
    progs++;
    if (!plain($('code').innerHTML).includes(p.src.trim())) fail('code', p.key);
    p.options.forEach((o, i) => { $('opt' + i).checked = o.possible; $('opt' + i).onchange(); });
    $('check').onclick();
    let h = plain($('answer').innerHTML);
    if (!h.includes(p.options.length + ' of ' + p.options.length + ' right.')) fail('all right', p.key);
    p.options.forEach((o) => { if (!h.includes(o.possible ? '**possible**' : '**impossible**')) fail('verdict', p.key, o.letter); });
    p.options.forEach((o, i) => { $('opt' + i).checked = false; $('opt' + i).onchange(); });
    $('check').onclick();
    h = plain($('answer').innerHTML);
    const nImp = p.options.filter((o) => !o.possible).length;
    if (!h.includes(nImp + ' of ' + p.options.length + ' right.')) fail('none ticked', p.key);
    $('all').onclick();
    h = plain($('answer').innerHTML);
    p.outputs.forEach((o) => {
      const want = o.startsWith('(') ? '<i>' + o + '</i>' : '`' + o + '`';
      if (!h.includes(want)) fail('output', p.key, o);
    });
  });
}

// ---------------------------------------------------------------- Mean, median, mode
const T = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let lists = 0, floats = 0;
for (const [L, py] of T.lists) {
  const r = S.stats(L);
  lists++;
  if (r.mean !== py[0] || r.median !== py[1] || r.mode !== py[2]) fail('stats', JSON.stringify(L).slice(0, 80), [r.mean, r.median, r.mode], py);
}
for (const [x, py] of T.floats) {
  floats++;
  if (S.pyFloat(x) !== py) fail('pyFloat', x, S.pyFloat(x), py);
}
{
  const md = fs.readFileSync(D + 'see-it-mean-median-mode.md', 'utf8');
  const data = dataOf(md, 's16');
  const doc = fakeDoc('s16', ['preset', 'typed', 'answer'], md);
  S.statsPage(data, doc);
  const $ = (id) => doc.els['s16-' + id];
  data.presets.forEach((p, i) => {
    $('preset').value = String(i); $('preset').onchange();
    const h = plain($('answer').innerHTML);
    ['mean', 'median', 'mode'].forEach((f, j) => {
      if (!h.includes('`statistics.' + f + '(L)`</td><td>`' + p.python[j] + '`')) fail('preset', p.name, f);
    });
  });
  $('typed').value = '4, 8  15 16,23 42'; $('typed').oninput();
  if (!plain($('answer').innerHTML).includes('`statistics.median(L)`</td><td>`15.5`')) fail('typed');
  for (const wrong of ['', '1.5, 2', 'abc', '1e3']) {
    $('typed').value = wrong; $('typed').oninput();
    if (!$('answer').innerHTML.includes('ch16-wrong')) fail('no message for', JSON.stringify(wrong));
  }
}
console.log(`import tries ${tries}, lab sets ${sets}, explorer programs ${progs}, lists ${lists}, floats ${floats}; faults ${bad}`);
process.exit(bad ? 1 : 0);
