# Online for 11.5 and 11.6: the three kinds together, and reading an error message

*Chapter 11 · sections 11.5 and 11.6. A whole traceback, part by part; a second program with all three kinds; the tracebacks of the eight run-time errors; three more programs whose mistake is on an earlier line.*

## A whole traceback, part by part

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

![A traceback with its parts labelled](../../assets/images/ch11/c11-traceback-v1.png){ width="560" }

*The figure that this page replaces in the printed book: the parts of a traceback labelled.*

In Class XII, when programs have functions, a traceback has several `File … line …` pairs, one for each function that was running; the last one is still where the program stopped.

## One more program, three kinds, one at a time

Meant: read the number of items and their prices, print the average price and the total after 10% off. Typed each time: 2, 100, 300.

```text
 1  items = int(input("Items: "))
 2  total = 0
 3  for i in range(items)
 4      total = total + float(input("Price: "))
 5  print("Average:", totl / items)
 6  print("With 10% off:", total - 10 / 100)
```

- **Run 1:** `SyntaxError: expected ':'` on line 3: nothing runs, not even line 1. Add the colon.
- **Run 2:** the prices are read, then `NameError: name 'totl' is not defined. Did you mean: 'total'?` on line 5. Correct `totl` to `total`.
- **Run 3:** no message. It prints `Average: 200.0` and `With 10% off: 399.9`, but 10% off ₹400 is ₹360: a logical error. `total - 10 / 100` takes away 0.1. Correct it to `total - total * 10 / 100`; now it prints `With 10% off: 360.0`.

## The tracebacks of the eight run-time errors

Each program is two or three lines; each traceback is exactly what Python printed. Read the last line first.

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

## Three more programs whose mistake is on an earlier line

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

The message names line 3. Line 1 should be `price = float(input("Price: "))`. The message names line 3, where the string was used.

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

## The flowcharts of this section's programs

Each program of the book is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. When the program stops with a run-time error, the path ends at the box where Python stops.

### One program, three mistakes (11.5): run 3, after the two names are corrected {#three}

*In the book: section 11.5.* Print the cost of 10 pens at ₹5 each. Run 3 of the book: the two names corrected, `price` still the string "5".

![Flowchart of One program, three mistakes (11.5): run 3, after the two names are corrected: its path in orange](../../assets/images/ch11/c11-web-three-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  price = "5"
 2  qty = 10
 3  total = qty * price
 4  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | price = "5" qty = 10 total = qty × price | 1: `price = "5"`; 2: `qty = 10`; 3: `total = qty * price` |
| 3 | Print "Total:", total | 4: `print("Total:", total)` |

*The screen:*

```text
Total: 5555555555
```

**Answer.** No message, but 10 * "5" repeats the string ten times: a logical error.

### One program, three mistakes (11.5): all three corrected {#three-fixed}

*In the book: section 11.5.* The same with all three mistakes corrected.

![Flowchart of One program, three mistakes (11.5): all three corrected: its path in orange](../../assets/images/ch11/c11-web-three-fixed-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  price = 5
 2  qty = 10
 3  total = qty * price
 4  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | price = 5 qty = 10 total = qty × price | 1: `price = 5`; 2: `qty = 10`; 3: `total = qty * price` |
| 3 | Print "Total:", total | 4: `print("Total:", total)` |

*The screen:*

```text
Total: 50
```

**Answer.** price is a number: Total: 50.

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


---

*Every output and every error message on this page was made by running Python 3.12.7.*
