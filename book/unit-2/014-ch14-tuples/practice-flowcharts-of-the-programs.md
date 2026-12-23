# Practice: the flowcharts of the programs

*Chapter 14 · Practice, all sections. Every program of Chapter 14, in the sections and in the questions, with its flowchart, the program matched to the boxes, the screen and what other inputs give.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a tuple is drawn as three boxes: *take the items*, *an item left?*, and *the next item*; a `for` that unpacks each record (`for roll, name, mark in students:`) gives the names their items in the third box; a `for` over `range()` is drawn in its `while` form (Chapter 10). When a program stops with an error, the orange path ends at the box whose line Python could not carry out.

## The programs of the sections

**Sections 14.6 to 14.9.** Their programs are drawn on the page of their section; each link opens the flowchart.

| Program | Where in the book |
|---|---|
| [NCERT's circle program: a function that gives back a tuple](more-14-6-tuple-assignment.md#circle) | Section 14.6 |
| [A loop that unpacks each record (14.7, `report.py`)](more-14-7-nested-tuples.md#report) | Section 14.7 |
| [The mean of each row (14.7, `row_means.py`)](more-14-7-nested-tuples.md#row-means) | Section 14.7 |
| [NCERT's problem 1: user names and domains of e-mail IDs (Q24)](more-14-8-partition.md#email) | Section 14.8 |
| [Maximum, minimum and mean (14.9, `stats.py`)](more-14-9-programs.md#stats) | Section 14.9 |
| [Linear search (14.9, `search.py`)](more-14-9-programs.md#search) | Section 14.9 |
| [The frequency of each item (14.9, `frequency.py`)](more-14-9-programs.md#frequency) | Section 14.9 |
| [Reading values into a tuple (14.9, `read_prices.py`)](more-14-9-programs.md#read-prices) | Section 14.9 |

**The short programs of 14.1 to 14.8.** These programs show one idea each, line after line, mostly without a loop or a decision, so most flowcharts are one straight column; some stop with the error the section is about.

| Program | Where in the book |
|---|---|
| [A placed order (14.1)](#d-placed-order) | Section 14.1 |
| [Changing the price (14.1)](#d-changing-price) | Section 14.1 |
| [tuple() (14.2)](#d-tuple) | Section 14.2 |
| [Commas (14.2)](#d-commas) | Section 14.2 |
| [Positions and slices (14.3)](#d-positions) | Section 14.3 |
| [Position 4 (14.3)](#d-position-4) | Section 14.3 |
| [Operations (14.3)](#d-operations) | Section 14.3 |
| [Three loops (14.3)](#d-three-loops) | Section 14.3 |
| [del sizes (14.4)](#d-del) | Section 14.4 |
| [A new tuple (14.4)](#d-new-tuple) | Section 14.4 |
| [Through a list (14.4)](#d-through-list) | Section 14.4 |
| [By slicing (14.4)](#d-by-slicing) | Section 14.4 |
| [A list inside a tuple (14.4)](#d-list-inside) | Section 14.4 |
| [sorted() (14.5)](#d-sorted) | Section 14.5 |
| [Unpacking a placed order (14.6)](#d-unpack-order) | Section 14.6 |
| [Unpacking a list (14.6)](#d-unpack-list) | Section 14.6 |
| [Expressions on the right (14.6)](#d-right-side) | Section 14.6 |
| [The swap (14.6)](#d-swap) | Section 14.6 |
| [divmod() (14.6)](#d-divmod) | Section 14.6 |
| [Two indices (14.7)](#d-two-indices) | Section 14.7 |
| [partition() (14.8)](#d-partition) | Section 14.8 |
| [Three names (14.8)](#d-three-names) | Section 14.8 |

### A placed order (14.1) {#d-placed-order}

*Section 14.1.* The program *A placed order*, as printed in section 14.1.

![Flowchart of A placed order (14.1): its path in orange](../../assets/images/ch14/c14-web-d-placed-order-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  order = ("ORD-1027", "T-shirt", "M", 2, 499)
 2  print(order[0])  # ORD-1027
 3  print(order[3] * order[4])  # 998
 4  print(len(order))  # 5
 5  print(type(order))  # <class 'tuple'>
 6  print(order)  # ('ORD-1027', 'T-shirt', 'M', 2, 499)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | order = ("ORD-1027", "T-shirt", "M", 2, 499) | 1: `order = ("ORD-1027", "T-shirt", "M", 2, 499)` |
| 3 | Print order[0] | 2: `print(order[0])  # ORD-1027` |
| 4 | Print order[3] × order[4] | 3: `print(order[3] * order[4])  # 998` |
| 5 | Print len(order) | 4: `print(len(order))  # 5` |
| 6 | Print type(order) | 5: `print(type(order))  # <class 'tuple'>` |
| 7 | Print order | 6: `print(order)  # ('ORD-1027', 'T-shirt', 'M', 2, 499)` |

*The screen:*

```text
ORD-1027
998
5
<class 'tuple'>
('ORD-1027', 'T-shirt', 'M', 2, 499)
```

### Changing the price (14.1) {#d-changing-price}

*Section 14.1.* The program *Changing the price*, as printed in section 14.1.

![Flowchart of Changing the price (14.1): its path in orange](../../assets/images/ch14/c14-web-d-changing-price-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 2: Python cannot carry out that line and stops with `TypeError: 'tuple' object does not support item assignment`.*

```text
 1  order = ("ORD-1027", "T-shirt", "M", 2, 499)
 2  order[4] = 399
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | order = ("ORD-1027", "T-shirt", "M", 2, 499) order[4] = 399 | 1: `order = ("ORD-1027", "T-shirt", "M", 2, 499)`; 2: `order[4] = 399` |

*The screen:*

```text
TypeError: 'tuple' object does not support item assignment
```

### tuple() (14.2) {#d-tuple}

*Section 14.2.* The program *tuple()*, as printed in section 14.2.

![Flowchart of tuple() (14.2): its path in orange](../../assets/images/ch14/c14-web-d-tuple-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  print(())  # ()
 2  print(tuple())  # ()
 3  print(tuple("Cap"))  # ('C', 'a', 'p')
 4  print(tuple([499, 1299]))  # (499, 1299)
 5  print(tuple(range(1, 6)))  # (1, 2, 3, 4, 5)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print () | 1: `print(())  # ()` |
| 3 | Print tuple() | 2: `print(tuple())  # ()` |
| 4 | Print tuple("Cap") | 3: `print(tuple("Cap"))  # ('C', 'a', 'p')` |
| 5 | Print tuple([499, 1299]) | 4: `print(tuple([499, 1299]))  # (499, 1299)` |
| 6 | Print tuple(range(1, 6)) | 5: `print(tuple(range(1, 6)))  # (1, 2, 3, 4, 5)` |

*The screen:*

```text
()
()
('C', 'a', 'p')
(499, 1299)
(1, 2, 3, 4, 5)
```

### Commas (14.2) {#d-commas}

*Section 14.2.* The program *Commas*, as printed in section 14.2.

![Flowchart of Commas (14.2): its path in orange](../../assets/images/ch14/c14-web-d-commas-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  seq = 1, 2, 3
 2  print(seq)  # (1, 2, 3)
 3  print(1, 2)  # 1 2
 4  print((1, 2))  # (1, 2)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | seq = 1, 2, 3 | 1: `seq = 1, 2, 3` |
| 3 | Print seq | 2: `print(seq)  # (1, 2, 3)` |
| 4 | Print 1, 2 | 3: `print(1, 2)  # 1 2` |
| 5 | Print (1, 2) | 4: `print((1, 2))  # (1, 2)` |

*The screen:*

```text
(1, 2, 3)
1 2
(1, 2)
```

### Positions and slices (14.3) {#d-positions}

*Section 14.3.* The program *Positions and slices*, as printed in section 14.3.

![Flowchart of Positions and slices (14.3): its path in orange](../../assets/images/ch14/c14-web-d-positions-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sizes = ("S", "M", "L", "XL")
 2  print(sizes[1], sizes[-1])  # M XL
 3  print(sizes[1:3])  # ('M', 'L')
 4  print(sizes[0:1])  # ('S',)
 5  print(sizes[2:])  # ('L', 'XL')
 6  print(sizes[::-1])  # ('XL', 'L', 'M', 'S')
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ("S", "M", "L", "XL") | 1: `sizes = ("S", "M", "L", "XL")` |
| 3 | Print sizes[1], sizes[-1] | 2: `print(sizes[1], sizes[-1])  # M XL` |
| 4 | Print sizes[1:3] | 3: `print(sizes[1:3])  # ('M', 'L')` |
| 5 | Print sizes[0:1] | 4: `print(sizes[0:1])  # ('S',)` |
| 6 | Print sizes[2:] | 5: `print(sizes[2:])  # ('L', 'XL')` |
| 7 | Print sizes[::-1] | 6: `print(sizes[::-1])  # ('XL', 'L', 'M', 'S')` |

*The screen:*

```text
M XL
('M', 'L')
('S',)
('L', 'XL')
('XL', 'L', 'M', 'S')
```

### Position 4 (14.3) {#d-position-4}

*Section 14.3.* The program *Position 4*, as printed in section 14.3.

![Flowchart of Position 4 (14.3): its path in orange](../../assets/images/ch14/c14-web-d-position-4-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `IndexError: tuple index out of range`.*

```text
 1  sizes = ("S", "M", "L", "XL")
 2  print(sizes[4])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ("S", "M", "L", "XL") | 1: `sizes = ("S", "M", "L", "XL")` |
| 3 | Print sizes[4] | 2: `print(sizes[4])` |

*The screen:*

```text
IndexError: tuple index out of range
```

### Operations (14.3) {#d-operations}

*Section 14.3.* The program *Operations*, as printed in section 14.3.

![Flowchart of Operations (14.3): its path in orange](../../assets/images/ch14/c14-web-d-operations-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sizes = ("S", "M", "L", "XL")
 2  print(sizes + ("XXL",))  # ('S', 'M', 'L', 'XL', 'XXL')
 3  print(("S",) * 3)  # ('S', 'S', 'S')
 4  print("M" in sizes)  # True
 5  print("XS" not in sizes)  # True
 6  print(sizes)  # ('S', 'M', 'L', 'XL')
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ("S", "M", "L", "XL") | 1: `sizes = ("S", "M", "L", "XL")` |
| 3 | Print sizes + ("XXL",) | 2: `print(sizes + ("XXL",))  # ('S', 'M', 'L', 'XL', 'XXL')` |
| 4 | Print ("S",) × 3 | 3: `print(("S",) * 3)  # ('S', 'S', 'S')` |
| 5 | Print "M" in sizes | 4: `print("M" in sizes)  # True` |
| 6 | Print "XS" not in sizes | 5: `print("XS" not in sizes)  # True` |
| 7 | Print sizes | 6: `print(sizes)  # ('S', 'M', 'L', 'XL')` |

*The screen:*

```text
('S', 'M', 'L', 'XL', 'XXL')
('S', 'S', 'S')
True
True
('S', 'M', 'L', 'XL')
```

### Three loops (14.3) {#d-three-loops}

*Section 14.3.* The program *Three loops*, as printed in section 14.3.

![Flowchart of Three loops (14.3): its path in orange](../../assets/images/ch14/c14-web-d-three-loops-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sizes = ("S", "M", "L", "XL")
 2  for size in sizes:
 3      print(size, end=" ")
 4  print()
 5  for i in range(len(sizes)):
 6      print(sizes[i], end=" ")
 7  print()
 8  i = 0
 9  while i < len(sizes):
10      print(sizes[i], end=" ")
11      i = i + 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ("S", "M", "L", "XL") | 1: `sizes = ("S", "M", "L", "XL")` |
| 3 | Take the items of sizes | 2: `for size in sizes:` |
| 4 | An item left? | 2: `for size in sizes:` |
| 5 | size = the next item | 2: `for size in sizes:` |
| 6 | Print size, then a space | 3: `print(size, end=" ")` |
| 7 | Print: end the line | 4: `print()` |
| 8 | i = 0 | 5: `for i in range(len(sizes)):` |
| 9 | i < len(sizes)? | 5: `for i in range(len(sizes)):` |
| 10 | Print sizes[i], then a space | 6: `print(sizes[i], end=" ")` |
| 11 | i = i + 1 | 5: `for i in range(len(sizes)):` |
| 12 | Print: end the line | 7: `print()` |
| 13 | i = 0 | 8: `i = 0` |
| 14 | i < len(sizes)? | 9: `while i < len(sizes):` |
| 15 | Print sizes[i], then a space | 10: `print(sizes[i], end=" ")` |
| 16 | i = i + 1 | 11: `i = i + 1` |

*The screen:*

```text
S M L XL 
S M L XL 
S M L XL
```

### del sizes (14.4) {#d-del}

*Section 14.4.* The program *del sizes*, as printed in section 14.4.

![Flowchart of del sizes (14.4): its path in orange](../../assets/images/ch14/c14-web-d-del-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'sizes' is not defined`.*

```text
 1  sizes = ("S", "M", "L", "XL")
 2  del sizes
 3  print(sizes)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ("S", "M", "L", "XL") del sizes | 1: `sizes = ("S", "M", "L", "XL")`; 2: `del sizes` |
| 3 | Print sizes | 3: `print(sizes)` |

*The screen:*

```text
NameError: name 'sizes' is not defined
```

### A new tuple (14.4) {#d-new-tuple}

*Section 14.4.* The program *A new tuple*, as printed in section 14.4.

![Flowchart of A new tuple (14.4): its path in orange](../../assets/images/ch14/c14-web-d-new-tuple-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = (65, 70, 80)
 2  old = marks
 3  marks = marks + (90,)
 4  print(marks)  # (65, 70, 80, 90)
 5  print(old)  # (65, 70, 80)
 6  print(marks is old)  # False
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = (65, 70, 80) old = marks marks = marks + (90,) | 1: `marks = (65, 70, 80)`; 2: `old = marks`; 3: `marks = marks + (90,)` |
| 3 | Print marks | 4: `print(marks)  # (65, 70, 80, 90)` |
| 4 | Print old | 5: `print(old)  # (65, 70, 80)` |
| 5 | Print marks is old | 6: `print(marks is old)  # False` |

*The screen:*

```text
(65, 70, 80, 90)
(65, 70, 80)
False
```

### Through a list (14.4) {#d-through-list}

*Section 14.4.* The program *Through a list*, as printed in section 14.4.

![Flowchart of Through a list (14.4): its path in orange](../../assets/images/ch14/c14-web-d-through-list-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = (65, 70, 80)
 2  temp = list(marks)
 3  temp[-1] = 90
 4  marks = tuple(temp)
 5  print(marks)  # (65, 70, 90)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = (65, 70, 80) temp = list(marks) temp[-1] = 90 | 1: `marks = (65, 70, 80)`; 2: `temp = list(marks)`; 3: `temp[-1] = 90` |
| 3 | marks = tuple(temp) | 4: `marks = tuple(temp)` |
| 4 | Print marks | 5: `print(marks)  # (65, 70, 90)` |

*The screen:*

```text
(65, 70, 90)
```

### By slicing (14.4) {#d-by-slicing}

*Section 14.4.* The program *By slicing*, as printed in section 14.4.

![Flowchart of By slicing (14.4): its path in orange](../../assets/images/ch14/c14-web-d-by-slicing-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = (65, 70, 80)
 2  marks = marks[:-1] + (90,)
 3  print(marks)  # (65, 70, 90)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = (65, 70, 80) marks = marks[:-1] + (90,) | 1: `marks = (65, 70, 80)`; 2: `marks = marks[:-1] + (90,)` |
| 3 | Print marks | 3: `print(marks)  # (65, 70, 90)` |

*The screen:*

```text
(65, 70, 90)
```

### A list inside a tuple (14.4) {#d-list-inside}

*Section 14.4.* The program *A list inside a tuple*, as printed in section 14.4.

![Flowchart of A list inside a tuple (14.4): its path in orange](../../assets/images/ch14/c14-web-d-list-inside-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  item = ("T-shirt", ["S", "M"])
 2  item[1].append("L")
 3  print(item)  # ('T-shirt', ['S', 'M', 'L'])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | item = ("T-shirt", ["S", "M"]) item[1].append("L") | 1: `item = ("T-shirt", ["S", "M"])`; 2: `item[1].append("L")` |
| 3 | Print item | 3: `print(item)  # ('T-shirt', ['S', 'M', 'L'])` |

*The screen:*

```text
('T-shirt', ['S', 'M', 'L'])
```

### sorted() (14.5) {#d-sorted}

*Section 14.5.* The program *sorted()*, as printed in section 14.5.

![Flowchart of sorted() (14.5): its path in orange](../../assets/images/ch14/c14-web-d-sorted-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  T = (10, 12, 43, 39)
 2  print(sorted(T))  # [10, 12, 39, 43]
 3  print(tuple(sorted(T)))  # (10, 12, 39, 43)
 4  print(sorted(T, reverse=True))  # [43, 39, 12, 10]
 5  print(T)  # (10, 12, 43, 39)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = (10, 12, 43, 39) | 1: `T = (10, 12, 43, 39)` |
| 3 | Print sorted(T) | 2: `print(sorted(T))  # [10, 12, 39, 43]` |
| 4 | Print tuple(sorted(T)) | 3: `print(tuple(sorted(T)))  # (10, 12, 39, 43)` |
| 5 | Print sorted(T, reverse=True) | 4: `print(sorted(T, reverse=True))  # [43, 39, 12, 10]` |
| 6 | Print T | 5: `print(T)  # (10, 12, 43, 39)` |

*The screen:*

```text
[10, 12, 39, 43]
(10, 12, 39, 43)
[43, 39, 12, 10]
(10, 12, 43, 39)
```

### Unpacking a placed order (14.6) {#d-unpack-order}

*Section 14.6.* The program *Unpacking a placed order*, as printed in section 14.6.

![Flowchart of Unpacking a placed order (14.6): its path in orange](../../assets/images/ch14/c14-web-d-unpack-order-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  order = "ORD-1027", "T-shirt", "M", 2, 499
 2  code, item, size, qty, price = order
 3  print(item, size)  # T-shirt M
 4  print(qty * price)  # 998
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | order = "ORD-1027", "T-shirt", "M", 2, 499 code, item, size, qty, price = order | 1: `order = "ORD-1027", "T-shirt", "M", 2, 499`; 2: `code, item, size, qty, price = order` |
| 3 | Print item, size | 3: `print(item, size)  # T-shirt M` |
| 4 | Print qty × price | 4: `print(qty * price)  # 998` |

*The screen:*

```text
T-shirt M
998
```

### Unpacking a list (14.6) {#d-unpack-list}

*Section 14.6.* The program *Unpacking a list*, as printed in section 14.6.

![Flowchart of Unpacking a list (14.6): its path in orange](../../assets/images/ch14/c14-web-d-unpack-list-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  email = "alice@store.in"
 2  user, domain = email.split("@")
 3  print(user)  # alice
 4  print(domain)  # store.in
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | email = "alice@store.in" user, domain = email.split("@") | 1: `email = "alice@store.in"`; 2: `user, domain = email.split("@")` |
| 3 | Print user | 3: `print(user)  # alice` |
| 4 | Print domain | 4: `print(domain)  # store.in` |

*The screen:*

```text
alice
store.in
```

### Expressions on the right (14.6) {#d-right-side}

*Section 14.6.* The program *Expressions on the right*, as printed in section 14.6.

![Flowchart of Expressions on the right (14.6): its path in orange](../../assets/images/ch14/c14-web-d-right-side-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  a, b, c = 10, 20, 30
 2  (p, q, r) = (c - 5, a + 3, b - 4)
 3  print(p, q, r)  # 25 13 16
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a, b, c = 10, 20, 30 (p, q, r) = (c - 5, a + 3, b - 4) | 1: `a, b, c = 10, 20, 30`; 2: `(p, q, r) = (c - 5, a + 3, b - 4)` |
| 3 | Print p, q, r | 3: `print(p, q, r)  # 25 13 16` |

*The screen:*

```text
25 13 16
```

### The swap (14.6) {#d-swap}

*Section 14.6.* The program *The swap*, as printed in section 14.6.

![Flowchart of The swap (14.6): its path in orange](../../assets/images/ch14/c14-web-d-swap-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  a = 499
 2  b = 1299
 3  a, b = b, a
 4  print(a, b)  # 1299 499
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a = 499 b = 1299 a, b = b, a | 1: `a = 499`; 2: `b = 1299`; 3: `a, b = b, a` |
| 3 | Print a, b | 4: `print(a, b)  # 1299 499` |

*The screen:*

```text
1299 499
```

### divmod() (14.6) {#d-divmod}

*Section 14.6.* The program *divmod()*, as printed in section 14.6.

![Flowchart of divmod() (14.6): its path in orange](../../assets/images/ch14/c14-web-d-divmod-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  print(divmod(29, 6))  # (4, 5)
 2  boxes, left = divmod(29, 6)
 3  print(boxes, left)  # 4 5
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print divmod(29, 6) | 1: `print(divmod(29, 6))  # (4, 5)` |
| 3 | boxes, left = divmod(29, 6) | 2: `boxes, left = divmod(29, 6)` |
| 4 | Print boxes, left | 3: `print(boxes, left)  # 4 5` |

*The screen:*

```text
(4, 5)
4 5
```

### Two indices (14.7) {#d-two-indices}

*Section 14.7.* The program *Two indices*, as printed in section 14.7.

![Flowchart of Two indices (14.7): its path in orange](../../assets/images/ch14/c14-web-d-two-indices-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  students = ((101, "Aman", 85), (102, "Geet", 90), (103, "Ravi", 78))
 2  print(students[1])  # (102, 'Geet', 90)
 3  print(students[1][2])  # 90
 4  print(len(students), len(students[0]))  # 3 3
 5  print(len((1, 2, 9, (3, 4, 5))))  # 4
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | students = ((101, "Aman", 85), (102, "Geet", 90), (103, "Ravi", 78)) | 1: `students = ((101, "Aman", 85), (102, "Geet", 90), (103, "Ravi", 78))` |
| 3 | Print students[1] | 2: `print(students[1])  # (102, 'Geet', 90)` |
| 4 | Print students[1][2] | 3: `print(students[1][2])  # 90` |
| 5 | Print len(students), len(students[0]) | 4: `print(len(students), len(students[0]))  # 3 3` |
| 6 | Print len((1, 2, 9, (3, 4, 5))) | 5: `print(len((1, 2, 9, (3, 4, 5))))  # 4` |

*The screen:*

```text
(102, 'Geet', 90)
90
3 3
4
```

### partition() (14.8) {#d-partition}

*Section 14.8.* The program *partition()*, as printed in section 14.8.

![Flowchart of partition() (14.8): its path in orange](../../assets/images/ch14/c14-web-d-partition-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M"
 2  print(code.partition("-"))
 3  print(code.split("-"))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M" | 1: `code = "TSH-BLU-M"` |
| 3 | Print code.partition("-") | 2: `print(code.partition("-"))` |
| 4 | Print code.split("-") | 3: `print(code.split("-"))` |

*The screen:*

```text
('TSH', '-', 'BLU-M')
['TSH', 'BLU', 'M']
```

### Three names (14.8) {#d-three-names}

*Section 14.8.* The program *Three names*, as printed in section 14.8.

![Flowchart of Three names (14.8): its path in orange](../../assets/images/ch14/c14-web-d-three-names-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M"
 2  kind, sep, rest = code.partition("-")
 3  print(kind, rest)  # TSH BLU-M
 4  print("TSH".partition("-"))  # ('TSH', '', '')
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M" kind, sep, rest = code.partition("-") | 1: `code = "TSH-BLU-M"`; 2: `kind, sep, rest = code.partition("-")` |
| 3 | Print kind, rest | 3: `print(kind, rest)  # TSH BLU-M` |
| 4 | Print "TSH".partition("-") | 4: `print("TSH".partition("-"))  # ('TSH', '', '')` |

*The screen:*

```text
TSH BLU-M
('TSH', '', '')
```

## The programs of the questions

Every question with a program, under the numbers of the book. In the book their tag line says "flowchart online" where the question asks you to write a program. The other questions ask for a value or an explanation (such as `t.index(4) + t.count(4)` or "what advantages does a tuple have?"); they have no program to draw. **Q17** has three lines, each run **on its own** after line 1, so it is not one program with one path; its three messages are in its printed answer.

| Question | Where in the book |
|---|---|
| [Q6: slices, len(), max() and min(), repetition](#q6) | Questions with answers |
| [Q7: a tuple of characters](#q7) | Questions with answers |
| [Q8: "update" the last mark, with the error](#q8) | Questions with answers |
| [Q9: a position with a decimal point](#q9) | Questions with answers |
| [Q10: a tuple into a list without methods](#q10) | Questions with answers |
| [Q11: total, percentage and highest](#q11) | Questions with answers |
| [Q12: index(), count(), + and the functions](#q12) | Questions with answers |
| [Q15: a new tuple, the same list: is](#q15) | Questions with answers |
| [Q16: t = (5) and len()](#q16) | Questions with answers |
| [Q18: expressions on the right, then a swap](#q18) | Questions with answers |
| [Q19: positions and slices with a step](#q19) | Questions with answers |
| [Q20: the mean and the grade](#q20) | Questions with answers |
| [Q21: descending order, "update" the last item, count](#q21) | Questions with answers |
| [Q22: positive and negative numbers](#q22) | Questions with answers |
| [Q23: the sizes without repeats](#q23) | Questions with answers |
| [Q24: user names and domains of e-mail IDs](#q24) | Questions with answers |
| [Q25: a nested tuple of marks, read from input](#q25) | Questions with answers |

### Q6: slices, len(), max() and min(), repetition {#q6}

*Q6 [2].* Predict the output.

![Flowchart of Q6: slices, len(), max() and min(), repetition: its path in orange](../../assets/images/ch14/c14-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  T = (10, 12, 43, 39)
 2  print(T[1:3], T[::-1])
 3  print(len(T), max(T) - min(T))
 4  print(T * 2)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = (10, 12, 43, 39) | 1: `T = (10, 12, 43, 39)` |
| 3 | Print T[1:3], T[::-1] | 2: `print(T[1:3], T[::-1])` |
| 4 | Print len(T), max(T) - min(T) | 3: `print(len(T), max(T) - min(T))` |
| 5 | Print T × 2 | 4: `print(T * 2)` |

*The screen:*

```text
(12, 43) (39, 43, 12, 10)
4 33
(10, 12, 43, 39, 10, 12, 43, 39)
```

**Answer.** A program without a loop or a decision is one straight column: each box runs once, in order. `T[1:3]` is the items at positions 1 and 2; `T[::-1]` the tuple from the end. There are four items, and 43 − 10 = 33. `T * 2` is a new tuple: the items twice.

### Q7: a tuple of characters {#q7}

*Q7 [2].* Predict the output.

![Flowchart of Q7: a tuple of characters: its path in orange](../../assets/images/ch14/c14-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  t = tuple("python")
 2  print(len(t), t[-1])
 3  a, b = t[0], t[3]
 4  print(a + b)
 5  print("y" in t, t.count("o"))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | t = tuple("python") | 1: `t = tuple("python")` |
| 3 | Print len(t), t[-1] | 2: `print(len(t), t[-1])` |
| 4 | a, b = t[0], t[3] | 3: `a, b = t[0], t[3]` |
| 5 | Print a + b | 4: `print(a + b)` |
| 6 | Print "y" in t, t.count("o") | 5: `print("y" in t, t.count("o"))` |

*The screen:*

```text
6 n
ph
True 1
```

**Answer.** `tuple("python")` makes one item for each character: `('p', 'y', 't', 'h', 'o', 'n')`. Box 3 is a tuple assignment: `a` gets `'p'` and `b` gets `'h'`, and `+` joins the two strings.

### Q8: "update" the last mark, with the error {#q8}

*Q8 [2].* The program below should give the tuple a new last item, 78, but it stops with an error. Find the error and correct it.

![Flowchart of Q8: "update" the last mark, with the error: its path in orange](../../assets/images/ch14/c14-web-q8-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 2: Python cannot carry out that line and stops with `TypeError: 'tuple' object does not support item assignment`.*

```text
 1  T = (65, 70, 80)
 2  T[-1] = 78
 3  print(T)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = (65, 70, 80) T[-1] = 78 | 1: `T = (65, 70, 80)`; 2: `T[-1] = 78` |
| 3 | Print T | 3: `print(T)` |

*The screen:*

```text
TypeError: 'tuple' object does not support item assignment
```

**Answer.** The orange path ends at box 3: a tuple is immutable, so `T[-1] = 78` is a `TypeError`. Make a new tuple instead: `T = T[:-1] + (78,)`, which prints `(65, 70, 78)`.

### Q9: a position with a decimal point {#q9}

*Q9 [2].* The program below stops with an error. Find it and correct it. Then say what is wrong with `t1 + 5` and with `a, b = t1`.

![Flowchart of Q9: a position with a decimal point: its path in orange](../../assets/images/ch14/c14-web-q9-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `TypeError: tuple indices must be integers or slices, not float`.*

```text
 1  t1 = (1, 2, 3)
 2  print(t1[1.5])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | t1 = (1, 2, 3) | 1: `t1 = (1, 2, 3)` |
| 3 | Print t1[1.5] | 2: `print(t1[1.5])` |

*The screen:*

```text
TypeError: tuple indices must be integers or slices, not float
```

**Answer.** The orange path ends at box 3: a position must be a whole number, so `t1[1.5]` is a `TypeError`; `t1[1]` gives 2. `t1 + 5` is a `TypeError` (a tuple joins only a tuple: write `t1 + (5,)`); `a, b = t1` gives three items to two names, a `ValueError` (write `a, b, c = t1`).

### Q10: a tuple into a list without methods {#q10}

*Q10 [3].* Write a program that copies the items of the tuple `t = (3, 6, 9)` into a list, **without** using any method or the function `list()`, and prints the list.

![Flowchart of Q10: a tuple into a list without methods: its path in orange](../../assets/images/ch14/c14-web-q10-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  t = (3, 6, 9)
 2  L = []
 3  for x in t:
 4      L = L + [x]
 5  print(L)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | t = (3, 6, 9) L = [] | 1: `t = (3, 6, 9)`; 2: `L = []` |
| 3 | Take the items of t | 3: `for x in t:` |
| 4 | An item left? | 3: `for x in t:` |
| 5 | x = the next item | 3: `for x in t:` |
| 6 | L = L + [x] | 4: `L = L + [x]` |
| 7 | Print L | 5: `print(L)` |

*The screen:*

```text
[3, 6, 9]
```

**Answer.** Start with an empty list; each iteration joins a one-item list `[x]` with `+`: no method, no `list()`.

### Q11: total, percentage and highest {#q11}

*Q11 [3].* A tuple holds marks in five subjects (each out of 100), `(78, 85, 62, 90, 71)`. Print the total, the percentage and the highest marks.

![Flowchart of Q11: total, percentage and highest: its path in orange](../../assets/images/ch14/c14-web-q11-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  m = (78, 85, 62, 90, 71)
 2  total = sum(m)
 3  print("Total:", total)
 4  print("Percent:", total / 500 * 100)
 5  print("Highest:", max(m))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | m = (78, 85, 62, 90, 71) total = sum(m) | 1: `m = (78, 85, 62, 90, 71)`; 2: `total = sum(m)` |
| 3 | Print "Total:", total | 3: `print("Total:", total)` |
| 4 | Print "Percent:", total / 500 × 100 | 4: `print("Percent:", total / 500 * 100)` |
| 5 | Print "Highest:", max(m) | 5: `print("Highest:", max(m))` |

*The screen:*

```text
Total: 386
Percent: 77.2
Highest: 90
```

**Answer.** `sum()` adds the five marks: 386. The maximum is 5 × 100 = 500, so the percentage is 386 ÷ 500 × 100 = 77.2. `max()` gives the highest marks.

### Q12: index(), count(), + and the functions {#q12}

*Q12 [3].* Predict the output.

![Flowchart of Q12: index(), count(), + and the functions: its path in orange](../../assets/images/ch14/c14-web-q12-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  stock = (12, 7, 15, 9, 15, 4)
 2  extra = (20, 30)
 3  print(stock.index(15), stock.count(15))
 4  print(stock + extra)
 5  print(len(extra), max(stock), min(stock))
 6  print(sum(extra), sorted(stock))
 7  print(stock)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | stock = (12, 7, 15, 9, 15, 4) extra = (20, 30) | 1: `stock = (12, 7, 15, 9, 15, 4)`; 2: `extra = (20, 30)` |
| 3 | Print stock.index(15), stock.count(15) | 3: `print(stock.index(15), stock.count(15))` |
| 4 | Print stock + extra | 4: `print(stock + extra)` |
| 5 | Print len(extra), max(stock), min(stock) | 5: `print(len(extra), max(stock), min(stock))` |
| 6 | Print sum(extra), sorted(stock) | 6: `print(sum(extra), sorted(stock))` |
| 7 | Print stock | 7: `print(stock)` |

*The screen:*

```text
2 2
(12, 7, 15, 9, 15, 4, 20, 30)
2 15 4
50 [4, 7, 9, 12, 15, 15]
(12, 7, 15, 9, 15, 4)
```

**Answer.** Line 3: the first 15 is at position 2, and there are two 15s. Line 4: `+` makes a new tuple of eight items. Line 6: `sorted()` gives a **list**, from the smallest to the largest. Line 7: `stock` is unchanged: no function or method changed it.

### Q15: a new tuple, the same list: is {#q15}

*Q15 [3].* Show, with a program and `is`, that "changing" a tuple ties its name to a **new** tuple, while changing a list keeps the **same** list.

![Flowchart of Q15: a new tuple, the same list: is: its path in orange](../../assets/images/ch14/c14-web-q15-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  t = (1, 2)
 2  u = t
 3  t += (3,)
 4  print(t, u, t is u)  # (1, 2, 3) (1, 2) False
 5  L = [1, 2]
 6  M = L
 7  L += [3]
 8  print(L, M, L is M)  # [1, 2, 3] [1, 2, 3] True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | t = (1, 2) u = t t += (3,) | 1: `t = (1, 2)`; 2: `u = t`; 3: `t += (3,)` |
| 3 | Print t, u, t is u | 4: `print(t, u, t is u)  # (1, 2, 3) (1, 2) False` |
| 4 | L = [1, 2] M = L L += [3] | 5: `L = [1, 2]`; 6: `M = L`; 7: `L += [3]` |
| 5 | Print L, M, L is M | 8: `print(L, M, L is M)  # [1, 2, 3] [1, 2, 3] True` |

*The screen:*

```text
(1, 2, 3) (1, 2) False
[1, 2, 3] [1, 2, 3] True
```

**Answer.** For the immutable tuple, `+=` built a new value and moved the name; for the mutable list, it changed the value in place. `is` tells which: it is `True` only when two names are tied to one and the same value.

### Q16: t = (5) and len() {#q16}

*Q16 [2].* The program below should print the number of items in a one-item tuple, but it stops with an error. Why, and how is it corrected?

![Flowchart of Q16: t = (5) and len(): its path in orange](../../assets/images/ch14/c14-web-q16-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `TypeError: object of type 'int' has no len()`.*

```text
 1  t = (5)
 2  print(len(t))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | t = (5) | 1: `t = (5)` |
| 3 | Print len(t) | 2: `print(len(t))` |

*The screen:*

```text
TypeError: object of type 'int' has no len()
```

**Answer.** Line 1 does not make a tuple: the brackets only group, so `t` is the `int` 5, and a number has no length. Correct line 1 to `t = (5,)`: the comma makes the tuple, and the program prints 1.

### Q18: expressions on the right, then a swap {#q18}

*Q18 [2].* Predict the output.

![Flowchart of Q18: expressions on the right, then a swap: its path in orange](../../assets/images/ch14/c14-web-q18-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  a, b, c = 5, 8, 2
 2  (p, q, r) = (b - a, c * a, b + c)
 3  print(p, q, r)
 4  a, b = b, a + b
 5  print(a, b)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a, b, c = 5, 8, 2 (p, q, r) = (b - a, c × a, b + c) | 1: `a, b, c = 5, 8, 2`; 2: `(p, q, r) = (b - a, c * a, b + c)` |
| 3 | Print p, q, r | 3: `print(p, q, r)` |
| 4 | a, b = b, a + b | 4: `a, b = b, a + b` |
| 5 | Print a, b | 5: `print(a, b)` |

*The screen:*

```text
3 10 10
8 13
```

**Answer.** Line 2: all three expressions are worked out first: 8 − 5 = 3, 2 × 5 = 10, 8 + 2 = 10. Line 4: the right side uses the **old** values, 8 and 5 + 8 = 13, and only then are they given to `a` and `b`.

### Q19: positions and slices with a step {#q19}

*Q19 [2].* Predict the output.

![Flowchart of Q19: positions and slices with a step: its path in orange](../../assets/images/ch14/c14-web-q19-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  T1 = (10, 20, 30, 40, 50, 60, 70, 80)
 2  print(T1[4 - 1], T1[2:6:2])
 3  print(T1[-3:], T1[::-3])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T1 = (10, 20, 30, 40, 50, 60, 70, 80) | 1: `T1 = (10, 20, 30, 40, 50, 60, 70, 80)` |
| 3 | Print T1[4 - 1], T1[2:6:2] | 2: `print(T1[4 - 1], T1[2:6:2])` |
| 4 | Print T1[-3:], T1[::-3] | 3: `print(T1[-3:], T1[::-3])` |

*The screen:*

```text
40 (30, 50)
(60, 70, 80) (80, 50, 20)
```

**Answer.** `T1[4 - 1]` is `T1[3]`, 40. `T1[2:6:2]` takes positions 2 and 4: `(30, 50)`. `T1[-3:]` is the last three items. `T1[::-3]` starts at the end and takes every third item backward: positions 7, 4 and 1.

### Q20: the mean and the grade {#q20}

*Q20 [3].* A tuple holds a student's marks in five subjects, `(78, 85, 62, 90, 71)`. Write a program that finds the mean of the marks and prints it with the grade: A for a mean of 80 or more, B for 60 to below 80, C for 40 to below 60, and D below 40.

![Flowchart of Q20: the mean and the grade: its path in orange](../../assets/images/ch14/c14-web-q20-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = (78, 85, 62, 90, 71)
 2  avg = sum(marks) / len(marks)
 3  if avg >= 80:
 4      grade = "A"
 5  elif avg >= 60:
 6      grade = "B"
 7  elif avg >= 40:
 8      grade = "C"
 9  else:
10      grade = "D"
11  print("Mean:", avg, "Grade:", grade)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = (78, 85, 62, 90, 71) avg = sum(marks) / len(marks) | 1: `marks = (78, 85, 62, 90, 71)`; 2: `avg = sum(marks) / len(marks)` |
| 3 | avg ≥ 80? | 3: `if avg >= 80:` |
| 4 | grade = "A" | 4: `grade = "A"` |
| 5 | avg ≥ 60? | 5: `elif avg >= 60:` |
| 6 | grade = "B" | 6: `grade = "B"` |
| 7 | avg ≥ 40? | 7: `elif avg >= 40:` |
| 8 | grade = "C" | 8: `grade = "C"` |
| 9 | grade = "D" | 10: `grade = "D"` |
| 10 | Print "Mean:", avg, "Grade:", grade | 11: `print("Mean:", avg, "Grade:", grade)` |

*The screen:*

```text
Mean: 77.2 Grade: B
```

**Answer.** `sum()` adds the five marks, 386, and `len()` counts them, 5: the mean is 386 ÷ 5 = 77.2. The `elif` ladder (Chapter 9) tests from the highest grade down, so the first true condition decides: 77.2 is not 80 or more, but it is 60 or more, so the grade is B. The tuple is the right type: the marks of an examination once over do not change.

### Q21: descending order, "update" the last item, count {#q21}

*Q21 [4].* Write a program that reads integers, typed on one line with spaces between them, into a tuple `T`, then (i) prints the tuple in descending order, (ii) "updates" the last item to 78 (by making a new tuple) and prints it, and (iii) prints the number of items.

![Flowchart of Q21: descending order, "update" the last item, count: the path of "45 12 67 30" in orange](../../assets/images/ch14/c14-web-q21-path.png){ width="480" }

*The orange path is the run with the input "45 12 67 30".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  print(tuple(sorted(T, reverse=True)))
 5  T = T[:-1] + (78,)
 6  print(T)
 7  print("Items:", len(T))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | Print tuple(sorted(T, reverse=True)) | 4: `print(tuple(sorted(T, reverse=True)))` |
| 9 | T = T[:-1] + (78,) | 5: `T = T[:-1] + (78,)` |
| 10 | Print T | 6: `print(T)` |
| 11 | Print "Items:", len(T) | 7: `print("Items:", len(T))` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "45 12 67 30":*

```text
Numbers: 45 12 67 30
(67, 45, 30, 12)
(45, 12, 67, 78)
Items: 4
```

**Answer.** The loop builds the tuple one number at a time, each converted with `int()`: a new tuple at every iteration. `sorted(..., reverse=True)` gives a list from the largest to the smallest, and `tuple()` makes it a tuple. `T[:-1] + (78,)` is a new tuple: every item but the last, and 78. `len()` counts the items.

*Other inputs:* "5 3 9" → `(9, 5, 3)` / `(5, 3, 78)` / `Items: 3`.

### Q22: positive and negative numbers {#q22}

*Q22 [4].* A tuple holds some changes in stock, `(23, -78, 65, 45, 30, -12, -65, -12)`. Write a program that counts the positive numbers and the negative numbers in it.

![Flowchart of Q22: positive and negative numbers: its path in orange](../../assets/images/ch14/c14-web-q22-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  t = (23, -78, 65, 45, 30, -12, -65, -12)
 2  pos, neg = 0, 0
 3  for n in t:
 4      if n > 0:
 5          pos = pos + 1
 6      elif n < 0:
 7          neg = neg + 1
 8  print("Positive:", pos)
 9  print("Negative:", neg)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | t = (23, -78, 65, 45, 30, -12, -65, -12) pos, neg = 0, 0 | 1: `t = (23, -78, 65, 45, 30, -12, -65, -12)`; 2: `pos, neg = 0, 0` |
| 3 | Take the items of t | 3: `for n in t:` |
| 4 | An item left? | 3: `for n in t:` |
| 5 | n = the next item | 3: `for n in t:` |
| 6 | n > 0? | 4: `if n > 0:` |
| 7 | pos = pos + 1 | 5: `pos = pos + 1` |
| 8 | n < 0? | 6: `elif n < 0:` |
| 9 | neg = neg + 1 | 7: `neg = neg + 1` |
| 10 | Print "Positive:", pos | 8: `print("Positive:", pos)` |
| 11 | Print "Negative:", neg | 9: `print("Negative:", neg)` |

*The screen:*

```text
Positive: 4
Negative: 4
```

**Answer.** Two counters start at 0, both in one tuple assignment. Each item is tested: greater than 0 adds 1 to `pos`, less than 0 adds 1 to `neg` (a 0 would be counted in neither). There are four of each.

### Q23: the sizes without repeats {#q23}

*Q23 [4].* A tuple holds the sizes of the shirts sold in one hour, `("M", "L", "M", "S", "L", "M")`. Write a program that copies its items into a list **without repeats**, in the order they first appear, and prints the list and the number of repeats left out.

![Flowchart of Q23: the sizes without repeats: its path in orange](../../assets/images/ch14/c14-web-q23-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sold = ("M", "L", "M", "S", "L", "M")
 2  once = []
 3  for s in sold:
 4      if s not in once:
 5          once.append(s)
 6  print(once)
 7  print(len(sold) - len(once), "repeats left out")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sold = ("M", "L", "M", "S", "L", "M") once = [] | 1: `sold = ("M", "L", "M", "S", "L", "M")`; 2: `once = []` |
| 3 | Take the items of sold | 3: `for s in sold:` |
| 4 | An item left? | 3: `for s in sold:` |
| 5 | s = the next item | 3: `for s in sold:` |
| 6 | s not in once? | 4: `if s not in once:` |
| 7 | once.append(s) | 5: `once.append(s)` |
| 8 | Print once | 6: `print(once)` |
| 9 | Print len(sold) - len(once), "repeats left out" | 7: `print(len(sold) - len(once), "repeats left out")` |

*The screen:*

```text
['M', 'L', 'S']
3 repeats left out
```

**Answer.** `once` must grow, so it is a list. Line 4 lets each size through only the first time it is met; a size already in `once` is a repeat and is left out. The tuple has 6 items and the list 3, so 6 − 3 = 3 repeats were left out. `sold` itself is never changed.

*Box note:* the line `ids = ids + (input("E-mail ID: "),)` is drawn as two boxes: the input, which the flowchart calls `e_id`, then `ids = ids + (e_id,)`. The same program is drawn on the [14.8 page](more-14-8-partition.md#email), as NCERT's programming problem 1.

### Q24: user names and domains of e-mail IDs {#q24}

*Q24 [4].* Write a program that reads how many e-mail IDs there are, then the IDs one by one, keeps them in a tuple, and makes two more tuples: one of the user names (the part before `@`) and one of the domains (the part after it). Print the three tuples.

![Flowchart of Q24: user names and domains of e-mail IDs: the path of "3", "riya@shop.in", "aman@mail.com", "geet@school.org" in orange](../../assets/images/ch14/c14-web-q24-path.png){ width="480" }

*The orange path is the run with the input "3", "riya@shop.in", "aman@mail.com", "geet@school.org".*

```text
 1  n = int(input("How many IDs? "))
 2  ids = ()
 3  for i in range(n):
 4      ids = ids + (input("E-mail ID: "),)
 5  names, domains = (), ()
 6  for e in ids:
 7      user, at, dom = e.partition("@")
 8      names = names + (user,)
 9      domains = domains + (dom,)
10  print(ids)
11  print(names)
12  print(domains)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many IDs? "))` |
| 3 | ids = () | 2: `ids = ()` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input e_id | 4: `ids = ids + (input("E-mail ID: "),)` |
| 7 | ids = ids + (e_id,) | 4: `ids = ids + (input("E-mail ID: "),)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | names, domains = (), () | 5: `names, domains = (), ()` |
| 10 | Take the items of ids | 6: `for e in ids:` |
| 11 | An item left? | 6: `for e in ids:` |
| 12 | e = the next item | 6: `for e in ids:` |
| 13 | user, at, dom = e.partition("@") names = names + (user,) domains = domains + (dom,) | 7: `user, at, dom = e.partition("@")`; 8: `names = names + (user,)`; 9: `domains = domains + (dom,)` |
| 14 | Print ids | 10: `print(ids)` |
| 15 | Print names | 11: `print(names)` |
| 16 | Print domains | 12: `print(domains)` |

*The screen for "3", "riya@shop.in", "aman@mail.com", "geet@school.org":*

```text
How many IDs? 3
E-mail ID: riya@shop.in
E-mail ID: aman@mail.com
E-mail ID: geet@school.org
('riya@shop.in', 'aman@mail.com', 'geet@school.org')
('riya', 'aman', 'geet')
('shop.in', 'mail.com', 'school.org')
```

**Answer.** Lines 2 to 4 build the tuple of IDs, one new tuple per iteration, each ID joined as a one-item tuple. Line 5 starts two empty tuples with one tuple assignment. Line 7: `partition("@")` (section 14.8) always gives three strings, so the unpacking into `user`, `at` and `dom` never fails, even for an ID without `@`. Lines 8 and 9 join each part to its own tuple.

*Other inputs:* "1", "admin" → `('admin',)` / `('admin',)` / `('',)`.

### Q25: a nested tuple of marks, read from input {#q25}

*Q25 [4].* Write a program that reads the number of students, then each student's three marks typed on one line, into a nested tuple, one inner tuple per student. Print the tuple and each student's mean, rounded to two places.

![Flowchart of Q25: a nested tuple of marks, read from input: the path of "2", "78 85 62", "90 71 88" in orange](../../assets/images/ch14/c14-web-q25-path.png){ width="480" }

*The orange path is the run with the input "2", "78 85 62", "90 71 88".*

```text
 1  n = int(input("How many students? "))
 2  marks = ()
 3  for i in range(n):
 4      row = ()
 5      for w in input("Three marks: ").split():
 6          row = row + (int(w),)
 7      marks = marks + (row,)
 8  print(marks)
 9  for row in marks:
10      print(round(sum(row) / len(row), 2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many students? "))` |
| 3 | marks = () | 2: `marks = ()` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | row = () | 4: `row = ()` |
| 7 | Input line | 5: `for w in input("Three marks: ").split():` |
| 8 | Take the items of line.split() | 5: `for w in input("Three marks: ").split():` |
| 9 | An item left? | 5: `for w in input("Three marks: ").split():` |
| 10 | w = the next item | 5: `for w in input("Three marks: ").split():` |
| 11 | row = row + (int(w),) | 6: `row = row + (int(w),)` |
| 12 | marks = marks + (row,) | 7: `marks = marks + (row,)` |
| 13 | i = i + 1 | 3: `for i in range(n):` |
| 14 | Print marks | 8: `print(marks)` |
| 15 | Take the items of marks | 9: `for row in marks:` |
| 16 | An item left? | 9: `for row in marks:` |
| 17 | row = the next item | 9: `for row in marks:` |
| 18 | Print round(sum(row) / len(row), 2) | 10: `print(round(sum(row) / len(row), 2))` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "2", "78 85 62", "90 71 88":*

```text
How many students? 2
Three marks: 78 85 62
Three marks: 90 71 88
((78, 85, 62), (90, 71, 88))
75.0
83.0
```

**Answer.** The outer loop makes one record per student; the inner loop (lines 5 and 6) builds that student's row from the typed words, each converted with `int()`. Line 7 joins the row as **one** item, `(row,)`: without the comma, its three numbers would be joined one by one and the tuple would not be nested. Lines 9 and 10 take each row in turn: (78 + 85 + 62) ÷ 3 = 75.0.

*Other inputs:* "1", "40 50 60" → `((40, 50, 60),)` / `50.0`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
