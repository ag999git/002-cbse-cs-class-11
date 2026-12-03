# Chapter 11: Errors and Debugging: Multiple-choice questions (40)

*Chapter 11 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

**Q1.** `print("Done"` gives: (a) a syntax error (b) a run-time error (c) a logical error (d) `Done` *(E · 11.2)*

**Answer.** (a) a syntax error. *Why:* The bracket is never closed, so no line can run.

**Q2.** `int("seven")` gives: (a) `TypeError` (b) `ValueError` (c) `NameError` (d) `SyntaxError` *(E · 11.3)*

**Answer.** (b) `ValueError`. *Why:* The value is a string, the right type for `int()`, but it does not spell a number.

**Q3.** `"Price: " + 450` gives: (a) `ValueError` (b) `TypeError` (c) `NameError` (d) no error *(E · 11.3)*

**Answer.** (b) `TypeError`. *Why:* A string and a number cannot be joined with `+`.

**Q4.** `prnt("Hi")` gives: (a) `SyntaxError` (b) `NameError` (c) `TypeError` (d) `Hi` *(E · 11.3)*

**Answer.** (b) `NameError`. *Why:* `prnt` is a name never given a value; the line breaks no writing rule.

**Q5.** `{"S": 4}["M"]` gives: (a) `IndexError` (b) `KeyError` (c) `ValueError` (d) `NameError` *(M · 11.3)*

**Answer.** (b) `KeyError`. *Why:* The dictionary has no key `"M"`.

**Q6.** `len(450)` gives: (a) `3` (b) `TypeError` (c) `ValueError` (d) `450` *(M · 11.3)*

**Answer.** (b) `TypeError`. *Why:* A number has no items to count.

**Q7.** `print(10 / "2")` gives: (a) `5.0` (b) `TypeError` (c) `ValueError` (d) `ZeroDivisionError` *(E · 11.3)*

**Answer.** (b) `TypeError`. *Why:* A number cannot be divided by a string, even one that looks like a number.

**Q8.** `float("₹50")` gives: (a) `50.0` (b) `ValueError` (c) `TypeError` (d) `SyntaxError` *(E · 11.3)*

**Answer.** (b) `ValueError`. *Why:* The rupee sign is not part of a number.

**Q9.** `int("4.0")` gives: (a) `4` (b) `4.0` (c) `ValueError` (d) `TypeError` *(M · 11.3)*

**Answer.** (c) `ValueError`. *Why:* `int()` accepts only whole-number text; `float("4.0")` would work.

**Q10.** `int(" 42 ")` gives: (a) `42` (b) `ValueError` (c) `TypeError` (d) `SyntaxError` *(M · 11.3)*

**Answer.** (a) `42`. *Why:* Spaces at the start and end are ignored.

**Q11.** `float("4")` gives: (a) `4` (b) `4.0` (c) `ValueError` (d) `TypeError` *(E · 11.3)*

**Answer.** (b) `4.0`. *Why:* A whole-number string is a correct float too.

**Q12.** `"5" * "2"` gives: (a) `10` (b) `55` (c) `TypeError` (d) `ValueError` *(M · 11.3)*

**Answer.** (c) `TypeError`. *Why:* A string can be repeated by a number, not by another string.

**Q13.** `print("5" * 2)` gives: (a) `10` (b) `55` (c) `TypeError` (d) `ValueError` *(E · 11.3)*

**Answer.** (b) `55`. *Why:* A string times a whole number repeats it: no error.

**Q14.** `print(10 // 0)` gives: (a) `0` (b) `ZeroDivisionError` (c) `ValueError` (d) `inf` *(E · 11.3)*

**Answer.** (b) `ZeroDivisionError`. *Why:* Nothing can be divided by 0, with `/`, `//` or `%`.

**Q15.** `x = 5 +` gives: (a) a syntax error (b) `TypeError` (c) `5` (d) `NameError` *(E · 11.2)*

**Answer.** (a) a syntax error. *Why:* `+` needs a value on its right.

**Q16.** `x = 5` followed by `if x = 5:` gives: (a) a syntax error (b) `NameError` (c) no error (d) `TypeError` *(E · 11.2)*

**Answer.** (a) a syntax error. *Why:* A test compares with `==`.

**Q17.** Which of these is a logical error? (a) a missing colon (b) dividing by zero (c) `range(1, 5)` written for 1 to 5 (d) `prnt("x")` *(E · 11.4)*

**Answer.** (c) `range(1, 5)` written for 1 to 5. *Why:* It runs and ends normally, but leaves out 5.

**Q18.** Which of these messages is a syntax error? (a) `NameError` (b) `IndentationError` (c) `ValueError` (d) `TypeError` *(E · 11.2)*

**Answer.** (b) `IndentationError`. *Why:* An indentation mistake breaks a writing rule; the others are run-time errors.

**Q19.** Which of these is **not** a run-time error? (a) `ZeroDivisionError` (b) `ValueError` (c) `SyntaxError` (d) `TypeError` *(E · 11.5)*

**Answer.** (c) `SyntaxError`. *Why:* A syntax error is found before any line runs.

**Q20.** A program runs to the end and prints 1050.0 where 825.0 was expected. The error is: (a) a syntax error (b) a run-time error (c) a logical error (d) not an error *(E · 11.4)*

