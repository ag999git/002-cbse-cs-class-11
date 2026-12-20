# Online for 13.10: programs with lists

*Chapter 13 · section 13.10. The flowcharts of the five programs of the section and of the menu program; NCERT's menu-driven program in full; more programs, each with its flowchart and runs; and how Java and C keep arrays.*

**How the programs read a list.** The programs below that read numbers start with the four lines of `sales_line.py` (section 13.9): read the line, start an empty list, and for each word of the line append its `int()`. Programs that read words use `input(...).split()` alone.

## Flowcharts: the five programs of this section and the menu program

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

### A menu-driven program (13.10, `menu.py`) {#menu-print}

*In the book: section 13.10.* Keep a list and offer a menu of four choices (add, remove, show, exit) until the user chooses to exit.

![Flowchart of A menu-driven program (13.10, menu.py): the path of "1", "25", "1", "40", "2", "25", "3", "4" in orange](../../assets/images/ch13/c13-web-menu-print-path.png){ width="480" }

*The orange path is the run with the input "1", "25", "1", "40", "2", "25", "3", "4".*

```text
 1  # 1 add, 2 remove, 3 show, 4 exit
 2  L = []
 3  while True:
 4      ch = input("Choice (1-4): ")
 5      if ch == "1":
 6          L.append(int(input("Item: ")))
 7      elif ch == "2":
 8          L.remove(int(input("Value: ")))
 9      elif ch == "3":
10          print(L)
11      elif ch == "4":
12          break
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | L = [] | 2: `L = []` |
| 3 | Input ch | 4: `ch = input("Choice (1-4): ")` |
| 4 | ch == "1"? | 5: `if ch == "1":` |
| 5 | Input number | 6: `L.append(int(input("Item: ")))` |
| 6 | L.append(number) | 6: `L.append(int(input("Item: ")))` |
| 7 | ch == "2"? | 7: `elif ch == "2":` |
| 8 | Input number | 8: `L.remove(int(input("Value: ")))` |
| 9 | L.remove(number) | 8: `L.remove(int(input("Value: ")))` |
| 10 | ch == "3"? | 9: `elif ch == "3":` |
| 11 | Print L | 10: `print(L)` |
| 12 | ch == "4"? | 11: `elif ch == "4":` |
| – | The arrow back to box 3 (no box: there is no test) | 3: `while True:` |

*Box note:* the line `nums.append(int(input(...)))` is drawn as two boxes: the input, which the flowchart calls `number`, then `nums.append(number)`.

*The screen for "1", "25", "1", "40", "2", "25", "3", "4":*

```text
Choice (1-4): 1
Item: 25
Choice (1-4): 1
Item: 40
Choice (1-4): 2
Value: 25
Choice (1-4): 3
[40]
Choice (1-4): 4
```

**Answer.** `while True` has no test: the arrow back goes straight to the input box, and the only way out is the `break` of choice 4. A choice that is not 1 to 4 matches no branch, so nothing happens and the loop asks again.

*Other inputs:* "3", "5", "4" → `[]`.

## In NCERT: The full menu-driven program

NCERT's chapter on lists ends with its Program 9-3: a menu of **ten choices**, nine operations on one list and *Exit*. Here it is in this book's way: the choice is kept as a string (`"1"`), a number is read with `int(input())`, a list of numbers typed on one line is read with `split()` (section 13.9; NCERT uses `eval()`, which this book never does), and a position is checked before it is used. The shape is the one of `menu.py`: `while True`, one `if` or `elif` for each choice, and `break` for *Exit*.

### NCERT's menu program, all ten choices {#ncert-menu}

*In NCERT, Program 9-3 in this book's way.* Keep a list of numbers and offer a menu of ten choices: append a number, insert one at a position, append a list typed on one line, change the number at a position, delete by position, delete by value, sort up, sort down, show the list, and exit.

![Flowchart of NCERT's menu program, all ten choices: the path of "1", "40", "2", "5", "0", "3", "7 8", "4", "1", "25", "5", "9", "6", "30", "7", "8", "9", "10" in orange](../../assets/images/ch13/c13-web-ncert-menu-path.png){ width="800" }

*The orange path is the run with the input "1", "40", "2", "5", "0", "3", "7 8", "4", "1", "25", "5", "9", "6", "30", "7", "8", "9", "10".*

```text
 1  nums = [10, 20, 30]
 2  while True:
 3      print("1 Append  2 Insert  3 Extend  4 Change  5 Delete at")
 4      print("6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit")
 5      ch = input("Choice (1-10): ")
 6      if ch == "1":
 7          nums.append(int(input("Number: ")))
 8      elif ch == "2":
 9          x = int(input("Number: "))
