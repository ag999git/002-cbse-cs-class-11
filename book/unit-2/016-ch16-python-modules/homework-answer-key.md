# Answer key to the homework sheets: Chapter 16

*Chapter 16 · Practice. Every value and every screen was made by running Python 3.12.7; every model program was run.*

## Sheet A

1. A file of Python code (functions and values) that a program can import and use. The syllabus names `math`, `random` and `statistics`.
2. After `import math`, only the name `math` is added; the call is `math.sqrt(x)`. After `from math import sqrt`, only the name `sqrt` is added; the call is `sqrt(x)`, and `math` itself is not known.
3. It adds every public name of `math` at once, without listing them: a reader cannot see where a name came from, and a name of the program (such as `e` or `pi`) can be replaced without warning.
4. Python finds her own file first (the folder of the program is searched before the library), so `import random` imports her program instead of the module, and `random.randint` is not found. Rename the file.
5. `-2` and `-3`: `ceil()` gives the nearest whole number at or above, `floor()` the nearest at or below, and on the number line −2 is above −2.5, −3 below it.
6. Both give a random whole number starting at 1. `randint()` includes the end (1 to 10); `randrange()` stops before it (1 to 9), like `range()`.
7. The numbers are pseudo-random: a formula makes each from the one before. The seed sets the starting point, so the same seed gives the same numbers in the same order.
8. Mean 5 (the total 25 shared equally among 5); median 4 (the middle value of the sorted list 1, 4, 4, 7, 9); mode 4 (the value seen most often).

## Sheet B

1. `10.0`
2. `9.0`
3. `8`
4. `-1`
5. `12.0`
6. `3.142`
7. `False`
8. `5`
9. `4.5`
10. `'M'`

11. The screen:

   ```text
   28.27 29
   ```

12. The screen:

   ```text
   36 33
   ```

13. (a) and (b) are possible. (c) is impossible: `"XS"` is position 0, and `a` is at least 1. (d) is impossible: `"L"` is position 3, and `b` is 2 or 4 (`range(2, 5, 2)`), never 3. Minimum and maximum: `a`: 1 and 2; `b`: 2 and 4. Every output: `S/M`; `S/XL`; `M/M`; `M/XL`.


## Sheet C

Each is one possible program; each was run. A program with random numbers gives other numbers in every run; the run shown used the seed 16.

1. A program:

   ```python
   import math
   r = float(input("Radius: "))
   print("Area:", round(math.pi * r * r, 2))
   print("Circumference:", round(2 * math.pi * r, 2))
   ```

   *A run:*

   ```text
   Radius: 2.5
   Area: 19.63
   Circumference: 15.71
   ```

2. A program:

   ```python
   import math
   a = float(input("a: "))
   b = float(input("b: "))
   c = float(input("c: "))
   s = (a + b + c) / 2
   print("Area:", math.sqrt(s * (s - a) * (s - b) * (s - c)))
   ```

   *A run:*

   ```text
   a: 5
   b: 6
   c: 7
   Area: 14.696938456699069
   ```

3. A program:

   ```python
   import random
   for i in range(5):
       d1 = random.randint(1, 6)
       d2 = random.randint(1, 6)
       print(d1, d2)
       if d1 == d2:
           print("Doubles!")
   ```

   *A run (seed 16):*

   ```text
   3 4
   4 3
   4 2
   4 1
   4 6
   ```

4. A program:

   ```python
   import statistics
   marks = []
   for i in range(5):
       marks.append(int(input("Marks: ")))
   print("Mean:", statistics.mean(marks))
   print("Median:", statistics.median(marks))
   print("Mode:", statistics.mode(marks))
   ```

   *A run:*

   ```text
   Marks: 62
   Marks: 75
   Marks: 88
   Marks: 75
   Marks: 50
   Mean: 70
   Median: 75
   Mode: 75
   ```

