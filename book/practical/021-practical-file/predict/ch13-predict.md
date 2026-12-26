# Predict, then run: Chapter 13, Lists

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch13-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>L = [3, 1, 2]
L.append([4])
print(len(L))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>4</pre>
</div>
<div class="pr-item" data-pr="ch13-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>L = [3, 1, 2]
L.extend([4, 5])
print(L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[3, 1, 2, 4, 5]</pre>
</div>
<div class="pr-item" data-pr="ch13-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>L = [5, 2, 9]
print(L.sort())</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>None</pre>
</div>
<div class="pr-item" data-pr="ch13-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>L = [5, 2, 9]
print(sorted(L, reverse=True), L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[9, 5, 2] [5, 2, 9]</pre>
</div>
<div class="pr-item" data-pr="ch13-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>L = [10, 20, 30, 40]
L[1:3] = [0]
print(L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[10, 0, 40]</pre>
</div>
<div class="pr-item" data-pr="ch13-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>L = [1, 2, 3]
print(L * 2)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[1, 2, 3, 1, 2, 3]</pre>
</div>
<div class="pr-item" data-pr="ch13-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>L = [4, 8, 4, 2]
L.remove(4)
print(L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[8, 4, 2]</pre>
</div>
<div class="pr-item" data-pr="ch13-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>L = [4, 8, 4, 2]
print(L.pop(1), L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>8 [4, 4, 2]</pre>
</div>
<div class="pr-item" data-pr="ch13-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>L = [[1, 2], [3, 4]]
print(L[1][0])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3</pre>
</div>
<div class="pr-item" data-pr="ch13-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>L = [1, 2, 3]
L.insert(10, 9)
print(L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[1, 2, 3, 9]</pre>
</div>
<div class="pr-item" data-pr="ch13-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>print([1, 2, 3] &lt; [1, 3])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>True</pre>
</div>
<div class="pr-item" data-pr="ch13-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>L = list(&quot;abc&quot;)
L.reverse()
print(L)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[&#x27;c&#x27;, &#x27;b&#x27;, &#x27;a&#x27;]</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
