# More on lists: sometimes asked

*Chapter 13 · sections 13.2, 13.7 and 13.10. Every prefix and suffix of a list, the menu program of all list operations, and NCERT's exercises answered.*

## Prefixes and suffixes

A **prefix** is a slice from the start, a **suffix** a slice to the end. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Every prefix of a list {#prefixes}

*Online, sometimes asked.* Read items typed on one line and print every prefix of the list: the first item, the first two, and so on up to the whole list.

![Flowchart of Every prefix of a list: the path of "A B C" in orange](../../assets/images/ch13/c13-web-prefixes-path.png){ width="480" }

*The orange path is the run with the input "A B C".*

```text
 1  items = input("Items: ").split()
 2  for i in range(1, len(items) + 1):
 3      print(items[:i])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | i = 1 | 2: `for i in range(1, len(items) + 1):` |
| 5 | i ≤ len(items)? | 2: `for i in range(1, len(items) + 1):` |
| 6 | Print items[:i] | 3: `print(items[:i])` |
| 7 | i = i + 1 | 2: `for i in range(1, len(items) + 1):` |

*The screen for "A B C":*

```text
Items: A B C
['A']
['A', 'B']
['A', 'B', 'C']
```

**Answer.** A prefix of length i is `items[:i]`, for i from 1 to the length.

### Every suffix of a list {#suffixes}

*Online, sometimes asked.* Read items typed on one line and print every suffix: the whole list, then without the first item, and so on down to the last item alone.

![Flowchart of Every suffix of a list: the path of "A B C" in orange](../../assets/images/ch13/c13-web-suffixes-path.png){ width="480" }

*The orange path is the run with the input "A B C".*

```text
 1  items = input("Items: ").split()
 2  for i in range(len(items)):
 3      print(items[i:])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = input("Items: ").split()` |
| 3 | items = items.split() | 1: `items = input("Items: ").split()` |
| 4 | i = 0 | 2: `for i in range(len(items)):` |
| 5 | i < len(items)? | 2: `for i in range(len(items)):` |
| 6 | Print items[i:] | 3: `print(items[i:])` |
| 7 | i = i + 1 | 2: `for i in range(len(items)):` |

*The screen for "A B C":*

```text
Items: A B C
['A', 'B', 'C']
['B', 'C']
['C']
```

**Answer.** A suffix from position i is `items[i:]`.

## The menu program

A program that offers a **menu** shows the choices, reads one, and carries it out, until the user chooses to end. It is a common practical-file program (Chapter 21). Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### The menu program: every list operation {#menu}

*Online, sometimes asked (ncert program 9-3, our words).* Keep a cart and offer a menu of list operations (add, insert, remove, sort, show) until the user chooses to end.

![Flowchart of The menu program: every list operation: the path of "1", "Cap", "2", "0", "Belt", "3", "Jeans", "4", "5", "6" in orange](../../assets/images/ch13/c13-web-menu-path.png){ width="480" }

*The orange path is the run with the input "1", "Cap", "2", "0", "Belt", "3", "Jeans", "4", "5", "6".*

```text
 1  cart = ["T-shirt", "Jeans"]
 2  ch = ""
 3  while ch != "6":
 4      print("1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End")
 5      ch = input("Choice: ")
 6      if ch == "1":
 7          x = input("Item: ")
 8          cart.append(x)
 9      elif ch == "2":
10          pos = int(input("Position: "))
11          x = input("Item: ")
12          cart.insert(pos, x)
13      elif ch == "3":
14          x = input("Item: ")
15          if x in cart:
16              cart.remove(x)
17          else:
18              print(x, "is not in the cart")
19      elif ch == "4":
20          cart.sort()
21      elif ch == "5":
22          print(cart)
23      elif ch != "6":
24          print("Choose 1 to 6")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans"] ch = "" | 1: `cart = ["T-shirt", "Jeans"]`; 2: `ch = ""` |
| 3 | ch ≠ "6"? | 3: `while ch != "6":` |
| 4 | Print "1 Add 2 Insert 3 Remove 4 Sort 5 Show 6 End" | 4: `print("1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End")` |
| 5 | Input ch | 5: `ch = input("Choice: ")` |
| 6 | ch == "1"? | 6: `if ch == "1":` |
| 7 | Input x | 7: `x = input("Item: ")` |
| 8 | cart.append(x) | 8: `cart.append(x)` |
| 9 | ch == "2"? | 9: `elif ch == "2":` |
| 10 | Input pos, x | 10: `pos = int(input("Position: "))`; 11: `x = input("Item: ")` |
| 11 | cart.insert(pos, x) | 12: `cart.insert(pos, x)` |
| 12 | ch == "3"? | 13: `elif ch == "3":` |
| 13 | Input x | 14: `x = input("Item: ")` |
| 14 | x in cart? | 15: `if x in cart:` |
| 15 | cart.remove(x) | 16: `cart.remove(x)` |
| 16 | Print x, "is not in the cart" | 18: `print(x, "is not in the cart")` |
| 17 | ch == "4"? | 19: `elif ch == "4":` |
| 18 | cart.sort() | 20: `cart.sort()` |
| 19 | ch == "5"? | 21: `elif ch == "5":` |
| 20 | Print cart | 22: `print(cart)` |
| 21 | ch ≠ "6"? | 23: `elif ch != "6":` |
| 22 | Print "Choose 1 to 6" | 24: `print("Choose 1 to 6")` |

*The screen for "1", "Cap", "2", "0", "Belt", "3", "Jeans", "4", "5", "6":*

```text
1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End
Choice: 1
Item: Cap
1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End
Choice: 2
Position: 0
Item: Belt
1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End
Choice: 3
Item: Jeans
1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End
Choice: 4
1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End
Choice: 5
['Belt', 'Cap', 'T-shirt']
1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End
Choice: 6
```

**Answer.** The loop runs while the choice is not "6"; each choice is one branch. A choice that is not 1 to 6 gets a message, and the menu comes again.

*Other inputs:* "3", "Socks", "9", "5", "6" → `1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End` / `Socks is not in the cart` / `1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End` / `Choose 1 to 6` / `1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End` / `['T-shirt', 'Jeans']` / `1 Add  2 Insert  3 Remove  4 Sort  5 Show  6 End`.

## NCERT's exercises answered

The output questions of NCERT's chapter 9, exercises 1 to 4, each run in Python 3.12. NCERT writes 1 (iii) and 1 (iv) as shell lines; here they are inside `print()`. Exercise 5 (`append()` against `extend()`) is answered in section 13.7, exercise 6 in the Exam Corner of section 13.4, exercise 7 on the [13.8 page](more-13-8-nested-lists.md), and the programming problems on the [13.10 page](more-13-10-programs.md).

### Exercise 1 (i)

```text
 1  list1 = [12, 32, 65, 26, 80, 10]
 2  list1.sort()
 3  print(list1)
```

*The screen:*

```text
[10, 12, 26, 32, 65, 80]
```

### Exercise 1 (ii)

```text
 1  list1 = [12, 32, 65, 26, 80, 10]
 2  sorted(list1)
 3  print(list1)
```

*The screen:*

```text
[12, 32, 65, 26, 80, 10]
```

### Exercise 1 (iii)

```text
 1  list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  print(list1[::-2])
 3  print(list1[:3] + list1[3:])
```

*The screen:*

```text
[10, 8, 6, 4, 2]
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```

### Exercise 1 (iv)

```text
 1  list1 = [1, 2, 3, 4, 5]
 2  print(list1[len(list1) - 1])
```

*The screen:*

```text
5
```

### Exercise 2

```text
 1  myList = [10, 20, 30, 40]
 2  myList.append([50, 60])
 3  print(myList)
 4  myList.extend([80, 90])
 5  print(myList)
```

*The screen:*

```text
[10, 20, 30, 40, [50, 60]]
[10, 20, 30, 40, [50, 60], 80, 90]
```

### Exercise 3

```text
 1  myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  for i in range(0, len(myList)):
 3      if i % 2 == 0:
 4          print(myList[i])
```

*The screen:*

```text
1
3
5
7
9
```

### Exercise 4 (a)

```text
 1  myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  del myList[3:]
 3  print(myList)
```

*The screen:*

```text
[1, 2, 3]
```

### Exercise 4 (b)

```text
 1  myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  del myList[:5]
 3  print(myList)
```

*The screen:*

```text
[6, 7, 8, 9, 10]
```

### Exercise 4 (c)

```text
 1  myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  del myList[::2]
 3  print(myList)
```

*The screen:*

```text
[2, 4, 6, 8, 10]
```

Exercise 1 (ii): `sorted(list1)` makes a new sorted list, which is thrown away; `list1` is unchanged. Exercise 2: `append()` adds `[50, 60]` as **one** item (a list inside the list); `extend()` adds 80 and 90 as two items. Exercise 3 prints the items at the even positions.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
