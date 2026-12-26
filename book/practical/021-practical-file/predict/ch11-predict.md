# Predict, then run: Chapter 11, Errors and Debugging

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Not every program here stops with an error.** Some run and print a result, which may still be wrong for what the program meant (a logical error): then the prediction is what they print.

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch11-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>n = 0
print(100 % n)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>ZeroDivisionError: integer modulo by zero</pre>
</div>
<div class="pr-item" data-pr="ch11-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>print(&quot;5&quot; + 5)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>TypeError: can only concatenate str (not &quot;int&quot;) to str</pre>
</div>
<div class="pr-item" data-pr="ch11-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>marks = 80
print(Marks)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>NameError: name &#x27;Marks&#x27; is not defined. Did you mean: &#x27;marks&#x27;?</pre>
</div>
<div class="pr-item" data-pr="ch11-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>x = int(&quot;seven&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>ValueError: invalid literal for int() with base 10: &#x27;seven&#x27;</pre>
</div>
<div class="pr-item" data-pr="ch11-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>bill = [499, 299
print(bill)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>SyntaxError: &#x27;[&#x27; was never closed</pre>
</div>
<div class="pr-item" data-pr="ch11-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>if True:
print(&quot;x&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>IndentationError: expected an indented block after &#x27;if&#x27; statement on line 1</pre>
</div>
<div class="pr-item" data-pr="ch11-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>n = 10
print(n // 3 * 3 + n % 3)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>10</pre>
</div>
<div class="pr-item" data-pr="ch11-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>L = [1, 2]
print(L[2])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>IndexError: list index out of range</pre>
</div>
<div class="pr-item" data-pr="ch11-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>d = {&quot;a&quot;: 1}
print(d[&quot;b&quot;])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>KeyError: &#x27;b&#x27;</pre>
</div>
<div class="pr-item" data-pr="ch11-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>size = &quot;M&quot;
print(size - 1)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>TypeError: unsupported operand type(s) for -: &#x27;str&#x27; and &#x27;int&#x27;</pre>
</div>
<div class="pr-item" data-pr="ch11-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>from math import squareroot</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>ImportError: cannot import name &#x27;squareroot&#x27; from &#x27;math&#x27; (unknown location)</pre>
</div>
<div class="pr-item" data-pr="ch11-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>a, b = 4, 6
print(&quot;average:&quot;, a + b / 2)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>average: 7.0</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
