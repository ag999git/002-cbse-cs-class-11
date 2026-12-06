# See it: mean, median, mode

*Chapter 16 · See it, section 16.7. Type a list of whole numbers: see the sorted list with its middle marked, and the three values with how each was found*

**How it works.** Type whole numbers separated by commas or spaces (up to 200 numbers, each up to a million million), or choose a list. The page shows the three values `statistics` gives, written as Python writes them, and how each was found: the **mean** from the total, the **median** from the sorted list, the **mode** from the counts.

*The lists offered were worked out by Python when this page was made. For a list you type, the page follows the module's rules itself (an exact mean, written as an int when it is whole; the mean of the middle two for an even count; the first value met in a tie); this was tested against Python's `statistics` on thousands of random lists.*

<div class="ch12-lab" markdown="0">
<p><label>Choose: <select id="s16-preset"></select></label></p><p><label>or type: <input id="s16-typed" type="text" size="40" placeholder="12, 7, 15, 9, 15, 4, 11"></label></p>
<div id="s16-answer"></div>
</div>
<script id="s16-data" type="application/json">{"presets":[{"name":"The week's sales (16.7)","list":[12,7,15,9,15,4,11],"python":["10.428571428571429","11","15"]},{"name":"An even count","list":[9,12,4,7,15,11],"python":["9.666666666666666","10.0","9"]},{"name":"A tie for the mode","list":[3,5,5,3,8],"python":["4.8","5","3"]},{"name":"Q11's numbers","list":[5,8,8,3,9,8,4],"python":["6.428571428571429","8","8"]},{"name":"No repeat","list":[6,2,9],"python":["5.666666666666667","6","6"]},{"name":"Negative numbers","list":[-4,2,-4,7],"python":["0.25","-1.0","-4"]}],"maxCount":200,"maxSize":1000000000000}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch16Modules.statsPage(JSON.parse(document.getElementById('s16-data').textContent));
});
</script>

**Things to try.** An even count (the median becomes a float); a list whose mean is whole (the mean has no `.0`); two values equally common (the first one met wins); one number alone. The rules are in section 16.7 of the book and on the [16.7 page](more-16-7-statistics.md).

---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
