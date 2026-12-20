# More on lists: sometimes asked

*Chapter 13 · sections 13.2, 13.7 and 13.10. Every prefix and suffix of a list, and NCERT's exercises 2 and 3 answered.*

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

The menu-driven program is in the book (section 13.10, `menu.py`); NCERT's own, with all ten choices, is on the [13.10 page](more-13-10-programs.md#ncert-menu), with its flowchart.

## NCERT's exercises answered

The output questions of NCERT's chapter 9, each run in Python 3.12. Its exercise 1 is Q11 of the book and its exercise 4 is Q14 (both with their answers there); exercise 5 (`append()` against `extend()`) is answered in section 13.7, exercise 6 in the Exam Corner of section 13.4, exercise 7 on the [13.8 page](more-13-8-nested-lists.md), and the programming problems on the [13.10 page](more-13-10-programs.md) and in the book.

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

Exercise 2: `append()` adds `[50, 60]` as **one** item (a list inside the list); `extend()` adds 80 and 90 as two items. Exercise 3 goes through every position and prints the item only when the position is even: the items at positions 0, 2, 4, 6 and 8. (Q17 of the book gets the even positions another way, with a step of 2 in `range()`.)


---

*Every output and every error message on this page was made by running Python 3.12.0.*
