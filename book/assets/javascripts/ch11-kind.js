/* Chapter 11: "Which kind of error?" (3 Dec 2026; online plan ch11-online-plan-v4-1.md, O9).
   Nothing is run in the browser: every screen and message was made by Python when the page was built
   (tools/ch11_kind.py), and this script only shows it. Tested by tools/ch11_page_test.js.
   Used by: see-it-which-kind-of-error. */
(function (root) {
  'use strict';
  var NAMES = { 'syntax': 'a syntax error', 'run-time': 'a run-time error', 'logical': 'a logical error', 'none': 'no error' };
  var KINDS = ['syntax', 'run-time', 'logical', 'none'];

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }
  function inline(s) {                    /* `code` in the explanations */
    return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>');
  }
  function numbered(lines, mark) {
    return '<pre class="ch11-kind-code"><code>' + lines.map(function (ln, i) {
      var n = (i + 1 < 10 ? ' ' : '') + (i + 1) + '  ';
      var row = '<span class="ch09-ln">' + n + '</span>' + esc(ln);
      return mark === i + 1 ? '<span class="ch11-kind-line">' + row + '</span>' : row;
    }).join('\n') + '</code></pre>';
  }
  function block(text, cls) {
    return '<pre class="' + cls + '"><code>' + esc(text.replace(/\n$/, '')) + '</code></pre>';
  }
  function verdictHtml(it, chosen) {
    var right = chosen === it.kind;
    var h = '<p class="' + (right ? 'ch11-kind-right' : 'ch11-kind-wrong') + '"><b>' +
      (right ? 'Right: ' : 'Not quite: you chose ' + NAMES[chosen] + '. It is ') + NAMES[it.kind] + '.</b></p>';
    if (it.kind === 'syntax') {
      h += '<p>Nothing ran: the screen stayed empty. Python showed:</p>' + block(it.error, 'ch11-kind-error');
    } else if (it.kind === 'run-time') {
      h += '<p>The program started' + (it.screen ? ' and the screen showed this' : '') + '; then line ' + it.line +
        ' stopped it:</p>' + (it.screen ? block(it.screen, 'ch11-kind-screen') : '') + block(it.error, 'ch11-kind-error');
    } else if (it.kind === 'logical') {
      h += '<p>No message: the program ended normally, but the screen is wrong.</p>' +
        '<div class="ch11-kind-pair"><div><p><b>It showed</b></p>' + block(it.screen, 'ch11-kind-screen') + '</div>' +
        '<div><p><b>It should show</b></p>' + block(it.right, 'ch11-kind-screen') + '</div></div>';
    } else {
      h += '<p>The program ended normally and the screen is what it should be:</p>' + block(it.screen, 'ch11-kind-screen');
    }
    h += '<p><b>Why.</b> ' + inline(it.why) + '</p>';
    if (it.fix) {
      h += '<p><b>Corrected' + (it.fixTyped ? ' (typed: ' + esc(it.fixTyped.join(', ')) + ')' : '') + ':</b></p>' +
        numbered(it.fix) + block(it.right, 'ch11-kind-screen');
    }
    h += '<p class="ch09-where">In the book: ' + esc(it.where) + '.</p>';
    return h;
  }

  function page(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('k11-' + id); }
    var sel = $('select');
    var at = 0, answers = {};
    sel.innerHTML = data.map(function (it, i) {
      return '<option value="' + i + '">' + (i + 1) + '. ' + esc(it.purpose) + '</option>';
    }).join('');
    function score() {
      var keys = Object.keys(answers), good = keys.filter(function (k) { return answers[k]; }).length;
      $('score').innerHTML = keys.length ? 'Score: <b>' + good + '</b> right out of ' + keys.length + ' answered (of ' + data.length + ')' : '';
    }
    function show(i) {
      at = (i + data.length) % data.length;
      sel.value = String(at);
      var it = data[at];
      $('purpose').innerHTML = '<b>Program ' + (at + 1) + '.</b> It should: ' + esc(it.purpose.charAt(0).toLowerCase() + it.purpose.slice(1));
      $('code').innerHTML = numbered(it.program);
      $('typed').innerHTML = it.typed.length ? '<b>Typed when it runs:</b> ' +
        it.typed.map(function (v) { return '<code>' + esc(v) + '</code>'; }).join(', ') : '<i>It reads nothing from the keyboard.</i>';
      $('answer').innerHTML = '';
    }
    KINDS.forEach(function (k) {
      $(k).onclick = function () {
        var it = data[at];
        if (!(it.key in answers)) answers[it.key] = (k === it.kind);
        $('answer').innerHTML = verdictHtml(it, k);
        if (it.kind === 'syntax' || it.kind === 'run-time') $('code').innerHTML = numbered(it.program, it.line);
        score();
      };
    });
    sel.onchange = function () { show(parseInt(sel.value, 10)); };
    $('prev').onclick = function () { show(at - 1); };
    $('next').onclick = function () { show(at + 1); };
    show(0);
    score();
  }

  var api = { page: page, verdictHtml: verdictHtml, numbered: numbered };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch11Kind = api;
})(typeof window !== 'undefined' ? window : globalThis);
