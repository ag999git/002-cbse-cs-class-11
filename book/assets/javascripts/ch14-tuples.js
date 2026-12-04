/* Chapter 14: Changed or new?, Pack and unpack, Choose a row and a column (4 Dec 2026; online plan
   ch14-online-plan-v4-1.md, O7, O10, O12; O-B approved). Nothing is run in the browser as Python: every result and every
   state was made by Python when the pages were built (tools/ch14_seeit.py); this script only shows them. Tested by
   tools/ch14_page_test.js against the stored results for every choice and every step.
   Used by: see-it-changed-or-new, see-it-pack-and-unpack, see-it-row-and-column. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- Changed or new? */
  function stepAnswer(p, k) {
    var st = p.steps[k], last = p.steps.length - 1, h = '<table class="ch13-prog">', i;
    for (i = 0; i < p.lines.length; i++) {
      h += '<tr class="' + (i === k ? 'ch13-now' : (i < k ? 'ch13-done' : 'ch13-later')) + '"><td>' + (i + 1) +
        '</td><td><code>' + esc(p.lines[i]) + '</code></td></tr>';
    }
    h += '</table>';
    if (st.error) {
      h += '<p class="ch12-expr">Line ' + (k + 1) + ' stops the program:</p><pre class="ch12-error"><code>' +
        esc(st.error) + '</code></pre><p class="ch12-note">Nothing has changed: the names and values are as after line ' +
        k + '.</p>';
    } else {
      h += '<p class="ch12-expr">After line ' + (k + 1) + ' of ' + p.lines.length + ':</p>';
    }
    h += '<table class="ch13-state"><tr><th>Name</th><th>Tied to</th></tr>' + st.tied.map(function (t) {
      return '<tr><td><code>' + esc(t[0]) + '</code></td><td>value ' + esc(t[1]) + '</td></tr>';
    }).join('') + '</table>';
    h += '<table class="ch13-state"><tr><th>Value</th><th>Type</th><th>Items</th><th>Names</th></tr>' +
      st.values.map(function (v) {
        var names = st.tied.filter(function (t) { return t[1] === v[0]; }).map(function (t) { return t[0]; });
        return '<tr><td>value ' + esc(v[0]) + '</td><td>' + esc(v[1]) + '</td><td><code>' + esc(v[2]) + '</code></td><td>' +
          (names.length ? names.map(function (n) { return '<code>' + esc(n) + '</code>'; }).join(', ') :
            '<span class="ch12-type">(no name: an item of another value)</span>') + '</td></tr>';
      }).join('') + '</table>';
    var a = p.pair[0], b = p.pair[1];
    if (st.cmp) {
      h += '<p class="ch12-expr"><code>' + esc(a + ' == ' + b) + '</code> is <code>' + st.cmp[0] + '</code>; <code>' +
        esc(a + ' is ' + b) + '</code> is <code>' + st.cmp[1] + '</code></p>';
    } else {
      h += '<p class="ch12-note">' + esc(a) + ' and ' + esc(b) + ' cannot be compared yet: one of the names does not exist' +
        (k ? ' (any more)' : '') + '.</p>';
    }
    if (k === last) h += '<p><b>What it shows.</b> ' + inline(p.note) + '</p>';
    return h;
  }
  function changedPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('c14-' + id); }
    var k = 0;
    $('prog').innerHTML = data.map(function (p, i) {
      return '<option value="' + i + '">' + esc((i + 1) + '. ' + p.title) + '</option>';
    }).join('');
    function cur() { return data[parseInt($('prog').value || '0', 10)]; }
    function show() { $('answer').innerHTML = stepAnswer(cur(), k); }
    $('prog').onchange = function () { k = 0; show(); };
    $('next').onclick = function () { if (k < cur().steps.length - 1) k++; show(); };
    $('prev').onclick = function () { if (k > 0) k--; show(); };
    show();
  }

  /* ---------------------------------------------------------------- Pack and unpack */
  function packAnswer(left, right, row, r) {
    var h = '<p class="ch12-expr"><code>' + esc(left + ' = ' + right) + '</code></p>';
    h += '<p class="ch12-expr">The right side is <code>' + esc(row.value) + '</code> <span class="ch12-type">(' +
      esc(row.type) + ')</span></p>';
    if (r.kind === 'error') {
      h += '<p class="ch12-expr">Python stops the program:</p><pre class="ch12-error"><code>' + esc(r.text) + '</code></pre>';
    } else {
      h += '<table class="ch13-state"><tr><th>Name</th><th>Gets</th></tr>' + r.names.map(function (n) {
        return '<tr><td><code>' + esc(n[0]) + '</code></td><td><code>' + esc(n[1]) + '</code></td></tr>';
      }).join('') + '</table>';
    }
    h += '<p><b>Why.</b> ' + inline(r.why) + '</p>';
    return h;
  }
  function packPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('p14-' + id); }
    function opts(a) {
      return a.map(function (s) { return '<option value="' + esc(s) + '">' + esc(s) + '</option>'; }).join('');
    }
    $('left').innerHTML = opts(data.lefts);
    $('right').innerHTML = opts(data.rights);
    function show() {
      var L = $('left').value || data.lefts[0], R = $('right').value || data.rights[0], row = data.results[R];
      $('answer').innerHTML = packAnswer(L, R, row, row.lefts[L]);
    }
    $('left').onchange = show;
    $('right').onchange = show;
    show();
  }

  /* ---------------------------------------------------------------- Choose a row and a column */
  function gridAnswer(tb, r, c, res) {
    var expr = tb.name + '[' + r + ']' + (c === '' ? '' : '[' + c + ']'), h = '<table class="ch14-grid">', i, j;
    h += '<tr><td></td>';
    var width = 0;
    tb.cells.forEach(function (row) { width = Math.max(width, row.length); });
    for (j = 0; j < width; j++) h += '<th>' + j + '</th>';
    h += '</tr>';
    for (i = 0; i < tb.cells.length; i++) {
      h += '<tr' + (res.r === i ? ' class="ch14-row"' : '') + '><th>' + i + '</th>';
      for (j = 0; j < width; j++) {
        if (j < tb.cells[i].length) {
          h += '<td' + (res.kind === 'item' && res.r === i && res.c === j ? ' class="ch14-cell"' : '') + '><code>' +
            esc(tb.cells[i][j]) + '</code></td>';
        } else {
          h += '<td class="ch14-none"></td>';
        }
      }
      h += '</tr>';
    }
    h += '</table><p class="ch12-expr"><code>' + esc(expr) + '</code> ';
    if (res.kind === 'error') {
      h += 'stops the program:</p><pre class="ch12-error"><code>' + esc(res.text) + '</code></pre>';
    } else {
      h += 'gives <code>' + esc(res.text) + '</code></p>';
      if (res.kind === 'item') {
        h += '<p class="ch12-type">Read from the left: <code>' + esc(tb.name + '[' + r + ']') + '</code> is <code>' +
          esc(res.row) + '</code>, and item ' + esc(c) + ' of it is <code>' + esc(res.text) + '</code>.</p>';
      }
    }
    h += '<p><b>Why.</b> ' + inline(res.why) + '</p>';
    return h;
  }
  function gridPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('g14-' + id); }
    $('table').innerHTML = data.tables.map(function (t, i) {
      return '<option value="' + i + '">' + esc(t.name + ' = ' + t.src) + '</option>';
    }).join('');
    $('row').innerHTML = data.rows.map(function (r) { return '<option value="' + r + '">' + r + '</option>'; }).join('');
    $('col').innerHTML = data.cols.map(function (c) {
      return c === null ? '<option value="">the whole row</option>' : '<option value="' + c + '">' + c + '</option>';
    }).join('');
    function show() {
      var tb = data.tables[parseInt($('table').value || '0', 10)];
      var r = $('row').value === '' ? String(data.rows[0]) : $('row').value, c = $('col').value;
      $('answer').innerHTML = gridAnswer(tb, r, c, tb.results[r + ',' + c]);
    }
    $('table').onchange = show;
    $('row').onchange = show;
    $('col').onchange = show;
    show();
  }

  var api = { changedPage: changedPage, stepAnswer: stepAnswer, packPage: packPage, packAnswer: packAnswer,
    gridPage: gridPage, gridAnswer: gridAnswer, esc: esc };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch14Tuples = api;
})(typeof window !== 'undefined' ? window : globalThis);
