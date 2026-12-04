/* Chapter 12: the Slice explorer and the Method lab (4 Dec 2026; online plan ch12-online-plan-v3-1.md, O9 and O12,
   O-B approved). Nothing is run in the browser as Python: every slice's cut lines (Python's slice.indices()) and
   every method's result were made by Python when the pages were built (tools/ch12_seeit.py); this script only shows
   them. Tested by tools/ch12_page_test.js against Python's own results for every choice.
   Used by: see-it-slice-explorer, see-it-method-lab. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
  }
  function pyRepr(s) {                    /* a string as Python's shell shows it (the strings here have no ' or \) */
    return "'" + s + "'";
  }
  /* the positions a slice takes, from the start, stop and step that Python's slice.indices() gave */
  function positions(t) {
    var a = t[0], b = t[1], c = t[2], out = [], i;
    if (c > 0) { for (i = a; i < b; i += c) out.push(i); } else { for (i = a; i > b; i += c) out.push(i); }
    return out;
  }
  function boxes(s, taken) {
    var n = s.length, h = '<table class="ch12-boxes"><tr class="ch12-fwd">';
    var i;
    for (i = 0; i < n; i++) h += '<td>' + i + '</td>';
    h += '</tr><tr class="ch12-chars">';
    for (i = 0; i < n; i++) {
      var k = taken.indexOf(i);
      h += '<td class="' + (k >= 0 ? 'ch12-on' : '') + '">' + (s[i] === ' ' ? '&middot;' : esc(s[i])) +
        (k >= 0 ? '<sup>' + (k + 1) + '</sup>' : '') + '</td>';
    }
    h += '</tr><tr class="ch12-back">';
    for (i = 0; i < n; i++) h += '<td>' + (i - n) + '</td>';
    return h + '</tr></table>';
  }

  /* ---------------------------------------------------------------- Slice explorer */
  function sliceText(start, stop, step) {
    return '[' + start + ':' + stop + (step === '' ? '' : ':' + step) + ']';
  }
  function sliceAnswer(s, start, stop, step, t) {
    var taken = positions(t), got = taken.map(function (i) { return s[i]; }).join('');
    var h = '<p class="ch12-expr"><code>s' + esc(sliceText(start, stop, step)) + '</code> gives <code>' +
      esc(pyRepr(got)) + '</code></p>' + boxes(s, taken);
    var how = [];
    var st = step === '' ? 1 : parseInt(step, 10);
    if (start === '') how.push('No start: ' + (st > 0 ? 'begin at the first character (position 0).' : 'begin at the last character (position ' + (s.length - 1) + '), because the step is negative.'));
    else if (parseInt(start, 10) < 0) how.push('Start ' + start + ' counts back from the end: ' + s.length + ' ' + start.replace('-', '− ') + ' = ' + (s.length + parseInt(start, 10)) + '.');
    if (stop === '') how.push('No stop: go ' + (st > 0 ? 'to the end.' : 'to the beginning, the first character included.'));
    else if (parseInt(stop, 10) < 0) how.push('Stop ' + stop + ' counts back from the end: ' + s.length + ' ' + stop.replace('-', '− ') + ' = ' + (s.length + parseInt(stop, 10)) + '.');
    if (start !== '' && Math.abs(parseInt(start, 10)) > s.length) how.push('A start beyond the string is no error: Python moves it to the nearest end.');
    if (stop !== '' && Math.abs(parseInt(stop, 10)) > s.length) how.push('A stop beyond the string is no error: the slice ends at the end of the string.');
    if (taken.length) {
      how.push('Positions taken, in order: ' + taken.join(', ') + (st === 1 ? ' (the stop is left out).' : ' (every ' + ({ 1: '', 2: 'second ', 3: 'third ' }[Math.abs(st)]) + 'character, ' + (st > 0 ? 'left to right' : 'right to left') + '; the stop is left out).'));
      how.push(taken.length + ' character' + (taken.length === 1 ? '' : 's') + '.');
    } else {
      how.push(st > 0 ? 'The start is not to the left of the stop, so nothing is taken: the empty string, and no error.' : 'With a negative step the start must be to the right of the stop; it is not, so nothing is taken: the empty string.');
    }
    return h + '<ul class="ch12-how">' + how.map(function (x) { return '<li>' + inline(x) + '</li>'; }).join('') + '</ul>';
  }
  function slicePage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('s12-' + id); }
    $('string').innerHTML = data.strings.map(function (it, i) {
      return '<option value="' + i + '">' + esc('"' + it.s + '"') + '</option>';
    }).join('');
    function fill() {
      var it = data.strings[parseInt($('string').value || '0', 10)];
      var opts = '<option value="">(none)</option>' + it.nums.map(function (v) {
        return '<option value="' + v + '">' + v + '</option>';
      }).join('');
      $('start').innerHTML = opts; $('stop').innerHTML = opts;
      $('step').innerHTML = '<option value="">(none)</option>' + data.steps.map(function (v) {
        return '<option value="' + v + '">' + v + '</option>';
      }).join('');
      $('start').value = ''; $('stop').value = ''; $('step').value = '';
      show();
    }
    function show() {
      var k = parseInt($('string').value || '0', 10), it = data.strings[k];
      var a = $('start').value, b = $('stop').value, c = $('step').value;
      /* cuts[step][start][stop]: index 0 is "(none)", then the numbers in the order of the lists */
      var ia = a === '' ? 0 : 1 + it.nums.indexOf(parseInt(a, 10));
      var ib = b === '' ? 0 : 1 + it.nums.indexOf(parseInt(b, 10));
      var ic = c === '' ? 0 : 1 + data.steps.indexOf(parseInt(c, 10));
      $('answer').innerHTML = '<p><code>s = ' + esc('"' + it.s + '"') + '</code>, length ' + it.s.length + '</p>' +
        sliceAnswer(it.s, a, b, c, it.cuts[ic][ia][ib].split(',').map(Number));
    }
    $('string').onchange = fill;
    $('start').onchange = show; $('stop').onchange = show; $('step').onchange = show;
    $('reverse').onclick = function () { $('start').value = ''; $('stop').value = ''; $('step').value = '-1'; show(); };
    fill();
  }

  /* ---------------------------------------------------------------- Method lab */
  function methodAnswer(s, m, r) {
    var expr = '"' + s + '".' + m;
    var h = '<p class="ch12-expr"><code>' + esc(expr) + '</code> ';
    if (r.kind === 'error') {
      h += 'stops the program:</p><pre class="ch12-error"><code>' + esc(r.text) + '</code></pre>';
    } else {
      h += 'gives <code>' + esc(r.text) + '</code> <span class="ch12-type">(' + esc(r.type) + ')</span></p>';
    }
    h += '<p><b>Why.</b> ' + inline(r.why) + '</p>';
    if (r.kind !== 'error' && r.type === 'str') h += '<p class="ch12-note">The string itself is unchanged: a method gives back a new string (section 12.8).</p>';
    return h;
  }
  function methodPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('m12-' + id); }
    $('string').innerHTML = data.strings.map(function (s, i) {
      return '<option value="' + i + '">' + esc('"' + s + '"') + (s.trim() !== s || s === '' ? ' (length ' + s.length + ')' : '') + '</option>';
    }).join('');
    $('method').innerHTML = data.groups.map(function (g) {
      return '<optgroup label="' + esc(g.name) + '">' + g.methods.map(function (m) {
        return '<option value="' + esc(m) + '">' + esc(m) + '</option>';
      }).join('') + '</optgroup>';
    }).join('');
    function show() {
      var k = parseInt($('string').value || '0', 10), m = $('method').value || data.groups[0].methods[0];
      $('answer').innerHTML = methodAnswer(data.strings[k], m, data.results[k][m]);
    }
    $('string').onchange = show;
    $('method').onchange = show;
    show();
  }

  var api = { slicePage: slicePage, methodPage: methodPage, positions: positions, sliceAnswer: sliceAnswer,
    methodAnswer: methodAnswer, esc: esc };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch12Strings = api;
})(typeof window !== 'undefined' ? window : globalThis);
