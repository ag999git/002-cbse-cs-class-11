// Run by tools/ch20_seeit.py:  node tools/ch20_page_test.js
// The three "See it" pages of Chapter 20, run against a small fake page:
//  Where should it go? and Is this app easy for everyone?: every item answered right (all must say Right, the score
//    full), then every item answered wrong (all must say Not quite, with the stored reason, and the wrong way's own
//    reason where there is one); Start again keeps every item once; every screen picture is named in the page's data.
//  Hear the page: with a fake speech engine, Read aloud speaks the whole passage at the chosen speed and lights each
//    word as the engine reports it; Stop cancels; each screen's Listen shows and speaks what a screen reader says
//    ("button" without a label, "Pay ..., button" with one); without a speech engine the page says so.
//  The script must not use fetch, XMLHttpRequest, sendBeacon, images or storage.
const fs = require('fs');
const path = require('path');
const JS = path.resolve('book/assets/javascripts/ch20-society.js');
const S = require(JS);
let bad = 0;
function fail(...a) { if (bad < 20) console.log(...a); bad++; }
const D = 'book/unit-3/020-ch20-e-waste-technology-and-society/';
const dataOf = (md, p) => JSON.parse(new RegExp(`<script id="${p}-data" type="application/json">([\\s\\S]*?)</script>`).exec(md)[1]);
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
const plain = (h) => unesc(h.replace(/<\/?code>/g, '`').replace(/<\/?b>/g, '**'));
function fakeDoc(prefix, ids, md) {
  const els = {};
  for (const id of ids) if (!md.includes(`id="${prefix}-${id}"`)) { console.log('page has no element', prefix, id); process.exit(1); }
  return { els, getElementById(id) { return els[id] || (els[id] = { id, value: '', innerHTML: '', disabled: false }); } };
}

let answered = 0;
for (const [file, p] of [['see-it-where-should-it-go.md', 'wg20'], ['see-it-is-this-app-easy-for-everyone.md', 'ap20']]) {
  const md = fs.readFileSync(D + file, 'utf8');
  const data = dataOf(md, p);
  const doc = fakeDoc(p, ['count', 'item', 'choices', 'next', 'again', 'answer'], md);
  const q = S.quizPage(p, data, doc);
  const $ = (id) => doc.getElementById(p + '-' + id);
  for (const wrong of [false, true]) {
    $('again').onclick();
    const seen = new Set();
    for (let k = 0; k < data.items.length; k++) {
      const it = data.items[q.order[k]];
      seen.add(q.order[k]);
      if (!plain($('item').innerHTML).includes(it.text)) fail('item text', p, k);
      if (it.img) {
        if (!$('item').innerHTML.includes(data.imgBase + it.img)) fail('picture', p, it.img);
        const f = path.resolve('book/assets/images/ch20/' + it.img);
        if (!fs.existsSync(f)) fail('picture file missing', f);
      }
      const right = data.choices.indexOf(it.answer);
      if (right < 0) fail('answer not a choice', p, it.answer);
      const pick = wrong ? (right + 1) % data.choices.length : right;
      q.choose(pick);
      answered++;
      const h = plain($('answer').innerHTML);
      if (!h.includes(wrong ? 'Not quite' : 'Right') || !h.includes(it.why)) fail('answer', p, wrong, k);
      const ww = data.wrongWhy && data.wrongWhy[data.choices[pick]];
      if (wrong && ww && !h.includes(ww)) fail('wrong-way reason', p, k);
      if (k < data.items.length - 1) $('next').onclick();
    }
    if (seen.size !== data.items.length) fail('every item once', p);
    if (!plain($('answer').innerHTML).includes('Done: ' + (wrong ? 0 : data.items.length) + ' of ' + data.items.length)) fail('score', p, wrong);
  }
}

// Hear the page, with a fake speech engine
let spoken = 0;
{
  const md = fs.readFileSync(D + 'see-it-hear-the-page.md', 'utf8');
  const data = dataOf(md, 'hp20');
  const ids = ['status', 'passage', 'read', 'stop', 'rate'].concat(data.screens.flatMap((_, n) => ['listen' + n, 'heard' + n]));
  const doc = fakeDoc('hp20', ids, md);
  const $ = (id) => doc.getElementById('hp20-' + id);
  const log = [];
  const speech = { speak(u) { log.push(u); }, cancel() { log.push('cancel'); } };
  function Utterance(text) { this.text = text; }
  $('rate').value = '1.5';
  const h = S.hearPage(data, doc, speech, Utterance);
  if (!plain($('status').innerHTML).includes('nothing leaves your device')) fail('ready text');
  const u = $('read').onclick();
  if (!u || u.text !== data.passage || u.rate !== 1.5) fail('read aloud', u && u.text, u && u.rate);
  // the engine reports each word: the page must light exactly that word
  let pos = 0;
  h.words.forEach((w, i) => {
    u.onboundary({ name: 'word', charIndex: pos });
    const on = /<span class="ch20-word ch20-word--on">([^<]*)<\/span>/.exec($('passage').innerHTML);
    if (!on || unesc(on[1]) !== w) fail('lit word', i, w, on && on[1]);
    pos += w.length + 1;
    spoken++;
  });
  u.onend();
  if ($('passage').innerHTML.includes('ch20-word--on')) fail('a word still lit after the end');
  $('stop').onclick();
  if (log[log.length - 1] !== 'cancel') fail('stop');
  data.screens.forEach((s, n) => {
    const said = $('listen' + n).onclick();
    const want = s.buttons.map((b) => (b.label ? b.label + ', button' : 'button'));
    if (JSON.stringify(said) !== JSON.stringify(want)) fail('reader says', n, said, want);
    for (const w of want) if (!plain($('heard' + n).innerHTML).includes('“' + w + '”')) fail('heard text', n, w);
    const last = log[log.length - 1];
    if (!last || last.text !== want.join('. ')) fail('spoken screen', n);
  });
  if (JSON.stringify(S.readerSays([{ label: '' }])) !== '["button"]') fail('unlabelled');
  // no speech engine: the page says so and still shows the words
  const doc2 = fakeDoc('hp20', ids, md);
  S.hearPage(data, doc2, null, null);
  if (!plain(doc2.els['hp20-status'].innerHTML).includes('no built-in voice') || !doc2.els['hp20-read'].disabled) fail('no voice');
  doc2.els['hp20-listen0'].onclick();
  if (!plain(doc2.els['hp20-heard0'].innerHTML).includes('“button”')) fail('no voice, words shown');
}

const src = fs.readFileSync(JS, 'utf8');
for (const w of ['fetch(', 'XMLHttpRequest', 'sendBeacon', 'new Image', 'import(', 'localStorage', 'sessionStorage', 'document.cookie'])
  if (src.includes(w)) fail('network or storage use:', w);
console.log(`items answered ${answered}, words lit ${spoken}; bad ${bad}`);
process.exit(bad ? 1 : 0);
