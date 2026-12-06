# Chapter 16: Python Modules: Write the program (12)

*Chapter 16 · Questions (online). Three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Each answer is one possible program; each was run, and the run is shown.

**Q1.** Read the radius of a circular park and print the length of its boundary fence, rounded up to the next whole metre. [3] *(E · 16.4)*

**Answer.**

```python
import math
r = float(input("Radius: "))
print("Fence:", math.ceil(2 * math.pi * r), "m")
```

*A run:*

```text
Radius: 21
Fence: 132 m
```

**Q2.** Read two whole numbers and print the larger of their square roots. [3] *(E · 16.4)*

**Answer.**

```python
import math
a = int(input("a: "))
b = int(input("b: "))
print(max(math.sqrt(a), math.sqrt(b)))
```

*A run:*

```text
a: 49
b: 81
9.0
```

**Q3.** Read a price and print it rounded up and rounded down to the nearest 10 rupees. [3] *(M · 16.4)*

**Answer.**

```python
import math
p = float(input("Price: "))
print("Up:", math.ceil(p / 10) * 10)
print("Down:", math.floor(p / 10) * 10)
```

*A run:*

```text
Price: 347
Up: 350
Down: 340
```

**Q4.** Print a random 3-digit number and the sum of its digits. [3] *(M · 16.5)*

**Answer.**

```python
import random
n = random.randint(100, 999)
total = n // 100 + n // 10 % 10 + n % 10
print(n, total)
```

*A run (made with the seed 16; yours will differ):*

```text
470 11
```

**Q5.** Print 5 random marks from 0 to 100 and their median. [3] *(E · 16.7)*

**Answer.**

```python
import random
import statistics
marks = []
for i in range(5):
    marks.append(random.randint(0, 100))
print(marks)
print("Median:", statistics.median(marks))
```

*A run (made with the seed 16; yours will differ):*

```text
[46, 60, 61, 36, 53]
Median: 53
```

**Q6.** Ask the user to guess a number from 1 to 5, chosen at random, with only one try; print "Right" or the number. [3] *(E · 16.5)*

**Answer.**

```python
import random
secret = random.randint(1, 5)
g = int(input("Guess: "))
if g == secret:
    print("Right")
else:
    print("No, it was", secret)
```

*A run (made with the seed 16; yours will differ):*

```text
Guess: 3
Right
```

**Q7.** Read the side of a square and print the side of a square with double its area. [3] *(M · 16.4)*

**Answer.**

```python
import math
s = float(input("Side: "))
print(round(math.sqrt(2 * s * s), 2))
```

*A run:*

```text
Side: 10
14.14
```

**Q8.** Throw a dice 60 times and print how many times 6 came. [3] *(M · 16.5)*

**Answer.**

```python
import random
sixes = 0
for i in range(60):
    if random.randint(1, 6) == 6:
        sixes = sixes + 1
print("Sixes:", sixes)
```

*A run (made with the seed 16; yours will differ):*

```text
Sixes: 10
```

**Q9.** Read 6 whole numbers into a list and print the mode, and how many times it appears. [3] *(M · 16.7)*

**Answer.**

```python
import statistics
L = []
for i in range(6):
    L.append(int(input("Number: ")))
m = statistics.mode(L)
print("Mode:", m, "appears", L.count(m), "times")
```

*A run:*

```text
Number: 4
Number: 7
Number: 4
Number: 2
Number: 7
Number: 4
Mode: 4 appears 3 times
```

**Q10.** Print the hypotenuses of the right triangles with sides (3, 4), (5, 12) and (8, 15), using a list of tuples. [3] *(M · 16.4)*

**Answer.**

```python
import math
sides = [(3, 4), (5, 12), (8, 15)]
for a, b in sides:
    print(a, b, math.sqrt(a * a + b * b))
```

*A run:*

```text
3 4 5.0
5 12 13.0
8 15 17.0
```

**Q11.** Make a random 6-letter code from the capital letters A to Z (use `chr()` and `randint(65, 90)`). [3] *(H · 16.5)*

**Answer.**

```python
import random
code = ""
for i in range(6):
    code = code + chr(random.randint(65, 90))
print(code)
```

*A run (made with the seed 16; yours will differ):*

```text
LPPJNH
```

**Q12.** Read the scores of 4 rounds and print the mean, rounded to 1 place, and whether it is above the median. [3] *(H · 16.7)*

**Answer.**

```python
import statistics
S = []
for i in range(4):
    S.append(int(input("Score: ")))
m = statistics.mean(S)
print("Mean:", round(m, 1))
print("Above the median:", m > statistics.median(S))
```

*A run:*

```text
Score: 12
Score: 30
Score: 15
Score: 19
Mean: 19
Above the median: True
```

