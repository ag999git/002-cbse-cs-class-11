# Chapter 8: Operators and Expressions: Assertion and reason (13)

*Chapter 8 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Choose: (a) both true, R explains A; (b) both true, R does not explain A; (c) A true, R false; (d) A false, R true.

**Q1.** A: `-13 // 5` is −3. R: `//` goes down to the floor at or below the exact answer. *(M · 8)*

**Answer.** (a). *Why:* −2.6 goes down to −3; R is the reason.

**Q2.** A: `3 * 2 ** 2` is 12. R: `*` has a higher precedence than `**`. *(M · 8)*

**Answer.** (c). *Why:* A is true (2 ** 2 first, then 3 * 4), R is false: `**` is higher.

**Q3.** A: `[] and 5 % 0` gives `[]` with no error. R: `and` does not work out its right side when the left side counts as false. *(M · 8)*

**Answer.** (a). *Why:* short-circuit is exactly the reason.

**Q4.** A: `"10" < "9"` is True. R: Strings are compared as numbers. *(M · 8)*

**Answer.** (c). *Why:* A is true, R is false: they are compared character by character, by code.

**Q5.** A: `5 / 1` is `5`. R: `/` always gives a float. *(M · 8)*

**Answer.** (d). *Why:* A is false (it is 5.0); R is true and is why.

**Q6.** A: `x = None` followed by `x is None` gives True. R: There is only one `None` object. *(M · 8)*

**Answer.** (a). *Why:* R explains A.

**Q7.** A: `2 + True` is 3. R: `True` counts as 1 in arithmetic. *(M · 8)*

**Answer.** (a). *Why:* type promotion: bool → int.

**Q8.** A: `10 - 4 - 3` is 3. R: Operators of the same level are worked out from the left. *(M · 8)*

**Answer.** (a). *Why:* (10 − 4) − 3 = 3.

**Q9.** A: `[1, 2] == [1, 2]` is True but `[1, 2] is [1, 2]` is False. R: `==` compares values; `is` compares objects. *(M · 8)*

**Answer.** (a). *Why:* two lists with equal values are two objects.

**Q10.** A: `not 3 == 3` is False. R: `not` is worked out after `==`. *(M · 8)*

**Answer.** (a). *Why:* `3 == 3` is True; `not True` is False.

**Q11.** A: `"a" * 3` is "aaa". R: `*` repeats a string. *(M · 8)*

**Answer.** (a). *Why:* R explains A.

**Q12.** A: `1 < 3 > 2` is True. R: A chain needs every comparison to be True. *(M · 8)*

**Answer.** (a). *Why:* 1 < 3 and 3 > 2.

**Q13.** A: `x += 1` works even if `x` was never assigned. R: Python reads the current value of `x` first. *(M · 8)*

**Answer.** (d). *Why:* A is false (NameError); R is true and is the reason.

