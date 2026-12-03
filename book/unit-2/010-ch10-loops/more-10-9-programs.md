# Online for 10.9: more programs, each with its flowchart

*Chapter 10 · section 10.9. The programs of the practical list, the primes between two numbers, FizzBuzz, handshakes, the store's offer, more series, and a challenge; then the flowcharts of the section's own programs.*

## More programs

Each is drawn box by box with the path of one input in orange. GCD and LCM come from Chapter 5's Euclid (section 5.5), now in Python.

### Online 10.9: The GCD and LCM (Euclid's method) {#m-gcd}

*Online program.* Read two positive whole numbers and print their GCD (by Euclid's method, as in Chapter 5) and their LCM.

![Flowchart of Online 10.9: The GCD and LCM (Euclid's method): the path of 30, 21 in orange](../../assets/images/ch10/c10-web-m-gcd-path.png){ width="480" }

*The orange path is the run with the input 30, 21.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  x = a
 4  y = b
 5  while y != 0:
 6      x, y = y, x % y
 7  print("GCD:", x)
 8  print("LCM:", a * b // x)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))` |
| 3 | x = a y = b | 3: `x = a`; 4: `y = b` |
| 4 | y ≠ 0? | 5: `while y != 0:` |
| 5 | x, y = y, x % y | 6: `x, y = y, x % y` |
| 6 | Print "GCD:", x | 7: `print("GCD:", x)` |
| 7 | Print "LCM:", a × b // x | 8: `print("LCM:", a * b // x)` |

*The screen for 30, 21:*

```text
a: 30
b: 21
GCD: 3
LCM: 210
```

**Answer.** Each iteration replaces the pair by (smaller, remainder) until the remainder is 0.

*Other inputs:* 12, 18 → `GCD: 6` / `LCM: 36`; 7, 5 → `GCD: 1` / `LCM: 35`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: The GCD and LCM (Euclid's method)".*

### Online 10.9: The primes between two numbers {#m-primes}

*Online program.* Read two numbers and print every prime between them (both included).

![Flowchart of Online 10.9: The primes between two numbers: the path of 10, 30 in orange](../../assets/images/ch10/c10-web-m-primes-path.png){ width="480" }

*The orange path is the run with the input 10, 30.*

```text
 1  low = int(input("From: "))
 2  high = int(input("To: "))
 3  for n in range(low, high + 1):
 4      if n < 2:
 5          continue
 6      prime = True
 7      d = 2
 8      while d * d <= n:
 9          if n % d == 0:
10              prime = False
11              break
12          d = d + 1
13      if prime:
14          print(n, end=" ")
15  print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input low, high | 1: `low = int(input("From: "))`; 2: `high = int(input("To: "))` |
| 3 | n = low | 3: `for n in range(low, high + 1):` |
| 4 | n ≤ high? | 3: `for n in range(low, high + 1):` |
| 5 | n < 2? | 4: `if n < 2:` |
| 6 | prime = True d = 2 | 6: `prime = True`; 7: `d = 2` |
| 7 | d × d ≤ n? | 8: `while d * d <= n:` |
| 8 | n % d == 0? | 9: `if n % d == 0:` |
| 9 | prime = False | 10: `prime = False` |
| 10 | d = d + 1 | 12: `d = d + 1` |
| 11 | prime? | 13: `if prime:` |
| 12 | Print n, then a space | 14: `print(n, end=" ")` |
| 13 | n = n + 1 | 3: `for n in range(low, high + 1):` |
| 14 | Print: end the line | 15: `print()` |

*The screen for 10, 30:*

```text
From: 10
To: 30
11 13 17 19 23 29
```

**Answer.** prime.py inside a loop: the break leaves only the inner while.

*Other inputs:* 1, 10 → `2 3 5 7 `; 24, 28 → nothing printed.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: The primes between two numbers".*

### Online 10.9: FizzBuzz {#m-fizzbuzz}

*Online program.* For 1 to 15 print "Fizz" for multiples of 3, "Buzz" for multiples of 5, "FizzBuzz" for multiples of both, and the number otherwise.

![Flowchart of Online 10.9: FizzBuzz: its path in orange](../../assets/images/ch10/c10-web-m-fizzbuzz-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for n in range(1, 16):
 2      if n % 15 == 0:
 3          print("FizzBuzz")
 4      elif n % 3 == 0:
 5          print("Fizz")
 6      elif n % 5 == 0:
 7          print("Buzz")
 8      else:
 9          print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 1 | 1: `for n in range(1, 16):` |
| 3 | n ≤ 15? | 1: `for n in range(1, 16):` |
| 4 | n % 15 == 0? | 2: `if n % 15 == 0:` |
| 5 | Print "FizzBuzz" | 3: `print("FizzBuzz")` |
| 6 | n % 3 == 0? | 4: `elif n % 3 == 0:` |
| 7 | Print "Fizz" | 5: `print("Fizz")` |
| 8 | n % 5 == 0? | 6: `elif n % 5 == 0:` |
| 9 | Print "Buzz" | 7: `print("Buzz")` |
| 10 | Print n | 9: `print(n)` |
| 11 | n = n + 1 | 1: `for n in range(1, 16):` |

*The screen:*

```text
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

**Answer.** n % 15 must come first: 15 is also divisible by 3.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: FizzBuzz".*

### Online 10.9: Handshakes: everyone shakes hands with everyone once {#m-handshakes}

*Online program.* Each of n people shakes hands once with every other person. Count the handshakes with two loops.

![Flowchart of Online 10.9: Handshakes: everyone shakes hands with everyone once: the path of 4 in orange](../../assets/images/ch10/c10-web-m-handshakes-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("People: "))
 2  count = 0
 3  for a in range(1, n + 1):
 4      for b in range(a + 1, n + 1):
 5          count = count + 1
 6  print("Handshakes:", count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("People: "))` |
| 3 | count = 0 | 2: `count = 0` |
| 4 | a = 1 | 3: `for a in range(1, n + 1):` |
| 5 | a ≤ n? | 3: `for a in range(1, n + 1):` |
| 6 | b = a + 1 | 4: `for b in range(a + 1, n + 1):` |
| 7 | b ≤ n? | 4: `for b in range(a + 1, n + 1):` |
| 8 | count = count + 1 | 5: `count = count + 1` |
| 9 | b = b + 1 | 4: `for b in range(a + 1, n + 1):` |
| 10 | a = a + 1 | 3: `for a in range(1, n + 1):` |
| 11 | Print "Handshakes:", count | 6: `print("Handshakes:", count)` |

*The screen for 4:*

```text
People: 4
Handshakes: 6
```

**Answer.** The inner loop starts at a + 1, so no pair is counted twice.

*Other inputs:* 2 → `Handshakes: 1`; 1 → `Handshakes: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: Handshakes: everyone shakes hands with everyone once".*

### Online 10.9: Buy 8, get 1 free {#m-buy8}

*Online program.* The store gives every ninth item free ("buy 8, get 1 free"). Read the number of items and the price of one; print the free items and the amount to pay.

![Flowchart of Online 10.9: Buy 8, get 1 free: the path of 20, 499 in orange](../../assets/images/ch10/c10-web-m-buy8-path.png){ width="480" }

*The orange path is the run with the input 20, 499.*

```text
 1  items = int(input("Items: "))
 2  price = float(input("Price of one: "))
 3  free = 0
 4  count = 0
 5  for i in range(1, items + 1):
 6      count = count + 1
 7      if count == 9:
 8          free = free + 1
 9          count = 0
10  print("Free items:", free)
11  print("To pay:", (items - free) * price)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items, price | 1: `items = int(input("Items: "))`; 2: `price = float(input("Price of one: "))` |
| 3 | free = 0 count = 0 | 3: `free = 0`; 4: `count = 0` |
| 4 | i = 1 | 5: `for i in range(1, items + 1):` |
| 5 | i ≤ items? | 5: `for i in range(1, items + 1):` |
| 6 | count = count + 1 | 6: `count = count + 1` |
| 7 | count == 9? | 7: `if count == 9:` |
| 8 | free = free + 1 count = 0 | 8: `free = free + 1`; 9: `count = 0` |
| 9 | i = i + 1 | 5: `for i in range(1, items + 1):` |
| 10 | Print "Free items:", free | 10: `print("Free items:", free)` |
| 11 | Print "To pay:", (items - free) × price | 11: `print("To pay:", (items - free) * price)` |

*The screen for 20, 499:*

```text
Items: 20
Price of one: 499
Free items: 2
To pay: 8982.0
```

**Answer.** Every ninth item is free: count goes back to 0 after it.

*Other inputs:* 8, 100 → `Free items: 0` / `To pay: 800.0`; 9, 100 → `Free items: 1` / `To pay: 800.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: Buy 8, get 1 free".*

### Online 10.9: The sum 1/2 + 2/3 + … + n/(n + 1) {#m-fracsum}

*Online program.* Read n and print 1/2 + 2/3 + 3/4 + … + n/(n + 1).

![Flowchart of Online 10.9: The sum 1/2 + 2/3 + … + n/(n + 1): the path of 3 in orange](../../assets/images/ch10/c10-web-m-fracsum-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      total = total + i / (i + 1)
 5  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | total = total + i / (i + 1) | 4: `total = total + i / (i + 1)` |
| 7 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 8 | Print "Sum:", total | 5: `print("Sum:", total)` |

*The screen for 3:*

```text
n: 3
Sum: 1.9166666666666665
```

**Answer.** 

*Other inputs:* 1 → `Sum: 0.5`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: The sum 1/2 + 2/3 + … + n/(n + 1)".*

### Online 10.9: The sum of the multiples of 3 or 5 up to n {#m-mult35}

*Online program.* Read n and print the sum of the numbers from 1 to n that are multiples of 3 or of 5.

![Flowchart of Online 10.9: The sum of the multiples of 3 or 5 up to n: the path of 20 in orange](../../assets/images/ch10/c10-web-m-mult35-path.png){ width="480" }

*The orange path is the run with the input 20.*

```text
 1  n = int(input("Up to: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      if i % 3 == 0 or i % 5 == 0:
 5          total = total + i
 6  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Up to: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | i % 3 == 0 or i % 5 == 0? | 4: `if i % 3 == 0 or i % 5 == 0:` |
| 7 | total = total + i | 5: `total = total + i` |
| 8 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 9 | Print "Sum:", total | 6: `print("Sum:", total)` |

*The screen for 20:*

```text
Up to: 20
Sum: 98
```

**Answer.** 15 is a multiple of both: or counts it once.

*Other inputs:* 5 → `Sum: 8`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: The sum of the multiples of 3 or 5 up to n".*

### Online 10.9: Challenge: the hailstone sequence {#m-hailstone}

*Online program.* Read a whole number. While it is not 1: halve it if it is even, otherwise make it 3 × n + 1; print every number and count the steps.

![Flowchart of Online 10.9: Challenge: the hailstone sequence: the path of 6 in orange](../../assets/images/ch10/c10-web-m-hailstone-path.png){ width="480" }

*The orange path is the run with the input 6.*

```text
 1  n = int(input("Start: "))
 2  steps = 0
 3  while n != 1:
 4      print(n, end=" ")
 5      if n % 2 == 0:
 6          n = n // 2
 7      else:
 8          n = 3 * n + 1
 9      steps = steps + 1
10  print(n)
11  print("Steps:", steps)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Start: "))` |
| 3 | steps = 0 | 2: `steps = 0` |
| 4 | n ≠ 1? | 3: `while n != 1:` |
| 5 | Print n, then a space | 4: `print(n, end=" ")` |
| 6 | n % 2 == 0? | 5: `if n % 2 == 0:` |
| 7 | n = n // 2 | 6: `n = n // 2` |
| 8 | n = 3 × n + 1 | 8: `n = 3 * n + 1` |
| 9 | steps = steps + 1 | 9: `steps = steps + 1` |
| 10 | Print n | 10: `print(n)` |
| 11 | Print "Steps:", steps | 11: `print("Steps:", steps)` |

*The screen for 6:*

```text
Start: 6
6 3 10 5 16 8 4 2 1
Steps: 8
```

**Answer.** Nobody has proved that every start reaches 1: try 27.

*Other inputs:* 27 → `27 82 41 124 62 31 94 47 142 71 214 107 322 161 484 242 121 364 182 91 274 137 412 206 103 310 155 466 233 700 350 175 526 263 790 395 1186 593 1780 890 445 1336 668 334 167 502 251 754 377 1132 566 283 850 425 1276 638 319 958 479 1438 719 2158 1079 3238 1619 4858 2429 7288 3644 1822 911 2734 1367 4102 2051 6154 3077 9232 4616 2308 1154 577 1732 866 433 1300 650 325 976 488 244 122 61 184 92 46 23 70 35 106 53 160 80 40 20 10 5 16 8 4 2 1` / `Steps: 111`; 1 → `1` / `Steps: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Online 10.9: Challenge: the hailstone sequence".*

### All the Armstrong numbers below 1000

armstrong.py tests one number; put it inside a `for` loop to test them all. Every one-digit number is an Armstrong number (n¹ = n).

```python
for n in range(1, 1000):
    k = len(str(n))
    total = 0
    m = n
    while m > 0:
        total = total + (m % 10) ** k
        m = m // 10
    if total == n:
        print(n, end=" ")
print()
```

```text
1 2 3 4 5 6 7 8 9 153 370 371 407
```

## The flowcharts of this section's programs

Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section 10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

### series2.py (10.9): two more series {#series2}

*In the book: section 10.9, Program 1.* Read x and n and print the sums of the two series 1 − x + x² − … (n + 1 terms) and x + x²/2! + … + xⁿ/n!.

![Flowchart of series2.py (10.9): two more series: the path of 2, 4 in orange](../../assets/images/ch10/c10-web-series2-path.png){ width="480" }

*The orange path is the run with the input 2, 4.*

```text
 1  x = int(input("x: "))
 2  n = int(input("n: "))
 3  s1 = 0
 4  term = 1
 5  for i in range(n + 1):
 6      s1 = s1 + term
 7      term = -term * x
 8  s2 = 0
 9  term = 1
10  for i in range(1, n + 1):
11      term = term * x / i
12      s2 = s2 + term
13  print("1 - x + x^2 ... :", s1)
14  print("x + x^2/2! ... :", s2)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x, n | 1: `x = int(input("x: "))`; 2: `n = int(input("n: "))` |
| 3 | s1 = 0 term = 1 | 3: `s1 = 0`; 4: `term = 1` |
| 4 | i = 0 | 5: `for i in range(n + 1):` |
| 5 | i ≤ n? | 5: `for i in range(n + 1):` |
| 6 | s1 = s1 + term term = -term × x | 6: `s1 = s1 + term`; 7: `term = -term * x` |
| 7 | i = i + 1 | 5: `for i in range(n + 1):` |
| 8 | s2 = 0 term = 1 | 8: `s2 = 0`; 9: `term = 1` |
| 9 | i = 1 | 10: `for i in range(1, n + 1):` |
| 10 | i ≤ n? | 10: `for i in range(1, n + 1):` |
| 11 | term = term × x / i s2 = s2 + term | 11: `term = term * x / i`; 12: `s2 = s2 + term` |
| 12 | i = i + 1 | 10: `for i in range(1, n + 1):` |
| 13 | Print "1 - x + x^2 ... :", s1 | 13: `print("1 - x + x^2 ... :", s1)` |
| 14 | Print "x + x^2/2! ... :", s2 | 14: `print("x + x^2/2! ... :", s2)` |

*The screen for 2, 4:*

```text
x: 2
n: 4
1 - x + x^2 ... : 11
x + x^2/2! ... : 6.0
```

**Answer.** See the book for the explanation.

*Other inputs:* 1, 1 → `1 - x + x^2 ... : 0` / `x + x^2/2! ... : 1.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "series2.py (10.9): two more series".*

### fibonacci.py (10.9): Fibonacci terms {#fibonacci}

*In the book: section 10.9, Program 2.* Read n and print the first n terms of 0, 1, 1, 2, 3, 5, 8, …, where each term is the sum of the two before it.

![Flowchart of fibonacci.py (10.9): Fibonacci terms: the path of 10 in orange](../../assets/images/ch10/c10-web-fibonacci-path.png){ width="480" }

*The orange path is the run with the input 10.*

```text
 1  n = int(input("Terms: "))
 2  a, b = 0, 1
 3  for i in range(n):
 4      print(a, end=" ")
 5      a, b = b, a + b
 6  print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Terms: "))` |
| 3 | a, b = 0, 1 | 2: `a, b = 0, 1` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Print a, then a space | 4: `print(a, end=" ")` |
| 7 | a, b = b, a + b | 5: `a, b = b, a + b` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Print: end the line | 6: `print()` |

*The screen for 10:*

```text
Terms: 10
0 1 1 2 3 5 8 13 21 34
```

**Answer.** a and b move one step along the series at every iteration.

*Other inputs:* 1 → `0 `; 2 → `0 1 `.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "fibonacci.py (10.9): Fibonacci terms".*

### prime.py (10.9): prime or composite {#prime}

*In the book: section 10.9, Program 3.* Read a whole number and say whether it is prime, composite or neither (0 and 1).

![Flowchart of prime.py (10.9): prime or composite: the path of 91 in orange](../../assets/images/ch10/c10-web-prime-path.png){ width="480" }

*The orange path is the run with the input 91.*

```text
 1  n = int(input("Number: "))
 2  if n < 2:
 3      print(n, "is neither")
 4  else:
 5      prime = True
 6      d = 2
 7      while d * d <= n:
 8          if n % d == 0:
 9              prime = False
10              break
11          d = d + 1
12      if prime:
13          print(n, "is prime")
14      else:
15          print(n, "is composite")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | n < 2? | 2: `if n < 2:` |
| 4 | Print n, "is neither" | 3: `print(n, "is neither")` |
| 5 | prime = True d = 2 | 5: `prime = True`; 6: `d = 2` |
| 6 | d × d ≤ n? | 7: `while d * d <= n:` |
| 7 | n % d == 0? | 8: `if n % d == 0:` |
| 8 | prime = False | 9: `prime = False` |
| 9 | d = d + 1 | 11: `d = d + 1` |
| 10 | prime? | 12: `if prime:` |
| 11 | Print n, "is prime" | 13: `print(n, "is prime")` |
| 12 | Print n, "is composite" | 15: `print(n, "is composite")` |

*The screen for 91:*

```text
Number: 91
91 is composite
```

**Answer.** The `while` tries the divisors 2, 3, … while d × d ≤ n; the `break` leaves at the first divisor found.

*Other inputs:* 97 → `97 is prime`; 2 → `2 is prime`; 1 → `1 is neither`; 0 → `0 is neither`; 4 → `4 is composite`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "prime.py (10.9): prime or composite".*

### digits.py (10.9): the digits of a number {#digits}

*In the book: section 10.9, Program 4.* Read a positive whole number; print the sum of its digits, the number reversed, and whether it is a palindrome.

![Flowchart of digits.py (10.9): the digits of a number: the path of 4721 in orange](../../assets/images/ch10/c10-web-digits-path.png){ width="480" }

*The orange path is the run with the input 4721.*

```text
 1  n = int(input("Number: "))
 2  total = 0
 3  rev = 0
 4  m = n
 5  while m > 0:
 6      d = m % 10
 7      total = total + d
 8      rev = rev * 10 + d
 9      m = m // 10
10  print("Sum of digits:", total)
11  print("Reversed:", rev)
12  print("Palindrome:", rev == n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | total = 0 rev = 0 m = n | 2: `total = 0`; 3: `rev = 0`; 4: `m = n` |
| 4 | m > 0? | 5: `while m > 0:` |
| 5 | d = m % 10 total = total + d rev = rev × 10 + d | 6: `d = m % 10`; 7: `total = total + d`; 8: `rev = rev * 10 + d` |
| 6 | m = m // 10 | 9: `m = m // 10` |
| 7 | Print "Sum of digits:", total | 10: `print("Sum of digits:", total)` |
| 8 | Print "Reversed:", rev | 11: `print("Reversed:", rev)` |
| 9 | Print "Palindrome:", rev == n | 12: `print("Palindrome:", rev == n)` |

*The screen for 4721:*

```text
Number: 4721
Sum of digits: 14
Reversed: 1274
Palindrome: False
```

**Answer.** `m % 10` is the last digit and `m // 10` drops it; three accumulators grow at each iteration.

*Other inputs:* 12321 → `Sum of digits: 9` / `Reversed: 12321` / `Palindrome: True`; 7 → `Sum of digits: 7` / `Reversed: 7` / `Palindrome: True`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "digits.py (10.9): the digits of a number".*

### armstrong.py (10.9): an Armstrong number {#armstrong}

*In the book: section 10.9, Program 5.* Read a number and print True if it is an Armstrong number (equal to the sum of its digits, each raised to the number of digits).

![Flowchart of armstrong.py (10.9): an Armstrong number: the path of 371 in orange](../../assets/images/ch10/c10-web-armstrong-path.png){ width="480" }

*The orange path is the run with the input 371.*

```text
 1  n = int(input("Number: "))
 2  k = len(str(n))
 3  total = 0
 4  m = n
 5  while m > 0:
 6      total = total + (m % 10) ** k
 7      m = m // 10
 8  print(n == total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | k = len(str(n)) total = 0 m = n | 2: `k = len(str(n))`; 3: `total = 0`; 4: `m = n` |
| 4 | m > 0? | 5: `while m > 0:` |
| 5 | total = total + (m % 10) ** k m = m // 10 | 6: `total = total + (m % 10) ** k`; 7: `m = m // 10` |
| 6 | Print n == total | 8: `print(n == total)` |

*The screen for 371:*

```text
Number: 371
True
```

**Answer.** See the book for the explanation.

*Other inputs:* 370 → `True`; 153 → `True`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "armstrong.py (10.9): an Armstrong number".*

### perfect.py (10.9): a perfect number {#perfect}

*In the book: section 10.9, Program 5.* Read a number and print True if it is a perfect number (equal to the sum of its factors below it).

![Flowchart of perfect.py (10.9): a perfect number: the path of 28 in orange](../../assets/images/ch10/c10-web-perfect-path.png){ width="480" }

*The orange path is the run with the input 28.*

```text
 1  n = int(input("Number: "))
 2  total = 0
 3  for d in range(1, n):
 4      if n % d == 0:
 5          total = total + d
 6  print(n == total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | d = 1 | 3: `for d in range(1, n):` |
| 5 | d < n? | 3: `for d in range(1, n):` |
| 6 | n % d == 0? | 4: `if n % d == 0:` |
| 7 | total = total + d | 5: `total = total + d` |
| 8 | d = d + 1 | 3: `for d in range(1, n):` |
| 9 | Print n == total | 6: `print(n == total)` |

*The screen for 28:*

```text
Number: 28
True
```

**Answer.** See the book for the explanation.

*Other inputs:* 12 → `False`; 6 → `True`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "perfect.py (10.9): a perfect number".*


---

*Every output on this page was made by running Python 3.12.7.*
