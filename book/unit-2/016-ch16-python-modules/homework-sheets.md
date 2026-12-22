# Homework sheets: Chapter 16

*Chapter 16 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. What is the standard library? Name three of its modules and one function of each. *(16.1)*
2. Differentiate between `import statistics as st` and `from statistics import mean`. How is `mean()` called after each? *(16.2)*
3. Why is `from math import *` not a good habit in a long program? *(16.2)*
4. A student saves her program as `random.py` and writes `import random` in it. What goes wrong, and why? *(16.3)*
5. What do `math.ceil(-2.5)` and `math.floor(-2.5)` give? Why? *(16.4)*
6. Differentiate between `random.randint(1, 10)` and `random.randrange(1, 10)`. *(16.5)*
7. Why does a program with `random.seed(5)` print the same "random" numbers in every run? *(16.5)*
8. For the list `[4, 9, 4, 1, 7]`, give the mean, median and mode, and say what each tells. *(16.7)*

## Sheet B: what does Python give? (1 mark each, 2 for a program)

Write the value of each expression (or the error), then what each program prints. The module named before each group has been imported.


After `import math`:

1. `math.sqrt(81) + 1`
2. `math.pow(3, 2)`
3. `math.ceil(7.01)`
4. `math.floor(-0.5)`
5. `math.fabs(-12)`
6. `round(math.pi, 3)`
7. `math.sqrt(2) ** 2 == 2`

After `import statistics`:

8. `statistics.mean([2, 4, 9])`
9. `statistics.median([8, 3, 6, 1])`
10. `statistics.mode(["S", "M", "M", "L"])`

11. What does this program print?

   ```python
   import math
   r = 3
   area = math.pi * r ** 2
   print(round(area, 2), math.ceil(area))
   ```

12. What does this program print?

   ```python
   from statistics import mean, median
   runs = [45, 12, 78, 12, 33]
   print(mean(runs), median(runs))
   ```

13. What possible outputs are expected? Give the minimum and maximum value of `a` and `b`. (a) `S/M` (b) `M/XL` (c) `XS/M` (d) `M/L` *(2 marks)*

   ```python
   import random
   sizes = ["XS", "S", "M", "L", "XL"]
   a = random.randint(1, 2)
   b = random.randrange(2, 5, 2)
   print(sizes[a], sizes[b], sep="/")
   ```


## Sheet C: write the program (3 marks each)

1. Read the area of a square plot in square metres and print its side and the length of fence needed round it (4 × the side), each rounded up to the next whole metre with `math.ceil()`.
2. Read the three sides of a triangle and print its area by Heron's formula: s = (a + b + c) / 2, area = √(s(s − a)(s − b)(s − c)).
3. Throw two dice 5 times. Print each pair, and "Doubles!" when both dice show the same number.
4. Throw a dice 20 times, keeping the throws in a list; print the list and the throw that came most often, using the module `statistics`.
