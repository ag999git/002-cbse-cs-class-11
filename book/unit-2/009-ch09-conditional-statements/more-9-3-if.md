# Online for 9.3: the one-way if

*Chapter 9 · section 9.3. Five one-way decisions, each run both ways, and the absolute value with abs().*

## Practice: Five one-way decisions

Each program has an `if` with **no** `else`: the block runs when the condition is true, and nothing extra happens when it is false. Each one is run twice: first with an input that takes the block, then with one that skips it. Predict both outputs first.

**1. A free gift for a big bill.**

```python
bill = float(input("Bill: "))
if bill > 2000:
    print("A free tote bag is added to your order")
print("Bill:", bill)
```

*Output (typed: 2500):*

```text
Bill: 2500
A free tote bag is added to your order
Bill: 2500.0
```

*Typed 1800 instead:*

```text
Bill: 1800
Bill: 1800.0
```

For 1800 the condition is false: line 3 is skipped, and line 4 runs as always.

**2. A low-stock warning.**

```python
qty = int(input("Pieces left: "))
if qty < 5:
    print("Only", qty, "left: order more")
print("Stock checked")
```

*Output (typed: 3):*

```text
Pieces left: 3
Only 3 left: order more
Stock checked
```

*Typed 12 instead:*

```text
Pieces left: 12
Stock checked
```

With 12 pieces nothing is wrong, so nothing extra is printed.

**3. A late fee.**

```python
days_late = int(input("Days late: "))
fee = 0
if days_late > 0:
    fee = days_late * 10
print("Late fee:", fee)
```

*Output (typed: 4):*

```text
Days late: 4
Late fee: 40
```

*Typed 0 instead:*

```text
Days late: 0
Late fee: 0
```

The fee starts at 0; the block changes it only when the return is late. The print comes once, after the decision.

**4. Too many wrong passwords.**

```python
tries = int(input("Wrong tries: "))
if tries >= 3:
    print("Account locked for 30 minutes")
print("Tries so far:", tries)
```

*Output (typed: 3):*

```text
Wrong tries: 3
Account locked for 30 minutes
Tries so far: 3
```

*Typed 1 instead:*

```text
Wrong tries: 1
Tries so far: 1
```

Exactly 3 is a "lock" (`>=`); 1 wrong try is skipped.

**5. A coupon code.**

```python
price = float(input("Price: "))
code = input("Coupon: ")
if code == "NEW50":
    price = price - 50
print("To pay:", price)
```

*Output (typed: 799, NEW50):*

```text
Price: 799
Coupon: NEW50
To pay: 749.0
```

*Typed 799, new50 instead:*

```text
Price: 799
Coupon: new50
To pay: 799.0
```

Strings are compared exactly: `"new50"` is not `"NEW50"`, so the block is skipped.

In every program the last line is at the left edge, outside the block, so it runs for every input. Choose a one-way `if` when the "false" case needs nothing done.

## Explained: The absolute value with `abs()`

The book's absolute.py makes a negative number positive with one `if`: `if n < 0: n = -n`. Python also has a built-in function for it, `abs()`, which gives the size of a number without its sign.

**absolute.py** (the book):

```python
n = int(input("Enter a number: "))
if n < 0:
    n = -n
print("Absolute value:", n)
```

*Runs:* -7 → `Absolute value: 7`; 0 → `Absolute value: 0`; 7 → `Absolute value: 7`.

**With `abs()`:**

```pycon
>>> abs(-7)
7
>>> abs(0)
0
>>> abs(7)
7
>>> abs(-2.5)
2.5
```

Both give 7, 0 and 7. **Why does the exam still ask for the program?** Because the question is about the decision, not the answer: "write a program to find the absolute value" tests whether you can write a one-way `if`. In the exam, write the `if` unless the question says you may use a built-in function; in your own programs, `abs()` is shorter and clearer.

---

*Every output on this page was made by running Python 3.12.0.*