10          pos = int(input("Position: "))
11          nums.insert(pos, x)
12      elif ch == "3":
13          for w in input("Numbers: ").split():
14              nums.append(int(w))
15      elif ch == "4":
16          pos = int(input("Position: "))
17          if 0 <= pos < len(nums):
18              x = int(input("New number: "))
19              nums[pos] = x
20          else:
21              print("No item at position", pos)
22      elif ch == "5":
23          pos = int(input("Position: "))
24          if 0 <= pos < len(nums):
25              print("Deleted", nums.pop(pos))
26          else:
27              print("No item at position", pos)
28      elif ch == "6":
29          x = int(input("Number: "))
30          if x in nums:
31              nums.remove(x)
32          else:
33              print(x, "is not in the list")
34      elif ch == "7":
35          nums.sort()
36      elif ch == "8":
37          nums.sort(reverse=True)
38      elif ch == "9":
39          print(nums)
40      elif ch == "10":
41          break
42      else:
43          print("Choose 1 to 10")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | nums = [10, 20, 30] | 1: `nums = [10, 20, 30]` |
| 3 | Print "1 Append 2 Insert 3 Extend 4 Change 5 Delete at" | 3: `print("1 Append  2 Insert  3 Extend  4 Change  5 Delete at")` |
| 4 | Print "6 Delete value 7 Sort up 8 Sort down 9 Show 10 Exit" | 4: `print("6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit")` |
| 5 | Input ch | 5: `ch = input("Choice (1-10): ")` |
| 6 | ch == "1"? | 6: `if ch == "1":` |
| 7 | Input number | 7: `nums.append(int(input("Number: ")))` |
| 8 | nums.append(number) | 7: `nums.append(int(input("Number: ")))` |
| 9 | ch == "2"? | 8: `elif ch == "2":` |
| 10 | Input x, pos | 9: `x = int(input("Number: "))`; 10: `pos = int(input("Position: "))` |
| 11 | nums.insert(pos, x) | 11: `nums.insert(pos, x)` |
| 12 | ch == "3"? | 12: `elif ch == "3":` |
| 13 | Input line | 13: `for w in input("Numbers: ").split():` |
| 14 | Take the items of line.split() | 13: `for w in input("Numbers: ").split():` |
| 15 | An item left? | 13: `for w in input("Numbers: ").split():` |
| 16 | w = the next item | 13: `for w in input("Numbers: ").split():` |
| 17 | nums.append(int(w)) | 14: `nums.append(int(w))` |
| 18 | ch == "4"? | 15: `elif ch == "4":` |
| 19 | Input pos | 16: `pos = int(input("Position: "))` |
| 20 | 0 ≤ pos < len(nums)? | 17: `if 0 <= pos < len(nums):` |
| 21 | Input x | 18: `x = int(input("New number: "))` |
| 22 | nums[pos] = x | 19: `nums[pos] = x` |
| 23 | Print "No item at position", pos | 21: `print("No item at position", pos)` |
| 24 | ch == "5"? | 22: `elif ch == "5":` |
| 25 | Input pos | 23: `pos = int(input("Position: "))` |
| 26 | 0 ≤ pos < len(nums)? | 24: `if 0 <= pos < len(nums):` |
| 27 | Print "Deleted", nums.pop(pos) | 25: `print("Deleted", nums.pop(pos))` |
| 28 | Print "No item at position", pos | 27: `print("No item at position", pos)` |
| 29 | ch == "6"? | 28: `elif ch == "6":` |
| 30 | Input x | 29: `x = int(input("Number: "))` |
| 31 | x in nums? | 30: `if x in nums:` |
| 32 | nums.remove(x) | 31: `nums.remove(x)` |
| 33 | Print x, "is not in the list" | 33: `print(x, "is not in the list")` |
| 34 | ch == "7"? | 34: `elif ch == "7":` |
| 35 | nums.sort() | 35: `nums.sort()` |
| 36 | ch == "8"? | 36: `elif ch == "8":` |
| 37 | nums.sort(reverse=True) | 37: `nums.sort(reverse=True)` |
| 38 | ch == "9"? | 38: `elif ch == "9":` |
| 39 | Print nums | 39: `print(nums)` |
| 40 | ch == "10"? | 40: `elif ch == "10":` |
| 41 | Print "Choose 1 to 10" | 43: `print("Choose 1 to 10")` |
| – | The arrow back to box 3 (no box: there is no test) | 2: `while True:` |

