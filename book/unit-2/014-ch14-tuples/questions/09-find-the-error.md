# Chapter 14: Tuples: Find the error (20)

*Chapter 14 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Each program stops with an error. Name the error, say why, and correct the program.

**Q1.** *(E · 14.3)*

```python
days = ("Mon", "Tue", "Wed")
print(days[3])
```

**Answer.** Python stops with `IndexError: tuple index out of range`. *Why:* Three items: the last position is 2 (or −1).

*Corrected:*

```python
days = ("Mon", "Tue", "Wed")
print(days[2])
```

*It prints:*

```text
Wed
```

**Q2.** *(E · 14.3)*

```python
days = ("Mon", "Tue", "Wed")
print(days[1.0])
```

**Answer.** Python stops with `TypeError: tuple indices must be integers or slices, not float`. *Why:* A position must be a whole number.

*Corrected:*

```python
days = ("Mon", "Tue", "Wed")
print(days[1])
```

*It prints:*

```text
Tue
```

**Q3.** *(M · 14.3)*

```python
days = ("Mon", "Tue", "Wed")
i = input("Position: ")
print(days[i])
```

**Answer.** Python stops with `TypeError: tuple indices must be integers or slices, not str` (typed: `1`). *Why:* `input()` gives a string.

*Corrected:*

```python
days = ("Mon", "Tue", "Wed")
i = int(input("Position: "))
print(days[i])
```

*It prints:*

```text
Position: 1
Tue
```

**Q4.** *(E · 14.4)*

```python
t = (1, 2, 3)
t[0] = 10
print(t)
```

**Answer.** Python stops with `TypeError: 'tuple' object does not support item assignment`. *Why:* A tuple cannot change: make a new one.

*Corrected:*

```python
t = (1, 2, 3)
t = (10,) + t[1:]
print(t)
```

*It prints:*

```text
(10, 2, 3)
```

**Q5.** *(E · 14.4)*

```python
t = (1, 2, 3)
t.append(4)
print(t)
```

**Answer.** Python stops with `AttributeError: 'tuple' object has no attribute 'append'`. *Why:* A tuple has no `append()`.

*Corrected:*

```python
t = (1, 2, 3)
t = t + (4,)
print(t)
```

*It prints:*

```text
(1, 2, 3, 4)
```

**Q6.** *(M · 14.4)*

```python
t = (1, 2, 3)
del t[1]
print(t)
```

**Answer.** Python stops with `TypeError: 'tuple' object doesn't support item deletion`. *Why:* Items of a tuple cannot be deleted.

*Corrected:*

```python
t = (1, 2, 3)
t = t[:1] + t[2:]
print(t)
```

*It prints:*

```text
(1, 3)
```

**Q7.** *(M · 14.5)*

```python
t = (3, 1, 2)
t.sort()
print(t)
```

**Answer.** Python stops with `AttributeError: 'tuple' object has no attribute 'sort'`. *Why:* A tuple has no `sort()`.

*Corrected:*

```python
t = (3, 1, 2)
t = tuple(sorted(t))
print(t)
```

*It prints:*

```text
(1, 2, 3)
```

**Q8.** *(E · 14.3)*

```python
t = (1, 2)
t = t + 3
print(t)
```

**Answer.** Python stops with `TypeError: can only concatenate tuple (not "int") to tuple`. *Why:* A tuple joins only a tuple.

*Corrected:*

```python
t = (1, 2)
t = t + (3,)
print(t)
```

*It prints:*

```text
(1, 2, 3)
```

**Q9.** *(M · 14.2)*

```python
t = (1, 2)
t = t + (3)
print(t)
```

**Answer.** Python stops with `TypeError: can only concatenate tuple (not "int") to tuple`. *Why:* `(3)` is the number 3: the comma is missing.

*Corrected:*

```python
t = (1, 2)
t = t + (3,)
print(t)
```

*It prints:*

```text
(1, 2, 3)
```

**Q10.** *(E · 14.3)*

