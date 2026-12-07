/* Chapter 18: the three See-it pages (7 Dec 2026; online plan ch18-online-plan-v4-1.md, O8, O11, O12; O-B approved).
   Name the violation: 30 cases; Build a Creative Commons licence: every combination of BY, SA, NC, ND (and CC0);
   Which licence?: a few questions about your own work. Every case, licence and answer was written once in the
   generator (tools/ch18_seeit.py), checked there and stored in the page; this script only shows what is stored.
   It sends nothing and loads nothing. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- Name the violation (one case at a time) */
  function quizPage(prefix, data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById(prefix + '-' + id); }
    var order = data.items.map(function (_, i) { return i; });
    var k = 0, score = 0, answered = false;
    $('choices').innerHTML = data.choices.map(function (c, i) {
      return '<button class="ch17-choice" id="' + prefix + '-c' + i + '">' + esc(c) + '</button>';
    }).join(' ');
    function show() {
      answered = false;
      var it = data.items[order[k]];
      $('count').innerHTML = 'Case ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
      $('item').innerHTML = '<p class="ch17-item">' + inline(it.text) + '</p>';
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
      $('answer').innerHTML = '<p class="' + (right ? 'ch16-right' : 'ch16-wrong') + '"><b>' + (right ? 'Right' : 'Not quite') +
        ':</b> ' + inline(it.answer) + '.</p><p>' + inline(it.why) + '</p>';
      $('count').innerHTML = 'Case ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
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

  /* ---------------------------------------------------------------- Build a Creative Commons licence */
  function ccPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('cc18-' + id); }
    var keys = ['zero', 'BY', 'SA', 'NC', 'ND'];
    function key() {
      if ($('zero').checked) return 'CC0';
      return ['BY', 'SA', 'NC', 'ND'].filter(function (e) { return $(e).checked; }).join(',');
    }
    function show() {
      var r = data.results[key()];
      var h = '<p class="ch12-expr"><b>' + inline(r.title) + '</b></p><p>' + inline(r.text) + '</p>';
      if (r.can) h += '<ul>' + r.can.map(function (c) { return '<li>' + inline(c) + '</li>'; }).join('') + '</ul>';
      $('answer').innerHTML = h;
      ['BY', 'SA', 'NC', 'ND'].forEach(function (e) { $(e).disabled = $('zero').checked; });
    }
    keys.forEach(function (k) { $(k).onchange = show; });
    $('again').onclick = function () {
      keys.forEach(function (k) { $(k).checked = (k === 'BY'); });
      show();
    };
    $('again').onclick();
    return { key: key, show: show };
  }

  /* ---------------------------------------------------------------- Which licence? (a tree of questions) */
  function treePage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('wl18-' + id); }
    var path = [];
    function show() {
      var node = data.start;
      path.forEach(function (i) { node = data.nodes[node].options[i].next; });
      var h = '';
      path.reduce(function (n, i) {
        h += '<p class="ch12-note">' + inline(data.nodes[n].q) + ' <b>' + inline(data.nodes[n].options[i].label) + '</b></p>';
        return data.nodes[n].options[i].next;
      }, data.start);
      if (data.results[node]) {
        var r = data.results[node];
        h += '<p class="ch16-right"><b>' + inline(r.name) + '</b></p><p>' + inline(r.why) + '</p>';
        $('options').innerHTML = '';
      } else {
        var n = data.nodes[node];
        h += '<p class="ch12-expr"><b>' + inline(n.q) + '</b></p>';
        $('options').innerHTML = n.options.map(function (o, i) {
          return '<button class="ch17-choice" id="wl18-o' + i + '">' + esc(o.label) + '</button>';
        }).join(' ');
        n.options.forEach(function (_, i) { $('o' + i).onclick = function () { path.push(i); show(); }; });
      }
      $('answer').innerHTML = h;
      $('back').disabled = path.length === 0;
    }
    $('back').onclick = function () { path.pop(); show(); };
    $('again').onclick = function () { path = []; show(); };
    show();
    return { path: path, show: show, pick: function (i) { $('o' + i).onclick(); } };
  }

  var api = { quizPage: quizPage, ccPage: ccPage, treePage: treePage };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch18Licences = api;
})(typeof window !== 'undefined' ? window : globalThis);
