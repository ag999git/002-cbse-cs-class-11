# Chapter 11: Errors and Debugging: Short-answer questions (25)

*Chapter 11 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

**Q1.** What is a bug? Where does the word come from? *(E · 11.1)*

**Answer.** A mistake in a program. Engineers called faults in machines "bugs" long before computers; the word stayed for program mistakes.

**Q2.** Give two differences between testing and debugging. *(E · 11.1)*

**Answer.** Testing runs the program with inputs whose answers are known, to find out *whether* it is wrong; debugging starts when a test fails, and finds *where and why* it is wrong and corrects it. Testing can be done by anyone with the right answers; debugging needs the program's code.

**Q3.** What is the difference between an error and an exception? *(M · 11.3)*

**Answer.** "Error" is any mistake in a program: syntax, run-time or logical. An exception is Python's name for the run-time kind: something that goes wrong while the program runs, such as letters typed where a number is needed, or a file that is missing. Every exception is an error; a syntax error or a logical error is not an exception in this sense.

**Q4.** Which kind of error is the most dangerous, and why? *(M · 11.5)*

**Answer.** The logical error. Python shows no message, the program ends normally, and the wrong answer may be believed and used (a wrong bill, a wrong result).

**Q5.** Correct the false statements: (i) Compile-time errors are harder to find than logical errors. (ii) Logical errors are found by the interpreter. *(M · 11.5)*

**Answer.** (i) Compile-time (syntax) errors are **easier** to find than logical errors: Python names their line. (ii) Logical errors are **not** found by the interpreter; they are found by testing.

**Q6.** Why does a syntax error on the last line stop the first line from running? *(E · 11.2)*

**Answer.** Python reads and checks the whole program before it runs any line; a line that breaks a rule stops it at that check.

**Q7.** Why is `whlie n > 0:` a syntax error, while `prnt(n)` is a run-time error? *(H · 11.5)*

**Answer.** `whlie n > 0:` is two names in a row with a colon: not Python's grammar (`SyntaxError: invalid syntax`). `prnt(n)` is grammatical: a call of a name; the name is checked only when the line runs (`NameError: name 'prnt' is not defined. Did you mean: 'print'?`).

**Q8.** What does it mean when a program "crashes"? *(E · 11.3)*

**Answer.** It stops at a run-time error before its end (it ends abnormally); the lines after the error do not run.

**Q9.** What is a traceback? Which two of its lines matter most? *(E · 11.6)*

**Answer.** The message Python prints when a run-time error stops a program. The last line (what went wrong) and the line number (where Python noticed it).

**Q10.** A message names line 7, but line 7 looks correct. Where do you look, and why? *(M · 11.6)*

**Answer.** At the lines above it that give line 7 its values: line 7 is where the problem was noticed, not always where it was made.

**Q11.** Why can logical errors be found only with test cases? *(E · 11.4)*

**Answer.** Python shows no message for them; only a known right answer, compared with the program's answer, shows that something is wrong.

**Q12.** What is a test case? Give three for a program that prints the larger of two numbers. *(E · 11.4)*

**Answer.** An input with the answer it should give: (5, 9) → 9; (9, 5) → 9; (7, 7) → 7.

**Q13.** Give four good test inputs for a program that reads marks from 0 to 100 and prints Pass from 33. *(M · 11.7)*

**Answer.** 32 (just below), 33 (the limit), 0 and 100 (the ends); also an input outside the range, such as 101.

**Q14.** What is a breakpoint? How is one set in IDLE? *(M · 11.7)*

**Answer.** A line where the debugger pauses the program. In the editor, right-click the line and choose **Set Breakpoint**; the line turns yellow.

**Q15.** What do **Step** and **Go** do in IDLE's debugger? *(E · 11.7)*

**Answer.** Step runs the next line and pauses again; Go runs on until a breakpoint or the end of the program.

**Q16.** What is "halving the search"? *(M · 11.7)*

**Answer.** Print a value near the middle of the program: if it is right, the bug is in the second half, otherwise in the first. Each check halves the lines left to search.

**Q17.** What is code tracing? *(E · 11.7)*

**Answer.** Following a program on paper, one line at a time, writing the value of every variable in a trace table.

**Q18.** What is rubber duck debugging? *(E · 11.7)*

**Answer.** Explaining a program aloud, line by line, to anyone or anything (even a toy duck); saying what each line does shows what it really does.

**Q19.** Name two run-time errors, with a line that gives each. *(E · 11.3)*

**Answer.** `ZeroDivisionError`: `print(5 // 0)`; `ValueError`: `int("ten")`.

**Q20.** Why can a run-time error appear for one input and not for another? Give an example. *(M · 11.3)*

**Answer.** The line is correct; only some values make it impossible: `print(600 / people)` works for 3 and fails for 0.

**Q21.** Why does Python not find a misspelt variable name before the program runs? *(H · 11.2)*

**Answer.** Before running, Python checks only the grammar; a misspelt name is still a correct name, and whether it has a value is known only when its line runs.

**Q22.** What should you do when a program never stops? *(E · 11.7)*

**Answer.** Press Ctrl+C, then look at the loop: print its variables inside it to see why its condition stays true.

**Q23.** Why print `type(x)` along with `x` when debugging? *(M · 11.7)*

**Answer.** Some values look alike: `45` and `"45"` print the same, but one is a number and one a string; `type()` shows which.

**Q24.** A paper asks you to "rewrite after removing the syntax errors". What else should you correct? *(M · 11.8)*

**Answer.** Every error you find: misspelt names such as `Print` or `rawinput` (run-time `NameError`s), and a missing `int()` round `input()`.

**Q25.** Why is it good to correct one error and run again? *(E · 11.5)*

**Answer.** Python stops at the first error it meets; the next run shows the next error, and a correction may itself change what happens later.

