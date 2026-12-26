/* The practical workbook (Part D, Chapter 21; plan part-d-plan-v51-1.md, section 5; complete 26 Dec 2026).
   One page per program: the 22 of the syllabus's Suggested Practical List (Table 21.2 of the book), 8 more from the
   chapters, and 5 case programs (one set of the store's data with several small tasks). The student types the parts
   B to G of each entry (Table 21.4 of the book); part A is the program's number, title and date, part H is left for
   the teacher. Everything is kept only in this browser (localStorage): no sign-in, nothing is sent anywhere.
   "Print my file" opens the student's own file (cover, certificate page, index with the columns of Table 21.5, one
   entry a sheet) in a new window and prints it; the browser saves it as a PDF. No model answer is ever printed.
   Tested by tools/workbook_test.js. */
(function (root) {
  'use strict';

  var KEY = 'cbse11-practical-workbook';
  var VERSION = 1;          /* unchanged since the sample of 25 Dec: work typed then still loads */

  /* group: 'list' = the syllabus's list (num 1-22, as Table 21.2); 'more' = from the chapters (23-30);
     'case' = case programs (31-35). book: where the book works it, with the page of the printed book.
     tries: the inputs to test with, a normal one, a boundary one, and a wrong or unusual one. */
  var PROGRAMS = [
    { id: 'p01', group: 'list', num: 1, short: 'A welcome message', page: 'p01-welcome-message',
      title: 'Input a welcome message and display it',
      book: 'section 6.3, page 160, and section 21.2 (welcome.py), page 554',
      tries: { normal: ['Welcome to Class XI'], boundary: ['an empty message: press Enter at once'], wrong: ['a message that is only a number, such as 2027: what type is it?'] } },
    { id: 'p02', group: 'list', num: 2, short: 'The larger and the smaller of two', page: 'p02-larger-smaller-of-two',
      title: 'Input two numbers and display the larger / smaller number',
      book: 'Chapter 9, Q18 and Q21, page 279, and section 21.2 (two.py), page 554',
      tries: { normal: ['12 and 45', '8.5 and -3'], boundary: ['7 and 7, two equal numbers'], wrong: ['ten and 5: what does int() do with a word?'] } },
    { id: 'p03', group: 'list', num: 3, short: 'The largest and the smallest of three', page: 'p03-largest-smallest-of-three',
      title: 'Input three numbers and display the largest / smallest number',
      book: 'Chapter 9, Program 3, page 268, and section 21.2 (three.py), page 555',
      tries: { normal: ['12, 45.5, 30', '5, -2, 9'], boundary: ['7, 7, 7', '9, 9, 2 (two equal largest)'], wrong: ['5, x, 9'] } },
    { id: 'p04', group: 'list', num: 4, short: 'Pattern 1, a triangle of stars', page: 'p04-pattern-of-stars',
      title: 'Generate pattern 1 using nested loops: * to *****',
      book: 'section 10.8, page 298',
      tries: { normal: ['5 rows', '3 rows'], boundary: ['1 row'], wrong: ['0 rows, and -2 rows: what should be printed?'] } },
    { id: 'p05', group: 'list', num: 5, short: 'Pattern 2, the numbers 12345 to 1', page: 'p05-pattern-of-numbers',
      title: 'Generate pattern 2 using nested loops: 12345, 1234, 123, 12, 1',
      book: 'section 10.8, page 298',
      tries: { normal: ['5 rows', '4 rows'], boundary: ['1 row'], wrong: ['0 rows'] } },
    { id: 'p06', group: 'list', num: 6, short: 'Pattern 3, the letters A to ABCDE', page: 'p06-pattern-of-letters',
      title: 'Generate pattern 3 using nested loops: A, AB, ABC, ABCD, ABCDE',
      book: 'section 10.8, page 298',
      tries: { normal: ['5 rows'], boundary: ['1 row', '26 rows (the last row ends at Z)'], wrong: ['27 rows: what comes after Z in Unicode?'] } },
    { id: 'p07', group: 'list', num: 7, short: 'The series 1 + x + x² + … + xⁿ', page: 'p07-series-1',
      title: 'Input the value of x and n and print the sum of the series 1 + x + x² + x³ + … + xⁿ',
      book: 'section 10.3, page 287',
      tries: { normal: ['x = 2, n = 5', 'x = 1.5, n = 3'], boundary: ['n = 0 (only the term 1)'], wrong: ['x = -1, n = 4 (the terms change sign)', 'n = -2'] } },
    { id: 'p08', group: 'list', num: 8, short: 'The series 1 − x + x² − … ± xⁿ', page: 'p08-series-2',
      title: 'Input the value of x and n and print the sum of the series 1 − x + x² − x³ + … ± xⁿ',
      book: 'Chapter 10, Program 1, page 299',
      tries: { normal: ['x = 2, n = 5', 'x = 3, n = 4'], boundary: ['n = 0', 'x = 1, n = 3'], wrong: ['n = -1'] } },
    { id: 'p09', group: 'list', num: 9, short: 'The series x + x²/2 + … + xⁿ/n', page: 'p09-series-3',
      title: 'Input the value of x and n and print the sum of the series x + x²/2 + x³/3 + … + xⁿ/n',
      book: 'Chapter 10, Program 1, page 299',
      tries: { normal: ['x = 2, n = 4'], boundary: ['n = 1 (only the term x)', 'x = 0'], wrong: ['n = 0: is there a term at all?'] } },
    { id: 'p10', group: 'list', num: 10, short: 'The series x + x²/2! + … + xⁿ/n!', page: 'p10-series-4',
      title: 'Input the value of x and n and print the sum of the series x + x²/2! + x³/3! + … + xⁿ/n!',
      book: 'Chapter 10, Program 1, page 299',
      tries: { normal: ['x = 1, n = 5', 'x = 2, n = 4'], boundary: ['n = 1'], wrong: ['n = 0'] } },
    { id: 'p11', group: 'list', num: 11, short: 'A perfect number', page: 'p11-perfect-number',
      title: 'Determine whether a number is a perfect number',
      book: 'Chapter 10, Program 5, page 303',
      tries: { normal: ['28', '6', '12'], boundary: ['1 (it has no proper divisor but itself)'], wrong: ['0, and -6: should the program call them perfect?'] } },
    { id: 'p12', group: 'list', num: 12, short: 'An Armstrong number', page: 'p12-armstrong-number',
      title: 'Determine whether a number is an Armstrong number',
      book: 'Chapter 10, Program 5, page 303, and the entry of section 21.4, page 556',
      tries: { normal: ['153', '371', '100'], boundary: ['7 (one digit)', '0'], wrong: ['-153'] } },
    { id: 'p13', group: 'list', num: 13, short: 'A palindrome number', page: 'p13-palindrome-number',
      title: 'Determine whether a number is a palindrome',
      book: 'Chapter 10, Program 4, page 302',
      tries: { normal: ['12321', '4721'], boundary: ['7', '10 (it ends in 0)'], wrong: ['-121'] } },
    { id: 'p14', group: 'list', num: 14, short: 'Prime or composite', page: 'p14-prime-or-composite',
      title: 'Input a number and check if the number is a prime or composite number',
      book: 'Chapter 10, Program 3, page 300',
      tries: { normal: ['29', '91'], boundary: ['2', '1 (neither prime nor composite)'], wrong: ['0', '-7'] } },
    { id: 'p15', group: 'list', num: 15, short: 'The terms of a Fibonacci series', page: 'p15-fibonacci',
      title: 'Display the terms of a Fibonacci series',
      book: 'Chapter 10, Program 2, page 300',
      tries: { normal: ['10 terms'], boundary: ['1 term', '2 terms'], wrong: ['0 terms', '-5 terms'] } },
    { id: 'p16', group: 'list', num: 16, short: 'The GCD and the LCM', page: 'p16-gcd-and-lcm',
      title: 'Compute the greatest common divisor and least common multiple of two integers',
      book: 'Chapter 10, Program 6, page 303',
      tries: { normal: ['12 and 18', '21 and 30'], boundary: ['7 and 7', '1 and 9'], wrong: ['0 and 5'] } },
    { id: 'p17', group: 'list', num: 17, short: 'Count the kinds of characters', page: 'p17-count-characters',
      title: 'Count and display the number of vowels, consonants, uppercase, lowercase characters in string',
      book: 'Chapter 12, Programs 2 and 3, page 353',
      tries: { normal: ['Python 3.12 is Fun!'], boundary: ['a single letter, A', 'an empty string: press Enter at once'], wrong: ['12345 (no letters at all)'] } },
    { id: 'p18', group: 'list', num: 18, short: 'A palindrome string; convert the case', page: 'p18-palindrome-string',
      title: 'Input a string and determine whether it is a palindrome or not; convert the case of characters in a string',
      book: 'Chapter 12, Program 6, page 355, and section 21.2 (case.py), page 555',
      tries: { normal: ['Level', 'Python'], boundary: ['a', 'an empty string'], wrong: ['Never odd or even (the spaces)'] } },
    { id: 'p19', group: 'list', num: 19, short: 'The largest and the smallest in a list or tuple', page: 'p19-largest-smallest-in-list',
      title: 'Find the largest/smallest number in a list/tuple',
      book: 'Chapter 13, Program 1, page 385, and Chapter 14, Program 1, page 415',
      tries: { normal: ['12, 7, 15, 9, 4'], boundary: ['one number only', '5, 5, 5'], wrong: ['no numbers at all: an empty list'] } },
    { id: 'p20', group: 'list', num: 20, short: 'Swap at the even and odd locations', page: 'p20-swap-even-odd-locations',
      title: 'Input a list of numbers and swap elements at the even location with the elements at the odd location',
      book: 'section 21.3, page 555',
      tries: { normal: ['6 numbers: 10, 20, 30, 40, 50, 60'], boundary: ['5 numbers: 1, 2, 3, 4, 5', '1 number: 7'], wrong: ['0 numbers'] } },
    { id: 'p21', group: 'list', num: 21, short: 'Search a list or tuple', page: 'p21-search',
      title: 'Input a list/tuple of elements, search for a given element in the list/tuple',
      book: 'Chapter 13, Program 2, page 386, and Chapter 14, Program 2, page 415',
      tries: { normal: ['search 15 in 12, 7, 15, 9'], boundary: ['the first item, the last item, an item that is there twice'], wrong: ['an item that is not there', 'an empty list'] } },
    { id: 'p22', group: 'list', num: 22, short: 'The students with marks above 75', page: 'p22-marks-above-75',
      title: 'Create a dictionary with the roll number, name and marks of n students in a class and display the names of students who have marks above 75',
      book: 'Chapter 15, Program 3, page 444',
      tries: { normal: ['3 students, marks 82, 64, 91'], boundary: ['a student with exactly 75 (above 75?)'], wrong: ['n = 0', 'no student above 75: what should the program say?'] } },

    { id: 'm01', group: 'more', num: 23, short: 'A leap year', page: 'm01-leap-year',
      title: 'Input a year and say whether it is a leap year',
      book: 'Chapter 9, Program 4, page 269',
      tries: { normal: ['2024', '2027'], boundary: ['1900 (not a leap year)', '2000 (a leap year)'], wrong: ['-4', 'twenty'] } },
    { id: 'm02', group: 'more', num: 24, short: 'A grade from a percentage', page: 'm02-grade',
      title: 'Input a percentage and display the grade, with a check that the percentage is possible',
      book: 'section 9.5 (grade.py), page 260',
      tries: { normal: ['82', '64.5'], boundary: ['90, 75 and 60, each cut-off', '0 and 100'], wrong: ['105', '-4'] } },
    { id: 'm03', group: 'more', num: 25, short: 'The factorial of a number', page: 'm03-factorial',
      title: 'Input a whole number and display its factorial',
      book: 'section 10.3 (factorial.py), page 287',
      tries: { normal: ['5', '10'], boundary: ['0 (0! is 1)', '1'], wrong: ['-3'] } },
    { id: 'm04', group: 'more', num: 26, short: 'The sum and the reverse of the digits', page: 'm04-sum-and-reverse-of-digits',
      title: 'Input a whole number and display the sum of its digits and the number reversed',
      book: 'Chapter 10, Program 4, page 302',
      tries: { normal: ['4721'], boundary: ['7', '1000 (its reverse is 1)'], wrong: ['-45'] } },
    { id: 'm05', group: 'more', num: 27, short: 'Count the words', page: 'm05-count-words',
      title: 'Input a sentence and count its words',
      book: 'Chapter 12, Program 4, page 354',
      tries: { normal: ['the store opens at ten'], boundary: ['one word', 'an empty sentence'], wrong: ['two  spaces between two words'] } },
    { id: 'm06', group: 'more', num: 28, short: 'The frequency of each item of a list', page: 'm06-frequency-in-a-list',
      title: 'Input a list and display each item once, with the number of times it appears',
      book: 'Chapter 13, Program 3, page 386',
      tries: { normal: ['M, L, M, S, M, L'], boundary: ['one item', 'S, S, S'], wrong: ['an empty list'] } },
    { id: 'm07', group: 'more', num: 29, short: 'Count each character with a dictionary', page: 'm07-count-each-character',
      title: 'Input a string and count how many times each character appears, using a dictionary',
      book: 'Chapter 15, Program 1, page 442',
      tries: { normal: ['good fit good price'], boundary: ['a', 'an empty string'], wrong: ['Aa (is A the same as a?)'] } },
    { id: 'm08', group: 'more', num: 30, short: 'Guess the number', page: 'm08-guess-the-number',
      title: 'The computer picks a number from 1 to 100 with the random module; the user guesses until right',
      book: 'Chapter 16, Program 2, page 468',
      tries: { normal: ['50, then halve the range each time'], boundary: ['a guess of 1 and a guess of 100'], wrong: ['0, 150, a word'] } },

    { id: 'k01', group: 'case', num: 31, short: 'Case: the price list', page: 'k01-case-price-list',
      title: 'Case program: the store’s price list (a dictionary), seven tasks',
      book: 'Chapter 15 (dictionaries), page 427',
      tries: { normal: ['task 3: Cap'], boundary: ['task 3: cap, in small letters'], wrong: ['task 3: Shoes, which the store does not sell'] } },
    { id: 'k02', group: 'case', num: 32, short: 'Case: the order ID', page: 'k02-case-order-id',
      title: 'Case program: an order ID (a string), eight tasks',
      book: 'Chapter 12 (strings), page 337',
      tries: { normal: ['task 8: ORD-2027-0001-M'], boundary: ['task 8: ORD-2027-0001 (three parts)'], wrong: ['task 8: hello'] } },
    { id: 'k03', group: 'case', num: 33, short: 'Case: the week’s footfall', page: 'k03-case-footfall',
      title: 'Case program: the week’s footfall (a tuple), seven tasks',
      book: 'Chapter 14 (tuples), page 399',
      tries: { normal: ['task 7: Thu'], boundary: ['task 7: Mon (no day before it)'], wrong: ['task 7: Funday'] } },
    { id: 'k04', group: 'case', num: 34, short: 'Case: the sizes sold', page: 'k04-case-sizes',
      title: 'Case program: the sizes sold in a day (a list), seven tasks',
      book: 'Chapter 13 (lists), page 367',
      tries: { normal: ['task 7: L'], boundary: ['task 7: XL (sold once)'], wrong: ['task 7: m, in a small letter', 'task 7: XXXL'] } },
    { id: 'k05', group: 'case', num: 35, short: 'Case: the sales staff', page: 'k05-case-staff',
      title: 'Case program: the sales staff (a dictionary of tuples), seven tasks',
      book: 'Chapter 7 (the store’s staff table), page 191, and Chapter 15, page 427',
      tries: { normal: ['task 7: Carol'], boundary: ['task 7: Eve, added in task 6'], wrong: ['task 7: carol, and Zed'] } }
  ];
  var GROUPS = [
    { k: 'list', label: 'The Suggested Practical List of the syllabus (Table 21.2 of the book)' },
    { k: 'more', label: 'More programs from the chapters' },
    { k: 'case', label: 'Case programs: one set of data, several small tasks' }
  ];
  /* The parts B to G of an entry (Table 21.4). The keys steps, program, output and learnt are those of the sample. */
  var FIELDS = [
    { k: 'aim', part: 'B', label: 'B · Aim, in my own words (explain any term the program uses)', pl: 'Aim', rows: 3 },
    { k: 'io', part: 'C', label: 'C · Input and output: what the user types, and what the program shows', pl: 'Input and output', rows: 3 },
    { k: 'steps', part: 'D', label: 'D · Steps: the method in numbered steps, written before the program', pl: 'Steps', rows: 6 },
    { k: 'program', part: 'E', label: 'E · Program (typed or pasted from IDLE), with a comment at the top', pl: 'Program', rows: 12, code: true },
    { k: 'output', part: 'F', label: 'F · Output: copied from real runs, a normal input, another, and an unusual one', pl: 'Output', rows: 8, code: true },
    { k: 'learnt', part: 'G', label: 'G · What I learnt, or what went wrong and how I fixed it', pl: 'What I learnt', rows: 3 }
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
      '@page{margin:18mm 16mm 20mm;@bottom-center{content:counter(page);font-family:Calibri,Arial,sans-serif;font-size:10pt}}' +
      'body{font-family:Calibri,"Segoe UI",Arial,sans-serif;font-size:11pt;color:#000;margin:0}' +
      'h1{font-size:24pt;color:#C55A11;margin:0 0 6mm}h2{font-size:15pt;color:#C55A11;margin:0 0 3mm;border-bottom:1px solid #C55A11;padding-bottom:1mm}' +
      'h3{font-size:11pt;margin:4mm 0 1mm}.sheet{page-break-after:always;break-after:page}.sheet:last-child{page-break-after:auto;break-after:auto}' +
      '.cover{text-align:center;padding-top:50mm}.cover table{margin:12mm auto 0;font-size:13pt;border-collapse:collapse}' +
      '.cover td{padding:2.5mm 4mm;text-align:left}.cover td:first-child{color:#555}.blank{display:inline-block;min-width:60mm;border-bottom:1px solid #000}' +
      'table.idx{width:100%;border-collapse:collapse}table.idx th,table.idx td{border:1px solid #888;padding:2mm;text-align:left;vertical-align:top}' +
      'table.idx th{background:#FBE5D6}table.idx td.c{text-align:center}pre{font-family:Consolas,"Courier New",monospace;font-size:9.5pt;white-space:pre-wrap;margin:0;' +
      'border:1px solid #bbb;padding:2mm}.txt{white-space:pre-wrap}.sign{margin-top:10mm;display:flex;justify-content:space-between}' +
      '.sign span{border-top:1px solid #000;padding-top:1mm;min-width:55mm;text-align:center}.cert{padding-top:30mm;font-size:13pt;line-height:2}' +
      '.parta{background:#FBE5D6;padding:2mm 3mm;display:flex;justify-content:space-between;gap:4mm}.none{color:#777;font-style:italic}' +
      '.parth{margin-top:6mm;border:1px solid #888;padding:2mm 3mm;min-height:16mm}.note{color:#555;font-size:9.5pt}</style></head><body>');
    h.push('<div class="sheet cover"><h1>Practical File</h1><div style="font-size:15pt">Computer Science (083) · Class XI</div><table>' +
      STUDENT.map(function (f) { return '<tr><td>' + esc(f.label.replace(/ \(.*\)$/, '')) + '</td><td>' + line(st[f.k]) + '</td></tr>'; }).join('') +
      '</table></div>');
    if (opts.certificate !== false) {
      h.push('<div class="sheet cert"><h2>Certificate</h2><p>This is to certify that ' + line(st.name) + ', roll number ' + line(st.roll) +
        ', of Class ' + line(st.cls) + ', has carried out the practical work in Computer Science (083) recorded in this file during the session ' +
        line(st.session) + '.</p><div class="sign"><span>Teacher</span><span>Examiner</span></div></div>');
    }
    h.push('<div class="sheet"><h2>Index</h2><table class="idx"><thead><tr><th>S. No.</th><th>Program</th><th>Page</th><th>Date</th><th>Remark</th><th>Teacher’s sign</th></tr></thead><tbody>' +
      (list.length ? list.map(function (p, i) {
        return '<tr><td class="c">' + (i + 1) + '</td><td>' + esc(p.title) + '</td><td></td><td class="c">' + esc(day((data.entries[p.id] || {}).date)) + '</td><td></td><td></td></tr>';
      }).join('') : '<tr><td colspan="6" class="none">No program has been written yet.</td></tr>') + '</tbody></table>' +
      (list.length ? '<p class="note">The pages are numbered at the foot: write each entry’s first page in the Page column.</p>' : '') + '</div>');
    list.forEach(function (p, i) {
      var e = data.entries[p.id] || {};
      h.push('<div class="sheet entry" data-id="' + p.id + '"><h2>Program ' + (i + 1) + '</h2><p class="parta"><span><b>A · Program ' + (i + 1) + ':</b> ' + esc(p.title) +
        '</span><span><b>Date:</b> ' + esc(day(e.date)) + '</span></p>' +
        FIELDS.map(function (f) {
          var v = e[f.k] && e[f.k].trim() ? e[f.k] : '';
          return '<h3>' + f.part + ' · ' + esc(f.pl) + '</h3>' +
            (v ? (f.code ? '<pre>' + esc(v) + '</pre>' : '<div class="txt">' + esc(v) + '</div>') : '<p class="none">(not written)</p>');
        }).join('') +
        '<div class="parth"><b>H · Teacher’s remark and sign</b></div></div>');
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
    div.appendChild(el('label', { 'for': 'wb-' + p.id + '-date', 'class': 'wb-label' }, 'A · Date (the file puts in the program’s number and title)'));
    var d = el('input', { id: 'wb-' + p.id + '-date', type: 'date', 'class': 'wb-date' }); d.value = e.date || '';
    d.addEventListener('change', keep); div.appendChild(d);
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
    div.appendChild(el('p', { 'class': 'wb-label' }, 'H · Teacher’s remark and sign: left empty in your file, for the teacher.'));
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
      tbl.innerHTML = GROUPS.map(function (g) {
        return '<h3>' + esc(g.label) + '</h3><table><thead><tr><th>No.</th><th>Program</th><th>Your work</th></tr></thead><tbody>' +
          PROGRAMS.filter(function (p) { return p.group === g.k; }).map(function (p) {
            var e = d.entries[p.id];
            return '<tr><td>' + p.num + '</td><td><a href="' + p.page + '/">' + esc(p.title) + '</a></td><td>' +
              (done(e) ? 'Program and output written' : started(e) ? 'Started' : 'Not started') + '</td></tr>';
          }).join('') + '</tbody></table>';
      }).join('');
    }
    list();
  }

  /* The aim, the inputs to test with and the book's place, above the boxes: <div class="wb-aim" data-wb="p20"></div> */
  function aimHTML(p) {
    var t = p.tries;
    return '<p><b>' + (p.group === 'list' ? 'Aim (the syllabus’s words):' : 'Aim:') + '</b> ' + esc(p.title) + '.</p>' +
      '<p><b>Test it with</b> a normal input: ' + t.normal.map(esc).join('; ') + '. A boundary input: ' + t.boundary.map(esc).join('; ') +
      '. A wrong or unusual input: ' + t.wrong.map(esc).join('; ') + '.</p>' +
      '<p><b>Stuck?</b> The book works this program in ' + esc(p.book) + '. Read it there, close the book, and write your own.</p>';
  }
  function aim(div) { var p = byId(div.getAttribute('data-wb')); if (p) div.innerHTML = aimHTML(p); }

  var api = { KEY: KEY, PROGRAMS: PROGRAMS, GROUPS: GROUPS, FIELDS: FIELDS, STUDENT: STUDENT, empty: empty, clean: clean, load: load, save: save,
              done: done, started: started, printHTML: printHTML, aimHTML: aimHTML, entry: entry, start: start, aim: aim };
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
