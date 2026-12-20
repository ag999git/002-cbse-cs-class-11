"""Write book/assets/javascripts/ch10-loop.js = ch09-branch.js extended for loops (2 Dec 2026; online plan O10,
"Watch the loop"). Run from the repository root:  python tools/ch10_make_js.py
Changes, each asserted:
  * the typed inputs are one list (a loop reads input() many times), converted WHEN READ, as int(input()) does;
    nothing left to read -> Python's "EOFError: EOF when reading a line";
  * print()'s end: an output box carries `end` ("" or " " keeps the line open);
  * len(), and s[k] for the letters of a string (helper names _s, _k are hidden from the reader);
  * the trace table grows one iteration at a time: a row each time a loop's test is asked (or a while True loop
    starts its body again), with the variables at that moment;
  * a loop that never stops is stopped after 3,000 boxes, with a message."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
J = ROOT / 'book' / 'assets' / 'javascripts'
s = (J / 'ch09-branch.js').read_text(encoding='utf-8')


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)


rep(s[:s.index('(function (root) {')],
    '/* Chapter 10: "Watch the loop" (2 Dec 2026; online plan ch10-online-plan-v4-1.md, O10).\n'
    '   Chapter 9\'s "Which branch runs?" (ch09-branch.js) extended for loops by tools/ch10_make_js.py: the inputs are one\n'
    '   list read one by one as the program reads them, print()\'s end, len() and the letters of a string, and a trace table\n'
    '   that grows one iteration at a time. Tested against Python by tools/ch10_player.py (node) on every program;\n'
    '   the page by tools/ch10_page_test.js. Used by: see-it-watch-the-loop. */\n')
rep("|(\\*\\*|\\/\\/|==|!=|<=|>=|[-+*\\/%<>(),]))/y;", "|(\\*\\*|\\/\\/|==|!=|<=|>=|[-+*\\/%<>(),\\[\\]]))/y;")
rep("    str: function (a) { return fmt(a[0]); },", "    str: function (a) { return fmt(a[0]); },\n"
    "    len: function (a) { if (typeof a[0] !== 'string') throw err('TypeError: object has no len()'); return BigInt(Array.from(a[0]).length); },")
rep("        if (!env.has(t.v)) throw err(\"NameError: name '\" + t.v + \"' is not defined\");\n        return env.get(t.v);",
    "        if (!env.has(t.v)) throw err(\"NameError: name '\" + t.v + \"' is not defined\");\n"
    "        var val = env.get(t.v);\n"
    "        while (isOp('[')) {                 /* s[k]: one letter of a string */\n"
    "          take('['); var k = orE(); take(']');\n"
    "          var chars = Array.from(String(val)), i = Number(k);\n"
    "          if (i < 0) i += chars.length;\n"
    "          if (i < 0 || i >= chars.length) throw err('IndexError: string index out of range');\n"
    "          val = chars[i];\n"
    "        }\n"
    "        return val;")
# the machine
rep("""  function Machine(item, values) {
    this.a = item; this.values = values.slice(); this.env = new Map(); this.out = []; this.rows = [];
    this.n = 1; this.done = false; this.error = null; this.count = 0;
  }""", """  var LIMIT = 3000;
  function Machine(item, typed) {
    this.a = item; this.values = typed.slice(); this.env = new Map(); this.text = ''; this.out = []; this.rows = [];
    this.iters = []; this.turns = {};
    this.n = 1; this.done = false; this.error = null; this.count = 0;
  }
  Machine.prototype.visible = function () {      /* the variables a reader sees (not the helpers _s, _k) */
    var v = []; this.env.forEach(function (val, k) { if (k[0] !== '_') v.push([k, val]); }); return v;
  };
  Machine.prototype.lines = function () {        /* what is on the screen, line by line */
    var t = this.text.split('\\n'); if (t.length && t[t.length - 1] === '') t.pop(); return t;
  };""")
rep("    if (++this.count > 500) { this.done = true; this.error = 'More than 500 steps.'; return null; }",
    "    if (++this.count > LIMIT) { this.done = true; this.error = 'Stopped after ' + LIMIT + ' boxes: this loop may never end (an infinite loop). In IDLE you would press Ctrl+C.'; return null; }")
rep("""        for (var i = 0; i < x.reads.length; i++) {
          env.set(x.reads[i], this.values.shift());
          got.push(x.reads[i] + ' = ' + shown(env.get(x.reads[i])));
        }""", """        for (var i = 0; i < x.reads.length; i++) {
          if (!this.values.length) throw err('EOFError: EOF when reading a line');
          var c = convert(this.a.kinds[x.reads[i]], this.values.shift());
          if (c.error) throw err(c.error);
          env.set(x.reads[i], c.value);
          got.push(x.reads[i] + ' = ' + shown(env.get(x.reads[i])));
        }""")
rep("""        env.forEach(function (v, k) { if (!before.has(k) || !pyEq(before.get(k), v)) ch.push(k + ' = ' + shown(v)); });""",
    """        env.forEach(function (v, k) { if (k[0] !== '_' && (!before.has(k) || !pyEq(before.get(k), v))) ch.push(k + ' = ' + shown(v)); });""")
rep("""        var val = fmt(evaluate(x.show, env));
        this.out.push(val);
        what = 'prints ' + val;""", """        var val = fmt(evaluate(x.show, env)), end = x.end === undefined ? '\\n' : x.end;
        this.text += val + end;
        this.out = this.lines();
        what = 'prints ' + (val === '' ? '(nothing)' : val) + (end === '' ? ', no new line' : end === ' ' ? ', then a space' : '');""")
rep("""        var yes = truthy(evaluate(x.test, env));
        what = sub(x.text.replace(/\\n/g, ' ').replace(/\\?+$/, ''), env) + '? ' + (yes ? 'Yes' : 'No');
        next = yes ? x.yes : x.no;""", """        var yes = truthy(evaluate(x.test, env));
        what = (x.text === 'An item\\nleft?' ? 'An item left' : sub(x.text.replace(/\\n/g, ' ').replace(/\\?+$/, ''), env)) + '? ' + (yes ? 'Yes' : 'No');
        next = yes ? x.yes : x.no;""")
rep("""    var row = { box: x.num, lines: this.a.lines[String(x.num)] || [], what: what };
    this.rows.push(row);""", """    var row = { box: x.num, lines: this.a.lines[String(x.num)] || [], what: what };
    this.rows.push(row);
    if (x.head) {                                /* the trace table: one row each time a loop's test is asked */
      var key = String(x.head);
      this.turns[key] = (this.turns[key] || 0) + 1;
      this.iters.push({ head: x.head, turn: this.turns[key], test: x.kind === 'decision' ? (next === x.yes ? 'Yes' : 'No') : '–',
                        vars: this.visible().map(function (p) { return [p[0], shown(p[1])]; }) });
    }""")
rep("""  function start(item, texts) {             /* texts: what was typed, one per input name */
    var vals = [];
    for (var i = 0; i < item.names.length; i++) {
      var c = convert(item.kinds[item.names[i]], texts[i]);
      if (c.error) return { error: item.names[i] + ': ' + c.error };
      vals.push(c.value);
    }
    return { machine: new Machine(item, vals) };
  }""", """  function start(item, texts) {             /* texts: what is typed, in the order the program reads it */
    return { machine: new Machine(item, texts) };
  }
  function split(s) { s = String(s).trim(); return s === '' ? [] : s.split(',').map(function (p) { return p.trim(); }); }""")
# the page: one input list, the trace table, helpers hidden, the printed text
rep("""    function fields() {
      var it = item();
      $('inputs').innerHTML = it.names.map(function (n, i) {
        return '<label class="ch09-in">' + esc(n) + ' <small>(' + ({ int: 'whole number', float: 'number', str: 'any text', bool: 'True or False' })[it.kinds[n]] +
               ')</small> <input type="text" id="' + ids.inputs + '-' + i + '" value="' + esc(it.example[i]) + '" spellcheck="false" autocomplete="off"></label>';
      }).join(' ');
    }
    function typed() { return item().names.map(function (n, i) { return document.getElementById(ids.inputs + '-' + i).value; }); }""",
    """    function fields() {
      var it = item();
      if (!it.names.length) { $('inputs').innerHTML = '<i>This program reads nothing: its values are written in it.</i>'; return; }
      $('inputs').innerHTML = '<label class="ch09-in">Inputs, in the order the program reads them, separated by commas <small>(' +
        it.names.map(function (n) { return esc(n) + ': ' + ({ int: 'whole number', float: 'number', str: 'any text' })[it.kinds[n]]; })
          .filter(function (v, i, a) { return a.indexOf(v) === i; }).join('; ') +
        ')</small><br><input type="text" id="' + ids.inputs + '-0" value="' + esc(it.example.join(', ')) + '" spellcheck="false" autocomplete="off" style="width:100%"></label>';
    }
    function typed() { var el = document.getElementById(ids.inputs + '-0'); return el ? split(el.value) : []; }""")
rep("""      var v = [];
      if (m) m.env.forEach(function (val, k) { v.push('<b>' + esc(k) + '</b> = ' + esc(shown(val))); });""",
    """      var v = [];
      if (m) m.visible().forEach(function (p) { v.push('<b>' + esc(p[0]) + '</b> = ' + esc(shown(p[1]))); });
      var its = m ? m.iters : [], names = [];
      its.forEach(function (r) { r.vars.forEach(function (p) { if (names.indexOf(p[0]) < 0) names.push(p[0]); }); });
      $('trace').innerHTML = its.length ? '<table><thead><tr><th>Loop (line)</th><th>Iteration</th><th>Test</th>' +
        names.map(function (n) { return '<th>' + esc(n) + '</th>'; }).join('') + '</tr></thead><tbody>' +
        its.map(function (r, i) {
          var d = {}; r.vars.forEach(function (p) { d[p[0]] = p[1]; });
          return '<tr' + (i === its.length - 1 ? ' class="ch09-row-now"' : '') + '><td>' + r.head + '</td><td>' + r.turn + '</td><td>' + r.test + '</td>' +
                 names.map(function (n) { return '<td>' + (n in d ? esc(d[n]) : '') + '</td>'; }).join('') + '</tr>';
        }).join('') + '</tbody></table>' : '<i>The trace table grows here, one row each time a loop asks its test.</i>';""")
rep("var api = { fmt: fmt, shown: shown, evaluate: evaluate, execute: execute, convert: convert, Machine: Machine, start: start, page: page };",
    "var api = { fmt: fmt, shown: shown, evaluate: evaluate, execute: execute, convert: convert, Machine: Machine, start: start, split: split, page: page };")
# 20 Dec 2026 (book v7, Q28 and Q29): a string repeated, " " * (n - r) and "*" * (2 * r - 1), as Python does it
rep("    if (op === '+' && typeof a === 'string' && typeof b === 'string') return a + b;",
    "    if (op === '+' && typeof a === 'string' && typeof b === 'string') return a + b;\n"
    "    if (op === '*' && (typeof a === 'string') !== (typeof b === 'string')) {   /* str * int, int * str */\n"
    "      var txt = typeof a === 'string' ? a : b, times = typeof a === 'string' ? b : a;\n"
    "      if (!isInt(times)) throw err(\"TypeError: can't multiply sequence by non-int of type '\" + (typeof times === 'number' ? 'float' : 'str') + \"'\");\n"
    "      return Number(times) > 0 ? txt.repeat(Number(times)) : '';\n"
    "    }")
rep("  root.Ch09 = api;", "  root.Ch10 = api;")
assert 'Ch09' not in s.replace('ch09-', '').replace('ch09_', ''), [l for l in s.split('\n') if 'Ch09' in l]
(J / 'ch10-loop.js').write_text(s, encoding='utf-8')
print('wrote ch10-loop.js', len(s.split(chr(10))), 'lines')
