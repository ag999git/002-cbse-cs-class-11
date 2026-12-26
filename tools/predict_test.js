// Tests of "Predict, then run" (book/assets/javascripts/predict.js) and of its pages. Run: node tools/predict_test.js
const P = require('../book/assets/javascripts/predict.js');
const fs = require('fs'), path = require('path');
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('FAIL', m); } };
ok(P.matches('9 4', '9 4') && P.matches('  9 4 \n', '9 4'), 'same text, spaces at the ends ignored');
ok(!P.matches('9  4', '9 4') && !P.matches('4 9', '9 4'), 'a space inside or a different order does not match');
ok(P.matches('big\nmedium', 'big\nmedium') && !P.matches('big', 'big\nmedium'), 'every line must match');
ok(P.matches('TypeError', 'TypeError: can only concatenate str (not "int") to str'), 'the name of the error is enough');
ok(P.matches('TypeError: can only concatenate str (not "int") to str', 'TypeError: can only concatenate str (not "int") to str'), 'the whole message too');
ok(!P.matches('ValueError', 'TypeError: x') && !P.matches('', '') && !P.matches('Error', 'TypeError: x'), 'a wrong or empty prediction does not match');
ok(P.matches('? 12\nTypeError', '? 12\nTypeError: x'), 'an error after printed lines: the lines and the name');
ok(!P.matches('3', 'average: 7.0') && !P.matches('7', '7.0'), 'no partial match of an output');
// every page: unique ids, an answer for each item
const dir = path.join(__dirname, '..', 'book', 'practical', '021-practical-file', 'predict');
const ids = []; let n = 0;
for (const f of fs.readdirSync(dir).filter(f => /^ch\d\d-predict\.md$/.test(f))) {
  const t = fs.readFileSync(path.join(dir, f), 'utf8');
  const items = [...t.matchAll(/data-pr="(ch\d\d-\d\d)"/g)].map(m => m[1]);
  const ans = [...t.matchAll(/<pre class="pr-ans" hidden>([\s\S]*?)<\/pre>/g)].map(m => m[1]);
  ok(items.length === 12 && ans.length === 12 && ans.every(a => a.trim()), f + ': 12 items, each with an answer');
  ok(items.every(i => i.startsWith(f.slice(0, 4))), f + ': ids of its own chapter');
  ids.push(...items); n++;
}
ok(n === 11 && new Set(ids).size === 132, '11 pages, 132 different items');
console.log(bad ? bad + ' failed' : 'all predict tests passed');
process.exit(bad ? 1 : 0);
