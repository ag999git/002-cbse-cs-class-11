// Run by tools/ch17_seeit.py:  node tools/ch17_page_test.js
// The four "See it" pages of Chapter 17, run against a small fake page:
//  Follow a packet: every city and request, Next through the six steps and Back again; every step must show its stored
//    title, the packet's cells and the log line; the reply's destination must be the request's source.
//  Active or passive?, Etiquette check: every item answered right (all must say Right, the score must be full), then
//    every item answered wrong (all must say Not quite, with the stored reason); Start again keeps every item once.
//  What a website can see: run with a fake browser window; every row filled, the log line with the example address,
//    the cookie kept, read back and deleted; the script must not touch fetch, XMLHttpRequest, sendBeacon or images.
const fs = require('fs');
const path = require('path');
const S = require(path.resolve('book/assets/javascripts/ch17-footprints.js'));
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const D = 'book/unit-3/017-ch17-digital-footprints-and-netiquette/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const plain = (h) => unesc(h.replace(/<\/?code>/g, '`').replace(/<\/?b>/g, '**'));
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  return { els, cookie: '', referrer: '', getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', disabled: false }); } };
}

// ---------------------------------------------------------------- Follow a packet
let steps = 0;
{
  const md = fs.readFileSync(D + 'see-it-follow-a-packet.md', 'utf8');
  const data = dataOf(md, 'fp17');
  const doc = fakeDoc('fp17', ['city', 'req', 'back', 'next', 'again', 'answer'], md);
  S.packetPage(data, doc);
  const $ = (id) => doc.els['fp17-' + id];
  data.cities.forEach((c, ci) => data.requests.forEach((r, ri) => {
    $('city').value = String(ci); $('req').value = String(ri); $('city').onchange();
    const run = data.runs[ci][ri];
    if (run.steps.length !== 6) fail('six steps', c, r);
    run.steps.forEach((s, si) => {
      const h = plain($('answer').innerHTML);
      steps++;
      if (!h.includes('Step ' + (si + 1) + ' of 6: ' + s.title)) fail('title', c, r, si);
      if (s.packet && s.packet.src && !h.includes(s.packet.src)) fail('src', c, r, si);
      if (s.packet && !h.includes(s.packet.dst)) fail('dst', c, r, si);
      if (s.log && !h.includes(s.log)) fail('log', c, r, si);
      if ($('back').disabled !== (si === 0) || $('next').disabled !== (si === 5)) fail('buttons', c, r, si);
      if (si < 5) $('next').onclick();
    });
    $('next').onclick();                       // pressing Next at the end stays at step 6
    if (!plain($('answer').innerHTML).includes('Step 6 of 6')) fail('stay at 6');
    $('back').onclick();
    if (!plain($('answer').innerHTML).includes('Step 5 of 6')) fail('back');
    $('again').onclick();
    if (!plain($('answer').innerHTML).includes('Step 1 of 6')) fail('again');
    if (run.steps[5].packet.dst !== run.steps[2].packet.src || run.steps[5].packet.src !== run.steps[2].packet.dst) fail('swap', c, r);
  }));
}

// ---------------------------------------------------------------- the two quizzes
let answered = 0;
for (const [file, prefix] of [['see-it-active-or-passive.md', 'ap17'], ['see-it-etiquette-check.md', 'ec17']]) {
  const md = fs.readFileSync(D + file, 'utf8');
  const data = dataOf(md, prefix);
  if (!md.includes(`Ch17Footprints.quizPage('${prefix}', JSON.parse(`)) fail('call line', prefix);
  for (const mode of ['right', 'wrong']) {
    const doc = fakeDoc(prefix, ['count', 'item', 'choices', 'next', 'again', 'answer'], md);
    const q = S.quizPage(prefix, data, doc);
    const $ = (id) => doc.els[prefix + '-' + id];
    const seen = new Set();
    for (let k = 0; k < data.items.length; k++) {
      const it = data.items[q.order[k]];
      seen.add(q.order[k]);
      if (!plain($('item').innerHTML).includes(it.text)) fail('item text', prefix, k);
      const right = data.choices.indexOf(it.answer);
      if (right < 0) fail('answer not a choice', prefix, it.text);
      const pick = mode === 'right' ? right : (right + 1) % data.choices.length;
      $('c' + pick).onclick();
      answered++;
      const h = plain($('answer').innerHTML);
      if (!h.includes(mode === 'right' ? 'Right' : 'Not quite') || !h.includes(it.why)) fail('answer', prefix, mode, it.text);
      $('c' + right).onclick();                 // a second press must not change the score
      if (k < data.items.length - 1) $('next').onclick();
    }
    const final = plain($('answer').innerHTML);
    const want = mode === 'right' ? data.items.length : 0;
    if (!final.includes('Done: ' + want + ' of ' + data.items.length)) fail('score', prefix, mode, final.slice(-80));
    if (seen.size !== data.items.length) fail('every item once', prefix);
    $('again').onclick();
    if (new Set(q.order).size !== data.items.length) fail('shuffle keeps every item', prefix);
  }
}

// ---------------------------------------------------------------- What a website can see
{
  const md = fs.readFileSync(D + 'see-it-what-a-website-can-see.md', 'utf8');
  const src = fs.readFileSync('book/assets/javascripts/ch17-footprints.js', 'utf8');
  for (const w of ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'new Image', 'WebSocket', 'src =']) if (src.includes(w)) fail('sends something:', w);
  if (/<script[^>]+src=|<img|<iframe/.test(md)) fail('the page loads something');
  const doc = fakeDoc('ws17', ['table', 'log', 'cookie', 'set', 'del'], md);
  let jar = {};
  Object.defineProperty(doc, 'cookie', {
    get() { return Object.entries(jar).map(([k, v]) => k + '=' + v).join('; '); },
    set(s) { const [kv, ...attrs] = s.split(';'); const i = kv.indexOf('='); const k = kv.slice(0, i).trim(); const v = kv.slice(i + 1);
      if (attrs.some((a) => a.trim() === 'max-age=0')) delete jar[k]; else jar[k] = v; },
  });
  doc.referrer = 'https://example.com/from';
  const win = { document: doc, navigator: { userAgent: 'TestBrowser/1.0 (TestOS)', platform: 'TestOS', languages: ['en-IN', 'hi'],
    cookieEnabled: true, hardwareConcurrency: 8, maxTouchPoints: 5 }, screen: { width: 412, height: 915 }, devicePixelRatio: 2.6,
    Intl, location: { pathname: '/002-cbse-cs-class-11/x/' } };
  S.seePage(win);
  const $ = (id) => doc.els['ws17-' + id];
  const t = plain($('table').innerHTML);
  for (const w of ['TestBrowser/1.0 (TestOS)', '412 × 915', 'en-IN, hi', 'https://example.com/from', 'yes (5 touch points)', '`8`', '`yes`']) {
    if (!t.includes(w)) fail('row missing', w);
  }
  if ((t.match(/<tr>/g) || []).length !== 10) fail('nine rows');
  const lg = plain($('log').innerHTML);
  if (!lg.includes('198.51.100.23  GET /002-cbse-cs-class-11/x/') || !lg.includes('TestBrowser')) fail('log line', lg);
  if (!plain($('cookie').innerHTML).includes('no** cookie')) fail('no cookie at first');
  $('set').onclick();
  if (!S.readCookie(doc) || !S.readCookie(doc).startsWith('visited-')) fail('cookie kept');
  if (!plain($('cookie').innerHTML).includes('ch17_demo=visited-')) fail('cookie shown');
  $('del').onclick();
  if (S.readCookie(doc) !== null) fail('cookie deleted');
}

console.log(`follow a packet: ${steps} steps; quizzes: ${answered} answers; bad ${bad}`);
process.exit(bad ? 1 : 0);
