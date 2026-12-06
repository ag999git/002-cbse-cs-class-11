# Chapter 16: Python Modules: True or false (30)

*Chapter 16 · Questions (online). One mark each. Give the reason too. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** `print()` and `len()` need `import` before they can be used. *(E · 16.1)*

**Answer.** False. *Why:* They are built in.

**Q2.** `import math` adds the name `sqrt` to the program. *(E · 16.2)*

**Answer.** False. *Why:* It adds only `math`; `sqrt` is reached as `math.sqrt`.

**Q3.** After `from math import *`, `sqrt(49)` works without `math.` *(E · 16.2)*

**Answer.** True. *Why:* `*` adds every public name of the module.

**Q4.** After `from math import *`, `math.sqrt(49)` also works. *(M · 16.2)*

**Answer.** False. *Why:* The name `math` itself is not added: `NameError`.

**Q5.** `import random as rnd` and then `random.random()` works. *(M · 16.2)*

**Answer.** False. *Why:* Only the alias `rnd` is known.

**Q6.** `import math.sqrt` is a correct way to import one function. *(M · 16.2)*

**Answer.** False. *Why:* `import` takes a module: `ModuleNotFoundError`. Write `from math import sqrt`.

**Q7.** `from math import pi` and then `pi = 3` replaces the module's value in the program. *(H · 16.2)*

**Answer.** True. *Why:* The later line wins: the name `pi` is now tied to 3.

**Q8.** A file named `random.py` beside your program can stop `import random` from working. *(M · 16.3)*

**Answer.** True. *Why:* Python looks in the program's own folder first.

**Q9.** `math.floor(5.0)` gives `5.0`. *(E · 16.4)*

**Answer.** False. *Why:* It gives the int 5.

**Q10.** `math.sqrt(16) == 4` is `True`. *(H · 16.4)*

**Answer.** True. *Why:* 4.0 and 4 are equal values, though of different types.

**Q11.** `math.ceil(-2.5)` and `int(-2.5)` give the same value. *(H · 16.4)*

**Answer.** True. *Why:* Both give −2: up from −2.5, and towards 0.

**Q12.** `math.floor(-2.5)` and `int(-2.5)` give the same value. *(M · 16.4)*

**Answer.** False. *Why:* `floor()` gives −3, `int()` gives −2.

**Q13.** `math.pow(4, 0.5)` gives `2.0`. *(M · 16.4)*

**Answer.** True. *Why:* The power ½ is the square root.

**Q14.** `math.fabs(-0.5)` gives `0.5`. *(E · 16.4)*

**Answer.** True.

**Q15.** `math.sin(math.pi / 2)` gives `1.0`. *(M · 16.4)*

**Answer.** True. *Why:* π/2 radians is 90°.

**Q16.** `math.e` is a function. *(E · 16.4)*

**Answer.** False. *Why:* It is a float value, written without brackets.

**Q17.** `random.randint(5, 1)` gives a number from 1 to 5. *(H · 16.5)*

**Answer.** False. *Why:* The first number must not be larger: `ValueError: empty range`.

**Q18.** `random.randrange(1, 10, 2)` can give 10. *(E · 16.5)*

**Answer.** False. *Why:* Its values are 1, 3, 5, 7, 9.

**Q19.** `random.randrange(1, 10, 2)` gives only odd numbers. *(M · 16.5)*

**Answer.** True. *Why:* 1, 3, 5, 7, 9.

**Q20.** `random.random()` can give a negative number. *(E · 16.5)*

**Answer.** False. *Why:* It is from 0.0 to 1.0.

**Q21.** `random.random() * 5` can be 5.0. *(M · 16.5)*

**Answer.** False. *Why:* `random()` is less than 1.0 (in exact arithmetic), so the product is less than 5.0.

**Q22.** Two programs that call `random.seed(9)` first get the same random numbers. *(M · 16.5)*

**Answer.** True. *Why:* The same seed gives the same numbers (same Python).

**Q23.** `statistics.median([4, 2])` gives `3`. *(H · 16.7)*

**Answer.** False. *Why:* It gives 3.0: the median of an even count is a float.

**Q24.** `statistics.mean([3, 3, 3])` gives `3`. *(M · 16.7)*

**Answer.** True. *Why:* A whole mean of ints is an int.

**Q25.** `statistics.mode([1, 2, 3])` stops with an error in Python 3.12. *(H · 16.7)*

**Answer.** False. *Why:* With no repeat, it gives the first value, 1.

**Q26.** `median()` takes the middle item of the list as it is written. *(E · 16.7)*

**Answer.** False. *Why:* It sorts first: the median of 9, 1, 5 is 5.

**Q27.** `statistics.mean()` of an empty list gives 0. *(M · 16.7)*

**Answer.** False. *Why:* It stops with `StatisticsError`.

**Q28.** `statistics.mode()` can be used on a list of strings. *(E · 16.7)*

**Answer.** True. *Why:* Strings can be counted.

**Q29.** The mean of a list is changed more by one very large value than its median is. *(M · 16.7)*

**Answer.** True. *Why:* Changing 4 to 100 moves the mean from 2.5 to 26.5; the median stays 2.5.

**Q30.** `statistics` must be imported before `median()` can be used. *(E · 16.7)*

**Answer.** True. *Why:* It is a module of the standard library, not a built-in.

