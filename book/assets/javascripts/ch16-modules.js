/* Chapter 16: the four See-it pages (5 Dec 2026; online plan ch16-online-plan-v8-1.md, O5, O9, O11, O13; O-B approved).
   Import visualiser, Random lab, Possible outputs explorer: nothing is run in the browser as Python; every result was
   made by Python when the page was built (tools/ch16_seeit.py), and this script only shows it.
   Mean, median, mode: for a list the reader types, the script follows the rules of Python's statistics module for whole
   numbers (stats below): the mean worked out exactly and written as an int when it is whole, the median of an even
   count as the mean of the middle two (a float), the mode as the first value met among the most common. Tested against
   Python on thousands of random lists by tools/ch16_page_test.js. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- Import visualiser */
  function namesBox(f) {
    if (f.error) {
      return '<p class="ch12-expr">Python stops at this line:</p><pre class="ch12-error"><code>' + esc(f.error) +
        '</code></pre><p>' + inline('`' + f.form + '` ' + f.why) + '</p>';
    }
    var shown = f.shown ? f.shown.map(inline).join('') : f.names.map(function (n) {
      return '<span class="ch16-name">' + esc(n) + '</span>';
    }).join(' ');
    return '<p class="ch12-note">The names your program knows after this line:</p><p class="ch16-names">' + shown +
      '</p><p>' + inline('`' + f.form + '` ' + f.why) + '</p>';
  }
  function tryAnswer(f, t, r) {
    var h = '<p class="ch12-expr"><code>' + esc(f.form) + '</code>, then <code>' + esc(t) + '</code></p>';
    if (r[0] === 'error') return h + '<p class="ch12-expr">Python stops:</p><pre class="ch12-error"><code>' + esc(r[1]) +
      '</code></pre>';
    return h + '<p class="ch12-expr">Python gives <code>' + esc(r[1]) + '</code> <span class="ch12-type">(' + esc(r[2]) +
      ')</span></p>';
  }
  function importPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('i16-' + id); }
    $('form').innerHTML = data.forms.map(function (f, i) {
      return '<option value="' + i + '">' + esc(f.form) + '</option>';
    }).join('');
    function showForm() {
      var f = data.forms[parseInt($('form').value || '0', 10)];
      $('names').innerHTML = namesBox(f);
      $('tries').innerHTML = f.error ? '' : 'Try on the next line: ' + data.tries.map(function (t, i) {
        return '<button class="ch16-try" data-i="' + i + '" id="i16-try' + i + '"><code>' + esc(t) + '</code></button>';
      }).join(' ');
      $('answer').innerHTML = '';
      if (!f.error) {
        data.tries.forEach(function (t, i) {
          $('try' + i).onclick = function () { $('answer').innerHTML = tryAnswer(f, t, f.tries[i]); };
        });
      }
    }
    $('form').onchange = showForm;
    showForm();
  }

  /* ---------------------------------------------------------------- Random lab */
  function bars(counts) {
    var max = Math.max.apply(null, counts.concat([1]));
    var h = '<table class="ch16-bars">';
    counts.forEach(function (n, k) {
      h += '<tr' + (n === 0 ? ' class="ch16-never"' : '') + '><td class="ch16-face">' + k + '</td><td><span class="ch16-bar" ' +
        'style="width:' + Math.round(100 * n / max) + '%"></span></td><td class="ch16-count">' + (n === 0 ? 'never' : n) +
        '</td></tr>';
    });
    return h + '</table>';
  }
  function labRun(data, i) {
    var r = data.runs[i];
    var h = '<div class="ch16-lab">';
    data.funcs.forEach(function (f, j) {
      var s = r.sets[j];
      h += '<div class="ch16-lab-col"><p class="ch12-expr"><code>' + esc(f) + '</code></p>' + bars(s.counts) +
        '<p class="ch12-note">First 20 throws: ' + s.first.join(' ') + '</p><p>' + inline(data.notes[j]) + '</p></div>';
    });
    return h + '</div>';
  }
  function labPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('r16-' + id); }
    var i = 0;
    function show() {
      $('seed').innerHTML = 'Set ' + (i + 1) + ' of ' + data.runs.length + ' (seed ' + data.runs[i].seed + ')';
      $('answer').innerHTML = labRun(data, i);
    }
    $('again').onclick = function () { i = (i + 1) % data.runs.length; show(); };
    show();
  }

  /* ---------------------------------------------------------------- Possible outputs explorer */
  function rangesLine(p) {
    return '<p class="ch12-note">Step 1: ' + p.ranges.map(function (r) {
      return '<code>' + esc(r[0]) + '</code> is ' + r[1] + ' to ' + r[2];
    }).join('; ') + '.</p>';
  }
  function verdicts(p, ticked) {
    var right = 0;
    var h = '<ul class="ch16-verdicts">';
    p.options.forEach(function (o, i) {
      var good = !!ticked[i] === o.possible;
      if (good) right++;
      h += '<li class="' + (good ? 'ch16-right' : 'ch16-wrong') + '">' + (good ? '✓' : '✗') + ' (' + o.letter + ') <code>' +
        esc(o.text) + '</code>: <b>' + (o.possible ? 'possible' : 'impossible') + '</b>, ' + inline(o.why) + '</li>';
    });
    h += '</ul>';
    return '<p class="ch12-expr">' + right + ' of ' + p.options.length + ' right.</p>' + h + rangesLine(p) +
      '<p>' + inline('Minimum and maximum: ' + p.minmax) + '</p>';
  }
  function everyOutput(p) {
    var h = rangesLine(p);
    if (p.rows.length <= 30) {
      h += '<table class="ch16-out"><tr>' + p.names.map(function (n) { return '<th><code>' + esc(n) + '</code></th>'; }).join('') +
        '<th>Output</th></tr>';
      p.rows.forEach(function (r) {
        h += '<tr>' + r[0].map(function (v) { return '<td>' + esc(v) + '</td>'; }).join('') + '<td>' +
          (r[1].charAt(0) === '(' ? '<i>' + esc(r[1]) + '</i>' : '<code>' + esc(r[1]) + '</code>') + '</td></tr>';
      });
      return h + '</table>';
    }
    return h + '<p>' + p.outputs.length + ' different outputs:</p><p class="ch16-many">' + p.outputs.map(function (o) {
      return '<code>' + esc(o) + '</code>';
    }).join(' ') + '</p>';
  }
  function explorerPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('p16-' + id); }
    $('prog').innerHTML = data.progs.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.title) + '</option>';
    }).join('');
    var ticked = [];
    function cur() { return data.progs[parseInt($('prog').value || '0', 10)]; }
    function showProg() {
      var p = cur();
      ticked = p.options.map(function () { return false; });
      $('code').innerHTML = '<code>' + esc(p.src) + '</code>';
      $('options').innerHTML = '<p>Which outputs are possible? Tick them:</p>' + p.options.map(function (o, i) {
        return '<label class="ch16-opt"><input type="checkbox" id="p16-opt' + i + '"> (' + o.letter + ') <code>' +
          esc(o.text) + '</code></label>';
      }).join('<br>');
      p.options.forEach(function (o, i) {
        $('opt' + i).onchange = function () { ticked[i] = !!$('opt' + i).checked; };
      });
      $('answer').innerHTML = '';
    }
    $('prog').onchange = showProg;
    $('check').onclick = function () { $('answer').innerHTML = verdicts(cur(), ticked); };
    $('all').onclick = function () { $('answer').innerHTML = everyOutput(cur()); };
    showProg();
  }

  /* ---------------------------------------------------------------- Mean, median, mode */
  function pyFloat(x) {
    /* a float as Python's repr writes it: the shortest digits that give x back (as JavaScript's), with Python's
       choice of form: exponent below 1e-4 or from 1e16, two exponent digits at least, '.0' on a whole float */
    if (x === 0) return (1 / x < 0) ? '-0.0' : '0.0';
    /* JavaScript's String(x) holds the same shortest digits as Python's repr; only the form differs */
    var sign = x < 0 ? '-' : '', s = String(Math.abs(x)), digits, exp;
    var m = /^(\d)(?:\.(\d+))?e([+-]\d+)$/.exec(s);
    if (m) {
      digits = m[1] + (m[2] || '');
      exp = parseInt(m[3], 10);
    } else {
      var parts = s.split('.'), ip = parts[0], fp = parts[1] || '';
      if (ip !== '0') {
        digits = ip + fp;
        exp = ip.length - 1;
      } else {
        var z = /^0*/.exec(fp)[0].length;
        digits = fp.slice(z);
        exp = -(z + 1);
      }
    }
    digits = digits.replace(/0+$/, '') || '0';
    if (exp < -4 || exp >= 16) {
      var mant = digits.charAt(0) + (digits.length > 1 ? '.' + digits.slice(1) : '');
      var e = Math.abs(exp);
      return sign + mant + 'e' + (exp < 0 ? '-' : '+') + (e < 10 ? '0' + e : String(e));
    }
    var out;
    if (exp >= 0) {
      if (digits.length <= exp + 1) out = digits + '0'.repeat(exp + 1 - digits.length) + '.0';
      else out = digits.slice(0, exp + 1) + '.' + digits.slice(exp + 1);
    } else {
      out = '0.' + '0'.repeat(-exp - 1) + digits;
    }
    return sign + out;
  }
  function parseList(text, maxCount, maxSize) {
    var parts = text.split(/[\s,]+/).filter(function (p) { return p !== ''; });
    if (!parts.length) return { error: 'Type at least one whole number.' };
    if (parts.length > maxCount) return { error: 'At most ' + maxCount + ' numbers, please.' };
    var L = [];
    for (var i = 0; i < parts.length; i++) {
      if (!/^-?\d+$/.test(parts[i])) return { error: '"' + parts[i] + '" is not a whole number. This page takes whole numbers only, so that the mean can be worked out exactly.' };
      var v = parseInt(parts[i], 10);
      if (Math.abs(v) > maxSize) return { error: '"' + parts[i] + '" is too large for this page (up to ' + maxSize + ').' };
      L.push(v);
    }
    return { list: L };
  }
  function stats(L) {
    /* the three values as Python's statistics writes them, for a list of whole numbers (|total| < 2**53) */
    var n = L.length, total = 0;
    L.forEach(function (v) { total += v; });
    var mean = (total % n === 0) ? String(total / n) : pyFloat(total / n);
    var s = L.slice().sort(function (a, b) { return a - b; });
    var median, mid = Math.floor(n / 2);
    if (n % 2 === 1) median = String(s[mid]);
    else median = pyFloat((s[mid - 1] + s[mid]) / 2);
    var counts = {}, order = [];
    L.forEach(function (v) {
      if (!(v in counts)) { counts[v] = 0; order.push(v); }
      counts[v]++;
    });
    var mode = order[0];
    order.forEach(function (v) { if (counts[v] > counts[mode]) mode = v; });
    return { mean: mean, median: median, mode: String(mode), total: total, n: n, sorted: s, counts: counts, order: order };
  }
  function statsAnswer(L) {
    var r = stats(L), n = r.n, mid = Math.floor(n / 2);
    var h = '<p class="ch12-expr">Sorted: ' + r.sorted.map(function (v, i) {
      var on = (n % 2 === 1) ? i === mid : (i === mid - 1 || i === mid);
      return on ? '<span class="ch16-mid">' + v + '</span>' : String(v);
    }).join(', ') + '</p>';
    h += '<table class="ch16-out"><tr><th>Call</th><th>Python gives</th><th>How</th></tr>';
    h += '<tr><td><code>statistics.mean(L)</code></td><td><code>' + r.mean + '</code></td><td>The total, ' + r.total +
      ', divided by ' + n + (r.total % n === 0 ? ': whole, so an int' : '') + '</td></tr>';
    h += '<tr><td><code>statistics.median(L)</code></td><td><code>' + r.median + '</code></td><td>' + (n % 2 === 1 ?
      'The middle value of the sorted list (position ' + mid + ')' : 'An even count: the mean of the middle two, ' +
      r.sorted[mid - 1] + ' and ' + r.sorted[mid] + ' (always a float)') + '</td></tr>';
    var top = r.counts[r.mode];
    var tied = r.order.filter(function (v) { return r.counts[v] === top; });
    h += '<tr><td><code>statistics.mode(L)</code></td><td><code>' + r.mode + '</code></td><td>' + (top === 1 ?
      'No value repeats: every value is most common once, so the first, ' + r.mode + ', is given' : (tied.length > 1 ?
      'A tie: ' + tied.join(', ') + ' each come ' + top + ' times; the first one met, ' + r.mode + ', is given' :
      r.mode + ' comes ' + top + ' times, more than any other')) + '</td></tr></table>';
    return h;
  }
  function statsPage(data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById('s16-' + id); }
    $('preset').innerHTML = data.presets.map(function (p, i) {
      return '<option value="' + i + '">' + esc(p.name) + ': ' + p.list.join(', ') + '</option>';
    }).join('');
    $('preset').onchange = function () {
      var p = data.presets[parseInt($('preset').value || '0', 10)];
      $('typed').value = p.list.join(', ');
      $('answer').innerHTML = statsAnswer(p.list);
    };
    $('typed').oninput = function () {
      var r = parseList($('typed').value, data.maxCount, data.maxSize);
      $('answer').innerHTML = r.error ? '<p class="ch16-wrong">' + esc(r.error) + '</p>' : statsAnswer(r.list);
    };
    $('preset').onchange();
  }

  var api = { importPage: importPage, labPage: labPage, explorerPage: explorerPage, statsPage: statsPage, stats: stats,
              pyFloat: pyFloat, parseList: parseList };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch16Modules = api;
})(typeof window !== 'undefined' ? window : this);
