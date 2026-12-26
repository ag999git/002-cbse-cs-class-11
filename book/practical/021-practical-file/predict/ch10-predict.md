# Predict, then run: Chapter 10, Loops

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch10-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>for i in range(2, 10, 3):
    print(i)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="3" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="3" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2
5
8</pre>
</div>
<div class="pr-item" data-pr="ch10-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>for i in range(5, 0, -2):
    print(i, end=&quot; &quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>5 3 1 </pre>
</div>
<div class="pr-item" data-pr="ch10-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>t = 0
for i in range(1, 5):
    t += i
print(t)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>10</pre>
</div>
<div class="pr-item" data-pr="ch10-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>i = 1
while i &lt; 20:
    i = i * 3
print(i)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>27</pre>
</div>
<div class="pr-item" data-pr="ch10-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>for c in &quot;abc&quot;:
    print(c * 2)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="3" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="3" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>aa
bb
cc</pre>
</div>
<div class="pr-item" data-pr="ch10-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>for i in range(3):
    if i == 1:
        continue
    print(i)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>0
2</pre>
</div>
<div class="pr-item" data-pr="ch10-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>for i in range(10):
    if i == 3:
        break
print(i)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3</pre>
</div>
<div class="pr-item" data-pr="ch10-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>for i in range(4, 1, -1):
    pass
print(i)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2</pre>
</div>
<div class="pr-item" data-pr="ch10-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>n = 0
while n &lt; 3:
    n += 1
else:
    print(&quot;end&quot;, n)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>end 3</pre>
</div>
<div class="pr-item" data-pr="ch10-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>count = 0
for i in range(3):
    for j in range(4):
        count += 1
print(count)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>12</pre>
</div>
<div class="pr-item" data-pr="ch10-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>for i in range(0):
    print(&quot;x&quot;)
print(&quot;y&quot;)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>y</pre>
</div>
<div class="pr-item" data-pr="ch10-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>s = 0
for i in range(11, 0, -4):
    s += i
print(s)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>21</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
