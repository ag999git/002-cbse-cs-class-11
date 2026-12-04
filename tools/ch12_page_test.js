// Run by tools/ch12_seeit.py:  node tools/ch12_page_test.js <slice-expected.json>
// The two "See it" pages of Chapter 12, run against a small fake page:
//  Slice explorer: choose every string, start, stop and step; what the page shows must be exactly Python's s[a:b:c]
//    (the expected results, made by Python, are in the file given); the Reverse button; no backtick left in the text.
//  Method lab: choose every string and every method; the page must show the call, Python's value (or its error) and
//    the reason stored for it.
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch12-strings.js'));
const expected = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let bad = 0, choices = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) {
    if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', onclick: null, onchange: null }); } };
}
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&middot;/g, ' ').replace(/&amp;/g, '&');

// ---------------------------------------------------------------- Slice explorer
{
  const md = fs.readFileSync('book/unit-2/012-ch12-strings/see-it-slice-explorer.md', 'utf8');
  const data = JSON.parse(/<script id="s12-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
  const doc = fakeDoc('s12', ['string', 'start', 'stop', 'step', 'reverse', 'answer'], md);
  S.slicePage(data, doc);
  const $ = (id) => doc.els['s12-' + id];
  data.strings.forEach((it, k) => {
    $('string').value = String(k); $('string').onchange();
    const opts = [''].concat(it.nums.map(String));
    const steps = [''].concat(data.steps.map(String));
    steps.forEach((c, ic) => opts.forEach((a, ia) => opts.forEach((b, ib) => {
      $('start').value = a; $('stop').value = b; $('step').value = c; $('step').onchange();
      choices++;
      const html = $('answer').innerHTML;
      const want = expected[k][ic][ia][ib];
      const m = /gives <code>(.*?)<\/code>/.exec(html);
      if (!m || unesc(m[1]) !== "'" + want + "'") fail('slice', it.s, a, b, c, m && m[1], want);
      const taken = (html.match(/class="ch12-on"/g) || []).length;
      if (taken !== want.length) fail('boxes', it.s, a, b, c, taken, want.length);
      if (/`/.test(html)) fail('backtick', it.s, a, b, c);
      if (want.length === 0 && !html.includes('empty string')) fail('empty not explained', it.s, a, b, c);
    })));
    $('reverse').onclick();
    const m = /gives <code>(.*?)<\/code>/.exec($('answer').innerHTML);
    if (!m || unesc(m[1]) !== "'" + it.s.split('').reverse().join('') + "'") fail('reverse', it.s);
  });
}

// ---------------------------------------------------------------- Method lab
let methods = 0;
{
  const md = fs.readFileSync('book/unit-2/012-ch12-strings/see-it-method-lab.md', 'utf8');
  const data = JSON.parse(/<script id="m12-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
  const doc = fakeDoc('m12', ['string', 'method', 'answer'], md);
  S.methodPage(data, doc);
  const $ = (id) => doc.els['m12-' + id];
  const all = data.groups.flatMap((g) => g.methods);
  if ((($('method').innerHTML.match(/<option/g)) || []).length !== all.length) fail('method options');
  if ((($('string').innerHTML.match(/<option/g)) || []).length !== data.strings.length) fail('string options');
  data.strings.forEach((s, k) => all.forEach((m) => {
    $('string').value = String(k); $('method').value = m; $('method').onchange();
    methods++;
    const html = unesc($('answer').innerHTML.replace(/<\/?code>/g, '`'));
    const r = data.results[k][m];
    if (!html.includes('"' + s + '".' + m)) fail('call', s, m);
    if (r.kind === 'error' ? !html.includes(r.text) || !html.includes('stops the program') : !html.includes('gives `' + r.text + '`')) fail('result', s, m);
    if (!html.includes('Why.')) fail('why', s, m);
    if (r.kind === 'value' && r.type === 'str' && !html.includes('unchanged')) fail('unchanged note', s, m);
  }));
}
console.log(JSON.stringify({ slice_choices: choices, method_results: methods, bad }));
process.exit(bad ? 1 : 0);
