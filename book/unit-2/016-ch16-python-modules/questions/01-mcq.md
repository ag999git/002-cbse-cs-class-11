# Chapter 16: Python Modules: Multiple-choice questions (45)

*Chapter 16 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Which of these needs no `import`? (a) `mean()` (b) `sqrt()` (c) `randint()` (d) `len()` *(E · 16.1)*

**Answer.** (d) `len()`. *Why:* `len()` is built in; the others are in `math`, `random` and `statistics`.

**Q2.** Which of these is a module, not a built-in function? (a) `input` (b) `print` (c) `len` (d) `statistics` *(E · 16.1)*

**Answer.** (d) `statistics`. *Why:* `statistics` must be imported; `len()`, `input()` and `print()` are built in.

**Q3.** A folder of modules that belong together is a: (a) statement (b) package (c) keyword (d) function *(E · 16.1)*

**Answer.** (b) package. *Why:* A package is a folder of modules; a library is a collection for one kind of work.

**Q4.** The modules that come with Python are called the: (a) standard library (b) built-in functions (c) packages (d) interpreter *(E · 16.1)*

**Answer.** (a) standard library. *Why:* Nothing has to be installed to use them.

**Q5.** After `import math`, which is correct? (a) `math->sqrt(25)` (b) `sqrt(25)` (c) `math.sqrt(25)` (d) `math(sqrt(25))` *(E · 16.2)*

**Answer.** (c) `math.sqrt(25)`. *Why:* `import math` adds the name `math`; the dot reaches inside.

**Q6.** After `import statistics as st`, which is correct? (a) `mean(L)` (b) `st(mean(L))` (c) `statistics.mean(L)` (d) `st.mean(L)` *(E · 16.2)*

**Answer.** (d) `st.mean(L)`. *Why:* Only the alias `st` is known.

**Q7.** After `from math import floor`, which line gives an error? (a) `print(floor(-2.5))` (b) `math.floor(2.5)` (c) `x = floor(9.9)` (d) `floor(2.5)` *(M · 16.2)*

**Answer.** (b) `math.floor(2.5)`. *Why:* The name `math` was not added, only `floor`.

**Q8.** Which statement imports both `math` and `random`? (a) `import math random` (b) `import math, random` (c) `import (math, random)` (d) `import math + random` *(E · 16.2)*

**Answer.** (b) `import math, random`. *Why:* Module names are separated by commas.

**Q9.** `import maths` stops with: (a) `ValueError` (b) `NameError` (c) `SyntaxError` (d) `ModuleNotFoundError` *(E · 16.2)*

**Answer.** (d) `ModuleNotFoundError`. *Why:* No module named `maths` exists.

**Q10.** `from math import Pi` stops with: (a) `ModuleNotFoundError` (b) `TypeError` (c) `ImportError` (d) `NameError` *(M · 16.2)*

**Answer.** (c) `ImportError`. *Why:* The module exists but has no name `Pi` (it is `pi`).

**Q11.** `import math` then `math.Pi` stops with: (a) `NameError` (b) `ImportError` (c) `KeyError` (d) `AttributeError` *(M · 16.2)*

**Answer.** (d) `AttributeError`. *Why:* The module is known, but has no name `Pi`.

**Q12.** `math.sqrt("16")` stops with: (a) `TypeError` (b) `NameError` (c) `ValueError` (d) `AttributeError` *(E · 16.4)*

**Answer.** (a) `TypeError`. *Why:* `sqrt()` works on numbers; a string is the wrong type.

**Q13.** `math.sqrt(81)` gives: (a) `3.0` (b) `9` (c) `9.0` (d) `81.0` *(E · 16.4)*

**Answer.** (c) `9.0`. *Why:* `sqrt()` always gives a float.

**Q14.** `math.ceil(-3.2)` gives: (a) `-3.0` (b) `3` (c) `-4` (d) `-3` *(M · 16.4)*

**Answer.** (d) `-3`. *Why:* Up from −3.2 is −3, an int.

