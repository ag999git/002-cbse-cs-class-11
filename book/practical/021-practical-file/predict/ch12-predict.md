# Predict, then run: Chapter 12, Strings

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch12-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>s = &quot;CLASSROOM&quot;
print(s[2:6])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>ASSR</pre>
</div>
<div class="pr-item" data-pr="ch12-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>s = &quot;CLASSROOM&quot;
print(s[-4:])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>ROOM</pre>
</div>
<div class="pr-item" data-pr="ch12-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>s = &quot;CLASSROOM&quot;
print(s[::3])</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>CSO</pre>
</div>
<div class="pr-item" data-pr="ch12-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>print(&quot;banana&quot;.count(&quot;an&quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2</pre>
</div>
<div class="pr-item" data-pr="ch12-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>print(&quot;banana&quot;.find(&quot;z&quot;), &quot;banana&quot;.find(&quot;n&quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>-1 2</pre>
</div>
<div class="pr-item" data-pr="ch12-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>print(&quot;hello world&quot;.title())</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>Hello World</pre>
</div>
<div class="pr-item" data-pr="ch12-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>print(&quot;a,b,,c&quot;.split(&quot;,&quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>[&#x27;a&#x27;, &#x27;b&#x27;, &#x27;&#x27;, &#x27;c&#x27;]</pre>
</div>
<div class="pr-item" data-pr="ch12-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>print(&quot;-&quot;.join(&quot;abc&quot;))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>a-b-c</pre>
</div>
<div class="pr-item" data-pr="ch12-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>print(&quot;  hi  &quot;.strip() + &quot;!&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>hi!</pre>
</div>
<div class="pr-item" data-pr="ch12-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>print(&quot;Python&quot;[10:] == &quot;&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>True</pre>
</div>
<div class="pr-item" data-pr="ch12-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>s = &quot;abc&quot;
s[0] = &quot;A&quot;</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>TypeError: &#x27;str&#x27; object does not support item assignment</pre>
</div>
<div class="pr-item" data-pr="ch12-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>print(&quot;Ab1&quot;.isalnum(), &quot;Ab 1&quot;.isalnum())</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>True False</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
