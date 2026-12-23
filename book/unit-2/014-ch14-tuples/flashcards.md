# Chapter 14: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch14.csv](../../flashcards/ch14.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Empty tuple</div><div class="b">a tuple with no items, <code>()</code> or <code>tuple()</code>; its length is 0 (14.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Field</div><div class="b">one value of a record, always at the same position: in an order tuple, position 4 is always the price (14.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Frequency</div><div class="b">how many times a value appears in a tuple (14.9).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Immutable</div><div class="b">cannot be changed after it is made; a tuple and a string are immutable, a list is mutable (14.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Linear search</div><div class="b">looking at the items one by one from the start until the value is found or the tuple ends (14.9).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Nested tuple</div><div class="b">a tuple whose items are tuples; <code>t[1][2]</code> is item 2 of record 1 (14.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">One-item tuple</div><div class="b">a tuple of one item, written with a comma: <code>(5,)</code>; without the comma, <code>(5)</code> is just the number 5 (14.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Packing</div><div class="b">putting several values written with commas into one tuple: <code>t = 1, 2, 3</code> (14.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Record</div><div class="b">a group of related values about one thing, each at a fixed position, such as the five details of one order (14.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Separator</div><div class="b">the string at which <code>partition()</code> or <code>split()</code> cuts (14.8).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Traversal</div><div class="b">visiting every item of a tuple in turn, with a <code>for</code> or <code>while</code> loop (14.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Tuple</div><div class="b">an ordered collection of items in round brackets, separated by commas, that cannot be changed once made: <code>(&quot;S&quot;, &quot;M&quot;, &quot;L&quot;)</code> (14.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Tuple assignment</div><div class="b">an assignment with several names on the left of <code>=</code>, each given one value from the right; <code>a, b = b, a</code> swaps (14.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Unpacking</div><div class="b">giving the items of a tuple, in order, to as many names: <code>a, b, c = t</code> (14.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">type((5))</div><div class="b">&lt;class &#x27;int&#x27;&gt;: brackets alone only group</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A one-item tuple of 5</div><div class="b">(5,): the comma makes it</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">tuple(&quot;SML&quot;)</div><div class="b">(&#x27;S&#x27;, &#x27;M&#x27;, &#x27;L&#x27;)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">tuple(5)</div><div class="b">TypeError: &#x27;int&#x27; object is not iterable</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">(1, 2, 3)[1:100]</div><div class="b">(2, 3): a slice never gives an error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">(1, 2, 3)[3]</div><div class="b">IndexError: tuple index out of range</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">(1, 2)  2</div><div class="b">(1, 2, 1, 2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">(1, 2) + 3</div><div class="b">TypeError: write (1, 2) + (3,)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">t[0] = 5 for a tuple t</div><div class="b">TypeError: &#x27;tuple&#x27; object does not support item assignment</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;Change&quot; an item of t</div><div class="b">make a new tuple: t = (5,) + t[1:], or list() → change → tuple()</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">t = (1, [2]); t[1].append(3)</div><div class="b">works: (1, [2, 3]); the list inside can change</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The methods of a tuple</div><div class="b">only two: count() and index()</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">sorted((3, 1, 2))</div><div class="b">[1, 2, 3]: a list</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">(5, 6).index(7)</div><div class="b">ValueError: tuple.index(x): x not in tuple</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">(5, 6).count(7)</div><div class="b">0</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The swap in one line</div><div class="b">a, b = b, a</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">a, b = (1, 2, 3)</div><div class="b">ValueError: too many values to unpack (expected 2)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">divmod(29, 6)</div><div class="b">(4, 5): the quotient and the remainder</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">len((1, (2, 3)))</div><div class="b">2: the inner tuple is one item</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;a@b.in&quot;.partition(&quot;@&quot;)</div><div class="b">(&#x27;a&#x27;, &#x27;@&#x27;, &#x27;b.in&#x27;)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;ab&quot;.partition(&quot;@&quot;)</div><div class="b">(&#x27;ab&#x27;, &#x27;&#x27;, &#x27;&#x27;): always three strings</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">a = (1, 2); b = a; a += (3,); b is</div><div class="b">(1, 2): += made a new tuple</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: four tuple programs to know</div><div class="b">largest, smallest and mean; linear search; frequency; reading values into a tuple</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: (1, 2) == [1, 2]</div><div class="b">False: == compares the type as well</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: t = (1, 2, 3, [8, 9]); t[3][1] = 10</div><div class="b">works: it changes the list inside, not the tuple</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: x, y = 4, 2; x, y = y, x + 2</div><div class="b">x is 2 and y is 6: the old values are used</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: the mean of a tuple</div><div class="b">sum(t) / len(t); for () ZeroDivisionError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: orders.index(k) for a missing k</div><div class="b">ValueError: tuple.index(x): x not in tuple</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: t(0)</div><div class="b">TypeError: &#x27;tuple&#x27; object is not callable; write t[0]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a, b, c = 1, 2, 3, then c, b, a = a, b, c</div><div class="b">a is 3 and c is 1</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: (10, 20, 30)[5:9] and (10, 20, 30)[5]</div><div class="b">() and IndexError: a slice never gives an error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: &quot;Delhi is a big city&quot;.partition(&quot;is&quot;)</div><div class="b">(&#x27;Delhi &#x27;, &#x27;is&#x27;, &#x27; a big city&#x27;): the spaces stay</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: an inner tuple</div><div class="b">one item: len(marks) is 2, not 6</div></div>
</div>
