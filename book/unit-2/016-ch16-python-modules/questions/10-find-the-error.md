# Chapter 16: Python Modules: Find the error (15)

*Chapter 16 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Each program stops with an error. Name the error, say why, and correct the program.

**Q1.** *(E · 16.2)*

```python
import Math
print(Math.sqrt(36))
```

**Answer.** Python stops with `ModuleNotFoundError: No module named 'Math'`. *Why:* Module names are in small letters.

*Corrected:*

```python
import math
print(math.sqrt(36))
```

*It prints:*

```text
6.0
```

**Q2.** *(E · 16.4)*

```python
import math
print(math.squareroot(36))
```

**Answer.** Python stops with `AttributeError: module 'math' has no attribute 'squareroot'`. *Why:* The function is `sqrt()`.

*Corrected:*

```python
import math
print(math.sqrt(36))
```

*It prints:*

```text
6.0
```

**Q3.** *(E · 16.4)*

```python
import math
print(math.sqrt(16, 2))
```

**Answer.** Python stops with `TypeError: math.sqrt() takes exactly one argument (2 given)`. *Why:* `sqrt()` takes exactly one number.

*Corrected:*

```python
import math
print(math.sqrt(16))
```

*It prints:*

```text
4.0
```

**Q4.** *(E · 16.2)*

```python
import random as rd
print(random.randint(1, 6))
```

**Answer.** Python stops with `NameError: name 'random' is not defined. Did you forget to import 'random'?`. *Why:* After `as`, only the alias is known.

*Corrected:*

```python
import random as rd
print(rd.randint(1, 6))
```

**Q5.** *(E · 16.4)*

```python
import math
print(math.ceil("4.5"))
```

**Answer.** Python stops with `TypeError: must be real number, not str`. *Why:* `ceil()` works on numbers, not strings: convert the string first.

*Corrected:*

```python
import math
print(math.ceil(float("4.5")))
```

*It prints:*

```text
5
```

**Q6.** *(M · 16.4)*

```python
import math
print(math.pow(0, -2))
```

**Answer.** Python stops with `ValueError: math domain error`. *Why:* 0 to a negative power would mean dividing by 0: outside what `pow()` accepts.

*Corrected:*

```python
import math
print(math.pow(2, 0))
```

*It prints:*

```text
1.0
```

**Q7.** *(M · 16.4)*

```python
import math
n = input("Number: ")
print(math.sqrt(n))
```

**Answer.** Python stops with `TypeError: must be real number, not str`. *Why:* `input()` gives a string; `sqrt()` needs a number.

*Corrected:*

```python
import math
n = float(input("Number: "))
print(math.sqrt(n))
```

*It prints (for 49):*

```text
Number: 49
7.0
```

**Q8.** *(E · 16.5)*

```python
import random
print(random.randint(1))
```

**Answer.** Python stops with `TypeError: Random.randint() missing 1 required positional argument: 'b'`. *Why:* `randint()` needs both ends.

*Corrected:*

```python
import random
print(random.randint(1, 6))
```

**Q9.** *(M · 16.5)*

```python
import random
print(random.randint(10, 1))
```

**Answer.** Python stops with `ValueError: empty range in randrange(10, 2)`. *Why:* The smaller number comes first.

*Corrected:*

```python
import random
print(random.randint(1, 10))
```

**Q10.** *(M · 16.5)*

```python
import random
print(random.randrange(1.5, 6))
```

**Answer.** Python stops with `TypeError: 'float' object cannot be interpreted as an integer`. *Why:* `randrange()` takes whole numbers.

*Corrected:*

```python
import random
print(random.randrange(1, 6))
```

**Q11.** *(M · 16.5)*

```python
import random
print(random.random(1, 10))
```

**Answer.** Python stops with `TypeError: Random.random() takes no arguments (2 given)`. *Why:* `random()` takes no arguments; scale it instead.

*Corrected:*

```python
import random
print(random.random() * 9 + 1)
```

**Q12.** *(M · 16.7)*

```python
import statistics
print(statistics.mean(4, 8, 6))
```

**Answer.** Python stops with `TypeError: mean() takes 1 positional argument but 3 were given`. *Why:* `mean()` takes one list, not separate numbers.

*Corrected:*

```python
import statistics
print(statistics.mean([4, 8, 6]))
```

*It prints:*

```text
6
```

**Q13.** *(E · 16.7)*

```python
import statistics
print(statistics.median([]))
```

**Answer.** Python stops with `statistics.StatisticsError: no median for empty data`. *Why:* An empty list has no median.

*Corrected:*

```python
import statistics
print(statistics.median([3, 1, 2]))
```

*It prints:*

```text
2
```

**Q14.** *(E · 16.7)*

```python
import statistics
print(statistics.average([2, 4]))
```

**Answer.** Python stops with `AttributeError: module 'statistics' has no attribute 'average'`. *Why:* The function is `mean()`.

*Corrected:*

```python
import statistics
print(statistics.mean([2, 4]))
```

*It prints:*

```text
3
```

**Q15.** *(M · 16.2)*

```python
print(math.floor(3.7))
import math
```

**Answer.** Python stops with `NameError: name 'math' is not defined. Did you forget to import 'math'?`. *Why:* A name is known only after its `import` line has run: imports go at the top.

*Corrected:*

```python
import math
print(math.floor(3.7))
```

*It prints:*

```text
3
```

