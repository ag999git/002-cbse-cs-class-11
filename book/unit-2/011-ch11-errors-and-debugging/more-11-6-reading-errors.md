# Online for 11.6: reading an error message

*Chapter 11 · section 11.6. A whole traceback, part by part, with the figure of the book larger; the tracebacks of the eight run-time errors of section 11.3; three more programs whose mistake is on an earlier line; the flowcharts of the section's programs.*

## Explained: A whole traceback, part by part

This program prints the average of three marks, then the best mark, but asks for position 3 of a list whose positions are 0, 1 and 2:

```text
 1  marks = [45, 38, 50]
 2  total = 0
 3  for m in marks:
 4      total = total + m
 5  average = total / len(marks)
 6  print("Average:", average)
 7  print("Best:", marks[3])
```

*What Python shows:*

```text
Average: 44.333333333333336
Traceback (most recent call last):
  File "program.py", line 7, in <module>
    print("Best:", marks[3])
                   ~~~~~^^^
IndexError: list index out of range
```

| Part of the message | What it tells you |
|---|---|
| `Traceback (most recent call last):` | A run-time error happened; what follows traces back to the line where the program stopped. "Most recent call last" means the line that failed is at the bottom |
| `File "program.py", line 7, in <module>` | The file and the **line number**: where it stopped |
| `print("Best:", marks[3])` | The line itself, copied, so you need not look for it |
| `~~~~~^^^` | The marks `^` under the part of the line that failed |
| `IndexError: list index out of range` | **Read this first**: the kind of error (`IndexError`) and what went wrong |


The book's Figure 11.4, larger: the traceback of `average.py`, whose mistake is on line 2, with its parts labelled. Its flowchart is at the end of this page.

![A traceback with its parts labelled: the line where the program stopped and the kind of error](../../assets/images/ch11/c11-w2-traceback-v5-2.png){ width="760" }

In Class XII, when programs have functions, a traceback has several `File … line …` pairs, one for each function that was running; the last one is still where the program stopped.

## Practice: The tracebacks of the eight run-time errors

The eight errors of section 11.3, each in a program of two or three lines; each traceback is exactly what Python printed. Read the last line first.

**`ZeroDivisionError`**

```text
 1  students = 0
 2  total = 900
 3  print(total / students)
```

```text
Traceback (most recent call last):
  File "program.py", line 3, in <module>
    print(total / students)
          ~~~~~~^~~~~~~~~~
ZeroDivisionError: division by zero
```

**`ValueError`**

```text
 1  marks = int("4o")
 2  print(marks)
```

```text
Traceback (most recent call last):
  File "program.py", line 1, in <module>
    marks = int("4o")
            ^^^^^^^^^
ValueError: invalid literal for int() with base 10: '4o'
```

**`TypeError`**

```text
 1  total = 50
 2  print("Total: " + total)
```

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print("Total: " + total)
          ~~~~~~~~~~^~~~~~~
TypeError: can only concatenate str (not "int") to str
```

**`NameError`**

```text
 1  total = 50
 2  print(totl)
```

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(totl)
          ^^^^
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

**`IndexError`**

```text
 1  marks = [45, 38, 50]
 2  print(marks[3])
```

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(marks[3])
          ~~~~~^^^
IndexError: list index out of range
```

**`KeyError`**

```text
 1  sizes = {"S": 499, "M": 599}
 2  print(sizes["L"])
```

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(sizes["L"])
          ~~~~~^^^^^
KeyError: 'L'
```

**`EOFError`**

```text
 1  name = input("Name: ")
 2  print(name)
```

```text
Name: Traceback (most recent call last):
  File "program.py", line 1, in <module>
    name = input("Name: ")
           ^^^^^^^^^^^^^^^
EOFError: EOF when reading a line
```

**`OverflowError`**

```text
 1  x = 10.0
 2  print(x ** 400)
```

```text
Traceback (most recent call last):
  File "program.py", line 2, in <module>
    print(x ** 400)
          ~~^^~~~~
OverflowError: (34, 'Result too large')
```

`EOFError` appears when a program asks for input and none can come: here the program was run with nothing to read. In IDLE you will rarely see it, because the shell waits for you to type.

## Practice: Three more programs whose mistake is on an earlier line

In each, the line named in the message looks correct. Look above it, at where its values came from.

```text
 1  price = input("Price: ")
 2  qty = 3
 3  total = price * qty * 1.18
 4  print("With GST:", total)
```

```text
TypeError: can't multiply sequence by non-int of type 'float'
```

The message names line 3. Line 1 should be `price = float(input("Price: "))`: line 3 is only where the string was used.

```text
 1  marks = [45, 38, 50]
 2  last = len(marks)
 3  print("Last mark:", marks[last])
