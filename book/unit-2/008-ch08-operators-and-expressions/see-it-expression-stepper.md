# See it: the Expression stepper

*Chapter 8 · See it, section 8.7. Type an expression and watch Python work it out, one operator at a time.*

Type an expression made of numbers, strings, `True`, `False`, `None`, lists and the operators of this chapter, then press **Work it out**. Each line works out **one** operator: the one of the highest level among those whose operands are ready (on a tie, the leftmost; `**` from the right), exactly as in the step lists of section 8.7. The right side of `and` and `or` is worked out only if it is needed.

<div class="ch08-step-box">
<input id="ch08-step-input" type="text" value="5 + 3 * 2 ** 2 // 4 - 1" aria-label="An expression" spellcheck="false" autocomplete="off">
<button id="ch08-step-go" type="button">Work it out</button>
<div>Or try: <button class="ch08-step-ex" type="button" data-expr="5 + 3 * 2 ** 2 // 4 - 1">5 + 3 * 2 ** 2 // 4 - 1</button> <button class="ch08-step-ex" type="button" data-expr="2 ** 3 ** 2">2 ** 3 ** 2</button> <button class="ch08-step-ex" type="button" data-expr="-7 // 2">-7 // 2</button> <button class="ch08-step-ex" type="button" data-expr="63 // 5 * 2 ** 2">63 // 5 * 2 ** 2</button> <button class="ch08-step-ex" type="button" data-expr="(3 + 3) ** (3 - 1) / 4">(3 + 3) ** (3 - 1) / 4</button> <button class="ch08-step-ex" type="button" data-expr="not (5 &gt; 3) or 2 == 2">not (5 &gt; 3) or 2 == 2</button> <button class="ch08-step-ex" type="button" data-expr="7 and not 7 or 0">7 and not 7 or 0</button> <button class="ch08-step-ex" type="button" data-expr="0 or &quot;Guest&quot;">0 or &quot;Guest&quot;</button> <button class="ch08-step-ex" type="button" data-expr="1 &lt; 5 &lt; 10">1 &lt; 5 &lt; 10</button> <button class="ch08-step-ex" type="button" data-expr="&quot;10&quot; &lt; &quot;9&quot;">&quot;10&quot; &lt; &quot;9&quot;</button> <button class="ch08-step-ex" type="button" data-expr="3 + 2.5 * 2">3 + 2.5 * 2</button> <button class="ch08-step-ex" type="button" data-expr="(1 - 5) ** 2">(1 - 5) ** 2</button> <button class="ch08-step-ex" type="button" data-expr="&quot;M&quot; in [&quot;S&quot;, &quot;M&quot;, &quot;L&quot;]">&quot;M&quot; in [&quot;S&quot;, &quot;M&quot;, &quot;L&quot;]</button> <button class="ch08-step-ex" type="button" data-expr="0 and 1 / 0">0 and 1 / 0</button> <button class="ch08-step-ex" type="button" data-expr="&quot;5&quot; + 3">&quot;5&quot; + 3</button></div>
<div id="ch08-step-out" aria-live="polite"></div>
</div>

**Levels** (section 8.7): 1 brackets · 2 `**` · 3 unary `-` `+` · 4 `*` `/` `//` `%` · 5 `+` `-` · 6 comparisons, `is`, `in` · 7 `not` · 8 `and` · 9 `or`.

**What it does not do:** names (type values, not `price`), tuples, dictionaries, `%` on strings, the bitwise operators, and `is` with anything but `None`, `True` and `False` (compare values with `==`). A complex result stops the working.

**How it was checked:** the page's program was run on the book's step lists and on 3,000 random expressions, and every step, value and type matched Python (and, where Python stops with an error, the same error).

---

*Every output on this page was made by running Python 3.12.0.*
