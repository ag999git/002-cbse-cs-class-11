/* Chapter 7: the "Type detective" page (30 Nov 2026; online plan ch07-online-plan-v9-1.md, O4; benchmark BM5).
   detect(text, mode)
     mode 'value': text is a value written in a program (a literal): an int, float or complex number, a string in
                   quotes, True, False, None, or a list, tuple or dictionary of such single values.
     mode 'typed': text is what a user types at input(): the value is always the string of the typed characters.
   Returns {type, truth, int, float, str, bool, complex} as Python 3.12 shows them (repr of the result, or
   "ErrorName: message"), or {refused: msg} when Python would refuse the value, or {covered: false, note} for what this
   page does not handle (backslashes, digits of other scripts, sets, nested collections). No eval of typed text.
   Tested by tools/ch07_js_test.py against Python on thousands of values. */
(function (root) {
  'use strict';

  var D = '[0-9](?:_?[0-9])*';
  var EXP = '(?:[eE][-+]?' + D + ')';
  var FLOATLIT = '(?:' + D + '\\.(?:' + D + ')?' + EXP + '?|\\.' + D + EXP + '?|' + D + EXP + ')';
  var NUM = '(?:' + FLOATLIT + '|' + D + ')';
  var RE_INTLIT = new RegExp('^(?:0(?:_?0)*|[1-9](?:_?[0-9])*)$');
  var RE_FLOATLIT = new RegExp('^' + FLOATLIT + '$');
  var RE_INTSTR = new RegExp('^[-+]?' + D + '$');
  var RE_FLOATSTR = new RegExp('^[-+]?(?:' + NUM + '|(?:inf|infinity|nan))$', 'i');
  var SPECIAL = /^[-+]?(?:inf|infinity|nan)$/i;
  var WS = /^[ \t\n\r\f\v]+|[ \t\n\r\f\v]+$/g;

  // ---------------------------------------------------------------- Python's repr of numbers and strings
  function floatRepr(v) {
    if (isNaN(v)) return 'nan';
    if (v === Infinity) return 'inf';
    if (v === -Infinity) return '-inf';
    if (v === 0) return (1 / v < 0) ? '-0.0' : '0.0';
    var e = v.toExponential();                 // shortest digits that give back the same float
    var m = /^(-?)(\d)(?:\.(\d+))?e([-+]\d+)$/.exec(e);
    var sign = m[1], digits = m[2] + (m[3] || ''), exp = parseInt(m[4], 10);
    if (exp >= -4 && exp < 16) {
      var s;
      if (exp < 0) s = '0.' + '0'.repeat(-exp - 1) + digits;
      else if (digits.length <= exp + 1) s = digits + '0'.repeat(exp + 1 - digits.length) + '.0';
      else s = digits.slice(0, exp + 1) + '.' + digits.slice(exp + 1);
      return sign + s;
    }
    var mant = digits.length > 1 ? digits[0] + '.' + digits.slice(1) : digits;
    var es = Math.abs(exp) < 10 ? '0' + Math.abs(exp) : String(Math.abs(exp));
    return sign + mant + 'e' + (exp < 0 ? '-' : '+') + es;
  }
  function cpart(v) { var s = floatRepr(v); return s.slice(-2) === '.0' ? s.slice(0, -2) : s; }
  function complexRepr(re, im) {
    var negZero = re === 0 && 1 / re < 0;
    if (re === 0 && !negZero) return cpart(im) + 'j';
    var ims = cpart(im);
    var neg = ims[0] === '-';
    return '(' + cpart(re) + (neg ? '' : '+') + ims + 'j)';
  }
  function strRepr(s) {
    var q = (s.indexOf("'") >= 0 && s.indexOf('"') < 0) ? '"' : "'";
    var out = '';
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (c === '\\') out += '\\\\';
      else if (c === q) out += '\\' + q;
      else if (c === '\n') out += '\\n';
      else if (c === '\t') out += '\\t';
      else if (c === '\r') out += '\\r';
      else out += c;
    }
    return q + out + q;
  }

  // ---------------------------------------------------------------- values: {t: type, v: value}
  function repr(x) {
    switch (x.t) {
      case 'int': return x.v.toString();
      case 'float': return floatRepr(x.v);
      case 'complex': return complexRepr(x.re, x.im);
      case 'bool': return x.v ? 'True' : 'False';
      case 'NoneType': return 'None';
      case 'str': return strRepr(x.v);
      case 'list': return '[' + x.v.map(repr).join(', ') + ']';
      case 'tuple': return x.v.length === 1 ? '(' + repr(x.v[0]) + ',)' : '(' + x.v.map(repr).join(', ') + ')';
      case 'dict': return '{' + x.v.map(function (p) { return repr(p[0]) + ': ' + repr(p[1]); }).join(', ') + '}';
    }
  }
  function truth(x) {
    switch (x.t) {
      case 'int': return x.v !== 0n;
      case 'float': return x.v !== 0;
      case 'complex': return !(x.re === 0 && x.im === 0);
      case 'bool': return x.v;
      case 'NoneType': return false;
      case 'str': return x.v.length > 0;
      default: return x.v.length > 0;
    }
  }
  function err(name, msg) { return { error: name + ': ' + msg }; }

  function toInt(x) {
    switch (x.t) {
      case 'int': return { t: 'int', v: x.v };
      case 'bool': return { t: 'int', v: x.v ? 1n : 0n };
      case 'float':
        if (isNaN(x.v)) return err('ValueError', 'cannot convert float NaN to integer');
        if (!isFinite(x.v)) return err('OverflowError', 'cannot convert float infinity to integer');
        return { t: 'int', v: BigInt(Math.trunc(x.v)) };
      case 'str': {
        var s = x.v.replace(WS, '');
        if (!RE_INTSTR.test(s)) return err('ValueError', 'invalid literal for int() with base 10: ' + strRepr(x.v));
        return { t: 'int', v: BigInt(s.replace(/_/g, '')) };
      }
      default:
        return err('TypeError', "int() argument must be a string, a bytes-like object or a real number, not '" + x.t + "'");
    }
  }
  function strToFloat(s) {
    if (SPECIAL.test(s)) {
      var neg = s[0] === '-';
      return /nan/i.test(s) ? NaN : (neg ? -Infinity : Infinity);
    }
    return Number(s.replace(/_/g, ''));
  }
  function toFloat(x) {
    switch (x.t) {
      case 'float': return { t: 'float', v: x.v };
      case 'bool': return { t: 'float', v: x.v ? 1 : 0 };
      case 'int': {
        var f = Number(x.v);
        if (!isFinite(f)) return err('OverflowError', 'int too large to convert to float');
        return { t: 'float', v: f };
      }
      case 'str': {
        var s = x.v.replace(WS, '');
        if (!RE_FLOATSTR.test(s)) return err('ValueError', 'could not convert string to float: ' + strRepr(x.v));
        return { t: 'float', v: strToFloat(s) };
      }
      default:
        return err('TypeError', "float() argument must be a string or a real number, not '" + x.t + "'");
    }
  }
  var RE_CPLX = new RegExp('^(?:([-+]?(?:' + NUM + '|inf|infinity|nan))?([-+](?:' + NUM + '|inf|infinity|nan)?)?[jJ]|([-+]?(?:' + NUM + '|inf|infinity|nan)))$', 'i');
  function toComplex(x) {
    switch (x.t) {
      case 'complex': return { t: 'complex', re: x.re, im: x.im };
      case 'int': {
        var f = Number(x.v);
        if (!isFinite(f)) return err('OverflowError', 'int too large to convert to float');
        return { t: 'complex', re: f, im: 0 };
      }
      case 'float': return { t: 'complex', re: x.v, im: 0 };
      case 'bool': return { t: 'complex', re: x.v ? 1 : 0, im: 0 };
      case 'str': {
        var s = x.v.replace(WS, '');
        if (s[0] === '(' && s[s.length - 1] === ')') s = s.slice(1, -1).replace(WS, '');
        var m = RE_CPLX.exec(s);
        var bad = x.v.indexOf('_') >= 0            // Python 3.12 words the refusal differently when there is a '_'
          ? err('ValueError', 'could not convert string to complex: ' + strRepr(x.v))
          : err('ValueError', 'complex() arg is a malformed string');
        if (!m) return bad;
        if (m[3] !== undefined) return { t: 'complex', re: strToFloat(m[3]), im: 0 };
        if (m[2] === undefined) {                        // only an imaginary part: "4j", "-4j", "j"
          var only = m[1] === undefined ? '1' : m[1];
          if (only === '+' || only === '-') only += '1';
          return { t: 'complex', re: 0, im: strToFloat(only) };
        }
        if (m[1] === undefined) return bad;              // "+4j" handled above; here a sign alone is not allowed
        var imag = m[2].length === 1 ? m[2] + '1' : m[2];
        return { t: 'complex', re: strToFloat(m[1]), im: strToFloat(imag) };
      }
      default:
        return err('TypeError', "complex() first argument must be a string or a number, not '" + x.t + "'");
    }
  }

  // ---------------------------------------------------------------- reading a value written in a program
  function splitTop(s) {
    var parts = [], cur = '', q = null;
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (q) { cur += c; if (c === q) q = null; continue; }
      if (c === '"' || c === "'") { q = c; cur += c; continue; }
      if (c === ',') { parts.push(cur); cur = ''; continue; }
      cur += c;
    }
    if (q) return null;
    parts.push(cur);
    return parts;
  }
  function scalar(s) {
    s = s.trim();
    if (s === 'True' || s === 'False') return { t: 'bool', v: s === 'True' };
    if (s === 'None') return { t: 'NoneType' };
    var q = s[0];
    if ((q === '"' || q === "'") && s.length >= 2 && s[s.length - 1] === q) {
      var body = s.slice(1, -1);
      if (body.indexOf(q) >= 0) return { refused: true };
      if (body.indexOf('\\') >= 0) return { covered: false };
      return { t: 'str', v: body };
    }
    var neg = false, t = s;
    if (t[0] === '-' || t[0] === '+') { neg = t[0] === '-'; t = t.slice(1).trim(); }
    var cm = /^(.+?)\s*([-+])\s*(.+)[jJ]$/.exec(t);     // a + bj or a - bj
    if (cm && (RE_FLOATLIT.test(cm[1]) || RE_INTLIT.test(cm[1])) && (RE_FLOATLIT.test(cm[3]) || /^[0-9](?:_?[0-9])*$/.test(cm[3]))) {
      // Python works out a + bj as an addition: a (an int, so -0 is 0, or a float) plus the complex 0 + bj
      var a = Number(cm[1].replace(/_/g, ''));
      a = neg ? -a : a;
      if (RE_INTLIT.test(cm[1])) a = a + 0;
      var b = Number(cm[3].replace(/_/g, ''));
      return cm[2] === '+' ? { t: 'complex', re: a + 0, im: 0 + b } : { t: 'complex', re: a - 0, im: 0 - b };
    }
    if (/[jJ]$/.test(t)) {
      var b = t.slice(0, -1);
      if (RE_FLOATLIT.test(b) || /^[0-9](?:_?[0-9])*$/.test(b)) {
        var iv = Number(b.replace(/_/g, ''));
        return neg ? { t: 'complex', re: -0, im: -iv } : { t: 'complex', re: 0, im: iv };
      }
      return { refused: true };
    }
    if (RE_INTLIT.test(t)) { var v = BigInt(t.replace(/_/g, '')); return { t: 'int', v: neg ? -v : v }; }
    if (RE_FLOATLIT.test(t)) { var fv = Number(t.replace(/_/g, '')); return { t: 'float', v: neg ? -fv : fv }; }
    if (/^[0-9][0-9_]*$/.test(t)) return { refused: true };   // 007: leading zeros are refused in a program
    if (/^[0-9.]/.test(t)) return { refused: true };
    if (/^["']/.test(s) || /["']$/.test(s)) return { refused: true };            // a quote that is not closed
    if (!neg && /^[A-Za-z_][A-Za-z0-9_]*$/.test(t)) return { name: t };          // a name, not a value
    return { covered: false };
  }
  function literal(s) {
    s = s.trim();
    var open = s[0], close = s[s.length - 1];
    var kind = open === '[' && close === ']' ? 'list' : open === '(' && close === ')' ? 'tuple'
      : open === '{' && close === '}' ? 'dict' : null;
    if (!kind) {
      var top = splitTop(s);                        // 1, 234 without brackets is a tuple, as in a program
      if (top && top.length > 1) return literal('(' + s + ')');
      return scalar(s);
    }
    var inner = s.slice(1, -1).trim();
    if (/[\[\](){}]/.test(inner.replace(/(["'])(?:(?!\1).)*\1/g, ''))) return { covered: false };
    if (inner === '') return kind === 'dict' ? { t: 'dict', v: [] } : { t: kind, v: [] };
    var parts = splitTop(inner);
    if (!parts) return { refused: true };
    if (parts[parts.length - 1].trim() === '') parts.pop();                 // a trailing comma
    if (kind === 'tuple' && parts.length === 1 && !/,\s*$/.test(inner)) return literal(inner);   // (5) is just 5
    if (kind === 'dict') {
      var pairs = [];
      for (var i = 0; i < parts.length; i++) {
        var kv = splitColon(parts[i]);
        if (!kv) return { covered: false };
        var k = scalar(kv[0]), val = scalar(kv[1]);
        if (k.refused || val.refused) return { refused: true };
        if (k.covered === false || val.covered === false) return { covered: false };
        if (k.t === 'list' || k.t === 'dict' || k.t === 'float' || k.t === 'complex') return { covered: false };
        var found = -1;
        for (var j = 0; j < pairs.length; j++) if (repr(pairs[j][0]) === repr(k)) found = j;
        if (found >= 0) pairs[found][1] = val; else pairs.push([k, val]);   // a key written twice: the last value
      }
      return { t: 'dict', v: pairs };
    }
    var items = [];
    for (var n = 0; n < parts.length; n++) {
      if (parts[n].trim() === '') return { refused: true };
      var it = scalar(parts[n]);
      if (it.refused) return { refused: true };
      if (it.covered === false) return { covered: false };
      items.push(it);
    }
    return { t: kind, v: items };
  }
  function splitColon(p) {
    var q = null;
    for (var i = 0; i < p.length; i++) {
      var c = p[i];
      if (q) { if (c === q) q = null; continue; }
      if (c === '"' || c === "'") { q = c; continue; }
      if (c === ':') return [p.slice(0, i), p.slice(i + 1)];
    }
    return null;
  }

  // ---------------------------------------------------------------- the page's answer
  function show(r) { return r.error ? r.error : repr(r); }
  function detect(text, mode) {
    if (mode !== 'typed' && /\\/.test(text)) return { covered: false, note: 'In a program, a backslash starts an escape sequence (Chapter 12): not covered here.' };
    if (/[^\x00-\x7F]/.test(text) && /[\p{Nd}]/u.test(text.replace(/[0-9]/g, ''))) {
      return { covered: false, note: 'Digits of other scripts are not covered here.' };
    }
    var x;
    if (mode === 'typed') x = { t: 'str', v: text };
    else {
      x = literal(text);
      if (x.name) {
        var cap = { 'true': 'True', 'false': 'False', 'none': 'None' }[x.name.toLowerCase()];
        return { covered: false, name: true, note: (cap && cap !== x.name)
          ? x.name + ' is not a value: Python reads it as a name. The value is written ' + cap + ', with a capital letter (section 7.4).'
          : x.name + ' is not a value: without quotes Python reads it as a name (section 6.5), and stops with a NameError if no value was assigned to it. For text, put it in quotes: "' + x.name + '".' };
      }
      if (x.refused) return { refused: 'Python would refuse this value: it is not a valid value in a program.' };
      if (x.covered === false || !x.t) return { covered: false, note: 'This page covers numbers, text in quotes, True, False, None, and lists, tuples and dictionaries of them.' };
    }
    return {
      type: x.t, value: repr(x), truth: truth(x) ? 'True' : 'False',
      int: show(toInt(x)), float: show(toFloat(x)), str: strRepr(x.t === 'str' ? x.v : repr(x)),
      bool: truth(x) ? 'True' : 'False', complex: show(toComplex(x))
    };
  }

  // ---------------------------------------------------------------- the page
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function setup(ids) {
    if (typeof document === 'undefined') return;
    var inp = document.getElementById(ids.input), res = document.getElementById(ids.result);
    if (!inp || !res) return;
    function modeNow() {
      var r = document.querySelector('input[name="' + ids.mode + '"]:checked');
      return r ? r.value : 'value';
    }
    function update() {
      var t = inp.value, m = modeNow();
      if (t.trim() === '' && m === 'value') { res.innerHTML = '<p><em>Type a value above.</em></p>'; return; }
      var r = detect(t, m);
      if (r.refused) { res.innerHTML = '<p class="c7-refused">' + esc(r.refused) + '</p>'; return; }
      if (r.covered === false) { res.innerHTML = '<p><em>' + esc(r.note) + '</em></p>'; return; }
      var rows = [['Its type', r.type], ['Python shows it as', r.value], ['Truth value, bool()', r.truth],
        ['int()', r.int], ['float()', r.float], ['str()', r.str], ['complex()', r.complex]];
      res.innerHTML = '<table class="c7-table"><tbody>' + rows.map(function (row) {
        var cls = /Error:/.test(row[1]) ? ' class="c7-error"' : '';
        return '<tr><th>' + esc(row[0]) + '</th><td' + cls + '><code>' + esc(row[1]) + '</code></td></tr>';
      }).join('') + '</tbody></table>';
    }
    inp.addEventListener('input', update);
    document.querySelectorAll('input[name="' + ids.mode + '"]').forEach(function (b) { b.addEventListener('change', update); });
    document.querySelectorAll('[data-c7-try]').forEach(function (b) {
      b.addEventListener('click', function () {
        inp.value = b.getAttribute('data-c7-try');
        var m = document.querySelector('input[name="' + ids.mode + '"][value="' + b.getAttribute('data-c7-mode') + '"]');
        if (m) m.checked = true;
        update();
      });
    });
    update();
  }

  var api = { detect: detect, floatRepr: floatRepr, setup: setup };
  root.ch07detective = api;
  if (typeof document !== 'undefined') {
    var go = function () { setup({ input: 'c7-input', result: 'c7-result', mode: 'c7-mode' }); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
    if (root.document$ && root.document$.subscribe) root.document$.subscribe(go);   // Material's instant loading
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
