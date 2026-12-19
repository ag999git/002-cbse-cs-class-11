# Practice: the flowcharts of the programs

*Chapter 6 · Practice. The book prints every program of the chapter with its line numbers. This page draws each one as a flowchart whose boxes carry the same line numbers, and says line by line what Python did.*

*Explained.* **The programs of Chapter 6 have no decisions and no loops, so each flowchart is one straight column: Python runs the lines one after another, from the first to the last.** One box is one statement; a statement written over several lines is one box. A comment line has no box, because Python skips it. An output box (a slanted box) is a `print()`; every other statement is a process box (a rectangle). Decisions (Chapter 9) and loops (Chapter 10) bring the diamonds and the arrows back.

**When a program has an error,** the orange boxes are those Python ran, and the last orange box is the line where it stopped; the grey boxes never ran. A `SyntaxError` is found before anything runs, so only the box with the mistake is orange. Every result on this page was made by running the program in Python 3.12, and every output and error is the same as the book's.

## Section 6.3 Your first program and the two modes

### hello.py, with two more lines { #p01 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print("Hello, world!")
print("Welcome to Python")
7 + 5
print(7 + 5)
```

**Output:**

```text
Hello, world!
Welcome to Python
12
```

</div>
<div markdown>

![The flowchart of hello.py, with two more lines](../../assets/images/ch06/flow/c06-prog-01.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print("Hello, world!")` | Prints `Hello, world!` |
| 2 | `print("Welcome to Python")` | Prints `Welcome to Python` |
| 3 | `7 + 5` | Python works out the value and shows nothing: a script shows a value only with `print()` |
| 4 | `print(7 + 5)` | Prints `12` |

### oops.py { #p02 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print("Hello"
```

**Python says:**

```text
SyntaxError: '(' was never closed
```

</div>
<div markdown>

![The flowchart of oops.py](../../assets/images/ch06/flow/c06-prog-02.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print("Hello"` | **Python finds the mistake here, before it runs any line:** `SyntaxError: '(' was never closed` |

### A statement over two lines { #p03 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
total = (90 + 85 + 78
         + 92 + 88)
print("Total marks:", total)
```

**Output:**

```text
Total marks: 433
```

</div>
<div markdown>

![The flowchart of A statement over two lines](../../assets/images/ch06/flow/c06-prog-03.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1–2 | `total = (90 + 85 + 78 + 92 + 88)` | `total` is tied to `433` (int) |
| 3 | `print("Total marks:", total)` | Prints `Total marks: 433` |

## Section 6.4 Python's alphabet: the character set and tokens

### Code copied from a chat app { #p04 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(“Hello”)
```

**Python says:**

```text
SyntaxError: invalid character '“' (U+201C)
```

</div>
<div markdown>

