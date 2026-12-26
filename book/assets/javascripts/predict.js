/* "Predict, then run" (Part D, Chapter 21; plan part-d-plan-v51-2.md, step 5; 26 Dec 2026). Each item of a page is
   <div class="pr-item" data-pr="ch08-03"> with the code, two boxes (My prediction, What Python gave) and a hidden
   <pre class="pr-ans"> holding what Python 3.12 printed (made at build time by tools/predict_pages.py).
   The two boxes are kept in this browser only (localStorage), as the workbook. "Show Python's answer" shows the hidden
   answer and says whether the prediction matched it. Tested by tools/predict_test.js. */
(function (root) {
  'use strict';
  var KEY = 'cbse11-predict-then-run';

  function norm(s) {                       /* lines without spaces at the ends, empty lines at the ends dropped */
    return String(s || '').replace(/\r/g, '').split('\n').map(function (l) { return l.trim(); }).join('\n').trim();
  }
  /* The prediction matches when it is the same text, or, for an error, the error's name alone. */
  function matches(pred, ans) {
    var p = norm(pred), a = norm(ans);
    if (!p) return false;
    if (p === a) return true;
    var last = a.split('\n').pop(), m = /^([A-Za-z]+Error)\b/.exec(last);
    if (!m) return false;                  /* not an error: only the same text matches */
    return p === m[1] || p === last || p === a.split('\n').slice(0, -1).concat(m[1]).join('\n');
  }
  function load(st) { try { return JSON.parse(st.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function save(st, d) { st.setItem(KEY, JSON.stringify(d)); }

  function item(div) {
    var id = div.getAttribute('data-pr'), st = root.localStorage, d = load(st)[id] || {};
    var pred = div.querySelector('.pr-pred'), got = div.querySelector('.pr-got'), btn = div.querySelector('.pr-show'),
        ans = div.querySelector('.pr-ans'), say = div.querySelector('.pr-say');
    pred.value = d.p || ''; got.value = d.g || '';
    function keep() {
      var all = load(st); all[id] = { p: pred.value, g: got.value };
      try { save(st, all); } catch (e) { say.textContent = 'Could not save: this browser does not allow it.'; }
    }
    pred.addEventListener('input', keep); got.addEventListener('input', keep);
    btn.addEventListener('click', function () {
      if (!norm(pred.value)) { say.textContent = 'Write your prediction first: guessing after seeing the answer teaches nothing.'; return; }
      ans.hidden = false; btn.hidden = true;
      say.textContent = matches(pred.value, ans.textContent) ? 'Your prediction matches what Python gives.' :
        'Not the same: compare them line by line, and find the rule that explains Python’s answer.';
    });
  }

  var api = { KEY: KEY, norm: norm, matches: matches };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Predict = api;
  if (typeof document !== 'undefined') {
    var go = function () { Array.prototype.forEach.call(document.querySelectorAll('.pr-item'), item); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  }
})(typeof window !== 'undefined' ? window : globalThis);
