/* Chapter 13: the List lab and Two names or a copy? (4 Dec 2026; online plan ch13-online-plan-v4-1.md, O7 and O11,
   D12 approved). Nothing is run in the browser as Python: every result and every state was made by Python when the
   pages were built (tools/ch13_seeit.py); this script only shows them. Tested by tools/ch13_page_test.js against the
   stored results for every choice and every step.
   Used by: see-it-list-lab, see-it-two-names-or-a-copy. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- List lab */
  function labAnswer(list, op, r) {
    var h = '<p class="ch12-expr">Before: <code>L = ' + esc(list) + '</code></p>';
    h += '<p class="ch12-expr"><code>' + esc(op) + '</code> ';
    if (r.kind === 'error') {
      h += 'stops the program:</p><pre class="ch12-error"><code>' + esc(r.text) + '</code></pre>';
    } else if (r.kind === 'statement') {
      h += 'is a statement: it gives nothing back.</p>';
    } else {
      h += 'gives <code>' + esc(r.text) + '</code> <span class="ch12-type">(' + esc(r.type) + ')</span></p>';
    }
    if (r.kind !== 'error') {
      h += '<p class="ch12-expr">After: <code>L = ' + esc(r.after) + '</code> <span class="ch12-type">(' +
        (r.changed ? 'the list changed, in place' : 'the list is unchanged') + ')</span></p>';
    } else {
      h += '<p class="ch12-note">The program stops, so nothing after this line runs.</p>';
    }
    h += '<p><b>Why.</b> ' + inline(r.why) + '</p>';
    return h;
  }
  function labPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('l13-' + id); }
    $('list').innerHTML = data.lists.map(function (s, i) {
      return '<option value="' + i + '">' + esc(s) + '</option>';
    }).join('');
    $('op').innerHTML = data.groups.map(function (g) {
      return '<optgroup label="' + esc(g.name) + '">' + g.ops.map(function (o) {
        return '<option value="' + esc(o) + '">' + esc(o) + '</option>';
      }).join('') + '</optgroup>';
    }).join('');
    function show() {
      var k = parseInt($('list').value || '0', 10), op = $('op').value || data.groups[0].ops[0];
      $('answer').innerHTML = labAnswer(data.lists[k], op, data.results[k][op]);
    }
    $('list').onchange = show;
    $('op').onchange = show;
    show();
  }

  /* ---------------------------------------------------------------- Two names or a copy? */
  function stepAnswer(p, k) {
    var st = p.steps[k], h = '<table class="ch13-prog">', i;
    for (i = 0; i < p.lines.length; i++) {
      h += '<tr class="' + (i === k ? 'ch13-now' : (i < k ? 'ch13-done' : 'ch13-later')) + '"><td>' + (i + 1) +
        '</td><td><code>' + esc(p.lines[i]) + '</code></td></tr>';
    }
    h += '</table><p class="ch12-expr">After line ' + (k + 1) + ' of ' + p.lines.length + ':</p>';
    h += '<table class="ch13-state"><tr><th>Name</th><th>Tied to</th></tr>' + st.tied.map(function (t) {
      return '<tr><td><code>' + esc(t[0]) + '</code></td><td>list ' + esc(t[1]) + '</td></tr>';
    }).join('') + '</table>';
    h += '<table class="ch13-state"><tr><th>List</th><th>Items</th><th>Names</th></tr>' + st.lists.map(function (l) {
      var names = st.tied.filter(function (t) { return t[1] === l[0]; }).map(function (t) { return t[0]; });
      return '<tr><td>list ' + esc(l[0]) + '</td><td><code>' + esc(l[1]) + '</code></td><td>' +
        (names.length ? names.map(function (n) { return '<code>' + esc(n) + '</code>'; }).join(', ') :
          '<span class="ch12-type">(no name: an item of another list)</span>') + '</td></tr>';
    }).join('') + '</table>';
    var a = p.pair[0], b = p.pair[1];
    if (st.cmp) {
      h += '<p class="ch12-expr"><code>' + esc(a + ' == ' + b) + '</code> is <code>' + st.cmp[0] + '</code>; <code>' +
        esc(a + ' is ' + b) + '</code> is <code>' + st.cmp[1] + '</code></p>';
    } else {
      h += '<p class="ch12-note">' + esc(a) + ' and ' + esc(b) + ' cannot be compared yet: one of the names does not exist' +
        (k ? ' (any more)' : '') + '.</p>';
    }
    if (k === p.lines.length - 1) h += '<p><b>What it shows.</b> ' + inline(p.note) + '</p>';
    return h;
  }
  function namesPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('n13-' + id); }
    var k = 0;
    $('prog').innerHTML = data.map(function (p, i) {
      return '<option value="' + i + '">' + esc((i + 1) + '. ' + p.title) + '</option>';
    }).join('');
    function show() {
      var p = data[parseInt($('prog').value || '0', 10)];
      $('answer').innerHTML = stepAnswer(p, k);
    }
    $('prog').onchange = function () { k = 0; show(); };
    $('next').onclick = function () {
      var p = data[parseInt($('prog').value || '0', 10)];
      if (k < p.lines.length - 1) k++;
      show();
    };
    $('prev').onclick = function () { if (k > 0) k--; show(); };
    show();
  }

  var api = { labPage: labPage, labAnswer: labAnswer, namesPage: namesPage, stepAnswer: stepAnswer, esc: esc };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch13Lists = api;
})(typeof window !== 'undefined' ? window : globalThis);
