# Online for 10.8: nested loops, patterns, sep and end

*Chapter 10 · section 10.8. A nested loop as a digital clock; how to plan any pattern; seven more patterns, each with its row rule; the print() playground for sep and end; the flowcharts of the section's programs. NCERT's two exercise patterns are printed in the book (Q26 and Q29), and so is the pyramid with its row table (10.8).*

## Explained: A nested loop is a digital clock

A digital clock shows hours and minutes. For every single hour, the minutes go all the way from 00 to 59; only then does the hour move on by one, so a day has 24 × 60 = 1,440 minute readings. A nested loop works the same way: for every iteration of the outer loop, the inner loop makes all its iterations.

![A digital clock: the hour is the outer loop, the minutes the inner loop; 09:59 is followed by 10:00](../../assets/images/ch10/c10-col-clock.png){ width="720" }

*The program `for hour in range(24):` / `for minute in range(60):` / `print(hour, minute)` prints 1,440 lines, from 0 0 to 23 59.*

## Explained: How to plan any pattern

1. Count the **rows**: that is the outer loop.
2. For row `r`, write down what it holds: how many spaces, how many symbols, which numbers. Find the rule in terms of `r`.
3. The inner loop (or a string repeated with `*`) prints one row; `print()` ends the row.

`"*" * 3` is `"***"`: a string repeated (section 8.2) prints a row without an inner loop.

## Practice: Seven more patterns

Each with its row rule, its program and its output (run).

### Right triangle of stars

*Rule:* row r has r stars.

<div class="grid" markdown>

```python
n = 5
for r in range(1, n + 1):
    print("*" * r)
```

```text
*
**
***
****
*****
```

</div>

### Upside-down triangle

*Rule:* row r has n − r + 1 stars.

<div class="grid" markdown>

```python
n = 5
for r in range(n, 0, -1):
    print("*" * r)
```

```text
*****
****
***
**
*
```

</div>

### Numbers 1 to r

*Rule:* row r: 1 to r.

<div class="grid" markdown>

```python
n = 5
for r in range(1, n + 1):
    for c in range(1, r + 1):
        print(c, end=" ")
    print()
```

```text
1 
1 2 
1 2 3 
1 2 3 4 
1 2 3 4 5
```

</div>

### The row number r times

*Rule:* row r: r, r times.

<div class="grid" markdown>

```python
n = 5
for r in range(1, n + 1):
    for c in range(r):
        print(r, end=" ")
    print()
```

```text
1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5
```

</div>

### Counting on (Floyd's triangle)

*Rule:* k never restarts.

<div class="grid" markdown>

```python
n = 4
k = 1
for r in range(1, n + 1):
    for c in range(r):
        print(k, end=" ")
        k = k + 1
    print()
```

```text
1 
2 3 
4 5 6 
7 8 9 10
```

</div>

### Letters A, AB, ABC

*Rule:* chr(65) is "A" (Chapter 12).

<div class="grid" markdown>

```python
n = 5
for r in range(1, n + 1):
    for c in range(r):
        print(chr(65 + c), end="")
    print()
```

```text
A
AB
ABC
ABCD
ABCDE
```

</div>

### An upside-down pyramid

*Rule:* the book's pyramid with its rows counted down: n − r spaces, 2r − 1 stars.

<div class="grid" markdown>

```python
n = 4
for r in range(n, 0, -1):
    print(" " * (n - r) + "*" * (2 * r - 1))
```

```text
*******
 *****
  ***
   *
```

</div>

## See it: The `print()` playground

`print()` puts `sep` between the values (a space unless you say otherwise) and `end` after the last one (a new line unless you say otherwise). Both are **keyword arguments**: they are given by name, after the values. Chapter 7's page [print() before Chapter 10](../007-ch07-data-types-input-output/before-chapter-10-sep-and-end.md) shows them for school tests that come before this chapter.

