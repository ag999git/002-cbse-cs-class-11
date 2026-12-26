# Predict, then run: Chapter 7, Data Types, Input and Output

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch07-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>print(int(&quot;42&quot;) + 8)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>50</pre>
</div>
<div class="pr-item" data-pr="ch07-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>print(&quot;42&quot; + &quot;8&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>428</pre>
</div>
<div class="pr-item" data-pr="ch07-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>print(float(7))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>7.0</pre>
</div>
<div class="pr-item" data-pr="ch07-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>print(int(7.9), int(-7.9))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>7 -7</pre>
</div>
<div class="pr-item" data-pr="ch07-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>print(str(3.50))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3.5</pre>
</div>
<div class="pr-item" data-pr="ch07-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>print(type(None))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>&lt;class &#x27;NoneType&#x27;&gt;</pre>
</div>
<div class="pr-item" data-pr="ch07-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>print(bool(&quot;&quot;), bool(&quot; &quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>False True</pre>
</div>
<div class="pr-item" data-pr="ch07-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>print(type([1, 2]), type((1, 2)))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>&lt;class &#x27;list&#x27;&gt; &lt;class &#x27;tuple&#x27;&gt;</pre>
</div>
<div class="pr-item" data-pr="ch07-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>print(int(&quot;  45  &quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>45</pre>
</div>
<div class="pr-item" data-pr="ch07-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>print(complex(2, -3))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>(2-3j)</pre>
</div>
<div class="pr-item" data-pr="ch07-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>print(float(&quot;2e3&quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2000.0</pre>
</div>
<div class="pr-item" data-pr="ch07-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>x = input(&quot;? &quot;)    # the user types 12
print(x * 2)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>? 12
1212</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
