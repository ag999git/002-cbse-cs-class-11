# See it: the truth-table maker

*Chapter 3 · section 3.5. The book makes the truth table of an expression column by column; here you type any expression and watch it being made, and check a table you made yourself.*

**How to type.** Letters for inputs; **'** (the key beside Enter) for NOT; **·** or **\*** or a full stop for AND (or simply write the letters side by side: AB); **+** for OR; **⊕** or **^** for XOR; brackets as usual. Up to five letters.

<div class="ch12-lab" markdown="0">
<p><label>Expression <input id="tm35-expr" class="ch03-input" value="(A·B + C')'" size="28"></label> <button id="tm35-make" class="md-button md-button--primary">Make the table</button></p>
<p id="tm35-error" class="ch03-error"></p>
<p><button id="tm35-next" class="md-button">Work out the next column</button> <button id="tm35-all" class="md-button">Show every column</button></p>
<p id="tm35-say" class="ch12-note"></p>
<div id="tm35-table"></div>
<h3>Check your own table</h3>
<p>Made the table on paper first? Type your <b>output column</b>, top to bottom (for example 0111, or 0, 1, 1, 1), and press <i>Check</i>: any row that differs is marked.</p>
<p><label>My output column <input id="tm35-mine" class="ch03-input" size="24"></label> <button id="tm35-check" class="md-button">Check</button></p>
<p id="tm35-check-say"></p>
</div>
<script>
document.addEventListener('DOMContentLoaded', function () { Ch03Logic.tableMaker('tm35'); });
</script>

**The order of the columns** is the order the book uses: inside the brackets first, then NOT, then AND, then OR (B-N-A-O). A NOT over a bracket comes after the bracket's own column.

**Try these** (expressions from the printed chapter): A + B'C · (A + B)(A' + C) · A·B + A'·C + B·C · T'·W + S · A ⊕ B ⊕ C.

*Nothing you do here is stored or sent. Every rule on this page follows the book's own program (`50-tools/boolean_lib.py`), and the page was tested against it on more than three thousand expressions.*