```

```text
IndexError: list index out of range
```

The message names line 3. Line 2 should be `last = len(marks) - 1`: the last position is one less than the length.

```text
 1  total_marks = 0
 2  for m in [45, 38, 50]:
 3      total = total + m
 4  print(total)
```

```text
NameError: name 'total' is not defined
```

The message names line 3. Line 1 gave a value to `total_marks`, but the loop uses `total`. Use one name in both places.

## Flowcharts: the program whose mistake is on line 2, before and after the correction

The last chart is `average.py` of Figure 11.4: its path ends at box 4, where Python stops, although the mistake is in box 2. Each program of the book is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. When the program stops with a run-time error, the path ends at the box where Python stops.

### The mistake is on line 2 (11.6) {#line2}

*In the book: section 11.6.* Read the number of items and their prices; print the average price (as printed in the book: with the error).

![Flowchart of The mistake is on line 2 (11.6): the path of 3, 450, 1200, 799 in orange](../../assets/images/ch11/c11-web-line2-path.png){ width="480" }

*The orange path is the run with the input 3, 450, 1200, 799. It ends at box 8: Python cannot carry out that line and stops with `ZeroDivisionError: float division by zero`. The pale boxes were never reached.*

```text
 1  items = int(input("Items: "))
 2  count = 0
 3  total = 0
 4  for i in range(items):
 5      total = total + float(input("Price: "))
 6  print("Average:", total / count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = int(input("Items: "))` |
| 3 | count = 0 total = 0 | 2: `count = 0`; 3: `total = 0` |
| 4 | i = 0 | 4: `for i in range(items):` |
| 5 | i < items? | 4: `for i in range(items):` |
| 6 | total = total + float(input("Price: ")) | 5: `total = total + float(input("Price: "))` |
| 7 | i = i + 1 | 4: `for i in range(items):` |
| 8 | Print "Average:", total / count | 6: `print("Average:", total / count)` |

*The screen for 3, 450, 1200, 799:*

```text
Items: 3
Price: 450
Price: 1200
Price: 799
ZeroDivisionError: float division by zero
```

**Answer.** count stays 0, so the division in box 7 fails although the mistake is in box 2.

*Other inputs:* 0 → nothing printed, then Python stops at box 8: `ZeroDivisionError: division by zero`.

### The mistake is on line 2, corrected (11.6) {#line2-fixed}

*In the book: section 11.6.* The same, corrected.

![Flowchart of The mistake is on line 2, corrected (11.6): the path of 3, 450, 1200, 799 in orange](../../assets/images/ch11/c11-web-line2-fixed-path.png){ width="480" }

*The orange path is the run with the input 3, 450, 1200, 799.*

```text
 1  items = int(input("Items: "))
 2  count = items
 3  total = 0
 4  for i in range(items):
 5      total = total + float(input("Price: "))
 6  print("Average:", total / count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input items | 1: `items = int(input("Items: "))` |
| 3 | count = items total = 0 | 2: `count = items`; 3: `total = 0` |
| 4 | i = 0 | 4: `for i in range(items):` |
| 5 | i < items? | 4: `for i in range(items):` |
| 6 | total = total + float(input("Price: ")) | 5: `total = total + float(input("Price: "))` |
| 7 | i = i + 1 | 4: `for i in range(items):` |
| 8 | Print "Average:", total / count | 6: `print("Average:", total / count)` |

*The screen for 3, 450, 1200, 799:*

```text
Items: 3
Price: 450
Price: 1200
Price: 799
Average: 816.3333333333334
```

**Answer.** count = items: the average is printed.

*Other inputs:* 2, 100, 300 → `Average: 200.0`.

### average.py (11.6, Figure 11.4): the mistake is on line 2 {#average}

*In the book: section 11.6, Figure 11.4.* The program of Figure 11.4 (`average.py`): add three bills and print their total and average. Line 2 gives `count` the value 0 instead of 3.

![Flowchart of average.py (11.6, Figure 11.4): the mistake is on line 2: its path in orange](../../assets/images/ch11/c11-web-average-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 4: Python cannot carry out that line and stops with `ZeroDivisionError: division by zero`. The pale boxes were never reached.*

```text
 1  total = 450 + 1200 + 799
 2  count = 0
 3  print("Total:", total)
 4  print("Average:", total / count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 450 + 1200 + 799 count = 0 | 1: `total = 450 + 1200 + 799`; 2: `count = 0` |
| 3 | Print "Total:", total | 3: `print("Total:", total)` |
| 4 | Print "Average:", total / count | 4: `print("Average:", total / count)` |

*The screen:*

```text
Total: 2449
ZeroDivisionError: division by zero
```

**Answer.** count is 0, so the division fails; the mistake is count = 0 (it should be 3).


---

*Every output and every error message on this page was made by running Python 3.12.0.*
