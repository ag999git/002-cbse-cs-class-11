# Predict, then run: Chapter 14, Tuples

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch14-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>t = (5)
print(type(t))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>&lt;class &#x27;int&#x27;&gt;</pre>
</div>
<div class="pr-item" data-pr="ch14-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>t = (5,)
print(t * 3)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>(5, 5, 5)</pre>
</div>
<div class="pr-item" data-pr="ch14-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>t = (1, 2, 3)
a, b, c = t
print(b)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2</pre>
</div>
<div class="pr-item" data-pr="ch14-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>t = (4, 2, 4, 1)
print(t.count(4), t.index(1))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2 3</pre>
</div>
<div class="pr-item" data-pr="ch14-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>t = (1, [2, 3])
t[1].append(4)
print(t)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>(1, [2, 3, 4])</pre>
</div>
<div class="pr-item" data-pr="ch14-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>print((1, 2) + (3, 4) * 2)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>(1, 2, 3, 4, 3, 4)</pre>
</div>
<div class="pr-item" data-pr="ch14-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>t = tuple(&quot;hey&quot;)
print(t)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>(&#x27;h&#x27;, &#x27;e&#x27;, &#x27;y&#x27;)</pre>
</div>
<div class="pr-item" data-pr="ch14-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>t = (9, 3, 7)
print(sorted(t))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[3, 7, 9]</pre>
</div>
<div class="pr-item" data-pr="ch14-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>print(max((&quot;pen&quot;, &quot;ink&quot;, &quot;nib&quot;)))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>pen</pre>
</div>
<div class="pr-item" data-pr="ch14-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>t = (&quot;a&quot;, &quot;b&quot;)
del t[0]</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>TypeError: &#x27;tuple&#x27; object doesn&#x27;t support item deletion</pre>
</div>
<div class="pr-item" data-pr="ch14-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>t = (10, 20, 30, 40)
print(t[1:3])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>(20, 30)</pre>
</div>
<div class="pr-item" data-pr="ch14-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>print(len(()), len((0,)))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>0 1</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
