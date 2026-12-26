# Practice: the flowcharts of the programs

*Chapter 7 · Practice. The book prints every program of the chapter with its line numbers. This page draws each one as a flowchart whose boxes carry the same line numbers, and says line by line what Python did.*

*Explained.* **The programs of Chapter 7 have no decisions and no loops, so each flowchart is one straight column: Python runs the lines one after another, from the first to the last.** One box is one statement; a statement written over several lines is one box. A comment line has no box, because Python skips it. An output box (a slanted box) is a `print()`; every other statement is a process box (a rectangle). Decisions (Chapter 9) and loops (Chapter 10) bring the diamonds and the arrows back.

**When a program has an error,** the orange boxes are those Python ran, and the last orange box is the line where it stopped; the grey boxes never ran. A `SyntaxError` is found before anything runs, so only the box with the mistake is orange. A program that reads with `input()` is run with the values typed in the book, and its output shows them after the prompt, as the screen does. Every result on this page was made by running the program in Python 3.12, and every output and error is the same as the book's.

## Section 7.1 Functions: what they are and how to call one

### Three functions and their return values { #p01 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(type(7.65))  # <class 'float'>
print(abs(-7.5))  # 7.5
print(round(7.65))  # 8
print(round(3.14159, 2))  # 3.14
```

**Output:**

```text
<class 'float'>
7.5
8
3.14
```

</div>
<div markdown>

![The flowchart of Three functions and their return values](../../assets/images/ch07/flow/c07-prog-01.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(type(7.65))` | Prints `<class 'float'>` |
| 2 | `print(abs(-7.5))` | Prints `7.5` |
| 3 | `print(round(7.65))` | Prints `8` |
| 4 | `print(round(3.14159, 2))` | Prints `3.14` |

## Section 7.2 Why data types? A store owner's questions

### The same digits, two kinds of value { #p02 }

```python linenums="1"
print(42 + 3)     # a number plus a number
print(42 * 2)     # a number times a number
print("42" * 2)   # text times a number
print("42" + 3)   # text plus a number
```

**Python says:**

```text
TypeError: can only concatenate str (not "int") to str
```