**Q15.** `math.floor(-3.2)` gives: (a) `-3` (b) `-4.0` (c) `-3.2` (d) `-4` *(M · 16.4)*

**Answer.** (d) `-4`. *Why:* Down from −3.2 is −4.

**Q16.** `math.ceil(12)` gives: (a) `12` (b) `13` (c) `12.0` (d) `11` *(E · 16.4)*

**Answer.** (a) `12`. *Why:* A whole number is its own ceiling.

**Q17.** `math.pow(10, 2)` gives: (a) `1e2` (b) `100` (c) `100.0` (d) `20` *(E · 16.4)*

**Answer.** (c) `100.0`. *Why:* `math.pow()` always gives a float.

**Q18.** `pow(10, 2)` (no `math.`) gives: (a) `20` (b) `NameError` (c) `100` (d) `100.0` *(M · 16.4)*

**Answer.** (c) `100`. *Why:* The built-in `pow()` keeps whole numbers whole.

**Q19.** `math.fabs(-12)` gives: (a) `-12` (b) `12.0` (c) `-12.0` (d) `12` *(E · 16.4)*

**Answer.** (b) `12.0`. *Why:* `fabs()` drops the sign and gives a float.

**Q20.** `abs(-12)` gives: (a) `12` (b) `12.0` (c) `-12` (d) `NameError` *(E · 16.4)*

**Answer.** (a) `12`. *Why:* The built-in `abs()` keeps an int an int.

**Q21.** `math.cos(0)` gives: (a) `1.0` (b) `0` (c) `1` (d) `0.0` *(E · 16.4)*

**Answer.** (a) `1.0`. *Why:* cos 0 = 1, as a float.

**Q22.** `round(math.sin(math.radians(30)), 2)` gives: (a) `-0.99` (b) `30.0` (c) `0.5` (d) `0.49` *(M · 16.4)*

**Answer.** (c) `0.5`. *Why:* sin 30° = 0.5; `radians()` changes the degrees first.

**Q23.** `math.sqrt(-9)` stops with: (a) `TypeError` (b) `NameError` (c) `ZeroDivisionError` (d) `ValueError` *(M · 16.4)*

**Answer.** (d) `ValueError`. *Why:* A negative number has no real square root: "math domain error".

**Q24.** `type(math.floor(7.9))` is: (a) `<class 'int'>` (b) `<class 'float'>` (c) `<class 'str'>` (d) `<class 'math'>` *(E · 16.4)*

**Answer.** (a) `<class 'int'>`. *Why:* `floor()` and `ceil()` give an int.

**Q25.** `math.ceil(2.000001)` gives: (a) `3.0` (b) `2` (c) `3` (d) `2.0` *(M · 16.4)*

**Answer.** (c) `3`. *Why:* Any fraction above 2 goes up to 3.

**Q26.** `round(math.pi, 3)` gives: (a) `3.14` (b) `3.1416` (c) `3.142` (d) `3.141` *(E · 16.4)*

**Answer.** (c) `3.142`. *Why:* π is 3.14159…; three places round to 3.142.

**Q27.** `random.random()` can give: (a) `0.0` (b) `1` (c) `-0.5` (d) `1.0` *(M · 16.5)*

**Answer.** (a) `0.0`. *Why:* From 0.0 (included) up to 1.0 (not included).

**Q28.** Which call can give 10? (a) `random.randrange(10)` (b) `random.randint(1, 10)` (c) `random.randrange(1, 10)` (d) `int(random.random() * 10)` *(M · 16.5)*

**Answer.** (b) `random.randint(1, 10)`. *Why:* Only `randint()` includes its end.

**Q29.** `random.randrange(5)` can give: (a) `5.0` (b) `5` (c) `0` (d) `-1` *(E · 16.5)*

**Answer.** (c) `0`. *Why:* Like `range(5)`: 0 to 4.

**Q30.** How many different values can `random.randint(10, 20)` give? (a) `20` (b) `9` (c) `10` (d) `11` *(M · 16.5)*

**Answer.** (d) `11`. *Why:* 10 to 20 with both ends: 11 numbers.

