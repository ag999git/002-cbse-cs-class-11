# Online for 9.4: if–else

*Chapter 9 · section 9.4. Why one if–else is better than two ifs, five two-way decisions run both ways, and the larger of two numbers with its algorithm.*

## Explained: Why not two `if`s instead of `if`–`else`?

Both programs below print the same for every number. But the right one asks one question, and its `else` cannot be missed or contradicted. The left one asks two, and if one condition is edited later (say `>` to `>=` in line 2 only) both blocks may run, or neither.

**Two `if`s:**

```python
n = 0
if n > 0:
    print("positive")
if n <= 0:
    print("not positive")
```

**One `if`–`else`:**

```python
n = 0
if n > 0:
    print("positive")
else:
    print("not positive")
```

Both print `not positive` for 0. **The one edit that breaks it:** change line 2 of the first program to `if n >= 0:` and it prints **both** lines for 0 (run here: `positive` then `not positive`). An `else` can never do that: it runs exactly when its `if` did not.

Try both in [Which branch runs?](see-it-which-branch-runs.md) (**Two separate ifs** and **One chain**).

## Practice: Five two-way decisions

Each program has an `if`–`else`, and each is run for both branches: first the `if` block, then the `else` block. Predict both outputs first.

**1. Can the order still be returned?.**

```python
days = int(input("Days since delivery: "))
if days <= 7:
    print("You can return it")
else:
    print("The return window has closed")
```

*Output (typed: 5):*

```text
Days since delivery: 5
You can return it
```

*Typed 9 instead:*

```text
Days since delivery: 9
The return window has closed
```

Exactly 7 days is still allowed: `<=`.

**2. A driving licence.**

```python
age = int(input("Age: "))
learner = input("Learner's licence for 30 days? (y/n): ")
if age >= 18 and learner == "y":
    print("You may apply for a driving licence")
else:
    print("Not yet")
```

*Output (typed: 19, y):*

```text
Age: 19
Learner's licence for 30 days? (y/n): y
You may apply for a driving licence
```

*Typed 17, y instead:*

```text
Age: 17
Learner's licence for 30 days? (y/n): y
Not yet
```

Two conditions joined by `and`, so still one `if`–`else`: both must be true for the `if` block.

**3. Attendance for the exam.**

```python
attended = int(input("Classes attended: "))
held = int(input("Classes held: "))
percent = attended * 100 / held
if percent >= 75:
    print("May sit the exam:", percent, "%")
else:
    print("Short of attendance:", percent, "%")
```

*Output (typed: 150, 180):*

```text
Classes attended: 150
Classes held: 180
May sit the exam: 83.33333333333333 %
```

*Typed 100, 160 instead:*

```text
Classes attended: 100
Classes held: 160
Short of attendance: 62.5 %
```

The percentage is a `float`, so it may print many digits (Chapter 12 shows how to round it for printing).

**4. Cash on delivery.**

```python
bill = float(input("Bill: "))
if bill <= 5000:
    print("Cash on delivery is available")
else:
    print("Please pay online for orders above 5000")
```

*Output (typed: 1299):*

```text
Bill: 1299
Cash on delivery is available
```

*Typed 7500 instead:*

```text
Bill: 7500
Please pay online for orders above 5000
```

One condition, two messages: exactly one of them is printed.

**5. Battery saver.**

```python
battery = int(input("Battery %: "))
if battery < 20:
    mode = "saver"
else:
    mode = "normal"
print("Phone mode:", mode)
```

*Output (typed: 15):*

```text
Battery %: 15
Phone mode: saver
```

*Typed 64 instead:*

```text
Battery %: 64
Phone mode: normal
```

The decision chooses a value; the print comes once, after it (habit 4 of section 9.8).

## The larger of two numbers, with its flowchart and algorithm

*Problem:* read two numbers and print the larger one; if they are equal, say so. This is asked in school papers as "write the algorithm, draw the flowchart and write the program". There are three answers, so the program needs `if`–`elif`–`else` (section 9.5); with only `if`–`else` two equal numbers would be reported as "b is larger".

![The larger of two numbers.](../../assets/images/ch09/c09-web-m-larger-path.png){ width="420" }

*The larger of two numbers. The orange path is the input 12, 7; boxes are numbered as in the book.*

**The algorithm**, step numbers as the box numbers:

1. Start.
2. Input a and b.
3. If a > b, go to step 4; otherwise go to step 5.
4. Print a. Go to step 8.
5. If b > a, go to step 6; otherwise go to step 7.
6. Print b. Go to step 8.
7. Print "Both are equal".
8. Stop.

**The program:**

```python
a = float(input("a: "))
b = float(input("b: "))
if a > b:
    print("Larger:", a)
elif b > a:
    print("Larger:", b)
else:
    print("Both are equal")
```

*Output (typed: 12, 7):*

```text
a: 12
b: 7
Larger: 12.0
```

*Other inputs:* 3, 9.5 → `Larger: 9.5`; 4, 4 → `Both are equal`.

---

*Every output on this page was made by running Python 3.12.0.*
