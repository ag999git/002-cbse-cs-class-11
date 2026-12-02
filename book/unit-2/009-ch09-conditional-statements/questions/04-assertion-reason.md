# Chapter 9: Conditional Statements: Assertion and reason (12)

*Chapter 9 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

*For every question choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

**Q1.** **Assertion (A):** A block of only a comment stops the program. **Reason (R):** Python skips comments when it reads a program. *(M · 9.2)*

**Answer.** (a). *Why:* The block has no statement left once the comment is skipped.

**Q2.** **Assertion (A):** Python finds an indentation error in line 20 even if line 1 has a bug that would stop the program. **Reason (R):** Python checks the whole program before it runs the first line. *(M · 9.2)*

**Answer.** (a). *Why:* Indentation is checked first.

**Q3.** **Assertion (A):** In an `if`–`else`, exactly one block runs. **Reason (R):** `else` has no condition of its own. *(M · 9.4)*

**Answer.** (b). *Why:* Both are true, but the reason exactly one runs is that the condition is either true or false.

**Q4.** **Assertion (A):** `if m >= 75:` placed before `elif m >= 90:` never prints the second block. **Reason (R):** Python stops at the first true condition. *(M · 9.5)*

**Answer.** (a). *Why:* Every mark of 90 or more is also 75 or more.

**Q5.** **Assertion (A):** Two separate `if`s can both run their blocks. **Reason (R):** An `if` statement can have at most one `else`. *(M · 9.5)*

**Answer.** (b). *Why:* Both true; R is about one statement, A about two statements.

**Q6.** **Assertion (A):** `if x == 1 or 2:` runs its block for every value of x. **Reason (R):** A non-zero number counts as true. *(H · 9.7)*

**Answer.** (a). *Why:* When `x == 1` is false, `or` gives 2, which counts as true.

**Q7.** **Assertion (A):** `if score:` cannot tell a score of 0 from no score (`None`). **Reason (R):** 0 and `None` both count as false. *(H · 9.7)*

**Answer.** (a). *Why:* Both make the condition false.

**Q8.** **Assertion (A):** `" "` counts as false. **Reason (R):** An empty string counts as false. *(M · 9.7)*

**Answer.** (d). *Why:* A space is not empty: `" "` counts as true.

**Q9.** **Assertion (A):** An `else` belongs to the nearest `if` in Python. **Reason (R):** In Python, indentation decides which `if` an `else` belongs to. *(M · 9.6)*

**Answer.** (d). *Why:* A is the rule of C and Java, not of Python.

**Q10.** **Assertion (A):** 1900 is not a leap year. **Reason (R):** A year divisible by 100 is a leap year only if it is divisible by 400. *(E · 9.8)*

**Answer.** (a). *Why:* 1900 is divisible by 100 but not by 400.

**Q11.** **Assertion (A):** `if x = 5:` is legal in Python. **Reason (R):** `=` assigns a value. *(M · 9.7)*

**Answer.** (d). *Why:* Python gives a `SyntaxError`; R is true.

**Q12.** **Assertion (A):** `elif` needs no upper limit, as in `elif per >= 75:` after `if per >= 90:`. **Reason (R):** An `elif` is asked only when every condition above it was false. *(M · 9.5)*

**Answer.** (a). *Why:* So per is already below 90 there.

