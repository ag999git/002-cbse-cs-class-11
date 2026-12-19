# Practice: the flowcharts of the programs

*Chapter 8 · Practice. The book prints every program of the chapter with its line numbers. This page draws each one as a flowchart whose boxes carry the same line numbers, and says line by line what Python did.*

*Explained.* **The programs of Chapter 8 have no decisions and no loops, so each flowchart is one straight column: Python runs the lines one after another, from the first to the last.** One box is one statement; a statement written over several lines is one box. A comment line has no box, because Python skips it. An output box (a slanted box) is a `print()`; every other statement is a process box (a rectangle). Decisions (Chapter 9) and loops (Chapter 10) bring the diamonds and the arrows back.

**When a program has an error,** the orange boxes are those Python ran, and the last orange box is the line where it stopped; the grey boxes never ran. A `SyntaxError` is found before anything runs, so only the box with the mistake is orange. A program that reads with `input()` is run with the values typed in the book, and its output shows them after the prompt, as the screen does. Every result on this page was made by running the program in Python 3.12, and every output and error is the same as the book's.

## Section 8.2 Arithmetic operators

### The seven operators on 7 and 2 { #p01 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(7 + 2, 7 - 2, 7 * 2)  # 9 5 14
print(7 / 2, 7 // 2, 7 % 2)  # 3.5 3 1
print(7 ** 2, 6 / 2)  # 49 3.0
```

**Output:**

```text
9 5 14
3.5 3 1
49 3.0
```

</div>
<div markdown>

![The flowchart of The seven operators on 7 and 2](../../assets/images/ch08/flow/c08-prog-01.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(7 + 2, 7 - 2, 7 * 2)` | Prints `9 5 14` |
| 2 | `print(7 / 2, 7 // 2, 7 % 2)` | Prints `3.5 3 1` |
| 3 | `print(7 ** 2, 6 / 2)` | Prints `49 3.0` |

### Dividing by zero { #p02 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(7 / 0)
```

**Python says:**

```text
ZeroDivisionError: division by zero
```

</div>
<div markdown>

![The flowchart of Dividing by zero](../../assets/images/ch08/flow/c08-prog-02.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(7 / 0)` | **Python stops here:** `ZeroDivisionError: division by zero` |

### Balls into overs { #p03 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
balls = 29
print(balls // 6)  # 4 (overs)
print(balls % 6)  # 5 (balls)
```

**Output:**

```text
4
5
```

</div>
<div markdown>

![The flowchart of Balls into overs](../../assets/images/ch08/flow/c08-prog-03.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `balls = 29` | `balls` is tied to `29` (int) |
| 2 | `print(balls // 6)` | Prints `4` |
| 3 | `print(balls % 6)` | Prints `5` |

### Floor division with a negative number { #p04 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(-7 // 2, -7 % 2)  # -4 1
print(int(-7 / 2))  # -3
print(7 // -2, 7 % -2)  # -4 -1
print(-7.5 // 2)  # -4.0
```

**Output:**

```text
-4 1
-3
-4 -1
-4.0
```

</div>
<div markdown>

![The flowchart of Floor division with a negative number](../../assets/images/ch08/flow/c08-prog-04.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(-7 // 2, -7 % 2)` | Prints `-4 1` |
| 2 | `print(int(-7 / 2))` | Prints `-3` |
| 3 | `print(7 // -2, 7 % -2)` | Prints `-4 -1` |
| 4 | `print(-7.5 // 2)` | Prints `-4.0` |

## Section 8.3 Relational operators

### Strings, a chain and floats { #p05 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print("apple" < "banana")  # True
print("Zebra" < "apple")  # True
x = 5
print(1 < x < 10)  # True
print(0.1 + 0.2 == 0.3)  # False
```

**Output:**

```text
True
True
True
False
```

</div>
<div markdown>

![The flowchart of Strings, a chain and floats](../../assets/images/ch08/flow/c08-prog-05.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print("apple" < "banana")` | Prints `True` |
| 2 | `print("Zebra" < "apple")` | Prints `True` |
| 3 | `x = 5` | `x` is tied to `5` (int) |
| 4 | `print(1 < x < 10)` | Prints `True` |
| 5 | `print(0.1 + 0.2 == 0.3)` | Prints `False` |

## Section 8.4 Logical operators

### Free delivery { #p06 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
total = 1500
member = False
print(total > 999 and member)  # False
print(total > 999 or member)  # True
print(not member)  # True
```

**Output:**

```text
False
True
True
```

</div>
<div markdown>

![The flowchart of Free delivery](../../assets/images/ch08/flow/c08-prog-06.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `total = 1500` | `total` is tied to `1500` (int) |
| 2 | `member = False` | `member` is tied to `False` (bool) |
| 3 | `print(total > 999 and member)` | Prints `False` |
| 4 | `print(total > 999 or member)` | Prints `True` |
| 5 | `print(not member)` | Prints `True` |

### Never worked out { #p07 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(False and 1 / 0)  # False
print(True or 1 / 0)  # True
```

**Output:**

```text
False
True
```

</div>
<div markdown>

![The flowchart of Never worked out](../../assets/images/ch08/flow/c08-prog-07.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(False and 1 / 0)` | Prints `False` |
| 2 | `print(True or 1 / 0)` | Prints `True` |

### and: the right side is skipped { #p08 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
n = 0
print(n != 0 and 100 / n > 5)  # False
```

**Output:**

```text
False
```

</div>
<div markdown>

![The flowchart of and: the right side is skipped](../../assets/images/ch08/flow/c08-prog-08.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `n = 0` | `n` is tied to `0` (int) |
| 2 | `print(n != 0 and 100 / n > 5)` | Prints `False` |

### or: the right side is skipped { #p09 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
n = 0
print(n == 0 or 100 / n > 5)  # True
```

**Output:**

```text
True
```

</div>
<div markdown>

![The flowchart of or: the right side is skipped](../../assets/images/ch08/flow/c08-prog-09.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `n = 0` | `n` is tied to `0` (int) |
| 2 | `print(n == 0 or 100 / n > 5)` | Prints `True` |

## Section 8.5 Assignment operators

### A running total { #p10 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
total = 0
total += 499  # total → 499
total += 999  # total → 1498
total -= 100  # total → 1398
print(total)  # 1398
```

**Output:**

```text
1398
```

</div>
<div markdown>

![The flowchart of A running total](../../assets/images/ch08/flow/c08-prog-10.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `total = 0` | `total` is tied to `0` (int) |
| 2 | `total += 499` | `total` is tied to `499` (int) |
| 3 | `total += 999` | `total` is tied to `1498` (int) |
| 4 | `total -= 100` | `total` is tied to `1398` (int) |
| 5 | `print(total)` | Prints `1398` |

## Section 8.6 Identity and membership operators

### is and == { #p11 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = [499, 999]
b = a
c = [499, 999]
print(a == c, a is c)  # True False
print(a is b, a is not c)  # True True
```

**Output:**

```text
True False
True True
```

</div>
<div markdown>

![The flowchart of is and ==](../../assets/images/ch08/flow/c08-prog-11.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = [499, 999]` | `a` is tied to `[499, 999]` (list) |
| 2 | `b = a` | `b` is tied to `[499, 999]` (list) |
| 3 | `c = [499, 999]` | `c` is tied to `[499, 999]` (list) |
| 4 | `print(a == c, a is c)` | Prints `True False` |
| 5 | `print(a is b, a is not c)` | Prints `True True` |

### Membership { #p12 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
sizes = ["S", "M", "L"]  # 3 sizes
print("M" in sizes)  # True
print("XL" not in sizes)  # True
print("m" in sizes)  # False
print("ya" in "Riya")  # True
```

**Output:**

```text
True
True
False
True
```

</div>
<div markdown>

![The flowchart of Membership](../../assets/images/ch08/flow/c08-prog-12.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `sizes = ["S", "M", "L"]` | `sizes` is tied to `['S', 'M', 'L']` (list) |
| 2 | `print("M" in sizes)` | Prints `True` |
| 3 | `print("XL" not in sizes)` | Prints `True` |
| 4 | `print("m" in sizes)` | Prints `False` |
| 5 | `print("ya" in "Riya")` | Prints `True` |

## Section 8.7 Precedence and evaluation

### Mixing types { #p13 }

```python linenums="1"
print(3 + 2.5)         # 5.5 (3 becomes 3.0)
print(True + 1)        # 2 (True counts as 1)
print(type(10 * 1.0))  # <class 'float'> (10 becomes 10.0)
```

**Output:**

```text
5.5
2
<class 'float'>
```

![The flowchart of Mixing types](../../assets/images/ch08/flow/c08-prog-13.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(3 + 2.5)` | Prints `5.5` |
| 2 | `print(True + 1)` | Prints `2` |
| 3 | `print(type(10 * 1.0))` | Prints `<class 'float'>` |

### A string and a number { #p14 }

```python linenums="1"
print("5" + 3)
```

**Python says:**

```text
TypeError: can only concatenate str (not "int") to str
```

![The flowchart of A string and a number](../../assets/images/ch08/flow/c08-prog-14.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print("5" + 3)` | **Python stops here:** `TypeError: can only concatenate str (not "int") to str` |

## Section 8.8 Complete programs

### bill.py { #p15 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
price = float(input("Price: "))
qty = int(input("How many: "))
d = float(input("Discount %: "))
gst = float(input("GST %: "))
total = price * qty * (1 - d / 100)
total *= 1 + gst / 100
print("Total:", round(total, 2))
print("Free delivery:", total > 999)
```

**Output:**

```text
Price: 499
How many: 2
Discount %: 10
GST %: 18
Total: 1059.88
Free delivery: True
```

</div>
<div markdown>

![The flowchart of bill.py](../../assets/images/ch08/flow/c08-prog-15.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `price = float(input("Price: "))` | `price` is tied to `499.0` (float) |
| 2 | `qty = int(input("How many: "))` | `qty` is tied to `2` (int) |
| 3 | `d = float(input("Discount %: "))` | `d` is tied to `10.0` (float) |
| 4 | `gst = float(input("GST %: "))` | `gst` is tied to `18.0` (float) |
| 5 | `total = price * qty * (1 - d / 100)` | `total` is tied to `898.2` (float) |
| 6 | `total *= 1 + gst / 100` | `total` is tied to `1059.876` (float) |
| 7 | `print("Total:", round(total, 2))` | Prints `Total: 1059.88` |
| 8 | `print("Free delivery:", total > 999)` | Prints `Free delivery: True` |

### interest.py { #p16 }

```python linenums="1"
p = float(input("Principal: "))
r = float(input("Rate (% per year): "))
t = int(input("Years: "))
si = p * r * t / 100
a = p * (1 + r / 100) ** t
print("Simple interest:", round(si, 2))
print("Compound interest:", round(a - p, 2))
```

**Output:**

```text
Principal: 10000
Rate (% per year): 8
Years: 3
Simple interest: 2400.0
Compound interest: 2597.12
```

![The flowchart of interest.py](../../assets/images/ch08/flow/c08-prog-16.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `p = float(input("Principal: "))` | `p` is tied to `10000.0` (float) |
| 2 | `r = float(input("Rate (% per year): "))` | `r` is tied to `8.0` (float) |
| 3 | `t = int(input("Years: "))` | `t` is tied to `3` (int) |
| 4 | `si = p * r * t / 100` | `si` is tied to `2400.0` (float) |
| 5 | `a = p * (1 + r / 100) ** t` | `a` is tied to `12597.12` (float) |
| 6 | `print("Simple interest:", round(si, 2))` | Prints `Simple interest: 2400.0` |
| 7 | `print("Compound interest:", round(a - p, 2))` | Prints `Compound interest: 2597.12` |

### temperature.py { #p17 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
c = float(input("Temperature in °C: "))
f = c * 9 / 5 + 32
print(c, "°C is", f, "°F")
```

**Output:**

```text
Temperature in °C: 37
37.0 °C is 98.6 °F
```

</div>
<div markdown>

![The flowchart of temperature.py](../../assets/images/ch08/flow/c08-prog-17.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `c = float(input("Temperature in °C: "))` | `c` is tied to `37.0` (float) |
| 2 | `f = c * 9 / 5 + 32` | `f` is tied to `98.6` (float) |
| 3 | `print(c, "°C is", f, "°F")` | Prints `37.0 °C is 98.6 °F` |

### overs.py { #p18 }

```python linenums="1"
total_balls = int(input("Balls: "))
overs = total_balls // 6  # whole overs
left_balls = total_balls % 6  # balls left
print(overs, "overs and", left_balls, "balls")
```

**Output:**

```text
Balls: 125
20 overs and 5 balls
```

![The flowchart of overs.py](../../assets/images/ch08/flow/c08-prog-18.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `total_balls = int(input("Balls: "))` | `total_balls` is tied to `125` (int) |
| 2 | `overs = total_balls // 6` | `overs` is tied to `20` (int) |
| 3 | `left_balls = total_balls % 6` | `left_balls` is tied to `5` (int) |
| 4 | `print(overs, "overs and", left_balls, "balls")` | Prints `20 overs and 5 balls` |

### digits.py { #p19 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
n = int(input("Number: "))
h = n // 100  # hundreds digit
t = n // 10 % 10  # tens digit
u = n % 10  # units digit
print(h, t, u, "sum:", h + t + u)
```

**Output:**

```text
Number: 472
4 7 2 sum: 13
```

</div>
<div markdown>

![The flowchart of digits.py](../../assets/images/ch08/flow/c08-prog-19.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `n = int(input("Number: "))` | `n` is tied to `472` (int) |
| 2 | `h = n // 100` | `h` is tied to `4` (int) |
| 3 | `t = n // 10 % 10` | `t` is tied to `7` (int) |
| 4 | `u = n % 10` | `u` is tied to `2` (int) |
| 5 | `print(h, t, u, "sum:", h + t + u)` | Prints `4 7 2 sum: 13` |

### Swap with a third name { #p20 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a, b = 499, 999
t = a
a = b
b = t
print(a, b)  # 999 499
```

**Output:**

```text
999 499
```

</div>
<div markdown>

![The flowchart of Swap with a third name](../../assets/images/ch08/flow/c08-prog-20.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a, b = 499, 999` | `a` is tied to `499` (int); `b` is tied to `999` (int) |
| 2 | `t = a` | `t` is tied to `499` (int) |
| 3 | `a = b` | `a` is tied to `999` (int) |
| 4 | `b = t` | `b` is tied to `499` (int) |
| 5 | `print(a, b)` | Prints `999 499` |

### swap.py { #p21 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = input("First: ")
b = input("Second: ")
print("Before:", a, b)
a, b = b, a
print("After:", a, b)
```

**Output:**

```text
First: Alice
Second: Bob
Before: Alice Bob
After: Bob Alice
```

</div>
<div markdown>

![The flowchart of swap.py](../../assets/images/ch08/flow/c08-prog-21.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = input("First: ")` | `a` is tied to `'Alice'` (str) |
| 2 | `b = input("Second: ")` | `b` is tied to `'Bob'` (str) |
| 3 | `print("Before:", a, b)` | Prints `Before: Alice Bob` |
| 4 | `a, b = b, a` | `a` is tied to `'Bob'` (str); `b` is tied to `'Alice'` (str) |
| 5 | `print("After:", a, b)` | Prints `After: Bob Alice` |

## The questions at the end of the chapter

### Exam Corner: the sum of two numbers { #p22 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = float(input("Enter number 1: "))
b = float(input("Enter number 2: "))
print("Sum =", a + b)
```

**Output:**

```text
Enter number 1: 12.5
Enter number 2: 7.5
Sum = 20.0
```

</div>
<div markdown>

![The flowchart of Exam Corner: the sum of two numbers](../../assets/images/ch08/flow/c08-prog-22.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = float(input("Enter number 1: "))` | `a` is tied to `12.5` (float) |
| 2 | `b = float(input("Enter number 2: "))` | `b` is tied to `7.5` (float) |
| 3 | `print("Sum =", a + b)` | Prints `Sum = 20.0` |

### Q7 { #p23 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x = 10
x += 5
x //= 4
x **= 2
print(x, x % 4 == 1)
```

**Output:**

```text
9 True
```

</div>
<div markdown>

![The flowchart of Q7](../../assets/images/ch08/flow/c08-prog-23.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x = 10` | `x` is tied to `10` (int) |
| 2 | `x += 5` | `x` is tied to `15` (int) |
| 3 | `x //= 4` | `x` is tied to `3` (int) |
| 4 | `x **= 2` | `x` is tied to `9` (int) |
| 5 | `print(x, x % 4 == 1)` | Prints `9 True` |

### Q8 The line that fails { #p24 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
count = 3
count++
```

**Python says:**

```text
SyntaxError: invalid syntax
```

</div>
<div markdown>

![The flowchart of Q8 The line that fails](../../assets/images/ch08/flow/c08-prog-24.png){ width="431" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `count = 3` | Never runs: Python ran no line of the program. |
| 2 | `count++` | **Python finds the mistake here, before it runs any line:** `SyntaxError: invalid syntax` |

### Q9 { #p25 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = [1, 2]
b = a
c = [1, 2]
print(a == c, a is c)
print("2" in "123", 2 in a)
print(not a is b)
```

**Output:**

```text
True False
True True
False
```

</div>
<div markdown>

![The flowchart of Q9](../../assets/images/ch08/flow/c08-prog-25.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = [1, 2]` | `a` is tied to `[1, 2]` (list) |
| 2 | `b = a` | `b` is tied to `[1, 2]` (list) |
| 3 | `c = [1, 2]` | `c` is tied to `[1, 2]` (list) |
| 4 | `print(a == c, a is c)` | Prints `True False` |
| 5 | `print("2" in "123", 2 in a)` | Prints `True True` |
| 6 | `print(not a is b)` | Prints `False` |

### Q11 { #p26 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
length = float(input("Length: "))
breadth = float(input("Breadth: "))
area = length * breadth
perimeter = 2 * (length + breadth)
print("Area:", area)
print("Perimeter:", perimeter)
```

**Output:**

```text
Length: 12.5
Breadth: 8
Area: 100.0
Perimeter: 41.0
```

</div>
<div markdown>

![The flowchart of Q11](../../assets/images/ch08/flow/c08-prog-26.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `length = float(input("Length: "))` | `length` is tied to `12.5` (float) |
| 2 | `breadth = float(input("Breadth: "))` | `breadth` is tied to `8.0` (float) |
| 3 | `area = length * breadth` | `area` is tied to `100.0` (float) |
| 4 | `perimeter = 2 * (length + breadth)` | `perimeter` is tied to `41.0` (float) |
| 5 | `print("Area:", area)` | Prints `Area: 100.0` |
| 6 | `print("Perimeter:", perimeter)` | Prints `Perimeter: 41.0` |

### Q14 { #p27 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x, y, z = 5, 2, 1
x += y * z
print(x)
x = 5
x **= y + z
print(x)
print(36 // 6 // 2, 6 / (1 + 2))
print(7 != 6 and 9 >= 9)
```

**Output:**

```text
7
125
3 2.0
True
```

</div>
<div markdown>

![The flowchart of Q14](../../assets/images/ch08/flow/c08-prog-27.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x, y, z = 5, 2, 1` | `x` is tied to `5` (int); `y` is tied to `2` (int); `z` is tied to `1` (int) |
| 2 | `x += y * z` | `x` is tied to `7` (int) |
| 3 | `print(x)` | Prints `7` |
| 4 | `x = 5` | `x` is tied to `5` (int) |
| 5 | `x **= y + z` | `x` is tied to `125` (int) |
| 6 | `print(x)` | Prints `125` |
| 7 | `print(36 // 6 // 2, 6 / (1 + 2))` | Prints `3 2.0` |
| 8 | `print(7 != 6 and 9 >= 9)` | Prints `True` |

### Q16 { #p28 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x, y = 4, 8
z = x / y * y
print(z)
```

**Output:**

```text
4.0
```

</div>
<div markdown>

![The flowchart of Q16](../../assets/images/ch08/flow/c08-prog-28.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x, y = 4, 8` | `x` is tied to `4` (int); `y` is tied to `8` (int) |
| 2 | `z = x / y * y` | `z` is tied to `4.0` (float) |
| 3 | `print(z)` | Prints `4.0` |

### Q22 seven.py { #p29 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = int(input("First: "))
b = int(input("Second: "))
print(a + b, a - b, a * b)
print(a / b, a // b, a % b)
print(a ** b)
```

**Output:**

```text
First: 17
Second: 5
22 12 85
3.4 3 2
1419857
```

</div>
<div markdown>

![The flowchart of Q22 seven.py](../../assets/images/ch08/flow/c08-prog-29.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = int(input("First: "))` | `a` is tied to `17` (int) |
| 2 | `b = int(input("Second: "))` | `b` is tied to `5` (int) |
| 3 | `print(a + b, a - b, a * b)` | Prints `22 12 85` |
| 4 | `print(a / b, a // b, a % b)` | Prints `3.4 3 2` |
| 5 | `print(a ** b)` | Prints `1419857` |

### Q23 banner.py { #p30 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
word = input("Word: ")
n = int(input("How many times: "))
print(word * n)
```

**Output:**

```text
Word: SALE
How many times: 3
SALESALESALE
```

</div>
<div markdown>

![The flowchart of Q23 banner.py](../../assets/images/ch08/flow/c08-prog-30.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `word = input("Word: ")` | `word` is tied to `'SALE'` (str) |
| 2 | `n = int(input("How many times: "))` | `n` is tied to `3` (int) |
| 3 | `print(word * n)` | Prints `SALESALESALE` |

### Q24 hundred.py { #p31 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
name = input("Name: ")
age = int(input("Age: "))
year = 2026 + (100 - age)
print(name, "turns 100 in", year)
```

**Output:**

```text
Name: Riya
Age: 16
Riya turns 100 in 2110
```

</div>
<div markdown>

![The flowchart of Q24 hundred.py](../../assets/images/ch08/flow/c08-prog-31.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `name = input("Name: ")` | `name` is tied to `'Riya'` (str) |
| 2 | `age = int(input("Age: "))` | `age` is tied to `16` (int) |
| 3 | `year = 2026 + (100 - age)` | `year` is tied to `2110` (int) |
| 4 | `print(name, "turns 100 in", year)` | Prints `Riya turns 100 in 2110` |

### Q25 reverse.py { #p32 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
n = int(input("Two-digit number: "))
r = n % 10 * 10 + n // 10
print(r)
```

**Output:**

```text
Two-digit number: 25
52
```

</div>
<div markdown>

![The flowchart of Q25 reverse.py](../../assets/images/ch08/flow/c08-prog-32.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `n = int(input("Two-digit number: "))` | `n` is tied to `25` (int) |
| 2 | `r = n % 10 * 10 + n // 10` | `r` is tied to `52` (int) |
| 3 | `print(r)` | Prints `52` |

### Q27 time.py { #p33 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
s = int(input("Seconds: "))
h = s // 3600
m = s % 3600 // 60
s = s % 60
print(h, "h", m, "min", s, "s")
```

**Output:**

```text
Seconds: 4000
1 h 6 min 40 s
```

</div>
<div markdown>

![The flowchart of Q27 time.py](../../assets/images/ch08/flow/c08-prog-33.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `s = int(input("Seconds: "))` | `s` is tied to `4000` (int) |
| 2 | `h = s // 3600` | `h` is tied to `1` (int) |
| 3 | `m = s % 3600 // 60` | `m` is tied to `6` (int) |
| 4 | `s = s % 60` | `s` is tied to `40` (int) |
| 5 | `print(h, "h", m, "min", s, "s")` | Prints `1 h 6 min 40 s` |
