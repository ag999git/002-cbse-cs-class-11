# Chapter 16: Python Modules: Short-answer questions (20)

*Chapter 16 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Give two reasons why Python keeps most functions in modules instead of making them all built in. [2] *(E · 16.1)*

**Answer.** A program loads only the modules it asks for, so it does not carry thousands of unused functions; and the names stay apart: two modules may each have a function `sqrt()` (`math` and `cmath`) without a clash.

**Q2.** Name the three kinds of module, with an example of each. [2] *(E · 16.1)*

**Answer.** The standard library, which comes with Python (`math`); modules installed by you, written by others (data libraries in Class XII); and modules of your own (`store_info.py`).

**Q3.** What three things does Python do when it meets `import random`? [2] *(M · 16.2)*

**Answer.** It finds the module `random`; it runs the module's code once, which makes its functions; and it ties the name `random`, in the program, to the module.

**Q4.** Write the line that imports `ceil()` and `floor()` only, and one line that uses both. [2] *(E · 16.2)*

**Answer.** `from math import ceil, floor`, then `print(ceil(2.5), floor(2.5))`, which prints `3 2`.

**Q5.** Why is `from math import *` risky in a long program? [2] *(M · 16.2)*

**Answer.** It adds every public name of `math`; a name of the module that is the same as one of the program's (such as `e` or `pow`) silently replaces it, and a reader cannot tell where a name comes from.

**Q6.** After `import math as m`, a student writes `math.floor(7.5)`. What happens, and what are two ways to correct it? [2] *(M · 16.2)*

**Answer.** `NameError: name 'math' is not defined. Did you forget to import 'math'?`: only the alias `m` is known. Write `m.floor(7.5)`, or change the first line to `import math`.

**Q7.** A student saves a practice program as `statistics.py` and writes `import statistics` in it. What may go wrong, and how is it cured? [2] *(M · 16.3)*

**Answer.** Python finds the student's own `statistics.py` first (the program's folder is searched first), so the program imports itself and has no real `mean()`. Rename the file, for example to `practice.py`. (A file named `math.py` does not do this on Windows: there `math` is built into Python and is found before any file.)

**Q8.** Differentiate `math.ceil()` and `math.floor()` with the values for 6.2 and −6.2. [2] *(E · 16.4)*

**Answer.** `ceil()` goes up, `floor()` goes down; both give an int. `ceil(6.2)` is 7 and `floor(6.2)` is 6; `ceil(-6.2)` is −6 and `floor(-6.2)` is −7.

**Q9.** Differentiate `math.fabs()` and `abs()`. [2] *(E · 16.4)*

**Answer.** `math.fabs()` needs `import math` and always gives a float: `math.fabs(-3)` is 3.0. The built-in `abs()` needs no import and keeps an int an int: `abs(-3)` is 3.

**Q10.** Why does `math.sin(30)` not give 0.5? Write the correct expression. [2] *(M · 16.4)*

**Answer.** `sin()` takes radians, and 30 radians is not 30°. `math.sin(math.radians(30))` gives 0.49999999999999994, which `round(…, 2)` shows as 0.5.

**Q11.** A hall has 250 guests and tables of 8. Write the expression for the number of tables needed, and its value. [2] *(M · 16.4)*

**Answer.** `math.ceil(250 / 8)`, which is 32: 31 full tables and one more for the 2 left over.

**Q12.** Write `math.pow()` and `**` versions of 5³, and give the value of each. [2] *(E · 16.4)*

**Answer.** `math.pow(5, 3)` is 125.0, a float; `5 ** 3` is 125, an int.

**Q13.** Write the expression for a random whole number from 10 to 50, both included, in two ways. [2] *(E · 16.5)*

**Answer.** `random.randint(10, 50)` and `random.randrange(10, 51)`.

**Q14.** Write the expression for a random even number from 2 to 100, both included. [2] *(M · 16.5)*

**Answer.** `random.randrange(2, 101, 2)`: the numbers of `range(2, 101, 2)`, 2 to 100.

**Q15.** Write the expression for a random float from 5.0 up to, not including, 8.0. [2] *(M · 16.5)*

**Answer.** `random.random() * 3 + 5`: `random() * 3` is 0.0 to 3.0, and 5 moves the range to start at 5.0.

**Q16.** What is a seed? Why does this book print every random run with one? [2] *(M · 16.5)*

**Answer.** The number the pseudo-random formula starts from; the same seed gives the same numbers. With a seed, every printed run can be checked by running it again.

**Q17.** For `n = random.randint(3, 7) * 2`, give the minimum and maximum values of `n`, and say whether it can be odd. [2] *(M · 16.6)*

**Answer.** Minimum 6, maximum 14; never odd, because every value is twice a whole number.

**Q18.** Differentiate mean, median and mode, with the values for 4, 9, 4, 7, 6. [2] *(E · 16.7)*

**Answer.** Mean: the total divided by the count, 30 / 5 = 6. Median: the middle of the sorted values 4, 4, 6, 7, 9, that is 6. Mode: the most common, 4.

**Q19.** The steps walked in four days were 8000, 7500, 9100, 30000. Which of mean and median describes a usual day better, and why? [2] *(H · 16.7)*

**Answer.** The median, 8550.0: the one very large day (30000) pulls the mean up to 13650, which is far from a usual day.

**Q20.** What does `statistics.mode()` give when two values are equally common, and what did older Python do? [2] *(M · 16.7)*

**Answer.** From Python 3.8, the value met first; up to 3.7 it stopped with `StatisticsError: no unique mode`.

