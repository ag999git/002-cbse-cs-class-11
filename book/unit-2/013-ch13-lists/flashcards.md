# Chapter 13: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch13.csv](../../flashcards/ch13.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Alias</div><div class="b">a second name tied to the same list, made by <code>b = a</code>; a change through one name is seen through the other (13.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Argument</div><div class="b">the value given to a function or method inside its brackets (13.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Concatenation</div><div class="b">joining two lists into a new list with <code>+</code> (13.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Copy</div><div class="b">a new list with the same items, made by <code>a[:]</code>, <code>list(a)</code> or <code>a.copy()</code> (13.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Empty list</div><div class="b">a list with no items, <code>[]</code>; its length is 0 (13.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Frequency</div><div class="b">how many times a value appears in a list (13.10).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">In place</div><div class="b">changing the list itself, not making a new one: <code>append()</code>, <code>sort()</code>, <code>+=</code> (13.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Index</div><div class="b">the position of an item: 0 to length − 1 forward, −1 to −length backward (13.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Item</div><div class="b">one value kept in a list; an item may be of any type, even another list (13.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Linear search</div><div class="b">looking at the items one by one from the start until the value is found or the list ends (13.10).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">List</div><div class="b">an ordered collection of items, written between square brackets and separated by commas: <code>[&quot;T-shirt&quot;, &quot;Jeans&quot;]</code> (13.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Membership</div><div class="b">whether a value is an item of a list, tested with <code>in</code> and <code>not in</code> (13.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Method</div><div class="b">a function that belongs to a type and is called with a dot after the value: <code>cart.append(&quot;Cap&quot;)</code> (13.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Mutable</div><div class="b">can be changed after it is made; a list is mutable, a string is not (13.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Nested list</div><div class="b">a list whose items are lists; <code>marks[1][2]</code> is item 2 of row 1 (13.8).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Repetition</div><div class="b">repeating the items of a list with <code>*</code> and a whole number (13.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Separator</div><div class="b">the string at which <code>split()</code> cuts and which <code>join()</code> puts between items (13.9).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Slice</div><div class="b">a part of a list cut out with <code>L[start:stop:step]</code>; it is a new list and the stop is left out (13.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Traversal</div><div class="b">visiting every item of a list in turn, with a <code>for</code> or <code>while</code> loop (13.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">len([&quot;Cap&quot;, [1, 2], &quot;&quot;])</div><div class="b">3: the inner list is one item</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">bool([])</div><div class="b">False: the empty list</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Last item of L</div><div class="b">L[len(L) - 1], or L[-1]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">[1, 2, 3][3]</div><div class="b">IndexError: list index out of range</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">L[5] = 0 for a list of 3</div><div class="b">IndexError: only an existing position takes a value; use append()</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">[1, 2, 3][1:100]</div><div class="b">[2, 3]: a slice never gives an error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">[0]  3</div><div class="b">[0, 0, 0]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">[1, 2] + 3</div><div class="b">TypeError: write [1, 2] + [3]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;Ca&quot; in [&quot;Cap&quot;]</div><div class="b">False: in compares whole items</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">b = a, then b.append(3)</div><div class="b">a changes too: one list, two names</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Three ways to copy a</div><div class="b">a[:], list(a), a.copy()</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">append() and sort() give back</div><div class="b">None</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">L.append([4, 5])</div><div class="b">adds one item, the list [4, 5]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">L.extend([4, 5])</div><div class="b">adds two items, 4 and 5</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">remove(x) takes …</div><div class="b">a value; pop(i) takes a position</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">pop() with no argument</div><div class="b">removes and gives back the last item</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">[1, 2].remove(7)</div><div class="b">ValueError: x not in list</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">sorted(L) and L.sort()</div><div class="b">sorted() gives a new list; sort() changes L</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;S-M-L&quot;.split(&quot;-&quot;)</div><div class="b">[&#x27;S&#x27;, &#x27;M&#x27;, &#x27;L&#x27;]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;-&quot;.join([1, 2])</div><div class="b">TypeError: join() needs strings</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">T = [[&quot;Riya&quot;, 78], [&quot;Aman&quot;, 85]]; T[1][0]</div><div class="b">&#x27;Aman&#x27;</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: L[len(L)]</div><div class="b">always IndexError: the last position is len(L) - 1; L[-len(L)] is the first item</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a list of five zeros</div><div class="b">[0]  5; [0, 1]  2 has four items</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a while loop over L</div><div class="b">needs i = i + 1 inside, or it never ends; for moves by itself</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: L.len()</div><div class="b">AttributeError: len() is a function: write len(L)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: find() on a list</div><div class="b">no such method: use index(), and test with in first</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: x = del L[0]</div><div class="b">SyntaxError: del is a statement; to keep the item, x = L.pop(0)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: len(marks) and len(marks[0])</div><div class="b">the rows, and the items of row 0; marks[1][2] is row 1, item 2</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a search with break</div><div class="b">stops at the first match, as index() does; without break it sees every item</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: max([&quot;S&quot;, &quot;M&quot;, &quot;L&quot;]), sum([&quot;S&quot;, &quot;M&quot;])</div><div class="b">&#x27;S&#x27; (by codes); sum() of strings is TypeError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: the even positions of L</div><div class="b">range(0, len(L), 2), or the slice L[::2]; odd: range(1, len(L), 2), L[1::2]</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: positions from last to first</div><div class="b">range(len(L) - 1, -1, -1): the stop -1 is never reached</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: &quot;a  b&quot;.split() and .split(&quot; &quot;)</div><div class="b">[&#x27;a&#x27;, &#x27;b&#x27;] and [&#x27;a&#x27;, &#x27;&#x27;, &#x27;b&#x27;]: to read words, split()</div></div>
</div>