```python
t = (1, 2)
print(t * (2,))
```

**Answer.** Python stops with `TypeError: can't multiply sequence by non-int of type 'tuple'`. *Why:* `*` repeats a tuple a whole number of times.

*Corrected:*

```python
t = (1, 2)
print(t * 2)
```

*It prints:*

```text
(1, 2, 1, 2)
```

**Q11.** *(E · 14.2)*

```python
t = (7)
t = t + (8,)
print(t)
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'int' and 'tuple'`. *Why:* Without the comma, `t` is the int 7, which cannot be joined to a tuple.

*Corrected:*

```python
t = (7,)
t = t + (8,)
print(t)
```

*It prints:*

```text
(7, 8)
```

**Q12.** *(M · 14.2)*

```python
t = tuple(5)
print(t)
```

**Answer.** Python stops with `TypeError: 'int' object is not iterable`. *Why:* `tuple()` needs something it can go through.

*Corrected:*

```python
t = (5,)
print(t)
```

*It prints:*

```text
(5,)
```

**Q13.** *(M · 14.5)*

```python
t = (5, 8)
print(t.index(3))
```

**Answer.** Python stops with `ValueError: tuple.index(x): x not in tuple`. *Why:* `index()` of a value that is not there is a `ValueError`.

*Corrected:*

```python
t = (5, 8)
if 3 in t:
    print(t.index(3))
else:
    print("Not found")
```

*It prints:*

```text
Not found
```

**Q14.** *(E · 14.5)*

```python
print(max(()))
```

**Answer.** Python stops with `ValueError: max() iterable argument is empty`. *Why:* An empty tuple has no largest item.

*Corrected:*

```python
print(max((0,)))
```

*It prints:*

```text
0
```

**Q15.** *(E · 14.5)*

```python
print(sum(("4", "5")))
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. *Why:* `sum()` adds numbers only.

*Corrected:*

```python
print(sum((4, 5)))
```

*It prints:*

```text
9
```

**Q16.** *(M · 14.6)*

```python
a, b = (1, 2, 3)
print(a, b)
```

**Answer.** Python stops with `ValueError: too many values to unpack (expected 2)`. *Why:* Three items need three names.

*Corrected:*

```python
a, b, c = (1, 2, 3)
print(a, b)
```

*It prints:*

```text
1 2
```

**Q17.** *(H · 14.6)*

```python
q, r = divmod((29, 4))
print(q, r)
```

**Answer.** Python stops with `TypeError: divmod expected 2 arguments, got 1`. *Why:* `divmod()` needs two numbers, not one tuple.

*Corrected:*

```python
q, r = divmod(29, 4)
print(q, r)
```

*It prints:*

```text
7 1
```

**Q18.** *(E · 14.7)*

```python
T = ((1, 2), (3, 4))
print(T[2][0])
```

**Answer.** Python stops with `IndexError: tuple index out of range`. *Why:* Two rows: positions 0 and 1.

*Corrected:*

```python
T = ((1, 2), (3, 4))
print(T[1][0])
```

*It prints:*

```text
3
```

**Q19.** *(H · 14.7)*

```python
T = ((1, 2), (3, 4, 5))
for a, b in T:
    print(a + b)
```

**Answer.** Python stops with `ValueError: too many values to unpack (expected 2)`. *Why:* Row 1 has three items for two names.

*Corrected:*

```python
T = ((1, 2), (3, 4, 5))
for row in T:
    print(sum(row))
```

*It prints:*

```text
3
12
```

**Q20.** *(H · 14.8)*

```python
user, domain = "riya.mail.in".split("@")
print(user)
```

**Answer.** Python stops with `ValueError: not enough values to unpack (expected 2, got 1)`. *Why:* No `@`: `split()` gives one piece; `partition()` always gives three.

*Corrected:*

```python
user, at, domain = "riya.mail.in".partition("@")
print(user)
```

*It prints:*

```text
riya.mail.in
```

