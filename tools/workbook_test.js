// Tests of the practical workbook's store and printed file (book/assets/javascripts/workbook.js). Run: node tools/workbook_test.js
const W = require('../book/assets/javascripts/workbook.js');
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('FAIL', m); } };
function mem() { const d = {}; return { getItem: k => (k in d ? d[k] : null), setItem: (k, v) => { d[k] = String(v); }, removeItem: k => { delete d[k]; }, d }; }
// 1. empty store, save and load
const s = mem(); let d = W.load(s); ok(Object.keys(d.entries).length === 0, 'empty at the start');
d.student = { name: 'Asha <Rao>', cls: 'XI-B', roll: '12', school: 'A school', session: '2027–28' };
d.entries.p20 = { steps: 'Visit 0, 2, 4', program: 'L[i], L[i + 1] = L[i + 1], L[i]\n    # four spaces', output: 'After: [20, 10]', learnt: 'n - 1', date: '2027-07-01' };
d.entries.p03 = { steps: 'only steps' };
W.save(s, d); d = W.load(s);
ok(d.entries.p20.program.includes('    # four spaces'), 'indentation kept');
ok(W.done(d.entries.p20) && !W.done(d.entries.p03) && W.started(d.entries.p03), 'done / started');
// 2. clean(): refuses foreign files, drops unknown keys and programs, keeps strings only
let threw = false; try { W.clean({ foo: 1 }); } catch (e) { threw = true; } ok(threw, 'foreign file refused');
const c = W.clean({ version: 1, student: { name: 'X', evil: '<script>' }, entries: { p99: { program: 'x' }, p01: { program: 5, output: 'hi', extra: 'y' } } });
ok(!('evil' in c.student) && !('p99' in c.entries) && !('program' in c.entries.p01) && !('extra' in c.entries.p01) && c.entries.p01.output === 'hi', 'clean');
s.setItem(W.KEY, '{not json'); ok(Object.keys(W.load(s).entries).length === 0, 'broken store gives an empty workbook');
// 3. the printed file
W.save(s, d);
const h = W.printHTML(W.load(s), {});
ok(h.includes('Asha &lt;Rao&gt;') && !h.includes('<Rao>'), 'escaped');
ok(h.includes('<h2>Certificate</h2>'), 'certificate page');
ok(!W.printHTML(W.load(s), { certificate: false }).includes('Certificate'), 'certificate left out');
const entries = [...h.matchAll(/class="sheet entry" data-id="(p\d+)"/g)].map(m => m[1]);
ok(JSON.stringify(entries) === '["p03","p20"]', 'entries in the order of the syllabus, only started ones: ' + entries);
ok((h.match(/<h2>Program \d+<\/h2>/g) || []).join() === '<h2>Program 1</h2>,<h2>Program 2</h2>', 'entries numbered 1, 2 in the file');
ok(h.includes('<p class="none">(not written)</p>'), 'an empty box says so');
ok((h.match(/class="sheet/g) || []).length === 5, 'cover, certificate, index and two entries');
ok(h.includes('    # four spaces'), 'program printed with its spaces');
ok(h.includes('Date: 01-07-2027') && !h.includes('2027-07-01'), 'dates as day-month-year');
// nothing but the student's text: no hint or try-it text in the file
const hints = W.PROGRAMS.flatMap(p => p.tries).filter(t => t.length > 8); ok(!hints.some(t => h.includes(t)), 'no try-it inputs in the file');
const h0 = W.printHTML(W.empty(), {}); ok(h0.includes('No program has been written yet') && (h0.match(/class="sheet/g) || []).length === 3, 'empty file');
// 4. the programs: numbered as Table 21.2, unique ids and pages
ok(new Set(W.PROGRAMS.map(p => p.id)).size === W.PROGRAMS.length && W.PROGRAMS.every(p => p.id === 'p' + String(p.num).padStart(2, '0')), 'ids');
console.log(bad ? bad + ' failed' : 'all workbook tests passed');
require('fs').writeFileSync(process.argv[2] || 'workbook-sample-print.html', h);
process.exit(bad ? 1 : 0);
