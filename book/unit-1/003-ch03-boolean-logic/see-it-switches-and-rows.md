# See it: add switches, watch the rows

*Chapter 3 · section 3.1. The book explains why a truth table with n inputs has 2ⁿ rows; here you add the inputs one at a time and see the rows double.*

Each input of a truth table is a **switch** with two positions: 0 (off) and 1 (on). Start with one switch: two rows. Press *Add a switch*: every row you had appears **twice**, once with the new switch at 0 and once at 1. Press *Show the next row* to fill the table in counting order, or *Show all rows*.

<div class="ch12-lab" markdown="0">
<p><button id="sw31-add" class="md-button md-button--primary">Add a switch</button> <button id="sw31-remove" class="md-button">Remove a switch</button> <button id="sw31-next" class="md-button">Show the next row</button> <button id="sw31-all" class="md-button">Show all rows</button></p>
<p id="sw31-switches"></p>
<p id="sw31-say" class="ch12-note"></p>
<div id="sw31-table"></div>
<h3>Count in 0s and 1s up to 1111</h3>
<p>The rows of a truth table count in binary. Press <i>Add 1</i> and watch four switches count from 0000 to 1111, the last row of a table with four inputs.</p>
<p><button id="sw31-up" class="md-button md-button--primary">Add 1</button> <button id="sw31-reset" class="md-button">Back to 0000</button></p>
<p id="sw31-count" class="ch03-count"></p>
</div>
<script>
document.addEventListener('DOMContentLoaded', function () { Ch03Logic.switchRows('sw31'); });
</script>

**What this shows.** One switch gives 2 rows, two give 2 × 2 = 4, three give 8, four give 16: each new switch **doubles** the rows, so n inputs give **2ⁿ** rows. The rows are always written in counting order, 000, 001, 010 … 111, so that no row is missed and none is written twice.

*Nothing you do here is stored or sent. Every rule on this page follows the book's own program (`50-tools/boolean_lib.py`), and the page was tested against it on more than three thousand expressions.*