![The flowchart of Code copied from a chat app](../../assets/images/ch06/flow/c06-prog-04.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(“Hello”)` | **Python finds the mistake here, before it runs any line:** `SyntaxError: invalid character '“' (U+201C)` |

## Section 6.5 Keywords and identifiers

### Python lists its own keywords { #p05 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
import keyword
print(len(keyword.kwlist))
print(keyword.kwlist)
```

**Output:**

```text
35
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
```

</div>
<div markdown>

![The flowchart of Python lists its own keywords](../../assets/images/ch06/flow/c06-prog-05.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `import keyword` | Loads the module, so its names can be used |
| 2 | `print(len(keyword.kwlist))` | Prints `35` |
| 3 | `print(keyword.kwlist)` | Prints `['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']` |

### Capital and small letters { #p06 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
marks = 90
Marks = 40
print(marks, Marks)
```

**Output:**

```text
90 40
```

</div>
<div markdown>

![The flowchart of Capital and small letters](../../assets/images/ch06/flow/c06-prog-06.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `marks = 90` | `marks` is tied to `90` (int) |
| 2 | `Marks = 40` | `Marks` is tied to `40` (int) |
| 3 | `print(marks, Marks)` | Prints `90 40` |

### Using a keyword as a name { #p07 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
class = "XI-A"
print(class)
```

**Python says:**

```text
SyntaxError: invalid syntax
```

</div>
<div markdown>

![The flowchart of Using a keyword as a name](../../assets/images/ch06/flow/c06-prog-07.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `class = "XI-A"` | **Python finds the mistake here, before it runs any line:** `SyntaxError: invalid syntax` |
| 2 | `print(class)` | Never runs: Python ran no line of the program. |

## Section 6.6 Literals, operators and punctuators

### A name and a string that look alike { #p08 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
price = 20
print(price * 2)
print("price" * 2)
```

**Output:**

```text
40
priceprice
```

</div>
<div markdown>

![The flowchart of A name and a string that look alike](../../assets/images/ch06/flow/c06-prog-08.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `price = 20` | `price` is tied to `20` (int) |
| 2 | `print(price * 2)` | Prints `40` |
| 3 | `print("price" * 2)` | Prints `priceprice` |

### Literals up close { #p09 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(0b101, 0o17, 0x1F)  # 5 15 31
print(2.5e3, 1.5E-2)  # 2500.0 0.015
x = 1,234
print(x)  # (1, 234)
print(1_000_000)  # 1000000
```

**Output:**

```text
5 15 31
2500.0 0.015
(1, 234)
1000000
```

</div>
<div markdown>

![The flowchart of Literals up close](../../assets/images/ch06/flow/c06-prog-09.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(0b101, 0o17, 0x1F)` | Prints `5 15 31` |
| 2 | `print(2.5e3, 1.5E-2)` | Prints `2500.0 0.015` |
| 3 | `x = 1,234` | `x` is tied to `(1, 234)` (tuple) |
| 4 | `print(x)` | Prints `(1, 234)` |
| 5 | `print(1_000_000)` | Prints `1000000` |

### Not an octal digit { #p10 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
n = 0o28
```

**Python says:**

```text
SyntaxError: invalid digit '8' in octal literal
```

</div>
<div markdown>

![The flowchart of Not an octal digit](../../assets/images/ch06/flow/c06-prog-10.png){ width="431" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `n = 0o28` | **Python finds the mistake here, before it runs any line:** `SyntaxError: invalid digit '8' in octal literal` |

## Section 6.7 Variables, L-value and R-value

### Four lines, one at a time { #p11 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
marks = 92
score = marks
marks = "Ninety two"
print(score, marks)
```

**Output:**

```text
92 Ninety two
```

</div>
<div markdown>

![The flowchart of Four lines, one at a time](../../assets/images/ch06/flow/c06-prog-11.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `marks = 92` | `marks` is tied to `92` (int) |
| 2 | `score = marks` | `score` is tied to `92` (int) |
| 3 | `marks = "Ninety two"` | `marks` is tied to `'Ninety two'` (str) |
| 4 | `print(score, marks)` | Prints `92 Ninety two` |

### A name with no object { #p12 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
marks = 92
print(marks + bonus)
```

**Python says:**

```text
NameError: name 'bonus' is not defined
```

</div>
<div markdown>

![The flowchart of A name with no object](../../assets/images/ch06/flow/c06-prog-12.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `marks = 92` | `marks` is tied to `92` (int) |
| 2 | `print(marks + bonus)` | **Python stops here:** `NameError: name 'bonus' is not defined` |

### Python refuses to mix a string and a number { #p13 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print("5" + 3)
```

**Python says:**

```text
TypeError: can only concatenate str (not "int") to str
```

</div>
<div markdown>

![The flowchart of Python refuses to mix a string and a number](../../assets/images/ch06/flow/c06-prog-13.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print("5" + 3)` | **Python stops here:** `TypeError: can only concatenate str (not "int") to str` |

### A literal cannot be an L-value { #p14 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x = 10
5 = x
```

**Python says:**

```text
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

</div>
<div markdown>

![The flowchart of A literal cannot be an L-value](../../assets/images/ch06/flow/c06-prog-14.png){ width="431" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x = 10` | Never runs: Python ran no line of the program. |
| 2 | `5 = x` | **Python finds the mistake here, before it runs any line:** `SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?` |

### Several names in one line { #p15 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = b = c = 0            # one value, three names
x, y = 5, 7              # two names, two values, in order
x, y = y, x              # swap: right side first, then tie
print(a, b, c)  # 0 0 0
print(x, y)  # 7 5
```

**Output:**

```text
0 0 0
7 5
```

</div>
<div markdown>

![The flowchart of Several names in one line](../../assets/images/ch06/flow/c06-prog-15.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = b = c = 0` | `a` is tied to `0` (int); `b` is tied to `0` (int); `c` is tied to `0` (int) |
| 2 | `x, y = 5, 7` | `x` is tied to `5` (int); `y` is tied to `7` (int) |
| 3 | `x, y = y, x` | `x` is tied to `7` (int); `y` is tied to `5` (int) |
| 4 | `print(a, b, c)` | Prints `0 0 0` |
| 5 | `print(x, y)` | Prints `7 5` |

### Right side first { #p16 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x, y = 3, 8
x, y = y, x + 2  # uses the old x (3)
print(x, y)  # 8 5
```

**Output:**

```text
8 5
```

</div>
<div markdown>

![The flowchart of Right side first](../../assets/images/ch06/flow/c06-prog-16.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x, y = 3, 8` | `x` is tied to `3` (int); `y` is tied to `8` (int) |
| 2 | `x, y = y, x + 2` | `x` is tied to `8` (int); `y` is tied to `5` (int) |
| 3 | `print(x, y)` | Prints `8 5` |

### Swap with a third variable { #p17 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x, y = 5, 7
t = x    # save x (third glass)
x = y    # x gets y
y = t    # y gets old x
print(x, y)
```

**Output:**

```text
7 5
```

</div>
<div markdown>

![The flowchart of Swap with a third variable](../../assets/images/ch06/flow/c06-prog-17.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x, y = 5, 7` | `x` is tied to `5` (int); `y` is tied to `7` (int) |
| 2 | `t = x` | `t` is tied to `5` (int) |
| 3 | `x = y` | `x` is tied to `7` (int) |
| 4 | `y = t` | `y` is tied to `5` (int) |
| 5 | `print(x, y)` | Prints `7 5` |

## Section 6.8 Comments

### circle.py { #p18 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
# Area of a circle, with pi taken as 22/7
radius = 7
area = 22 / 7 * radius * radius     # pi r squared
print("Area =", area)
```

**Output:**

```text
Area = 154.0
```

*Line 1: comment, so no box: Python skips it.*

</div>
<div markdown>

![The flowchart of circle.py](../../assets/images/ch06/flow/c06-prog-18.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 2 | `radius = 7` | `radius` is tied to `7` (int) |
| 3 | `area = 22 / 7 * radius * radius` | `area` is tied to `154.0` (float) |
| 4 | `print("Area =", area)` | Prints `Area = 154.0` |

### Way 1: # on every line { #p19 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
# Line 1
# Line 2
# Line 3
print("The # lines were skipped")
```

**Output:**

```text
The # lines were skipped
```

*Lines 1, 2, 3: comments, so no box: Python skips them.*

</div>
<div markdown>

![The flowchart of Way 1: # on every line](../../assets/images/ch06/flow/c06-prog-19.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 4 | `print("The # lines were skipped")` | Prints `The # lines were skipped` |

### Way 2: triple quotes { #p20 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
"""
Line 1
Line 2
Line 3
"""
print("The note was skipped too")
```

**Output:**

```text
The note was skipped too
```

</div>
<div markdown>

![The flowchart of Way 2: triple quotes](../../assets/images/ch06/flow/c06-prog-20.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1–5 | `""" Line 1 Line 2 Line 3 """` | Python makes the string and does nothing with it, so nothing is shown |
| 6 | `print("The note was skipped too")` | Prints `The note was skipped too` |

## The questions at the end of the chapter

### Q7 { #p21 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
city = "Pune"
City = "Agra"
city, City = City, city
print(city, City)
```

**Output:**

```text
Agra Pune
```

</div>
<div markdown>

![The flowchart of Q7](../../assets/images/ch06/flow/c06-prog-21.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `city = "Pune"` | `city` is tied to `'Pune'` (str) |
| 2 | `City = "Agra"` | `City` is tied to `'Agra'` (str) |
| 3 | `city, City = City, city` | `city` is tied to `'Agra'` (str); `City` is tied to `'Pune'` (str) |
| 4 | `print(city, City)` | Prints `Agra Pune` |

### Q8 { #p22 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
Print("Total")
2 = n
total marks = n * 5
```

**Python says:**

```text
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

</div>
<div markdown>

![The flowchart of Q8](../../assets/images/ch06/flow/c06-prog-22.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `Print("Total")` | Never runs: Python ran no line of the program. |
| 2 | `2 = n` | **Python finds the mistake here, before it runs any line:** `SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?` |
| 3 | `total marks = n * 5` | Never runs: Python ran no line of the program. |

### Q10 { #p23 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
n = 25
print(type(n))
n = "twenty-five"
print(type(n))
```

**Output:**

```text
<class 'int'>
<class 'str'>
```

</div>
<div markdown>

![The flowchart of Q10](../../assets/images/ch06/flow/c06-prog-23.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `n = 25` | `n` is tied to `25` (int) |
| 2 | `print(type(n))` | Prints `<class 'int'>` |
| 3 | `n = "twenty-five"` | `n` is tied to `'twenty-five'` (str) |
| 4 | `print(type(n))` | Prints `<class 'str'>` |

### Q11 { #p24 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = 4
a * 3
print(a * 3)
a = a + 1
print(a)
```

**Output:**

```text
12
5
```

</div>
<div markdown>

![The flowchart of Q11](../../assets/images/ch06/flow/c06-prog-24.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = 4` | `a` is tied to `4` (int) |
| 2 | `a * 3` | Python works out the value and shows nothing: a script shows a value only with `print()` |
| 3 | `print(a * 3)` | Prints `12` |
| 4 | `a = a + 1` | `a` is tied to `5` (int) |
| 5 | `print(a)` | Prints `5` |

### Q13 { #p25 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a, b = 15, 40
t = a           # (a) with a third variable
a = b
b = t
print(a, b)
a, b = b, a     # (b) without one: swaps them back
print(a, b)
```

**Output:**

```text
40 15
15 40
```

</div>
<div markdown>

![The flowchart of Q13](../../assets/images/ch06/flow/c06-prog-25.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a, b = 15, 40` | `a` is tied to `15` (int); `b` is tied to `40` (int) |
| 2 | `t = a` | `t` is tied to `15` (int) |
| 3 | `a = b` | `a` is tied to `40` (int) |
| 4 | `b = t` | `b` is tied to `15` (int) |
| 5 | `print(a, b)` | Prints `40 15` |
| 6 | `a, b = b, a` | `a` is tied to `15` (int); `b` is tied to `40` (int) |
| 7 | `print(a, b)` | Prints `15 40` |

### Q15 { #p26 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
length, breadth = 120, 75          # (a)
avg = (length + breadth) / 2       # (b)
small = medium = large = 0         # (c)
print(avg)  # 97.5
```

**Output:**

```text
97.5
```

</div>
<div markdown>

![The flowchart of Q15](../../assets/images/ch06/flow/c06-prog-26.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `length, breadth = 120, 75` | `length` is tied to `120` (int); `breadth` is tied to `75` (int) |
| 2 | `avg = (length + breadth) / 2` | `avg` is tied to `97.5` (float) |
| 3 | `small = medium = large = 0` | `small` is tied to `0` (int); `medium` is tied to `0` (int); `large` is tied to `0` (int) |
| 4 | `print(avg)` | Prints `97.5` |

### Q16 (a) { #p27 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
price, qty = 250, 3
qty = qty + 1
print(price * qty)
```

**Output:**

```text
1000
```

</div>
<div markdown>

![The flowchart of Q16 (a)](../../assets/images/ch06/flow/c06-prog-27.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `price, qty = 250, 3` | `price` is tied to `250` (int); `qty` is tied to `3` (int) |
| 2 | `qty = qty + 1` | `qty` is tied to `4` (int) |
| 3 | `print(price * qty)` | Prints `1000` |

### Q16 (b) { #p28 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a, b = 4, 9
a, b = b - a, a
print(a, b)
```

**Output:**

```text
5 4
```

</div>
<div markdown>

![The flowchart of Q16 (b)](../../assets/images/ch06/flow/c06-prog-28.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a, b = 4, 9` | `a` is tied to `4` (int); `b` is tied to `9` (int) |
| 2 | `a, b = b - a, a` | `a` is tied to `5` (int); `b` is tied to `4` (int) |
| 3 | `print(a, b)` | Prints `5 4` |

### Q16 (c) { #p29 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
stock = 40
sold = stock - left
print(sold)
```

**Python says:**

```text
NameError: name 'left' is not defined
```

</div>
<div markdown>

![The flowchart of Q16 (c)](../../assets/images/ch06/flow/c06-prog-29.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `stock = 40` | `stock` is tied to `40` (int) |
| 2 | `sold = stock - left` | **Python stops here:** `NameError: name 'left' is not defined` |
| 3 | `print(sold)` | Never runs: Python stopped at an earlier line. |

### Q20 { #p30 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
length = 10
breadth = 20
area = length * breadth
perimeter = 2 * (length + breadth)
print("Area:", area)
print("Perimeter:", perimeter)
```

**Output:**

```text
Area: 200
Perimeter: 60
```

</div>
<div markdown>

![The flowchart of Q20](../../assets/images/ch06/flow/c06-prog-30.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `length = 10` | `length` is tied to `10` (int) |
| 2 | `breadth = 20` | `breadth` is tied to `20` (int) |
| 3 | `area = length * breadth` | `area` is tied to `200` (int) |
| 4 | `perimeter = 2 * (length + breadth)` | `perimeter` is tied to `60` (int) |
| 5 | `print("Area:", area)` | Prints `Area: 200` |
| 6 | `print("Perimeter:", perimeter)` | Prints `Perimeter: 60` |

### Q28 (a) { #p31 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x = 10
y = x
x = x + 5
print(x, y)
```

**Output:**

```text
15 10
```

</div>
<div markdown>

![The flowchart of Q28 (a)](../../assets/images/ch06/flow/c06-prog-31.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x = 10` | `x` is tied to `10` (int) |
| 2 | `y = x` | `y` is tied to `10` (int) |
| 3 | `x = x + 5` | `x` is tied to `15` (int) |
| 4 | `print(x, y)` | Prints `15 10` |

### Q28 (b) { #p32 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = b = 5
b = b + 1
print(a, b)
```

**Output:**

```text
5 6
```

</div>
<div markdown>

![The flowchart of Q28 (b)](../../assets/images/ch06/flow/c06-prog-32.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = b = 5` | `a` is tied to `5` (int); `b` is tied to `5` (int) |
| 2 | `b = b + 1` | `b` is tied to `6` (int) |
| 3 | `print(a, b)` | Prints `5 6` |

### Q30 { #p33 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
price = 250
qty = 2
Total = price * qty
print("Bill:" Total)
print(total)
```

**Python says:**

```text
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

</div>
<div markdown>

![The flowchart of Q30](../../assets/images/ch06/flow/c06-prog-33.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `price = 250` | Never runs: Python ran no line of the program. |
| 2 | `qty = 2` | Never runs: Python ran no line of the program. |
| 3 | `Total = price * qty` | Never runs: Python ran no line of the program. |
| 4 | `print("Bill:" Total)` | **Python finds the mistake here, before it runs any line:** `SyntaxError: invalid syntax. Perhaps you forgot a comma?` |
| 5 | `print(total)` | Never runs: Python ran no line of the program. |

### Q32 { #p34 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
# GST on one shirt
price = 1200
gst = price * 12 / 100     # 12 per cent
print("GST:", gst)
```

**Output:**

```text
GST: 144.0
```

*Line 1: comment, so no box: Python skips it.*

</div>
<div markdown>

![The flowchart of Q32](../../assets/images/ch06/flow/c06-prog-34.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 2 | `price = 1200` | `price` is tied to `1200` (int) |
| 3 | `gst = price * 12 / 100` | `gst` is tied to `144.0` (float) |
| 4 | `print("GST:", gst)` | Prints `GST: 144.0` |

### Q34 (b) { #p35 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
x, y = 2, 3
x, y = x + y, x * y
print(x, y)
```

**Output:**

```text
5 6
```

</div>
<div markdown>

![The flowchart of Q34 (b)](../../assets/images/ch06/flow/c06-prog-35.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `x, y = 2, 3` | `x` is tied to `2` (int); `y` is tied to `3` (int) |
| 2 | `x, y = x + y, x * y` | `x` is tied to `5` (int); `y` is tied to `6` (int) |
| 3 | `print(x, y)` | Prints `5 6` |
