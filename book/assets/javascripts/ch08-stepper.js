/* Chapter 8 "Expression stepper" (1 Dec 2026; online plan ch08-online-plan-v4-1.md, O7).
   Works out an expression of the chapter's operators one operator at a time, in Python's own order, exactly as the
   book's step lists (01-all-chapters-of-cbse-11/ch08-.../tools/stepper_v2.py): among the operators whose operands are
   already values, the one of the highest level; on a tie, the leftmost; the right side of `and`/`or` only if needed.
   Values: int (BigInt, any size), float (Python's repr), str, True/False, None, lists. Tested against stepper_v2.py and
   Python on thousands of expressions by tools/ch08_stepper_test.py. */
(function () {
  'use strict';
  const LEVEL = { '**': 7, 'u-': 6, 'u+': 6, '*': 5, '/': 5, '//': 5, '%': 5, '+': 4, '-': 4, cmp: 3, not: 2, and: 1, or: 0 };
  const P = { TEST: 4, OR: 5, AND: 6, NOT: 7, CMP: 8, EXPR: 9, ARITH: 13, TERM: 14, FACTOR: 15, POWER: 16 };
  const BINP = { '+': P.ARITH, '-': P.ARITH, '*': P.TERM, '/': P.TERM, '//': P.TERM, '%': P.TERM, '**': P.POWER };

  class PyError extends Error { constructor(name, msg) { super(msg); this.pyName = name; } }

  // ------------------------------------------------------------------ values
  const I = (v) => ({ t: 'int', v: BigInt(v) });
  const F = (v) => ({ t: 'float', v });
  const B = (v) => ({ t: 'bool', v: !!v });
  const NONE = { t: 'none' };
  const isNum = (a) => a.t === 'int' || a.t === 'float' || a.t === 'bool';
  const asInt = (a) => (a.t === 'bool' ? (a.v ? 1n : 0n) : a.v);
  const asFloat = (a) => (a.t === 'float' ? a.v : Number(asInt(a)));
  const intLike = (a) => a.t === 'int' || a.t === 'bool';

  function truthy(a) {
    switch (a.t) {
      case 'int': return a.v !== 0n;
      case 'float': return a.v !== 0;
      case 'bool': return a.v;
      case 'str': return a.v.length > 0;
      case 'list': return a.v.length > 0;
      default: return false;
    }
  }
  function typeName(a) { return { int: 'int', float: 'float', bool: 'bool', str: 'str', none: 'NoneType', list: 'list' }[a.t]; }

  function floatRepr(x) {
    if (Object.is(x, -0)) return '-0.0';
    if (!isFinite(x)) throw new PyError('OverflowError', 'the result is too large for this page');
    let s = x.toExponential();
    let [m, e] = s.split('e');
    const exp = parseInt(e, 10);
    const neg = m[0] === '-';
    if (neg) m = m.slice(1);
    const digits = m.replace('.', '');
    let out;
    if (exp >= -4 && exp < 16) {
      if (exp >= 0) {
        const ip = digits.slice(0, exp + 1).padEnd(exp + 1, '0');
        const fp = digits.slice(exp + 1) || '0';
        out = ip + '.' + fp;
      } else {
        out = '0.' + '0'.repeat(-exp - 1) + digits;
      }
    } else {
      const mant = digits.length > 1 ? digits[0] + '.' + digits.slice(1) : digits[0];
      out = mant + 'e' + (exp < 0 ? '-' : '+') + String(Math.abs(exp)).padStart(2, '0');
    }
    return (neg ? '-' : '') + out;
  }
  function strRepr(s) {
    const q = s.includes("'") && !s.includes('"') ? '"' : "'";
    let o = q;
    for (const ch of s) {
      const c = ch.codePointAt(0);
      if (ch === '\\') o += '\\\\';
      else if (ch === q) o += '\\' + q;
      else if (ch === '\n') o += '\\n';
      else if (ch === '\r') o += '\\r';
      else if (ch === '\t') o += '\\t';
      else if (c < 32 || c === 127) o += '\\x' + c.toString(16).padStart(2, '0');
      else o += ch;
    }
    return o + q;
  }
  function repr(a) {
    switch (a.t) {
      case 'int': return a.v.toString();
      case 'float': return floatRepr(a.v);
      case 'bool': return a.v ? 'True' : 'False';
      case 'none': return 'None';
      case 'str': return strRepr(a.v);
      case 'list': return '[' + a.v.map(repr).join(', ') + ']';
    }
    return '?';
  }

  // ------------------------------------------------------------------ Python's arithmetic
  function floorDivInt(a, b) {
    if (b === 0n) throw new PyError('ZeroDivisionError', 'division by zero');
    let q = a / b;
    if (a % b !== 0n && ((a < 0n) !== (b < 0n))) q -= 1n;
    return q;
  }
  function modInt(a, b) { return a - floorDivInt(a, b) * b; }
  function floatDivmod(a, b) {
    if (b === 0) throw new PyError('ZeroDivisionError', 'division by zero');
    let mod = a % b;
    let div = (a - mod) / b;
    if (mod) {
      if ((b < 0) !== (mod < 0)) { mod += b; div -= 1; }
    } else {
      mod = b < 0 ? -0 : 0;
    }
    let floordiv;
    if (div) {
      floordiv = Math.floor(div);
      if (div - floordiv > 0.5) floordiv += 1;
    } else {
      const q = a / b;
      floordiv = (q < 0 || Object.is(q, -0)) ? -0 : 0;
    }
    return [floordiv, mod];
  }
  function fin(x) { if (!isFinite(x)) throw new PyError('OverflowError', 'the result is too large for this page'); return F(x); }
  function bad(op, a, b) {
    throw new PyError('TypeError', `unsupported operand type(s) for ${op}: '${typeName(a)}' and '${typeName(b)}'`);
  }
  function repeat(seq, n) {
    const k = Number(asInt(n));
    if (seq.t === 'str') return { t: 'str', v: k > 0 ? seq.v.repeat(k) : '' };
    const out = [];
    for (let i = 0; i < k; i++) out.push(...seq.v);
    return { t: 'list', v: out };
  }
  function binop(op, a, b) {
    if (op === '+') {
      if (intLike(a) && intLike(b)) return I(asInt(a) + asInt(b));
      if (isNum(a) && isNum(b)) return fin(asFloat(a) + asFloat(b));
      if (a.t === 'str' && b.t === 'str') return { t: 'str', v: a.v + b.v };
      if (a.t === 'list' && b.t === 'list') return { t: 'list', v: a.v.concat(b.v) };
      if (a.t === 'str') throw new PyError('TypeError', `can only concatenate str (not "${typeName(b)}") to str`);
      return bad('+', a, b);
    }
    if (op === '*') {
      if (intLike(a) && intLike(b)) return I(asInt(a) * asInt(b));
      if (isNum(a) && isNum(b)) return fin(asFloat(a) * asFloat(b));
      if ((a.t === 'str' || a.t === 'list') && intLike(b)) return repeat(a, b);
      if (intLike(a) && (b.t === 'str' || b.t === 'list')) return repeat(b, a);
      return bad('*', a, b);
    }
    if (!isNum(a) || !isNum(b)) {
      if (op === '%' && a.t === 'str') throw new PyError('TypeError', 'this page does not do % on strings (string formatting)');
      return bad(op, a, b);
    }
    if (op === '-') return intLike(a) && intLike(b) ? I(asInt(a) - asInt(b)) : fin(asFloat(a) - asFloat(b));
    if (op === '/') {
      if (asFloat(b) === 0) throw new PyError('ZeroDivisionError', 'division by zero');
      if (intLike(a) && intLike(b)) {
        const x = asInt(a), y = asInt(b);
        if (x % y === 0n && x / y !== 0n) return fin(Number(x / y));      // 0 / -10 keeps its sign: -0.0
        return fin(Number(x) / Number(y));
      }
      return fin(asFloat(a) / asFloat(b));
    }
    if (op === '//') {
      if (intLike(a) && intLike(b)) return I(floorDivInt(asInt(a), asInt(b)));
      return fin(floatDivmod(asFloat(a), asFloat(b))[0]);
    }
    if (op === '%') {
      if (intLike(a) && intLike(b)) {
        if (asInt(b) === 0n) throw new PyError('ZeroDivisionError', 'division by zero');
        return I(modInt(asInt(a), asInt(b)));
      }
      return fin(floatDivmod(asFloat(a), asFloat(b))[1]);
    }
    if (op === '**') {
      if (intLike(a) && intLike(b)) {
        const x = asInt(a), y = asInt(b);
        if (y >= 0n) {
          const bits = x === 0n || x === 1n || x === -1n ? 0 : (x < 0n ? -x : x).toString(2).length;
          if (bits * Number(y) > 20000) throw new PyError('OverflowError', 'the result is too large for this page');
          return I(x ** y);
        }
        if (x === 0n) throw new PyError('ZeroDivisionError', '0.0 cannot be raised to a negative power');
        return fin(Math.pow(Number(x), Number(y)));
      }
      const x = asFloat(a), y = asFloat(b);
      if (x === 0 && y < 0) throw new PyError('ZeroDivisionError', '0.0 cannot be raised to a negative power');
      if (x < 0 && !Number.isInteger(y)) throw new PyError('ValueError', 'the answer is a complex number; this page stops here');
      return fin(Math.pow(x, y));
    }
    throw new PyError('SyntaxError', 'unknown operator ' + op);
  }

  function eq(a, b) {
    if (isNum(a) && isNum(b)) {
      if (intLike(a) && intLike(b)) return asInt(a) === asInt(b);
      return asFloat(a) === asFloat(b);
    }
    if (a.t !== b.t) return false;
    if (a.t === 'none') return true;
    if (a.t === 'str') return a.v === b.v;
    if (a.t === 'list') return a.v.length === b.v.length && a.v.every((x, i) => eq(x, b.v[i]));
    return false;
  }
  function lt(a, b, op) {
    if (isNum(a) && isNum(b)) {
      if (intLike(a) && intLike(b)) return asInt(a) < asInt(b);
      return asFloat(a) < asFloat(b);
    }
    if (a.t === 'str' && b.t === 'str') return a.v < b.v;
    if (a.t === 'list' && b.t === 'list') {
      for (let i = 0; i < Math.min(a.v.length, b.v.length); i++) {
        if (!eq(a.v[i], b.v[i])) return lt(a.v[i], b.v[i], op);
      }
      return a.v.length < b.v.length;
    }
    throw new PyError('TypeError', `'${op}' not supported between instances of '${typeName(a)}' and '${typeName(b)}'`);
  }
  function compare1(op, a, b) {
    switch (op) {
      case '==': return eq(a, b);
      case '!=': return !eq(a, b);
      case '<': return lt(a, b, '<');
      case '>': return lt(b, a, '>');
      case '<=': if (isNum(a) && isNum(b) && (Number.isNaN(asFloat(a)) || Number.isNaN(asFloat(b)))) return false;
        return !lt(b, a, '<=');
      case '>=': return !lt(a, b, '>=');
      case 'is': case 'is not': {
        const single = (x) => x.t === 'none' || x.t === 'bool';
        if (!single(a) && !single(b)) throw new PyError('IsError', 'this page uses is only with None, True and False; compare other values with ==');
        const same = a.t === b.t && (a.t === 'none' || a.v === b.v);
        return op === 'is' ? same : !same;
      }
      case 'in': case 'not in': {
        let found;
        if (b.t === 'str') {
          if (a.t !== 'str') throw new PyError('TypeError', `'in <string>' requires string as left operand, not ${typeName(a)}`);
          found = b.v.includes(a.v);
        } else if (b.t === 'list') {
          found = b.v.some((x) => eq(x, a));
        } else {
          throw new PyError('TypeError', `argument of type '${typeName(b)}' is not iterable`);
        }
        return op === 'in' ? found : !found;
      }
    }
    throw new PyError('SyntaxError', 'unknown comparison ' + op);
  }

  // ------------------------------------------------------------------ tokens and parser (Python's grammar for these)
  const KW = new Set(['and', 'or', 'not', 'is', 'in', 'True', 'False', 'None']);
  function tokenize(src) {
    const toks = [];
    let i = 0;
    while (i < src.length) {
      const c = src[i];
      if (c === ' ' || c === '\t') { i++; continue; }
      let m;
      const rest = src.slice(i);
      if ((m = /^(?:\d+\.\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?|\d+[eE][+-]?\d+|\d+)/.exec(rest))) {
        const t = m[0];
        if (/^\d+$/.test(t) && t.length > 1 && t[0] === '0' && /[1-9]/.test(t)) throw new PyError('SyntaxError', 'a whole number cannot start with 0: ' + t);
        if (/^[A-Za-z_]/.test(rest.slice(t.length))) throw new PyError('SyntaxError', 'not a number: ' + rest.slice(0, t.length + 1));
        toks.push({ k: 'num', t });
        i += t.length;
        continue;
      }
      if (c === '"' || c === "'") {
        let j = i + 1, s = '';
        while (j < src.length && src[j] !== c) {
          if (src[j] === '\\' && j + 1 < src.length) {
            const e = src[j + 1];
            s += { n: '\n', t: '\t', r: '\r', '\\': '\\', "'": "'", '"': '"' }[e] ?? ('\\' + e);
            j += 2;
          } else { s += src[j]; j++; }
        }
        if (j >= src.length) throw new PyError('SyntaxError', 'a string is not closed: add its closing quote');
        toks.push({ k: 'str', v: s });
        i = j + 1;
        continue;
      }
      if ((m = /^[A-Za-z_][A-Za-z_0-9]*/.exec(rest))) {
        const w = m[0];
        if (!KW.has(w)) throw new PyError('NameError', `name '${w}' is not defined (this page works with values only: type numbers, strings, True, False or None)`);
        toks.push({ k: 'kw', t: w });
        i += w.length;
        continue;
      }
      if ((m = /^(\*\*|\/\/|==|!=|<=|>=|[-+*/%<>()\[\],])/.exec(rest))) {
        toks.push({ k: 'op', t: m[0] });
        i += m[0].length;
        continue;
      }
      if (c === '=') throw new PyError('SyntaxError', '= gives a name a value; it cannot be worked out here (did you mean ==?)');
      if (c === '^' || c === '&' || c === '|' || c === '~') throw new PyError('SyntaxError', `${c} is a bitwise operator (section 8.2 online); this page works with the syllabus operators`);
      throw new PyError('SyntaxError', `this page cannot read the character ${c}`);
    }
    return toks;
  }
  function parse(src) {
    const toks = tokenize(src);
    let p = 0;
    const peek = () => toks[p];
    const isT = (t) => toks[p] && toks[p].t === t && (toks[p].k === 'op' || toks[p].k === 'kw');
    const take = (t) => { if (!isT(t)) throw new PyError('SyntaxError', `expected ${t}`); p++; };
    function orTest() {
      const vals = [andTest()];
      while (isT('or')) { p++; vals.push(andTest()); }
      return vals.length > 1 ? { k: 'bool', op: 'or', values: vals } : vals[0];
    }
    function andTest() {
      const vals = [notTest()];
      while (isT('and')) { p++; vals.push(notTest()); }
      return vals.length > 1 ? { k: 'bool', op: 'and', values: vals } : vals[0];
    }
    function notTest() {
      if (isT('not')) { p++; return { k: 'unary', op: 'not', x: notTest() }; }
      return comparison();
    }
    function compOp() {
      const t = peek();
      if (!t) return null;
      if (t.k === 'op' && ['<', '>', '==', '!=', '<=', '>='].includes(t.t)) { p++; return t.t; }
      if (t.k === 'kw' && t.t === 'in') { p++; return 'in'; }
      if (t.k === 'kw' && t.t === 'not' && toks[p + 1] && toks[p + 1].t === 'in') { p += 2; return 'not in'; }
      if (t.k === 'kw' && t.t === 'is') {
        p++;
        if (isT('not')) { p++; return 'is not'; }
        return 'is';
      }
      return null;
    }
    function comparison() {
      const left = arith();
      const ops = [], comps = [];
      let op;
      while ((op = compOp())) { ops.push(op); comps.push(arith()); }
      return ops.length ? { k: 'cmp', left, ops, comps } : left;
    }
    function arith() {
      let n = term();
      while (isT('+') || isT('-')) { const op = toks[p++].t; n = { k: 'bin', op, l: n, r: term() }; }
      return n;
    }
    function term() {
      let n = factor();
      while (isT('*') || isT('/') || isT('//') || isT('%')) { const op = toks[p++].t; n = { k: 'bin', op, l: n, r: factor() }; }
      return n;
    }
    function factor() {
      if (isT('-') || isT('+')) { const op = toks[p++].t; return { k: 'unary', op, x: factor() }; }
      return power();
    }
    function power() {
      const a = atom();
      if (isT('**')) { p++; return { k: 'bin', op: '**', l: a, r: factor() }; }
      return a;
    }
    function atom() {
      const t = peek();
      if (!t) throw new PyError('SyntaxError', 'the expression ends too early');
      if (t.k === 'num') {
        p++;
        return { k: 'const', val: /[.eE]/.test(t.t) ? F(Number(t.t)) : I(t.t) };
      }
      if (t.k === 'str') {
        p++;
        if (peek() && peek().k === 'str') throw new PyError('SyntaxError', 'two strings side by side: join them with +');
        return { k: 'const', val: { t: 'str', v: t.v } };
      }
      if (t.k === 'kw' && (t.t === 'True' || t.t === 'False')) { p++; return { k: 'const', val: B(t.t === 'True') }; }
      if (t.k === 'kw' && t.t === 'None') { p++; return { k: 'const', val: NONE }; }
      if (isT('(')) {
        p++;
        const e = orTest();
        if (isT(',')) throw new PyError('SyntaxError', 'this page does not work with tuples (Chapter 14)');
        take(')');
        return e;
      }
      if (isT('[')) {
        p++;
        const elts = [];
        if (!isT(']')) {
          elts.push(orTest());
          while (isT(',')) { p++; if (isT(']')) break; elts.push(orTest()); }
        }
        take(']');
        return { k: 'list', elts };
      }
      throw new PyError('SyntaxError', `unexpected ${t.t !== undefined ? t.t : 'value'}`);
    }
    if (!toks.length) throw new PyError('SyntaxError', 'type an expression first');
    const tree = orTest();
    if (p !== toks.length) throw new PyError('SyntaxError', `unexpected ${toks[p].t !== undefined ? toks[p].t : 'text'} after the expression`);
    return tree;
  }

  // ------------------------------------------------------------------ the stepper (stepper_v2.py)
  function isValue(n) {
    if (n.k === 'const') return true;
    if (n.k === 'unary' && (n.op === '-' || n.op === '+') && n.x.k === 'const' && (n.x.val.t === 'int' || n.x.val.t === 'float')) return true;
    if (n.k === 'list') return n.elts.every(isValue);
    return false;
  }
  function level(n) {
    if (n.k === 'bin') return LEVEL[n.op];
    if (n.k === 'unary') return n.op === 'not' ? LEVEL.not : LEVEL['u' + n.op];
    if (n.k === 'cmp') return LEVEL.cmp;
    if (n.k === 'bool') return LEVEL[n.op];
    return -1;
  }
  function candidates(n, out) {
    if (isValue(n)) return;
    if (n.k === 'bool') {
      if (isValue(n.values[0])) out.push(n); else candidates(n.values[0], out);
      return;
    }
    let kids = [];
    if (n.k === 'bin') kids = [n.l, n.r];
    else if (n.k === 'unary') kids = [n.x];
    else if (n.k === 'cmp') kids = [n.left, ...n.comps];
    else if (n.k === 'list') { n.elts.forEach((e) => candidates(e, out)); return; }
    if (kids.length && kids.every(isValue)) { out.push(n); return; }
    kids.forEach((k) => candidates(k, out));
  }
  function value(n) {
    switch (n.k) {
      case 'const': return n.val;
      case 'list': return { t: 'list', v: n.elts.map(value) };
      case 'unary': {
        const a = value(n.x);
        if (n.op === 'not') return B(!truthy(a));
        if (!isNum(a)) throw new PyError('TypeError', `bad operand type for unary ${n.op}: '${typeName(a)}'`);
        if (n.op === '+') return a.t === 'bool' ? I(asInt(a)) : a;
        return a.t === 'float' ? F(-a.v) : I(-asInt(a));
      }
      case 'bin': return binop(n.op, value(n.l), value(n.r));
      case 'cmp': {                 // Python's own order: left to right, each operand only when it is needed
        let a = value(n.left);
        for (let i = 0; i < n.ops.length; i++) {
          const b = value(n.comps[i]);
          if (!compare1(n.ops[i], a, b)) return B(false);
          a = b;
        }
        return B(true);
      }
      case 'bool': {
        let v;
        for (let i = 0; i < n.values.length; i++) {
          v = value(n.values[i]);
          if (n.op === 'and' ? !truthy(v) : truthy(v)) return v;
        }
        return v;
      }
    }
    throw new PyError('SyntaxError', 'cannot work this out');
  }
  function node(v) {
    if ((v.t === 'int' && v.v < 0n) || (v.t === 'float' && (v.v < 0 || Object.is(v.v, -0)))) {
      return { k: 'unary', op: '-', x: { k: 'const', val: v.t === 'int' ? I(-v.v) : F(-v.v) } };
    }
    if (v.t === 'list') return { k: 'list', elts: v.v.map(node) };
    return { k: 'const', val: v };
  }
  function workOut(n) {
    if (n.k === 'bool') {
      const left = value(n.values[0]);
      const decides = n.op === 'and' ? !truthy(left) : truthy(left);
      if (decides || n.values.length === 1) return { node: n.values[0], decides: true, left };
      const rest = n.values.slice(1);
      return { node: rest.length === 1 ? rest[0] : { k: 'bool', op: n.op, values: rest }, decides: false, left };
    }
    return { node: node(value(n)) };
  }
  function unparse(n, prec = P.TEST) {
    const paren = (own, s) => (prec > own ? `(${s})` : s);
    switch (n.k) {
      case 'const': return repr(n.val);
      case 'list': return '[' + n.elts.map((e) => unparse(e)).join(', ') + ']';
      case 'unary': {
        if (n.op === 'not') return paren(P.NOT, 'not ' + unparse(n.x, P.NOT));
        let inner = unparse(n.x, P.FACTOR);
        if (n.x.k === 'unary' && n.x.op !== 'not') inner = `(${inner})`;
        return paren(P.FACTOR, n.op + inner);
      }
      case 'bin': {
        const own = BINP[n.op];
        const [lp, rp] = n.op === '**' ? [own + 1, own] : [own, own + 1];
        return paren(own, `${unparse(n.l, lp)} ${n.op} ${unparse(n.r, rp)}`);
      }
      case 'cmp': {
        let s = unparse(n.left, P.EXPR);
        n.ops.forEach((o, i) => { s += ` ${o} ${unparse(n.comps[i], P.EXPR)}`; });
        return paren(P.CMP, s);
      }
      case 'bool': {
        const own = n.op === 'and' ? P.AND : P.OR;
        let k = own;
        return paren(own, n.values.map((v) => unparse(v, ++k)).join(` ${n.op} `));
      }
    }
    return '?';
  }
  function replace(tree, target, repl) {
    if (tree === target) return repl;
    switch (tree.k) {
      case 'unary': return { ...tree, x: replace(tree.x, target, repl) };
      case 'bin': return { ...tree, l: replace(tree.l, target, repl), r: replace(tree.r, target, repl) };
      case 'cmp': return { ...tree, left: replace(tree.left, target, repl), comps: tree.comps.map((c) => replace(c, target, repl)) };
      case 'bool': return { ...tree, values: tree.values.map((v) => replace(v, target, repl)) };
      case 'list': return { ...tree, elts: tree.elts.map((e) => replace(e, target, repl)) };
    }
    return tree;
  }
  const BOOKLEVEL = (n) => 9 - level(n);
  function opName(n) {
    if (n.k === 'bin') return n.op;
    if (n.k === 'unary') return n.op === 'not' ? 'not' : 'unary ' + n.op;
    if (n.k === 'cmp') return n.ops.join(' … ');
    return n.op;
  }
  function note(best, cands, res) {
    const name = '`' + opName(best) + '`';
    if (best.k === 'bool') {
      const l = repr(res.left);
      const counts = truthy(res.left) ? 'counts as true' : 'counts as false';
      if (res.decides) {
        return `${name} (level ${BOOKLEVEL(best)}): its left side, ${l}, ${counts}, so the answer is decided; ` +
          (best.values.length > 1 ? 'the right side is never worked out (short-circuit), and ' : '') + `${name} gives back ${l}`;
      }
      return `${name} (level ${BOOKLEVEL(best)}): its left side, ${l}, ${counts}, so ${name} gives back its right side`;
    }
    const lv = BOOKLEVEL(best);
    const all = [];
    (function walk(n) {                      // every operator still in the expression (values are not operators)
      if (isValue(n)) return;
      if (n.k !== 'list') all.push(n);
      ({ bin: () => [n.l, n.r], unary: () => [n.x], cmp: () => [n.left, ...n.comps], bool: () => n.values, list: () => n.elts }[n.k] || (() => []))().forEach(walk);
    })(cands.root);
    const top = Math.max(...all.map(level));
    let why;
    if (level(best) === top) {
      why = all.filter((n) => level(n) === top).length > 1
        ? (best.k === 'bin' && best.op === '**' ? `: the strongest level left; \`**\` groups from the right`
          : `: the strongest level left; on a tie, the leftmost`)
        : ': the strongest operator left';
    } else {
      why = ': a stronger operator is waiting for this one\'s value';
    }
    if (best.k === 'cmp' && best.ops.length > 1) why += '; a chain: every comparison must be True';
    return `Worked out ${name} (level ${lv})${why}.`;
  }
  function stepAll(src, maxSteps = 60) {
    let tree;
    try { tree = parse(src.trim()); } catch (e) { return { steps: [], error: e }; }
    const steps = [];
    // Python itself works left to right; when that stops with an error, that error is the one to report (the step
    // method of 8.7 may reach a different error first, as in  3 not in 9 < 1 / 0 : Python stops at  3 not in 9 ).
    let realError = null;
    try { value(tree); } catch (e) { realError = e; }
    try {
      while (!isValue(tree)) {
        const cands = [];
        candidates(tree, cands);
        cands.root = tree;
        let best = cands[0];
        for (const c of cands) if (level(c) > level(best)) best = c;
        const res = workOut(best);
        const n = note(best, cands, res);
        tree = replace(tree, best, res.node);
        steps.push({ expr: unparse(tree), note: n });
        if (steps.length > maxSteps) throw new PyError('ValueError', 'too many steps for this page');
      }
      if (realError) return { steps, error: realError };
      const v = value(tree);
      return { steps, value: repr(v), type: typeName(v) };
    } catch (e) {
      return { steps, error: realError || e };
    }
  }

  const api = { stepAll, parse, unparse, floatRepr, strRepr };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof window !== 'undefined') window.ch08Stepper = api;

  // ------------------------------------------------------------------ the page
  function esc(s) { return String(s).replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c])); }
  function md(s) { return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>'); }
  function show() {
    const inp = document.getElementById('ch08-step-input');
    const out = document.getElementById('ch08-step-out');
    if (!inp || !out) return;
    const r = stepAll(inp.value);
    let h = `<p class="ch08-step-start"><code>${esc(inp.value.trim())}</code></p><ol class="ch08-step-list">`;
    r.steps.forEach((s) => { h += `<li><code>${esc(s.expr)}</code><br><span class="ch08-step-note">${md(s.note)}</span></li>`; });
    h += '</ol>';
    if (r.error) {
      const nm = r.error.pyName || 'Error';
      h += nm === 'IsError'
        ? `<p class="ch08-step-error">${esc(r.error.message)}</p>`
        : `<p class="ch08-step-error">Python stops here with <strong>${esc(nm)}</strong>: ${esc(r.error.message)}</p>`;
    } else {
      h += `<p class="ch08-step-value">The value is <code>${esc(r.value)}</code>, of type <code>${esc(r.type)}</code>.` +
        (r.steps.length === 0 ? ' (It is already a value: there is nothing to work out.)' : '') + '</p>';
    }
    out.innerHTML = h;
  }
  function init() {
    const go = document.getElementById('ch08-step-go');
    if (!go || go.dataset.ready) return;
    go.dataset.ready = '1';
    go.addEventListener('click', show);
    document.getElementById('ch08-step-input').addEventListener('keydown', (e) => { if (e.key === 'Enter') show(); });
    document.querySelectorAll('.ch08-step-ex').forEach((b) => b.addEventListener('click', () => {
      document.getElementById('ch08-step-input').value = b.dataset.expr;
      show();
    }));
  }
  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
    if (typeof document$ !== 'undefined') document$.subscribe(init);   // Material for MkDocs instant loading
  }
})();
