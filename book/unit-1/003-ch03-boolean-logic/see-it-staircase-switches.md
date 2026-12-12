# See it: the staircase switches

*Chapter 3 · section 3.4 (and the 3-input XOR of section 3.5). The book explains why two staircase switches make an XOR gate; here you flip them.*

A light on a staircase has a switch at the bottom and one at the top. Flip **either** switch and the light changes. Each switch is an input (down = 0, up = 1); the light is the output. Then press *Add a middle switch*: a long corridor with three switches is a **3-input XOR**.

<div class="ch12-lab" markdown="0">
<p id="st34-switches"></p>
<p id="st34-light" class="ch03-big"></p>
<p><button id="st34-middle" class="md-button">Add a middle switch</button></p>
<div id="st34-table"></div>
</div>
<script>
document.addEventListener('DOMContentLoaded', function () { Ch03Logic.staircase('st34'); });
</script>

**What this shows.** With two switches the light is on when the switches are in **different** positions: that is XOR, A ⊕ B. Every flip changes the light, so the light is on when the number of switches that are up is **odd**. That is why a 3-input XOR gives 1 for 1, 1, 1 (three is odd), the trap of section 3.5.

![A 3-input XOR built from two XOR gates](../../assets/images/ch03/c03-fig-xor3.png){ width="420" }

*Reading the figure:* a 3-input XOR is two 2-input XOR gates in a chain: (A ⊕ B) ⊕ C. Each XOR flips its output once for every input that is 1.

*Nothing you do here is stored or sent. Every rule on this page follows the book's own program (`50-tools/boolean_lib.py`), and the page was tested against it on more than three thousand expressions.*
