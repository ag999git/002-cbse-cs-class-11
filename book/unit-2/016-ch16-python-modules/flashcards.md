# Chapter 16: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch16.csv](../../flashcards/ch16.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Absolute value</div><div class="b">a number without its sign: <code>math.fabs(-4)</code> gives 4.0 (16.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Alias</div><div class="b">a second, usually shorter name given to a module with <code>as</code>: <code>import statistics as st</code> (16.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Built-in function</div><div class="b">a function that is always there, with no <code>import</code>: <code>len()</code>, <code>round()</code>, <code>abs()</code> (16.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Ceiling</div><div class="b">the smallest whole number not less than a number: <code>math.ceil(4.2)</code> gives 5 (16.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Composition</div><div class="b">a function call used as the argument of another; the inner call is worked out first: <code>math.sqrt(math.ceil(63.01))</code> gives 8.0 (16.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Dot notation</div><div class="b"><code>module.name</code>, such as <code>math.sqrt</code>: a name inside a module (16.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Floor</div><div class="b">the largest whole number not more than a number: <code>math.floor(4.7)</code> gives 4 (16.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Import statement</div><div class="b">asks Python for a module, so that a program can use what is in it (16.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Library</div><div class="b">a collection of modules for one kind of work (16.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Mean</div><div class="b">the sum of the values divided by how many there are (16.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Median</div><div class="b">the middle value of the sorted values; for an even count, the mean of the two middle values (16.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Mode</div><div class="b">the value that appears most often; in a tie, the first one met (16.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Module</div><div class="b">a file of Python code (<code>.py</code>) whose functions and values another program can use after <code>import</code> (16.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Namespace</div><div class="b">the names a program knows (16.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Package</div><div class="b">a folder of modules that belong together (16.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Pseudo-random</div><div class="b">made by a formula so that it looks random (16.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Radian</div><div class="b">the unit of angle of <code>sin()</code>, <code>cos()</code> and <code>tan()</code>; 180 degrees are π radians (16.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Random number</div><div class="b">a number chosen by chance, which cannot be predicted (16.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Seed</div><div class="b">the number a pseudo-random formula starts from; the same seed gives the same numbers (16.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Shallow copy</div><div class="b">a new list (or dictionary) with the same items; an item that is itself a list is shared, not copied: <code>copy.copy(L)</code> (16.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Standard library</div><div class="b">the modules that come with Python, such as <code>math</code>, <code>random</code> and <code>statistics</code> (16.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">import math, then</div><div class="b">math.sqrt(16): the module name, a dot, the function</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">from math import sqrt, then</div><div class="b">sqrt(16); the name math is not known</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">import statistics as st, then</div><div class="b">st.mean(L); the name statistics is not known</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">import Math</div><div class="b">ModuleNotFoundError: No module named &#x27;Math&#x27;</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">math.sqrt(16), math.pow(2, 3)</div><div class="b">4.0 and 8.0: floats</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">math.ceil(4.2), math.floor(4.7)</div><div class="b">5 and 4: ints</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">math.ceil(-4.2), math.floor(-4.7)</div><div class="b">-4 and -5</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">math.fabs(-3)</div><div class="b">3.0</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">math.sqrt(-1)</div><div class="b">ValueError: math domain error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">math.pi()</div><div class="b">TypeError: &#x27;float&#x27; object is not callable</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Angles of sin(), cos(), tan()</div><div class="b">radians: math.radians(90) turns degrees into radians</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">random.random()</div><div class="b">a float from 0.0 up to, not including, 1.0</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">random.randint(1, 6)</div><div class="b">1, 2, 3, 4, 5 or 6: both ends</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">random.randrange(1, 6)</div><div class="b">1 to 5: the stop is never given</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">random.randrange(0, 20, 5)</div><div class="b">0, 5, 10 or 15</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">random.randint(6, 1)</div><div class="b">ValueError: empty range</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">random.seed(16)</div><div class="b">the same numbers in every run</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">What possible outputs?</div><div class="b">smallest and largest value of each random call; every part must fit</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">statistics.mean([2, 4, 9])</div><div class="b">5</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">statistics.median([4, 1, 6, 3])</div><div class="b">3.5: the mean of the two middle values</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">statistics.mode([3, 5, 5, 3, 8])</div><div class="b">3: a tie gives the first met</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">statistics.mean([])</div><div class="b">StatisticsError: mean requires at least one data point</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Your own module</div><div class="b">a .py file in the same folder; import it without .py</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A file named random.py</div><div class="b">is imported instead of the real module: never name a file after a module</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: import store_info.py</div><div class="b">ModuleNotFoundError: write import store_info, without .py</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: math.ceil(5.0) and math.floor(5)</div><div class="b">the int 5 both: nothing to go up or down to</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: math.sin(math.pi)</div><div class="b">1.2246467991473532e-16, not 0.0: pi is only close to π</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: ceil(4.2), sqrt(16), fabs(-4)</div><div class="b">5 (int); 4.0 and 4.0 (floats)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: print(x, end=&quot;#&quot;) in a loop</div><div class="b">S#M#L#: the items side by side</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: math.randint(1, 6)</div><div class="b">AttributeError: randint() is in random, not math</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: statistics.mean(4, 8)</div><div class="b">TypeError: give one list, mean([4, 8])</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: random.randint(5, 3)</div><div class="b">ValueError: empty range: the smaller end first</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: math.sqrt(-1)</div><div class="b">ValueError: math domain error: test the number first</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: statistics.mode([1, 1, 2, 2])</div><div class="b">1: in a tie the value met first wins (Python 3.8+)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: math.sqrt(4) after from math import sqrt</div><div class="b">NameError: write sqrt(4)</div></div>
</div>