**Answer.** (c) a logical error. *Why:* It ended normally with a wrong answer.

**Q21.** When a run-time error stops a program, the lines before it: (a) are not run (b) have run, and their output stays (c) are run again (d) are undone *(E · 11.3)*

**Answer.** (b) have run, and their output stays. *Why:* Python runs one line at a time until the line that fails.

**Q22.** A 20-line program has a syntax error on line 20. How many lines run? (a) 0 (b) 19 (c) 20 (d) 1 *(M · 11.2)*

**Answer.** (a) 0. *Why:* Python checks the whole program before it runs any line.

**Q23.** The line number in a traceback tells you: (a) what went wrong (b) where Python noticed the problem (c) how to correct it (d) the type of a value *(M · 11.6)*

**Answer.** (b) where Python noticed the problem. *Why:* The mistake itself may be on an earlier line.

**Q24.** A program that should stop never stops. The usual cause is: (a) a missing colon (b) a loop condition that never becomes false (c) a `NameError` (d) a `TypeError` *(E · 11.7)*

**Answer.** (b) a loop condition that never becomes false. *Why:* An error would stop it; a loop that never ends is a logical error.

**Q25.** To stop a program that never ends, press: (a) Ctrl+C (b) Ctrl+S (c) F5 (d) Ctrl+Z *(E · 11.7)*

**Answer.** (a) Ctrl+C. *Why:* Ctrl+C interrupts the running program.

**Q26.** The line where a debugger pauses a program is a: (a) bug (b) traceback (c) breakpoint (d) test case *(E · 11.7)*

**Answer.** (c) breakpoint. *Why:* The debugger stops there so that you can look at the values.

**Q27.** In IDLE's Debug Control window, the button that runs on until a breakpoint (or the end) is: (a) Step (b) Over (c) Go (d) Quit *(M · 11.7)*

**Answer.** (c) Go. *Why:* **Step** runs one line; **Go** runs on.

**Q28.** An input together with the answer it should give is a: (a) bug (b) test case (c) breakpoint (d) traceback *(E · 11.4)*

**Answer.** (b) test case. *Why:* You work out the answer by hand before running.

**Q29.** Reading a program aloud, line by line, to find a bug is called: (a) code tracing (b) rubber duck debugging (c) halving the search (d) stepping *(E · 11.7)*

**Answer.** (b) rubber duck debugging. *Why:* Saying what each line does makes you notice what it really does.

**Q30.** Following a program on paper, one line at a time, writing every value, is called: (a) code tracing (b) testing (c) compiling (d) halving the search *(E · 11.7)*

**Answer.** (a) code tracing. *Why:* It is done with a trace table.

**Q31.** Putting one `print()` near the middle of a program, to see which half holds the bug, is called: (a) code tracing (b) halving the search (c) a breakpoint (d) a test case *(M · 11.7)*

**Answer.** (b) halving the search. *Why:* Each check leaves half of the lines to search.

**Q32.** `t1 = "45"` then `print(type(t1), t1)` prints: (a) `45` (b) `<class 'str'> 45` (c) `<class 'int'> 45` (d) `TypeError` *(M · 11.7)*

**Answer.** (b) `<class 'str'> 45`. *Why:* The quotes make 45 a string.

**Q33.** Which statement about a logical error is true? (a) Python shows its line (b) Python shows its name (c) no message appears (d) it stops the program *(E · 11.4)*

**Answer.** (c) no message appears. *Why:* The program obeys every rule; only a test finds it.

**Q34.** Which kind of error is the most dangerous? (a) syntax (b) run-time (c) logical (d) all are equally dangerous *(M · 11.5)*

**Answer.** (c) logical. *Why:* A wrong answer with no message can go unnoticed and be used.

**Q35.** In Python, a "compile-time error" is: (a) a syntax error (b) any run-time error (c) a logical error (d) a warning *(M · 11.2)*

**Answer.** (a) a syntax error. *Why:* It is found while Python reads (compiles) the program, before it runs.

**Q36.** A program "crashes" when: (a) it stops at a run-time error (b) it gives a wrong answer (c) it has a syntax error (d) it runs slowly *(E · 11.3)*

**Answer.** (a) it stops at a run-time error. *Why:* It ends abnormally, at the line that failed.

**Q37.** Testing a program tells you: (a) that something is wrong (b) which line is wrong (c) how to correct it (d) which line Python reads first *(E · 11.1)*

**Answer.** (a) that something is wrong. *Why:* Testing shows *that*; debugging finds *where and why*.

**Q38.** Which kinds of error can depend on what the user types? (a) syntax only (b) run-time and logical (c) syntax and run-time (d) none *(M · 11.5)*

**Answer.** (b) run-time and logical. *Why:* A syntax error is in the program's writing, whatever is typed.

**Q39.** `while True:` with no `break` inside: (a) is a syntax error (b) is a run-time error (c) never stops by itself (d) runs once *(E · 11.7)*

**Answer.** (c) never stops by itself. *Why:* `True` never becomes false.

**Q40.** The `^` under a line in a syntax error message marks: (a) the exact mistake, always (b) where Python noticed the problem (c) the first line (d) a breakpoint *(M · 11.6)*

**Answer.** (b) where Python noticed the problem. *Why:* The mistake may be just before it, such as a missing comma.

