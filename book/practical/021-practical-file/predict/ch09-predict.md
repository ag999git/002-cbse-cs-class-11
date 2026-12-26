# Predict, then run: Chapter 9, Conditional Statements

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch09-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>n = 0
if n:
    print(&quot;A&quot;)
else:
    print(&quot;B&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>B</pre>
</div>
<div class="pr-item" data-pr="ch09-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>x = 15
if x &gt; 10:
    print(&quot;big&quot;)
if x &gt; 5:
    print(&quot;medium&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>big
medium</pre>
</div>
<div class="pr-item" data-pr="ch09-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>x = 15
if x &gt; 10:
    print(&quot;big&quot;)
elif x &gt; 5:
    print(&quot;medium&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>big</pre>
</div>
<div class="pr-item" data-pr="ch09-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>s = &quot;yes&quot;
if s == &quot;Yes&quot;:
    print(1)
else:
    print(2)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2</pre>
</div>
<div class="pr-item" data-pr="ch09-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>a, b = 4, 4
if a &gt; b:
    print(&quot;a&quot;)
elif a &lt; b:
    print(&quot;b&quot;)
else:
    print(&quot;same&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>same</pre>
</div>
<div class="pr-item" data-pr="ch09-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>x = -3
if x &lt; 0:
    x = -x
print(x)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3</pre>
</div>
<div class="pr-item" data-pr="ch09-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>n = 24
if n % 4 == 0 and n % 6 == 0:
    print(&quot;by 12&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>by 12</pre>
</div>
<div class="pr-item" data-pr="ch09-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>x = 5
if x &gt; 2:
print(x)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>IndentationError: expected an indented block after &#x27;if&#x27; statement on line 2</pre>
</div>
<div class="pr-item" data-pr="ch09-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>age = 17
if age &gt;= 18:
    print(&quot;vote&quot;)
print(&quot;done&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>done</pre>
</div>
<div class="pr-item" data-pr="ch09-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>y = 2000
if y % 100 == 0:
    if y % 400 == 0:
        print(&quot;leap&quot;)
    else:
        print(&quot;not&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>leap</pre>
</div>
<div class="pr-item" data-pr="ch09-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>m = 59.5
if m &gt;= 60:
    print(&quot;pass&quot;)
elif m &gt;= 33:
    print(&quot;compartment&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>compartment</pre>
</div>
<div class="pr-item" data-pr="ch09-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>code = &quot;XL&quot;
if code == &quot;S&quot; or &quot;M&quot;:
    print(&quot;small&quot;)
else:
    print(&quot;large&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>small</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
