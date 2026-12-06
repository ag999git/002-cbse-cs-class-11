/* Chapter 17: the four See-it pages (6 Dec 2026; online plan ch17-online-plan-v4-1.md, O4, O6, O7, O13; O-B approved).
   Follow a packet, Active or passive?, Etiquette check: every step, answer and reason was written once in the generator
   (tools/ch17_seeit.py), checked there and stored in the page; this script only shows what is stored.
   What a website can see about you: the script reads only what the browser already tells every site (the user agent,
   the screen, the language, the time zone, the referrer, whether cookies are on) and shows it; it sets, reads and
   deletes one cookie of its own (ch17_demo). It sends nothing and loads nothing from anywhere. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- Follow a packet */
  function packetTable(p) {
    if (!p) return '';
    var cells = [['Source IP', p.src, p.srcCls], ['Destination IP', p.dst, p.dstCls], ['Data', p.data, '']];
    return '<table class="ch17-packet"><tr>' + cells.map(function (c) {
      return '<th>' + c[0] + '</th>';
    }).join('') + '</tr><tr>' + cells.map(function (c) {
      return '<td class="' + c[2] + '">' + (c[1] ? esc(c[1]) : '<span class="ch17-empty">…</span>') + '</td>';
    }).join('') + '</tr></table>';
  }
  function packetPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('fp17-' + id); }
    $('city').innerHTML = data.cities.map(function (c, i) {
      return '<option value="' + i + '">' + esc(c) + '</option>';
    }).join('');
    $('req').innerHTML = data.requests.map(function (r, i) {
      return '<option value="' + i + '">' + esc(r) + '</option>';
    }).join('');
    var step = 0;
    function run() { return data.runs[parseInt($('city').value || '0', 10)][parseInt($('req').value || '0', 10)]; }
    function show() {
      var r = run();
      var s = r.steps[step];
      var h = '<p class="ch17-steps">' + r.steps.map(function (x, i) {
        return '<span class="ch17-dot' + (i === step ? ' ch17-dot--on' : (i < step ? ' ch17-dot--done' : '')) + '">' +
          (i + 1) + '</span>';
      }).join('') + '</p>';
      h += '<p class="ch12-expr"><b>Step ' + (step + 1) + ' of 6: ' + esc(s.title) + '</b></p><p>' + inline(s.text) + '</p>';
      h += packetTable(s.packet);
      if (s.log) h += '<p class="ch12-note">The server\'s log, one new line:</p><pre class="ch17-log"><code>' + esc(s.log) +
        '</code></pre>';
      h += '<p class="ch12-note"><i>Added to your footprint:</i> ' + inline(s.adds) + '</p>';
      $('answer').innerHTML = h;
      $('back').disabled = step === 0;
      $('next').disabled = step === r.steps.length - 1;
    }
    $('city').onchange = function () { step = 0; show(); };
    $('req').onchange = function () { step = 0; show(); };
    $('next').onclick = function () { if (step < run().steps.length - 1) step++; show(); };
    $('back').onclick = function () { if (step > 0) step--; show(); };
    $('again').onclick = function () { step = 0; show(); };
    show();
  }

  /* ---------------------------------------------------------------- one-at-a-time sorting quiz (two pages) */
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
      $('count').innerHTML = 'Item ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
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
        ':</b> ' + inline(it.answer + (it.rule ? ' (' + it.rule + ')' : '')) + '.</p><p>' + inline(it.why) + '</p>';
      $('count').innerHTML = 'Item ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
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
      for (var i = order.length - 1; i > 0; i--) {   // a new order each time
        var j = Math.floor(Math.random() * (i + 1));
        var t = order[i]; order[i] = order[j]; order[j] = t;
      }
      k = 0; score = 0; show();
    };
    show();
    return { order: order, choose: choose };
  }

  /* ---------------------------------------------------------------- What a website can see about you */
  function readBrowser(win) {
    var nav = win.navigator || {};
    var scr = win.screen || {};
    var tz = '';
    try { tz = win.Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) { tz = '(not given)'; }
    var ua = nav.userAgent || '(not given)';
    var os = (nav.userAgentData && nav.userAgentData.platform) || nav.platform || '(not given)';
    var touch = (nav.maxTouchPoints || 0) > 0 ? 'yes (' + nav.maxTouchPoints + ' touch points)' : 'no';
    return [
      ['Your browser, its version and system (the **user agent**)', ua, 'Sent with every request to every site.'],
      ['The operating system', os, 'Read from the browser.'],
      ['Screen size', (scr.width || '?') + ' × ' + (scr.height || '?') + ' (pixel ratio ' + (win.devicePixelRatio || 1) + ')',
        'Pages read it to fit the screen; it also helps to recognise a device.'],
      ['Touch screen', touch, 'Tells a phone or tablet from a computer.'],
      ['Language', (nav.languages && nav.languages.length ? nav.languages.join(', ') : (nav.language || '(not given)')),
        'Sent with every request, so sites can choose the language.'],
      ['Time zone', tz, 'Tells roughly where in the world you are.'],
      ['The page you came from (the **referrer**)', (win.document && win.document.referrer) || '(none: you typed the address or opened a bookmark)',
        'Sent when you follow a link.'],
      ['Cookies allowed', nav.cookieEnabled ? 'yes' : 'no', 'If yes, any site can keep a small file in your browser.'],
      ['Processor cores', String(nav.hardwareConcurrency || '(not given)'), 'One more small fact about your device.']
    ];
  }
  function logLine(win, now) {
    var d = now || new Date();
    function two(n) { return (n < 10 ? '0' : '') + n; }
    var t = d.getFullYear() + '-' + two(d.getMonth() + 1) + '-' + two(d.getDate()) + ' ' + two(d.getHours()) + ':' +
      two(d.getMinutes()) + ':' + two(d.getSeconds());
    var path = (win.location && win.location.pathname) || '/';
    return t + '  198.51.100.23  GET ' + path + '  "' + ((win.navigator && win.navigator.userAgent) || '') + '"';
  }
  var COOKIE = 'ch17_demo';
  function readCookie(doc) {
    var parts = (doc.cookie || '').split(';');
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i].replace(/^\s+/, '');
      if (p.indexOf(COOKIE + '=') === 0) return decodeURIComponent(p.slice(COOKIE.length + 1));
    }
    return null;
  }
  function seePage(win) {
    win = win || root;
    var doc = win.document;
    function $(id) { return doc.getElementById('ws17-' + id); }
    function showAll() {
      $('table').innerHTML = '<table class="ch17-see"><tr><th>What</th><th>Your browser says</th><th>Why it matters</th></tr>' +
        readBrowser(win).map(function (r) {
          return '<tr><td>' + inline(r[0]) + '</td><td><code>' + esc(r[1]) + '</code></td><td>' + esc(r[2]) + '</td></tr>';
        }).join('') + '</table>';
      $('log').innerHTML = '<pre class="ch17-log"><code>' + esc(logLine(win)) + '</code></pre>';
      var c = readCookie(doc);
      $('cookie').innerHTML = c === null ? '<p>This page has <b>no</b> cookie in your browser now.</p>'
        : '<p>This page\'s cookie is in your browser: <code>' + COOKIE + '=' + esc(c) + '</code>. Reload the page: it is still there.</p>';
    }
    $('set').onclick = function () {
      var v = 'visited-' + new Date().getTime();
      doc.cookie = COOKIE + '=' + encodeURIComponent(v) + '; path=/; max-age=86400; SameSite=Lax';
      showAll();
    };
    $('del').onclick = function () {
      doc.cookie = COOKIE + '=; path=/; max-age=0; SameSite=Lax';
      showAll();
    };
    showAll();
  }

  var api = { packetPage: packetPage, quizPage: quizPage, seePage: seePage, readBrowser: readBrowser, logLine: logLine,
    readCookie: readCookie };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch17Footprints = api;
})(typeof window !== 'undefined' ? window : globalThis);