| Program | Output (run; · is a space, ⏎ a new line) |
|---|---|
| `print(1, 2, 3)` | `1·2·3⏎` |
| `print(1, 2, 3, sep="")` | `123⏎` |
| `print(1, 2, 3, sep="-")` | `1-2-3⏎` |
| `print(1, 2, 3, sep=", ")` | `1,·2,·3⏎` |
| `print("A", end="")` then `print("B")` | `AB⏎` |
| `print("A", end=" ")` then `print("B")` | `A·B⏎` |
| `print(1, 2, 3, sep="+", end="=6")` | `1+2+3=6` |
| `print("x", "y", sep="\n")` | `x⏎y⏎` |
| `print()` then `print("after an empty line")` | `⏎after·an·empty·line⏎` |

**Common mistake:** writing `end` before the values (`print(end="", "A")`) or without its name: `SyntaxError: positional argument follows keyword argument`.

## Flowchart: Two loops

*The book's Figure 10.8, larger:* the nested loop of Two loops; the inner loop (boxes 5–8) is the body of the outer loop.

![A nested loop: the inner loop (boxes 5-8) is the body of the outer loop](../../assets/images/ch10/c10-w2-nested-v5-2.png){ width="420" }

Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section 10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

### Two loops (10.8): a nested loop {#twoloops}

*In the book: section 10.8.* Print every pair i, j for i from 0 to 2 and j from 0 to 1.

