# Chapter 16: Python Modules: Long-answer questions (8)

*Chapter 16 · Questions (online). Three marks each. Each program was run. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** Read the length and breadth of a rectangular plot and print its diagonal, rounded to 2 places, using `math`. [3] *(E · 16.4)*

**Answer.**

```python
import math
l = float(input("Length: "))
b = float(input("Breadth: "))
d = math.sqrt(l * l + b * b)
print("Diagonal:", round(d, 2))
```

*A run:*

```text
Length: 30
Breadth: 40
Diagonal: 50.0
```

*A run:*

```text
Length: 12.5
Breadth: 7
Diagonal: 14.33
```

*How it works:* By Pythagoras, the diagonal is √(l² + b²).

**Q2.** Read the number of students going on a trip and print how many 40-seat buses are needed and how many seats are empty in the last bus. [3] *(M · 16.4)*

**Answer.**

```python
import math
n = int(input("Students: "))
buses = math.ceil(n / 40)
empty = buses * 40 - n
print("Buses:", buses)
print("Empty seats:", empty)
```

*A run:*

```text
Students: 130
Buses: 4
Empty seats: 30
```

*A run:*

```text
Students: 160
Buses: 4
Empty seats: 0
```

*How it works:* A ceiling: 130 students need 4 buses (3 full ones hold only 120).

**Q3.** Read an angle in degrees and print its sine, cosine and tangent, each rounded to 4 places. [3] *(M · 16.4)*

**Answer.**

```python
import math
d = float(input("Angle in degrees: "))
r = math.radians(d)
print("sin:", round(math.sin(r), 4))
print("cos:", round(math.cos(r), 4))
print("tan:", round(math.tan(r), 4))
```

*A run:*

```text
Angle in degrees: 45
sin: 0.7071
cos: 0.7071
tan: 1.0
```

*A run:*

```text
Angle in degrees: 60
sin: 0.866
cos: 0.5
tan: 1.7321
```

*How it works:* The degrees are changed to radians once, in line 3, and used three times.

**Q4.** Simulate tossing a coin 10 times and print the number of heads and tails (use `randint(0, 1)`: 1 for heads). [3] *(M · 16.5)*

**Answer.**

```python
import random
heads = 0
for i in range(10):
    if random.randint(0, 1) == 1:
        heads = heads + 1
print("Heads:", heads)
print("Tails:", 10 - heads)
```

*A run (made with the seed 16; yours will differ):*

```text
Heads: 8
Tails: 2
```

*How it works:* Each pass tosses once; the tails are the throws that were not heads. Every run differs.

**Q5.** Make a 4-digit PIN from four random digits (each 0 to 9) and print it as one string, such as `0472`. [3] *(M · 16.5)*

**Answer.**

```python
import random
pin = ""
for i in range(4):
    pin = pin + str(random.randint(0, 9))
print("PIN:", pin)
```

*A run (made with the seed 16; yours will differ):*

```text
PIN: 5774
```

*How it works:* Joining strings keeps a first 0, which a number would lose.

**Q6.** Read the marks of 5 students into a list and print the highest, the lowest, the mean and the median. [3] *(E · 16.7)*

**Answer.**

```python
import statistics
marks = []
for i in range(5):
    marks.append(int(input("Marks: ")))
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Mean:", statistics.mean(marks))
print("Median:", statistics.median(marks))
```

*A run:*

```text
Marks: 72
Marks: 88
Marks: 65
Marks: 91
Marks: 79
Highest: 91
Lowest: 65
Mean: 79
Median: 79
```

*How it works:* `max()` and `min()` are built in; `mean()` and `median()` come from `statistics`.

**Q7.** Roll two dice 5 times; print each roll and say "Double!" when both dice show the same number. [3] *(M · 16.5)*

**Answer.**

```python
import random
for i in range(5):
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    if a == b:
        print(a, b, "Double!")
    else:
        print(a, b)
```

*A run (made with the seed 16; yours will differ):*

```text
3 4
4 3
4 2
4 1
4 6
```

*How it works:* Two separate calls give two separate dice.

**Q8.** Read a number and print whether it is a perfect square, using `math.sqrt()` and `math.floor()`. [3] *(H · 16.4)*

**Answer.**

```python
import math
n = int(input("Number: "))
r = math.floor(math.sqrt(n))
if r * r == n:
    print(n, "is a perfect square of", r)
else:
    print(n, "is not a perfect square")
```

*A run:*

```text
Number: 144
144 is a perfect square of 12
```

*A run:*

```text
Number: 150
150 is not a perfect square
```

*How it works:* The floor of the square root is the whole part; only a perfect square equals that whole number squared.