![The flowchart of The same digits, two kinds of value](../../assets/images/ch07/flow/c07-prog-02.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(42 + 3)` | Prints `45` |
| 2 | `print(42 * 2)` | Prints `84` |
| 3 | `print("42" * 2)` | Prints `4242` |
| 4 | `print("42" + 3)` | **Python stops here:** `TypeError: can only concatenate str (not "int") to str` |

## Section 7.3 Numbers: int, float and complex

### Add 0.1 and 0.2 { #p03 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
```

**Output:**

```text
0.30000000000000004
0.3
```

</div>
<div markdown>

![The flowchart of Add 0.1 and 0.2](../../assets/images/ch07/flow/c07-prog-03.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print(0.1 + 0.2)` | Prints `0.30000000000000004` |
| 2 | `print(round(0.1 + 0.2, 2))` | Prints `0.3` |

## Section 7.5 Collections: a first look at str, list, tuple and dict

### Alice's row as one list { #p04 }

```python linenums="1"
# The whole row as one list, in the order of the table's columns
alice_list = ["Alice", 45, 48250.75, True]
print(alice_list[0])     # position 0: the first item, the name
print(alice_list[1])     # position 1: the second item, the number of sales
print(type(alice_list))
```

**Output:**

```text
Alice
45
<class 'list'>
```

*Line 1: comment, so no box: Python skips it.*

![The flowchart of Alice's row as one list](../../assets/images/ch07/flow/c07-prog-04.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 2 | `alice_list = ["Alice", 45, 48250.75, True]` | `alice_list` is tied to `['Alice', 45, 48250.75, True]` (list) |
| 3 | `print(alice_list[0])` | Prints `Alice` |
| 4 | `print(alice_list[1])` | Prints `45` |
| 5 | `print(type(alice_list))` | Prints `<class 'list'>` |

### Alice's row as a dictionary { #p05 }

```python linenums="1"
# Each value with a key that says what it is
alice_dict = {"name": "Alice", "sales": 45,
              "amount": 48250.75, "full_time": True}
print(alice_dict["sales"])
print(alice_dict["amount"])
print(type(alice_dict))
```

**Output:**

```text
45
48250.75
<class 'dict'>
```

*Line 1: comment, so no box: Python skips it.*

![The flowchart of Alice's row as a dictionary](../../assets/images/ch07/flow/c07-prog-05.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 2–3 | `alice_dict = {"name": "Alice", "sales": 45, "amount": 48250.75, "full_time": True}` | `alice_dict` is tied to `{'name': 'Alice', 'sales': 45, 'amount': 48250.75, 'full_time': True}` (dict) |
| 4 | `print(alice_dict["sales"])` | Prints `45` |
| 5 | `print(alice_dict["amount"])` | Prints `48250.75` |
| 6 | `print(type(alice_dict))` | Prints `<class 'dict'>` |

### A string: one character in each place { #p06 }

```python linenums="1"
name = "Riya"
print(name[0])     # position 0
print(name[3])     # position 3
print(len(name))   # number of characters
```

**Output:**

```text
R
a
4
```

![The flowchart of A string: one character in each place](../../assets/images/ch07/flow/c07-prog-06.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `name = "Riya"` | `name` is tied to `'Riya'` (str) |
| 2 | `print(name[0])` | Prints `R` |
| 3 | `print(name[3])` | Prints `a` |
| 4 | `print(len(name))` | Prints `4` |

### A tuple: written with round brackets, read with square ones { #p07 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
location = (28.61, 77.21)
print(location[0])
print(len(location))
```

**Output:**

```text
28.61
2
```

</div>
<div markdown>

![The flowchart of A tuple: written with round brackets, read with square ones](../../assets/images/ch07/flow/c07-prog-07.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `location = (28.61, 77.21)` | `location` is tied to `(28.61, 77.21)` (tuple) |
| 2 | `print(location[0])` | Prints `28.61` |
| 3 | `print(len(location))` | Prints `2` |

## Section 7.6 Mutable and immutable types

### Two names, then a new value for one of them { #p08 }

```python linenums="1"
sales = 45
last_week = sales     # a second name, the same object
first_id = id(sales)  # the identity of 45
sales = 50            # a new value for sales
print(sales, last_week)
print(id(sales) == first_id, id(last_week) == first_id)
```

**Output:**

```text
50 45
False True
```

![The flowchart of Two names, then a new value for one of them](../../assets/images/ch07/flow/c07-prog-08.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `sales = 45` | `sales` is tied to `45` (int) |
| 2 | `last_week = sales` | `last_week` is tied to `45` (int) |
| 3 | `first_id = id(sales)` | `first_id` is tied to an identity number (int; it differs on every run, so the book never prints it) |
| 4 | `sales = 50` | `sales` is tied to `50` (int) |
| 5 | `print(sales, last_week)` | Prints `50 45` |
| 6 | `print(id(sales) == first_id, id(last_week) == first_id)` | Prints `False True` |

### Change one item: the same list and the same dictionary { #p09 }

```python linenums="1"
alice_list = ["Alice", 45, 48250.75, True]
alice_dict = {"name": "Alice", "sales": 45,
              "amount": 48250.75, "full_time": True}
list_id = id(alice_list)
dict_id = id(alice_dict)
alice_list[3] = False             # Alice becomes part-time
alice_dict["sales"] = 50          # her sales go up to 50
print(alice_list[3], alice_dict["sales"])
print(id(alice_list) == list_id, id(alice_dict) == dict_id)
```

**Output:**

```text
False 50
True True
```

![The flowchart of Change one item: the same list and the same dictionary](../../assets/images/ch07/flow/c07-prog-09.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `alice_list = ["Alice", 45, 48250.75, True]` | `alice_list` is tied to `['Alice', 45, 48250.75, True]` (list) |
| 2–3 | `alice_dict = {"name": "Alice", "sales": 45, "amount": 48250.75, "full_time": True}` | `alice_dict` is tied to `{'name': 'Alice', 'sales': 45, 'amount': 48250.75, 'full_time': True}` (dict) |
| 4 | `list_id = id(alice_list)` | `list_id` is tied to an identity number (int; it differs on every run, so the book never prints it) |
| 5 | `dict_id = id(alice_dict)` | `dict_id` is tied to an identity number (int; it differs on every run, so the book never prints it) |
| 6 | `alice_list[3] = False` | `alice_list` is tied to `['Alice', 45, 48250.75, False]` (list) |
| 7 | `alice_dict["sales"] = 50` | `alice_dict` is tied to `{'name': 'Alice', 'sales': 50, 'amount': 48250.75, 'full_time': True}` (dict) |
| 8 | `print(alice_list[3], alice_dict["sales"])` | Prints `False 50` |
| 9 | `print(id(alice_list) == list_id, id(alice_dict) == dict_id)` | Prints `True True` |

### A string cannot be changed in place { #p10 }

```python linenums="1"
name = "Alice"
name[0] = "a"     # change position 0?
```

**Python says:**

```text
TypeError: 'str' object does not support item assignment
```

![The flowchart of A string cannot be changed in place](../../assets/images/ch07/flow/c07-prog-10.png){ width="431" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `name = "Alice"` | `name` is tied to `'Alice'` (str) |
| 2 | `name[0] = "a"` | **Python stops here:** `TypeError: 'str' object does not support item assignment` |

## Section 7.7 Output: print()

### print() with several values { #p11 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
print("Alice", 45, 48250.75)
print()
print("Total sales:", 45 + 52)
```

**Output:**

```text
Alice 45 48250.75

Total sales: 97
```

</div>
<div markdown>

![The flowchart of print() with several values](../../assets/images/ch07/flow/c07-prog-11.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `print("Alice", 45, 48250.75)` | Prints `Alice 45 48250.75` |
| 2 | `print()` | Prints (an empty line) |
| 3 | `print("Total sales:", 45 + 52)` | Prints `Total sales: 97` |

### What print() returns { #p12 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
result = print("Hi")
print(result)
print(type(result))
```

**Output:**

```text
Hi
None
<class 'NoneType'>
```

</div>
<div markdown>

![The flowchart of What print() returns](../../assets/images/ch07/flow/c07-prog-12.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `result = print("Hi")` | `result` is tied to `None` (NoneType) |
| 2 | `print(result)` | Prints `None` |
| 3 | `print(type(result))` | Prints `<class 'NoneType'>` |

## Section 7.8 Input: input()

### age.py: the user types 16 { #p13 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
age = input("Enter your age: ")
print(age)
print(type(age))
```

**Output:**

```text
Enter your age: 16
16
<class 'str'>
```

</div>
<div markdown>

![The flowchart of age.py: the user types 16](../../assets/images/ch07/flow/c07-prog-13.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `age = input("Enter your age: ")` | `age` is tied to `'16'` (str) |
| 2 | `print(age)` | Prints `16` |
| 3 | `print(type(age))` | Prints `<class 'str'>` |

### The mistake every beginner makes once { #p14 }

```python linenums="1"
age = input("Enter your age: ")
print(age + 1)
```

**Python says:**

```text
TypeError: can only concatenate str (not "int") to str
```

![The flowchart of The mistake every beginner makes once](../../assets/images/ch07/flow/c07-prog-14.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `age = input("Enter your age: ")` | `age` is tied to `'16'` (str) |
| 2 | `print(age + 1)` | **Python stops here:** `TypeError: can only concatenate str (not "int") to str` |

## Section 7.9 Type conversion

### age2.py: read, then convert { #p15 }

```python linenums="1"
text = input("Enter your age: ")   # step 1: read what is typed
age = int(text)                    # step 2: convert it to a number
print("Next year you will be", age + 1)
```

**Output:**

```text
Enter your age: 16
Next year you will be 17
```

![The flowchart of age2.py: read, then convert](../../assets/images/ch07/flow/c07-prog-15.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `text = input("Enter your age: ")` | `text` is tied to `'16'` (str) |
| 2 | `age = int(text)` | `age` is tied to `16` (int) |
| 3 | `print("Next year you will be", age + 1)` | Prints `Next year you will be 17` |

### age3.py: the same two steps in one line { #p16 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
age = int(input("Enter your age: "))
print("Next year you will be", age + 1)
```

**Output:**

```text
Enter your age: 16
Next year you will be 17
```

</div>
<div markdown>

![The flowchart of age3.py: the same two steps in one line](../../assets/images/ch07/flow/c07-prog-16.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `age = int(input("Enter your age: "))` | `age` is tied to `16` (int) |
| 2 | `print("Next year you will be", age + 1)` | Prints `Next year you will be 17` |

### The user types 12.5 where an int is expected { #p17 }

```python linenums="1"
marks = int(input("Enter marks: "))
print(marks)
```

**Python says:**

```text
ValueError: invalid literal for int() with base 10: '12.5'
```

![The flowchart of The user types 12.5 where an int is expected](../../assets/images/ch07/flow/c07-prog-17.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `marks = int(input("Enter marks: "))` | **Python stops here:** `ValueError: invalid literal for int() with base 10: '12.5'` |
| 2 | `print(marks)` | Never runs: Python stopped at an earlier line. |

## The questions at the end of the chapter

### Q9 { #p18 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = input("First: ")
b = float(input("Second: "))
print(a * 2)
print(b * 2)
```

**Output:**

```text
First: 5
Second: 2.5
55
5.0
```

</div>
<div markdown>

![The flowchart of Q9](../../assets/images/ch07/flow/c07-prog-18.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = input("First: ")` | `a` is tied to `'5'` (str) |
| 2 | `b = float(input("Second: "))` | `b` is tied to `2.5` (float) |
| 3 | `print(a * 2)` | Prints `55` |
| 4 | `print(b * 2)` | Prints `5.0` |

### Q13 { #p19 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
a = input("First: ")
b = input("Second: ")
print(a + b)
print(int(a) + int(b))
print(a * 2)
```

**Output:**

```text
First: 7
Second: 3
73
10
77
```

</div>
<div markdown>

![The flowchart of Q13](../../assets/images/ch07/flow/c07-prog-19.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `a = input("First: ")` | `a` is tied to `'7'` (str) |
| 2 | `b = input("Second: ")` | `b` is tied to `'3'` (str) |
| 3 | `print(a + b)` | Prints `73` |
| 4 | `print(int(a) + int(b))` | Prints `10` |
| 5 | `print(a * 2)` | Prints `77` |

### Q15 { #p20 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
staff = ["Carol", 28, 22999.0, False]
info = {"name": "Carol", "sales": 28}
print(staff[1], info["name"])
print(round(48250.75 * 2 / 100, 2))
```

**Output:**

```text
28 Carol
965.01
```

</div>
<div markdown>

![The flowchart of Q15](../../assets/images/ch07/flow/c07-prog-20.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `staff = ["Carol", 28, 22999.0, False]` | `staff` is tied to `['Carol', 28, 22999.0, False]` (list) |
| 2 | `info = {"name": "Carol", "sales": 28}` | `info` is tied to `{'name': 'Carol', 'sales': 28}` (dict) |
| 3 | `print(staff[1], info["name"])` | Prints `28 Carol` |
| 4 | `print(round(48250.75 * 2 / 100, 2))` | Prints `965.01` |

### Q17 One item of the cart changes { #p21 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
cart = ["shirt", "jeans"]
first_id = id(cart)
cart[1] = "belt"
print(cart)  # ['shirt', 'belt']
print(id(cart) == first_id)  # True
```

**Output:**

```text
['shirt', 'belt']
True
```

</div>
<div markdown>

![The flowchart of Q17 One item of the cart changes](../../assets/images/ch07/flow/c07-prog-21.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `cart = ["shirt", "jeans"]` | `cart` is tied to `['shirt', 'jeans']` (list) |
| 2 | `first_id = id(cart)` | `first_id` is tied to an identity number (int; it differs on every run, so the book never prints it) |
| 3 | `cart[1] = "belt"` | `cart` is tied to `['shirt', 'belt']` (list) |
| 4 | `print(cart)` | Prints `['shirt', 'belt']` |
| 5 | `print(id(cart) == first_id)` | Prints `True` |

### Q26 age.py { #p22 }

<div class="grid2" markdown>
<div markdown>

```python linenums="1"
born = int(input("Year of birth: "))
now = int(input("This year: "))
age = now - born
print("Age this year:", age)
```

**Output:**

```text
Year of birth: 2009
This year: 2026
Age this year: 17
```

</div>
<div markdown>

![The flowchart of Q26 age.py](../../assets/images/ch07/flow/c07-prog-22.png){ width="452" }

</div>
</div>

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `born = int(input("Year of birth: "))` | `born` is tied to `2009` (int) |
| 2 | `now = int(input("This year: "))` | `now` is tied to `2026` (int) |
| 3 | `age = now - born` | `age` is tied to `17` (int) |
| 4 | `print("Age this year:", age)` | Prints `Age this year: 17` |

### Q27 { #p23 }

```python linenums="1"
jacket = {"name": "jacket", "size": "L", "price": 1499}
jacket["price"] = 1299
jacket["colour"] = "black"
print(jacket["price"])
print(jacket)
```

**Output:**

```text
1299
{'name': 'jacket', 'size': 'L', 'price': 1299, 'colour': 'black'}
```

![The flowchart of Q27](../../assets/images/ch07/flow/c07-prog-23.png){ width="452" }

| Line | The box | What Python does |
|:-:|---|---|
| 1 | `jacket = {"name": "jacket", "size": "L", "price": 1499}` | `jacket` is tied to `{'name': 'jacket', 'size': 'L', 'price': 1499}` (dict) |
| 2 | `jacket["price"] = 1299` | `jacket` is tied to `{'name': 'jacket', 'size': 'L', 'price': 1299}` (dict) |
| 3 | `jacket["colour"] = "black"` | `jacket` is tied to `{'name': 'jacket', 'size': 'L', 'price': 1299, 'colour': 'black'}` (dict) |
| 4 | `print(jacket["price"])` | Prints `1299` |
| 5 | `print(jacket)` | Prints `{'name': 'jacket', 'size': 'L', 'price': 1299, 'colour': 'black'}` |
