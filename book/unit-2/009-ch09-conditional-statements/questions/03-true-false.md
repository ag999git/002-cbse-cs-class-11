# Chapter 9: Conditional Statements: True or false (35)

*Chapter 9 · Questions (online). One mark each. Say True or False, then read the reason. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

**Q1.** Python marks a block with curly brackets. *(E · 9.2)*

**Answer.** False. *Why:* Python uses indentation after a colon.

**Q2.** A block may be indented by any number of spaces, as long as all its lines use the same number. *(M · 9.2)*

**Answer.** True. *Why:* Python accepts any consistent number; four is the convention (PEP 8).

**Q3.** A comment is enough to fill an empty block. *(E · 9.2)*

**Answer.** False. *Why:* Comments are skipped; use `pass`.

**Q4.** `pass` makes the program stop. *(E · 9.2)*

**Answer.** False. *Why:* It does nothing, and the program goes on.

**Q5.** Indentation errors are found before the program starts to run. *(M · 9.2)*

**Answer.** True. *Why:* Python checks the whole program first.

**Q6.** An `if` must always have an `else`. *(E · 9.3)*

**Answer.** False. *Why:* A one-way `if` has no `else`.

**Q7.** The line after an `if` block, back at the header's level, runs whatever the condition gives. *(E · 9.3)*

**Answer.** True. *Why:* It is not in the block.

**Q8.** In an `if`–`else`, both blocks may run. *(E · 9.4)*

**Answer.** False. *Why:* Exactly one runs.

**Q9.** `else` can have a condition, such as `else n > 0:`. *(E · 9.4)*

**Answer.** False. *Why:* `else:` has no condition: `SyntaxError`.

**Q10.** A `bool` variable can be the condition of an `if` by itself. *(E · 9.4)*

**Answer.** True. *Why:* `if member:` is enough; `== True` is not needed.

**Q11.** In a chain, Python checks every condition and runs every true block. *(E · 9.5)*

**Answer.** False. *Why:* It stops at the first true one.

**Q12.** A chain can have many `elif`s but at most one `else`. *(E · 9.5)*

**Answer.** True. *Why:* And the `else` comes last.

**Q13.** Two separate `if`s and one `if`–`elif` always print the same. *(M · 9.5)*

**Answer.** False. *Why:* With two `if`s, both blocks can run.

**Q14.** The order of the conditions in a chain never matters. *(M · 9.5)*

**Answer.** False. *Why:* It matters when the conditions overlap.

**Q15.** In a grade ladder from the top, `>=` gives a boundary mark to the higher grade. *(M · 9.5)*

**Answer.** True. *Why:* 75 >= 75 is True, so 75 gets the upper grade.

**Q16.** A nested `if` is asked only when the flow reaches it. *(E · 9.6)*

**Answer.** True. *Why:* It is inside a block.

**Q17.** An `else` always belongs to the nearest `if` above it. *(M · 9.6)*

**Answer.** False. *Why:* In Python it belongs to the `if` it lines up with.

**Q18.** Every nested `if` can be written without nesting using `and` and `elif`. *(H · 9.6)*

**Answer.** True. *Why:* Each path through the nesting is one condition joined with `and`; it may be longer.

**Q19.** −5 counts as false in a condition. *(E · 9.7)*

**Answer.** False. *Why:* Only 0 counts as false among numbers.

**Q20.** An empty string counts as false. *(E · 9.7)*

**Answer.** True. *Why:* `bool("")` is False.

**Q21.** A string of one space counts as false. *(M · 9.7)*

**Answer.** False. *Why:* It is not empty.

**Q22.** `None` counts as false. *(E · 9.7)*

**Answer.** True. *Why:* `bool(None)` is False.

**Q23.** `if x == 1 or 2:` is true only when x is 1 or 2. *(M · 9.7)*

**Answer.** False. *Why:* It is true for every x.

**Q24.** `if x = 5:` checks whether x is 5. *(E · 9.7)*

**Answer.** False. *Why:* It is a `SyntaxError` in Python.

**Q25.** `0.1 + 0.2 == 0.3` is `True`. *(M · 9.7)*

**Answer.** False. *Why:* Floats are approximations; it is False.

**Q26.** `5 < x < 10` means `5 < x and x < 10`. *(E · 9.7)*

**Answer.** True. *Why:* A chain of comparisons.

**Q27.** `not (a and b)` is the same as `not a and not b`. *(H · 9.7)*

**Answer.** False. *Why:* It is `not a or not b` (De Morgan).

**Q28.** 2000 is a leap year. *(E · 9.8)*

**Answer.** True. *Why:* Divisible by 400.

**Q29.** 1900 is a leap year. *(E · 9.8)*

**Answer.** False. *Why:* Divisible by 100 but not by 400.

**Q30.** A program to find the largest of three numbers needs at least two comparisons. *(M · 9.8)*

**Answer.** True. *Why:* One comparison can only compare two of the three.

**Q31.** Testing `d == 0` before `n % d` avoids `ZeroDivisionError`. *(M · 9.8)*

**Answer.** True. *Why:* The chain stops before the `%`.

**Q32.** A menu-driven program that repeats until the user chooses Exit needs a loop. *(E · 9.8)*

**Answer.** True. *Why:* Chapter 10.

**Q33.** `if` statements can be written inside an `else` block. *(E · 9.6)*

**Answer.** True. *Why:* Any statement can be in a block.

**Q34.** In Java, `if (0)` is accepted, as in Python. *(H · 9.7)*

**Answer.** False. *Why:* Java allows only `true` or `false` there.

**Q35.** Python 3.10 added a `match` statement. *(H · 9.5)*

**Answer.** True. *Why:* Beyond the syllabus; for the exam write `if`–`elif`.

