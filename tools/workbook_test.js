// Tests of the practical workbook's store and printed file (book/assets/javascripts/workbook.js). Run: node tools/workbook_test.js
const W = require('../book/assets/javascripts/workbook.js');
let bad = 0; const ok = (c, m) => { if (!c) { bad++; console.log('FAIL', m); } };
function mem() { const d = {}; return { getItem: k => (k in d ? d[k] : null), setItem: (k, v) => { d[k] = String(v); }, removeItem: k => { delete d[k]; }, d }; }
// 1. empty store, save and load
const s = mem(); let d = W.load(s); ok(Object.keys(d.entries).length === 0, 'empty at the start');
d.student = { name: 'Asha <Rao>', cls: 'XI-B', roll: '12', school: 'A school', session: '2027–28' };
d.entries.p20 = { aim: 'To swap neighbours', io: 'Input: n numbers', steps: 'Visit 0, 2, 4', program: 'L[i], L[i + 1] = L[i + 1], L[i]\n    # four spaces', output: 'After: [20, 10]', learnt: 'n - 1', date: '2027-07-01' };
d.entries.p03 = { steps: 'only steps' };
d.entries.k03 = { program: 'print(sum(footfall))', output: '995', date: '2027-12-01' };
W.save(s, d); d = W.load(s);
ok(d.entries.p20.program.includes('    # four spaces') && d.entries.p20.aim === 'To swap neighbours' && d.entries.p20.io, 'indentation and the new parts kept');
ok(W.done(d.entries.p20) && !W.done(d.entries.p03) && W.started(d.entries.p03), 'done / started');
// 2. clean(): refuses foreign files, drops unknown keys and programs, keeps strings only; a sample-era file still loads
let threw = false; try { W.clean({ foo: 1 }); } catch (e) { threw = true; } ok(threw, 'foreign file refused');
const c = W.clean({ version: 1, student: { name: 'X', evil: '<script>' }, entries: { p99: { program: 'x' }, p01: { program: 5, output: 'hi', extra: 'y' } } });
ok(!('evil' in c.student) && !('p99' in c.entries) && !('program' in c.entries.p01) && !('extra' in c.entries.p01) && c.entries.p01.output === 'hi', 'clean');
const old = W.clean({ version: 1, student: {}, entries: { p12: { steps: 's', program: 'p', output: 'o', learnt: 'l', date: '2026-12-25' } } });
ok(W.done(old.entries.p12) && old.entries.p12.learnt === 'l', 'a file typed in the sample of 25 Dec still loads');
s.setItem(W.KEY, '{not json'); ok(Object.keys(W.load(s).entries).length === 0, 'broken store gives an empty workbook');
// 3. the printed file
W.save(s, d);
const h = W.printHTML(W.load(s), {});
ok(h.includes('Asha &lt;Rao&gt;') && !h.includes('<Rao>'), 'escaped');
ok(h.includes('<h2>Certificate</h2>'), 'certificate page');
ok(!W.printHTML(W.load(s), { certificate: false }).includes('Certificate'), 'certificate left out');
const entries = [...h.matchAll(/class="sheet entry" data-id="([a-z]\d+)"/g)].map(m => m[1]);
ok(JSON.stringify(entries) === '["p03","p20","k03"]', 'entries in the order of the workbook, only started ones: ' + entries);
ok((h.match(/<h2>Program \d+<\/h2>/g) || []).join() === '<h2>Program 1</h2>,<h2>Program 2</h2>,<h2>Program 3</h2>', 'entries numbered 1, 2, 3 in the file');
ok(h.includes('<p class="none">(not written)</p>'), 'an empty box says so');
ok((h.match(/class="sheet/g) || []).length === 6, 'cover, certificate, index and three entries');
ok(h.includes('    # four spaces'), 'program printed with its spaces');
ok(h.includes('<b>Date:</b> 01-07-2027') && !h.includes('2027-07-01'), 'dates as day-month-year');
ok(h.includes('<th>S. No.</th><th>Program</th><th>Page</th><th>Date</th><th>Remark</th><th>Teacher’s sign</th>'), 'the index has the columns of Table 21.5');
const parts = [...h.split('data-id="p20"')[1].split('</div></div>')[0].matchAll(/<b>([A-H]) · |<h3>([A-H]) · /g)].map(m => m[1] || m[2]).join('');
ok(parts === 'ABCDEFGH', 'an entry has the parts A to H in order: ' + parts);
ok(h.includes('@bottom-center{content:counter(page)'), 'pages numbered at the foot');
// nothing but the student's text: no hint, try-it input or book place in the file
const extra = W.PROGRAMS.flatMap(p => [...p.tries.normal, ...p.tries.boundary, ...p.tries.wrong, p.book]).filter(t => t.length > 8);
ok(!extra.some(t => h.includes(t)), 'no try-it inputs or book places in the file');
const h0 = W.printHTML(W.empty(), {}); ok(h0.includes('No program has been written yet') && (h0.match(/class="sheet/g) || []).length === 3, 'empty file');
// 4. the programs: the 22 of Table 21.2 numbered 1-22, then the 8 more and the 5 cases; unique ids and pages
const P = W.PROGRAMS, pre = { list: 'p', more: 'm', case: 'k' };
ok(P.length === 35 && new Set(P.map(p => p.id)).size === 35 && new Set(P.map(p => p.page)).size === 35, '35 programs, unique ids and pages');
ok(P.every((p, i) => p.num === i + 1), 'numbered 1 to 35 in order');
ok(['list', 'more', 'case'].every(g => P.filter(p => p.group === g).every((p, i) => p.id === pre[g] + String(i + 1).padStart(2, '0'))), 'ids p01-p22, m01-m08, k01-k05');
ok(P.filter(p => p.group === 'list').length === 22 && P.filter(p => p.group === 'more').length === 8 && P.filter(p => p.group === 'case').length === 5, 'the three groups');
ok(P.every(p => p.page.startsWith(p.id + '-')), 'each page name starts with its id');
ok(P.every(p => ['normal', 'boundary', 'wrong'].every(k => Array.isArray(p.tries[k]) && p.tries[k].length)), 'a normal, a boundary and a wrong input for every program');
ok(P.every(p => /page \d{3}/.test(p.book)), 'every book place gives a page');
ok(P.every(p => /<b>Test it with<\/b> a normal input: .+ A boundary input: .+ A wrong or unusual input: /.test(W.aimHTML(p))), 'the aim box names the three kinds of input');
console.log(bad ? bad + ' failed' : 'all workbook tests passed');
require('fs').writeFileSync(process.argv[2] || 'workbook-sample-print.html', h);
process.exit(bad ? 1 : 0);