![Flowchart of Two loops (10.8): a nested loop: its path in orange](../../assets/images/ch10/c10-web-twoloops-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for i in range(1, 4):
 2      for j in range(1, 3):
 3          print(i, j)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 1 | 1: `for i in range(1, 4):` |
| 3 | i ≤ 3? | 1: `for i in range(1, 4):` |
| 4 | j = 1 | 2: `for j in range(1, 3):` |
| 5 | j ≤ 2? | 2: `for j in range(1, 3):` |
| 6 | Print i, j | 3: `print(i, j)` |
| 7 | j = j + 1 | 2: `for j in range(1, 3):` |
| 8 | i = i + 1 | 1: `for i in range(1, 4):` |

*The screen:*

```text
1 1
1 2
2 1
2 2
3 1
3 2
```

**Answer.** The inner loop starts again from 0 for every value of the outer loop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Two loops (10.8): a nested loop".*

## Also here: the flowcharts of Patterns 1, 2 and 3 and of pyramid.py

Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section 10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

### Pattern 1 (10.8) {#pattern1}

*In the book: section 10.8.* Print a triangle of stars: one star in the first row, two in the second, up to five.

![Flowchart of Pattern 1 (10.8): its path in orange](../../assets/images/ch10/c10-web-pattern1-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for r in range(1, 6):
 2      for c in range(r):
 3          print("*", end="")
 4      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | r = 1 | 1: `for r in range(1, 6):` |
| 3 | r ≤ 5? | 1: `for r in range(1, 6):` |
| 4 | c = 0 | 2: `for c in range(r):` |
| 5 | c < r? | 2: `for c in range(r):` |
| 6 | Print "*", no new line | 3: `print("*", end="")` |
| 7 | c = c + 1 | 2: `for c in range(r):` |
| 8 | Print: end the line | 4: `print()` |
| 9 | r = r + 1 | 1: `for r in range(1, 6):` |

*The screen:*

```text
*
**
***
****
*****
```

![Pattern 1 as a grid: row r in its own colour, with its r stars numbered c = 0 to r - 1](../../assets/images/ch10/c10-col-pattern1.png){ width="720" }

*Row r is made by one iteration of the outer loop; its stars by the inner loop `range(r)`, which gives c = 0 to r − 1, that is r stars.*

**Answer.** The inner loop prints the stars of one row; print() ends the row.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Pattern 1 (10.8)".*

### Pattern 2 (10.8) {#pattern2}

*In the book: section 10.8.* Print 12345, 1234, 123, 12, 1, one row per line.

![Flowchart of Pattern 2 (10.8): its path in orange](../../assets/images/ch10/c10-web-pattern2-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for r in range(5, 0, -1):
 2      for c in range(1, r + 1):
 3          print(c, end="")
 4      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | r = 5 | 1: `for r in range(5, 0, -1):` |
| 3 | r > 0? | 1: `for r in range(5, 0, -1):` |
| 4 | c = 1 | 2: `for c in range(1, r + 1):` |
| 5 | c ≤ r? | 2: `for c in range(1, r + 1):` |
| 6 | Print c, no new line | 3: `print(c, end="")` |
| 7 | c = c + 1 | 2: `for c in range(1, r + 1):` |
| 8 | Print: end the line | 4: `print()` |
| 9 | r = r − 1 | 1: `for r in range(5, 0, -1):` |

*The screen:*

```text
12345
1234
123
12
1
```

**Answer.** See the book for the explanation.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Pattern 2 (10.8)".*

### Pattern 3 (10.8) {#pattern3}

*In the book: section 10.8.* Print A, AB, ABC, ABCD, ABCDE, taking the letters from the string "ABCDE" and leaving its loop with break.

![Flowchart of Pattern 3 (10.8): its path in orange](../../assets/images/ch10/c10-web-pattern3-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for r in range(1, 6):
 2      count = 0
 3      for ch in "ABCDE":
 4          print(ch, end="")
 5          count = count + 1
 6          if count == r:
 7              break
 8      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | r = 1 | 1: `for r in range(1, 6):` |
| 3 | r ≤ 5? | 1: `for r in range(1, 6):` |
| 4 | count = 0 | 2: `count = 0` |
| 5 | Take the items of "ABCDE" | 3: `for ch in "ABCDE":` |
| 6 | An item left? | 3: `for ch in "ABCDE":` |
| 7 | ch = the next item | 3: `for ch in "ABCDE":` |
| 8 | Print ch, no new line | 4: `print(ch, end="")` |
| 9 | count = count + 1 | 5: `count = count + 1` |
| 10 | count == r? | 6: `if count == r:` |
| 11 | Print: end the line | 8: `print()` |
| 12 | r = r + 1 | 1: `for r in range(1, 6):` |

*The screen:*

```text
A
AB
ABC
ABCD
ABCDE
```

**Answer.** Two loops: the outer one counts the rows, the inner one takes the letters of "ABCDE"; the `break` leaves only the inner loop, after `r` letters.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Pattern 3 (10.8)".*

### pyramid.py (10.8): a pattern with spaces {#pyramid}

*In the book: section 10.8.* Print a pyramid of stars with 4 rows: row r starts with n − r spaces and has 2r − 1 stars.

![Flowchart of pyramid.py (10.8): a pattern with spaces: its path in orange](../../assets/images/ch10/c10-web-pyramid-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  n = 4
 2  for r in range(1, n + 1):
 3      sp = " " * (n - r)
 4      st = "*" * (2 * r - 1)
 5      print(sp + st)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 4 | 1: `n = 4` |
| 3 | r = 1 | 2: `for r in range(1, n + 1):` |
| 4 | r ≤ n? | 2: `for r in range(1, n + 1):` |
| 5 | sp = " " × (n - r) st = "*" × (2 × r - 1) | 3: `sp = " " * (n - r)`; 4: `st = "*" * (2 * r - 1)` |
| 6 | Print sp + st | 5: `print(sp + st)` |
| 7 | r = r + 1 | 2: `for r in range(1, n + 1):` |

*The screen:*

```text
   *
  ***
 *****
*******
```

**Answer.** One loop over the rows; the spaces and the stars of each row are strings repeated (section 8.2).

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "pyramid.py (10.8): a pattern with spaces".*


---

*Every output on this page was made by running Python 3.12.0.*
