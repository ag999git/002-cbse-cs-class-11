# See it: the gate player

*Chapter 3 · sections 3.2 to 3.4. The book gives each gate's symbol, rule and truth table; here you press the inputs and watch the output and its row of the table.*

Choose a gate. Press an input to change it between 0 and 1: the lamp shows the output, and the row of the truth table that you are on lights up. With *three inputs*, AND, OR, NAND and NOR keep their rule; XOR gives 1 when an **odd** number of inputs are 1.

<div class="ch12-lab" markdown="0">
<p><label>Gate <select id="gp32-gate"><option>NOT</option><option selected>AND</option><option>OR</option><option>NAND</option><option>NOR</option><option>XOR</option><option>XNOR</option></select></label> <label>Inputs <select id="gp32-n"><option value="2" selected>two</option><option value="3">three</option></select></label></p>
<p id="gp32-inputs"></p>
<p id="gp32-out" class="ch03-big"></p>
<p id="gp32-rule" class="ch12-note"></p>
<div id="gp32-table"></div>
</div>
<script>
document.addEventListener('DOMContentLoaded', function () { Ch03Logic.gatePlayer('gp32'); });
</script>

**Try these.** (1) With AND, find the only row that gives 1. (2) With OR, find the only row that gives 0. (3) With NAND and then NOR, do the same: what changed? (4) With three inputs, set XOR to 1, 1, 1: is the output 0 or 1, and why?

??? success "The answer (try first)"

    (1) A = 1 and B = 1 (every input 1). (2) A = 0 and B = 0 (every input 0). (3) NAND gives 0 only in the row where AND gave 1, and NOR gives 1 only in the row where OR gave 0: each is its gate turned round. (4) 1: three inputs are 1, an odd number.



*Nothing you do here is stored or sent. Every rule on this page follows the book's own program (`50-tools/boolean_lib.py`), and the page was tested against it on more than three thousand expressions.*
