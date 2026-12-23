# Chapter 8: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch08.csv](../../flashcards/ch08.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Associativity</div><div class="b">which of two operators of the same level is worked out first: the left one, except for <code>**</code> (8.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Augmented assignment</div><div class="b">an operator such as <code>+=</code> that works out a new value from a name&#x27;s current value and ties the name to it: <code>x += 5</code> means <code>x = x + 5</code> (8.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Binary operator</div><div class="b">an operator with two operands, one on each side, such as <code>+</code> in <code>3 + 4</code> (8.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Condition</div><div class="b">an expression whose value is <code>True</code> or <code>False</code>, such as <code>total &gt; 999</code> (8.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Evaluation</div><div class="b">working out the value of an expression (8.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exponent</div><div class="b">(<code>**</code>) power, also called exponentiation: <code>2 ** 3</code> is 2 × 2 × 2 (8.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Expression</div><div class="b">values, names and operators that Python works out to one value; a value alone (<code>100</code>) or a name alone (<code>price</code>) is an expression too, but an operator alone is not (8.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Floor division</div><div class="b">(<code>//</code>, also called integer division) division that gives the whole number at or below the exact answer (8.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Identity operator</div><div class="b"><code>is</code> or <code>is not</code>: asks whether two names are tied to the same object (8.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Implicit conversion</div><div class="b">(coercion) a conversion Python makes by itself, such as <code>int</code> to <code>float</code> in <code>3 + 2.5</code> (8.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Logical operator</div><div class="b"><code>and</code>, <code>or</code> or <code>not</code>: it combines or reverses conditions (8.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Membership operator</div><div class="b"><code>in</code> or <code>not in</code>: asks whether a value is one of the items of a collection (8.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Modulus</div><div class="b">(<code>%</code>, also called modulo) the remainder left after floor division (for positive numbers, the ordinary remainder) (8.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Operand</div><div class="b">a value an operator works on. In <code>price * 2</code>, the operands are <code>price</code> and <code>2</code> (8.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Operator</div><div class="b">a symbol or word that tells Python to do something with values, such as <code>+</code>, <code>&gt;</code> or <code>and</code> (8.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Precedence</div><div class="b">the order of strength of operators: in an expression, the operator of a higher level is worked out first (8.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Quotient</div><div class="b">the result of a division (8.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Relational operator</div><div class="b">(comparison operator) an operator that compares two values and answers <code>True</code> or <code>False</code> (8.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Short-circuit evaluation</div><div class="b">working out the right side of <code>and</code> or <code>or</code> only when the left side has not already decided the answer (8.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Unary operator</div><div class="b">an operator with one operand, such as the minus in <code>-5</code> or <code>not</code> (8.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">7 / 2, 7 // 2, 7 % 2</div><div class="b">3.5, 3, 1</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">-7 // 2 and -7 % 2</div><div class="b">-4 and 1: // always goes down</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The rule for // and %</div><div class="b">a == (a // b)  b + a % b</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">2 ^ 3</div><div class="b">1: ^ is XOR (bitwise), not power</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">2  3  2</div><div class="b">512:  groups from the right</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">-2  2</div><div class="b">-4:  is stronger than the unary minus</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">= and ==</div><div class="b">= assigns; == compares</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;10&quot; &lt; &quot;9&quot;</div><div class="b">True: strings are compared character by character</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">0 or 5</div><div class="b">5: or gives back the operand that decided</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Which operator always gives a bool?</div><div class="b">not (and every comparison)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Short-circuit</div><div class="b">the right side of and/or is worked out only if needed</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">x++ in Python</div><div class="b">a SyntaxError: write x += 1</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">is or ==?</div><div class="b">== for values; is for None (x is None)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The precedence levels</div><div class="b">( ), , unary,  / // %, + -, comparisons, not, and, or</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Type promotion</div><div class="b">bool → int → float → complex: 3 + 2.5 is 5.5</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">int(&quot;ff&quot;, 16) and int(&quot;101&quot;, 2)</div><div class="b">255 and 5: int() reads a number in another base</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">s = &quot;ab&quot;; s = 3</div><div class="b">s is &quot;ababab&quot;: = with a string repeats it</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">An operator alone, such as +</div><div class="b">not an expression: a SyntaxError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">++x in Python</div><div class="b">runs and changes nothing: two unary pluses</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: not 3 == 4, and 3 == not 4</div><div class="b">True (not (3 == 4)); a SyntaxError: write 3 == (not 4)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: True or False and False</div><div class="b">True: and before or, always</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: &quot;&quot; in &quot;Riya&quot;, and &quot;&quot; in [&quot;S&quot;, &quot;M&quot;]</div><div class="b">True (the empty string is in every string); False for a list</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: input() + 1 without int()</div><div class="b">input() gives a str: convert before you calculate</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: under every program you write</div><div class="b">a run: the prompt with the value typed, then the result</div></div>
</div>
