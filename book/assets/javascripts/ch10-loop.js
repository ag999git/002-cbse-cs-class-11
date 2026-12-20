/* Chapter 10: "Watch the loop" (2 Dec 2026; online plan ch10-online-plan-v4-1.md, O10).
   Chapter 9's "Which branch runs?" (ch09-branch.js) extended for loops by tools/ch10_make_js.py: the inputs are one
   list read one by one as the program reads them, print()'s end, len() and the letters of a string, and a trace table
   that grows one iteration at a time. Tested against Python by tools/ch10_player.py (node) on every program;
   the page by tools/ch10_page_test.js. Used by: see-it-watch-the-loop. */
(function (root) {
  'use strict';

  /* ---------------------------------------------------------------- values as Python has them */
  function isInt(v) { return typeof v === 'bigint'; }
  function isNum(v) { return typeof v === 'bigint' || typeof v === 'number' || typeof v === 'boolean'; }
  function fmtFloat(v) {
    if (!isFinite(v)) return isNaN(v) ? 'nan' : (v > 0 ? 'inf' : '-inf');
    var a = Math.abs(v);
    if (a !== 0 && (a >= 1e16 || a < 1e-4)) return v.toExponential().replace(/e([+-])(\d)$/, 'e$10$2');
    if (Number.isInteger(v)) return (Object.is(v, -0) ? '-' : '') + v.toFixed(1);
    return String(v);
  }
  function fmt(v) {                       /* str(v) */
    if (typeof v === 'bigint') return v.toString();
    if (typeof v === 'boolean') return v ? 'True' : 'False';
    if (typeof v === 'number') return fmtFloat(v);
    return String(v);
  }
  function shown(v) {                     /* a value in the walk-through: strings in quotes */
    return typeof v === 'string' ? '"' + v + '"' : fmt(v);
  }
  function truthy(v) {
    if (typeof v === 'bigint') return v !== 0n;
    if (typeof v === 'string') return v.length > 0;
    return !!v;
  }
  function pyEq(a, b) {
    if (isNum(a) && isNum(b)) {
      if (typeof a === 'boolean') a = a ? 1n : 0n;
      if (typeof b === 'boolean') b = b ? 1n : 0n;
      if (isInt(a) && isInt(b)) return a === b;
      return Number(a) === Number(b);
    }
    return a === b;
  }
  function err(msg) { var e = new Error(msg); e.py = true; return e; }
  function nums(a, b) {
    if (typeof a === 'boolean') a = a ? 1n : 0n;
    if (typeof b === 'boolean') b = b ? 1n : 0n;
    if (isInt(a) && isInt(b)) return [a, b, true];
    return [Number(a), Number(b), false];
  }
  function arith(op, a, b) {
    if (op === '+' && typeof a === 'string' && typeof b === 'string') return a + b;
    if (op === '*' && (typeof a === 'string') !== (typeof b === 'string')) {   /* str * int, int * str */
      var txt = typeof a === 'string' ? a : b, times = typeof a === 'string' ? b : a;
      if (!isInt(times)) throw err("TypeError: can't multiply sequence by non-int of type '" + (typeof times === 'number' ? 'float' : 'str') + "'");
      return Number(times) > 0 ? txt.repeat(Number(times)) : '';
    }
    if (!isNum(a) || !isNum(b)) throw err('TypeError: unsupported operand type(s) for ' + op);
    var p = nums(a, b), x = p[0], y = p[1], ints = p[2];
    switch (op) {
      case '+': return x + y;
      case '-': return x - y;
      case '*': return x * y;
      case '/':
        if (Number(y) === 0) throw err('ZeroDivisionError: ' + (ints ? '' : 'float ') + 'division by zero');
        return Number(x) / Number(y);
      case '//':
        if (ints) {
          if (y === 0n) throw err('ZeroDivisionError: integer division or modulo by zero');
          var q = x / y;
          if ((x % y !== 0n) && ((x < 0n) !== (y < 0n))) q -= 1n;
          return q;
        }
        if (y === 0) throw err('ZeroDivisionError: float floor division by zero');
        return Math.floor(x / y);
      case '%':
        if (ints) {
          if (y === 0n) throw err('ZeroDivisionError: integer division or modulo by zero');
          var r = x % y;
          if (r !== 0n && ((r < 0n) !== (y < 0n))) r += y;
          return r;
        }
        if (y === 0) throw err('ZeroDivisionError: float modulo');
        var m = x % y;
        if (m !== 0 && ((m < 0) !== (y < 0))) m += y;
        return m;
      case '**':
        if (ints && y >= 0n) return x ** y;
        if (Number(x) < 0 && !Number.isInteger(Number(y))) throw err('a complex number: this page shows real numbers only');
        if (Number(x) === 0 && Number(y) < 0) throw err('ZeroDivisionError: 0.0 cannot be raised to a negative power');
        return Math.pow(Number(x), Number(y));
    }
    throw err('unknown operator ' + op);
  }
  function compare(op, a, b) {
    if (op === '==') return pyEq(a, b);
    if (op === '!=') return !pyEq(a, b);
    if (isNum(a) && isNum(b)) {
      if (typeof a === 'boolean') a = a ? 1n : 0n;
      if (typeof b === 'boolean') b = b ? 1n : 0n;
    } else if (typeof a !== typeof b) {
      throw err("TypeError: '" + op + "' not supported between a " + (typeof a === 'string' ? 'str' : 'number') +
                ' and a ' + (typeof b === 'string' ? 'str' : 'number'));
    }
    switch (op) {
      case '<': return a < b;
      case '<=': return a <= b;
      case '>': return a > b;
      case '>=': return a >= b;
    }
  }

  /* 19 Dec 2026 (book v9, Q21): `in` and `not in` with strings, as Python */
  function member(op, a, b) {
    if (typeof b !== 'string') throw err("TypeError: argument of type '" + (typeof b === 'boolean' ? 'bool' : isInt(b) ? 'int' : 'float') + "' is not iterable");
    if (typeof a !== 'string') throw err("TypeError: 'in <string>' requires string as left operand, not " + (typeof a === 'boolean' ? 'bool' : isInt(a) ? 'int' : 'float'));
    var r = b.indexOf(a) >= 0;
    return op === 'in' ? r : !r;
  }

  /* ---------------------------------------------------------------- the expression reader */
  function tokens(s) {
    var out = [], i = 0, m;
    var re = /\s*(?:(\d+\.\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?|\d+[eE][-+]?\d+)|(\d+)|('[^']*'|"[^"]*")|([A-Za-z_]\w*)|(\*\*|\/\/|==|!=|<=|>=|[-+*\/%<>(),\[\]]))/y;
    while (i < s.length) {
      re.lastIndex = i;
      m = re.exec(s);
      if (!m) { if (/^\s*$/.test(s.slice(i))) break; throw err('cannot read: ' + s.slice(i)); }
      i = re.lastIndex;
      if (m[1] !== undefined) out.push({ t: 'num', v: parseFloat(m[1]) });
      else if (m[2] !== undefined) out.push({ t: 'num', v: BigInt(m[2]) });
      else if (m[3] !== undefined) out.push({ t: 'str', v: m[3].slice(1, -1) });
      else if (m[4] !== undefined) out.push({ t: 'name', v: m[4] });
      else out.push({ t: 'op', v: m[5] });
    }
    return out;
  }
  var FUN = {
    str: function (a) { return fmt(a[0]); },
    len: function (a) { if (typeof a[0] !== 'string') throw err('TypeError: object has no len()'); return BigInt(Array.from(a[0]).length); },
    abs: function (a) { var v = a[0]; return isInt(v) ? (v < 0n ? -v : v) : Math.abs(Number(v)); },
    float: function (a) { return Number(a[0]); },
    int: function (a) { var v = a[0]; return isInt(v) ? v : BigInt(Math.trunc(Number(v))); }
  };
  function evaluate(src, env) {
    var tk = tokens(src), pos = 0;
    function peek() { return tk[pos]; }
    function take(v) { var t = tk[pos]; if (!t || (v && t.v !== v)) throw err('cannot read: ' + src); pos++; return t; }
    function isOp(v) { var t = peek(); return t && t.t !== 'str' && t.v === v; }
    function orE() { var a = andE(); while (isOp('or')) { take(); var b = andE(); a = truthy(a) ? a : b; } return a; }
    function andE() { var a = notE(); while (isOp('and')) { take(); var b = notE(); a = truthy(a) ? b : a; } return a; }
    function notE() { if (isOp('not')) { take(); return !truthy(notE()); } return cmpE(); }
    function cmpE() {
      var a = addE(), result = null;
      while (peek() && ((peek().t === 'op' && ['==', '!=', '<', '<=', '>', '>='].indexOf(peek().v) >= 0) || isOp('in') ||
             (isOp('not') && tk[pos + 1] && tk[pos + 1].t === 'name' && tk[pos + 1].v === 'in'))) {
        var op = take().v;
        if (op === 'not') { take('in'); op = 'not in'; }
        var b = addE();
        var r = (op === 'in' || op === 'not in') ? member(op, a, b) : compare(op, a, b);
        result = result === null ? r : (result && r);
        a = b;
      }
      return result === null ? a : result;
    }
    function addE() {
      var a = mulE();
      while (peek() && peek().t === 'op' && (peek().v === '+' || peek().v === '-')) { var op = take().v; a = arith(op, a, mulE()); }
      return a;
    }
    function mulE() {
      var a = unE();
      while (peek() && peek().t === 'op' && ['*', '/', '//', '%'].indexOf(peek().v) >= 0) { var op = take().v; a = arith(op, a, unE()); }
      return a;
    }
    function unE() {
      if (isOp('-')) { take(); var v = unE(); if (typeof v === 'boolean') v = v ? 1n : 0n; return -v; }
      if (isOp('+')) { take(); return unE(); }
      return powE();
    }
    function powE() {
      var a = atom();
      if (isOp('**')) { take(); return arith('**', a, unE()); }
      return a;
    }
    function atom() {
      var t = take();
      if (t.t === 'num' || t.t === 'str') return t.v;
      if (t.t === 'op' && t.v === '(') { var v = orE(); take(')'); return v; }
      if (t.t === 'name') {
        if (t.v === 'True') return true;
        if (t.v === 'False') return false;
        if (isOp('(')) {
          take('(');
          var args = [];
          if (!isOp(')')) { args.push(orE()); while (isOp(',')) { take(); args.push(orE()); } }
          take(')');
          if (!FUN[t.v]) throw err('unknown function ' + t.v);
          return FUN[t.v](args);
        }
        if (!env.has(t.v)) throw err("NameError: name '" + t.v + "' is not defined");
        var val = env.get(t.v);
        while (isOp('[')) {                 /* s[k]: one letter of a string */
          take('['); var k = orE(); take(']');
          var chars = Array.from(String(val)), i = Number(k);
          if (i < 0) i += chars.length;
          if (i < 0 || i >= chars.length) throw err('IndexError: string index out of range');
          val = chars[i];
        }
        return val;
      }
      throw err('cannot read: ' + src);
    }
    var v = orE();
    if (pos !== tk.length) throw err('cannot read: ' + src);
    return v;
  }
  function splitTop(s) {                   /* "b, a" -> ["b", "a"] (commas outside brackets and quotes) */
    var parts = [], depth = 0, q = null, cur = '';
    for (var i = 0; i < s.length; i++) {
      var c = s[i];
      if (q) { if (c === q) q = null; }
      else if (c === '"' || c === "'") q = c;
      else if (c === '(') depth++;
      else if (c === ')') depth--;
      else if (c === ',' && depth === 0) { parts.push(cur); cur = ''; continue; }
      cur += c;
    }
    parts.push(cur);
    return parts.map(function (p) { return p.trim(); });
  }
  function execute(code, env) {
    code.split(/\n|;/).forEach(function (line) {
      line = line.trim();
      if (!line) return;
      var m = /^([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)\s*=(?!=)\s*(.+)$/.exec(line);
      if (!m) throw err('cannot read: ' + line);
      var names = m[1].split(',').map(function (s) { return s.trim(); });
      if (names.length === 1) { env.set(names[0], evaluate(m[2], env)); return; }
      var vals = splitTop(m[2]).map(function (e) { return evaluate(e, env); });
      if (vals.length !== names.length) throw err('ValueError: the number of names and values differ');
      names.forEach(function (n, i) { env.set(n, vals[i]); });
    });
  }

  /* ---------------------------------------------------------------- typed inputs, converted as the program does */
  function convert(kind, text) {
    var s = String(text);
    if (kind === 'str') return { value: s };
    if (kind === 'bool') {
      if (s.trim() === 'True') return { value: true };
      if (s.trim() === 'False') return { value: false };
      return { error: 'Type True or False (with a capital letter): this value is written in the program, not read by input().' };
    }
    var t = s.trim();
    if (kind === 'int') {
      if (/^[-+]?\d+(_\d+)*$/.test(t)) return { value: BigInt(t.replace(/_/g, '')) };
      return { error: "ValueError: invalid literal for int() with base 10: '" + s + "'" };
    }
    if (/^[-+]?((\d+(_\d+)*)(\.(\d+(_\d+)*)?)?|\.\d+(_\d+)*)([eE][-+]?\d+(_\d+)*)?$/.test(t)) return { value: parseFloat(t.replace(/_/g, '')) };
    if (/^[-+]?(inf|infinity|nan)$/i.test(t)) return { value: /nan/i.test(t) ? NaN : (t[0] === '-' ? -Infinity : Infinity) };
    return { error: "ValueError: could not convert string to float: '" + s + "'" };
  }

  /* ---------------------------------------------------------------- the machine: one box at a time */
  var WORD = /(?<![\p{L}\p{N}_])([A-Za-z_][\p{L}\p{N}_]*)(?![\p{L}\p{N}_])/gu;
  function sub(s, env) {
    return s.replace(WORD, function (w, name, at, whole) {
      if (!env.has(name)) return w;
      var v = env.get(name), t = shown(v), before = at > 0 ? whole[at - 1] : ' ';
      var neg = (typeof v === 'bigint' && v < 0n) || (typeof v === 'number' && (v < 0 || Object.is(v, -0)));
      return neg && !/[\s(]/.test(before) ? '(' + t + ')' : t;
    });
  }
  var LIMIT = 3000;
  function Machine(item, typed) {
    this.a = item; this.values = typed.slice(); this.env = new Map(); this.text = ''; this.out = []; this.rows = [];
    this.iters = []; this.turns = {};
    this.n = 1; this.done = false; this.error = null; this.count = 0;
  }
  Machine.prototype.visible = function () {      /* the variables a reader sees (not the helpers _s, _k) */
    var v = []; this.env.forEach(function (val, k) { if (k[0] !== '_') v.push([k, val]); }); return v;
  };
  Machine.prototype.lines = function () {        /* what is on the screen, line by line */
    var t = this.text.split('\n'); if (t.length && t[t.length - 1] === '') t.pop(); return t;
  };
  Machine.prototype.node = function (n) { return this.a.nodes[String(n)]; };
  Machine.prototype.step = function () {
    if (this.done) return null;
    if (++this.count > LIMIT) { this.done = true; this.error = 'Stopped after ' + LIMIT + ' boxes: this loop may never end (an infinite loop). In IDLE you would press Ctrl+C.'; return null; }
    var x = this.node(this.n), env = this.env, before = new Map(env), what = '', next = x.next;
    try {
      if (x.kind === 'start') what = 'begin';
      else if (x.kind === 'stop') { this.done = true; what = 'end'; }
      else if (x.kind === 'input') {
        var got = [];
        for (var i = 0; i < x.reads.length; i++) {
          if (!this.values.length) throw err('EOFError: EOF when reading a line');
          var c = convert(this.a.kinds[x.reads[i]], this.values.shift());
          if (c.error) throw err(c.error);
          env.set(x.reads[i], c.value);
          got.push(x.reads[i] + ' = ' + shown(env.get(x.reads[i])));
        }
        what = got.join(', ');
      } else if (x.kind === 'process') {
        execute(x['do'], env);
        var ch = [];
        env.forEach(function (v, k) { if (k[0] !== '_' && (!before.has(k) || !pyEq(before.get(k), v))) ch.push(k + ' = ' + shown(v)); });
        what = ch.join(', ');
        var t = x.text;
        if (t.indexOf('\n') < 0 && t.split('=').length === 2 && t.indexOf(',') < 0) {
          var parts = t.split('=').map(function (p) { return p.trim(); });
          var rhs = sub(parts[1], before), nv = env.get(parts[0]);
          what = rhs.trim() === shown(nv) ? parts[0] + ' = ' + shown(nv) : rhs + ' = ' + shown(nv);
        }
      } else if (x.kind === 'output') {
        var val = fmt(evaluate(x.show, env)), end = x.end === undefined ? '\n' : x.end;
        this.text += val + end;
        this.out = this.lines();
        what = 'prints ' + (val === '' ? '(nothing)' : val) + (end === '' ? ', no new line' : end === ' ' ? ', then a space' : '');
      } else if (x.kind === 'decision') {
        var yes = truthy(evaluate(x.test, env));
        what = (x.text === 'An item\nleft?' ? 'An item left' : sub(x.text.replace(/\n/g, ' ').replace(/\?+$/, ''), env)) + '? ' + (yes ? 'Yes' : 'No');
        next = yes ? x.yes : x.no;
      }
    } catch (e) {
      this.done = true; this.error = (e && e.py) ? e.message : String(e);
      return null;
    }
    var row = { box: x.num, lines: this.a.lines[String(x.num)] || [], what: what };
    this.rows.push(row);
    if (x.head) {                                /* the trace table: one row each time a loop's test is asked */
      var key = String(x.head);
      this.turns[key] = (this.turns[key] || 0) + 1;
      this.iters.push({ head: x.head, turn: this.turns[key], test: x.kind === 'decision' ? (next === x.yes ? 'Yes' : 'No') : '–',
                        vars: this.visible().map(function (p) { return [p[0], shown(p[1])]; }) });
    }
    if (!this.done) this.n = next;
    return row;
  };
  Machine.prototype.runAll = function () { while (!this.done) this.step(); return this; };
  function start(item, texts) {             /* texts: what is typed, in the order the program reads it */
    return { machine: new Machine(item, texts) };
  }
  function split(s) { s = String(s).trim(); return s === '' ? [] : s.split(',').map(function (p) { return p.trim(); }); }

  /* ---------------------------------------------------------------- the page */
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;'); }
  function page(data, ids) {
    var $ = function (k) { return document.getElementById(ids[k]); };
    var sel = $('select'), m = null;
    function item() { return data[sel.value]; }
    function fields() {
      var it = item();
      if (!it.names.length) { $('inputs').innerHTML = '<i>This program reads nothing: its values are written in it.</i>'; return; }
      $('inputs').innerHTML = '<label class="ch09-in">Inputs, in the order the program reads them, separated by commas <small>(' +
        it.names.map(function (n) { return esc(n) + ': ' + ({ int: 'whole number', float: 'number', str: 'any text' })[it.kinds[n]]; })
          .filter(function (v, i, a) { return a.indexOf(v) === i; }).join('; ') +
        ')</small><br><input type="text" id="' + ids.inputs + '-0" value="' + esc(it.example.join(', ')) + '" spellcheck="false" autocomplete="off" style="width:100%"></label>';
    }
    function typed() { var el = document.getElementById(ids.inputs + '-0'); return el ? split(el.value) : []; }
    function draw() {
      var it = item();
      var cur = m && !m.done ? m.n : (m && m.rows.length ? m.rows[m.rows.length - 1].box : null);
      var seen = {}, seenLines = {};
      if (m) m.rows.forEach(function (r) { seen[r.box] = true; r.lines.forEach(function (l) { seenLines[l] = true; }); });
      var html = '<img src="' + it.img + '" alt="Flowchart: ' + esc(it.title) + '" style="width:100%;display:block">';
      Object.keys(it.nodes).forEach(function (k) {
        var b = it.box[k];
        var style = 'position:absolute;left:' + b[0] + '%;top:' + b[1] + '%;width:' + b[2] + '%;height:' + b[3] + '%;border-radius:6px;pointer-events:none;';
        if (String(cur) === k) html += '<div class="ch09-now" style="' + style + 'border:4px solid #C55A11;box-shadow:0 0 0 4px rgba(197,90,17,.25)"></div>';
        else if (seen[k]) html += '<div style="' + style + 'background:rgba(197,90,17,.16)"></div>';
      });
      $('picture').innerHTML = '<div style="position:relative">' + html + '</div>';
      var curLines = {};
      if (cur !== null) (it.lines[String(cur)] || []).forEach(function (l) { curLines[l] = true; });
      $('code').innerHTML = '<pre class="ch09-code"><code>' + it.program.map(function (ln, i) {
        var n = i + 1, cls = curLines[n] ? ' class="ch09-line-now"' : (seenLines[n] ? ' class="ch09-line-run"' : '');
        return '<span' + cls + '><span class="ch09-ln">' + (n < 10 ? ' ' : '') + n + '</span>  ' + esc(ln) + '</span>';
      }).join('\n') + '</code></pre>';
      var rows = m ? m.rows : [];
      $('table').innerHTML = '<table><thead><tr><th>Box</th><th>Line</th><th>What happens</th></tr></thead><tbody>' +
        rows.map(function (r, i) {
          return '<tr' + (i === rows.length - 1 ? ' class="ch09-row-now"' : '') + '><td>' + r.box + '</td><td>' +
                 (r.lines.length ? r.lines.join(', ') : '–') + '</td><td>' + esc(r.what) + '</td></tr>';
        }).join('') + '</tbody></table>';
      var v = [];
      if (m) m.visible().forEach(function (p) { v.push('<b>' + esc(p[0]) + '</b> = ' + esc(shown(p[1]))); });
      var its = m ? m.iters : [], names = [];
      its.forEach(function (r) { r.vars.forEach(function (p) { if (names.indexOf(p[0]) < 0) names.push(p[0]); }); });
      $('trace').innerHTML = its.length ? '<table><thead><tr><th>Loop (line)</th><th>Iteration</th><th>Test</th>' +
        names.map(function (n) { return '<th>' + esc(n) + '</th>'; }).join('') + '</tr></thead><tbody>' +
        its.map(function (r, i) {
          var d = {}; r.vars.forEach(function (p) { d[p[0]] = p[1]; });
          return '<tr' + (i === its.length - 1 ? ' class="ch09-row-now"' : '') + '><td>' + r.head + '</td><td>' + r.turn + '</td><td>' + r.test + '</td>' +
                 names.map(function (n) { return '<td>' + (n in d ? esc(d[n]) : '') + '</td>'; }).join('') + '</tr>';
        }).join('') + '</tbody></table>' : '<i>The trace table grows here, one row each time a loop asks its test.</i>';
      $('vars').innerHTML = v.length ? v.join(' &nbsp;·&nbsp; ') : '<i>no variables yet</i>';
      $('output').innerHTML = m && m.out.length ? m.out.map(esc).join('<br>') : '<i>nothing printed yet</i>';
      if (m && m.error) $('message').innerHTML = '<b>Stopped:</b> ' + esc(m.error);
      else if (m && m.done) $('message').innerHTML = '<b>Stop reached</b> after ' + m.rows.length + ' boxes. The boxes and lines that ran are shaded; the others did not run for these inputs.';
      else if (m) $('message').innerHTML = 'Next: box <b>' + m.n + '</b>' + ((it.lines[String(m.n)] || []).length ? ', line ' + it.lines[String(m.n)].join(', ') : '') + '. Press <b>Next step</b>.';
    }
    function begin() {
      var r = start(item(), typed());
      if (r.error) { m = null; draw(); $('message').innerHTML = esc(r.error); return false; }
      m = r.machine; return true;
    }
    function choose() { m = null; fields(); draw(); $('message').innerHTML = esc(item().hint); $('where').innerHTML = esc(item().where); }
    sel.onchange = choose;
    $('next').onclick = function () { if (!m || m.done) { if (!begin()) return; } m.step(); draw(); };
    $('all').onclick = function () { if (!m || m.done) { if (!begin()) return; } m.runAll(); draw(); };
    $('reset').onclick = function () { if (begin()) { draw(); $('message').innerHTML = 'At Start. Press <b>Next step</b>.'; } };
    choose();
  }

  var api = { fmt: fmt, shown: shown, evaluate: evaluate, execute: execute, convert: convert, Machine: Machine, start: start, split: split, page: page };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch10 = api;
})(typeof window !== 'undefined' ? window : globalThis);
