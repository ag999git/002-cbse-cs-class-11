# See it: De Morgan's laws in Venn diagrams

*Chapter 3 · section 3.6. The book proves De Morgan's laws with truth tables; here you see them in Venn diagrams, step by step, and then shade any expression yourself.*

**How to read every picture.** The **rectangle** stands for every possible case. **Circle A** holds the cases where A is 1, and **circle B** the cases where B is 1. Where the circles overlap, both are 1; outside both, both are 0. The **shaded** part is where the expression is 1. A' is read "A prime" or "NOT A".

<div class="ch12-lab" markdown="0">
<p><img id="vn36-pic" class="ch03-venn-pic" src="" alt=""></p>
<p id="vn36-cap"></p>
<p><button id="vn36-prev" class="md-button">Previous step</button> <button id="vn36-nextstep" class="md-button md-button--primary">Next step</button></p>
<h3>Shade it yourself</h3>
<p>Type two expressions in A and B (or press one of the pairs). Each is shaded from its own truth table. The same picture means the two are equal.</p>
<p><button id="vn36-pair0" class="md-button">(A + B)' and A'·B'</button> <button id="vn36-pair1" class="md-button">(A·B)' and A' + B'</button> <button id="vn36-pair2" class="md-button">(A + B)' and A' + B'</button> <button id="vn36-pair3" class="md-button">(A·B)' and A'·B'</button> <button id="vn36-pair4" class="md-button">(A' + B')' and A·B</button> <button id="vn36-pair5" class="md-button">A + A'·B and A + B</button></p>
<div class="ch03-venn-pair"><div><p><label>Left <input id="vn36-eL" class="ch03-input" value="(A + B)'" size="16"></label></p><canvas id="vn36-cL" width="300" height="190"></canvas><p id="vn36-rL" class="ch12-note"></p><p id="vn36-errL" class="ch03-error"></p></div><div><p><label>Right <input id="vn36-eR" class="ch03-input" value="A'·B'" size="16"></label></p><canvas id="vn36-cR" width="300" height="190"></canvas><p id="vn36-rR" class="ch12-note"></p><p id="vn36-errR" class="ch03-error"></p></div></div>
<p><button id="vn36-compare" class="md-button md-button--primary">Shade both</button></p>
<p id="vn36-verdict"></p>
</div>
<script id="vn36-data" type="application/json">{"imgBase": "../../../assets/images/ch03/", "steps": [{"img": "c03-venn-dm-row1-v11-1.png", "alt": "All cases, A, and A'", "text": "The rectangle holds every case; circle A holds the cases where A is 1. <b>A</b> is everything inside circle A; <b>A'</b> is <b>everything outside it</b>. A and A' together fill the rectangle and never overlap."}, {"img": "c03-venn-dm-row2-v11-1.png", "alt": "B, B', and A' and B' together", "text": "<b>B</b> is everything inside circle B; <b>B'</b> is everything outside it. The third picture puts A' and B' on one rectangle: the pale parts are outside <b>one</b> circle only, the deeper part is outside <b>both</b>, and the overlap in the middle is covered by neither."}, {"img": "c03-venn-dm-row3-v11-1.png", "alt": "A + B, (A + B)', and A' · B'", "text": "<b>The first law.</b> A + B shades both circles; its NOT, <b>(A + B)'</b>, shades everything <b>outside both circles</b>. A' · B' is 1 only where A' and B' are both 1: the deeper part of step 2, again everything outside both circles. The same picture: <b>(A + B)' = A' · B'</b>."}, {"img": "c03-venn-dm-row4-v11-1.png", "alt": "A · B, (A · B)', and A' + B'", "text": "<b>The second law.</b> A · B shades only the overlap; its NOT, <b>(A · B)'</b>, shades <b>everything except the overlap</b>. A' + B' is 1 wherever A' or B' is 1: every pale or deeper part of step 2, again everything except the overlap. The same picture: <b>(A · B)' = A' + B'</b>."}, {"img": "c03-venn-dm-row5-v11-1.png", "alt": "A' + B', (A' + B')', and A · B", "text": "Take the NOT once more. A' + B' is everything except the overlap, so <b>(A' + B')'</b> is the overlap alone: the picture of <b>A · B</b>. In the same way, (A' · B')' = A + B."}], "pairs": [["(A + B)'", "A'·B'"], ["(A·B)'", "A' + B'"], ["(A + B)'", "A' + B'"], ["(A·B)'", "A'·B'"], ["(A' + B')'", "A·B"], ["A + A'·B", "A + B"]]}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch03Logic.vennPage('vn36', JSON.parse(document.getElementById('vn36-data').textContent));
});
</script>

**In one line:** in a Venn diagram a prime shades **the outside**, AND shades **the overlap** of two shadings, and OR shades **all of both**. So the outside of (A or B) is the overlap of the two outsides (first law), and the outside of (A and B) is all of the two outsides together (second law).

**Two traps to try.** Press the third and fourth pairs: (A + B)' and A' + B' are **different** pictures, and so are (A·B)' and A'·B'. Opening the bracket without changing the sign is the most common De Morgan mistake.

*Nothing you do here is stored or sent. Every rule on this page follows the book's own program (`50-tools/boolean_lib.py`), and the page was tested against it on more than three thousand expressions.*
