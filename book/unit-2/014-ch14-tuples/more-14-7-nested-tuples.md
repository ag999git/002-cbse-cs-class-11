# Online for 14.7: nested tuples

*Chapter 14 · section 14.7. The flowcharts of the section's programs, positions in another table of records, rows of different lengths, and what happens when a record has the wrong number of fields.*

## See it: Choose a row and a column

The interactive page [Choose a row and a column](see-it-row-and-column.md) draws a nested tuple as a grid: choose a row and a column, and see the item, the row, or Python's error.

## Practice: Positions in another table

Each record of `week` is a day, the items sold and the items returned. The first position picks the record, the second the field. A third position goes on into the field, if it is a string or a tuple: `week[2][0][0]` is the first letter of the day in record 2.

`week = (('Mon', 12, 4), ('Tue', 7, 2), ('Wed', 15, 6))`

| Expression | Python gives |
|---|---|
| `week[0]` | `('Mon', 12, 4)` |
| `week[0][0]` | `'Mon'` |
| `week[-1][-1]` | `6` |
| `week[1][1:]` | `(7, 2)` |
| `week[2][0][0]` | `'W'` |
| `len(week)` | `3` |
| `len(week[1])` | `3` |
| `week[1][1] - week[1][2]` | `5` |
| `week[3][0]` | error: `IndexError: tuple index out of range` |
| `week[0][3]` | error: `IndexError: tuple index out of range` |

## Practice: A loop that unpacks each record

`for day, sold, back in week:` gives each field its name, and the body works out the items kept.

```text
 1  week = (('Mon', 12, 4), ('Tue', 7, 2), ('Wed', 15, 6))
 2  for day, sold, back in week:
 3      print(day, sold - back)
```

*The screen:*

```text
Mon 8
Tue 5
Wed 9
```

If one record has a missing field, the loop stops at that record: three names, two items.

```text
 1  week = (('Mon', 12, 4), ('Tue', 7), ('Wed', 15, 6))
 2  for day, sold, back in week:
 3      print(day, sold - back)
```

*The screen:*

```text
Mon 8
ValueError: not enough values to unpack (expected 3, got 2)
```

## Explained: Rows of different lengths

The rows of a nested tuple need not have the same length: here, the sizes in which three items come. A loop over the items of each row takes each row's own length:

```text
 1  sizes = (('S', 'M'), ('S', 'M', 'L', 'XL'), ('M',))
 2  for row in sizes:
 3      print(len(row), row)
```

*The screen:*

```text
2 ('S', 'M')
4 ('S', 'M', 'L', 'XL')
1 ('M',)
```

A loop over a fixed `range(4)` assumes every row has 4 items, and stops at the first shorter row:

```text
 1  sizes = (('S', 'M'), ('S', 'M', 'L', 'XL'), ('M',))
 2  for row in sizes:
 3      for j in range(4):
 4          print(row[j], end=" ")
 5      print()
```

*The screen:*

```text
S M IndexError: tuple index out of range
```

With `range(len(row))`, each row uses its own length:

```text
 1  sizes = (('S', 'M'), ('S', 'M', 'L', 'XL'), ('M',))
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

## Explained: No level of a tuple of tuples can change

The inner tuples are tuples too, so neither a row nor an item of a row can be replaced.

| Line | Python's message |
|---|---|
| `grid[0][0] = 9` | `TypeError: 'tuple' object does not support item assignment` |
| `grid[0] = (9, 2)` | `TypeError: 'tuple' object does not support item assignment` |

## Flowcharts: the two programs of this section

A loop that unpacks a record is drawn with the unpacking as its own box. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### A loop that unpacks each record (14.7, `report.py`) {#report}

*In the book: section 14.7.* For each record of `students` (roll number, name, marks), print the roll number and the name with "Distinction" for marks of 80 or more, and "Pass" otherwise.

![Flowchart of A loop that unpacks each record (14.7, report.py): its path in orange](../../assets/images/ch14/c14-web-report-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  students = ((101, "Aman", 85),
 2              (102, "Geet", 90),
 3              (103, "Ravi", 78))
 4  for roll, name, mark in students:
 5      if mark >= 80:
 6          print(roll, name, "Distinction")
 7      else:
 8          print(roll, name, "Pass")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | students = ((101, "Aman", 85),             (102, "Geet", 90),             (103, "Ravi", 78)) | 1: `students = ((101, "Aman", 85),` |
| 3 | Take the items of students | 4: `for roll, name, mark in students:` |
| 4 | An item left? | 4: `for roll, name, mark in students:` |
| 5 | roll, name, mark = the next item | 4: `for roll, name, mark in students:` |
| 6 | mark ≥ 80? | 5: `if mark >= 80:` |
| 7 | Print roll, name, "Distinction" | 6: `print(roll, name, "Distinction")` |
| 8 | Print roll, name, "Pass" | 8: `print(roll, name, "Pass")` |

*The screen:*

```text
101 Aman Distinction
102 Geet Distinction
103 Ravi Pass
```

**Answer.** `for roll, name, mark in students:` is drawn as three boxes; the third gives each of the three names its item of the record, as a tuple assignment does.

### The mean of each row (14.7, `row_means.py`) {#row-means}

*In the book: section 14.7.* The marks of three students in three tests are the nested tuple `marks = ((78, 85, 62), (90, 71, 88), (55, 67, 73))`, one row per student. Print the mean of each student's marks.

![Flowchart of The mean of each row (14.7, row_means.py): its path in orange](../../assets/images/ch14/c14-web-row-means-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = ((78, 85, 62), (90, 71, 88),
 2           (55, 67, 73))
 3  for row in marks:
 4      print(sum(row) / len(row))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = ((78, 85, 62), (90, 71, 88),          (55, 67, 73)) | 1: `marks = ((78, 85, 62), (90, 71, 88),` |
| 3 | Take the items of marks | 3: `for row in marks:` |
| 4 | An item left? | 3: `for row in marks:` |
| 5 | row = the next item | 3: `for row in marks:` |
| 6 | Print sum(row) / len(row) | 4: `print(sum(row) / len(row))` |

*The screen:*

```text
75.0
83.0
65.0
```

**Answer.** Each `row` is a whole tuple of three marks; `sum(row) / len(row)` is its mean.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
