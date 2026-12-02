# Online for 9.6: nested if

*Chapter 9 · section 9.6. A staircase of nested ifs flattened, three numbers sorted with nested ifs, and more on which if an else belongs to.*

## A staircase flattened

Each new case added inside the `else` of the last one makes a staircase that walks off to the right. It works, but every level is four more spaces and one more place for an `else` to go wrong. The same decisions as one `elif` ladder read from top to bottom.

**The staircase (nested):**

```python
age = int(input("Age: "))
if age < 13:
    print("Child")
else:
    if age < 20:
        print("Teenager")
    else:
        if age < 60:
            print("Adult")
        else:
            print("Senior")
```

**The ladder (flat):**

```python
age = int(input("Age: "))
if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior")
```

Both give the same answer for every age (run here for 0, 12, 13, 19, 20, 59, 60 and 95): 12 → `Child`; 13 → `Teenager`; 59 → `Adult`; 60 → `Senior`.

`elif` is exactly "`else`, then `if`" written on one line: that is why the two programs are the same. Keep a nested `if` for a question that belongs to one branch only, as in nested.py of the book.

## Three numbers in order with nested `if`s

Some books sort three numbers by asking which of them is the smallest, then comparing the other two, inside each branch. That needs a nested `if` in every branch and six print lines, one for each order:

```python
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
if a <= b and a <= c:
    if b <= c:
        print(a, b, c)
    else:
        print(a, c, b)
elif b <= a and b <= c:
    if a <= c:
        print(b, a, c)
    else:
        print(b, c, a)
else:
    if a <= b:
        print(c, a, b)
    else:
        print(c, b, a)
```

*Output (typed: 9, 4, 7):*

```text
a: 9
b: 4
c: 7
4 7 9
```

It is right for every order (run here on 19 inputs, with equal numbers too). The book's sort3.py does the same with **three one-way `if`s that swap**: shorter (10 lines against 18), no nesting, and one print line. Both are correct answers in the exam; the swap method is easier to get right, because each line has one job.

## Which `if` does an `else` belong to? More practice

For each program, say what it prints before you read the answer. The only difference is the indentation of the `else`.

**1.**

```python
a, b = -2, 3
if a > 0:
    if b > 0:
        print("X")
    else:
        print("Y")
print("Z")
```

*Output:* `Z`. The `else` lines up with the inner `if`, which is never reached (a is not positive), so only line 7 prints.

**2.**

```python
a, b = -2, 3
if a > 0:
    if b > 0:
        print("X")
else:
    print("Y")
print("Z")
```

*Output:* `Y` then `Z`. The `else` lines up with the outer `if`: "is a positive?" No, so it prints Y; then Z.

**3.**

```python
a, b = 2, -3
if a > 0:
    if b > 0:
        print("X")
else:
    print("Y")
print("Z")
```

*Output:* `Z`. a is positive, so the outer block runs; the inner `if` says No and has no `else` of its own. Only Z.

**The dangling `else` in other languages.** In C and Java, `if (a > 0) if (b > 0) x = 1; else x = 2;` gives the `else` to the nearest `if` (the inner one), however the lines are spaced; programmers add brackets `{ }` to make the other meaning. Python has no such rule to remember: the indentation decides, and what you see is what runs.

---

*Every output on this page was made by running Python 3.12.7.*
