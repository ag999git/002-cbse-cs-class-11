# Predict, then run: Chapter 6, Getting Started with Python

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch06-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>a, b = 4, 9
b, a = a, b
print(a, b)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>9 4</pre>
</div>
<div class="pr-item" data-pr="ch06-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>x = y = 7
x = x + 1
print(x, y)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>8 7</pre>
</div>
<div class="pr-item" data-pr="ch06-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>print(&quot;Class&quot;, 11, &quot;CS&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>Class 11 CS</pre>
</div>
<div class="pr-item" data-pr="ch06-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>n = 5
n = &quot;five&quot;
print(n)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>five</pre>
</div>
<div class="pr-item" data-pr="ch06-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>print(10 + 2)    # 10 + 2
print(&quot;10 + 2&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>12
10 + 2</pre>
</div>
<div class="pr-item" data-pr="ch06-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>price = 250
Price = 300
print(price)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>250</pre>
</div>
<div class="pr-item" data-pr="ch06-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>a = 3
b = a
a = 8
print(b)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3</pre>
</div>
<div class="pr-item" data-pr="ch06-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>_count = 2
print(_count * 3)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>6</pre>
</div>
<div class="pr-item" data-pr="ch06-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>2nd = 5
print(2nd)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>SyntaxError: invalid decimal literal</pre>
</div>
<div class="pr-item" data-pr="ch06-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>print(&quot;He said &#x27;yes&#x27;&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>He said &#x27;yes&#x27;</pre>
</div>
<div class="pr-item" data-pr="ch06-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>for = 3
print(for)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>SyntaxError: invalid syntax</pre>
</div>
<div class="pr-item" data-pr="ch06-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>k = 6.0
print(type(k))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>&lt;class &#x27;float&#x27;&gt;</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
