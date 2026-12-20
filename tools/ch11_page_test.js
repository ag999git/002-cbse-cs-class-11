// Run from the repository root:  node tools/ch11_page_test.js   (tools/ch11_kind.py runs it after building the page)
// Run the "Which kind of error?" page's own script against a small fake page: go to every program, press all four
// buttons, check the verdict, the screen, the message, the "should show" screen and the score; Previous and Next.
const fs = require('fs');
const path = require('path');
const md = fs.readFileSync(path.join('book/unit-2/011-ch11-errors-and-debugging/see-it-which-kind-of-error.md'), 'utf8');
const data = JSON.parse(/<script id="k11-data" type="application\/json">([\s\S]*?)<\/script>/.exec(md)[1]);
const els = {};
const doc = { getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', onclick: null, onchange: null }); } };
const K = require(path.resolve('book/assets/javascripts/ch11-kind.js'));
for (const id of ['select', 'prev', 'next', 'score', 'purpose', 'code', 'typed', 'syntax', 'run-time', 'logical', 'none', 'answer']) {
  if (!md.includes(`id="k11-${id}"`)) { console.log('page has no element', id); process.exit(1); }
}
K.page(data, doc);
const $ = (id) => els['k11-' + id];
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
let bad = 0, presses = 0;
function fail(...a) { console.log(...a); bad++; }
if ((($('select').innerHTML.match(/<option/g)) || []).length !== data.length) fail('options', data.length);
data.forEach((it, i) => {
  $('select').value = String(i); $('select').onchange();
  // the page writes "It should: print …": the purpose with its first letter small
  const want = it.purpose.charAt(0).toLowerCase() + it.purpose.slice(1);
  if (!$('purpose').innerHTML.includes(esc(want))) fail('purpose', it.key);
  if ($('answer').innerHTML !== '') fail('answer not cleared', it.key);
  if (it.typed.length && !it.typed.every((v) => $('typed').innerHTML.includes(esc(v)))) fail('typed', it.key);
  for (const k of ['syntax', 'run-time', 'logical', 'none']) {
    $(k).onclick(); presses++;
    const a = $('answer').innerHTML;
    if (!a.includes(k === it.kind ? 'Right:' : 'Not quite')) fail('verdict', it.key, k);
    if ((it.kind === 'syntax' || it.kind === 'run-time') && !a.includes(esc(it.message))) fail('message', it.key);
    if (it.kind === 'run-time' && !/ch11-kind-line/.test($('code').innerHTML)) fail('line mark', it.key);
    if (it.kind === 'logical' && !(a.includes('It should show') && a.includes(esc(it.right.trim())))) fail('should show', it.key);
    if (it.kind === 'none' && !a.includes(esc(it.screen.trim()))) fail('screen', it.key);
    if (it.fix && !a.includes('Corrected')) fail('fix', it.key);
    if (/`/.test(a)) fail('backtick left', it.key);
  }
});
// the score counts the first answer only: here the first press was "syntax" for every program
const right = data.filter((it) => it.kind === 'syntax').length;
if (!$('score').innerHTML.includes(`<b>${right}</b> right out of ${data.length}`)) fail('score', $('score').innerHTML);
$('select').value = '0'; $('select').onchange(); $('prev').onclick();
if ($('select').value !== String(data.length - 1)) fail('previous from the first');
$('next').onclick();
if ($('select').value !== '0') fail('next from the last');
console.log(JSON.stringify({ programs: data.length, presses, bad }));
process.exit(bad ? 1 : 0);
