# Chapter 9: Conditional Statements: Predict the output (54)

*Chapter 9 · Questions (online). One or two marks each. Write the output, then check. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

## One decision

**Q1.** *(E · 9.3)*

```python
x = 7
if x > 7:
    print("above")
print("end")
```

**Answer.** `end` *Why:* `7 > 7` is False, so line 3 is skipped; line 4 is not in the block.

**Q2.** *(E · 9.3)*

```python
x = 12
if x > 10:
    print("above")
print("end")
```

**Answer.** `above` / `end` *Why:* `12 > 10` is True, so line 3 runs.

**Q3.** *(E · 9.3)*

```python
x = -3
if x > 0:
    print("above")
print("end")
```

**Answer.** `end` *Why:* `-3 > 0` is False, so line 3 is skipped; line 4 is not in the block.

**Q4.** *(E · 9.3)*

```python
x = 0
if x > 0:
    print("above")
print("end")
```

**Answer.** `end` *Why:* `0 > 0` is False, so line 3 is skipped; line 4 is not in the block.

**Q5.** *(E · 9.3)*

```python
x = 5
if x > 6:
    print("above")
print("end")
```

**Answer.** `end` *Why:* `5 > 6` is False, so line 3 is skipped; line 4 is not in the block.

**Q6.** *(E · 9.3)*

```python
x = 10
if x > 10:
    print("above")
print("end")
```

**Answer.** `end` *Why:* `10 > 10` is False, so line 3 is skipped; line 4 is not in the block.

**Q7.** *(E · 9.4)*

```python
x = 8
if x % 4 == 0:
    print(x, "fits")
else:
    print(x, "does not fit")
```

**Answer.** `8 fits` *Why:* `8 % 4` is 0.

**Q8.** *(E · 9.4)*

```python
x = 15
if x % 4 == 0:
    print(x, "fits")
else:
    print(x, "does not fit")
```

**Answer.** `15 does not fit` *Why:* `15 % 4` is 3.

**Q9.** *(E · 9.4)*

```python
x = -4
if x % 4 == 0:
    print(x, "fits")
else:
    print(x, "does not fit")
```

**Answer.** `-4 fits` *Why:* `-4 % 4` is 0.

**Q10.** *(E · 9.4)*

```python
x = 0
if x % 4 == 0:
    print(x, "fits")
else:
    print(x, "does not fit")
```

**Answer.** `0 fits` *Why:* `0 % 4` is 0.

## Chains

**Q11.** *(E · 9.5)*

```python
v = 32
if v >= 70:
    print("high")
elif v >= 45:
    print("middle")
elif v >= 40:
    print("low")
else:
    print("none")
```

**Answer.** `none` *Why:* All three conditions are false, so `else` runs.

**Q12.** *(E · 9.5)*

```python
v = -18
if v >= 75:
    print("high")
elif v >= 70:
    print("middle")
elif v >= 55:
    print("low")
else:
    print("none")
```

**Answer.** `none` *Why:* All three conditions are false, so `else` runs.

**Q13.** *(E · 9.5)*

```python
v = 111
if v >= 85:
    print("high")
elif v >= 80:
    print("middle")
elif v >= 45:
    print("low")
else:
    print("none")
```

**Answer.** `high` *Why:* `111 >= 85` is the first true condition.

**Q14.** *(E · 9.5)*

```python
v = 88
if v >= 95:
    print("high")
elif v >= 70:
    print("middle")
elif v >= 20:
    print("low")
else:
    print("none")
```

**Answer.** `middle` *Why:* `88 >= 70` is the first true condition.

**Q15.** *(E · 9.5)*

```python
v = 39
if v >= 95:
    print("high")
elif v >= 30:
    print("middle")
elif v >= 15:
    print("low")
else:
    print("none")
```

**Answer.** `middle` *Why:* `39 >= 30` is the first true condition.

**Q16.** *(E · 9.5)*

```python
v = -3
if v >= 65:
    print("high")
elif v >= 30:
    print("middle")
elif v >= 10:
    print("low")
else:
    print("none")
```

**Answer.** `none` *Why:* All three conditions are false, so `else` runs.

**Q17.** *(E · 9.5)*

```python
v = -8
if v >= 50:
    print("high")
elif v >= 40:
    print("middle")
elif v >= 25:
    print("low")
else:
    print("none")
```

**Answer.** `none` *Why:* All three conditions are false, so `else` runs.

**Q18.** *(E · 9.5)*

```python
v = 35
if v >= 55:
    print("high")
elif v >= 30:
    print("middle")
elif v >= 15:
    print("low")
else:
    print("none")
```

