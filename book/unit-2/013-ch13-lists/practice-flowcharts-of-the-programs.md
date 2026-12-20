# Practice: the flowcharts of the programs

*Chapter 13 · Practice, all sections. Every program of Chapter 13, in the sections and in the questions, with its flowchart, the program matched to the boxes, the screen and what other inputs give.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a list is drawn as three boxes: *take the items*, *an item left?*, and *the next item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). A method that changes the list, such as `L.append(40)`, is one process box, and so is `del L[i]`. Where two arrows must cross, one jumps over the other with a small arc. When a program stops with an error, the orange path ends at the box whose line Python could not carry out.

## The programs of the sections

**Sections 13.2, 13.6, 13.8, 13.9 and 13.10.** Their programs are drawn on the page of their section; each link opens the flowchart.

| Program | Where in the book |
|---|---|
| [A position that does not exist (13.2)](more-13-2-positions-and-slices.md#position3) | Section 13.2 |
| [Check a position before using it (13.2, `check_position.py`)](more-13-2-positions-and-slices.md#check-position) | Section 13.2 |
| [By item (13.6)](more-13-6-traversing.md#by-item) | Section 13.6 |
| [By position, to change items (13.6)](more-13-6-traversing.md#by-position) | Section 13.6 |
| [With `while` (13.6)](more-13-6-traversing.md#with-while) | Section 13.6 |
| [Reading a count, then the items (13.6, `read_count.py`)](more-13-6-traversing.md#read-count) | Section 13.6 |
| [Reading until an empty line (13.6, `read_until_empty.py`)](more-13-6-traversing.md#read-until-empty) | Section 13.6 |
| [Removing items while looping over the same list (13.6)](more-13-6-traversing.md#removing) | Section 13.6 |
| [The total of each row (13.8)](more-13-8-nested-lists.md#row-totals) | Section 13.8 |
| [Print the table (13.8)](more-13-8-nested-lists.md#print-table) | Section 13.8 |
| [Reading a list in one line (13.9, `sales_line.py`)](more-13-9-string-to-list.md#sales-line) | Section 13.9 |
| [The longest word (13.9, `longest.py`)](more-13-9-string-to-list.md#longest) | Section 13.9 |
| [Maximum, minimum and mean (13.10, `stats.py`)](more-13-10-programs.md#stats) | Section 13.10 |
| [Linear search (13.10, `search.py`)](more-13-10-programs.md#search) | Section 13.10 |
| [The frequency of each item (13.10, `frequency.py`)](more-13-10-programs.md#frequency) | Section 13.10 |
| [The items common to two lists (13.10, `common.py`)](more-13-10-programs.md#common) | Section 13.10 |
| [Positive and negative numbers into two lists (13.10, `two_lists.py`)](more-13-10-programs.md#two-lists) | Section 13.10 |
| [A menu-driven program (13.10, `menu.py`)](more-13-10-programs.md#menu-print) | Section 13.10 |

**The short programs of 13.1 to 13.9.** These programs show one idea each, line after line, without a loop or a decision, so each flowchart is one straight column; some stop with the error the section is about.

| Program | Where in the book |
|---|---|
| [Lists and their lengths (13.1)](#d-lengths) | Section 13.1 |
| [list() (13.1)](#d-list) | Section 13.1 |
| [Positions (13.2)](#d-positions) | Section 13.2 |
| [Slices (13.2)](#d-slices) | Section 13.2 |
| [A new price (13.3)](#d-new-price) | Section 13.3 |
| [del (13.3)](#d-del) | Section 13.3 |
| [Two lists (13.4)](#d-two-lists) | Section 13.4 |
| [One list, two names (13.4)](#d-two-names) | Section 13.4 |
| [A real copy (13.4)](#d-real-copy) | Section 13.4 |
| [+= on a list (13.4)](#d-plus-equals) | Section 13.4 |
| [x = x + y on a list (13.4)](#d-x-plus-y) | Section 13.4 |
| [Operators on lists (13.5)](#d-operators) | Section 13.5 |
| [sort() and sorted() (13.7)](#d-sort-sorted) | Section 13.7 |
| [Rows and items (13.8)](#d-rows-items) | Section 13.8 |
| [Rows of different lengths (13.8)](#d-rows-lengths) | Section 13.8 |
| [split() and join() (13.9)](#d-split-join) | Section 13.9 |

### Lists and their lengths (13.1) {#d-lengths}

*Section 13.1.* The program *Lists and their lengths*, as printed in section 13.1.

![Flowchart of Lists and their lengths (13.1): its path in orange](../../assets/images/ch13/c13-web-d-lengths-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  prices = [499, 1299, 299]
 3  print(len(cart))  # 3
 4  print(len([]))  # 0
 5  print(len(["Cap", ["S", "M", "L"], 499]))  # 3
 6  print(type(cart))  # <class 'list'>
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] prices = [499, 1299, 299] | 1: `cart = ["T-shirt", "Jeans", "Cap"]`; 2: `prices = [499, 1299, 299]` |
| 3 | Print len(cart) | 3: `print(len(cart))  # 3` |
| 4 | Print len([]) | 4: `print(len([]))  # 0` |
| 5 | Print len(["Cap", ["S", "M", "L"], 499]) | 5: `print(len(["Cap", ["S", "M", "L"], 499]))  # 3` |
| 6 | Print type(cart) | 6: `print(type(cart))  # <class 'list'>` |

*The screen:*

```text
3
0
3
<class 'list'>
```

### list() (13.1) {#d-list}

*Section 13.1.* The program *list()*, as printed in section 13.1.

![Flowchart of list() (13.1): its path in orange](../../assets/images/ch13/c13-web-d-list-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  print(list("Cap"))  # ['C', 'a', 'p']
 2  print(list(range(1, 6)))  # [1, 2, 3, 4, 5]
 3  print(list())  # []
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print list("Cap") | 1: `print(list("Cap"))  # ['C', 'a', 'p']` |
| 3 | Print list(range(1, 6)) | 2: `print(list(range(1, 6)))  # [1, 2, 3, 4, 5]` |
| 4 | Print list() | 3: `print(list())  # []` |

*The screen:*

```text
['C', 'a', 'p']
[1, 2, 3, 4, 5]
[]
```

### Positions (13.2) {#d-positions}

*Section 13.2.* The program *Positions*, as printed in section 13.2.

![Flowchart of Positions (13.2): its path in orange](../../assets/images/ch13/c13-web-d-positions-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  print(cart[0])  # T-shirt
 3  print(cart[2])  # Cap
 4  print(cart[-1])  # Cap
 5  print(cart[-3])  # T-shirt
 6  print(cart[len(cart) - 1])  # Cap
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] | 1: `cart = ["T-shirt", "Jeans", "Cap"]` |
| 3 | Print cart[0] | 2: `print(cart[0])  # T-shirt` |
| 4 | Print cart[2] | 3: `print(cart[2])  # Cap` |
| 5 | Print cart[-1] | 4: `print(cart[-1])  # Cap` |
| 6 | Print cart[-3] | 5: `print(cart[-3])  # T-shirt` |
| 7 | Print cart[len(cart) - 1] | 6: `print(cart[len(cart) - 1])  # Cap` |

*The screen:*

```text
T-shirt
Cap
Cap
T-shirt
Cap
```

### Slices (13.2) {#d-slices}

*Section 13.2.* The program *Slices*, as printed in section 13.2.

![Flowchart of Slices (13.2): its path in orange](../../assets/images/ch13/c13-web-d-slices-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sales = [12, 7, 15, 9, 15, 4, 11]
 2  print(sales[1:4])  # [7, 15, 9]
 3  print(sales[:3])  # [12, 7, 15]
 4  print(sales[-2:])  # [4, 11]
 5  print(sales[::2])  # [12, 15, 15, 11]
 6  print(sales[::-1])  # [11, 4, 15, 9, 15, 7, 12]
 7  print(sales[5:100])  # [4, 11]
 8  print(sales[0:1], sales[0])  # [12] 12
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sales = [12, 7, 15, 9, 15, 4, 11] | 1: `sales = [12, 7, 15, 9, 15, 4, 11]` |
| 3 | Print sales[1:4] | 2: `print(sales[1:4])  # [7, 15, 9]` |
| 4 | Print sales[:3] | 3: `print(sales[:3])  # [12, 7, 15]` |
| 5 | Print sales[-2:] | 4: `print(sales[-2:])  # [4, 11]` |
| 6 | Print sales[::2] | 5: `print(sales[::2])  # [12, 15, 15, 11]` |
| 7 | Print sales[::-1] | 6: `print(sales[::-1])  # [11, 4, 15, 9, 15, 7, 12]` |
| 8 | Print sales[5:100] | 7: `print(sales[5:100])  # [4, 11]` |
| 9 | Print sales[0:1], sales[0] | 8: `print(sales[0:1], sales[0])  # [12] 12` |

*The screen:*

```text
[7, 15, 9]
[12, 7, 15]
[4, 11]
[12, 15, 15, 11]
[11, 4, 15, 9, 15, 7, 12]
[4, 11]
[12] 12
```

### A new price (13.3) {#d-new-price}

*Section 13.3.* The program *A new price*, as printed in section 13.3.

![Flowchart of A new price (13.3): its path in orange](../../assets/images/ch13/c13-web-d-new-price-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = [499, 1299, 299]
 2  same = prices
 3  prices[1] = 1199
 4  print(prices)  # [499, 1199, 299]
 5  print(prices is same)  # True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = [499, 1299, 299] same = prices prices[1] = 1199 | 1: `prices = [499, 1299, 299]`; 2: `same = prices`; 3: `prices[1] = 1199` |
| 3 | Print prices | 4: `print(prices)  # [499, 1199, 299]` |
| 4 | Print prices is same | 5: `print(prices is same)  # True` |

*The screen:*

```text
[499, 1199, 299]
True
```

### del (13.3) {#d-del}

*Section 13.3.* The program *del*, as printed in section 13.3.

![Flowchart of del (13.3): its path in orange](../../assets/images/ch13/c13-web-d-del-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans", "Cap", "Socks"]
 2  del cart[1]
 3  print(cart)  # ['T-shirt', 'Cap', 'Socks']
 4  print(cart[1])  # Cap
 5  cart = ["T-shirt", "Jeans", "Cap", "Socks"]
 6  del cart[1:3]
 7  print(cart)  # ['T-shirt', 'Socks']
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap", "Socks"] del cart[1] | 1: `cart = ["T-shirt", "Jeans", "Cap", "Socks"]`; 2: `del cart[1]` |
| 3 | Print cart | 3: `print(cart)  # ['T-shirt', 'Cap', 'Socks']` |
| 4 | Print cart[1] | 4: `print(cart[1])  # Cap` |
| 5 | cart = ["T-shirt", "Jeans", "Cap", "Socks"] del cart[1:3] | 5: `cart = ["T-shirt", "Jeans", "Cap", "Socks"]`; 6: `del cart[1:3]` |
| 6 | Print cart | 7: `print(cart)  # ['T-shirt', 'Socks']` |

*The screen:*

```text
['T-shirt', 'Cap', 'Socks']
Cap
['T-shirt', 'Socks']
```

### Two lists (13.4) {#d-two-lists}

*Section 13.4.* The program *Two lists*, as printed in section 13.4.

![Flowchart of Two lists (13.4): its path in orange](../../assets/images/ch13/c13-web-d-two-lists-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt"]
 2  wish = ["T-shirt"]
 3  wish.append("Cap")
 4  print(cart)  # ['T-shirt']
 5  print(wish)  # ['T-shirt', 'Cap']
 6  print(cart is wish)  # False
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt"] wish = ["T-shirt"] wish.append("Cap") | 1: `cart = ["T-shirt"]`; 2: `wish = ["T-shirt"]`; 3: `wish.append("Cap")` |
| 3 | Print cart | 4: `print(cart)  # ['T-shirt']` |
| 4 | Print wish | 5: `print(wish)  # ['T-shirt', 'Cap']` |
| 5 | Print cart is wish | 6: `print(cart is wish)  # False` |

*The screen:*

```text
['T-shirt']
['T-shirt', 'Cap']
False
```

### One list, two names (13.4) {#d-two-names}

*Section 13.4.* The program *One list, two names*, as printed in section 13.4.

![Flowchart of One list, two names (13.4): its path in orange](../../assets/images/ch13/c13-web-d-two-names-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt"]
 2  wish = cart
 3  wish.append("Cap")
 4  print(cart)  # ['T-shirt', 'Cap']
 5  print(wish)  # ['T-shirt', 'Cap']
 6  print(cart is wish)  # True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt"] wish = cart wish.append("Cap") | 1: `cart = ["T-shirt"]`; 2: `wish = cart`; 3: `wish.append("Cap")` |
| 3 | Print cart | 4: `print(cart)  # ['T-shirt', 'Cap']` |
| 4 | Print wish | 5: `print(wish)  # ['T-shirt', 'Cap']` |
| 5 | Print cart is wish | 6: `print(cart is wish)  # True` |

*The screen:*

```text
['T-shirt', 'Cap']
['T-shirt', 'Cap']
True
```

### A real copy (13.4) {#d-real-copy}

*Section 13.4.* The program *A real copy*, as printed in section 13.4.

![Flowchart of A real copy (13.4): its path in orange](../../assets/images/ch13/c13-web-d-real-copy-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans"]
 2  wish = cart[:]
 3  print(wish == cart)  # True
 4  print(wish is cart)  # False
 5  wish.append("Cap")
 6  print(cart)  # ['T-shirt', 'Jeans']
 7  print(wish == cart)  # False
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans"] wish = cart[:] | 1: `cart = ["T-shirt", "Jeans"]`; 2: `wish = cart[:]` |
| 3 | Print wish == cart | 3: `print(wish == cart)  # True` |
| 4 | Print wish is cart | 4: `print(wish is cart)  # False` |
| 5 | wish.append("Cap") | 5: `wish.append("Cap")` |
| 6 | Print cart | 6: `print(cart)  # ['T-shirt', 'Jeans']` |
| 7 | Print wish == cart | 7: `print(wish == cart)  # False` |

*The screen:*

```text
True
False
['T-shirt', 'Jeans']
False
```

### += on a list (13.4) {#d-plus-equals}

*Section 13.4.* The program *+= on a list*, as printed in section 13.4.

![Flowchart of += on a list (13.4): its path in orange](../../assets/images/ch13/c13-web-d-plus-equals-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  a = ["T-shirt"]
 2  b = a
 3  a += ["Cap"]
 4  print(b)  # ['T-shirt', 'Cap']
 5  print(a is b)  # True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a = ["T-shirt"] b = a a += ["Cap"] | 1: `a = ["T-shirt"]`; 2: `b = a`; 3: `a += ["Cap"]` |
| 3 | Print b | 4: `print(b)  # ['T-shirt', 'Cap']` |
| 4 | Print a is b | 5: `print(a is b)  # True` |

*The screen:*

```text
['T-shirt', 'Cap']
True
```

### x = x + y on a list (13.4) {#d-x-plus-y}

*Section 13.4.* The program *x = x + y on a list*, as printed in section 13.4.

![Flowchart of x = x + y on a list (13.4): its path in orange](../../assets/images/ch13/c13-web-d-x-plus-y-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  a = ["T-shirt"]
 2  b = a
 3  a = a + ["Cap"]
 4  print(b)  # ['T-shirt']
 5  print(a is b)  # False
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a = ["T-shirt"] b = a a = a + ["Cap"] | 1: `a = ["T-shirt"]`; 2: `b = a`; 3: `a = a + ["Cap"]` |
| 3 | Print b | 4: `print(b)  # ['T-shirt']` |
| 4 | Print a is b | 5: `print(a is b)  # False` |

*The screen:*

```text
['T-shirt']
False
```

### Operators on lists (13.5) {#d-operators}

*Section 13.5.* The program *Operators on lists*, as printed in section 13.5.

![Flowchart of Operators on lists (13.5): its path in orange](../../assets/images/ch13/c13-web-d-operators-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["Jeans"]
 2  print(cart + ["Cap"])  # ['Jeans', 'Cap']
 3  print(cart)  # ['Jeans']
 4  print([0] * 3)  # [0, 0, 0]
 5  print(["S", "M"] * 2)  # ['S', 'M', 'S', 'M']
 6  print("Jeans" in cart)  # True
 7  print("jeans" in cart)  # False
 8  print("Ca" in ["Cap"])  # False
 9  print("Belt" not in cart)  # True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["Jeans"] | 1: `cart = ["Jeans"]` |
| 3 | Print cart + ["Cap"] | 2: `print(cart + ["Cap"])  # ['Jeans', 'Cap']` |
| 4 | Print cart | 3: `print(cart)  # ['Jeans']` |
| 5 | Print [0] × 3 | 4: `print([0] * 3)  # [0, 0, 0]` |
| 6 | Print ["S", "M"] × 2 | 5: `print(["S", "M"] * 2)  # ['S', 'M', 'S', 'M']` |
| 7 | Print "Jeans" in cart | 6: `print("Jeans" in cart)  # True` |
| 8 | Print "jeans" in cart | 7: `print("jeans" in cart)  # False` |
| 9 | Print "Ca" in ["Cap"] | 8: `print("Ca" in ["Cap"])  # False` |
| 10 | Print "Belt" not in cart | 9: `print("Belt" not in cart)  # True` |

*The screen:*

```text
['Jeans', 'Cap']
['Jeans']
[0, 0, 0]
['S', 'M', 'S', 'M']
True
False
False
True
```

### sort() and sorted() (13.7) {#d-sort-sorted}

*Section 13.7.* The program *sort() and sorted()*, as printed in section 13.7.

![Flowchart of sort() and sorted() (13.7): its path in orange](../../assets/images/ch13/c13-web-d-sort-sorted-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = [12, 7, 15]
 2  t = sorted(s)
 3  print(s, t)  # [12, 7, 15] [7, 12, 15]
 4  r = s.sort()
 5  print(s, r)  # [7, 12, 15] None
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = [12, 7, 15] t = sorted(s) | 1: `s = [12, 7, 15]`; 2: `t = sorted(s)` |
| 3 | Print s, t | 3: `print(s, t)  # [12, 7, 15] [7, 12, 15]` |
| 4 | r = s.sort() | 4: `r = s.sort()` |
| 5 | Print s, r | 5: `print(s, r)  # [7, 12, 15] None` |

*The screen:*

```text
[12, 7, 15] [7, 12, 15]
[7, 12, 15] None
```

### Rows and items (13.8) {#d-rows-items}

*Section 13.8.* The program *Rows and items*, as printed in section 13.8.

![Flowchart of Rows and items (13.8): its path in orange](../../assets/images/ch13/c13-web-d-rows-items-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = [["Riya", 78, 91],
 2           ["Aman", 85, 67],
 3           ["Sara", 92, 88]]
 4  print(marks[1])  # ['Aman', 85, 67]
 5  print(marks[1][2])  # 67
 6  print(marks[2][0])  # Sara
 7  print(len(marks), len(marks[0]))  # 3 3
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = [["Riya", 78, 91],          ["Aman", 85, 67],          ["Sara", 92, 88]] | 1: `marks = [["Riya", 78, 91],` |
| 3 | Print marks[1] | 4: `print(marks[1])  # ['Aman', 85, 67]` |
| 4 | Print marks[1][2] | 5: `print(marks[1][2])  # 67` |
| 5 | Print marks[2][0] | 6: `print(marks[2][0])  # Sara` |
| 6 | Print len(marks), len(marks[0]) | 7: `print(len(marks), len(marks[0]))  # 3 3` |

*The screen:*

```text
['Aman', 85, 67]
67
Sara
3 3
```

### Rows of different lengths (13.8) {#d-rows-lengths}

*Section 13.8.* The program *Rows of different lengths*, as printed in section 13.8.

![Flowchart of Rows of different lengths (13.8): its path in orange](../../assets/images/ch13/c13-web-d-rows-lengths-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sizes = [["S", "M"],
 2           ["S", "M", "L", "XL"],
 3           ["M"]]
 4  print(len(sizes), len(sizes[1]))  # 3 4
 5  print(sizes[2][0])  # M
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = [["S", "M"],          ["S", "M", "L", "XL"],          ["M"]] | 1: `sizes = [["S", "M"],` |
| 3 | Print len(sizes), len(sizes[1]) | 4: `print(len(sizes), len(sizes[1]))  # 3 4` |
| 4 | Print sizes[2][0] | 5: `print(sizes[2][0])  # M` |

*The screen:*

```text
3 4
M
```

### split() and join() (13.9) {#d-split-join}

*Section 13.9.* The program *split() and join()*, as printed in section 13.9.

![Flowchart of split() and join() (13.9): its path in orange](../../assets/images/ch13/c13-web-d-split-join-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  print("S M L".split())  # ['S', 'M', 'L']
 2  print("  S   M ".split())  # ['S', 'M']
 3  code = "TSH-BLU-M-0499"
 4  parts = code.split("-")
 5  print(parts)  # ['TSH', 'BLU', 'M', '0499']
 6  print(parts[1])  # BLU
 7  print("-".join(parts[:3]))  # TSH-BLU-M
 8  print(" ".join(["Two", "caps"]))  # Two caps
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print "S M L".split() | 1: `print("S M L".split())  # ['S', 'M', 'L']` |
| 3 | Print "  S   M ".split() | 2: `print("  S   M ".split())  # ['S', 'M']` |
| 4 | code = "TSH-BLU-M-0499" parts = code.split("-") | 3: `code = "TSH-BLU-M-0499"`; 4: `parts = code.split("-")` |
| 5 | Print parts | 5: `print(parts)  # ['TSH', 'BLU', 'M', '0499']` |
| 6 | Print parts[1] | 6: `print(parts[1])  # BLU` |
| 7 | Print "-".join(parts[:3]) | 7: `print("-".join(parts[:3]))  # TSH-BLU-M` |
| 8 | Print " ".join(["Two", "caps"]) | 8: `print(" ".join(["Two", "caps"]))  # Two caps` |

*The screen:*

```text
['S', 'M', 'L']
['S', 'M']
['TSH', 'BLU', 'M', '0499']
BLU
TSH-BLU-M
Two caps
```

## The programs of the questions

Every question with a program, under the numbers of the book, the Check yourself question first. In the book their tag line says "flowchart online" where the question asks you to write or correct a program. The other questions ask for a value or an explanation (such as `cart[-1]` or "what is a nested list?"); they have no program to draw.

| Question | Where in the book |
|---|---|
| [Check yourself 13.6 (1): double every number in place](#cy-double) | Check yourself, section 13.6 |
| [Q5: three slices of one list](#q5) | Questions with answers |
| [Q6: append, insert, pop, remove, extend](#q6) | Questions with answers |
| [Q7: a second name and a copy](#q7) | Questions with answers |
| [Q8: from the last item to the first, with the error](#q8) | Questions with answers |
| [Q9: the numbers in both lists](#q9) | Questions with answers |
| [Q11: NCERT exercise 1: sort() and sorted()](#q11) | Questions with answers |
| [Q12: append() of a count](#q12) | Questions with answers |
| [Q17: the items at even positions](#q17) | Questions with answers |
| [Q18: the second largest](#q18) | Questions with answers |
| [Q19: the median](#q19) | Questions with answers |
| [Q20: remove the repeated items](#q20) | Questions with answers |
| [Q21: insert at a position](#q21) | Questions with answers |
| [Q22: delete by position and by value](#q22) | Questions with answers |
| [Q23: reverse a list in place](#q23) | Questions with answers |
| [Q24: how many times each word appears](#q24) | Questions with answers |
| [Q25: swap each multiple of 7 with the next number](#q25) | Questions with answers |
| [Q26: the numbers ending in 3](#q26) | Questions with answers |
| [Q27: every position of a product code](#q27) | Questions with answers |
| [Q28: the mean, and how many are greater](#q28) | Questions with answers |

### Check yourself 13.6 (1): double every number in place {#cy-double}

*Check yourself 13.6 (1).* Write a loop that doubles every number in `n = [3, 5, 8]`, in the list itself.

![Flowchart of Check yourself 13.6 (1): double every number in place: its path in orange](../../assets/images/ch13/c13-web-cy-double-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  n = [3, 5, 8]
 2  for i in range(len(n)):
 3      n[i] = n[i] * 2
 4  print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = [3, 5, 8] | 1: `n = [3, 5, 8]` |
| 3 | i = 0 | 2: `for i in range(len(n)):` |
| 4 | i < len(n)? | 2: `for i in range(len(n)):` |
| 5 | n[i] = n[i] × 2 | 3: `n[i] = n[i] * 2` |
| 6 | i = i + 1 | 2: `for i in range(len(n)):` |
| 7 | Print n | 4: `print(n)` |

*The screen:*

```text
[6, 10, 16]
```

**Answer.** `range(len(n))` gives the positions 0, 1 and 2, and `n[i] = n[i] * 2` gives each position a new value: `n` becomes `[6, 10, 16]`. A loop `for x in n: x = x * 2` would change only the name `x`, not the list.

### Q5: three slices of one list {#q5}

*Q5 [2].* Predict the output.

![Flowchart of Q5: three slices of one list: its path in orange](../../assets/images/ch13/c13-web-q5-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [4, 3, 7, 6, 4, 9, 5, 0, 3]
 2  print(L[7::-2])
 3  print(L[-6:-2])
 4  print(L[1:4] + L[:1])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [4, 3, 7, 6, 4, 9, 5, 0, 3] | 1: `L = [4, 3, 7, 6, 4, 9, 5, 0, 3]` |
| 3 | Print L[7::-2] | 2: `print(L[7::-2])` |
| 4 | Print L[-6:-2] | 3: `print(L[-6:-2])` |
| 5 | Print L[1:4] + L[:1] | 4: `print(L[1:4] + L[:1])` |

*The screen:*

```text
[0, 9, 6, 3]
[6, 4, 9, 5]
[3, 7, 6, 4]
```

**Answer.** A program without a loop or a decision is one straight column: each box runs once, in order. `L[7::-2]` starts at position 7 (the 0) and walks back two places at a time: positions 7, 5, 3, 1. `L[-6:-2]` is positions 3 to 6. The last line joins two slices into a new list.

### Q6: append, insert, pop, remove, extend {#q6}

*Q6 [3].* Predict the output.

![Flowchart of Q6: append, insert, pop, remove, extend: its path in orange](../../assets/images/ch13/c13-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [10, 20, 30]
 2  L.append(40)
 3  L.insert(1, 15)
 4  x = L.pop(2)
 5  L.remove(30)
 6  print(L, x)
 7  L.extend([5, 5])
 8  print(L.count(5), L.index(40))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [10, 20, 30] L.append(40) L.insert(1, 15) | 1: `L = [10, 20, 30]`; 2: `L.append(40)`; 3: `L.insert(1, 15)` |
| 3 | x = L.pop(2) L.remove(30) | 4: `x = L.pop(2)`; 5: `L.remove(30)` |
| 4 | Print L, x | 6: `print(L, x)` |
| 5 | L.extend([5, 5]) | 7: `L.extend([5, 5])` |
| 6 | Print L.count(5), L.index(40) | 8: `print(L.count(5), L.index(40))` |

*The screen:*

```text
[10, 15, 40] 20
2 2
```

**Answer.** Each method is one process box, because each changes the list in place. `pop(2)` removes the 20 (position 2 after the insert) and gives it back to `x`; `remove(30)` removes the value 30. After `extend()`, 5 appears twice, and 40 is at position 2.

### Q7: a second name and a copy {#q7}

*Q7 [2].* Predict the output.

![Flowchart of Q7: a second name and a copy: its path in orange](../../assets/images/ch13/c13-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  a = [1, 2, 3]
 2  b = a
 3  c = a[:]
 4  b[0] = 9
 5  c[1] = 8
 6  print(a, b, c)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a = [1, 2, 3] b = a c = a[:] | 1: `a = [1, 2, 3]`; 2: `b = a`; 3: `c = a[:]` |
| 3 | b[0] = 9 c[1] = 8 | 4: `b[0] = 9`; 5: `c[1] = 8` |
| 4 | Print a, b, c | 6: `print(a, b, c)` |

*The screen:*

```text
[9, 2, 3] [9, 2, 3] [1, 8, 3]
```

**Answer.** `b = a` gives the one list a second name, so `b[0] = 9` is seen through `a` too; `a[:]` is a new list, so `c[1] = 8` changes only `c`.

### Q8: from the last item to the first, with the error {#q8}

*Q8 [2].* The program below should print the items of `L` from the last to the first, but it stops with an error. Find the error and correct it.

![Flowchart of Q8: from the last item to the first, with the error: its path in orange](../../assets/images/ch13/c13-web-q8-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 4: Python cannot carry out that line and stops with `IndexError: list index out of range`.*

```text
 1  L = ["S", "M", "L"]
 2  i = len(L)
 3  while i >= 0:
 4      print(L[i])
 5      i = i - 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = ["S", "M", "L"] i = len(L) | 1: `L = ["S", "M", "L"]`; 2: `i = len(L)` |
| 3 | i ≥ 0? | 3: `while i >= 0:` |
| 4 | Print L[i] | 4: `print(L[i])` |
| 5 | i = i - 1 | 5: `i = i - 1` |

*The screen:*

```text
IndexError: list index out of range
```

**Answer.** The orange path ends at the output box the first time round: `i` starts at `len(L)`, 3, one past the last position, so `L[3]` is an `IndexError`. Start at `i = len(L) - 1`: then the loop prints `L`, `M`, `S` and stops when `i` becomes −1.

### Q9: the numbers in both lists {#q9}

*Q9 [3].* Write a program that reads two lists of numbers, each typed on one line, and prints a list of the numbers that appear in both.

![Flowchart of Q9: the numbers in both lists: the path of "4 8 15 16", "15 4 42" in orange](../../assets/images/ch13/c13-web-q9-path.png){ width="480" }

*The orange path is the run with the input "4 8 15 16", "15 4 42".*

```text
 1  a = []
 2  for w in input("First: ").split():
 3      a.append(int(w))
 4  b = []
 5  for w in input("Second: ").split():
 6      b.append(int(w))
 7  both = []
 8  for n in a:
 9      if n in b:
10          both.append(n)
11  print("In both:", both)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a = [] | 1: `a = []` |
| 3 | Input line | 2: `for w in input("First: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("First: ").split():` |
| 5 | An item left? | 2: `for w in input("First: ").split():` |
| 6 | w = the next item | 2: `for w in input("First: ").split():` |
| 7 | a.append(int(w)) | 3: `a.append(int(w))` |
| 8 | b = [] | 4: `b = []` |
| 9 | Input line | 5: `for w in input("Second: ").split():` |
| 10 | Take the items of line.split() | 5: `for w in input("Second: ").split():` |
| 11 | An item left? | 5: `for w in input("Second: ").split():` |
| 12 | w = the next item | 5: `for w in input("Second: ").split():` |
| 13 | b.append(int(w)) | 6: `b.append(int(w))` |
| 14 | both = [] | 7: `both = []` |
| 15 | Take the items of a | 8: `for n in a:` |
| 16 | An item left? | 8: `for n in a:` |
| 17 | n = the next item | 8: `for n in a:` |
| 18 | n in b? | 9: `if n in b:` |
| 19 | both.append(n) | 10: `both.append(n)` |
| 20 | Print "In both:", both | 11: `print("In both:", both)` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "4 8 15 16", "15 4 42":*

```text
First: 4 8 15 16
Second: 15 4 42
In both: [4, 15]
```

**Answer.** Start empty, loop, append, three times: twice to read the lists, once to keep the numbers of the first list that are also `in` the second.

*Other inputs:* "1 2 3", "4 5" → `In both: []`.

### Q11: NCERT exercise 1: sort() and sorted() {#q11}

*Q11 [2].* Predict the output.

![Flowchart of Q11: NCERT exercise 1: sort() and sorted(): its path in orange](../../assets/images/ch13/c13-web-q11-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [6, 2, 9, 4, 7]
 2  sorted(L)
 3  print(L)
 4  L.sort()
 5  print(L)
 6  print(L[::-2])
 7  print(L[:3] + L[3:])
 8  print(L[len(L) - 1])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [6, 2, 9, 4, 7] sorted(L) (result not kept) | 1: `L = [6, 2, 9, 4, 7]`; 2: `sorted(L)` |
| 3 | Print L | 3: `print(L)` |
| 4 | L.sort() | 4: `L.sort()` |
| 5 | Print L | 5: `print(L)` |
| 6 | Print L[::-2] | 6: `print(L[::-2])` |
| 7 | Print L[:3] + L[3:] | 7: `print(L[:3] + L[3:])` |
| 8 | Print L[len(L) - 1] | 8: `print(L[len(L) - 1])` |

*The screen:*

```text
[6, 2, 9, 4, 7]
[2, 4, 6, 7, 9]
[9, 6, 2]
[2, 4, 6, 7, 9]
9
```

**Answer.** Line 2 makes a sorted **new** list and throws it away, so line 3 prints `L` unchanged. Line 4 sorts `L` itself. Line 6 walks back from the last item, two at a time. Line 7 joins the two halves of a cut, which always gives the whole list. Line 8 is the last item, at position `len(L) - 1`.

### Q12: append() of a count {#q12}

*Q12 [2].* Predict the output.

![Flowchart of Q12: append() of a count: its path in orange](../../assets/images/ch13/c13-web-q12-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [9, 4, 9, 1]
 2  L.append(L.count(9))
 3  print(L)
 4  print(L.index(4), L.index(2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [9, 4, 9, 1] L.append(L.count(9)) | 1: `L = [9, 4, 9, 1]`; 2: `L.append(L.count(9))` |
| 3 | Print L | 3: `print(L)` |
| 4 | Print L.index(4), L.index(2) | 4: `print(L.index(4), L.index(2))` |

*The screen:*

```text
[9, 4, 9, 1, 2]
1 4
```

**Answer.** `L.count(9)` is 2, and `append()` adds that 2 at the end. `index(4)` is 1, the position of the 4; `index(2)` is 4, the position of the 2 just added.

### Q17: the items at even positions {#q17}

*Q17 [2].* Predict the output.

![Flowchart of Q17: the items at even positions: its path in orange](../../assets/images/ch13/c13-web-q17-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sizes = ["S", "M", "L", "XL", "XXL"]
 2  for i in range(0, len(sizes), 2):
 3      print(i, sizes[i])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ["S", "M", "L", "XL", "XXL"] | 1: `sizes = ["S", "M", "L", "XL", "XXL"]` |
| 3 | i = 0 | 2: `for i in range(0, len(sizes), 2):` |
| 4 | i < len(sizes)? | 2: `for i in range(0, len(sizes), 2):` |
| 5 | Print i, sizes[i] | 3: `print(i, sizes[i])` |
| 6 | i = i + 2 | 2: `for i in range(0, len(sizes), 2):` |

*The screen:*

```text
0 S
2 L
4 XXL
```

**Answer.** `range(0, 5, 2)` gives the even positions 0, 2 and 4, so the loop prints the items at those positions with their positions.

### Q18: the second largest {#q18}

*Q18 [3].* Write a program that finds the second largest number in a list of different numbers, without sorting the list.

![Flowchart of Q18: the second largest: its path in orange](../../assets/images/ch13/c13-web-q18-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  nums = [15, 7, 12, 9]
 2  if nums[0] > nums[1]:
 3      big, second = nums[0], nums[1]
 4  else:
 5      big, second = nums[1], nums[0]
 6  for n in nums[2:]:
 7      if n > big:
 8          second = big
 9          big = n
10      elif n > second:
11          second = n
12  print("Second largest:", second)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | nums = [15, 7, 12, 9] | 1: `nums = [15, 7, 12, 9]` |
| 3 | nums[0] > nums[1]? | 2: `if nums[0] > nums[1]:` |
| 4 | big, second = nums[0], nums[1] | 3: `big, second = nums[0], nums[1]` |
| 5 | big, second = nums[1], nums[0] | 5: `big, second = nums[1], nums[0]` |
| 6 | Take the items of nums[2:] | 6: `for n in nums[2:]:` |
| 7 | An item left? | 6: `for n in nums[2:]:` |
| 8 | n = the next item | 6: `for n in nums[2:]:` |
| 9 | n > big? | 7: `if n > big:` |
| 10 | second = big big = n | 8: `second = big`; 9: `big = n` |
| 11 | n > second? | 10: `elif n > second:` |
| 12 | second = n | 11: `second = n` |
| 13 | Print "Second largest:", second | 12: `print("Second largest:", second)` |

*The screen:*

```text
Second largest: 12
```

**Answer.** Lines 2–5 start `big` and `second` **right**: the larger of the first two items is `big`, the other `second`. The loop then looks at the other items. A number larger than `big` pushes the old `big` down to `second` (lines 8 and 9); a number between the two becomes the new `second` (line 11).

### Q19: the median {#q19}

*Q19 [3].* Write a program that finds the median of a list of numbers: sort a copy of the list; the median is the middle item when the count is odd, and the mean of the two middle items when it is even.

![Flowchart of Q19: the median: its path in orange](../../assets/images/ch13/c13-web-q19-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  nums = [12, 7, 15, 9]
 2  s = sorted(nums)
 3  n = len(s)
 4  if n % 2 == 1:
 5      median = s[n // 2]
 6  else:
 7      median = (s[n // 2 - 1] + s[n // 2]) / 2
 8  print("Median:", median)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | nums = [12, 7, 15, 9] s = sorted(nums) n = len(s) | 1: `nums = [12, 7, 15, 9]`; 2: `s = sorted(nums)`; 3: `n = len(s)` |
| 3 | n % 2 == 1? | 4: `if n % 2 == 1:` |
| 4 | median = s[n // 2] | 5: `median = s[n // 2]` |
| 5 | median = (s[n // 2 - 1] + s[n // 2]) / 2 | 7: `median = (s[n // 2 - 1] + s[n // 2]) / 2` |
| 6 | Print "Median:", median | 8: `print("Median:", median)` |

*The screen:*

```text
Median: 10.5
```

**Answer.** Line 2 sorts a **copy**, so `nums` keeps its order. For 4 numbers the sorted list is `[7, 9, 12, 15]`: `n // 2` is 2, so the two middle items are at positions 1 and 2, 9 and 12, and the median is 21 ÷ 2 = 10.5. For an odd count, say 5, `n // 2` is 2, the one middle position.

### Q20: remove the repeated items {#q20}

*Q20 [3].* Write a program that removes the repeated items of a list, keeping the first of each, in their order.

![Flowchart of Q20: remove the repeated items: its path in orange](../../assets/images/ch13/c13-web-q20-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [4, 7, 4, 9, 7, 4]
 2  unique = []
 3  for x in L:
 4      if x not in unique:
 5          unique.append(x)
 6  print(unique)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [4, 7, 4, 9, 7, 4] unique = [] | 1: `L = [4, 7, 4, 9, 7, 4]`; 2: `unique = []` |
| 3 | Take the items of L | 3: `for x in L:` |
| 4 | An item left? | 3: `for x in L:` |
| 5 | x = the next item | 3: `for x in L:` |
| 6 | x not in unique? | 4: `if x not in unique:` |
| 7 | unique.append(x) | 5: `unique.append(x)` |
| 8 | Print unique | 6: `print(unique)` |

*The screen:*

```text
[4, 7, 9]
```

**Answer.** Start empty, loop, append (section 13.10): line 4 lets each value through only the first time it is met, so `unique` gets 4, 7 and 9 once each. Building a new list avoids removing items from the list being looped over (section 13.6).

### Q21: insert at a position {#q21}

*Q21 [2].* Write a program that reads an item and a position and puts the item into the cart at that position, if the position exists.

![Flowchart of Q21: insert at a position: the path of "Belt", "1" in orange](../../assets/images/ch13/c13-web-q21-path.png){ width="480" }

*The orange path is the run with the input "Belt", "1".*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  item = input("Item: ")
 3  pos = int(input("Position: "))
 4  if 0 <= pos <= len(cart):
 5      cart.insert(pos, item)
 6      print(cart)
 7  else:
 8      print("No such position")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] | 1: `cart = ["T-shirt", "Jeans", "Cap"]` |
| 3 | Input item, pos | 2: `item = input("Item: ")`; 3: `pos = int(input("Position: "))` |
| 4 | 0 ≤ pos ≤ len(cart)? | 4: `if 0 <= pos <= len(cart):` |
| 5 | cart.insert(pos, item) | 5: `cart.insert(pos, item)` |
| 6 | Print cart | 6: `print(cart)` |
| 7 | Print "No such position" | 8: `print("No such position")` |

*The screen for "Belt", "1":*

```text
Item: Belt
Position: 1
['T-shirt', 'Belt', 'Jeans', 'Cap']
```

**Answer.** Line 4 allows 0 to `len(cart)`: position 3, one past the last item, adds the item at the end. `insert()` moves the items from that position one place right, so `"Belt"` comes before `"Jeans"`.

*Other inputs:* "Belt", "7" → `No such position`.

### Q22: delete by position and by value {#q22}

*Q22 [3].* Write a program that reads a position and deletes the item there, then reads a value and deletes the first item equal to it; each only if it exists.

![Flowchart of Q22: delete by position and by value: the path of "1", "15" in orange](../../assets/images/ch13/c13-web-q22-path.png){ width="480" }

*The orange path is the run with the input "1", "15".*

```text
 1  L = [12, 7, 15, 9, 15]
 2  pos = int(input("Position: "))
 3  if 0 <= pos < len(L):
 4      del L[pos]
 5  print(L)
 6  v = int(input("Value: "))
 7  if v in L:
 8      L.remove(v)
 9  print(L)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [12, 7, 15, 9, 15] | 1: `L = [12, 7, 15, 9, 15]` |
| 3 | Input pos | 2: `pos = int(input("Position: "))` |
| 4 | 0 ≤ pos < len(L)? | 3: `if 0 <= pos < len(L):` |
| 5 | del L[pos] | 4: `del L[pos]` |
| 6 | Print L | 5: `print(L)` |
| 7 | Input v | 6: `v = int(input("Value: "))` |
| 8 | v in L? | 7: `if v in L:` |
| 9 | L.remove(v) | 8: `L.remove(v)` |
| 10 | Print L | 9: `print(L)` |

*The screen for "1", "15":*

```text
Position: 1
[12, 15, 9, 15]
Value: 15
[12, 9, 15]
```

**Answer.** By **position**, `del L[pos]`, after line 3 has checked that the position exists. By **value**, `L.remove(v)`, after line 7 has checked that the value is there; without the checks, a missing position or value would stop the program with an `IndexError` or a `ValueError`. Only the first 15 is removed.

*Other inputs:* "9", "8" → `[12, 7, 15, 9, 15]` / `[12, 7, 15, 9, 15]`.

### Q23: reverse a list in place {#q23}

*Q23 [3].* Write a program that reverses a list in place, without `reverse()`, a slice or a new list.

![Flowchart of Q23: reverse a list in place: its path in orange](../../assets/images/ch13/c13-web-q23-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [10, 20, 30, 40, 50]
 2  i = 0
 3  j = len(L) - 1
 4  while i < j:
 5      L[i], L[j] = L[j], L[i]
 6      i = i + 1
 7      j = j - 1
 8  print(L)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [10, 20, 30, 40, 50] i = 0 j = len(L) - 1 | 1: `L = [10, 20, 30, 40, 50]`; 2: `i = 0`; 3: `j = len(L) - 1` |
| 3 | i < j? | 4: `while i < j:` |
| 4 | L[i], L[j] = L[j], L[i] i = i + 1 j = j - 1 | 5: `L[i], L[j] = L[j], L[i]`; 6: `i = i + 1`; 7: `j = j - 1` |
| 5 | Print L | 8: `print(L)` |

*The screen:*

```text
[50, 40, 30, 20, 10]
```

**Answer.** `i` starts at the first position and `j` at the last. Line 5 swaps the two items (Chapter 8's swap); then both move one place toward the middle. The loop stops when they meet, at the middle item 30, which stays where it is: two swaps for five items.

### Q24: how many times each word appears {#q24}

*Q24 [3].* Write a program that reads a sentence and prints each word once, with the number of times it appears.

![Flowchart of Q24: how many times each word appears: the path of "red cap blue cap red cap" in orange](../../assets/images/ch13/c13-web-q24-path.png){ width="480" }

*The orange path is the run with the input "red cap blue cap red cap".*

```text
 1  s = input("Sentence: ")
 2  words = s.split()
 3  seen = []
 4  for w in words:
 5      if w not in seen:
 6          seen.append(w)
 7          print(w, words.count(w))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ")` |
| 3 | words = s.split() seen = [] | 2: `words = s.split()`; 3: `seen = []` |
| 4 | Take the items of words | 4: `for w in words:` |
| 5 | An item left? | 4: `for w in words:` |
| 6 | w = the next item | 4: `for w in words:` |
| 7 | w not in seen? | 5: `if w not in seen:` |
| 8 | seen.append(w) | 6: `seen.append(w)` |
| 9 | Print w, words.count(w) | 7: `print(w, words.count(w))` |

*The screen for "red cap blue cap red cap":*

```text
Sentence: red cap blue cap red cap
red 2
cap 3
blue 1
```

**Answer.** `split()` makes the list of words; then Program 3's way (13.10): `seen` keeps the words already counted, and `count()` counts each one in the whole list, the first time it is met.

*Other inputs:* "a b a" → `a 2` / `b 1`.

### Q25: swap each multiple of 7 with the next number {#q25}

*Q25 [3].* Write a program that swaps each number divisible by 7 in a list with the number after it.

![Flowchart of Q25: swap each multiple of 7 with the next number: its path in orange](../../assets/images/ch13/c13-web-q25-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [3, 21, 5, 14, 8, 9]
 2  i = 0
 3  while i < len(L) - 1:
 4      if L[i] % 7 == 0:
 5          L[i], L[i + 1] = L[i + 1], L[i]
 6          i = i + 2
 7      else:
 8          i = i + 1
 9  print(L)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [3, 21, 5, 14, 8, 9] i = 0 | 1: `L = [3, 21, 5, 14, 8, 9]`; 2: `i = 0` |
| 3 | i < len(L) - 1? | 3: `while i < len(L) - 1:` |
| 4 | L[i] % 7 == 0? | 4: `if L[i] % 7 == 0:` |
| 5 | L[i], L[i + 1] = L[i + 1], L[i] i = i + 2 | 5: `L[i], L[i + 1] = L[i + 1], L[i]`; 6: `i = i + 2` |
| 6 | i = i + 1 | 8: `i = i + 1` |
| 7 | Print L | 9: `print(L)` |

*The screen:*

```text
[3, 5, 21, 8, 14, 9]
```

**Answer.** 21 changes places with 5, and 14 with 8. After a swap, line 6 jumps two places: the number divisible by 7 now stands at `i + 1`, and without the jump it would be found again and swapped back. The loop stops at the last-but-one position: the last item has no number after it, so a number divisible by 7 at the end stays where it is.

### Q26: the numbers ending in 3 {#q26}

*Q26 [2].* Write a program that finds the total of the numbers in a list that end with the digit 3.

![Flowchart of Q26: the numbers ending in 3: its path in orange](../../assets/images/ch13/c13-web-q26-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  L = [13, 25, 3, 43, 30]
 2  total = 0
 3  for n in L:
 4      if n % 10 == 3:
 5          total = total + n
 6  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [13, 25, 3, 43, 30] total = 0 | 1: `L = [13, 25, 3, 43, 30]`; 2: `total = 0` |
| 3 | Take the items of L | 3: `for n in L:` |
| 4 | An item left? | 3: `for n in L:` |
| 5 | n = the next item | 3: `for n in L:` |
| 6 | n % 10 == 3? | 4: `if n % 10 == 3:` |
| 7 | total = total + n | 5: `total = total + n` |
| 8 | Print "Total:", total | 6: `print("Total:", total)` |

*The screen:*

```text
Total: 59
```

**Answer.** `n % 10` is the last digit of a whole number (Chapter 8): 13, 3 and 43 end with 3, and 13 + 3 + 43 = 59.

### Q27: every position of a product code {#q27}

*Q27 [4].* Write a program that reads a list of product codes, typed on one line, and a code to look for, and prints **every** position where the code appears, or "not found".

![Flowchart of Q27: every position of a product code: the path of "TSH JNS TSH CAP TSH", "TSH" in orange](../../assets/images/ch13/c13-web-q27-path.png){ width="480" }

*The orange path is the run with the input "TSH JNS TSH CAP TSH", "TSH".*

```text
 1  codes = input("Codes: ").split()
 2  k = input("Look for: ")
 3  found = False
 4  for i in range(len(codes)):
 5      if codes[i] == k:
 6          print(k, "at position", i)
 7          found = True
 8  if not found:
 9      print(k, "not found")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input codes | 1: `codes = input("Codes: ").split()` |
| 3 | codes = codes.split() | 1: `codes = input("Codes: ").split()` |
| 4 | Input k | 2: `k = input("Look for: ")` |
| 5 | found = False | 3: `found = False` |
| 6 | i = 0 | 4: `for i in range(len(codes)):` |
| 7 | i < len(codes)? | 4: `for i in range(len(codes)):` |
| 8 | codes[i] == k? | 5: `if codes[i] == k:` |
| 9 | Print k, "at position", i | 6: `print(k, "at position", i)` |
| 10 | found = True | 7: `found = True` |
| 11 | i = i + 1 | 4: `for i in range(len(codes)):` |
| 12 | not found? | 8: `if not found:` |
| 13 | Print k, "not found" | 9: `print(k, "not found")` |

*The screen for "TSH JNS TSH CAP TSH", "TSH":*

```text
Codes: TSH JNS TSH CAP TSH
Look for: TSH
TSH at position 0
TSH at position 2
TSH at position 4
```

**Answer.** A linear search without `break`: every position is looked at. `found` remembers whether anything was printed, so "not found" is printed only when there was no match.

*Other inputs:* "TSH JNS", "CAP" → `CAP not found`.

### Q28: the mean, and how many are greater {#q28}

*Q28 [4].* Write a program that reads n numbers into a list, then prints their mean and how many of the numbers are greater than the mean.

![Flowchart of Q28: the mean, and how many are greater: the path of "5", "60", "75", "40", "90", "85" in orange](../../assets/images/ch13/c13-web-q28-path.png){ width="480" }

*The orange path is the run with the input "5", "60", "75", "40", "90", "85".*

```text
 1  n = int(input("How many? "))
 2  nums = []
 3  for i in range(n):
 4      nums.append(int(input("Number: ")))
 5  mean = sum(nums) / n
 6  above = 0
 7  for x in nums:
 8      if x > mean:
 9          above = above + 1
10  print("Mean:", mean)
11  print("Above the mean:", above)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many? "))` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input number | 4: `nums.append(int(input("Number: ")))` |
| 7 | nums.append(number) | 4: `nums.append(int(input("Number: ")))` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | mean = sum(nums) / n above = 0 | 5: `mean = sum(nums) / n`; 6: `above = 0` |
| 10 | Take the items of nums | 7: `for x in nums:` |
| 11 | An item left? | 7: `for x in nums:` |
| 12 | x = the next item | 7: `for x in nums:` |
| 13 | x > mean? | 8: `if x > mean:` |
| 14 | above = above + 1 | 9: `above = above + 1` |
| 15 | Print "Mean:", mean | 10: `print("Mean:", mean)` |
| 16 | Print "Above the mean:", above | 11: `print("Above the mean:", above)` |

*Box note:* the line `nums.append(int(input(...)))` is drawn as two boxes: the input, which the flowchart calls `number`, then `nums.append(number)`.

*The screen for "5", "60", "75", "40", "90", "85":*

```text
How many? 5
Number: 60
Number: 75
Number: 40
Number: 90
Number: 85
Mean: 70.0
Above the mean: 3
```

**Answer.** Two loops: the first reads the numbers, the second compares each with the mean, which is known only after all of them are in the list. For 60, 75, 40, 90, 85 the mean is 70.0, and three numbers are greater.

*Other inputs:* "3", "10", "20", "30" → `Mean: 20.0` / `Above the mean: 1`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
