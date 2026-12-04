# Online for 14.9: programs with tuples

*Chapter 14 · section 14.9. The flowcharts of the four programs of the section; more programs, each with its flowchart and runs; and NCERT's programming problem 2.*

**How the programs read a tuple.** The programs below that read numbers start with the three lines of section 14.2's online page: start with the empty tuple, and for each word of the typed line join its `int()` to the tuple.

## The four programs of section 14.9

Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Maximum, minimum and mean (14.9, `stats.py`) {#stats}

*In the book: section 14.9.* The items sold on each day of last week are `sales = (12, 7, 15, 9, 15, 4, 11)`. Find the largest and the smallest numbers and the mean with one loop, and check them with `max()`, `min()` and `sum()`.

![Flowchart of Maximum, minimum and mean (14.9, stats.py): its path in orange](../../assets/images/ch14/c14-web-stats-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sales = (12, 7, 15, 9, 15, 4, 11)
 2  big, small = sales[0], sales[0]
 3  total = 0
 4  for n in sales:
 5      if n > big:
 6          big = n
 7      if n < small:
 8          small = n
 9      total = total + n
10  print("Largest:", big, "Smallest:", small)
11  print("Mean:", round(total / len(sales), 2))
12  print(max(sales), min(sales), sum(sales))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sales = (12, 7, 15, 9, 15, 4, 11) big, small = sales[0], sales[0] total = 0 | 1: `sales = (12, 7, 15, 9, 15, 4, 11)`; 2: `big, small = sales[0], sales[0]`; 3: `total = 0` |
| 3 | Take the items of sales | 4: `for n in sales:` |
| 4 | An item left? | 4: `for n in sales:` |
| 5 | n = the next item | 4: `for n in sales:` |
| 6 | n > big? | 5: `if n > big:` |
| 7 | big = n | 6: `big = n` |
| 8 | n < small? | 7: `if n < small:` |
| 9 | small = n | 8: `small = n` |
| 10 | total = total + n | 9: `total = total + n` |
| 11 | Print "Largest:", big, "Smallest:", small | 10: `print("Largest:", big, "Smallest:", small)` |
| 12 | Print "Mean:", round(total / len(sales), 2) | 11: `print("Mean:", round(total / len(sales), 2))` |
| 13 | Print max(sales), min(sales), sum(sales) | 12: `print(max(sales), min(sales), sum(sales))` |

*The screen:*

```text
Largest: 15 Smallest: 4
Mean: 10.43
15 4 73
```

**Answer.** `big` and `small` start at the **first item** with one tuple assignment, never at 0.

### Linear search (14.9, `search.py`) {#search}

*In the book: section 14.9.* The order numbers placed today are `("ORD-1021", "ORD-1027", "ORD-1033", "ORD-1040")`. Read an order number and print its position, or say that it is not in the tuple (a linear search).

![Flowchart of Linear search (14.9, search.py): the path of "ORD-1033" in orange](../../assets/images/ch14/c14-web-search-path.png){ width="480" }

*The orange path is the run with the input "ORD-1033".*

```text
 1  orders = ("ORD-1021", "ORD-1027",
 2            "ORD-1033", "ORD-1040")
 3  k = input("Order number: ")
 4  pos = -1
 5  for i in range(len(orders)):
 6      if orders[i] == k:
 7          pos = i
 8          break
 9  if pos == -1:
10      print(k, "is not in the tuple")
11  else:
12      print(k, "found at position", pos)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | orders = ("ORD-1021", "ORD-1027",           "ORD-1033", "ORD-1040") | 1: `orders = ("ORD-1021", "ORD-1027",` |
| 3 | Input k | 3: `k = input("Order number: ")` |
| 4 | pos = -1 | 4: `pos = -1` |
| 5 | i = 0 | 5: `for i in range(len(orders)):` |
| 6 | i < len(orders)? | 5: `for i in range(len(orders)):` |
| 7 | orders[i] == k? | 6: `if orders[i] == k:` |
| 8 | pos = i | 7: `pos = i` |
| 9 | i = i + 1 | 5: `for i in range(len(orders)):` |
| 10 | pos == -1? | 9: `if pos == -1:` |
| 11 | Print k, "is not in the tuple" | 10: `print(k, "is not in the tuple")` |
| 12 | Print k, "found at position", pos | 12: `print(k, "found at position", pos)` |

*The screen for "ORD-1033":*

```text
Order number: ORD-1033
ORD-1033 found at position 2
```

**Answer.** `break` stops the loop at the first match; `pos = -1` before the loop means "not found yet".

*Other inputs:* "ORD-1099" → `ORD-1099 is not in the tuple`; "ORD-1021" → `ORD-1021 found at position 0`.

### The frequency of each item (14.9, `frequency.py`) {#frequency}

*In the book: section 14.9.* Last week's ratings are `ratings = (5, 4, 5, 3, 4, 5, 2, 4)`. Print each rating once, with how many times it appears, in the order the ratings first appear.

![Flowchart of The frequency of each item (14.9, frequency.py): its path in orange](../../assets/images/ch14/c14-web-frequency-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  ratings = (5, 4, 5, 3, 4, 5, 2, 4)
 2  seen = []
 3  for r in ratings:
 4      if r not in seen:
 5          seen.append(r)
 6          print(r, ratings.count(r))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | ratings = (5, 4, 5, 3, 4, 5, 2, 4) seen = [] | 1: `ratings = (5, 4, 5, 3, 4, 5, 2, 4)`; 2: `seen = []` |
| 3 | Take the items of ratings | 3: `for r in ratings:` |
| 4 | An item left? | 3: `for r in ratings:` |
| 5 | r = the next item | 3: `for r in ratings:` |
| 6 | r not in seen? | 4: `if r not in seen:` |
| 7 | seen.append(r) | 5: `seen.append(r)` |
| 8 | Print r, ratings.count(r) | 6: `print(r, ratings.count(r))` |

*The screen:*

```text
5 3
4 3
3 1
2 1
```

**Answer.** `seen` is a **list**, because it grows; `ratings.count(r)` counts all the appearances at once.

### Reading values into a tuple (14.9, `read_prices.py`) {#read-prices}

*In the book: section 14.9.* Read how many prices there are, then the prices one by one; keep them in a tuple and print the tuple and the total.

![Flowchart of Reading values into a tuple (14.9, read_prices.py): the path of "3", "499", "1299", "299" in orange](../../assets/images/ch14/c14-web-read-prices-path.png){ width="480" }

*The orange path is the run with the input "3", "499", "1299", "299".*

```text
 1  n = int(input("How many prices? "))
 2  prices = ()
 3  for i in range(n):
 4      p = int(input("Price: "))
 5      prices = prices + (p,)
 6  print(prices)
 7  print("Total:", sum(prices))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many prices? "))` |
| 3 | prices = () | 2: `prices = ()` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input p | 4: `p = int(input("Price: "))` |
| 7 | prices = prices + (p,) | 5: `prices = prices + (p,)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Print prices | 6: `print(prices)` |
| 10 | Print "Total:", sum(prices) | 7: `print("Total:", sum(prices))` |

*The screen for "3", "499", "1299", "299":*

```text
How many prices? 3
Price: 499
Price: 1299
Price: 299
(499, 1299, 299)
Total: 2097
```

**Answer.** A tuple cannot grow: each iteration makes a new tuple, the old one joined to `(p,)`.

*Other inputs:* "0" → `()` / `Total: 0`; "1", "349" → `(349,)` / `Total: 349`.

## More programs

Each uses a pattern of the chapter: "the largest so far", a tuple's `count()` and `index()`, or a loop over the positions. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### The second largest number {#second}

*Online.* Read numbers typed on one line into a tuple and print the largest and the second largest **different** value (or say there is none).

![Flowchart of The second largest number: the path of "40 25 40 10" in orange](../../assets/images/ch14/c14-web-second-path.png){ width="480" }

*The orange path is the run with the input "40 25 40 10".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  big = max(T)
 5  second = None
 6  for n in T:
 7      if n != big:
 8          if second is None or n > second:
 9              second = n
10  if second is None:
11      print("No second largest: all items are", big)
12  else:
13      print("Largest:", big, "Second largest:", second)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | big = max(T) second = None | 4: `big = max(T)`; 5: `second = None` |
| 9 | Take the items of T | 6: `for n in T:` |
| 10 | An item left? | 6: `for n in T:` |
| 11 | n = the next item | 6: `for n in T:` |
| 12 | n ≠ big? | 7: `if n != big:` |
| 13 | second is None or n > second? | 8: `if second is None or n > second:` |
| 14 | second = n | 9: `second = n` |
| 15 | second is None? | 10: `if second is None:` |
| 16 | Print "No second largest: all items are", big | 11: `print("No second largest: all items are", big)` |
| 17 | Print "Largest:", big, "Second largest:", second | 13: `print("Largest:", big, "Second largest:", second)` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "40 25 40 10":*

```text
Numbers: 40 25 40 10
Largest: 40 Second largest: 25
```

**Answer.** `second` starts at `None`, meaning "none found yet". Items equal to the largest are skipped, so for 40, 25, 40, 10 the second largest is 25.

*Other inputs:* "12 7 15 9" → `Largest: 15 Second largest: 12`; "5 5" → `No second largest: all items are 5`.

### The second largest by sorting: the trap {#second-sorted}

*Online, the common mistake.* The second largest **with the common mistake**: `sorted(T)[-2]`.

![Flowchart of The second largest by sorting: the trap: the path of "40 25 40 10" in orange](../../assets/images/ch14/c14-web-second-sorted-path.png){ width="480" }

*The orange path is the run with the input "40 25 40 10".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  print("Second largest:", sorted(T)[-2])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | Print "Second largest:", sorted(T)[-2] | 4: `print("Second largest:", sorted(T)[-2])` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "40 25 40 10":*

```text
Numbers: 40 25 40 10
Second largest: 40
```

**Answer.** For 40, 25, 40, 10 it prints 40: the sorted list is `[10, 25, 40, 40]`, and position −2 holds the second 40. `sorted(T)[-2]` is right only when the largest appears once.

*Other inputs:* "12 7 15 9" → `Second largest: 12`.

### Is any item repeated? {#repeated}

*Online.* Read numbers typed on one line into a tuple and say whether any item appears more than once.

![Flowchart of Is any item repeated?: the path of "12 7 15 7 4" in orange](../../assets/images/ch14/c14-web-repeated-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 7 4".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  found = False
 5  for n in T:
 6      if T.count(n) > 1:
 7          found = True
 8          break
 9  if found:
10      print("Repeated item:", n)
11  else:
12      print("No item is repeated")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | found = False | 4: `found = False` |
| 9 | Take the items of T | 5: `for n in T:` |
| 10 | An item left? | 5: `for n in T:` |
| 11 | n = the next item | 5: `for n in T:` |
| 12 | T.count(n) > 1? | 6: `if T.count(n) > 1:` |
| 13 | found = True | 7: `found = True` |
| 14 | found? | 9: `if found:` |
| 15 | Print "Repeated item:", n | 10: `print("Repeated item:", n)` |
| 16 | Print "No item is repeated" | 12: `print("No item is repeated")` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "12 7 15 7 4":*

```text
Numbers: 12 7 15 7 4
Repeated item: 7
```

**Answer.** `T.count(n) > 1` finds an item that appears again; `break` stops at the first such item.

*Other inputs:* "3 8 1" → `No item is repeated`.

### Is the largest there more than once? {#many-largest}

*Online.* Read numbers typed on one line into a tuple and say whether the largest appears more than once.

![Flowchart of Is the largest there more than once?: the path of "9 4 9 2" in orange](../../assets/images/ch14/c14-web-many-largest-path.png){ width="480" }

*The orange path is the run with the input "9 4 9 2".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  big = max(T)
 5  k = T.count(big)
 6  if k > 1:
 7      print("The largest,", big, "appears", k, "times")
 8  else:
 9      print("Only one largest:", big)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | big = max(T) k = T.count(big) | 4: `big = max(T)`; 5: `k = T.count(big)` |
| 9 | k > 1? | 6: `if k > 1:` |
| 10 | Print "The largest,", big, "appears", k, "times" | 7: `print("The largest,", big, "appears", k, "times")` |
| 11 | Print "Only one largest:", big | 9: `print("Only one largest:", big)` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "9 4 9 2":*

```text
Numbers: 9 4 9 2
The largest, 9 appears 2 times
```

**Answer.** `max()` finds the largest; `count()` says how many times it appears.

*Other inputs:* "3 8 1" → `Only one largest: 8`.

### Is the smallest in the first half? {#first-half}

*Online.* Read numbers typed on one line into a tuple and say whether the smallest is in the first half of the tuple.

![Flowchart of Is the smallest in the first half?: the path of "8 2 9 7 6 5" in orange](../../assets/images/ch14/c14-web-first-half-path.png){ width="480" }

*The orange path is the run with the input "8 2 9 7 6 5".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  pos = T.index(min(T))
 5  if pos < len(T) // 2:
 6      print("The smallest is in the first half, at", pos)
 7  else:
 8      print("The smallest is not in the first half; it is at", pos)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | pos = T.index(min(T)) | 4: `pos = T.index(min(T))` |
| 9 | pos < len(T) // 2? | 5: `if pos < len(T) // 2:` |
| 10 | Print "The smallest is in the first half, at", pos | 6: `print("The smallest is in the first half, at", pos)` |
| 11 | Print "The smallest is not in the first half; it is at", pos | 8: `print("The smallest is not in the first half; it is at", pos)` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "8 2 9 7 6 5":*

```text
Numbers: 8 2 9 7 6 5
The smallest is in the first half, at 1
```

**Answer.** `T.index(min(T))` is the position of the first smallest item; the first half is the positions below `len(T) // 2`.

*Other inputs:* "8 9 7 2" → `The smallest is not in the first half; it is at 3`.

### Is the tuple in descending order? {#descending}

*Online.* Read numbers typed on one line into a tuple and say whether it is in descending order (each item at least as large as the next).

![Flowchart of Is the tuple in descending order?: the path of "9 7 7 3" in orange](../../assets/images/ch14/c14-web-descending-path.png){ width="480" }

*The orange path is the run with the input "9 7 7 3".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  ok = True
 5  for i in range(len(T) - 1):
 6      if T[i] < T[i + 1]:
 7          ok = False
 8          break
 9  if ok:
10      print("In descending order")
11  else:
12      print("Not in descending order")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | ok = True | 4: `ok = True` |
| 9 | i = 0 | 5: `for i in range(len(T) - 1):` |
| 10 | i < len(T) - 1? | 5: `for i in range(len(T) - 1):` |
| 11 | T[i] < T[i + 1]? | 6: `if T[i] < T[i + 1]:` |
| 12 | ok = False | 7: `ok = False` |
| 13 | i = i + 1 | 5: `for i in range(len(T) - 1):` |
| 14 | ok? | 9: `if ok:` |
| 15 | Print "In descending order" | 10: `print("In descending order")` |
| 16 | Print "Not in descending order" | 12: `print("Not in descending order")` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "9 7 7 3":*

```text
Numbers: 9 7 7 3
In descending order
```

**Answer.** Each item is compared with the next: positions 0 to `len(T) - 2`. One pair in the wrong order is enough to say no, so `break` stops there. A tuple of one item is in order.

*Other inputs:* "9 4 6 1" → `Not in descending order`; "5" → `In descending order`.

### Are all the items the same? {#all-same}

*Online.* Read numbers typed on one line into a tuple and say whether all its items are the same.

![Flowchart of Are all the items the same?: the path of "23 23 23 23" in orange](../../assets/images/ch14/c14-web-all-same-path.png){ width="480" }

*The orange path is the run with the input "23 23 23 23".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  if T.count(T[0]) == len(T):
 5      print("All the items are the same")
 6  else:
 7      print("The items are not all the same")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | T.count(T[0]) == len(T)? | 4: `if T.count(T[0]) == len(T):` |
| 9 | Print "All the items are the same" | 5: `print("All the items are the same")` |
| 10 | Print "The items are not all the same" | 7: `print("The items are not all the same")` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "23 23 23 23":*

```text
Numbers: 23 23 23 23
All the items are the same
```

**Answer.** All the items are the same exactly when the first item's count is the number of items.

*Other inputs:* "23 23 32" → `The items are not all the same`.

### A grade from five marks {#grade}

*Online.* Read five marks typed on one line into a tuple and print the average and a grade: A for 75 or more, B for 60 or more, C for 33 or more, F otherwise.

![Flowchart of A grade from five marks: the path of "78 85 62 90 71" in orange](../../assets/images/ch14/c14-web-grade-path.png){ width="480" }

*The orange path is the run with the input "78 85 62 90 71".*

```text
 1  m = ()
 2  for w in input("Five marks: ").split():
 3      m = m + (int(w),)
 4  avg = sum(m) / len(m)
 5  if avg >= 75:
 6      grade = "A"
 7  elif avg >= 60:
 8      grade = "B"
 9  elif avg >= 33:
10      grade = "C"
11  else:
12      grade = "F"
13  print("Average:", avg, "Grade:", grade)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | m = () | 1: `m = ()` |
| 3 | Input line | 2: `for w in input("Five marks: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Five marks: ").split():` |
| 5 | An item left? | 2: `for w in input("Five marks: ").split():` |
| 6 | w = the next item | 2: `for w in input("Five marks: ").split():` |
| 7 | m = m + (int(w),) | 3: `m = m + (int(w),)` |
| 8 | avg = sum(m) / len(m) | 4: `avg = sum(m) / len(m)` |
| 9 | avg ≥ 75? | 5: `if avg >= 75:` |
| 10 | grade = "A" | 6: `grade = "A"` |
| 11 | avg ≥ 60? | 7: `elif avg >= 60:` |
| 12 | grade = "B" | 8: `grade = "B"` |
| 13 | avg ≥ 33? | 9: `elif avg >= 33:` |
| 14 | grade = "C" | 10: `grade = "C"` |
| 15 | grade = "F" | 12: `grade = "F"` |
| 16 | Print "Average:", avg, "Grade:", grade | 13: `print("Average:", avg, "Grade:", grade)` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "78 85 62 90 71":*

```text
Five marks: 78 85 62 90 71
Average: 77.2 Grade: A
```

**Answer.** The `elif` chain (Chapter 9) tests from the highest grade down, so the first true test decides.

*Other inputs:* "40 35 52 30 28" → `Average: 37.0 Grade: C`; "20 30 25 31 10" → `Average: 23.2 Grade: F`.

### How many items lie in a range? {#in-range}

*Online.* Read numbers typed on one line into a tuple, then two numbers *from* and *to*; count the items that lie from *from* to *to*, both included.

![Flowchart of How many items lie in a range?: the path of "12 7 15 9 15 4 11", "9", "12" in orange](../../assets/images/ch14/c14-web-in-range-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 9 15 4 11", "9", "12".*

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  lo = int(input("From: "))
 5  hi = int(input("To: "))
 6  count = 0
 7  for n in T:
 8      if lo <= n <= hi:
 9          count = count + 1
10  print(count, "items from", lo, "to", hi)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | T = () | 1: `T = ()` |
| 3 | Input line | 2: `for w in input("Numbers: ").split():` |
| 4 | Take the items of line.split() | 2: `for w in input("Numbers: ").split():` |
| 5 | An item left? | 2: `for w in input("Numbers: ").split():` |
| 6 | w = the next item | 2: `for w in input("Numbers: ").split():` |
| 7 | T = T + (int(w),) | 3: `T = T + (int(w),)` |
| 8 | Input lo, hi | 4: `lo = int(input("From: "))`; 5: `hi = int(input("To: "))` |
| 9 | count = 0 | 6: `count = 0` |
| 10 | Take the items of T | 7: `for n in T:` |
| 11 | An item left? | 7: `for n in T:` |
| 12 | n = the next item | 7: `for n in T:` |
| 13 | lo ≤ n ≤ hi? | 8: `if lo <= n <= hi:` |
| 14 | count = count + 1 | 9: `count = count + 1` |
| 15 | Print count, "items from", lo, "to", hi | 10: `print(count, "items from", lo, "to", hi)` |

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "12 7 15 9 15 4 11", "9", "12":*

```text
Numbers: 12 7 15 9 15 4 11
From: 9
To: 12
3 items from 9 to 12
```

**Answer.** `lo <= n <= hi` is a chained comparison (Chapter 8): both ends are included.

*Other inputs:* "1 2", "5", "9" → `0 items from 5 to 9`.

### The items common to two tuples {#common}

*Online.* Read two lines of words into two tuples and make a tuple of the words that are in both, each once.

![Flowchart of The items common to two tuples: the path of "S M L XL", "M XL XXL M" in orange](../../assets/images/ch14/c14-web-common-path.png){ width="480" }

*The orange path is the run with the input "S M L XL", "M XL XXL M".*

```text
 1  line = input("First: ")
 2  a = tuple(line.split())
 3  line = input("Second: ")
 4  b = tuple(line.split())
 5  both = ()
 6  for x in a:
 7      if x in b and x not in both:
 8          both = both + (x,)
 9  print(both)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("First: ")` |
| 3 | a = tuple(line.split()) | 2: `a = tuple(line.split())` |
| 4 | Input line | 3: `line = input("Second: ")` |
| 5 | b = tuple(line.split()) both = () | 4: `b = tuple(line.split())`; 5: `both = ()` |
| 6 | Take the items of a | 6: `for x in a:` |
| 7 | An item left? | 6: `for x in a:` |
| 8 | x = the next item | 6: `for x in a:` |
| 9 | x in b and x not in both? | 7: `if x in b and x not in both:` |
| 10 | both = both + (x,) | 8: `both = both + (x,)` |
| 11 | Print both | 9: `print(both)` |

*The screen for "S M L XL", "M XL XXL M":*

```text
First: S M L XL
Second: M XL XXL M
('M', 'XL')
```

**Answer.** `x not in both` keeps each common word once, even if it appears twice in a tuple.

*Other inputs:* "S", "M" → `()`.

## NCERT's programming problem 2

NCERT's problems ask for a program in its words; here it is in ours. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### NCERT's problem 2: is the name in the tuple? {#ncert-2}

*NCERT's programming problem 2, our words.* Read the names of n students into a tuple, then read a name and say whether that student is in the tuple.

![Flowchart of NCERT's problem 2: is the name in the tuple?: the path of "3", "Riya", "Aman", "Geet", "Aman" in orange](../../assets/images/ch14/c14-web-ncert-2-path.png){ width="480" }

*The orange path is the run with the input "3", "Riya", "Aman", "Geet", "Aman".*

```text
 1  names = ()
 2  n = int(input("How many students? "))
 3  for i in range(n):
 4      name = input("Name: ")
 5      names = names + (name,)
 6  x = input("Name to find: ")
 7  if x in names:
 8      print(x, "is in the tuple")
 9  else:
10      print(x, "is not in the tuple")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | names = () | 1: `names = ()` |
| 3 | Input n | 2: `n = int(input("How many students? "))` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input name | 4: `name = input("Name: ")` |
| 7 | names = names + (name,) | 5: `names = names + (name,)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Input x | 6: `x = input("Name to find: ")` |
| 10 | x in names? | 7: `if x in names:` |
| 11 | Print x, "is in the tuple" | 8: `print(x, "is in the tuple")` |
| 12 | Print x, "is not in the tuple" | 10: `print(x, "is not in the tuple")` |

*The screen for "3", "Riya", "Aman", "Geet", "Aman":*

```text
How many students? 3
Name: Riya
Name: Aman
Name: Geet
Name to find: Aman
Aman is in the tuple
```

**Answer.** The names are read into a tuple one by one, as in `read_prices.py`; then `in` answers the question.

*Other inputs:* "2", "Riya", "Aman", "Ravi" → `Ravi is not in the tuple`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
