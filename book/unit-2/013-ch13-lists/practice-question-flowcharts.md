# Practice: the flowcharts of the questions

*Chapter 13 · Practice, all sections. Every printed question of Chapter 13 that has a program, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a list is drawn as three boxes: *take the items*, *an item left?*, and *the next item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). A method that changes the list, such as `L.append(40)`, is one process box.

**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a value or an explanation (such as `cart[-1]` or "what is a nested list?"); they have no program to draw.

| Question | Where in the book |
|---|---|
| [Q5: three slices of one list](#q5) | Q5 [2] |
| [Q6: append, insert, pop, remove, extend](#q6) | Q6 [3] |
| [Q7: a second name and a copy](#q7) | Q7 [2] |
| [Q8: from the last item to the first, with the error](#q8) | Q8 [2] |
| [Q9: the numbers in both lists](#q9) | Q9 [3] |
| [Q10: every position of a product code](#q10) | Q10 [4] |
| [Q11: the mean, and how many are greater](#q11) | Q11 [4] |

## Q5: three slices of one list {#q5}

*Q5 [2].* Predict the output: `L = [4, 3, 7, 6, 4, 9, 5, 0, 3]` / `print(L[7::-2])` / `print(L[-6:-2])` / `print(L[1:4] + L[:1])`.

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

## Q6: append, insert, pop, remove, extend {#q6}

*Q6 [3].* Predict the output: `L = [10, 20, 30]` / `L.append(40)` / `L.insert(1, 15)` / `x = L.pop(2)` / `L.remove(30)` / `print(L, x)` / `L.extend([5, 5])` / `print(L.count(5), L.index(40))`.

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

## Q7: a second name and a copy {#q7}

*Q7 [2].* Predict the output: `a = [1, 2, 3]` / `b = a` / `c = a[:]` / `b[0] = 9` / `c[1] = 8` / `print(a, b, c)`.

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

## Q8: from the last item to the first, with the error {#q8}

*Q8 [2].* The program below should print the items of `L = ["S", "M", "L"]` from the last to the first, but it stops with an error. Find the error and correct it.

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

## Q9: the numbers in both lists {#q9}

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

## Q10: every position of a product code {#q10}

*Q10 [4].* Write a program that reads a list of product codes, typed on one line, and a code to look for, and prints **every** position where the code appears, or "not found".

![Flowchart of Q10: every position of a product code: the path of "TSH JNS TSH CAP TSH", "TSH" in orange](../../assets/images/ch13/c13-web-q10-path.png){ width="480" }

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

## Q11: the mean, and how many are greater {#q11}

*Q11 [4].* Write a program that reads n numbers into a list, then prints their mean and how many of the numbers are greater than the mean.

![Flowchart of Q11: the mean, and how many are greater: the path of "5", "60", "75", "40", "90", "85" in orange](../../assets/images/ch13/c13-web-q11-path.png){ width="480" }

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

*Every output and every error message on this page was made by running Python 3.12.7.*
