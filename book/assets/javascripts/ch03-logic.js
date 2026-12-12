/* Chapter 3: the five See-it pages (10 Dec 2026; Anurag: "v12 approved, start the chapter 3 website update").
   The expression reader below follows the book's own tool, 50-tools/boolean_lib.py, rule for rule:
     A' NOT (a prime after a letter or a bracket), · or * or . AND (letters side by side also mean AND), + OR,
     ⊕ XOR (at the level of OR, left to right), brackets, the constants 0 and 1; lowercase letters count as capitals.
   It is tested against boolean_lib on thousands of expressions (tools/ch03_js_test.py): the same tree, the same
   step columns, the same value in every row. Unlike boolean_lib, it refuses a character it does not know, so that
   a typing slip is shown, not skipped.
   The pages: switches and rows (3.1), the gate player (3.2), the staircase switches (3.4), the truth-table maker
   (3.5), De Morgan in Venn diagrams (3.6). Nothing is stored or sent. */
(function (root) {
  'use strict';

  /* ------------------------------------------------------------------ the tree */
  function Var(n) { return { k: 'var', n: n }; }
  function Const(v) { return { k: 'const', v: v }; }
  function Not(a) { return { k: 'not', a: a }; }
  function Nary(k, xs) { return { k: k, xs: xs }; }

  function tokens(s) {
    var t = [], i, c;
    s = String(s).replace(/\./g, '·').replace(/[’‘`]/g, "'").replace(/\^/g, '⊕');
    for (i = 0; i < s.length; i++) {
      c = s.charAt(i);
      if (/\s/.test(c)) continue;
      if (/[A-Za-z01()+·*⊕']/.test(c)) { t.push(c); continue; }
      throw new Error('The character "' + c + '" is not used in Boolean expressions. Use letters, 0, 1, ' +
                      "' for NOT, · or * for AND, + for OR, ⊕ (or ^) for XOR, and brackets.");
    }
    return t;
  }

  function parse(s) {
    var toks = tokens(s), pos = 0;
    if (!toks.length) throw new Error('Type an expression first, for example A·B + C\'.');
    function peek() { return pos < toks.length ? toks[pos] : null; }
    function eat(want) {
      var tok = toks[pos];
      if (tok === undefined) throw new Error(want === ')' ? 'A bracket was opened but never closed.'
                                                          : 'The expression stops too early.');
      if (want && tok !== want) throw new Error('Expected "' + want + '" but found "' + tok + '".');
      pos += 1;
      return tok;
    }
    function expr() {
      var xs = [term()], ops = [], node, i;
      while (peek() === '+' || peek() === '⊕') { ops.push(eat()); xs.push(term()); }
      if (!ops.length) return xs[0];
      node = xs[0];
      for (i = 0; i < ops.length; i++) {
        if (ops[i] === '+') node = Nary('or', (node.k === 'or' ? node.xs : [node]).concat([xs[i + 1]]));
        else node = Nary('xor', (node.k === 'xor' ? node.xs : [node]).concat([xs[i + 1]]));
      }
      return node;
    }
    function term() {
      var xs = [factor()], p;
      for (;;) {
        p = peek();
        if (p === null) break;
        if (p === '·' || p === '*') { eat(); xs.push(factor()); continue; }
        if (/[A-Za-z(01]/.test(p)) { xs.push(factor()); continue; }
        break;
      }
      return xs.length === 1 ? xs[0] : Nary('and', xs);
    }
    function factor() {
      var t = peek(), node;
      if (t === '(') { eat('('); node = expr(); eat(')'); }
      else if (t === '0' || t === '1') { eat(); node = Const(+t); }
      else if (t !== null && /[A-Za-z]/.test(t)) { node = Var(eat().toUpperCase()); }
      else if (t === null) throw new Error('The expression stops too early: something must follow the last sign.');
      else throw new Error('"' + t + '" cannot stand here: a letter, 0, 1 or "(" must come first.');
      while (peek() === "'") { eat(); node = Not(node); }
      return node;
    }
    var e = expr();
    if (pos !== toks.length) {
      throw new Error(toks[pos] === ')' ? 'A bracket is closed that was never opened.'
                                        : '"' + toks[pos] + '" cannot stand here.');
    }
    return e;
  }

  function names(e) {
    var out = {};
    (function walk(x) {
      if (x.k === 'var') out[x.n] = true;
      else if (x.k === 'not') walk(x.a);
      else if (x.k !== 'const') x.xs.forEach(walk);
    })(e);
    return Object.keys(out).sort();
  }

  function ev(e, env) {
    if (e.k === 'var') return env[e.n];
    if (e.k === 'const') return e.v;
    if (e.k === 'not') return 1 - ev(e.a, env);
    var vals = e.xs.map(function (x) { return ev(x, env); });
    if (e.k === 'and') return vals.every(function (v) { return v === 1; }) ? 1 : 0;
    if (e.k === 'or') return vals.some(function (v) { return v === 1; }) ? 1 : 0;
    return vals.reduce(function (a, b) { return a + b; }, 0) % 2;
  }

  var PREC = { or: 1, xor: 1, and: 2 };
  var SEP = { or: ' + ', xor: ' ⊕ ', and: '·' };
  function show(e, parent) {
    parent = parent || 0;
    if (e.k === 'var') return e.n;
    if (e.k === 'const') return String(e.v);
    if (e.k === 'not') {
      var simple = e.a.k === 'var' || e.a.k === 'const' || e.a.k === 'not';
      return (simple ? show(e.a, 3) : '(' + show(e.a, 0) + ')') + "'";
    }
    var p = PREC[e.k];
    /* OR and XOR share a level: a nested one keeps its brackets (as boolean_lib, 10 Dec 2026) */
    var txt = e.xs.map(function (x) { return show(x, p === 1 ? 1.5 : p); }).join(SEP[e.k]);
    return p < parent ? '(' + txt + ')' : txt;
  }

  /* sub-expressions in the order they are worked out (inside out), without the plain letters */
  function steps(e) {
    var out = [], seen = {};
    (function walk(x) {
      if (x.k === 'var' || x.k === 'const') return;
      if (x.k === 'not') walk(x.a); else x.xs.forEach(walk);
      var s = show(x);
      if (!seen[s]) { seen[s] = true; out.push({ text: s, node: x }); }
    })(e);
    return out;
  }

  function combos(n) {
    var out = [], i, j, row;
    for (i = 0; i < (1 << n); i++) {
      row = [];
      for (j = n - 1; j >= 0; j--) row.push((i >> j) & 1);
      out.push(row);
    }
    return out;
  }

  /* the whole table: letters, step columns, and every row (counting order) */
  function table(s) {
    var e = parse(s), vs = names(e), st = steps(e);
    if (vs.length > 5) throw new Error('Use at most five letters here: five letters already make 2⁵ = 32 rows.');
    var rows = combos(vs.length).map(function (c) {
      var env = {};
      vs.forEach(function (v, i) { env[v] = c[i]; });
      return { inputs: c, values: st.map(function (x) { return ev(x.node, env); }), out: ev(e, env) };
    });
    if (!st.length) rows.forEach(function (r) { r.values = [r.out]; });
    return { expr: show(e), letters: vs, columns: st.length ? st.map(function (x) { return x.text; }) : [show(e)],
             rows: rows };
  }

  /* the output column of an expression over the letters given (in that order) */
  function column(s, letters) {
    var e = parse(s);
    return combos(letters.length).map(function (c) {
      var env = {};
      letters.forEach(function (v, i) { env[v] = c[i]; });
      return ev(e, env);
    });
  }

  /* Venn regions of an expression in A and B: [A'B', A'B, AB', AB] as 0 or 1 */
  function vennRegions(s) {
    var e = parse(s), bad = names(e).filter(function (v) { return v !== 'A' && v !== 'B'; });
    if (bad.length) throw new Error('A Venn diagram of two circles has only A and B; this expression also has ' +
                                    bad.join(', ') + '.');
    return [[0, 0], [0, 1], [1, 0], [1, 1]].map(function (c) { return ev(e, { A: c[0], B: c[1] }); });
  }

  /* a typed output column, such as "0111" or "0, 1, 1, 1": the list of 0s and 1s, or an error */
  function readColumn(s, n) {
    var bits = String(s).replace(/[\s,;]/g, '');
    if (!/^[01]*$/.test(bits)) throw new Error('Type only 0s and 1s, for example 0111 or 0, 1, 1, 1.');
    if (bits.length !== n) throw new Error('This table has ' + n + ' rows, so type ' + n + ' values; you typed ' +
                                           bits.length + '.');
    return bits.split('').map(Number);
  }

  /* ------------------------------------------------------------------ gates */
  var GATES = {
    NOT: { fn: function (v) { return 1 - v[0]; }, rule: 'the output is the opposite of the input', expr: "A'" },
    AND: { fn: function (v) { return v.every(function (x) { return x; }) ? 1 : 0; },
           rule: '1 only when every input is 1', expr: 'A·B' },
    OR: { fn: function (v) { return v.some(function (x) { return x; }) ? 1 : 0; },
          rule: '1 when at least one input is 1', expr: 'A + B' },
    NAND: { fn: function (v) { return v.every(function (x) { return x; }) ? 0 : 1; },
            rule: '0 only when every input is 1 (AND turned round)', expr: "(A·B)'" },
    NOR: { fn: function (v) { return v.some(function (x) { return x; }) ? 0 : 1; },
           rule: '1 only when every input is 0 (OR turned round)', expr: "(A + B)'" },
    XOR: { fn: function (v) { return v.reduce(function (a, b) { return a + b; }, 0) % 2; },
           rule: '1 when an odd number of inputs are 1 (with two inputs: when they differ)', expr: 'A ⊕ B' },
    XNOR: { fn: function (v) { return 1 - v.reduce(function (a, b) { return a + b; }, 0) % 2; },
            rule: '1 when an even number of inputs are 1 (with two inputs: when they are the same)',
            expr: "(A ⊕ B)'" }
  };
  function gateExpr(g, n) {
    var L = 'ABC'.slice(0, n).split('');
    if (g === 'NOT') return "A'";
    var j = { AND: '·', NAND: '·', OR: ' + ', NOR: ' + ', XOR: ' ⊕ ', XNOR: ' ⊕ ' }[g];
    var body = L.join(j);
    return (g === 'NAND' || g === 'NOR' || g === 'XNOR') ? '(' + body + ")'" : body;
  }

  /* ------------------------------------------------------------------ page helpers */
  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function tableHtml(letters, heads, rows, opts) {
    opts = opts || {};
    var h = '<table class="ch03-tt"><thead><tr>' + letters.map(function (l) { return '<th>' + esc(l) + '</th>'; })
      .join('') + heads.map(function (x, i) {
        return '<th class="' + (i === heads.length - 1 ? 'ch03-out' : '') + '">' + esc(x) + '</th>';
      }).join('') + '</tr></thead><tbody>';
    rows.forEach(function (r, i) {
      var cls = (opts.on === i ? 'ch03-on' : '') + (opts.bad && opts.bad[i] ? ' ch03-bad' : '');
      h += '<tr class="' + cls + '">' + r.inputs.map(function (v) { return '<td>' + v + '</td>'; }).join('') +
        r.values.map(function (v, j) {
          var shown = opts.cols === undefined || j < opts.cols;
          return '<td class="' + (j === r.values.length - 1 ? 'ch03-out' : '') + '">' + (shown ? v : '') + '</td>';
        }).join('') + '</tr>';
    });
    return h + '</tbody></table>';
  }
  function getter(prefix, doc) {
    doc = doc || root.document;
    return function (id) { return doc.getElementById(prefix + '-' + id); };
  }

  /* 3.1: add switches one at a time and watch the rows double */
  function switchRows(prefix, doc) {
    var $ = getter(prefix, doc), n = 1, shown = 2, count = 0;
    var LET = ['A', 'B', 'C', 'D'];
    function draw() {
      var letters = LET.slice(0, n), all = combos(n), rows = all.slice(0, shown).map(function (c) {
        return { inputs: c, values: [] };
      });
      $('switches').innerHTML = letters.map(function (l) {
        return '<span class="ch03-switch">' + l + '</span>';
      }).join(' ');
      $('table').innerHTML = tableHtml(letters, [], rows, { on: shown - 1 });
      $('say').innerHTML = n + (n === 1 ? ' switch' : ' switches') + ': ' + shown + ' of ' + all.length +
        ' rows shown. ' + (n === 1 ? 'One switch has two positions: 0 (off) and 1 (on).'
          : 'Each new switch doubles the rows: every row of ' + (n - 1) + (n === 2 ? ' switch' : ' switches') +
            ' appears twice, once with ' + LET[n - 1] + ' = 0 and once with ' + LET[n - 1] + ' = 1. So ' +
            Array(n).join('2 × ') + '2 = 2' + ['', '', '²', '³', '⁴'][n] + ' = ' + all.length + ' rows.');
      $('add').disabled = n >= 4;
      $('remove').disabled = n <= 1;
      $('next').disabled = shown >= all.length;
      $('all').disabled = shown >= all.length;
      return { n: n, shown: shown, total: all.length };
    }
    $('add').onclick = function () { if (n < 4) { n += 1; shown = 1; } return draw(); };
    $('remove').onclick = function () { if (n > 1) { n -= 1; shown = 1 << n; } return draw(); };
    $('next').onclick = function () { if (shown < (1 << n)) shown += 1; return draw(); };
    $('all').onclick = function () { shown = 1 << n; return draw(); };
    function drawCount() {
      var bits = combos(4)[count].join('');
      $('count').innerHTML = '<span class="ch03-bits">' + bits + '</span> = ' + count +
        (count === 15 ? ' (the last row of a 4-input table: every switch on)' : '');
      return bits;
    }
    $('up').onclick = function () { count = (count + 1) % 16; return drawCount(); };
    $('reset').onclick = function () { count = 0; return drawCount(); };
    drawCount();
    return draw();
  }

  /* 3.2 (and all the gates): press the inputs and watch the output and the row */
  function gatePlayer(prefix, doc) {
    var $ = getter(prefix, doc), gate = 'AND', n = 2, ins = [0, 0, 0];
    function draw() {
      var k = gate === 'NOT' ? 1 : n, v = ins.slice(0, k), out = GATES[gate].fn(v);
      var letters = 'ABC'.slice(0, k).split('');
      var rows = combos(k).map(function (c) { return { inputs: c, values: [GATES[gate].fn(c)] }; });
      var on = parseInt(v.join(''), 2);
      $('inputs').innerHTML = letters.map(function (l, i) {
        return '<button class="ch03-in ch03-in--' + v[i] + '" id="' + prefix + '-in' + i + '">' + l + ' = ' + v[i] +
          '</button>';
      }).join(' ');
      letters.forEach(function (_, i) {
        $('in' + i).onclick = function () { ins[i] = 1 - ins[i]; return draw(); };
      });
      $('out').innerHTML = '<span class="ch03-lamp ch03-lamp--' + out + '"></span> Y = ' + esc(gateExpr(gate, k)) +
        ' = <b>' + out + '</b>';
      $('rule').innerHTML = '<b>' + gate + '</b>: ' + esc(GATES[gate].rule) + '.';
      $('table').innerHTML = tableHtml(letters, ['Y = ' + gateExpr(gate, k)], rows, { on: on });
      $('n').disabled = gate === 'NOT';
      return { gate: gate, inputs: v, out: out, row: on };
    }
    $('gate').onchange = function () { gate = $('gate').value; return draw(); };
    $('n').onchange = function () { n = +$('n').value; return draw(); };
    return draw();
  }

  /* 3.4: the staircase switches (and a middle switch: the 3-input XOR of section 3.5) */
  function staircase(prefix, doc) {
    var $ = getter(prefix, doc), sw = [0, 0, 0], middle = false;
    function draw() {
      var k = middle ? 3 : 2, v = sw.slice(0, k), light = v.reduce(function (a, b) { return a + b; }, 0) % 2;
      var names_ = middle ? ['Bottom of the stairs (A)', 'Middle of the corridor (B)', 'Top of the stairs (C)']
                          : ['Bottom of the stairs (A)', 'Top of the stairs (B)'];
      $('switches').innerHTML = names_.map(function (nm, i) {
        return '<button class="ch03-in ch03-in--' + v[i] + '" id="' + prefix + '-s' + i + '">' + esc(nm) + ': ' +
          (v[i] ? 'up (1)' : 'down (0)') + '</button>';
      }).join(' ');
      names_.forEach(function (_, i) { $('s' + i).onclick = function () { sw[i] = 1 - sw[i]; return draw(); }; });
      $('light').innerHTML = '<span class="ch03-lamp ch03-lamp--' + light + '"></span> The light is <b>' +
        (light ? 'on' : 'off') + '</b>: ' + v.filter(function (x) { return x; }).length + ' of ' + k +
        ' switches are up, ' + (light ? 'an odd' : 'an even') + ' number.';
      var letters = 'ABC'.slice(0, k).split('');
      var rows = combos(k).map(function (c) { return { inputs: c, values: [GATES.XOR.fn(c)] }; });
      $('table').innerHTML = tableHtml(letters, ['Light = ' + letters.join(' ⊕ ')], rows,
                                       { on: parseInt(v.join(''), 2) });
      $('middle').textContent = middle ? 'Take the middle switch away' : 'Add a middle switch';
      return { light: light, switches: v };
    }
    $('middle').onclick = function () { middle = !middle; sw = [0, 0, 0]; return draw(); };
    return draw();
  }

  /* 3.5: type any expression; the table is built column by column; check your own column */
  function tableMaker(prefix, doc) {
    var $ = getter(prefix, doc), t = null, cols = 0;
    function draw() {
      $('table').innerHTML = t ? tableHtml(t.letters, t.columns, t.rows, { cols: cols }) : '';
      $('next').disabled = !t || cols >= t.columns.length;
      $('all').disabled = !t || cols >= t.columns.length;
      if (t) {
        $('say').innerHTML = cols < t.columns.length
          ? 'Columns worked out: ' + cols + ' of ' + t.columns.length + '. Next: <b>' + esc(t.columns[cols]) +
            '</b>, from the columns to its left.'
          : 'Done: ' + t.letters.length + (t.letters.length === 1 ? ' letter' : ' letters') + ', so ' +
            t.rows.length + ' rows; ' + t.columns.length + (t.columns.length === 1 ? ' column' : ' columns') +
            ' worked out, inside out (brackets, NOT, AND, OR). The last column is the output.';
      }
      return t ? { expr: t.expr, cols: cols, total: t.columns.length } : null;
    }
    $('make').onclick = function () {
      $('error').textContent = '';
      $('check-say').textContent = '';
      try { t = table($('expr').value); cols = 0; }
      catch (err) { t = null; $('error').textContent = err.message; $('say').textContent = ''; }
      return draw();
    };
    $('next').onclick = function () { if (t && cols < t.columns.length) cols += 1; return draw(); };
    $('all').onclick = function () { if (t) cols = t.columns.length; return draw(); };
    $('check').onclick = function () {
      if (!t) { $('check-say').textContent = 'Make a table first.'; return null; }
      var mine;
      try { mine = readColumn($('mine').value, t.rows.length); }
      catch (err) { $('check-say').textContent = err.message; return null; }
      var bad = t.rows.map(function (r, i) { return r.out !== mine[i]; });
      var wrong = bad.filter(function (b) { return b; }).length;
      cols = t.columns.length;
      $('table').innerHTML = tableHtml(t.letters, t.columns, t.rows, { bad: bad });
      $('check-say').innerHTML = wrong === 0 ? '<b>All ' + t.rows.length + ' rows are right.</b>'
        : '<b>' + wrong + (wrong === 1 ? ' row differs' : ' rows differ') + '</b> (marked in the table). Work ' +
          'each marked row again, one column at a time.';
      return wrong;
    };
    $('expr').onkeydown = function (ev_) { if (ev_.key === 'Enter') $('make').onclick(); };
    if ($('expr').value) $('make').onclick();
    return draw();
  }

  /* 3.6: De Morgan's laws in Venn diagrams: the five pictures step by step, then shade any expression */
  function vennPage(prefix, data, doc) {
    var $ = getter(prefix, doc), k = 0;
    function step() {
      var s = data.steps[k];
      $('pic').src = data.imgBase + s.img;
      $('pic').alt = s.alt;
      $('cap').innerHTML = '<b>Step ' + (k + 1) + ' of ' + data.steps.length + '.</b> ' + s.text;
      $('prev').disabled = k === 0;
      $('nextstep').disabled = k === data.steps.length - 1;
      return k;
    }
    $('prev').onclick = function () { if (k > 0) k -= 1; return step(); };
    $('nextstep').onclick = function () { if (k < data.steps.length - 1) k += 1; return step(); };
    step();

    function paint(canvas, regions) {
      if (!canvas || !canvas.getContext) return;
      var c = canvas.getContext('2d'), w = canvas.width, h = canvas.height;
      var ax = w * 0.38, bx = w * 0.62, cy = h * 0.5, r = h * 0.34, img = c.createImageData(w, h), x, y, a, b, i;
      for (y = 0; y < h; y++) {
        for (x = 0; x < w; x++) {
          a = (x - ax) * (x - ax) + (y - cy) * (y - cy) <= r * r ? 1 : 0;
          b = (x - bx) * (x - bx) + (y - cy) * (y - cy) <= r * r ? 1 : 0;
          i = (y * w + x) * 4;
          var on = regions[a * 2 + b];
          img.data[i] = on ? 248 : 255; img.data[i + 1] = on ? 203 : 255; img.data[i + 2] = on ? 173 : 255;
          img.data[i + 3] = 255;
        }
      }
      c.putImageData(img, 0, 0);
      c.strokeStyle = '#333'; c.lineWidth = 2;
      c.strokeRect(1, 1, w - 2, h - 2);
      [ax, bx].forEach(function (cx) { c.beginPath(); c.arc(cx, cy, r, 0, 2 * Math.PI); c.stroke(); });
      c.fillStyle = '#333'; c.font = 'bold 16px sans-serif';
      c.fillText('A', ax - r * 0.9, cy - r * 0.8); c.fillText('B', bx + r * 0.75, cy - r * 0.8);
    }
    var REG = ["outside both (A = 0, B = 0)", 'only in B (A = 0, B = 1)', 'only in A (A = 1, B = 0)',
               'in both (A = 1, B = 1)'];
    function shadeOne(side) {
      var res = null;
      $('err' + side).textContent = '';
      try {
        res = vennRegions($('e' + side).value);
        paint($('c' + side), res);
        $('r' + side).textContent = 'Shaded: ' + (res.some(function (x) { return x; })
          ? REG.filter(function (_, i) { return res[i]; }).join('; ') : 'nothing') + '.';
      } catch (err) { $('err' + side).textContent = err.message; $('r' + side).textContent = ''; }
      return res;
    }
    $('compare').onclick = function () {
      var l = shadeOne('L'), r = shadeOne('R');
      if (!l || !r) { $('verdict').textContent = ''; return null; }
      var same = l.every(function (v, i) { return v === r[i]; });
      $('verdict').innerHTML = same
        ? '<b>The same picture:</b> the two expressions are equal (they give the same output in all four rows).'
        : '<b>Different pictures:</b> the two expressions are not equal.';
      return same;
    };
    data.pairs.forEach(function (p, i) {
      var b = $('pair' + i);
      if (b) b.onclick = function () { $('eL').value = p[0]; $('eR').value = p[1]; return $('compare').onclick(); };
    });
    return $('compare').onclick();
  }

  var api = { parse: parse, show: show, steps: steps, names: names, ev: ev, table: table, column: column,
              vennRegions: vennRegions, readColumn: readColumn, combos: combos, GATES: GATES, gateExpr: gateExpr,
              switchRows: switchRows, gatePlayer: gatePlayer, staircase: staircase, tableMaker: tableMaker,
              vennPage: vennPage };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch03Logic = api;
})(typeof window !== 'undefined' ? window : this);
