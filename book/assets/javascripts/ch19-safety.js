/* Chapter 19: the three See-it pages (7 Dec 2026; online plan ch19-online-plan-v4-1.md, O11-O13; O-B approved).
   Spot the phish and Name the crime: every message, case and answer was written once in the generator
   (tools/ch19_seeit.py), checked there and stored in the page; this script only shows what is stored.
   How strong is this password?: the estimate is worked out here, in the visitor's own browser, by the same rules as
   the Python model in tools/ch19_seeit.py (tested on thousands of passwords). Nothing typed is stored or sent: this
   script sends nothing and loads nothing. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- a quiz, one item at a time */
  function quizPage(prefix, data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById(prefix + '-' + id); }
    var order = data.items.map(function (_, i) { return i; });
    var k = 0, score = 0, answered = false;
    $('choices').innerHTML = data.choices.map(function (c, i) {
      return '<button class="ch17-choice" id="' + prefix + '-c' + i + '">' + esc(c) + '</button>';
    }).join(' ');
    function itemHtml(it) {
      if (it.from) {
        return '<div class="ch19-msg"><p class="ch19-msg__head">' + inline(it.channel) + ' · from <b>' + esc(it.from) +
          '</b></p><p class="ch19-msg__body">' + inline(it.text) + '</p></div>';
      }
      return '<p class="ch17-item">' + inline(it.text) + '</p>';
    }
    function show() {
      answered = false;
      var it = data.items[order[k]];
      $('count').innerHTML = data.noun + ' ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
      $('item').innerHTML = itemHtml(it);
      $('answer').innerHTML = '';
      $('next').disabled = true;
      data.choices.forEach(function (_, i) { $('c' + i).disabled = false; });
    }
    function choose(i) {
      if (answered) return;
      answered = true;
      var it = data.items[order[k]];
      var right = data.choices[i] === it.answer;
      if (right) score++;
      var h = '<p class="' + (right ? 'ch16-right' : 'ch16-wrong') + '"><b>' + (right ? 'Right' : 'Not quite') +
        ':</b> ' + inline(it.answer) + '.</p>';
      if (it.signs) h += '<ul>' + it.signs.map(function (s) { return '<li>' + inline(s) + '</li>'; }).join('') + '</ul>';
      h += '<p>' + inline(it.why) + '</p>';
      $('answer').innerHTML = h;
      $('count').innerHTML = data.noun + ' ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
      data.choices.forEach(function (_, j) { $('c' + j).disabled = true; });
      $('next').disabled = false;
      if (k === order.length - 1) {
        $('next').disabled = true;
        $('answer').innerHTML += '<p class="ch12-expr"><b>Done: ' + score + ' of ' + order.length + '.</b> Press Start again ' +
          'for a new order.</p>';
      }
    }
    data.choices.forEach(function (_, i) { $('c' + i).onclick = function () { choose(i); }; });
    $('next').onclick = function () { if (answered && k < order.length - 1) { k++; show(); } };
    $('again').onclick = function () {
      for (var i = order.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var t = order[i]; order[i] = order[j]; order[j] = t;
      }
      k = 0; score = 0; show();
    };
    show();
    return { order: order, choose: choose };
  }

  /* ---------------------------------------------------------------- the password estimate (same rules as Python) */
  var SWAPS = { '@': 'a', '4': 'a', '3': 'e', '1': 'i', '!': 'i', '0': 'o', '$': 's', '5': 's', '7': 't' };
  var TAIL = /[0-9!@#$%^&*.?_-]+$/;
  function estimate(pw, M) {
    var chars = Array.from(pw);
    var n = chars.length;
    var lower = /[a-z]/.test(pw), upper = /[A-Z]/.test(pw), digit = /[0-9]/.test(pw);
    var symbol = chars.some(function (c) { return !/[A-Za-z0-9]/.test(c); });
    var pool = (lower ? 26 : 0) + (upper ? 26 : 0) + (digit ? 10 : 0) + (symbol ? 33 : 0);
    var L = n > 0 ? n * Math.log10(pool) : 0;
    var notes = [];
    var low = pw.toLowerCase();
    var tail = (low.match(TAIL) || [''])[0];
    var stem = low.slice(0, low.length - tail.length);
    function unswap(s) { return Array.from(s).map(function (c) { return SWAPS[c] || c; }).join(''); }
    var word = unswap(stem), full = unswap(low), hit = null;
    if (M.common.indexOf(low) >= 0 || M.common.indexOf(full) >= 0) {
      hit = [0, full !== low && M.common.indexOf(low) < 0];
    } else if (stem !== '' && M.common.indexOf(word) >= 0) {
      hit = [Array.from(tail).length, word !== stem];
    }
    if (hit) {
      var Ld = Math.log10(M.common.length) + Math.log10(50) + hit[0] * Math.log10(43);
      if (Ld < L) L = Ld;
      notes.push(hit[1] ? 'A common word with common swaps: cracking programs try the swaps too.'
        : 'A common password or word: it is among the first guesses.');
    } else if (/^[a-z]+(19|20)[0-9]{2}[^a-z0-9]?$/.test(low)) {
      var Ln = 5 + 2 + (/[^a-z0-9]$/.test(low) ? Math.log10(33) : 0);
      if (Ln < L) L = Ln;
      notes.push('A name or word followed by a year: one of the first patterns tried.');
    }
    if (n > 0 && n < 8) notes.push('Shorter than 8 characters.');
    if (n >= 15) notes.push('Long: length does most of the work.');
    var kinds = [lower, upper, digit, symbol].filter(Boolean).length;
    if (n > 0 && kinds === 1) notes.push('Only one kind of character.');
    var secs = L - M.rate;
    return { length: n, kinds: kinds, log10: Math.round(L * 1e6) / 1e6, time: timeWords(secs), label: label(L), notes: notes };
  }
  function label(L) {
    if (L < 10) return 'Very weak';
    if (L < 16) return 'Weak';
    if (L < 19) return 'Fair';
    if (L < 22) return 'Strong';
    return 'Very strong';
  }
  function timeWords(ls) {
    var s = Math.pow(10, ls);
    function r(x) { return Math.floor(x + 0.5); }
    if (s < 1) return 'less than a second';
    if (s < 60) return 'about ' + r(s) + ' seconds';
    if (s < 3600) return 'about ' + r(s / 60) + ' minutes';
    if (s < 86400) return 'about ' + r(s / 3600) + ' hours';
    if (s < 31536000) return 'about ' + r(s / 86400) + ' days';
    var y = s / 31536000;
    if (y < 1000) return 'about ' + r(y) + ' years';
    if (y < 1e6) return 'thousands of years';
    return 'more than a million years';
  }

  function passwordPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('pw19-' + id); }
    function show() {
      var pw = $('input').value;
      if (pw === '') { $('answer').innerHTML = '<p class="ch12-note">Type a made-up password above.</p>'; return; }
      var e = estimate(pw, data);
      $('answer').innerHTML = '<p class="ch12-expr"><b>' + e.label + '</b>: about 10<sup>' + e.log10.toFixed(1) +
        '</sup> guesses; at ' + data.rateWords + ', ' + e.time + '.</p><p>' + e.length + ' characters, ' + e.kinds +
        ' kind' + (e.kinds === 1 ? '' : 's') + ' of character.</p>' +
        (e.notes.length ? '<ul>' + e.notes.map(function (n) { return '<li>' + esc(n) + '</li>'; }).join('') + '</ul>' : '');
    }
    $('input').oninput = show;
    data.examples.forEach(function (ex, i) {
      $('ex' + i).onclick = function () { $('input').value = ex; show(); };
    });
    show();
    return { show: show };
  }

  var api = { quizPage: quizPage, passwordPage: passwordPage, estimate: estimate };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch19Safety = api;
})(typeof window !== 'undefined' ? window : globalThis);
