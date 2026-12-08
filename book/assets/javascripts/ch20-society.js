/* Chapter 20: the three See-it pages (8 Dec 2026; online plan ch20-online-plan-v3-1.md, P9-P11; O-B approved).
   Where should it go? and Is this app easy for everyone?: every item, screen and answer was written once in the
   generator (tools/ch20_seeit.py), checked there and stored in the page; this script only shows what is stored.
   Hear the page: the visitor's own browser reads the passage aloud with its built-in speech (speechSynthesis), and
   shows what a screen reader says for an unlabelled and a labelled button. Nothing is stored or sent: this script
   sends nothing and loads nothing. */
(function (root) {
  'use strict';

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>');
  }

  /* ---------------------------------------------------------------- a quiz, one item at a time */
  function quizPage(prefix, data, doc) {
    doc = doc || root.document;
    function $(id) { return doc.getElementById(prefix + '-' + id); }
    var order = data.items.map(function (_, i) { return i; });
    var k = 0, score = 0, answered = false;
    $('choices').innerHTML = data.choices.map(function (c, i) {
      return '<button class="ch17-choice" id="' + prefix + '-c' + i + '">' + esc(c) + '</button>';
    }).join(' ');
    function itemHtml(it) {
      var h = '';
      if (it.img) {
        h += '<p><img class="ch20-screen" src="' + esc(data.imgBase + it.img) + '" alt="' + esc(it.alt) + '"></p>';
      }
      return h + '<p class="ch17-item">' + inline(it.text) + '</p>';
    }
    function show() {
      answered = false;
      var it = data.items[order[k]];
      $('count').innerHTML = data.noun + ' ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
      $('item').innerHTML = itemHtml(it);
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
      var h = '<p class="' + (right ? 'ch16-right' : 'ch16-wrong') + '"><b>' + (right ? 'Right' : 'Not quite') +
        ':</b> ' + inline(it.answer) + '.</p>';
      if (!right && data.wrongWhy && data.wrongWhy[data.choices[i]]) {
        h += '<p>' + inline(data.wrongWhy[data.choices[i]]) + '</p>';
      }
      h += '<p>' + inline(it.why) + '</p>';
      $('answer').innerHTML = h;
      $('count').innerHTML = data.noun + ' ' + (k + 1) + ' of ' + order.length + ' · score ' + score;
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
      for (var i = order.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var t = order[i]; order[i] = order[j]; order[j] = t;
      }
      k = 0; score = 0; show();
    };
    show();
    return { order: order, choose: choose };
  }

  /* ---------------------------------------------------------------- what a screen reader says for a set of buttons */
  function readerSays(buttons) {
    return buttons.map(function (b) { return b.label ? b.label + ', button' : 'button'; });
  }

  /* ---------------------------------------------------------------- Hear the page */
  function hearPage(data, doc, speech, Utterance) {
    doc = doc || root.document;
    speech = speech === undefined ? root.speechSynthesis : speech;
    Utterance = Utterance || root.SpeechSynthesisUtterance;
    function $(id) { return doc.getElementById('hp20-' + id); }
    var words = data.passage.split(' ');
    function drawPassage(active) {
      $('passage').innerHTML = words.map(function (w, i) {
        return '<span class="' + (i === active ? 'ch20-word ch20-word--on' : 'ch20-word') + '">' + esc(w) + '</span>';
      }).join(' ');
    }
    drawPassage(-1);
    var starts = [];
    var pos = 0;
    words.forEach(function (w) { starts.push(pos); pos += w.length + 1; });
    function wordAt(ch) {
      var i = 0;
      while (i + 1 < starts.length && starts[i + 1] <= ch) i++;
      return i;
    }
    var canSpeak = !!(speech && Utterance);
    if (!canSpeak) {
      $('status').innerHTML = data.noVoice;
      $('read').disabled = true;
      $('stop').disabled = true;
    } else {
      $('status').innerHTML = data.ready;
    }
    function say(text, onWord, onEnd) {
      if (!canSpeak) return null;
      speech.cancel();
      var u = new Utterance(text);
      u.rate = parseFloat($('rate').value) || 1;
      u.onboundary = function (e) { if (onWord && e.name !== 'sentence') onWord(e.charIndex); };
      u.onend = function () { if (onEnd) onEnd(); };
      speech.speak(u);
      return u;
    }
    $('read').onclick = function () {
      $('status').innerHTML = data.reading;
      return say(data.passage, function (ch) { drawPassage(wordAt(ch)); },
        function () { drawPassage(-1); $('status').innerHTML = data.ready; });
    };
    $('stop').onclick = function () {
      if (canSpeak) speech.cancel();
      drawPassage(-1);
      $('status').innerHTML = data.ready;
    };
    data.screens.forEach(function (s, n) {
      $('listen' + n).onclick = function () {
        var said = readerSays(s.buttons);
        $('heard' + n).innerHTML = '<b>' + esc(data.heardLabel) + '</b> ' + said.map(function (x) {
          return '“' + esc(x) + '”';
        }).join(' · ') + '<br>' + inline(s.note);
        say(said.join('. '));
        return said;
      };
    });
    return { wordAt: wordAt, words: words };
  }

  var api = { quizPage: quizPage, readerSays: readerSays, hearPage: hearPage };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Ch20Society = api;
})(typeof window !== 'undefined' ? window : this);
