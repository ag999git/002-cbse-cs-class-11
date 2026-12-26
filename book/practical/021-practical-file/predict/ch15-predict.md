# Predict, then run: Chapter 15, Dictionaries

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch15-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1, &quot;b&quot;: 2}
d[&quot;a&quot;] = 5
print(d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{&#x27;a&#x27;: 5, &#x27;b&#x27;: 2}</pre>
</div>
<div class="pr-item" data-pr="ch15-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1, &quot;b&quot;: 2}
print(d.get(&quot;c&quot;, 0))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>0</pre>
</div>
<div class="pr-item" data-pr="ch15-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>d = {&quot;x&quot;: 1, &quot;x&quot;: 2}
print(d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{&#x27;x&#x27;: 2}</pre>
</div>
<div class="pr-item" data-pr="ch15-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1, &quot;b&quot;: 2}
print(list(d.keys()))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[&#x27;a&#x27;, &#x27;b&#x27;]</pre>
</div>
<div class="pr-item" data-pr="ch15-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1, &quot;b&quot;: 2}
print(len(d), &quot;a&quot; in d, 1 in d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2 True False</pre>
</div>
<div class="pr-item" data-pr="ch15-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1}
d.update({&quot;b&quot;: 2, &quot;a&quot;: 3})
print(d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{&#x27;a&#x27;: 3, &#x27;b&#x27;: 2}</pre>
</div>
<div class="pr-item" data-pr="ch15-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1, &quot;b&quot;: 2}
print(d.pop(&quot;a&quot;), d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>1 {&#x27;b&#x27;: 2}</pre>
</div>
<div class="pr-item" data-pr="ch15-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1}
del d[&quot;a&quot;]
print(d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{}</pre>
</div>
<div class="pr-item" data-pr="ch15-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>d = dict([(&quot;x&quot;, 1), (&quot;y&quot;, 2)])
print(d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{&#x27;x&#x27;: 1, &#x27;y&#x27;: 2}</pre>
</div>
<div class="pr-item" data-pr="ch15-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>d = {[1]: &quot;a&quot;}</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>TypeError: unhashable type: &#x27;list&#x27;</pre>
</div>
<div class="pr-item" data-pr="ch15-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>d = {&quot;b&quot;: 20, &quot;a&quot;: 10, &quot;c&quot;: 30}
print(sorted(d.values(), reverse=True)[0])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>30</pre>
</div>
<div class="pr-item" data-pr="ch15-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>d = dict.fromkeys([&quot;x&quot;, &quot;y&quot;], 0)
print(d)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>{&#x27;x&#x27;: 0, &#x27;y&#x27;: 0}</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
