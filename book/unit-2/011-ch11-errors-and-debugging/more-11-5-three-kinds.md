# Online for 11.5: the three kinds together

*Chapter 11 · section 11.5. One more program with all three kinds, corrected one at a time; twelve misspelt words, each a syntax error or a run-time error depending on what the word was; the flowcharts of the section's program.*

## Explained: One more program, three kinds, one at a time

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

## Practice: Keyword or name?

A misspelt word gives a **syntax error** when the word was meant to be a **keyword** (`while`, `else`, `for`): Python reads the whole file first, finds a line that breaks its rules, and nothing runs. It gives a **run-time error**, a `NameError`, when the misspelt word is taken as a **name** (of a function such as `print`, or a value such as `True` written wrongly): every rule is kept, and Python finds out only when the line runs that the name has no value. Cover the answers and decide each one first.

**1.** Meant: `while`.

```text
 1  wihle stock > 0:
 2      stock = stock - 1
```

??? note "Answer 1"

    A **syntax error** on line 1: `SyntaxError: invalid syntax`. Why: the word was meant to be a keyword, so the line breaks a rule: Python finds it before any line runs.

**2.** Meant: `print`.

```text
 1  pirnt("Sale starts today")
```

??? note "Answer 2"

    A **run-time error** on line 1: `NameError: name 'pirnt' is not defined. Did you mean: 'print'?`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**3.** Meant: `True`.

```text
 1  in_stock = Ture
 2  print(in_stock)
```

??? note "Answer 3"

    A **run-time error** on line 1: `NameError: name 'Ture' is not defined`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**4.** Meant: `else`.

```text
 1  size = "M"
 2  if size == "M":
 3      print("Medium")
 4  esle:
 5      print("Other")
```

??? note "Answer 4"

    A **syntax error** on line 4: `SyntaxError: invalid syntax`. Why: the word was meant to be a keyword, so the line breaks a rule: Python finds it before any line runs.

**5.** Meant: `print`.

```text
 1  Print("Welcome")
```

??? note "Answer 5"

    A **run-time error** on line 1: `NameError: name 'Print' is not defined. Did you mean: 'print'?`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**6.** Meant: `elif`.

```text
 1  size = "S"
 2  if size == "M":
 3      print("Medium")
 4  Elif size == "S":
 5      print("Small")
```

??? note "Answer 6"

    A **syntax error** on line 4: `SyntaxError: invalid syntax`. Why: the word was meant to be a keyword, so the line breaks a rule: Python finds it before any line runs.

**7.** Meant: `range`.

```text
 1  for i in rnage(3):
 2      print(i)
```

??? note "Answer 7"

    A **run-time error** on line 1: `NameError: name 'rnage' is not defined. Did you mean: 'range'?`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**8.** Meant: `break`.

```text
 1  for i in range(3):
 2      brek
```

??? note "Answer 8"

    A **run-time error** on line 2: `NameError: name 'brek' is not defined`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**9.** Meant: `input`.

```text
 1  size = inptu("Size: ")
```

??? note "Answer 9"

    A **run-time error** on line 1: `NameError: name 'inptu' is not defined. Did you mean: 'input'?`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**10.** Meant: `None`.

```text
 1  discount = none
 2  print(discount)
```

??? note "Answer 10"

    A **run-time error** on line 1: `NameError: name 'none' is not defined. Did you mean: 'None'?`. Why: the word is taken as a name; the rules are kept, and only when the line runs does Python find that the name has no value.

**11.** Meant: `for`.

```text
 1  fro i in range(3):
 2      print(i)
```

??? note "Answer 11"

    A **syntax error** on line 1: `SyntaxError: invalid syntax`. Why: the word was meant to be a keyword, so the line breaks a rule: Python finds it before any line runs.

**12.** Meant: `if`.

```text
 1  stock = 4
 2  iff stock > 0:
 3      print("In stock")
```

??? note "Answer 12"

    A **syntax error** on line 2: `SyntaxError: invalid syntax`. Why: the word was meant to be a keyword, so the line breaks a rule: Python finds it before any line runs.

Two traps in the list. `Ture` looks like the keyword `True`, but it is not a keyword, so Python takes it as a name and stops with a `NameError` when the line runs. `brek` on a line of its own is also a name to look up, not a keyword: the loop starts, and stops at once with a `NameError`.

## Flowcharts: the program with three mistakes, after each correction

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


---

*Every output and every error message on this page was made by running Python 3.12.0.*
