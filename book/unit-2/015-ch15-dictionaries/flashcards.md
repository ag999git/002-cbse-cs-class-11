# Chapter 15: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch15.csv](../../flashcards/ch15.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Default</div><div class="b">the value <code>get()</code> or <code>pop()</code> gives back when the key is not there: <code>prices.get(&quot;Hat&quot;, 0)</code> gives 0 (15.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Dictionary</div><div class="b">a collection of key-value pairs in curly brackets, in which each key leads straight to its value: <code>{&quot;Cap&quot;: 299}</code> (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Empty dictionary</div><div class="b">a dictionary with no items, <code>{}</code> or <code>dict()</code> (15.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Frequency</div><div class="b">how many times a value appears (15.9).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Hashable</div><div class="b">a value from which a dictionary can work out where to keep a pair; only such values can be keys: strings, numbers, tuples of them (15.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Item</div><div class="b">one key-value pair of a dictionary, such as <code>&quot;Cap&quot;: 299</code> (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Key</div><div class="b">the name by which a value is found in a dictionary; unique and immutable (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Lookup</div><div class="b">going from a key straight to its value, without searching (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Lookup table</div><div class="b">a dictionary holding one kind of fact about many things, such as the price of each item (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Mapping</div><div class="b">a collection that maps each key to one value, one way only (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Mode</div><div class="b">the value that appears most often (15.9).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Record</div><div class="b">a group of related values about one thing, kept as one value, such as (name, marks) (15.8).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Shallow copy</div><div class="b">a new dictionary with the same keys and values; a list kept as a value is shared, not copied (15.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Traverse</div><div class="b">go through every item of a collection, one at a time, with a loop (15.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Unhashable</div><div class="b">cannot be a key; a list is unhashable, so <code>{[1, 2]: &quot;x&quot;}</code> gives <code>TypeError: unhashable type: &#x27;list&#x27;</code> (15.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Value</div><div class="b">what is kept under a key; any type (15.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">View</div><div class="b">what <code>keys()</code>, <code>values()</code> and <code>items()</code> give: a live look at the dictionary, not a separate list (15.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">{1: &quot;a&quot;, 1.0: &quot;b&quot;}</div><div class="b">{1: &#x27;b&#x27;}: 1 and 1.0 are one key</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">{&quot;k&quot;: 1, &quot;k&quot;: 2}</div><div class="b">{&#x27;k&#x27;: 2}: the last value wins</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A list as a key</div><div class="b">TypeError: unhashable type: &#x27;list&#x27;</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A tuple as a key</div><div class="b">allowed: {(3, 4): &quot;Asha&quot;}</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">p[&quot;Hat&quot;] when &quot;Hat&quot; is not a key</div><div class="b">KeyError: &#x27;Hat&#x27;</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">p.get(&quot;Hat&quot;)</div><div class="b">None: no error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">p.get(&quot;Hat&quot;, 0)</div><div class="b">0: the default</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">499 in {&quot;Cap&quot;: 499}</div><div class="b">False: in looks at the keys</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">499 in p.values()</div><div class="b">True</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">p[0] for a dictionary of names</div><div class="b">KeyError: 0: no positions</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">dict(a=1, b=2)</div><div class="b">{&#x27;a&#x27;: 1, &#x27;b&#x27;: 2}</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">dict([(&quot;x&quot;, 5), (&quot;y&quot;, 6)])</div><div class="b">{&#x27;x&#x27;: 5, &#x27;y&#x27;: 6}</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">{&quot;a&quot;: 1, &quot;b&quot;: 2} == {&quot;b&quot;: 2, &quot;a&quot;: 1}</div><div class="b">True: the order is ignored</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">bool({})</div><div class="b">False: empty is false</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">d[k] = v</div><div class="b">adds a new key, or replaces the value of a key that is there</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">pop(k) and del d[k]</div><div class="b">both remove; pop() gives back the value</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">d.pop() with no key</div><div class="b">TypeError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">d.popitem()</div><div class="b">removes and gives back the last pair added</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">d.setdefault(k, 0)</div><div class="b">adds k with 0 only if k is missing; gives back the value</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">d.update(e)</div><div class="b">adds or replaces every pair of e; gives back None</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">for k in d:</div><div class="b">gives the keys, in the order they were added</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">for k, v in d.items():</div><div class="b">gives each pair</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Adding a key inside for k in d:</div><div class="b">RuntimeError: dictionary changed size during iteration</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">max(d), sorted(d), len(d)</div><div class="b">work on the keys; len counts the pairs</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">b = a for a dictionary</div><div class="b">a second name for the same dictionary</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">a.copy() or dict(a)</div><div class="b">a new dictionary; a list inside is still shared</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The counting line</div><div class="b">counts[x] = counts.get(x, 0) + 1</div></div>
</div>
