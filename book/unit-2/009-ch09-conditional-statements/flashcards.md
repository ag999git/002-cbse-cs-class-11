# Chapter 9: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch09.csv](../../flashcards/ch09.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Block</div><div class="b">the lines under a header line that belong to it, indented alike; also called a suite (9.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Body</div><div class="b">the block of a compound statement (9.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Branch</div><div class="b">one of the ways the flow can take at a decision (9.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Chain of conditions</div><div class="b">an <code>if</code>, any number of <code>elif</code>s and at most one <code>else</code> (9.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Compound statement</div><div class="b">a header line ending in a colon, with a block of statements under it (9.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Condition</div><div class="b">an expression whose truth value decides what runs (9.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Conditional flow</div><div class="b">(selection) a condition decides which statements run (9.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">elif</div><div class="b">&quot;else if&quot;: a further condition, asked only when every condition above it was false (9.5).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">else</div><div class="b">the part of an <code>if</code> statement that runs when the condition is false; it has no condition (9.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Empty statement</div><div class="b">a statement that does nothing, also called a null statement; in Python, <code>pass</code> (9.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Flow of control</div><div class="b">the order in which the statements of a program are carried out (9.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Header line</div><div class="b">the line that starts a compound statement and ends with a colon (9.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Indentation</div><div class="b">(leading whitespace) the spaces at the start of a line; Python uses them to mark blocks (9.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Inner if</div><div class="b">the <code>if</code> statement contained in the block of another one (9.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Iterative flow</div><div class="b">(repetition, a loop) statements carried out again and again (9.1; Chapter 10).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Menu-driven program</div><div class="b">a program that shows numbered choices (a menu) and does what the user picks (9, Q12).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Nested if</div><div class="b">an <code>if</code> statement inside the block of another <code>if</code>, <code>elif</code> or <code>else</code> (9.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Outer if</div><div class="b">the <code>if</code> statement that contains another one in its block (9.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">pass</div><div class="b">a statement that does nothing; it fills an empty block (9.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Sequential flow</div><div class="b">one statement after another, from top to bottom (9.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Simple statement</div><div class="b">a statement on one line, such as an assignment or a <code>print()</code> call (9.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Two-way decision</div><div class="b">exactly one of two blocks runs (9.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A header line ends with</div><div class="b">a colon; its block is 4 spaces in</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">A block of only a comment</div><div class="b">IndentationError: write pass</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">When are indentation errors found?</div><div class="b">before the first line runs: nothing runs</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">if–else: how many blocks run?</div><div class="b">exactly one</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">How many conditions has else?</div><div class="b">none</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">if–elif–else: which block runs?</div><div class="b">the first true condition&#x27;s only</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Order of conditions</div><div class="b">narrowest (highest) first</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Two ifs or one chain?</div><div class="b">two ifs: both can run; a chain: at most one</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">elif after else</div><div class="b">a SyntaxError: else comes last</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Whose else is it?</div><div class="b">the if it lines up with</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Values that count as false</div><div class="b">0, None, &quot;&quot;, [] (and False)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">x == 1 or 2</div><div class="b">always true: write x == 1 or x == 2</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">if x = 5:</div><div class="b">a SyntaxError: compare with ==</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Leap year order</div><div class="b">% 400, then % 100, then % 4</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Divisible: test first</div><div class="b">d == 0, before n % d</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Largest of three: start with</div><div class="b">big = a (not 0)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: int(input()) and 12.5</div><div class="b">ValueError: read a price or percentage with float(input())</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a name set only in the if block</div><div class="b">when the condition is false, print(pay) is NameError: give it a value in every branch</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: else if</div><div class="b">C and Java; in Python it is SyntaxError: expected &#x27;:&#x27; (write elif)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: if member == True:</div><div class="b">the same as if member: when member is True or False; both correct</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: flowchart to program</div><div class="b">each diamond an if or elif line with a colon; its Yes boxes the indented block</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: indent on paper</div><div class="b">each block clearly to the right, the same distance for every line</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: before you hand in</div><div class="b">check every colon: each if, elif and else line ends with :</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: the exits of a diamond</div><div class="b">label both, Yes and No: an unlabelled arrow can lose a mark</div></div>
</div>
