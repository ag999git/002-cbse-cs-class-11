# See it: Random lab, throw a dice 600 times

*Chapter 16 · See it, section 16.5. Three functions, 600 throws each, counted and drawn as bars*

**How it works.** Each function below was called 600 times, as if a dice were thrown 600 times. The bars count how often each number from 0 to 6 came. Press **Throw 600 times again** for a new set (a new seed). Look for two things: **which numbers can come at all**, and **how even the counts are**. With 600 throws, each face of a fair dice comes about 100 times, never exactly: chance makes the counts wander a little.

*Every throw here was made by Python when this page was built, with the seeds 16, 1, 2, 3, 4, 5, 6, 7 (seed 16 first, as in the book): nothing runs in your browser.*

<div class="ch12-lab" markdown="0">
<p><button id="r16-again" class="md-button md-button--primary">Throw 600 times again</button> <span id="r16-seed" class="ch12-note"></span></p>
<div id="r16-answer"></div>
</div>
<script id="r16-data" type="application/json">{"funcs":["random.randint(1, 6)","random.randrange(1, 6)","int(random.random() * 6)"],"runs":[{"seed":16,"sets":[{"first":[3,4,4,3,4,2,4,1,4,6,6,3,2,6,2,1,3,3,3,6],"counts":[0,117,104,90,110,76,103]},{"first":[3,4,4,3,4,2,4,1,4,3,2,2,1,3,3,3,2,5,3,1],"counts":[0,135,130,115,122,98,0]},{"first":[2,2,2,2,2,3,1,3,0,1,2,0,4,1,4,5,1,5,4,4],"counts":[109,106,104,91,95,95,0]}]},{"seed":1,"sets":[{"first":[2,5,1,3,1,4,4,4,6,4,2,1,4,1,4,4,5,1,6,4],"counts":[0,104,102,103,94,113,84]},{"first":[2,5,1,3,1,4,4,4,4,2,1,4,1,4,4,5,1,4,3,2],"counts":[0,117,120,119,111,133,0]},{"first":[0,5,4,1,2,2,3,4,0,0,5,2,4,0,2,4,1,5,5,0],"counts":[89,109,91,108,99,104,0]}]},{"seed":2,"sets":[{"first":[1,1,1,3,2,6,6,3,3,5,2,5,1,5,6,2,4,6,4,6],"counts":[0,101,90,94,103,103,109]},{"first":[1,1,1,3,2,3,3,5,2,5,1,5,2,4,4,5,3,5,4,5],"counts":[0,116,117,128,125,114,0]},{"first":[5,5,0,0,5,4,4,1,3,3,3,0,2,2,4,5,5,3,2,1],"counts":[102,92,106,96,101,103,0]}]},{"seed":3,"sets":[{"first":[2,5,5,2,3,5,4,6,5,1,5,1,4,3,5,2,2,6,4,5],"counts":[0,101,89,100,98,117,95]},{"first":[2,5,5,2,3,5,4,5,1,5,1,4,3,5,2,2,4,5,5,4],"counts":[0,125,101,125,115,134,0]},{"first":[1,3,2,3,3,0,0,5,1,1,5,2,5,2,3,0,3,5,3,4],"counts":[88,103,103,103,106,97,0]}]},{"seed":4,"sets":[{"first":[2,3,1,6,4,4,2,1,1,1,4,5,3,1,2,5,5,3,3,2],"counts":[0,101,106,110,99,97,87]},{"first":[2,3,1,4,4,2,1,1,1,4,5,3,1,2,5,5,3,3,2,1],"counts":[0,119,121,131,113,116,0]},{"first":[1,0,2,0,0,2,5,4,4,1,3,1,1,0,1,5,4,4,4,1],"counts":[105,106,80,88,94,127,0]}]},{"seed":5,"sets":[{"first":[5,3,6,3,6,6,6,5,1,4,2,6,1,2,1,3,4,2,4,5],"counts":[0,86,98,118,101,98,99]},{"first":[5,3,3,5,1,4,2,1,2,1,3,4,2,4,5,1,5,2,1,2],"counts":[0,109,118,138,126,109,0]},{"first":[3,4,4,5,4,5,0,2,5,3,5,0,2,1,3,3,0,1,1,5],"counts":[120,92,105,94,98,91,0]}]},{"seed":6,"sets":[{"first":[5,1,4,3,1,1,2,6,5,4,6,3,3,1,3,4,2,6,4,5],"counts":[0,102,97,93,95,99,114]},{"first":[5,1,4,3,1,1,2,5,4,3,3,1,3,4,2,4,5,5,1,2],"counts":[0,125,116,121,115,123,0]},{"first":[4,4,2,1,0,3,2,4,2,4,1,4,4,2,3,4,1,3,4,1],"counts":[117,84,106,100,94,99,0]}]},{"seed":7,"sets":[{"first":[3,2,4,6,1,1,5,1,3,5,1,5,2,1,1,4,4,1,2,1],"counts":[0,107,107,93,99,109,85]},{"first":[3,2,4,1,1,5,1,3,5,1,5,2,1,1,4,4,1,2,1,5],"counts":[0,128,125,111,111,125,0]},{"first":[1,0,3,0,3,2,0,3,0,2,0,0,2,4,0,1,3,5,3,2],"counts":[117,101,95,95,94,98,0]}]}],"notes":["Gives 1 to 6: both ends included. The right function for a dice.","Gives 1 to 5: like `range(1, 6)`, it stops before 6. A dice that never shows a 6.","Gives 0 to 5: `random()` is less than 1.0, so `random() * 6` is less than 6, and `int()` cuts it down. Add 1 for a dice: `int(random.random() * 6) + 1`."]}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch16Modules.labPage(JSON.parse(document.getElementById('r16-data').textContent));
});
</script>

**What the lab shows.** `randint(1, 6)` gives 1 to 6, `randrange(1, 6)` gives 1 to 5, and `int(random.random() * 6)` gives 0 to 5. All three spread their throws evenly over the numbers they can give. The rules are in section 16.5 of the book.

---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
