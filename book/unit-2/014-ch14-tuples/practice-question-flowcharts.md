# Practice: the flowcharts of the questions

*Chapter 14 · Practice, all sections. Every printed question of Chapter 14 that has a program, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a tuple is drawn as three boxes: *take the items*, *an item left?*, and *the next item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). Several lines that run one after another without a decision may share one process box.

**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a value or an explanation (such as `order[2]` or "what is a nested tuple?"); they have no program to draw.

| Question | Where in the book |
|---|---|
| [Q6: slices, len(), max() and min(), repetition](#q6) | Q6 [2] |
| [Q7: a tuple of characters](#q7) | Q7 [2] |
| [Q8: "update" the last mark, with the error](#q8) | Q8 [2] |
| [Q9: a position with a decimal point](#q9) | Q9 [2] |
| [Q10: a tuple into a list without methods](#q10) | Q10 [3] |
| [Q11: total, percentage and highest](#q11) | Q11 [3] |
| [Q12: descending order, "update" the last item, count](#q12) | Q12 [4] |
| [Q13: positive and negative numbers](#q13) | Q13 [4] |

## Q6: slices, len(), max() and min(), repetition {#q6}

*Q6 [2].* Predict the output: `T = (10, 12, 43, 39)` / `print(T[1:3], T[::-1])` / `print(len(T), max(T) - min(T))` / `print(T * 2)`.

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

## Q7: a tuple of characters {#q7}

*Q7 [2].* Predict the output: `t = tuple("python")` / `print(len(t), t[-1])` / `a, b = t[0], t[3]` / `print(a + b)` / `print("y" in t, t.count("o"))`.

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

## Q8: "update" the last mark, with the error {#q8}

*Q8 [2].* The program `T = (65, 70, 80)` / `T[-1] = 78` / `print(T)` should give the tuple a new last item, 78, but it stops with an error. Find the error and correct it.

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

## Q9: a position with a decimal point {#q9}

*Q9 [2].* The program `t1 = (1, 2, 3)` / `print(t1[1.5])` stops with an error. Find it and correct it. Then say what is wrong with `t1 + 5` and with `a, b = t1`.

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

## Q10: a tuple into a list without methods {#q10}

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

## Q11: total, percentage and highest {#q11}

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

## Q12: descending order, "update" the last item, count {#q12}

*Q12 [4].* Write a program that reads integers, typed on one line with spaces between them, into a tuple `T`, then (i) prints the tuple in descending order, (ii) "updates" the last item to 78 (by making a new tuple) and prints it, and (iii) prints the number of items.

![Flowchart of Q12: descending order, "update" the last item, count: the path of "45 12 67 30" in orange](../../assets/images/ch14/c14-web-q12-path.png){ width="480" }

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

## Q13: positive and negative numbers {#q13}

*Q13 [4].* A tuple holds some changes in stock, `(23, -78, 65, 45, 30, -12, -65, -12)`. Write a program that counts the positive numbers and the negative numbers in it.

![Flowchart of Q13: positive and negative numbers: its path in orange](../../assets/images/ch14/c14-web-q13-path.png){ width="480" }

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


---

*Every output and every error message on this page was made by running Python 3.12.7.*
