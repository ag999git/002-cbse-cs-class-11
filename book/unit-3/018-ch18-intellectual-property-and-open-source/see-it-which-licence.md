# See it: Which licence?

*Chapter 18 · See it, section 18.6. Answer a few questions about your own work, a program or a picture, and the page suggests a licence from the chapter, with the reason*

<div class="ch12-lab" markdown="0">
<p id="wl18-options"></p>
<p><button id="wl18-back" class="md-button">Back</button> <button id="wl18-again" class="md-button">Start again</button></p>
<div id="wl18-answer"></div>
</div>
<script id="wl18-data" type="application/json">{"start":"kind","nodes":{"kind":{"q":"What have you made?","options":[{"label":"A program","next":"prog-open"},{"label":"A picture, text, music or a video","next":"cc-keep"}]},"prog-open":{"q":"If someone changes your program and shares it, must their version stay open, with its source code?","options":[{"label":"Yes, always","next":"GPL"},{"label":"No: they may even put it in a closed product","next":"Apache"}]},"cc-keep":{"q":"Do you want to keep any right at all, even to be credited?","options":[{"label":"Yes","next":"cc-money"},{"label":"No, I give it to everyone","next":"CC0"}]},"cc-money":{"q":"May others use it to earn money (on a product, in an advertisement)?","options":[{"label":"Yes","next":"cc-change"},{"label":"No","next":"cc-change-nc"}]},"cc-change":{"q":"May others change it (crop, translate, remix)?","options":[{"label":"Yes, on any terms","next":"CC BY"},{"label":"Yes, but their version must use my licence","next":"CC BY-SA"},{"label":"No changes","next":"CC BY-ND"}]},"cc-change-nc":{"q":"May others change it (crop, translate, remix)?","options":[{"label":"Yes, on any non-commercial terms","next":"CC BY-NC"},{"label":"Yes, but their version must use my licence","next":"CC BY-NC-SA"},{"label":"No changes","next":"CC BY-NC-ND"}]}},"results":{"GPL":{"name":"GPL","why":"The **GNU GPL** is copyleft: every shared changed version must stay under the GPL, with its source code."},"Apache":{"name":"The Apache licence","why":"The **Apache licence** is permissive: others may use and change your program even in closed products, if they keep the licence and notices and mark their changes; contributors also grant their patents."},"CC0":{"name":"CC0","why":"**CC0** gives your work to the public domain: anyone may use it for anything, without asking."},"CC BY":{"name":"CC BY","why":"You must: credit the creator. Use it to earn money: **yes** Change it (adapt it): **yes** Share your changed version: **on any terms**"},"CC BY-SA":{"name":"CC BY-SA","why":"You must: credit the creator; share your adaptation under the same terms. Use it to earn money: **yes** Change it (adapt it): **yes** Share your changed version: **only under the same licence** (SA)"},"CC BY-ND":{"name":"CC BY-ND","why":"You must: credit the creator; share it only as it is: no adaptations. Use it to earn money: **yes** Change it (adapt it): **no** (ND) Share your changed version: **not allowed** (ND)"},"CC BY-NC":{"name":"CC BY-NC","why":"You must: credit the creator; use it only for non-commercial purposes. Use it to earn money: **no** (NC) Change it (adapt it): **yes** Share your changed version: **on any terms**"},"CC BY-NC-SA":{"name":"CC BY-NC-SA","why":"You must: credit the creator; use it only for non-commercial purposes; share your adaptation under the same terms. Use it to earn money: **no** (NC) Change it (adapt it): **yes** Share your changed version: **only under the same licence** (SA)"},"CC BY-NC-ND":{"name":"CC BY-NC-ND","why":"You must: credit the creator; use it only for non-commercial purposes; share it only as it is: no adaptations. Use it to earn money: **no** (NC) Change it (adapt it): **no** (ND) Share your changed version: **not allowed** (ND)"}}}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch18Licences.treePage(JSON.parse(document.getElementById('wl18-data').textContent));
});
</script>

**Nine answers in all:** the GPL or Apache for a program; one of the six Creative Commons licences, or CC0, for a picture, text, music or a video. Section 18.6 of the book explains each.


---

*Chapter 18 names no company, brand or app; the only software named are open-source projects (Python, Linux, LibreOffice). Every law quoted on this page was checked against its official text on 7 December 2026; this page explains the law for a student and is not legal advice.*
