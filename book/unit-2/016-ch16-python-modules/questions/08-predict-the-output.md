# Chapter 16: Python Modules: Predict the output or the error (30)

*Chapter 16 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Write exactly what the screen shows. If the program stops with an error, write the lines printed before it and the last line of the message.

**Q1.** *(E · 16.4)*

```python
import math
print(math.ceil(5.5), math.floor(5.5))
```

**Answer.**

```text
6 5
```


**Q2.** *(M · 16.4)*

```python
import math
print(math.floor(-5.5) + math.ceil(-5.5))
```

**Answer.**

```text
-11
```

*Why:* −6 + (−5) is −11.

**Q3.** *(E · 16.4)*

```python
import math
x = 17
print(math.sqrt(x - 1) + 1)
```

**Answer.**

```text
5.0
```

*Why:* `sqrt(16)` is 4.0; adding 1 keeps a float.

**Q4.** *(M · 16.4)*

```python
import math
print(math.pow(3, 2) == 3 ** 2)
print(type(math.pow(3, 2)))
```

**Answer.**

```text
True
<class 'float'>
```


**Q5.** *(M · 16.4)*

```python
import math
print(math.fabs(-7) + abs(-7))
```

**Answer.**

```text
14.0
```

*Why:* A float plus an int is a float.

**Q6.** *(M · 16.4)*

```python
import math
print(int(math.pi * 100) / 100)
```

**Answer.**

```text
3.14
```

*Why:* `int()` cuts 314.159… to 314.

**Q7.** *(M · 16.4)*

```python
from math import sqrt, ceil
print(ceil(sqrt(50)))
```

**Answer.**

```text
8
```

*Why:* √50 is about 7.07, which goes up to 8.

**Q8.** *(E · 16.4)*

```python
import math as m
print(m.floor(m.e), m.ceil(m.pi))
```

**Answer.**

```text
2 4
```


**Q9.** *(M · 16.4)*

```python
import math
print(round(math.cos(math.radians(180))))
```

**Answer.**

```text
-1
```

*Why:* cos 180° = −1.

**Q10.** *(M · 16.4)*

```python
import math
print(math.ceil(10 / 3) * math.floor(10 / 3))
```

**Answer.**

```text
12
```

*Why:* 4 × 3.

**Q11.** *(M · 16.2)*

```python
pi = 3
from math import pi
print(pi)
```

**Answer.**

```text
3.141592653589793
```

*Why:* The later line wins.

**Q12.** *(M · 16.2)*

```python
from math import pi
pi = 3
print(pi)
```

**Answer.**

```text
3
```

*Why:* The later line wins: our 3 replaces the module's value.

**Q13.** *(M · 16.2)*

```python
import math
print(math.sqrt(16), sqrt(16))
```

**Answer.**

```text
NameError: name 'sqrt' is not defined
```

*Why:* The first value is printed only if the whole line runs: Python stops at `sqrt` before printing anything.

**Q14.** *(E · 16.2)*

```python
import math
import math
print(math.floor(9.99))
```

**Answer.**

```text
9
```

*Why:* The second `import` does nothing.

**Q15.** *(M · 16.7)*

```python
import statistics as s
print(s.mean([4, 6]), s.median([4, 6]))
```

**Answer.**

```text
5 5.0
```


**Q16.** *(M · 16.7)*

```python
import statistics
L = [5, 3, 5, 1, 3]
print(statistics.mode(L), statistics.median(L))
```

**Answer.**

```text
5 3
```


**Q17.** *(E · 16.7)*

```python
import statistics
print(statistics.mean([0.5, 1.5]))
```

**Answer.**

```text
1.0
```


**Q18.** *(M · 16.7)*

```python
import statistics
print(statistics.median([10, 40, 20, 30, 50, 60]))
```

**Answer.**

```text
35.0
```


**Q19.** *(H · 16.7)*

```python
import statistics
L = [2, 8, 8, 2]
print(statistics.mode(L))
L.sort()
print(statistics.mode(L))
```

**Answer.**

```text
2
2
```

*Why:* A tie: the value met first. Unsorted and sorted, 2 comes first.

**Q20.** *(H · 16.7)*

```python
import statistics
print(statistics.mode(["dog", "cat", "cat", "dog", "cow"]))
```

**Answer.**

```text
dog
```


**Q21.** *(M · 16.7)*

```python
import statistics
print(statistics.mean([]))
```

**Answer.**

```text
statistics.StatisticsError: mean requires at least one data point
```


**Q22.** *(M · 16.5)*

```python
import random
print(random.randint(4, 4) * 10)
```

**Answer.**

```text
40
```

*Why:* The only value is 4.

**Q23.** *(M · 16.5)*

```python
import random
print(random.randrange(7, 8) + random.randint(2, 2))
```

**Answer.**

```text
9
```

*Why:* `range(7, 8)` holds only 7.

**Q24.** *(M · 16.5)*

```python
import random
x = random.random()
print(0 <= x < 1)
```

**Answer.**

```text
True
```

*Why:* True for every value `random()` gives.

**Q25.** *(M · 16.5)*

```python
import random
print(random.randint(1, 6) in range(1, 7))
```

**Answer.**

```text
True
```


**Q26.** *(H · 16.5)*

```python
import random
random.randint(2.0, 5)
```

**Answer.**

```text
TypeError: 'float' object cannot be interpreted as an integer
```


**Q27.** *(M · 16.4)*

```python
import math
print(math.floor("7.5"))
```

**Answer.**

```text
TypeError: must be real number, not str
```


**Q28.** *(H · 16.4)*

```python
import math
print(math.sqrt(-0.0), math.fabs(-0.0))
```

**Answer.**

```text
-0.0 0.0
```

*Why:* −0.0 is allowed; its square root is −0.0.

**Q29.** *(M · 16.4)*

```python
import math
n = 25
print(n ** 0.5 == math.sqrt(n))
```

**Answer.**

```text
True
```


**Q30.** *(H · 16.4)*

```python
import math
print(math.ceil(-0.4), math.floor(0.4))
```

**Answer.**

```text
0 0
```

*Why:* Up from −0.4 is 0 (printed `0`, an int).

