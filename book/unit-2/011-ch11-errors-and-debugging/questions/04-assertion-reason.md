# Chapter 11: Errors and Debugging: Assertion and reason (15)

*Chapter 11 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

*Choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct explanation. (c) A is true, R is false. (d) A is false, R is true.

**Q1.** **Assertion (A):** A syntax error on the last line stops even the first line from running. **Reason (R):** Python checks the whole program before it runs any line. *(E · 11.2)*

**Answer.** (a)

**Q2.** **Assertion (A):** `Print("Hi")` is found only when its line runs. **Reason (R):** `Print` is not a keyword, so the line breaks no writing rule. *(M · 11.3)*

**Answer.** (a)

**Q3.** **Assertion (A):** Logical errors are the most dangerous kind. **Reason (R):** A wrong answer with no message can go unnoticed. *(M · 11.5)*

**Answer.** (a)

**Q4.** **Assertion (A):** `int("3.5")` gives a `ValueError`. **Reason (R):** `int()` cannot convert text that has a decimal point. *(M · 11.3)*

**Answer.** (a)

**Q5.** **Assertion (A):** A run-time error leaves the output of earlier lines on the screen. **Reason (R):** Python runs the lines before the error. *(E · 11.3)*

**Answer.** (a)

**Q6.** **Assertion (A):** The line named in a traceback is always where the mistake is. **Reason (R):** The mistake may be on an earlier line that gave a wrong value. *(M · 11.6)*

**Answer.** (d)

**Q7.** **Assertion (A):** Python reports every error of a program in one run. **Reason (R):** Python stops at the first error it meets. *(E · 11.5)*

**Answer.** (d)

**Q8.** **Assertion (A):** `while i < 5:` with no change to `i` in its body never stops (if `i` starts at 0). **Reason (R):** The condition never becomes false. *(E · 11.7)*

**Answer.** (a)

**Q9.** **Assertion (A):** Testing can show that a program is wrong. **Reason (R):** Testing finds the line of the bug. *(M · 11.1)*

**Answer.** (c)

**Q10.** **Assertion (A):** An exception may happen in a program with no syntax error. **Reason (R):** Run-time errors happen in correctly written lines that cannot be carried out. *(E · 11.3)*

**Answer.** (a)

**Q11.** **Assertion (A):** `"5" + 5` gives a `TypeError`. **Reason (R):** `+` cannot join a string and a number. *(E · 11.3)*

**Answer.** (a)

**Q12.** **Assertion (A):** `10 / 0` is a syntax error. **Reason (R):** Division by zero cannot be carried out. *(E · 11.3)*

**Answer.** (d)

**Q13.** **Assertion (A):** A breakpoint makes the debugger pause at a line. **Reason (R):** IDLE's debugger always runs the whole program without stopping. *(M · 11.7)*

**Answer.** (c)

**Q14.** **Assertion (A):** Dividing by a number the user types can give a run-time error. **Reason (R):** The user may type 0. *(E · 11.3)*

**Answer.** (a)

**Q15.** **Assertion (A):** `whlie x > 0:` gives a `NameError`. **Reason (R):** A misspelt keyword is an ordinary name to Python. *(H · 11.2)*

**Answer.** (d)

