# Online for 11.1: errors and debugging

*Chapter 11 · section 11.1. When Python checks a line in the shell and in a file; fifteen more lines whose kind you name; one program tested with four inputs, then debugged; the figure of the book larger.*

## Explained: Shell or file?

Section 11.1 says that a syntax error stops a program **before any line runs**, and its NCERT box says that the shell checks **one statement at a time**. Here are both, run in Python 3.12.0. In the shell (the `>>>` prompt, which IDLE's window imitates) each statement is checked when you press Enter and run at once:

```text
>>> print("A")
A
>>> prnt "B"
  File "<stdin>", line 1
    prnt "B"
         ^^^
SyntaxError: invalid syntax
>>> print("C")
C
```

`A` was printed before the bad statement was even typed; the error stopped only `prnt "B"`; `print("C")` still ran. The same three lines saved in a file and run (F5):

```text
 1  print("A")
 2  prnt "B"
 3  print("C")
```

*What the screen shows:* only the message, `SyntaxError: invalid syntax`, for line 2. Nothing is printed, not even `A`: Python checked the whole file before it ran line 1.

**A bracket left open.** The shell does not give an error at once: it shows `...` and waits for the rest of the statement.

```text
>>> total = (450 + 1200
... + 799)
>>> print(total)
2449
```

In a file, the next line is read as part of the bracket, and the file stops before it runs: `SyntaxError: '(' was never closed`.

**A colon left out.** In the shell the error comes as soon as you press Enter on the header; the statements after it still run:

```text
>>> print("Bill")
Bill
>>> if 1497 > 1000
  File "<stdin>", line 1
    if 1497 > 1000
                  ^
SyntaxError: expected ':'
>>> print("Done")
Done
```

In the exam, answer for a program in a file: a syntax error is found before the program runs, so no line runs.

**One program, three runs.** The figure of section 11.1 (Figure 11.2), larger: the same bill program run three times, each time with one mistake.

![One program, three mistakes: which lines run, and what the screen shows](../../assets/images/ch11/c11-w1-three-runs-v5-2.png){ width="760" }

## Practice: Name the kind

Fifteen more lines from the store's programs, five of each kind, mixed. For each, say whether it has a **syntax**, a **run-time** or a **logical** error, and why. Each was run in Python 3.12.0; a logical error is one that runs without a message and prints something other than the corrected program.

**1.** It should print a notice.

```text
 1  print("Sale starts today)
```

??? note "Answer 1"

    **Syntax error:** Python stops before any line runs, with `SyntaxError: unterminated string literal (detected at line 1)` on line 1.

    *Corrected:*

    ```python
    print("Sale starts today")
    ```
    

**2.** It should welcome a shopper.

```text
 1  Print("Welcome")
```

??? note "Answer 2"

    **Run-time error:** the program starts, and stops on line 1 with `NameError: name 'Print' is not defined. Did you mean: 'print'?`.

    *Corrected:*

    ```python
    print("Welcome")
    ```
    

**3.** It should print the cost of 3 shirts at ₹1200.

```text
 1  price = 1200
 2  qty = 3
 3  print("Total:", price + qty)
```

??? note "Answer 3"

    **Logical error:** no message: it prints `Total: 1203`, but the answer should be `Total: 3600`.

    *Corrected:*

    ```python
    price = 1200
    qty = 3
    print("Total:", price * qty)
    ```
    

**4.** It should print each item.

```text
 1  for item in ["shirt", "jeans"]
 2      print(item)
```

??? note "Answer 4"

    **Syntax error:** Python stops before any line runs, with `SyntaxError: expected ':'` on line 1.

    *Corrected:*

    ```python
    for item in ["shirt", "jeans"]:
        print(item)
    ```
    

**5.** It should share ₹1200 of sales among the staff on duty.

```text
 1  staff = 0
 2  print(1200 / staff)
```

??? note "Answer 5"

    **Run-time error:** the program starts, and stops on line 2 with `ZeroDivisionError: division by zero`.

    *Corrected:*

    ```python
    staff = 3
    print(1200 / staff)
    ```
    

**6.** It should print 10% of ₹2500.

```text
 1  print("10% of 2500 is", 2500 * 10)
```

??? note "Answer 6"

    **Logical error:** no message: it prints `10% of 2500 is 25000`, but the answer should be `10% of 2500 is 250.0`.

    *Corrected:*

    ```python
    print("10% of 2500 is", 2500 * 10 / 100)
    ```
    

**7.** It should say when a size is sold out.

```text
 1  stock = 0
 2  if stock = 0:
 3      print("Sold out")
```

??? note "Answer 7"

    **Syntax error:** Python stops before any line runs, with `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` on line 2.

    *Corrected:*

    ```python
    stock = 0
    if stock == 0:
        print("Sold out")
    ```
    

**8.** It should print the third colour.

```text
 1  colours = ["red", "blue"]
 2  print(colours[2])
```

??? note "Answer 8"

    **Run-time error:** the program starts, and stops on line 2 with `IndexError: list index out of range`.

    *Corrected:*

    ```python
    colours = ["red", "blue", "green"]
    print(colours[2])
    ```
    

**9.** It should print the seven days of a sale.

```text
 1  for day in range(1, 7):
 2      print("Day", day)
```

??? note "Answer 9"

    **Logical error:** no message: it prints `Day 1 / Day 2 / Day 3 / Day 4 / Day 5 / Day 6`, but the answer should be `Day 1 / Day 2 / Day 3 / Day 4 / Day 5 / Day 6 / Day 7`.

    *Corrected:*

    ```python
    for day in range(1, 8):
        print("Day", day)
    ```
    

**10.** It should read a quantity.

```text
 1  qty = int(input("Qty: ")
 2  print(qty)
```

??? note "Answer 10"

    **Syntax error:** Python stops before any line runs, with `SyntaxError: '(' was never closed` on line 1.

    *Corrected:*

    ```python
    qty = int(input("Qty: "))
    print(qty)
    ```
    

**11.** It should turn a price into a whole number.

```text
 1  price = int("499.50")
 2  print(price)
```

??? note "Answer 11"

    **Run-time error:** the program starts, and stops on line 1 with `ValueError: invalid literal for int() with base 10: '499.50'`.

    *Corrected:*

    ```python
    price = int(float("499.50"))
    print(price)
    ```
    

**12.** It should change 100 °C to Fahrenheit.

```text
 1  celsius = 100
 2  print("Fahrenheit:", celsius * 9 / 5 - 32)
```

??? note "Answer 12"

    **Logical error:** no message: it prints `Fahrenheit: 148.0`, but the answer should be `Fahrenheit: 212.0`.

    *Corrected:*

    ```python
    celsius = 100
    print("Fahrenheit:", celsius * 9 / 5 + 32)
    ```
    

**13.** It should keep the class of a student.

```text
 1  class = "XI"
 2  print(class)
```

??? note "Answer 13"

    **Syntax error:** Python stops before any line runs, with `SyntaxError: invalid syntax` on line 1.

    *Corrected:*

    ```python
    grade = "XI"
    print(grade)
    ```
    

**14.** It should look up the stock of size XL.

```text
 1  stock = {"S": 4, "M": 2}
 2  print(stock["XL"])
```

??? note "Answer 14"

    **Run-time error:** the program starts, and stops on line 2 with `KeyError: 'XL'`.

    *Corrected:*

    ```python
    stock = {"S": 4, "M": 2, "XL": 1}
    print(stock["XL"])
    ```
    

**15.** It should count the items in a cart.

```text
 1  count = 0
 2  for item in ["shirt", "jeans", "cap"]:
 3      count = 1
 4  print(count)
```

??? note "Answer 15"

    **Logical error:** no message: it prints `1`, but the answer should be `3`.

    *Corrected:*

    ```python
    count = 0
    for item in ["shirt", "jeans", "cap"]:
        count = count + 1
    print(count)
    ```
    

## Explained: Testing and debugging

The store gives **10% off on a bill of ₹1000 or more**. A developer wrote this program:

```text
 1  bill = float(input("Bill: "))
 2  if bill > 1000:
 3      bill = bill - bill * 10 / 100
 4  print("To pay:", bill)
```

**Testing** tells you *that* something is wrong. Choose inputs whose answers you can work out by hand: a typical value below the limit, one above it, the edge (exactly 1000), and the value just below the edge. Work out each answer first, then run the program.

| Typed | Worked out by hand | The program prints | Right? |
|:-:|---|---|:-:|
| 500 | To pay: 500.0 | To pay: 500.0 | Yes |
| 2000 | To pay: 1800.0 | To pay: 1800.0 | Yes |
| 1000 | To pay: 900.0 | To pay: 1000.0 | **No** |
| 999 | To pay: 999.0 | To pay: 999.0 | Yes |

The tests found a bug: 1000 should get the discount and does not. No message appeared, so it is a logical error.

**Debugging** finds *where and why*, and mends it. Follow the run for 1000 line by line:

1. Line 1 gives `bill` the value 1000.0.
2. Line 2 asks `1000.0 > 1000`: **False**, because 1000 is not greater than 1000. So line 3 is skipped.
3. Line 4 prints 1000.0: no discount.

The rule says "1000 **or more**", so the test must be `>=`. Change line 2 to `if bill >= 1000:`, then run **all four tests again**, not only the one that failed (a correction can break another case):

| Typed | Worked out by hand | The corrected program prints | Right? |
|:-:|---|---|:-:|
| 500 | To pay: 500.0 | To pay: 500.0 | Yes |
| 2000 | To pay: 1800.0 | To pay: 1800.0 | Yes |
| 1000 | To pay: 900.0 | To pay: 900.0 | Yes |
| 999 | To pay: 999.0 | To pay: 999.0 | Yes |

All four pass. This is why the edge value is always one of your tests (section 11.7): the mistake was exactly at the edge.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
