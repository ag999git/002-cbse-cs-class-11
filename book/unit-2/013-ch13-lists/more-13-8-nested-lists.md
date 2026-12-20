# Online for 13.8: nested lists

*Chapter 13 · section 13.8. The flowcharts of the section's programs, rows of different lengths on more lists, and a student's record, every position worked out.*

## Practice: Positions in a table

The first position picks the row, the second the item in that row. A third position goes on into the item, if it is a string or a list: `marks[2][0][0]` is the first character of the name in row 2.

| Expression | Python gives |
|---|---|
| `marks[0]` | `['Riya', 78, 91]` |
| `marks[0][0]` | `'Riya'` |
| `marks[-1][-1]` | `88` |
| `marks[1][1:]` | `[85, 67]` |
| `marks[2][0][0]` | `'S'` |
| `len(marks[1])` | `3` |
| `marks[1][0] + "!"` | `'Aman!'` |
| `marks[3][0]` | error: `IndexError: list index out of range` |
| `marks[0][3]` | error: `IndexError: list index out of range` |

## Explained: Rows of different lengths

A loop `for x in row` takes each row's own length, so it works on any table.

```text
 1  sizes = [['S', 'M'], ['S', 'M', 'L', 'XL'], ['M']]
 2  for row in sizes:
 3      print(len(row), row)
```

*The screen:*

```text
2 ['S', 'M']
4 ['S', 'M', 'L', 'XL']
1 ['M']
```

A loop over a fixed `range(4)` assumes every row has 4 items, and stops at the first shorter row:

```text
 1  sizes = [['S', 'M'], ['S', 'M', 'L', 'XL'], ['M']]
 2  for row in sizes:
 3      for j in range(4):
 4          print(row[j], end=" ")
 5      print()
```

*The screen:*

```text
S M IndexError: list index out of range
```

With `range(len(row))`, each row uses its own length:

```text
 1  sizes = [['S', 'M'], ['S', 'M', 'L', 'XL'], ['M']]
 2  for row in sizes:
 3      for j in range(len(row)):
 4          print(row[j], end=" ")
 5      print()
```

*The screen:*

```text
S M 
S M L XL 
M
```

## Practice: A student's record

NCERT's record of a student (its exercise 7, in our words): the name, the roll number, the marks of five subjects as a list, and the percentage.

| Expression | Python gives |
|---|---|
| `stRecord[0]` | `'Raman'` |
| `stRecord[2]` | `[56, 98, 99, 72, 69]` |
| `stRecord[2][4]` | `69` |
| `stRecord[2][-1]` | `69` |
| `max(stRecord[2])` | `99` |
| `sum(stRecord[2]) / len(stRecord[2])` | `78.8` |
| `len(stRecord)` | `4` |
| `stRecord[1][2:]` | `'36'` |

`stRecord[0] = "Raghav"` changes the name in place; `stRecord[2][0] = 60` changes the first mark, inside the inner list.

## Flowcharts: the two programs of this section

A loop inside a loop is drawn as one loop inside the other: the inner loop's arrow back stays inside the outer one. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### The total of each row (13.8) {#row-totals}

*In the book: section 13.8.* For each row of `marks` (a name and two marks), print the name and the total of the two marks.

![Flowchart of The total of each row (13.8): its path in orange](../../assets/images/ch13/c13-web-row-totals-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = [["Riya", 78, 91],
 2           ["Aman", 85, 67],
 3           ["Sara", 92, 88]]
 4  for row in marks:
 5      total = 0
 6      for m in row[1:]:
 7          total = total + m
 8      print(row[0], total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = [["Riya", 78, 91],          ["Aman", 85, 67],          ["Sara", 92, 88]] | 1: `marks = [["Riya", 78, 91],` |
| 3 | Take the items of marks | 4: `for row in marks:` |
| 4 | An item left? | 4: `for row in marks:` |
| 5 | row = the next item | 4: `for row in marks:` |
| 6 | total = 0 | 5: `total = 0` |
| 7 | Take the items of row[1:] | 6: `for m in row[1:]:` |
| 8 | An item left? | 6: `for m in row[1:]:` |
| 9 | m = the next item | 6: `for m in row[1:]:` |
| 10 | total = total + m | 7: `total = total + m` |
| 11 | Print row[0], total | 8: `print(row[0], total)` |

*The screen:*

```text
Riya 169
Aman 152
Sara 180
```

**Answer.** Two loops, one inside the other: the outer takes a row, the inner the marks of that row. `total = 0` is inside the outer loop, so each row starts again from 0.

### Print the table (13.8) {#print-table}

*In the book: section 13.8.* Change row 1, item 1 of `scores` to 95, then print the table row by row.

![Flowchart of Print the table (13.8): its path in orange](../../assets/images/ch13/c13-web-print-table-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  scores = [[75, 80, 85],
 2            [65, 70, 75],
 3            [90, 85, 95]]
 4  scores[1][1] = 95
 5  for row in scores:
 6      for m in row:
 7          print(m, end=" ")
 8      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | scores = [[75, 80, 85],           [65, 70, 75],           [90, 85, 95]] scores[1][1] = 95 | 1: `scores = [[75, 80, 85],`; 4: `scores[1][1] = 95` |
| 3 | Take the items of scores | 5: `for row in scores:` |
| 4 | An item left? | 5: `for row in scores:` |
| 5 | row = the next item | 5: `for row in scores:` |
| 6 | Take the items of row | 6: `for m in row:` |
| 7 | An item left? | 6: `for m in row:` |
| 8 | m = the next item | 6: `for m in row:` |
| 9 | Print m, then a space | 7: `print(m, end=" ")` |
| 10 | Print: end the line | 8: `print()` |

*The screen:*

```text
75 80 85 
65 95 75 
90 85 95
```

**Answer.** The inner loop prints the marks of one row on one line (`end=" "`); the empty `print()` after it ends the line.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
