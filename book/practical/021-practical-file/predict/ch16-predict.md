# Predict, then run: Chapter 16, Python Modules

*Chapter 21 · The practical workbook · 12 short programs that the book does not print. For each: read it, write what you think it prints in **My prediction**, then type it into IDLE (or Colab), run it, and copy what it really printed into **What Python gave**. Only then press **Show Python's answer**: the page says whether your prediction was right. For a program that stops with an error, the name of the error (such as `TypeError`) is enough. What you write is kept in this browser only.*

**Why predict first?** A prediction that turns out wrong shows the exact rule you had not yet understood; reading the answer first hides it. The lab test and the viva both ask you to say what a line does before you run it.

<div class="pr-list" markdown="0">
<div class="pr-item" data-pr="ch16-01">
<p class="pr-num"><b>1.</b></p>
<pre class="pr-code"><code>import math
print(math.ceil(4.1), math.floor(-4.1))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>5 -5</pre>
</div>
<div class="pr-item" data-pr="ch16-02">
<p class="pr-num"><b>2.</b></p>
<pre class="pr-code"><code>import math
print(math.sqrt(49))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>7.0</pre>
</div>
<div class="pr-item" data-pr="ch16-03">
<p class="pr-num"><b>3.</b></p>
<pre class="pr-code"><code>import math
print(math.pow(5, 2))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>25.0</pre>
</div>
<div class="pr-item" data-pr="ch16-04">
<p class="pr-num"><b>4.</b></p>
<pre class="pr-code"><code>import math
print(math.fabs(-3))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3.0</pre>
</div>
<div class="pr-item" data-pr="ch16-05">
<p class="pr-num"><b>5.</b></p>
<pre class="pr-code"><code>from math import pi
print(round(pi, 3))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>3.142</pre>
</div>
<div class="pr-item" data-pr="ch16-06">
<p class="pr-num"><b>6.</b></p>
<pre class="pr-code"><code>import statistics as st
print(st.mean([2, 4, 9]))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>5</pre>
</div>
<div class="pr-item" data-pr="ch16-07">
<p class="pr-num"><b>7.</b></p>
<pre class="pr-code"><code>import statistics
print(statistics.median([3, 1, 4, 2]))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>2.5</pre>
</div>
<div class="pr-item" data-pr="ch16-08">
<p class="pr-num"><b>8.</b></p>
<pre class="pr-code"><code>import statistics
print(statistics.mode([2, 3, 3, 5, 5, 5]))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>5</pre>
</div>
<div class="pr-item" data-pr="ch16-09">
<p class="pr-num"><b>9.</b></p>
<pre class="pr-code"><code>import random
x = random.randint(1, 1)
print(x)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>1</pre>
</div>
<div class="pr-item" data-pr="ch16-10">
<p class="pr-num"><b>10.</b></p>
<pre class="pr-code"><code>import random
print(random.random() &lt; 1)</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>True</pre>
</div>
<div class="pr-item" data-pr="ch16-11">
<p class="pr-num"><b>11.</b></p>
<pre class="pr-code"><code>import math
print(sqrt(16))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>NameError: name &#x27;sqrt&#x27; is not defined</pre>
</div>
<div class="pr-item" data-pr="ch16-12">
<p class="pr-num"><b>12.</b></p>
<pre class="pr-code"><code>import random
print(random.randrange(5, 6))</code></pre>
<div class="pr-boxes"><label>My prediction<textarea class="pr-pred" rows="2" spellcheck="false"></textarea></label>
<label>What Python gave<textarea class="pr-got" rows="2" spellcheck="false"></textarea></label></div>
<p><button class="md-button pr-show" type="button">Show Python's answer</button> <span class="pr-say" aria-live="polite"></span></p>
<pre class="pr-ans" hidden>5</pre>
</div>
</div>

*The answers were made by running each program in Python 3.12. A school computer with an older Python may word an error message a little differently; the name of the error is the same.*
