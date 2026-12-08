# See it: hear the page

*Chapter 20 · section 20.4. A screen reader and text to speech, the assistive technology of Table 20.3, tried in your own browser. Nothing you do here is stored or sent*

**Text to speech** reads written words aloud; a **screen reader** does the same for everything on the screen, buttons and menus included, so that a person who cannot see can use a phone or a computer. Press *Read aloud*: your browser's own voice reads the passage, and each word lights up as it is read. Then listen to the two payment screens of the store's app, before and after the developer's fix (Tanvi's story in section 20.4).

<div class="ch12-lab" markdown="0">
<p id="hp20-status" class="ch12-note"></p>
<p id="hp20-passage" class="ch20-passage"></p>
<p><button id="hp20-read" class="md-button md-button--primary">Read aloud</button> <button id="hp20-stop" class="md-button">Stop</button> <label>Speed <select id="hp20-rate"><option value="0.75">slow</option><option value="1" selected>normal</option><option value="1.5">fast</option></select></label></p>
<h3>Two payment screens, as a screen-reader user hears them</h3>
<div class="ch20-mock"><p class="ch20-mock__title">The payment screen before the fix</p><p class="ch20-mock__item">Linen shirt · ₹1,299</p><p><span class="ch20-mockbtn ch20-mockbtn--icon ch20-mockbtn--ok" aria-hidden="true">&#10003;</span><span class="ch20-mockbtn ch20-mockbtn--icon ch20-mockbtn--no" aria-hidden="true">&#10007;</span></p><p><button id="hp20-listen0" class="md-button">Listen as a screen-reader user</button></p><p id="hp20-heard0" class="ch12-note"></p></div>
<div class="ch20-mock"><p class="ch20-mock__title">The payment screen after the fix</p><p class="ch20-mock__item">Linen shirt · ₹1,299</p><p><span class="ch20-mockbtn">Pay ₹1,299</span><span class="ch20-mockbtn">Cancel</span></p><p><button id="hp20-listen1" class="md-button">Listen as a screen-reader user</button></p><p id="hp20-heard1" class="ch12-note"></p></div>

<div id="hp20-answer"></div>
</div>
<script id="hp20-data" type="application/json">{"passage":"Every gadget you own will one day stop being useful. Inside it are metals worth recovering and substances that can poison soil, water and people. Reduce, reuse and repair first; recycle last, only at a registered recycler.","screens":[{"title":"The payment screen before the fix","buttons":[{"shape":"tick","label":""},{"shape":"cross","label":""}],"note":"The buttons are pictures with no text behind them, so the screen reader can only say \"button\". Which one pays and which one cancels? Tanvi cannot tell."},{"title":"The payment screen after the fix","buttons":[{"shape":"text","label":"Pay ₹1,299"},{"shape":"text","label":"Cancel"}],"note":"Each button has a **label**, so the screen reader says what it does. Sighted users read the same words."}],"heardLabel":"The screen reader says:","ready":"Press Read aloud. Your browser reads the passage with its own voice; nothing leaves your device.","reading":"Reading…","noVoice":"This browser has no built-in voice, so it cannot read aloud here. The words of each screen below are still shown as the screen reader would say them."}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch20Society.hearPage(JSON.parse(document.getElementById('hp20-data').textContent));
});
</script>

**What this shows.** A screen reader can only say what the app gives it. A picture with no text behind it is just "button"; a label turns it into "Pay ₹1,299, button". That is why every button, picture and link needs a text label (an exam's assertion and reason asks exactly this).

*Your phone has a real screen reader and read-aloud built in, under its accessibility settings. Try it with your eyes closed for two minutes: it is the best way to understand what an unlabelled button means.*


---

*Chapter 20 names no company, brand or app. Every fact from outside the book on this page was checked on 8 December 2026 against its official text: the E-Waste (Management) Rules, 2022 (Gazette of India), the Central Pollution Control Board, the Press Information Bureau, CBSE Circular Acad-59/2026, the Rights of Persons with Disabilities Act, 2016, the World Health Organization and NCERT. This page explains them for a student and is not legal advice.*