*Box note:* the line `nums.append(int(input(...)))` is drawn as two boxes: the input, which the flowchart calls `number`, then `nums.append(number)`.

*Box note:* the line `for w in input(...).split():` is drawn as an input box, which the flowchart calls `line`, then the loop over `line.split()`.

*The screen for "1", "40", "2", "5", "0", "3", "7 8", "4", "1", "25", "5", "9", "6", "30", "7", "8", "9", "10":*

```text
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 1
Number: 40
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 2
Number: 5
Position: 0
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 3
Numbers: 7 8
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 4
Position: 1
New number: 25
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 5
Position: 9
No item at position 9
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 6
Number: 30
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 7
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 8
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 9
[40, 25, 20, 8, 7, 5]
1 Append  2 Insert  3 Extend  4 Change  5 Delete at
6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit
Choice (1-10): 10
```

**Answer.** One `if` or `elif` for each choice, and `break` for choice 10. Choices 4 and 5 check the position first (13.2), choice 6 checks the value with `in` (13.5), because `remove()` of a value that is not there is a `ValueError`. The `else` catches any other choice, and the menu comes again.

*Other inputs:* "5", "9", "6", "99", "11", "9", "10" → `1 Append  2 Insert  3 Extend  4 Change  5 Delete at` / `6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit` / `No item at position 9` / `1 Append  2 Insert  3 Extend  4 Change  5 Delete at` / `6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit` / `99 is not in the list` / `1 Append  2 Insert  3 Extend  4 Change  5 Delete at` / `6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit` / `Choose 1 to 10` / `1 Append  2 Insert  3 Extend  4 Change  5 Delete at` / `6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit` / `[10, 20, 30]` / `1 Append  2 Insert  3 Extend  4 Change  5 Delete at` / `6 Delete value  7 Sort up  8 Sort down  9 Show  10 Exit`.

## Practice: More programs

Each is a pattern of the chapter: "the largest so far", "start empty, loop, append", or a loop over the positions; each with its flowchart, the path of one input in orange, and other inputs.

**Now in the book.** These programs are printed as questions in Chapter 13, so they are not repeated here; each link opens its flowchart on the page of the program flowcharts.

| Program | In the book |
|---|---|
| [The items at even positions](practice-flowcharts-of-the-programs.md#q17) | Q17 |
| [The second largest number (and the trap of starting both at the first number)](practice-flowcharts-of-the-programs.md#q18) | Q18 |
| [The median of a list (NCERT problem 5)](practice-flowcharts-of-the-programs.md#q19) | Q19 |
| [Remove the repeated items of a list (NCERT problem 6)](practice-flowcharts-of-the-programs.md#q20) | Q20 |
| [NCERT problem 7: insert an item at a position](practice-flowcharts-of-the-programs.md#q21) | Q21 |
| [NCERT problem 8: delete an item by its position and by its value](practice-flowcharts-of-the-programs.md#q22) | Q22 |
| [NCERT problem 9: reverse a list in place](practice-flowcharts-of-the-programs.md#q23) | Q23 |

*The trace of Q18 (`second_largest.py`) for `[15, 7, 12, 9]`, made by running its steps:*

| Step | `n` | `big` | `second` | What happens |
|---|:-:|:-:|:-:|---|
| Start | – | 15 | 7 | The larger of the first two is `big`, the other `second` |
| Turn 1 | 12 | 15 | 12 | `12 > second`: `second` becomes 12 |
| Turn 2 | 9 | 15 | 12 | Neither: nothing changes |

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

### NCERT's programming problems 1 and 3

NCERT's problems ask for user-defined functions, which are in the Class XII syllabus; here each is a program, in our words. Its problem 2 is Program 5 of the book (there with a list written in the program); problems 4 to 9 are printed in the book (the table above).

#### NCERT problem 1: how many times an item occurs {#ncert-1}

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

#### NCERT problem 3: the largest item, without `max()` {#ncert-3}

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

## Compare: How Java and C keep arrays

A Java or C **array** has a fixed size and one type for every item; Java's `ArrayList` grows like a list. The [Compare page](compare-lists-and-arrays.md) runs the same tasks in Python and Java (and says how C does them), side by side.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