**Q31.** How many different values can `random.randrange(0, 30, 5)` give? (a) `6` (b) `7` (c) `30` (d) `5` *(M · 16.5)*

**Answer.** (a) `6`. *Why:* 0, 5, 10, 15, 20, 25.

**Q32.** Which gives a whole number from 1 to 6, like a dice? (a) `random.randrange(1, 6)` (b) `int(random.random() * 6)` (c) `random.randrange(1, 7)` (d) `random.randint(0, 6)` *(M · 16.5)*

**Answer.** (c) `random.randrange(1, 7)`. *Why:* `range(1, 7)` is 1 to 6; the others give 1–5, 0–5 and 0–6.

**Q33.** `random.randint(1, 1)` gives: (a) `ValueError` (b) `1` (c) `0` (d) `2` *(H · 16.5)*

**Answer.** (b) `1`. *Why:* The range holds only 1.

**Q34.** `random.randrange(4, 4)` stops with: (a) `IndexError` (b) `4` (c) `ValueError` (d) `TypeError` *(H · 16.5)*

**Answer.** (c) `ValueError`. *Why:* `range(4, 4)` is empty: nothing to choose.

**Q35.** With the same seed, `random.randint(1, 100)` gives: (a) the same number every run (b) always 1 (c) an error (d) a new number every run *(M · 16.5)*

**Answer.** (a) the same number every run. *Why:* The same seed starts the formula at the same place.

**Q36.** Numbers made by the `random` module are called: (a) true random (b) pseudo-random (c) constants (d) literals *(E · 16.5)*

**Answer.** (b) pseudo-random. *Why:* They are made by a formula, so they only look random.

**Q37.** `statistics.mean([10, 20, 30, 40])` gives: (a) `100` (b) `25` (c) `25.0` (d) `20` *(M · 16.7)*

**Answer.** (b) `25`. *Why:* The mean 100 / 4 is whole, so it is the int 25.

**Q38.** `statistics.mean([1, 2, 4])` gives: (a) `2.33` (b) `7` (c) `2.3333333333333335` (d) `2` *(M · 16.7)*

**Answer.** (c) `2.3333333333333335`. *Why:* 7 / 3 is not whole: a float.

**Q39.** `statistics.median([9, 2, 7])` gives: (a) `2` (b) `9` (c) `6` (d) `7` *(E · 16.7)*

**Answer.** (d) `7`. *Why:* Sorted: 2, 7, 9; the middle is 7.

**Q40.** `statistics.median([3, 9, 5, 1])` gives: (a) `4.0` (b) `7.0` (c) `5` (d) `4` *(M · 16.7)*

**Answer.** (a) `4.0`. *Why:* Sorted 1, 3, 5, 9: the mean of 3 and 5 is 4.0.

**Q41.** `statistics.mode([4, 1, 4, 2, 1, 4])` gives: (a) `2` (b) `4` (c) `1` (d) `3` *(E · 16.7)*

**Answer.** (b) `4`. *Why:* 4 comes three times.

**Q42.** `statistics.mode([7, 3, 3, 7])` gives (Python 3.8 or later): (a) `5` (b) `StatisticsError` (c) `7` (d) `3` *(H · 16.7)*

**Answer.** (c) `7`. *Why:* A tie: the value met first, 7.

**Q43.** `statistics.mode("level")` gives: (a) `'e'` (b) `'v'` (c) `TypeError` (d) `'l'` *(H · 16.7)*

**Answer.** (d) `'l'`. *Why:* `l` and `e` both come twice; `l` comes first.

**Q44.** `statistics.median([])` stops with: (a) `StatisticsError` (b) `IndexError` (c) `ValueError` (d) `ZeroDivisionError` *(M · 16.7)*

**Answer.** (a) `StatisticsError`. *Why:* An empty list has no median.

**Q45.** Which function is in `statistics`? (a) `fabs()` (b) `ceil()` (c) `randint()` (d) `median()` *(E · 16.7)*

**Answer.** (d) `median()`. *Why:* The other three are in `math`, `random`, `math`.