**Answer.** `middle` *Why:* `35 >= 30` is the first true condition.

**Q19.** *(E · 9.5)*

```python
v = 102
if v >= 70:
    print("high")
elif v >= 50:
    print("middle")
elif v >= 10:
    print("low")
else:
    print("none")
```

**Answer.** `high` *Why:* `102 >= 70` is the first true condition.

**Q20.** *(E · 9.5)*

```python
v = 39
if v >= 90:
    print("high")
elif v >= 40:
    print("middle")
elif v >= 30:
    print("low")
else:
    print("none")
```

**Answer.** `low` *Why:* `39 >= 30` is the first true condition.

**Q21.** *(M · 9.5)*

```python
m = 95
if m > 50:
    print("pass")
if m > 90:
    print("top")
else:
    print("not top")
```

**Answer.** `pass` / `top` *Why:* Two statements: the first `if` stands alone; the `else` belongs to the second `if`.

**Q22.** *(M · 9.5)*

```python
m = 70
if m > 50:
    print("pass")
if m > 90:
    print("top")
else:
    print("not top")
```

**Answer.** `pass` / `not top` *Why:* Two statements: the first `if` stands alone; the `else` belongs to the second `if`.

**Q23.** *(M · 9.5)*

```python
m = 30
if m > 50:
    print("pass")
if m > 90:
    print("top")
else:
    print("not top")
```

**Answer.** `not top` *Why:* Two statements: the first `if` stands alone; the `else` belongs to the second `if`.

**Q24.** *(M · 9.5)*

```python
n = 0
if n > 10:
    print("A")
elif n > 3:
    print("B")
if n % 2 == 0:
    print("C")
```

**Answer.** `C` *Why:* Lines 2–5 are one chain (at most one of A, B); line 6 is a new `if`.

**Q25.** *(M · 9.5)*

```python
n = 5
if n > 10:
    print("A")
elif n > 3:
    print("B")
if n % 2 == 0:
    print("C")
```

**Answer.** `B` *Why:* Lines 2–5 are one chain (at most one of A, B); line 6 is a new `if`.

**Q26.** *(M · 9.5)*

```python
n = 12
if n > 10:
    print("A")
elif n > 3:
    print("B")
if n % 2 == 0:
    print("C")
```

**Answer.** `A` / `C` *Why:* Lines 2–5 are one chain (at most one of A, B); line 6 is a new `if`.

**Q27.** *(M · 9.5)*

```python
n = 20
if n > 10:
    print("A")
elif n > 3:
    print("B")
if n % 2 == 0:
    print("C")
```

**Answer.** `A` / `C` *Why:* Lines 2–5 are one chain (at most one of A, B); line 6 is a new `if`.

## Nested ifs

**Q28.** *(M · 9.6)*

```python
a, b = 3, 4
if a > 0:
    if b > 0:
        print("both")
    else:
        print("a only")
else:
    print("not a")
```

**Answer.** `both` *Why:* The inner `if` is asked only when `a > 0`.

**Q29.** *(M · 9.6)*

```python
a, b = 3, -4
if a > 0:
    if b > 0:
        print("both")
    else:
        print("a only")
else:
    print("not a")
```

**Answer.** `a only` *Why:* The inner `if` is asked only when `a > 0`.

**Q30.** *(M · 9.6)*

```python
a, b = -3, 4
if a > 0:
    if b > 0:
        print("both")
    else:
        print("a only")
else:
    print("not a")
```

**Answer.** `not a` *Why:* The inner `if` is asked only when `a > 0`.

**Q31.** *(M · 9.6)*

```python
a, b = -3, -4
if a > 0:
    if b > 0:
        print("both")
    else:
        print("a only")
else:
    print("not a")
```

**Answer.** `not a` *Why:* The inner `if` is asked only when `a > 0`.

**Q32.** *(H · 9.6)*

```python
a, b = 3, 4
if a > 0:
    if b > 0:
        print("both")
else:
    print("not a")
print("done")
```

**Answer.** `both` / `done` *Why:* The `else` lines up with the outer `if`; the inner `if` has no `else`.

**Q33.** *(H · 9.6)*

```python
a, b = 3, -4
if a > 0:
    if b > 0:
        print("both")
else:
    print("not a")
print("done")
```

**Answer.** `done` *Why:* The `else` lines up with the outer `if`; the inner `if` has no `else`.

**Q34.** *(H · 9.6)*

```python
a, b = -3, 4
if a > 0:
    if b > 0:
        print("both")
else:
    print("not a")
print("done")
```

**Answer.** `not a` / `done` *Why:* The `else` lines up with the outer `if`; the inner `if` has no `else`.

