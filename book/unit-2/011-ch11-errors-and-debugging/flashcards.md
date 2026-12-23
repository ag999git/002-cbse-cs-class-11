# Chapter 11: flashcards

Click a card to turn it over. Say the meaning aloud first, then check. Download the same cards for Anki or Quizlet: [ch11.csv](../../flashcards/ch11.csv).

<style>.fc{display:inline-block;width:15rem;min-height:6rem;margin:.3rem;padding:.6rem;border:2px solid #C55A11;border-radius:.6rem;vertical-align:top;cursor:pointer;background:#FDF1E9;color:#262626}.fc .b{display:none}.fc.on .f{display:none}.fc.on .b{display:block}.fc .f{font-weight:bold;font-size:1.1rem}</style>

<div markdown="0">
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Breakpoint</div><div class="b">a line where the debugger pauses the program (11.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Bug</div><div class="b">a mistake in a program (11.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Code tracing</div><div class="b">following a program line by line (a dry run, printed values or a debugger) to see what each line does to the variables (11.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Compile-time error</div><div class="b">another name for a syntax error: an error found before the program runs, while Python checks (compiles) the whole program (11.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Debugger</div><div class="b">a tool that runs a program one line at a time and shows its variables (11.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Debugging</div><div class="b">finding where and why a program goes wrong, and correcting it (11.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exception</div><div class="b">Python&#x27;s name for a run-time error (11.3).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">IndentationError</div><div class="b">the syntax error of a block indented wrongly (11.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Logical error</div><div class="b">the program runs and ends normally, but its answer is wrong; no message appears (11.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Parsing error</div><div class="b">another name for a syntax error; parsing is reading a line to find its parts (11.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Rubber-duck debugging</div><div class="b">explaining a program aloud, line by line, to find a bug (11.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Run-time error</div><div class="b">a correctly written line that cannot be carried out; the program stops at that line (11.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Semantic error</div><div class="b">another name for a logical error (11.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Step</div><div class="b">in a debugger, run the next line and pause (11.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Syntax</div><div class="b">the rules for writing statements in a language (11.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Syntax error</div><div class="b">a line that breaks Python&#x27;s writing rules; found before the program runs, and nothing runs (11.1).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">TabError</div><div class="b">the syntax error of a block indented with a tab on one line and spaces on another (11.2).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Test case</div><div class="b">an input together with the answer you know it should give (11.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Test inputs</div><div class="b">inputs chosen to show whether a program is right: typical, at the edge, and wrong (11.7).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Trace table</div><div class="b">a table of every variable&#x27;s value after each step of a dry run (11.4).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Traceback</div><div class="b">the message Python prints when a run-time error stops a program; read its last line first (11.6).</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Nothing ran at all</div><div class="b">a syntax error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">It ran, then stopped with a message</div><div class="b">a run-time error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">It ended normally with a wrong answer</div><div class="b">a logical error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Who finds a logical error?</div><div class="b">you, by testing</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Syntax error on the last line: lines that run</div><div class="b">none</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">IndentationError is a kind of</div><div class="b">syntax error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">print(&quot;Hi&quot;</div><div class="b">SyntaxError: &#x27;(&#x27; was never closed</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">if x = 5:</div><div class="b">SyntaxError: compare with ==</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Print(&quot;Hi&quot;)</div><div class="b">NameError (run-time): Print is not print</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">int(&quot;12a&quot;)</div><div class="b">ValueError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">int(&quot;4.5&quot;)</div><div class="b">ValueError: use float()</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">&quot;Bill: &quot; + 50</div><div class="b">TypeError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">5 // 0</div><div class="b">ZeroDivisionError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">[4, 8][2]</div><div class="b">IndexError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">{&quot;S&quot;: 4}[&quot;M&quot;]</div><div class="b">KeyError</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Traceback: read first</div><div class="b">the last line (what), then the line number (where)</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">The line named looks right</div><div class="b">look above it, where its values came from</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Python reports errors</div><div class="b">one at a time</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Stop a program that never ends</div><div class="b">Ctrl+C</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">IDLE debugger</div><div class="b">Debug → Debugger; Step, Over, Out, Go, Quit</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Test a limit such as 33</div><div class="b">with 32, 33 and 34</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: how many kinds of error?</div><div class="b">three: syntax, run-time, logical (semantic), in the order Python meets them</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: &quot;an illegal operation during execution&quot;</div><div class="b">a run-time error</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: int(&quot;17.5&quot;)</div><div class="b">ValueError; float(&quot;17.5&quot;) is 17.5 and int(17.5) is 17</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: when are logical errors found?</div><div class="b">in testing, when the output is compared with the right answer</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a syntax error hides …</div><div class="b">every other error: no line runs, so correct the syntax first</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: testing or debugging?</div><div class="b">testing shows that something is wrong; debugging finds where and why, and corrects it</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: a &quot;rewrite&quot; answer</div><div class="b">write every line, and underline only what you changed</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: Python&#x27;s own debugger</div><div class="b">pdb (python -m pdb program.py); in IDLE, Debug → Debugger</div></div>
<div class="fc" onclick="this.classList.toggle('on')"><div class="f">Exam Byte: IndentationError is …</div><div class="b">a syntax error: found before any line runs</div></div>
</div>
