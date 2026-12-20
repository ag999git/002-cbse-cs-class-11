# Chapter 10: Loops: Assertion and reason (15)

*Chapter 10 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.0.*

*Choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct explanation. (c) A is true, R is false. (d) A is false, R is true.

**Q1.** **Assertion (A):** A `while` loop may not run even once. **Reason (R):** Its test is asked before the body. *(E · 10.2)*

**Answer.** (a)

**Q2.** **Assertion (A):** `range(1, 10)` gives nine values. **Reason (R):** The stop of a range is never included. *(E · 10.4)*

**Answer.** (a)

**Q3.** **Assertion (A):** A product accumulator starts at 1. **Reason (R):** 1 is the smallest whole number. *(M · 10.3)*

**Answer.** (c)

**Q4.** **Assertion (A):** `for i in range(3): i = 10` still makes three iterations. **Reason (R):** At every iteration the `for` gives `i` the next value of the range. *(M · 10.5)*

**Answer.** (a)

**Q5.** **Assertion (A):** `while x != 1.0:` adding 0.1 to `x` from 0.0 never stops. **Reason (R):** 0.1 cannot be stored exactly in binary. *(H · 10.3)*

**Answer.** (a)

**Q6.** **Assertion (A):** `break` ends only the current iteration. **Reason (R):** `continue` skips the rest of the current iteration. *(E · 10.7)*

**Answer.** (d)

**Q7.** **Assertion (A):** Python needs `while True:` and `break` for a loop that runs at least once. **Reason (R):** Python has no `do … while` loop. *(M · 10.7)*

**Answer.** (a)

**Q8.** **Assertion (A):** `range(5, 1)` is empty. **Reason (R):** With the default step of 1, the values must stay below the stop. *(M · 10.4)*

**Answer.** (a)

**Q9.** **Assertion (A):** `while True:` with no `break` in its body never ends. **Reason (R):** The test `True` never becomes false. *(M · 10.7)*

**Answer.** (a)

**Q10.** **Assertion (A):** The day's bills (read until 0) cannot be a `for` over a range. **Reason (R):** `for` cannot contain an `if`. *(M · 10.6)*

**Answer.** (c)

**Q11.** **Assertion (A):** In a nested loop, a `break` in the inner loop ends the outer loop too. **Reason (R):** `break` leaves the loop it is written in. *(M · 10.8)*

**Answer.** (d)

**Q12.** **Assertion (A):** `print("a", end="")` followed by `print("b")` prints `ab`. **Reason (R):** `end=""` puts nothing after the value. *(E · 10.8)*

**Answer.** (a)

**Q13.** **Assertion (A):** `range(2.0, 6)` gives 2, 3, 4, 5. **Reason (R):** The arguments of `range()` must be whole numbers. *(M · 10.4)*

**Answer.** (d)

**Q14.** **Assertion (A):** Starting the largest so far at 0 can give a wrong answer. **Reason (R):** All the numbers may be negative. *(M · 10.3)*

**Answer.** (a)

**Q15.** **Assertion (A):** `for ch in 25:` runs twice. **Reason (R):** A number is not iterable. *(M · 10.5)*

**Answer.** (d)

