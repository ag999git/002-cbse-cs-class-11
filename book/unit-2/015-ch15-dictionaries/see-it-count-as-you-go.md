# See it: count as you go

*Chapter 15 · See it, section 15.9. The counting dictionary of Program 1 drawn after each character: the new key, or the count that goes up, in orange*

**The rule.** Program 1 counts each character of a text with one line inside its loop (the `get()` form of `count2.py`):

```python
counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
```

`counts.get(ch, 0)` is the count so far, or 0 for a character that is not a key yet; adding 1 and storing it either **adds a new key** (count 1) or **puts the count up**.

**How it works.** Choose a text, or type your own (up to 40 characters), and press *Next* to go through it one character at a time. Watch: a capital letter and a small letter are different keys; the space is a character too; the keys stay in the order they were first met.

*The 7 texts offered were counted by Python when this page was made (66 steps). For a text you type, the page follows the same rule itself; it was tested against Python on thousands of texts.*

<div class="ch12-lab" markdown="0">
<p><label>Text: <select id="k15-word"></select></label> <label>or type: <input id="k15-typed" type="text" maxlength="40" size="24"></label></p><p><button id="k15-prev" class="md-button">Back</button> <button id="k15-next" class="md-button md-button--primary">Next</button> <button id="k15-end" class="md-button">To the end</button></p>
<div id="k15-answer"></div>
</div>
<script id="k15-data" type="application/json">{"words":[{"text":"good fit good price","states":[["g",[["g",1]],"new"],["o",[["g",1],["o",1]],"new"],["o",[["g",1],["o",2]],"up"],["d",[["g",1],["o",2],["d",1]],"new"],[" ",[["g",1],["o",2],["d",1],[" ",1]],"new"],["f",[["g",1],["o",2],["d",1],[" ",1],["f",1]],"new"],["i",[["g",1],["o",2],["d",1],[" ",1],["f",1],["i",1]],"new"],["t",[["g",1],["o",2],["d",1],[" ",1],["f",1],["i",1],["t",1]],"new"],[" ",[["g",1],["o",2],["d",1],[" ",2],["f",1],["i",1],["t",1]],"up"],["g",[["g",2],["o",2],["d",1],[" ",2],["f",1],["i",1],["t",1]],"up"],["o",[["g",2],["o",3],["d",1],[" ",2],["f",1],["i",1],["t",1]],"up"],["o",[["g",2],["o",4],["d",1],[" ",2],["f",1],["i",1],["t",1]],"up"],["d",[["g",2],["o",4],["d",2],[" ",2],["f",1],["i",1],["t",1]],"up"],[" ",[["g",2],["o",4],["d",2],[" ",3],["f",1],["i",1],["t",1]],"up"],["p",[["g",2],["o",4],["d",2],[" ",3],["f",1],["i",1],["t",1],["p",1]],"new"],["r",[["g",2],["o",4],["d",2],[" ",3],["f",1],["i",1],["t",1],["p",1],["r",1]],"new"],["i",[["g",2],["o",4],["d",2],[" ",3],["f",1],["i",2],["t",1],["p",1],["r",1]],"up"],["c",[["g",2],["o",4],["d",2],[" ",3],["f",1],["i",2],["t",1],["p",1],["r",1],["c",1]],"new"],["e",[["g",2],["o",4],["d",2],[" ",3],["f",1],["i",2],["t",1],["p",1],["r",1],["c",1],["e",1]],"new"]],"repr":"{'g': 2, 'o': 4, 'd': 2, ' ': 3, 'f': 1, 'i': 2, 't': 1, 'p': 1, 'r': 1, 'c': 1, 'e': 1}"},{"text":"banana","states":[["b",[["b",1]],"new"],["a",[["b",1],["a",1]],"new"],["n",[["b",1],["a",1],["n",1]],"new"],["a",[["b",1],["a",2],["n",1]],"up"],["n",[["b",1],["a",2],["n",2]],"up"],["a",[["b",1],["a",3],["n",2]],"up"]],"repr":"{'b': 1, 'a': 3, 'n': 2}"},{"text":"mississippi","states":[["m",[["m",1]],"new"],["i",[["m",1],["i",1]],"new"],["s",[["m",1],["i",1],["s",1]],"new"],["s",[["m",1],["i",1],["s",2]],"up"],["i",[["m",1],["i",2],["s",2]],"up"],["s",[["m",1],["i",2],["s",3]],"up"],["s",[["m",1],["i",2],["s",4]],"up"],["i",[["m",1],["i",3],["s",4]],"up"],["p",[["m",1],["i",3],["s",4],["p",1]],"new"],["p",[["m",1],["i",3],["s",4],["p",2]],"up"],["i",[["m",1],["i",4],["s",4],["p",2]],"up"]],"repr":"{'m': 1, 'i': 4, 's': 4, 'p': 2}"},{"text":"Python is fun","states":[["P",[["P",1]],"new"],["y",[["P",1],["y",1]],"new"],["t",[["P",1],["y",1],["t",1]],"new"],["h",[["P",1],["y",1],["t",1],["h",1]],"new"],["o",[["P",1],["y",1],["t",1],["h",1],["o",1]],"new"],["n",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1]],"new"],[" ",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1],[" ",1]],"new"],["i",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1],[" ",1],["i",1]],"new"],["s",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1],[" ",1],["i",1],["s",1]],"new"],[" ",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1],[" ",2],["i",1],["s",1]],"up"],["f",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1],[" ",2],["i",1],["s",1],["f",1]],"new"],["u",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",1],[" ",2],["i",1],["s",1],["f",1],["u",1]],"new"],["n",[["P",1],["y",1],["t",1],["h",1],["o",1],["n",2],[" ",2],["i",1],["s",1],["f",1],["u",1]],"up"]],"repr":"{'P': 1, 'y': 1, 't': 1, 'h': 1, 'o': 1, 'n': 2, ' ': 2, 'i': 1, 's': 1, 'f': 1, 'u': 1}"},{"text":"aAbB","states":[["a",[["a",1]],"new"],["A",[["a",1],["A",1]],"new"],["b",[["a",1],["A",1],["b",1]],"new"],["B",[["a",1],["A",1],["b",1],["B",1]],"new"]],"repr":"{'a': 1, 'A': 1, 'b': 1, 'B': 1}"},{"text":"2025-26","states":[["2",[["2",1]],"new"],["0",[["2",1],["0",1]],"new"],["2",[["2",2],["0",1]],"up"],["5",[["2",2],["0",1],["5",1]],"new"],["-",[["2",2],["0",1],["5",1],["-",1]],"new"],["2",[["2",3],["0",1],["5",1],["-",1]],"up"],["6",[["2",3],["0",1],["5",1],["-",1],["6",1]],"new"]],"repr":"{'2': 3, '0': 1, '5': 1, '-': 1, '6': 1}"},{"text":"\u0928\u092e\u0938\u094d\u0924\u0947","states":[["\u0928",[["\u0928",1]],"new"],["\u092e",[["\u0928",1],["\u092e",1]],"new"],["\u0938",[["\u0928",1],["\u092e",1],["\u0938",1]],"new"],["\u094d",[["\u0928",1],["\u092e",1],["\u0938",1],["\u094d",1]],"new"],["\u0924",[["\u0928",1],["\u092e",1],["\u0938",1],["\u094d",1],["\u0924",1]],"new"],["\u0947",[["\u0928",1],["\u092e",1],["\u0938",1],["\u094d",1],["\u0924",1],["\u0947",1]],"new"]],"repr":"{'\u0928': 1, '\u092e': 1, '\u0938': 1, '\u094d': 1, '\u0924': 1, '\u0947': 1}"}],"maxLength":40}</script>
<script>
document.addEventListener('DOMContentLoaded', function () {
  Ch15Dicts.countPage(JSON.parse(document.getElementById('k15-data').textContent));
});
</script>

**After counting.** The four programs of section 15.9 with their flowcharts, and five more, are on the [15.9 page](more-15-9-programs.md).

---

*Every output and every error message on this page was made by running Python 3.12.7.*
