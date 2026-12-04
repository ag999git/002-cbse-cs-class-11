# Online for 13.10: programs with lists

*Chapter 13 · section 13.10. The flowcharts of the five programs of the section; more programs, each with its flowchart and runs; and NCERT's programming problems answered without user-defined functions.*

**How the programs read a list.** The programs below that read numbers start with the four lines of `sales_line.py` (section 13.9): read the line, start an empty list, and for each word of the line append its `int()`. Programs that read words use `input(...).split()` alone.

## The five programs of section 13.10

Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Maximum, minimum and mean (13.10, `stats.py`) {#stats}

*In the book: section 13.10.* Find the largest, the smallest and the mean of `sales = [12, 7, 15, 9, 15, 4, 11]` with one loop, and check them with `max()`, `min()` and `sum()`.

![Flowchart of Maximum, minimum and mean (13.10, stats.py): its path in orange](../../assets/images/ch13/c13-web-stats-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sales = [12, 7, 15, 9, 15, 4, 11]
 2  big = sales[0]
 3  small = sales[0]
 4  total = 0
 5  for n in sales:
 6      if n > big:
 7          big = n
 8      if n < small:
 9          small = n
10      total = total + n
11  print("Largest:", big, "Smallest:", small)
12  print("Mean:", round(total / len(sales), 2))
13  print(max(sales), min(sales), sum(sales))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sales = [12, 7, 15, 9, 15, 4, 11] big = sales[0] small = sales[0] | 1: `sales = [12, 7, 15, 9, 15, 4, 11]`; 2: `big = sales[0]`; 3: `small = sales[0]` |
| 3 | total = 0 | 4: `total = 0` |
| 4 | Take the items of sales | 5: `for n in sales:` |
| 5 | An item left? | 5: `for n in sales:` |
| 6 | n = the next item | 5: `for n in sales:` |
| 7 | n > big? | 6: `if n > big:` |
| 8 | big = n | 7: `big = n` |
| 9 | n < small? | 8: `if n < small:` |
| 10 | small = n | 9: `small = n` |
| 11 | total = total + n | 10: `total = total + n` |
| 12 | Print "Largest:", big, "Smallest:", small | 11: `print("Largest:", big, "Smallest:", small)` |
| 13 | Print "Mean:", round(total / len(sales), 2) | 12: `print("Mean:", round(total / len(sales), 2))` |
| 14 | Print max(sales), min(sales), sum(sales) | 13: `print(max(sales), min(sales), sum(sales))` |

*The screen:*

```text
Largest: 15 Smallest: 4
Mean: 10.43
15 4 73
```

**Answer.** `big` and `small` start at the **first item** (not at 0), so the program also works for numbers that are all negative. One loop does the three jobs.

### Linear search (13.10, `search.py`) {#search}

*In the book: section 13.10.* Read a number and find the position where it first appears in `sales`, or say it is not there (a linear search).

![Flowchart of Linear search (13.10, search.py): the path of "9" in orange](../../assets/images/ch13/c13-web-search-path.png){ width="480" }

*The orange path is the run with the input "9".*

```text
 1  sales = [12, 7, 15, 9, 15, 4, 11]
 2  k = int(input("Look for: "))
 3  pos = -1
 4  for i in range(len(sales)):
 5      if sales[i] == k:
 6          pos = i
 7          break
 8  if pos == -1:
 9      print(k, "is not in the list")
10  else:
11      print(k, "found at position", pos)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sales = [12, 7, 15, 9, 15, 4, 11] | 1: `sales = [12, 7, 15, 9, 15, 4, 11]` |
| 3 | Input k | 2: `k = int(input("Look for: "))` |
| 4 | pos = -1 | 3: `pos = -1` |
| 5 | i = 0 | 4: `for i in range(len(sales)):` |
| 6 | i < len(sales)? | 4: `for i in range(len(sales)):` |
| 7 | sales[i] == k? | 5: `if sales[i] == k:` |
| 8 | pos = i | 6: `pos = i` |
| 9 | i = i + 1 | 4: `for i in range(len(sales)):` |
| 10 | pos == -1? | 8: `if pos == -1:` |
| 11 | Print k, "is not in the list" | 9: `print(k, "is not in the list")` |
| 12 | Print k, "found at position", pos | 11: `print(k, "found at position", pos)` |

*The screen for "9":*

```text
Look for: 9
9 found at position 3
```

**Answer.** `break` stops the loop at the first match; `pos = -1` before the loop means "not found yet".

*Other inputs:* "15" → `15 found at position 2`; "8" → `8 is not in the list`.

### The frequency of each item (13.10, `frequency.py`) {#frequency}

*In the book: section 13.10.* Print each size of `sizes = ["M", "L", "M", "S", "M", "L"]` once, with how many times it was sold.

![Flowchart of The frequency of each item (13.10, frequency.py): its path in orange](../../assets/images/ch13/c13-web-frequency-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sizes = ["M", "L", "M", "S", "M", "L"]
 2  seen = []
 3  for s in sizes:
 4      if s not in seen:
 5          seen.append(s)
 6          print(s, sizes.count(s))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sizes = ["M", "L", "M", "S", "M", "L"] seen = [] | 1: `sizes = ["M", "L", "M", "S", "M", "L"]`; 2: `seen = []` |
| 3 | Take the items of sizes | 3: `for s in sizes:` |
| 4 | An item left? | 3: `for s in sizes:` |
| 5 | s = the next item | 3: `for s in sizes:` |
| 6 | s not in seen? | 4: `if s not in seen:` |
| 7 | seen.append(s) | 5: `seen.append(s)` |
| 8 | Print s, sizes.count(s) | 6: `print(s, sizes.count(s))` |

*The screen:*

```text
M 3
L 2
S 1
```

**Answer.** `seen` remembers the sizes already printed, so each size is printed once, in the order first met: start empty, loop, append only what is not yet there.

### The items common to two lists (13.10, `common.py`) {#common}

*In the book: section 13.10.* Make a list of the items that are both in the cart and in the wishlist.

![Flowchart of The items common to two lists (13.10, common.py): its path in orange](../../assets/images/ch13/c13-web-common-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  wish = ["Cap", "Belt", "Jeans"]
 3  both = []
 4  for item in cart:
 5      if item in wish:
 6          both.append(item)
 7  print(both)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] wish = ["Cap", "Belt", "Jeans"] both = [] | 1: `cart = ["T-shirt", "Jeans", "Cap"]`; 2: `wish = ["Cap", "Belt", "Jeans"]`; 3: `both = []` |
| 3 | Take the items of cart | 4: `for item in cart:` |
| 4 | An item left? | 4: `for item in cart:` |
| 5 | item = the next item | 4: `for item in cart:` |
| 6 | item in wish? | 5: `if item in wish:` |
| 7 | both.append(item) | 6: `both.append(item)` |
| 8 | Print both | 7: `print(both)` |

*The screen:*

```text
['Jeans', 'Cap']
```

**Answer.** Start empty, loop over one list, append the items that are `in` the other.

### Positive and negative numbers into two lists (13.10, `two_lists.py`) {#two-lists}

*In the book: section 13.10.* Put the positive numbers of `change = [5, -2, 0, 7, -3]` in one list and the negative ones in another (0 goes in neither).

![Flowchart of Positive and negative numbers into two lists (13.10, two_lists.py): its path in orange](../../assets/images/ch13/c13-web-two-lists-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  change = [5, -2, 0, 7, -3]
 2  pos = []
 3  neg = []
 4  for n in change:
 5      if n > 0:
 6          pos.append(n)
 7      elif n < 0:
 8          neg.append(n)
 9  print("Positive:", pos)
10  print("Negative:", neg)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | change = [5, -2, 0, 7, -3] pos = [] neg = [] | 1: `change = [5, -2, 0, 7, -3]`; 2: `pos = []`; 3: `neg = []` |
| 3 | Take the items of change | 4: `for n in change:` |
| 4 | An item left? | 4: `for n in change:` |
| 5 | n = the next item | 4: `for n in change:` |
| 6 | n > 0? | 5: `if n > 0:` |
| 7 | pos.append(n) | 6: `pos.append(n)` |
| 8 | n < 0? | 7: `elif n < 0:` |
| 9 | neg.append(n) | 8: `neg.append(n)` |
| 10 | Print "Positive:", pos | 9: `print("Positive:", pos)` |
| 11 | Print "Negative:", neg | 10: `print("Negative:", neg)` |

*The screen:*

```text
Positive: [5, 7]
Negative: [-2, -3]
```

**Answer.** Two lists built in one loop; `elif` leaves 0 out of both.

## More programs

Each is a pattern of the chapter: "the largest so far", "start empty, loop, append", or a loop over the positions. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### The second largest number {#second}

*Online.* Read numbers typed on one line (at least two) and print the largest and the second largest, with one loop.

![Flowchart of The second largest number: the path of "12 7 15 9 15 4" in orange](../../assets/images/ch13/c13-web-second-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 9 15 4".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  big = max(nums[0], nums[1])
 6  second = min(nums[0], nums[1])
 7  for n in nums[2:]:
 8      if n > big:
 9          second = big
10          big = n
11      elif n > second:
12          second = n
13  print("Largest:", big, "Second largest:", second)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | big = max(nums[0], nums[1]) second = min(nums[0], nums[1]) | 5: `big = max(nums[0], nums[1])`; 6: `second = min(nums[0], nums[1])` |
| 9 | Take the items of nums[2:] | 7: `for n in nums[2:]:` |
| 10 | An item left? | 7: `for n in nums[2:]:` |
| 11 | n = the next item | 7: `for n in nums[2:]:` |
| 12 | n > big? | 8: `if n > big:` |
| 13 | second = big big = n | 9: `second = big`; 10: `big = n` |
| 14 | n > second? | 11: `elif n > second:` |
| 15 | second = n | 12: `second = n` |
| 16 | Print "Largest:", big, "Second largest:", second | 13: `print("Largest:", big, "Second largest:", second)` |

*The screen for "12 7 15 9 15 4":*

```text
Numbers: 12 7 15 9 15 4
Largest: 15 Second largest: 15
```

**Answer.** `big` and `second` start from the first **two** numbers, the larger in `big`. For 9, 3, 5 the second largest is 5.

*Other inputs:* "9 3 5" → `Largest: 9 Second largest: 5`; "3 9" → `Largest: 9 Second largest: 3`.

### The second largest, the trap {#second-wrong}

*Online, the common mistake.* The second largest, **with the common mistake**: `big` and `second` both start at the first number.

![Flowchart of The second largest, the trap: the path of "9 3 5" in orange](../../assets/images/ch13/c13-web-second-wrong-path.png){ width="480" }

*The orange path is the run with the input "9 3 5".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  big = nums[0]
 6  second = nums[0]
 7  for n in nums[1:]:
 8      if n > big:
 9          second = big
10          big = n
11      elif n > second:
12          second = n
13  print("Second largest:", second)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | big = nums[0] second = nums[0] | 5: `big = nums[0]`; 6: `second = nums[0]` |
| 9 | Take the items of nums[1:] | 7: `for n in nums[1:]:` |
| 10 | An item left? | 7: `for n in nums[1:]:` |
| 11 | n = the next item | 7: `for n in nums[1:]:` |
| 12 | n > big? | 8: `if n > big:` |
| 13 | second = big big = n | 9: `second = big`; 10: `big = n` |
| 14 | n > second? | 11: `elif n > second:` |
| 15 | second = n | 12: `second = n` |
| 16 | Print "Second largest:", second | 13: `print("Second largest:", second)` |

*The screen for "9 3 5":*

```text
Numbers: 9 3 5
Second largest: 9
```

**Answer.** For 9, 3, 5 it prints 9: `second` starts at 9, and no later number is greater than 9, so it never changes. A second largest equal to the largest is wrong whenever the largest comes first.

*Other inputs:* "3 9 5" → `Second largest: 5`.

### Remove the repeated items of a list {#repeated}

*Online, ncert problem 6.* Read items typed on one line and print the list with every repeated item removed (the first copy kept).

![Flowchart of Remove the repeated items of a list: the path of "M L M S M L" in orange](../../assets/images/ch13/c13-web-repeated-path.png){ width="480" }

*The orange path is the run with the input "M L M S M L".*

```text
 1  items = input("Items: ").split()
 2  seen = []
 3  for s in items:
 4      if s not in seen:
 5          seen.append(s)
 6  print(seen)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() seen = [] | 1: `items = input("Items: ").split()`; 2: `seen = []` |
| 4 | Take the items of items | 3: `for s in items:` |
| 5 | An item left? | 3: `for s in items:` |
| 6 | s = the next item | 3: `for s in items:` |
| 7 | s not in seen? | 4: `if s not in seen:` |
| 8 | seen.append(s) | 5: `seen.append(s)` |
| 9 | Print seen | 6: `print(seen)` |

*The screen for "M L M S M L":*

```text
Items: M L M S M L
['M', 'L', 'S']
```

**Answer.** The same pattern as Program 3: start empty, loop, append only what is not yet in `seen`.

*Other inputs:* "S" → `['S']`.

### Remove every copy of a value {#remove-all}

*Online.* Read items typed on one line and a value; print the list without any copy of that value.

![Flowchart of Remove every copy of a value: the path of "M L M S M", "M" in orange](../../assets/images/ch13/c13-web-remove-all-path.png){ width="480" }

*The orange path is the run with the input "M L M S M", "M".*

```text
 1  items = input("Items: ").split()
 2  x = input("Remove: ")
 3  kept = []
 4  for s in items:
 5      if s != x:
 6          kept.append(s)
 7  print(kept)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | Input x | 2: `x = input("Remove: ")` |
| 5 | kept = [] | 3: `kept = []` |
| 6 | Take the items of items | 4: `for s in items:` |
| 7 | An item left? | 4: `for s in items:` |
| 8 | s = the next item | 4: `for s in items:` |
| 9 | s ≠ x? | 5: `if s != x:` |
| 10 | kept.append(s) | 6: `kept.append(s)` |
| 11 | Print kept | 7: `print(kept)` |

*The screen for "M L M S M", "M":*

```text
Items: M L M S M
Remove: M
['L', 'S']
```

**Answer.** A new list of the items to keep: never remove items from the list you are looping over (13.6).

*Other inputs:* "M L", "XL" → `['M', 'L']`.

### Swap neighbours {#swap}

*Online.* Read items typed on one line and swap each pair of neighbours: items 0 and 1, items 2 and 3, and so on (an odd last item stays).

![Flowchart of Swap neighbours: the path of "A B C D E F" in orange](../../assets/images/ch13/c13-web-swap-path.png){ width="480" }

*The orange path is the run with the input "A B C D E F".*

```text
 1  items = input("Items: ").split()
 2  for i in range(0, len(items) - 1, 2):
 3      items[i], items[i + 1] = items[i + 1], items[i]
 4  print(items)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | i = 0 | 2: `for i in range(0, len(items) - 1, 2):` |
| 5 | i < len(items) - 1? | 2: `for i in range(0, len(items) - 1, 2):` |
| 6 | items[i], items[i + 1] = items[i + 1], items[i] | 3: `items[i], items[i + 1] = items[i + 1], items[i]` |
| 7 | i = i + 2 | 2: `for i in range(0, len(items) - 1, 2):` |
| 8 | Print items | 4: `print(items)` |

*The screen for "A B C D E F":*

```text
Items: A B C D E F
['B', 'A', 'D', 'C', 'F', 'E']
```

**Answer.** `range(0, len(items) - 1, 2)` gives 0, 2, 4 …; the `- 1` keeps `i + 1` inside the list when the count is odd. `a, b = b, a` swaps two items in one line (Chapter 8).

*Other inputs:* "A B C" → `['B', 'A', 'C']`.

### The items at even positions {#even}

*Online.* Read items typed on one line and print the items at the even positions 0, 2, 4 …

![Flowchart of The items at even positions: the path of "A B C D E" in orange](../../assets/images/ch13/c13-web-even-path.png){ width="480" }

*The orange path is the run with the input "A B C D E".*

```text
 1  items = input("Items: ").split()
 2  even = []
 3  for i in range(len(items)):
 4      if i % 2 == 0:
 5          even.append(items[i])
 6  print(even)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() even = [] | 1: `items = input("Items: ").split()`; 2: `even = []` |
| 4 | i = 0 | 3: `for i in range(len(items)):` |
| 5 | i < len(items)? | 3: `for i in range(len(items)):` |
| 6 | i % 2 == 0? | 4: `if i % 2 == 0:` |
| 7 | even.append(items[i]) | 5: `even.append(items[i])` |
| 8 | i = i + 1 | 3: `for i in range(len(items)):` |
| 9 | Print even | 6: `print(even)` |

*The screen for "A B C D E":*

```text
Items: A B C D E
['A', 'C', 'E']
```

**Answer.** `range(0, len(items), 2)` would give the even positions directly; the program shows the test `i % 2 == 0`.

*Other inputs:* "A" → `['A']`.

### Move the zeros to the end {#zeros}

*Online.* Read numbers typed on one line and move every 0 to the end, keeping the order of the other numbers.

![Flowchart of Move the zeros to the end: the path of "3 0 5 0 2" in orange](../../assets/images/ch13/c13-web-zeros-path.png){ width="480" }

*The orange path is the run with the input "3 0 5 0 2".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  others = []
 6  zeros = 0
 7  for n in nums:
 8      if n == 0:
 9          zeros = zeros + 1
10      else:
11          others.append(n)
12  result = others + [0] * zeros
13  print(result)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | others = [] zeros = 0 | 5: `others = []`; 6: `zeros = 0` |
| 9 | Take the items of nums | 7: `for n in nums:` |
| 10 | An item left? | 7: `for n in nums:` |
| 11 | n = the next item | 7: `for n in nums:` |
| 12 | n == 0? | 8: `if n == 0:` |
| 13 | zeros = zeros + 1 | 9: `zeros = zeros + 1` |
| 14 | others.append(n) | 11: `others.append(n)` |
| 15 | result = others + [0] × zeros | 12: `result = others + [0] * zeros` |
| 16 | Print result | 13: `print(result)` |

*The screen for "3 0 5 0 2":*

```text
Numbers: 3 0 5 0 2
[3, 5, 2, 0, 0]
```

**Answer.** The other numbers keep their order in `others`; `[0] * zeros` makes the zeros, which `+` puts at the end.

*Other inputs:* "0 0" → `[0, 0]`; "4 5" → `[4, 5]`.

### The numbers divisible by both M and N {#divisible}

*Online.* Read numbers typed on one line, then M and N; print the numbers divisible by both M and N.

![Flowchart of The numbers divisible by both M and N: the path of "6 8 11 6 12 7 16", "6", "2" in orange](../../assets/images/ch13/c13-web-divisible-path.png){ width="480" }

*The orange path is the run with the input "6 8 11 6 12 7 16", "6", "2".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  m = int(input("M: "))
 6  k = int(input("N: "))
 7  both = []
 8  for x in nums:
 9      if x % m == 0 and x % k == 0:
10          both.append(x)
11  print(both)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | Input m, k | 5: `m = int(input("M: "))`; 6: `k = int(input("N: "))` |
| 9 | both = [] | 7: `both = []` |
| 10 | Take the items of nums | 8: `for x in nums:` |
| 11 | An item left? | 8: `for x in nums:` |
| 12 | x = the next item | 8: `for x in nums:` |
| 13 | x % m == 0 and x % k == 0? | 9: `if x % m == 0 and x % k == 0:` |
| 14 | both.append(x) | 10: `both.append(x)` |
| 15 | Print both | 11: `print(both)` |

*The screen for "6 8 11 6 12 7 16", "6", "2":*

```text
Numbers: 6 8 11 6 12 7 16
M: 6
N: 2
[6, 6, 12]
```

**Answer.** Both tests in one decision with `and` (Chapter 8).

*Other inputs:* "5 7", "2", "3" → `[]`.

### The smallest number and its position {#smallest-pos}

*Online.* Read numbers typed on one line and print the smallest with its position (the first, if it appears more than once).

![Flowchart of The smallest number and its position: the path of "12 7 15 4 9 4" in orange](../../assets/images/ch13/c13-web-smallest-pos-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 4 9 4".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  small = nums[0]
 6  pos = 0
 7  for i in range(1, len(nums)):
 8      if nums[i] < small:
 9          small = nums[i]
10          pos = i
11  print("Smallest:", small, "at position", pos)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | small = nums[0] pos = 0 | 5: `small = nums[0]`; 6: `pos = 0` |
| 9 | i = 1 | 7: `for i in range(1, len(nums)):` |
| 10 | i < len(nums)? | 7: `for i in range(1, len(nums)):` |
| 11 | nums[i] < small? | 8: `if nums[i] < small:` |
| 12 | small = nums[i] pos = i | 9: `small = nums[i]`; 10: `pos = i` |
| 13 | i = i + 1 | 7: `for i in range(1, len(nums)):` |
| 14 | Print "Smallest:", small, "at position", pos | 11: `print("Smallest:", small, "at position", pos)` |

*The screen for "12 7 15 4 9 4":*

```text
Numbers: 12 7 15 4 9 4
Smallest: 4 at position 3
```

**Answer.** The loop runs over the positions from 1, because the position must be remembered; `<` keeps the first of two equal smallest numbers.

*Other inputs:* "3" → `Smallest: 3 at position 0`.

### The smallest and largest by sorting {#by-sorting}

*Online.* Read numbers typed on one line and print the smallest and the largest, by sorting the list.

![Flowchart of The smallest and largest by sorting: the path of "12 7 15 9" in orange](../../assets/images/ch13/c13-web-by-sorting-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 9".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  nums.sort()
 6  print("Smallest:", nums[0], "Largest:", nums[-1])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | nums.sort() | 5: `nums.sort()` |
| 9 | Print "Smallest:", nums[0], "Largest:", nums[-1] | 6: `print("Smallest:", nums[0], "Largest:", nums[-1])` |

*The screen for "12 7 15 9":*

```text
Numbers: 12 7 15 9
Smallest: 7 Largest: 15
```

**Answer.** After `sort()`, the smallest is at position 0 and the largest at −1. Sorting changes the list; `sorted(nums)` would keep it as typed.

*Other inputs:* "5" → `Smallest: 5 Largest: 5`.

### The median of a list {#median}

*Online, ncert problem 5.* Read numbers typed on one line and print their median: the middle number when they are sorted, or the mean of the two middle numbers when there is an even count.

![Flowchart of The median of a list: the path of "12 7 15 9 15 4 11" in orange](../../assets/images/ch13/c13-web-median-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 9 15 4 11".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  nums.sort()
 6  k = len(nums)
 7  if k % 2 == 1:
 8      median = nums[k // 2]
 9  else:
10      median = (nums[k // 2 - 1] + nums[k // 2]) / 2
11  print("Median:", median)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | nums.sort() k = len(nums) | 5: `nums.sort()`; 6: `k = len(nums)` |
| 9 | k % 2 == 1? | 7: `if k % 2 == 1:` |
| 10 | median = nums[k // 2] | 8: `median = nums[k // 2]` |
| 11 | median = (nums[k // 2 - 1] + nums[k // 2]) / 2 | 10: `median = (nums[k // 2 - 1] + nums[k // 2]) / 2` |
| 12 | Print "Median:", median | 11: `print("Median:", median)` |

*The screen for "12 7 15 9 15 4 11":*

```text
Numbers: 12 7 15 9 15 4 11
Median: 11
```

**Answer.** Sort first. With an odd count k, the middle position is `k // 2`; with an even count, the two middle positions are `k // 2 - 1` and `k // 2`. The mean of two numbers is a float, such as 10.5.

*Other inputs:* "12 7 15 9" → `Median: 10.5`; "5" → `Median: 5`.

## NCERT's programming problems

NCERT's problems ask for user-defined functions, which are in the Class XII syllabus; here each is a program, in our words. Its problem 2 is Program 5 of the book (there with a list written in the program); problems 4 (the second largest), 5 (the median) and 6 (removing repeated items) are among the programs above. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### NCERT problem 1: how many times an item occurs {#ncert-1}

*Ncert problem 1, our words.* Read items typed on one line and an item; print how many times the item occurs in the list.

![Flowchart of NCERT problem 1: how many times an item occurs: the path of "M L M S M", "M" in orange](../../assets/images/ch13/c13-web-ncert-1-path.png){ width="480" }

*The orange path is the run with the input "M L M S M", "M".*

```text
 1  items = input("Items: ").split()
 2  x = input("Count: ")
 3  n = 0
 4  for s in items:
 5      if s == x:
 6          n = n + 1
 7  print(x, "occurs", n, "times")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | Input x | 2: `x = input("Count: ")` |
| 5 | n = 0 | 3: `n = 0` |
| 6 | Take the items of items | 4: `for s in items:` |
| 7 | An item left? | 4: `for s in items:` |
| 8 | s = the next item | 4: `for s in items:` |
| 9 | s == x? | 5: `if s == x:` |
| 10 | n = n + 1 | 6: `n = n + 1` |
| 11 | Print x, "occurs", n, "times" | 7: `print(x, "occurs", n, "times")` |

*The screen for "M L M S M", "M":*

```text
Items: M L M S M
Count: M
M occurs 3 times
```

**Answer.** The same count that `items.count(x)` gives, worked out with a loop.

*Other inputs:* "M L", "XL" → `XL occurs 0 times`.

### NCERT problem 3: the largest item, without `max()` {#ncert-3}

*Ncert problem 3, our words, without a function.* Read numbers typed on one line and print the largest, without `max()`.

![Flowchart of NCERT problem 3: the largest item, without max(): the path of "12 7 15 9" in orange](../../assets/images/ch13/c13-web-ncert-3-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 9".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  big = nums[0]
 6  for n in nums:
 7      if n > big:
 8          big = n
 9  print("Largest:", big)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | big = nums[0] | 5: `big = nums[0]` |
| 9 | Take the items of nums | 6: `for n in nums:` |
| 10 | An item left? | 6: `for n in nums:` |
| 11 | n = the next item | 6: `for n in nums:` |
| 12 | n > big? | 7: `if n > big:` |
| 13 | big = n | 8: `big = n` |
| 14 | Print "Largest:", big | 9: `print("Largest:", big)` |

*The screen for "12 7 15 9":*

```text
Numbers: 12 7 15 9
Largest: 15
```

**Answer.** "The largest so far", starting at the first number.

*Other inputs:* "-4 -9" → `Largest: -4`.

### NCERT problem 7: insert an item at a position {#ncert-7}

*Ncert problem 7, our words, without a function.* Read items typed on one line, a new item and a position; insert the item at that position.

![Flowchart of NCERT problem 7: insert an item at a position: the path of "T-shirt Jeans Cap", "Belt", "1" in orange](../../assets/images/ch13/c13-web-ncert-7-path.png){ width="480" }

*The orange path is the run with the input "T-shirt Jeans Cap", "Belt", "1".*

```text
 1  items = input("Items: ").split()
 2  x = input("New item: ")
 3  pos = int(input("Position: "))
 4  items.insert(pos, x)
 5  print(items)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | Input x, pos | 2: `x = input("New item: ")`; 3: `pos = int(input("Position: "))` |
| 5 | items.insert(pos, x) | 4: `items.insert(pos, x)` |
| 6 | Print items | 5: `print(items)` |

*The screen for "T-shirt Jeans Cap", "Belt", "1":*

```text
Items: T-shirt Jeans Cap
New item: Belt
Position: 1
['T-shirt', 'Belt', 'Jeans', 'Cap']
```

**Answer.** `insert()` never gives an error: a position past the end adds the item at the end.

*Other inputs:* "T-shirt Jeans", "Belt", "9" → `['T-shirt', 'Jeans', 'Belt']`.

### NCERT problem 8(a): delete the item at a position {#ncert-8a}

*Ncert problem 8(a), our words, without a function.* Read items typed on one line and a position; delete the item at that position, if there is one.

![Flowchart of NCERT problem 8(a): delete the item at a position: the path of "T-shirt Jeans Cap", "1" in orange](../../assets/images/ch13/c13-web-ncert-8a-path.png){ width="480" }

*The orange path is the run with the input "T-shirt Jeans Cap", "1".*

```text
 1  items = input("Items: ").split()
 2  pos = int(input("Position to delete: "))
 3  if 0 <= pos < len(items):
 4      gone = items.pop(pos)
 5      print("Deleted", gone, "->", items)
 6  else:
 7      print("No item at position", pos)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | Input pos | 2: `pos = int(input("Position to delete: "))` |
| 5 | 0 ≤ pos < len(items)? | 3: `if 0 <= pos < len(items):` |
| 6 | gone = items.pop(pos) | 4: `gone = items.pop(pos)` |
| 7 | Print "Deleted", gone, "->", items | 5: `print("Deleted", gone, "->", items)` |
| 8 | Print "No item at position", pos | 7: `print("No item at position", pos)` |

*The screen for "T-shirt Jeans Cap", "1":*

```text
Items: T-shirt Jeans Cap
Position to delete: 1
Deleted Jeans -> ['T-shirt', 'Cap']
```

**Answer.** The position is checked first (13.2); `pop()` gives back the item it removed.

*Other inputs:* "T-shirt Jeans Cap", "3" → `No item at position 3`.

### NCERT problem 8(b): delete an item by its value {#ncert-8b}

*Ncert problem 8(b), our words, without a function.* Read items typed on one line and a value; delete the first item equal to it, if there is one.

![Flowchart of NCERT problem 8(b): delete an item by its value: the path of "T-shirt Jeans Cap", "Jeans" in orange](../../assets/images/ch13/c13-web-ncert-8b-path.png){ width="480" }

*The orange path is the run with the input "T-shirt Jeans Cap", "Jeans".*

```text
 1  items = input("Items: ").split()
 2  x = input("Value to delete: ")
 3  if x in items:
 4      items.remove(x)
 5      print(items)
 6  else:
 7      print(x, "is not in the list")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | Input x | 2: `x = input("Value to delete: ")` |
| 5 | x in items? | 3: `if x in items:` |
| 6 | items.remove(x) | 4: `items.remove(x)` |
| 7 | Print items | 5: `print(items)` |
| 8 | Print x, "is not in the list" | 7: `print(x, "is not in the list")` |

*The screen for "T-shirt Jeans Cap", "Jeans":*

```text
Items: T-shirt Jeans Cap
Value to delete: Jeans
['T-shirt', 'Cap']
```

**Answer.** `in` is checked first, because `remove()` of a value that is not there is a `ValueError`.

*Other inputs:* "T-shirt Jeans Cap", "Belt" → `Belt is not in the list`.

### NCERT problem 9: reverse a list in place {#ncert-9}

*Ncert problem 9, our words, without a function.* Read items typed on one line and reverse the list in place, without `reverse()` or a slice.

![Flowchart of NCERT problem 9: reverse a list in place: the path of "A B C D E" in orange](../../assets/images/ch13/c13-web-ncert-9-path.png){ width="480" }

*The orange path is the run with the input "A B C D E".*

```text
 1  items = input("Items: ").split()
 2  i = 0
 3  j = len(items) - 1
 4  while i < j:
 5      items[i], items[j] = items[j], items[i]
 6      i = i + 1
 7      j = j - 1
 8  print(items)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() i = 0 j = len(items) - 1 | 1: `items = input("Items: ").split()`; 2: `i = 0`; 3: `j = len(items) - 1` |
| 4 | i < j? | 4: `while i < j:` |
| 5 | items[i], items[j] = items[j], items[i] i = i + 1 j = j - 1 | 5: `items[i], items[j] = items[j], items[i]`; 6: `i = i + 1`; 7: `j = j - 1` |
| 6 | Print items | 8: `print(items)` |

*The screen for "A B C D E":*

```text
Items: A B C D E
['E', 'D', 'C', 'B', 'A']
```

**Answer.** Two positions move towards each other, swapping as they go; the loop stops when they meet, so a list of odd length keeps its middle item.

*Other inputs:* "A B C D" → `['D', 'C', 'B', 'A']`; "A" → `['A']`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
