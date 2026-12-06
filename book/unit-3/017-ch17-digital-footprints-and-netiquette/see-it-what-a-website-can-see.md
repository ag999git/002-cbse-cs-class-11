# See it: What a website can see about you

*Chapter 17 · See it, section 17.2. What your own browser tells every website you open, read here in your own browser*

**Nothing is sent from this page.** The table below is filled in by your own browser, on your own device, from what it already tells **every** site with every request. This page loads nothing from any other site and sends nothing anywhere. One honest note: this website, like every website, received your **IP address** when you opened this page (section 17.1 shows why: the reply must come back to you). This page does not look it up or show it.

<div class="ch12-lab" markdown="0">
<div id="ws17-table"></div>
<p class="ch12-note">The log line a server would write for this visit (your real IP address is replaced by an example address):</p>
<div id="ws17-log"></div>
<p class="ch12-note">A cookie of this page:</p>
<div id="ws17-cookie"></div>
<p><button id="ws17-set" class="md-button md-button--primary">Keep a cookie</button> <button id="ws17-del" class="md-button">Delete it</button></p>
</div>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch17Footprints.seePage(window);
});
</script>

**What it shows.** None of these facts is your name, yet together they describe your device closely: this is how a site can recognise a browser even without cookies (it is called *fingerprinting*; see [Beyond the syllabus](beyond-more-on-footprints.md)). The cookie buttons show how a site **keeps** something in your browser: press **Keep a cookie**, reload the page, and it is still there; **Delete it** removes it. Your browser's settings list every cookie kept by every site (17.2, "Where you can see your own footprint").

**Words on this page:** the **user agent** is the line naming your browser and system; the **referrer** is the page you came from. Both are explained on [Cookies and private browsing](sometimes-asked-cookies-and-private-browsing.md).


---

*Chapter 17 has no programs. Every example address on this page comes from the ranges kept for examples (198.51.100.x, 203.0.113.x, names ending in `.example`); no company, app or browser is named, except the official places to report a crime.*
