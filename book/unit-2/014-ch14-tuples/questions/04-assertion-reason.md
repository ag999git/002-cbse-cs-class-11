# Chapter 14: Tuples: Assertion and reason (15)

*Chapter 14 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct explanation. (c) A is true, R is false. (d) A is false, R is true.*

**Q1.** **A:** `(4)` is an integer, not a tuple. **R:** Round brackets also group parts of an expression. *(E · 14.2)*

**Answer.** (a).

**Q2.** **A:** `t = (1, 2)` followed by `t[0] = 9` gives an error. **R:** A tuple is immutable. *(E · 14.4)*

**Answer.** (a).

**Q3.** **A:** `t += (3,)` changes the tuple `t` named before. **R:** For a tuple, `+=` makes a new tuple and moves the name. *(M · 14.4)*

**Answer.** (d). *Why:* A is false: the old tuple is unchanged. R is true.

**Q4.** **A:** `(1, 2) + (3,)` gives `(1, 2, 3)`. **R:** `+` joins two tuples into a new tuple. *(E · 14.3)*

**Answer.** (a).

**Q5.** **A:** `sorted((3, 1))` gives `(1, 3)`. **R:** `sorted()` gives a new list. *(M · 14.5)*

**Answer.** (d). *Why:* It gives `[1, 3]`. R is true.

**Q6.** **A:** A tuple has no `append()` method. **R:** Every method of a tuple only reads it. *(E · 14.5)*

**Answer.** (a).

**Q7.** **A:** `a, b = 1, 2, 3` gives an error. **R:** The number of names must equal the number of items. *(M · 14.6)*

**Answer.** (a).

**Q8.** **A:** `len((1, 2, (3, 4)))` is 4. **R:** An inner tuple counts as one item. *(M · 14.7)*

**Answer.** (d). *Why:* The length is 3. R is true.

**Q9.** **A:** `"p:q:r".partition(":")` gives three strings. **R:** `partition()` cuts at the first separator only. *(H · 14.8)*

**Answer.** (b). *Why:* Both are true, but A holds because `partition()` always gives three strings, not because it cuts once.

**Q10.** **A:** A tuple can hold a list as an item. **R:** The items of a tuple may be of any type. *(E · 14.1)*

**Answer.** (a).

**Q11.** **A:** `(1, 2)[5]` is an `IndexError`. **R:** A slice of a tuple never gives an error. *(M · 14.3)*

**Answer.** (b). *Why:* Both are true, but R is about slices; A is about a position.

**Q12.** **A:** The swap `x, y = y, x` needs no third name. **R:** The right side is packed into a tuple before the names change. *(M · 14.6)*

**Answer.** (a).

**Q13.** **A:** `tuple(5)` gives `(5,)`. **R:** `tuple()` needs something it can go through item by item. *(M · 14.2)*

**Answer.** (d). *Why:* `tuple(5)` is a `TypeError`. R is true.

**Q14.** **A:** A tuple is a good type for the days of the week. **R:** A tuple protects a group that must not change. *(E · 14.10)*

**Answer.** (a).

**Q15.** **A:** `(1, 2) == [1, 2]` is `True`. **R:** A list and a tuple with the same items are different types. *(M · 14.10)*

**Answer.** (d). *Why:* It is `False`. R is true.