## Truth values and conditions

**Q35.** *(M · 9.7)*

```python
x = 0
if x:
    print("true")
else:
    print("false")
```

**Answer.** `false` *Why:* `bool(0)` is False.

**Q36.** *(M · 9.7)*

```python
x = -1
if x:
    print("true")
else:
    print("false")
```

**Answer.** `true` *Why:* `bool(-1)` is True.

**Q37.** *(M · 9.7)*

```python
x = ""
if x:
    print("true")
else:
    print("false")
```

**Answer.** `false` *Why:* `bool("")` is False.

**Q38.** *(M · 9.7)*

```python
x = " "
if x:
    print("true")
else:
    print("false")
```

**Answer.** `true` *Why:* `bool(" ")` is True.

**Q39.** *(M · 9.7)*

```python
x = None
if x:
    print("true")
else:
    print("false")
```

**Answer.** `false` *Why:* `bool(None)` is False.

**Q40.** *(M · 9.7)*

```python
x = []
if x:
    print("true")
else:
    print("false")
```

**Answer.** `false` *Why:* `bool([])` is False.

**Q41.** *(M · 9.7)*

```python
x = [0]
if x:
    print("true")
else:
    print("false")
```

**Answer.** `true` *Why:* `bool([0])` is True.

**Q42.** *(M · 9.7)*

```python
x = 0.0
if x:
    print("true")
else:
    print("false")
```

**Answer.** `false` *Why:* `bool(0.0)` is False.

**Q43.** *(H · 9.7)*

```python
x = 1
if x == 1 or 2:
    print("one or two")
else:
    print("other")
```

**Answer.** `one or two` *Why:* `x == 1 or 2` is true for every x: `2` counts as true.

**Q44.** *(H · 9.7)*

```python
x = 2
if x == 1 or 2:
    print("one or two")
else:
    print("other")
```

**Answer.** `one or two` *Why:* `x == 1 or 2` is true for every x: `2` counts as true.

**Q45.** *(H · 9.7)*

```python
x = 5
if x == 1 or 2:
    print("one or two")
else:
    print("other")
```

**Answer.** `one or two` *Why:* `x == 1 or 2` is true for every x: `2` counts as true.

**Q46.** *(M · 9.7)*

```python
x = 7
if 5 < x < 10:
    print("inside")
elif x < 5 and x > 15:
    print("never")
else:
    print("outside")
```

**Answer.** `inside` *Why:* Line 4 can never be true: no number is below 5 and above 15.

**Q47.** *(M · 9.7)*

```python
x = 3
if 5 < x < 10:
    print("inside")
elif x < 5 and x > 15:
    print("never")
else:
    print("outside")
```

**Answer.** `outside` *Why:* Line 4 can never be true: no number is below 5 and above 15.

**Q48.** *(M · 9.7)*

```python
x = 20
if 5 < x < 10:
    print("inside")
elif x < 5 and x > 15:
    print("never")
else:
    print("outside")
```

**Answer.** `outside` *Why:* Line 4 can never be true: no number is below 5 and above 15.

**Q49.** *(M · 9.7)*

```python
age, card = 19, True
can_vote = age >= 18 and card
if not can_vote:
    print("cannot vote")
else:
    print("can vote")
```

**Answer.** `can vote` *Why:* `can_vote` is a bool; `not` turns it round.

**Q50.** *(M · 9.7)*

```python
age, card = 19, False
can_vote = age >= 18 and card
if not can_vote:
    print("cannot vote")
else:
    print("can vote")
```

**Answer.** `cannot vote` *Why:* `can_vote` is a bool; `not` turns it round.

**Q51.** *(M · 9.7)*

```python
age, card = 15, True
can_vote = age >= 18 and card
if not can_vote:
    print("cannot vote")
else:
    print("can vote")
```

**Answer.** `cannot vote` *Why:* `can_vote` is a bool; `not` turns it round.

**Q52.** *(H · 9.7)*

```python
s = "apple"
if s < "b":
    print("before b")
else:
    print("b or after")
```

**Answer.** `before b` *Why:* Strings compare by character codes: capitals and digits come before small letters.

**Q53.** *(H · 9.7)*

```python
s = "Apple"
if s < "b":
    print("before b")
else:
    print("b or after")
```

**Answer.** `before b` *Why:* Strings compare by character codes: capitals and digits come before small letters.

**Q54.** *(H · 9.7)*

```python
s = "5"
if s < "b":
    print("before b")
else:
    print("b or after")
```

**Answer.** `before b` *Why:* Strings compare by character codes: capitals and digits come before small letters.

