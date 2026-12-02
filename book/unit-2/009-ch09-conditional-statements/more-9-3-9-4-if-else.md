# Online for 9.3 and 9.4: if and if–else

*Chapter 9 · sections 9.3 and 9.4. More small programs, the larger of two numbers with its flowchart and algorithm, and the positive difference.*

## Three small programs

Each one reads a value and makes one decision. Predict the output first.

**Eligible to vote** (18 or older).

```python
age = int(input("Age: "))
if age >= 18:
    print("You can vote")
else:
    print("You can vote in", 18 - age, "years")
```

*Output (typed: 15):*

```text
Age: 15
You can vote in 3 years
```

*Other inputs:* 18 → `You can vote`; 40 → `You can vote`.

**A driving licence** (a car needs age 18 and a learner's licence held for at least 30 days). Two conditions joined by `and`, so one `if`–`else`:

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

*Other inputs:* 19, n → `Not yet`; 17, y → `Not yet`.

**Attendance for the exam** (75% or more). The percentage is a `float`, so it may print many digits (Chapter 12 shows how to round it for printing):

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

*Other inputs:* 120, 160 → `May sit the exam: 75.0 %`; 100, 160 → `Short of attendance: 62.5 %`.

## The larger of two numbers, with its flowchart and algorithm

*Problem:* read two numbers and print the larger one; if they are equal, say so. This is asked in school papers as "write the algorithm, draw the flowchart and write the program". There are three answers, so the program needs `if`–`elif`–`else`; with only `if`–`else` two equal numbers would be reported as "b is larger".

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

## The positive difference

*Problem:* read two numbers and print their difference, always as a positive number: the larger minus the smaller. An `if`–`else` decides which subtraction to do; the print comes once, after the decision (habit 4 of the book's five habits).

![The positive difference.](../../assets/images/ch09/c09-web-m-diff-path.png){ width="420" }

*The positive difference. The orange path is the input 3, 10; boxes are numbered as in the book.*

```python
a = float(input("a: "))
b = float(input("b: "))
if a > b:
    diff = a - b
else:
    diff = b - a
print("Difference:", diff)
```

*Output (typed: 3, 10):*

```text
a: 3
b: 10
Difference: 7.0
```

*Other inputs:* 10, 3 → `Difference: 7.0`; 5, 5 → `Difference: 0.0`.

The same answer comes from the built-in function `abs()`: `print("Difference:", abs(a - b))`. In the exam, write the `if`–`else` when the question asks for a decision.

## Why not two `if`s instead of `if`–`else`?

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

Both print `not positive` for 0. Change line 2 of the left program to `if n >= 0:` and it prints **both** lines for 0 (run here: `positive` then `not positive`). An `else` can never do that.

Try both in [Which branch runs?](see-it-which-branch-runs.md) (**Two separate ifs** and **One chain**).

---

*Every output on this page was made by running Python 3.12.7.*
