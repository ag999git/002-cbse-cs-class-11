# Chapter 16: Python Modules: Assertion and reason (15)

*Chapter 16 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

*Choose: (a) both A and R are true, and R is the correct explanation of A; (b) both are true, but R is not the correct explanation; (c) A is true, R is false; (d) A is false, R is true.*

**Q1.** **A:** `sqrt(16)` gives `NameError` after `import math`. **R:** `import math` adds only the name `math` to the program. *(E · 16.2)*

**Answer.** (a).

**Q2.** **A:** `from math import sqrt` saves memory. **R:** With every form of `import`, the whole module is loaded. *(M · 16.2)*

**Answer.** (d). *Why:* Only the names the program gets differ.

**Q3.** **A:** `from math import *` can replace a name of the program without warning. **R:** It adds every public name of the module. *(M · 16.2)*

**Answer.** (a).

**Q4.** **A:** `import store_info` finds the module only in a file named `store_info.py`. **R:** A module of your own is imported by its file name without `.py`. *(M · 16.3)*

**Answer.** (a).

**Q5.** **A:** A file named `statistics.py` of your own can break `import statistics`. **R:** Python looks for a module in the program's own folder first. *(M · 16.3)*

**Answer.** (a).

**Q6.** **A:** `math.ceil(4.0001)` is 5. **R:** `ceil()` goes up to the nearest whole number. *(E · 16.4)*

**Answer.** (a).

**Q7.** **A:** `math.floor(-4.5)` is −5. **R:** `floor()` goes down the number line to the nearest whole number. *(H · 16.4)*

**Answer.** (a).

**Q8.** **A:** `math.sqrt(25)` gives `5.0`, not `5`. **R:** `math.sqrt()` always gives a float. *(E · 16.4)*

**Answer.** (a).

**Q9.** **A:** `math.pow(2, 3)` and `2 ** 3` give the same value. **R:** `math.pow()` gives a float and `**` keeps ints whole. *(H · 16.4)*

**Answer.** (b). *Why:* 8.0 == 8 is `True`, so A is true; R is true, but it is about the types, not why the values are equal.

**Q10.** **A:** `random.randint(1, 10)` can give 10. **R:** `randint()` includes both its ends. *(E · 16.5)*

**Answer.** (a).

**Q11.** **A:** `random.randrange(1, 10)` can give 10. **R:** `randrange()` works like `range()`. *(E · 16.5)*

**Answer.** (d).

**Q12.** **A:** The numbers of the `random` module can be repeated exactly. **R:** They are pseudo-random: the same seed gives the same numbers. *(M · 16.5)*

**Answer.** (a).

**Q13.** **A:** `statistics.median([1, 2, 3, 4])` is 2.5. **R:** For an even count, the median is the mean of the middle two values. *(E · 16.7)*

**Answer.** (a).

**Q14.** **A:** `statistics.mode([5, 8, 8, 5])` is 5. **R:** In a tie, `mode()` gives the value met first. *(H · 16.7)*

**Answer.** (a).

**Q15.** **A:** `statistics.mean([2, 4, 6])` is `4`, not `4.0`. **R:** A whole mean of whole numbers is given as an int. *(H · 16.7)*

**Answer.** (a).

