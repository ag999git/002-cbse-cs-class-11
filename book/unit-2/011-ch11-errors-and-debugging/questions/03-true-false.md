# Chapter 11: Errors and Debugging: True or false (30)

*Chapter 11 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

**Q1.** A syntax error message names a line number. *(E · 11.2)*

**Answer.** True. *Why:* It names the line where Python noticed the problem.

**Q2.** An exception may be raised even if the program has no syntax error. *(E · 11.3)*

**Answer.** True. *Why:* A run-time error happens in a correctly written line that cannot be carried out (based on: Class XII sample papers).

**Q3.** The Python interpreter finds logical errors while the program runs. *(E · 11.4)*

**Answer.** False. *Why:* No message ever appears for a logical error; only testing finds it (based on: Class XII sample paper 2024-25).

**Q4.** A misspelt keyword such as `whlie` is a syntax error. *(E · 11.2)*

**Answer.** True. *Why:* `whlie n > 0:` is not Python's grammar.

**Q5.** `IndentationError` is a run-time error. *(E · 11.2)*

**Answer.** False. *Why:* It is a kind of syntax error: nothing runs.

**Q6.** A program with a logical error ends normally. *(E · 11.4)*

**Answer.** True. *Why:* It runs to the end; only its answer is wrong.

**Q7.** A run-time error may appear for one input and not for another. *(E · 11.3)*

**Answer.** True. *Why:* `100 / n` works for 4 and fails for 0.

**Q8.** Testing and debugging mean the same thing. *(E · 11.1)*

**Answer.** False. *Why:* Testing shows *that* something is wrong; debugging finds *where and why* and corrects it.

**Q9.** A logical error can make a program never stop. *(E · 11.7)*

**Answer.** True. *Why:* A loop whose condition never becomes false.

**Q10.** The line number in a traceback is always the line with the mistake. *(M · 11.6)*

**Answer.** False. *Why:* It is where Python noticed; the mistake may be on an earlier line that gave a wrong value.

**Q11.** `int(" 7 ")` gives a `ValueError`. *(M · 11.3)*

**Answer.** False. *Why:* Spaces at the ends are ignored: it gives 7.

**Q12.** `float("1e3")` gives 1000.0. *(M · 11.3)*

**Answer.** True. *Why:* `1e3` means 1 × 10³.

**Q13.** `int("1e3")` gives 1000. *(H · 11.3)*

**Answer.** False. *Why:* It is a `ValueError`: `int()` takes only digits.

**Q14.** A breakpoint stops a program for ever. *(E · 11.7)*

**Answer.** False. *Why:* It pauses it; Go or Step carries on.

**Q15.** IDLE's debugger shows the values of the variables while the program is paused. *(E · 11.7)*

**Answer.** True. *Why:* They appear under Locals.

**Q16.** The `^` in a syntax error message always points exactly at the mistake. *(M · 11.6)*

**Answer.** False. *Why:* It marks where Python noticed; a missing comma or bracket may be just before it.

**Q17.** One test that gives the right answer proves a program right. *(M · 11.4)*

**Answer.** False. *Why:* A wrong formula can give the right answer for one input by chance; test with several.

**Q18.** Logical errors are found by the interpreter, like syntax errors. *(E · 11.5)*

**Answer.** False. *Why:* The interpreter cannot know what you meant (this is one of the "correct the false statements" kind).

**Q19.** Syntax errors are easier to find than logical errors. *(E · 11.5)*

**Answer.** True. *Why:* Python names the line of a syntax error; a logical error gives no message.

**Q20.** A `NameError` in an `else` branch appears only when that branch runs. *(M · 11.3)*

**Answer.** True. *Why:* Python checks names only when their line runs.

**Q21.** `5 / 0.0` gives a `ZeroDivisionError`. *(M · 11.3)*

**Answer.** True. *Why:* Dividing by zero fails for floats too.

**Q22.** `"abc" * 0` gives an error. *(M · 11.3)*

**Answer.** False. *Why:* It gives the empty string `''`.

**Q23.** `=` in place of `==` in an `if` test is a run-time error. *(E · 11.2)*

**Answer.** False. *Why:* It is a syntax error: nothing runs.

**Q24.** An infinite loop shows an error message after a while. *(E · 11.7)*

**Answer.** False. *Why:* It runs until you press Ctrl+C.

**Q25.** Python checks every name in a program before it runs. *(M · 11.2)*

**Answer.** False. *Why:* Before it runs it checks only the grammar; names are checked when their line runs.

**Q26.** A crash is a program ending abnormally. *(E · 11.3)*

**Answer.** True. *Why:* It stops at a run-time error, before its end.

**Q27.** A program can contain errors of all three kinds at once. *(M · 11.5)*

**Answer.** True. *Why:* Python shows them one at a time: syntax first, then run-time, then the wrong answer.

**Q28.** Correcting one error can uncover another. *(E · 11.5)*

**Answer.** True. *Why:* Python stops at the first error it meets.

**Q29.** `range(1, 10)` written to mean 1 to 10 gives a `ValueError`. *(E · 11.4)*

**Answer.** False. *Why:* It gives no error: it stops at 9, a logical error.

**Q30.** A run-time error is found before the first line runs. *(E · 11.3)*

**Answer.** False. *Why:* It is found while the program runs, at the line that cannot be carried out.

