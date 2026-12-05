/* Chapter 15: Dictionary lab (the mapping explorer) and Count as you go (5 Dec 2026; online plan
   ch15-online-plan-v4-1.md, O4 and O13; O-B approved).
   Dictionary lab: nothing is run in the browser as Python; every result was made by Python when the page was built
   (tools/ch15_seeit.py), and this script only shows it.
   Count as you go: the states of the words offered were made by Python; for a word the reader types, the script follows
   the book's rule  counts[ch] = counts.get(ch, 0) + 1  (countStates below), tested against Python on thousands of texts
   by tools/ch15_page_test.js. Used by: see-it-mapping-explorer, see-it-count-as-you-go. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- Dictionary lab */
  function mapTable(rows) {
    var h = '<table class="ch15-map"><tr><th>Key</th><th></th><th>Value</th><th></th></tr>';
    if (!rows.length) return h + '<tr><td colspan="4"><i>no pairs: the empty dictionary <code>{}</code></i></td></tr></table>';
    rows.forEach(function (r) {
      var cls = r.mark ? ' class="ch15-' + r.mark + '"' : '';
      var val = r.mark === 'changed' ? '<code>' + esc(r.old) + '</code> → <code>' + esc(r.v) + '</code>' :
        '<code>' + esc(r.v) + '</code>';
      var note = { 'new': 'new pair', changed: 'new value', removed: 'removed', read: 'read' }[r.mark] || '';
      h += '<tr' + cls + '><td><code>' + esc(r.k) + '</code></td><td class="ch15-arrow">→</td><td' +
        (r.mark === 'changed' ? ' class="ch15-changed"' : '') + '>' + val + '</td><td class="ch15-arrow">' +
        (note ? '<span class="ch15-mark">' + note + '</span>' : '') + '</td></tr>';
    });
    return h + '</table>';
  }
  function mapAnswer(res) {
    var h = '<p class="ch12-expr"><code>' + esc(res.stmt) + '</code></p>';
    if (res.error) {
      h += '<p class="ch12-expr">Python stops the program:</p><pre class="ch12-error"><code>' + esc(res.error) +
        '</code></pre><p class="ch12-note">The dictionary is as it was:</p>';
    } else if (res.statement) {
      h += '<p class="ch12-expr">A statement: it gives back nothing.</p>';
    } else {
      h += '<p class="ch12-expr">Gives back <code>' + esc(res.value) + '</code> <span class="ch12-type">(' +
        esc(res.type) + ')</span></p>';
    }
    if (!res.error) h += '<p class="ch12-note">The dictionary afterwards' + (res.changed ? '' : ' (unchanged)') + ':</p>';
    h += mapTable(res.rows);
    h += '<p class="ch12-type"><code>' + esc(res.after) + '</code></p>';
    h += '<p><b>Why.</b> ' + inline(res.why) + '</p>';
    return h;
  }
  function mapPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('m15-' + id); }
    $('dict').innerHTML = data.dicts.map(function (d, i) {
      return '<option value="' + i + '">' + esc(d.src) + '</option>';
    }).join('');
    $('op').innerHTML = data.ops.map(function (o, i) {
      return '<option value="' + i + '">' + esc(o.label) + '</option>';
    }).join('');
    function fillKeys() {
      var d = data.dicts[parseInt($('dict').value || '0', 10)];
      var o = data.ops[parseInt($('op').value || '0', 10)];
      $('key').innerHTML = o.usesKey ? d.keys.map(function (k, i) {
        return '<option value="' + i + '">' + esc(k) + '</option>';
      }).join('') : '<option value="">(no key needed)</option>';
      $('key').disabled = !o.usesKey;
    }
    function show() {
      var di = parseInt($('dict').value || '0', 10), oi = parseInt($('op').value || '0', 10);
      var ki = data.ops[oi].usesKey ? ($('key').value || '0') : '';
      $('answer').innerHTML = mapAnswer(data.dicts[di].results[oi + ',' + ki]);
    }
    $('dict').onchange = function () { fillKeys(); show(); };
    $('op').onchange = function () { fillKeys(); show(); };
    $('key').onchange = show;
    fillKeys();
    show();
  }

  /* ---------------------------------------------------------------- Count as you go */
  function hex(n, w) {
    var s = n.toString(16);
    while (s.length < w) s = '0' + s;
    return s;
  }
  /* repr() of a one-character string, as Python writes it */
  function reprChar(ch) {
    if (ch === "'") return '"\'"';
    if (ch === '\\') return "'\\\\'";
    if (ch === '\n') return "'\\n'";
    if (ch === '\r') return "'\\r'";
    if (ch === '\t') return "'\\t'";
    var cp = ch.codePointAt(0);
    if (ch !== ' ' && /[\p{C}\p{Z}]/u.test(ch)) {
      if (cp < 0x100) return "'\\x" + hex(cp, 2) + "'";
      if (cp < 0x10000) return "'\\u" + hex(cp, 4) + "'";
      return "'\\U" + hex(cp, 8) + "'";
    }
    return "'" + ch + "'";
  }
  /* the book's rule, one character at a time; a state is [character, [[key, count], ...], 'new' | 'up'] */
  function countStates(text) {
    var pairs = [], out = [];
    Array.from(text).forEach(function (ch) {
      var i, found = -1;
      for (i = 0; i < pairs.length; i++) if (pairs[i][0] === ch) { found = i; break; }
      if (found < 0) pairs.push([ch, 1]); else pairs[found][1] += 1;
      out.push([ch, pairs.map(function (p) { return [p[0], p[1]]; }), found < 0 ? 'new' : 'up']);
    });
    return out;
  }
  function dictRepr(pairs) {
    return '{' + pairs.map(function (p) { return reprChar(p[0]) + ': ' + p[1]; }).join(', ') + '}';
  }
  function countAnswer(text, states, k) {
    var chars = Array.from(text), h = '<p class="ch15-word">';
    chars.forEach(function (ch, i) {
      h += '<span class="' + (i === k ? 'ch15-now' : (i < k ? 'ch15-done' : '')) + '">' +
        (ch === ' ' ? '&nbsp;' : esc(ch)) + '</span>';
    });
    h += '</p>';
    if (!states.length) {
      return h + '<p class="ch12-expr">The text is empty: the loop does not run, and <code>counts</code> stays ' +
        '<code>{}</code>.</p>';
    }
    var st = states[k], ch = st[0], n = 0;
    st[1].forEach(function (p) { if (p[0] === ch) n = p[1]; });
    h += '<p class="ch12-expr">Character ' + (k + 1) + ' of ' + states.length + ': <code>ch = ' + esc(reprChar(ch)) +
      '</code></p><p class="ch12-expr"><code>counts.get(' + esc(reprChar(ch)) + ', 0)</code> gives <code>' + (n - 1) +
      '</code>' + (st[2] === 'new' ? ' (a new character: not a key yet)' : ' (the count so far)') +
      ', so <code>counts[' + esc(reprChar(ch)) + ']</code> becomes <code>' + n + '</code>.</p>';
    h += '<table class="ch15-map"><tr><th>Key</th><th></th><th>Count</th><th></th></tr>';
    st[1].forEach(function (p) {
      var now = p[0] === ch;
      h += '<tr' + (now && st[2] === 'new' ? ' class="ch15-new"' : '') + '><td><code>' + esc(reprChar(p[0])) +
        '</code></td><td class="ch15-arrow">→</td><td' + (now && st[2] === 'up' ? ' class="ch15-changed"' : '') + '>' +
        (now && st[2] === 'up' ? (p[1] - 1) + ' → ' + p[1] : p[1]) + '</td><td class="ch15-arrow">' +
        (now ? '<span class="ch15-mark">' + (st[2] === 'new' ? 'new key' : 'count up') + '</span>' : '') + '</td></tr>';
    });
    h += '</table><p class="ch12-type"><code>' + esc(dictRepr(st[1])) + '</code></p>';
    if (k === states.length - 1) {
      h += '<p><b>The end.</b> <code>print(counts)</code> shows the line above: ' + st[1].length +
        ' different characters, each with how many times it appears.</p>';
    }
    return h;
  }
  function countPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('k15-' + id); }
    var k = 0, text = data.words[0].text, states = data.words[0].states;
    $('word').innerHTML = data.words.map(function (w, i) {
      return '<option value="' + i + '">' + esc(JSON.stringify(w.text)) + '</option>';
    }).join('') + '<option value="typed">the text I type</option>';
    function show() { $('answer').innerHTML = countAnswer(text, states, k); }
    function choose() {
      var v = $('word').value || '0';
      if (v === 'typed') {
        text = Array.from($('typed').value || '').slice(0, data.maxLength).join('');
        states = countStates(text);
      } else {
        text = data.words[parseInt(v, 10)].text;
        states = data.words[parseInt(v, 10)].states;
      }
      k = 0;
      show();
    }
    $('word').onchange = choose;
    $('typed').oninput = function () { $('word').value = 'typed'; choose(); };
    $('next').onclick = function () { if (k < states.length - 1) k++; show(); };
    $('prev').onclick = function () { if (k > 0) k--; show(); };
    $('end').onclick = function () { k = Math.max(0, states.length - 1); show(); };
    show();
  }

  var api = { mapPage: mapPage, mapAnswer: mapAnswer, mapTable: mapTable, countPage: countPage,
    countAnswer: countAnswer, countStates: countStates, reprChar: reprChar, dictRepr: dictRepr, esc: esc };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch15Dicts = api;
})(typeof window !== 'undefined' ? window : globalThis);
