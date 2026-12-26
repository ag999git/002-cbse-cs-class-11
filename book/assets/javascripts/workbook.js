/* The practical workbook (Part D, Chapter 21; plan part-d-plan-v51-1.md, section 5; sample of 25 Dec 2026).
   One page per program of the syllabus's Suggested Practical List: the student types their own steps, program, output
   and what they learnt. Everything is kept only in this browser (localStorage): no sign-in, nothing is sent anywhere.
   "Print my file" opens the student's own file (cover, certificate page, index, one entry a page) in a new window and
   prints it; the browser saves it as a PDF. No model answer is ever printed. Tested by tools/workbook_test.js. */
(function (root) {
  'use strict';

  var KEY = 'cbse11-practical-workbook';
  var VERSION = 1;

  /* The programs, numbered as Table 21.2 of the book (the syllabus's order). Only the sample's five have pages yet. */
  var PROGRAMS = [
    { id: 'p01', short: 'A welcome message', num: 1, page: 'p01-welcome-message', title: 'Input a welcome message and display it',
      book: 'Section 21.2 (welcome.py) and section 6.3', tries: ['Welcome to Class XI', 'Good morning, everyone!'] },
    { id: 'p03', short: 'The largest and the smallest of three', num: 3, page: 'p03-largest-smallest-of-three', title: 'Input three numbers and display the largest / smallest number',
      book: 'Section 21.2 (three.py) and Chapter 9, Program 3', tries: ['12, 45.5, 30', '5, -2, 9', '7, 7, 7'] },
    { id: 'p04', short: 'Pattern 1, a triangle of stars', num: 4, page: 'p04-pattern-of-stars', title: 'Generate pattern 1 using nested loops: * to *****',
      book: 'Section 10.8', tries: ['5 rows', '3 rows', '1 row'] },
    { id: 'p12', short: 'An Armstrong number', num: 12, page: 'p12-armstrong-number', title: 'Determine whether a number is an Armstrong number',
      book: 'Chapter 10, Program 5', tries: ['153', '371', '100', '7'] },
    { id: 'p20', short: 'Swap at the even and odd locations', num: 20, page: 'p20-swap-even-odd-locations', title: 'Input a list of numbers and swap the elements at the even locations with the elements at the odd locations',
      book: 'Section 21.3', tries: ['6 numbers: 10, 20, 30, 40, 50, 60', '5 numbers: 1, 2, 3, 4, 5', '1 number: 7'] }
  ];
  var FIELDS = [
    { k: 'steps', label: 'My steps (the algorithm, in my own words)', pl: 'Steps (algorithm)', rows: 6 },
    { k: 'program', label: 'My program (typed or pasted from IDLE)', pl: 'Program', rows: 12, code: true },
    { k: 'output', label: 'My output: at least two runs, one of them with an unusual input', pl: 'Output', rows: 8, code: true },
    { k: 'learnt', label: 'What I learnt, or what went wrong and how I fixed it', pl: 'What I learnt', rows: 3 }
  ];
  var STUDENT = [
    { k: 'name', label: 'Name' }, { k: 'cls', label: 'Class and section' }, { k: 'roll', label: 'Roll number' },
    { k: 'school', label: 'School' }, { k: 'session', label: 'Session (for example 2027–28)' }
  ];

  /* ------------------------------------------------------------------ the store (pure: tested in node) */
  function empty() { return { version: VERSION, student: {}, entries: {} }; }
  function clean(obj) {                      /* keep only known fields, as strings; refuse anything else */
    if (!obj || typeof obj !== 'object' || obj.version !== VERSION) throw new Error('This is not a workbook file made by this page.');
    var out = empty();
    STUDENT.forEach(function (f) { if (typeof (obj.student || {})[f.k] === 'string') out.student[f.k] = obj.student[f.k].slice(0, 200); });
    Object.keys(obj.entries || {}).forEach(function (id) {
      if (!byId(id)) return;
      var e = obj.entries[id], o = {};
      FIELDS.concat([{ k: 'date' }]).forEach(function (f) { if (typeof (e || {})[f.k] === 'string') o[f.k] = e[f.k].slice(0, 20000); });
      out.entries[id] = o;
    });
    return out;
  }
  function byId(id) { for (var i = 0; i < PROGRAMS.length; i++) if (PROGRAMS[i].id === id) return PROGRAMS[i]; return null; }
  function done(e) { return !!(e && e.program && e.program.trim() && e.output && e.output.trim()); }
  function started(e) { return !!(e && FIELDS.some(function (f) { return e[f.k] && e[f.k].trim(); })); }
  function load(storage) {
    try { var s = storage.getItem(KEY); return s ? clean(JSON.parse(s)) : empty(); } catch (err) { return empty(); }
  }
  function save(storage, data) { storage.setItem(KEY, JSON.stringify(data)); }

  /* ------------------------------------------------------------------ the printed file (pure: tested in node) */
  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function day(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ''); return m ? m[3] + '-' + m[2] + '-' + m[1] : (s || ''); }
  function printHTML(data, opts) {
    opts = opts || {};
    var st = data.student || {}, list = PROGRAMS.filter(function (p) { return started(data.entries[p.id]); });
    var line = function (v) { return v ? esc(v) : '<span class="blank"></span>'; };
    var h = [];
    h.push('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Practical file' + (st.name ? ' – ' + esc(st.name) : '') + '</title><style>' +
      '@page{margin:18mm 16mm}body{font-family:Calibri,"Segoe UI",Arial,sans-serif;font-size:11pt;color:#000;margin:0}' +
      'h1{font-size:24pt;color:#C55A11;margin:0 0 6mm}h2{font-size:15pt;color:#C55A11;margin:0 0 3mm;border-bottom:1px solid #C55A11;padding-bottom:1mm}' +
      'h3{font-size:11pt;margin:4mm 0 1mm}.sheet{page-break-after:always;break-after:page}.sheet:last-child{page-break-after:auto;break-after:auto}' +
      '.cover{text-align:center;padding-top:50mm}.cover table{margin:12mm auto 0;font-size:13pt;border-collapse:collapse}' +
      '.cover td{padding:2.5mm 4mm;text-align:left}.cover td:first-child{color:#555}.blank{display:inline-block;min-width:60mm;border-bottom:1px solid #000}' +
      'table.idx{width:100%;border-collapse:collapse}table.idx th,table.idx td{border:1px solid #888;padding:2mm;text-align:left;vertical-align:top}' +
      'table.idx th{background:#FBE5D6}pre{font-family:Consolas,"Courier New",monospace;font-size:9.5pt;white-space:pre-wrap;margin:0;' +
      'border:1px solid #bbb;padding:2mm}.txt{white-space:pre-wrap}.sign{margin-top:10mm;display:flex;justify-content:space-between}' +
      '.sign span{border-top:1px solid #000;padding-top:1mm;min-width:55mm;text-align:center}.cert{padding-top:30mm;font-size:13pt;line-height:2}' +
      '.aim{background:#FBE5D6;padding:2mm 3mm}.none{color:#777;font-style:italic}</style></head><body>');
    h.push('<div class="sheet cover"><h1>Practical File</h1><div style="font-size:15pt">Computer Science (083) · Class XI</div><table>' +
      STUDENT.map(function (f) { return '<tr><td>' + esc(f.label.replace(/ \(.*\)$/, '')) + '</td><td>' + line(st[f.k]) + '</td></tr>'; }).join('') +
      '</table></div>');
    if (opts.certificate !== false) {
      h.push('<div class="sheet cert"><h2>Certificate</h2><p>This is to certify that ' + line(st.name) + ', roll number ' + line(st.roll) +
        ', of Class ' + line(st.cls) + ', has done the practical work in Computer Science (083) recorded in this file during the session ' +
        line(st.session) + '.</p><div class="sign"><span>Teacher</span><span>Examiner</span></div></div>');
    }
    h.push('<div class="sheet"><h2>Index</h2><table class="idx"><thead><tr><th>No.</th><th>Program</th><th>Date</th><th>Teacher’s signature</th></tr></thead><tbody>' +
      (list.length ? list.map(function (p, i) {
        return '<tr><td>' + (i + 1) + '</td><td>' + esc(p.title) + '</td><td>' + esc(day((data.entries[p.id] || {}).date)) + '</td><td></td></tr>';
      }).join('') : '<tr><td colspan="4" class="none">No program has been written yet.</td></tr>') + '</tbody></table></div>');
    list.forEach(function (p, i) {
      var e = data.entries[p.id] || {};
      h.push('<div class="sheet entry" data-id="' + p.id + '"><h2>Program ' + (i + 1) + '</h2><p class="aim"><b>Aim:</b> ' + esc(p.title) + '.</p>' +
        FIELDS.map(function (f) {
          var v = e[f.k] && e[f.k].trim() ? e[f.k] : '';
          return '<h3>' + esc(f.pl) + '</h3>' +
            (v ? (f.code ? '<pre>' + esc(v) + '</pre>' : '<div class="txt">' + esc(v) + '</div>') : '<p class="none">(not written)</p>');
        }).join('') +
        '<div class="sign"><span>Date: ' + esc(day(e.date)) + '</span><span>Teacher’s signature</span></div></div>');
    });
    h.push('</body></html>');
    return h.join('');
  }

  /* ------------------------------------------------------------------ the pages (browser only) */
  function el(tag, attrs, html) {
    var x = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { x.setAttribute(k, attrs[k]); });
    if (html != null) x.innerHTML = html;
    return x;
  }
  function storage() { return root.localStorage; }
  function note(box, msg) { box.textContent = msg; }

  /* A program page: <div class="wb-entry" data-wb="p20"></div> */
  function entry(div) {
    var p = byId(div.getAttribute('data-wb')); if (!p) return;
    var data = load(storage()), e = data.entries[p.id] || {}, timer = null;
    div.innerHTML = '';
    var status = el('p', { 'class': 'wb-status', 'aria-live': 'polite' });
    FIELDS.forEach(function (f) {
      var id = 'wb-' + p.id + '-' + f.k;
      div.appendChild(el('label', { 'for': id, 'class': 'wb-label' }, esc(f.label)));
      var t = el('textarea', { id: id, rows: f.rows, 'class': 'wb-box' + (f.code ? ' wb-code' : ''), spellcheck: f.code ? 'false' : 'true' });
      t.value = e[f.k] || '';
      t.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(keep, 400); note(status, 'Saving…'); });
      if (f.code) t.addEventListener('keydown', function (ev) {      /* the Tab key types four spaces, as IDLE does */
        if (ev.key === 'Tab' && !ev.shiftKey) { ev.preventDefault(); var a = t.selectionStart; t.value = t.value.slice(0, a) + '    ' + t.value.slice(t.selectionEnd); t.selectionStart = t.selectionEnd = a + 4; keep(); }
      });
      div.appendChild(t);
    });
    div.appendChild(el('label', { 'for': 'wb-' + p.id + '-date', 'class': 'wb-label' }, 'Date'));
    var d = el('input', { id: 'wb-' + p.id + '-date', type: 'date', 'class': 'wb-date' }); d.value = e.date || '';
    d.addEventListener('change', keep); div.appendChild(d);
    var clear = el('button', { 'class': 'md-button', type: 'button' }, 'Clear this program');
    clear.addEventListener('click', function () {
      if (!root.confirm('Clear everything you typed for this program?')) return;
      FIELDS.forEach(function (f) { document.getElementById('wb-' + p.id + '-' + f.k).value = ''; }); d.value = ''; keep();
    });
    var bar = el('p', { 'class': 'wb-bar' }); bar.appendChild(clear); div.appendChild(bar); div.appendChild(status);
    note(status, started(e) ? 'Your work is saved in this browser.' : 'Nothing typed yet. What you type is saved in this browser as you type.');
    function keep() {
      var all = load(storage()), o = {};
      FIELDS.forEach(function (f) { o[f.k] = document.getElementById('wb-' + p.id + '-' + f.k).value; });
      o.date = d.value; all.entries[p.id] = o;
      try { save(storage(), all); note(status, 'Saved in this browser at ' + new Date().toLocaleTimeString() + '.'); }
      catch (err) { note(status, 'Could not save: this browser does not allow it (private window?). Use Export on the start page to keep a copy.'); }
    }
  }

  /* The start page: <div class="wb-start"></div> */
  function start(div) {
    var data = load(storage());
    div.innerHTML = '';
    var form = el('div', { 'class': 'wb-student' });
    STUDENT.forEach(function (f) {
      var id = 'wb-s-' + f.k;
      form.appendChild(el('label', { 'for': id, 'class': 'wb-label' }, esc(f.label)));
      var i = el('input', { id: id, type: 'text', 'class': 'wb-field', maxlength: '200' }); i.value = data.student[f.k] || '';
      i.addEventListener('input', function () { var all = load(storage()); all.student[f.k] = i.value; save(storage(), all); list(); });
      form.appendChild(i);
    });
    div.appendChild(el('h2', {}, 'Your details'));
    div.appendChild(form);
    div.appendChild(el('h2', {}, 'Your programs'));
    var tbl = el('div', { id: 'wb-list' }); div.appendChild(tbl);
    div.appendChild(el('h2', {}, 'Print, keep a copy, start again'));
    var cert = el('label', { 'class': 'wb-check' }, '<input type="checkbox" id="wb-cert" checked> Include a certificate page (leave it out if your school gives its own)');
    div.appendChild(cert);
    var bar = el('p', { 'class': 'wb-bar' });
    var pr = el('button', { 'class': 'md-button md-button--primary', type: 'button', id: 'wb-print' }, 'Print my file');
    var ex = el('button', { 'class': 'md-button', type: 'button', id: 'wb-export' }, 'Export my work');
    var imL = el('label', { 'class': 'md-button', 'for': 'wb-import' }, 'Import');
    var im = el('input', { type: 'file', id: 'wb-import', accept: '.json,application/json', style: 'display:none' });
    var cl = el('button', { 'class': 'md-button', type: 'button', id: 'wb-clear' }, 'Clear everything');
    [pr, ex, imL, im, cl].forEach(function (b) { bar.appendChild(b); bar.appendChild(document.createTextNode(' ')); });
    div.appendChild(bar);
    var msg = el('p', { 'class': 'wb-status', 'aria-live': 'polite' }); div.appendChild(msg);

    pr.addEventListener('click', function () {
      var w = root.open('', '_blank');
      if (!w) { note(msg, 'The browser blocked the new window: allow pop-ups for this site and press Print my file again.'); return; }
      w.document.open(); w.document.write(printHTML(load(storage()), { certificate: document.getElementById('wb-cert').checked })); w.document.close();
      w.focus(); setTimeout(function () { w.print(); }, 300);
    });
    ex.addEventListener('click', function () {
      var blob = new Blob([JSON.stringify(load(storage()), null, 1)], { type: 'application/json' });
      var a = el('a', { href: URL.createObjectURL(blob), download: 'my-practical-file.json' });
      document.body.appendChild(a); a.click(); a.remove();
      note(msg, 'Saved as my-practical-file.json in your Downloads folder. Use Import on another computer to bring it back.');
    });
    im.addEventListener('change', function () {
      var f = im.files[0]; if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        try {
          var d = clean(JSON.parse(r.result));
          if (!root.confirm('Replace the work in this browser by the work in ' + f.name + '?')) return;
          save(storage(), d); start(div); note(div.querySelector('.wb-status'), 'Imported ' + f.name + '.');
        } catch (err) { note(msg, 'Could not import ' + f.name + ': ' + err.message); }
      };
      r.readAsText(f); im.value = '';
    });
    cl.addEventListener('click', function () {
      if (!root.confirm('Delete your details and every program you typed, from this browser? Export a copy first if you want to keep it.')) return;
      storage().removeItem(KEY); start(div); note(div.querySelector('.wb-status'), 'Everything was cleared.');
    });
    function list() {
      var d = load(storage());
      tbl.innerHTML = '<table><thead><tr><th>No.</th><th>Program</th><th>Your work</th></tr></thead><tbody>' +
        PROGRAMS.map(function (p) {
          var e = d.entries[p.id];
          return '<tr><td>' + p.num + '</td><td><a href="' + p.page + '/">' + esc(p.title) + '</a></td><td>' +
            (done(e) ? 'Program and output written' : started(e) ? 'Started' : 'Not started') + '</td></tr>';
        }).join('') + '</tbody></table>';
    }
    list();
  }

  /* The aim, the try-it inputs and the book's place, above the boxes: <div class="wb-aim" data-wb="p20"></div> */
  function aim(div) {
    var p = byId(div.getAttribute('data-wb')); if (!p) return;
    div.innerHTML = '<p><b>Aim (the syllabus):</b> ' + esc(p.title) + '.</p><p><b>Test it with:</b> ' + p.tries.map(esc).join('; ') +
      '.</p><p><b>Stuck?</b> The book works this program in ' + esc(p.book) + '. Read it there, close the book, and write your own.</p>';
  }

  var api = { KEY: KEY, PROGRAMS: PROGRAMS, FIELDS: FIELDS, STUDENT: STUDENT, empty: empty, clean: clean, load: load, save: save,
              done: done, started: started, printHTML: printHTML, entry: entry, start: start, aim: aim };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Workbook = api;
  if (typeof document !== 'undefined') {
    var go = function () {
      Array.prototype.forEach.call(document.querySelectorAll('.wb-aim'), aim);
      Array.prototype.forEach.call(document.querySelectorAll('.wb-entry'), entry);
      Array.prototype.forEach.call(document.querySelectorAll('.wb-start'), start);
    };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  }
})(typeof window !== 'undefined' ? window : globalThis);
