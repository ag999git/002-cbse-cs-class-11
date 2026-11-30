// Run from the repository root:  node tools/ch07_page_test.js
// Runs the Chapter 7 "Type detective" page's script on a fake page built from the generated page: presses every example
// button, switches the two modes, types into the box; reports any error, any empty result, and any result that does
// not show what the page's text promises (types, ValueError for the typed numbers that cannot convert).
const fs = require('fs'), path = require('path');
const md = fs.readFileSync('book/unit-2/007-ch07-data-types-input-output/see-it-type-detective.md', 'utf8');
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const handlers = {};
const mk = (id, extra) => Object.assign({ id, value: '', innerHTML: '', checked: false,
  addEventListener(ev, f) { (handlers[id + ':' + ev] = handlers[id + ':' + ev] || []).push(f); } }, extra || {});
const input = mk('c7-input', { value: '7.9' }), result = mk('c7-result');
const radios = { value: mk('r-value', { value: 'value', checked: true }), typed: mk('r-typed', { value: 'typed' }) };
const buttons = [...md.matchAll(/data-c7-try="([^"]*)" data-c7-mode="(\w+)"/g)].map((m, k) => {
  const b = mk('b' + k); b.attr = { 'data-c7-try': unesc(m[1]), 'data-c7-mode': m[2] };
  b.getAttribute = (a) => b.attr[a]; return b;
});
global.document = {
  readyState: 'complete',
  getElementById(id) { return { 'c7-input': input, 'c7-result': result }[id]; },
  querySelector(sel) {
    if (/:checked/.test(sel)) return Object.values(radios).find((r) => r.checked) || null;
    const m = /value="(\w+)"/.exec(sel); return m ? radios[m[1]] : null;
  },
  querySelectorAll(sel) { return /data-c7-try/.test(sel) ? buttons : Object.values(radios); },
};
global.window = global;
const setRadio = (m) => { radios.value.checked = m === 'value'; radios.typed.checked = m === 'typed'; };
// make the checked state follow a click on a button that names a mode
const origQS = document.querySelector;
require(path.resolve('book/assets/javascripts/ch07-detective.js'));
let bad = 0;
const fail = (m) => { console.log('FAIL', m); bad++; };
if (!/Its type/.test(result.innerHTML)) fail('first value 7.9 not shown: ' + result.innerHTML);
const fire = (id, ev) => (handlers[id + ':' + ev] || []).forEach((f) => f());
const typedFail = ['Seventeen', '73.5.0', '73 percent', '', '3+4j'];
buttons.forEach((b) => {
  setRadio(b.attr['data-c7-mode']);                 // a real radio is checked by the script; the fake one is set here
  fire(b.id, 'click');
  const h = result.innerHTML, v = b.attr['data-c7-try'], mode = b.attr['data-c7-mode'];
  if (!h) fail('empty result for ' + v);
  if (input.value !== v) fail('the box does not show ' + v);
  if (mode === 'typed' && !/<code>str<\/code>/.test(h)) fail('typed ' + v + ' is not a str: ' + h);
  if (mode === 'typed' && typedFail.includes(v) && !/ValueError/.test(h)) fail('typed ' + v + ' should show a ValueError');
  if (mode === 'value' && v === 'true' && !/capital letter/.test(h)) fail('true: no capital-letter note');
  if (mode === 'value' && v === '3+4j' && !/<code>complex<\/code>/.test(h)) fail('3+4j is not complex');
  if (mode === 'value' && v === '"7"' && !/<code>str<\/code>/.test(h)) fail('"7" is not a str');
  if (mode === 'value' && v === '[0]' && !/<th>Truth value, bool\(\)<\/th><td><code>True<\/code>/.test(h)) fail('[0] is True');
});
// typing, and switching modes with the box unchanged
setRadio('value'); input.value = '42'; fire('c7-input', 'input');
if (!/<code>int<\/code>/.test(result.innerHTML)) fail('typed 42 in a program is an int');
setRadio('typed'); fire('r-typed', 'change');
if (!/<code>str<\/code>/.test(result.innerHTML)) fail('42 typed at input() is a str');
setRadio('value'); input.value = ''; fire('c7-input', 'input');
if (!/Type a value/.test(result.innerHTML)) fail('empty box');
console.log(buttons.length + ' buttons pressed; problems: ' + bad);
process.exit(bad ? 1 : 0);
