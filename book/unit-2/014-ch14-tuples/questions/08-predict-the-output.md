# Chapter 14: Tuples: Predict the output or the error (46)

*Chapter 14 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Write exactly what the screen shows. If the program stops with an error, write the lines printed before it and the last line of the message.

**Q1.** *(E · 14.3)*

```python
t = (8, 3, 5, 1)
print(t[1], t[-2], len(t))
```

**Answer.**

```text
3 5 4
```


**Q2.** *(E · 14.3)*

```python
t = (8, 3, 5, 1)
print(t[1:3], t[:2], t[2:])
```

**Answer.**

```text
(3, 5) (8, 3) (5, 1)
```

*Why:* Each slice leaves out its stop.

**Q3.** *(E · 14.3)*

```python
t = (8, 3, 5, 1)
print(t[::-1])
print(t)
```

**Answer.**

```text
(1, 5, 3, 8)
(8, 3, 5, 1)
```

*Why:* A slice is a new tuple.

**Q4.** *(E · 14.3)*

```python
t = (8, 3, 5, 1)
print(t[4])
```

**Answer.**

```text
IndexError: tuple index out of range
```

*Why:* Four items: positions 0 to 3.

**Q5.** *(M · 14.3)*

```python
a = (10, 20, 30, 40)
print(a[2:100], a[1:1], a[3:1])
```

**Answer.**

```text
(30, 40) () ()
```

*Why:* Slices never give an error.

**Q6.** *(H · 14.3, 14.7)*

```python
a = (1, 2)
print(a * 3)
print((a, a, a))
print(a + a + a == a * 3)
```

**Answer.**

```text
(1, 2, 1, 2, 1, 2)
((1, 2), (1, 2), (1, 2))
True
```

*Why:* `a * 3` repeats the items; `(a, a, a)` holds the tuple three times.

**Q7.** *(H · 14.2)*

```python
print(type((5)), type((5,)), type(5,))
```

**Answer.**

```text
<class 'int'> <class 'tuple'> <class 'int'>
```

*Why:* Inside a call, the comma after 5 separates arguments.

**Q8.** *(M · 14.2)*

```python
print(("x") * 3, ("x",) * 3)
```

**Answer.**

```text
xxx ('x', 'x', 'x')
```


**Q9.** *(M · 14.2)*

```python
s = "4 5"
print(tuple(s))
```

**Answer.**

```text
('4', ' ', '5')
```

*Why:* `tuple()` of a string gives its characters, the space too.

**Q10.** *(E · 14.2)*

```python
print(tuple("xy") + tuple([1]))
```

**Answer.**

```text
('x', 'y', 1)
```


**Q11.** *(E · 14.2)*

```python
t = 1, 2, 3
print(t, type(t))
```

**Answer.**

```text
(1, 2, 3) <class 'tuple'>
```

*Why:* The commas make the tuple.

**Q12.** *(M · 14.3)*

```python
print((7, 8) + (9,), (7, 8) + ((9,),))
```

**Answer.**

```text
(7, 8, 9) (7, 8, (9,))
```

*Why:* The second joins one item, the tuple `(9,)`.

**Q13.** *(M · 14.3)*

```python
print(3 in (1, (2, 3)), (2, 3) in (1, (2, 3)))
```

**Answer.**

```text
False True
```

*Why:* `in` looks at whole items.

**Q14.** *(E · 14.3)*

```python
t = (1, 2)
print(t + [3])
```

**Answer.**

```text
TypeError: can only concatenate tuple (not "list") to tuple
```

*Why:* A tuple joins only a tuple.

**Q15.** *(E · 14.3)*

```python
for x in ("a", "b", "c"):
    print(x * 2, end=" ")
```

**Answer.**

```text
aa bb cc
```


**Q16.** *(M · 14.3)*

```python
t = (4, 7, 1)
total = 0
for i in range(len(t)):
    total = total + t[i] * i
print(total)
```

**Answer.**

```text
9
```

*Why:* 4×0 + 7×1 + 1×2.

**Q17.** *(E · 14.4)*

```python
t = (10, 20, 30)
t[1] = 25
print(t)
```

**Answer.**

```text
TypeError: 'tuple' object does not support item assignment
```


**Q18.** *(M · 14.4)*

```python
t = (10, 20, 30)
u = t
t = t + (40,)
print(t)
print(u)
```

**Answer.**

```text
(10, 20, 30, 40)
(10, 20, 30)
```

*Why:* `u` keeps the first tuple.

**Q19.** *(M · 14.4)*

```python
t = (10, 20, 30)
t = t[1:] + t[:1]
print(t)
```

**Answer.**

```text
(20, 30, 10)
```

*Why:* A new tuple: the items from position 1, then the first.

**Q20.** *(M · 14.4)*

```python
c = [10, 20]
d = c
c += [30]
print(c is d, d)
```

**Answer.**

```text
True [10, 20, 30]
```

*Why:* For a list, `+=` changes the same list.

**Q21.** *(H · 14.4)*

```python
t = ("a", [1, 2])
t[1].append(3)
print(t)
```

**Answer.**

```text
('a', [1, 2, 3])
```

*Why:* The list inside changed.

**Q22.** *(M · 14.4)*

```python
t = (5, 6, 7)
L = list(t)
L.insert(1, 9)
t = tuple(L)
print(t)
```

**Answer.**

```text
(5, 9, 6, 7)
```


**Q23.** *(M · 14.4)*

```python
t = (5, 6, 7)
t = t[:1] + (9,) + t[1:]
print(t)
```

**Answer.**

```text
(5, 9, 6, 7)
```

*Why:* The same as the last program, by slicing.

**Q24.** *(M · 14.4)*

```python
t = (1, 2)
del t
print(t)
```

**Answer.**

```text
NameError: name 't' is not defined
```

*Why:* `del t` removes the name.

**Q25.** *(E · 14.5)*

```python
t = (2, 7, 2, 9, 2)
print(t.count(2), t.index(2), t.index(9))
```

**Answer.**

```text
3 0 3
```


**Q26.** *(M · 14.5)*

```python
t = (2, 7, 2)
print(t.index(5))
```

**Answer.**

```text
ValueError: tuple.index(x): x not in tuple
```


**Q27.** *(M · 14.5)*

```python
t = (30, 5, 12)
print(sorted(t), t)
print(tuple(sorted(t, reverse=True)))
```

**Answer.**

```text
[5, 12, 30] (30, 5, 12)
(30, 12, 5)
```


**Q28.** *(M · 14.5)*

```python
t = ("pen", "Ink", "box")
print(max(t), min(t))
```

**Answer.**

```text
pen Ink
```

*Why:* Capitals come before small letters.

**Q29.** *(E · 14.5)*

```python
print(sum((1.5, 2.5)), len(()), sum(()))
```

**Answer.**

```text
4.0 0 0
```


**Q30.** *(M · 14.5)*

```python
t = (3, "3")
print(max(t))
```

**Answer.**

```text
TypeError: '>' not supported between instances of 'str' and 'int'
```


**Q31.** *(E · 14.6)*

```python
a, b, c = "xyz"
print(c, b, a)
```

**Answer.**

```text
z y x
```


**Q32.** *(H · 14.6)*

```python
a, b = 3, 4
a, b = b, a + b
print(a, b)
```

**Answer.**

```text
4 7
```

*Why:* The right side uses the old `a` and `b`: 4 and 3 + 4.

**Q33.** *(M · 14.6)*

```python
a = 3
b = 4
a = b
b = a + b
print(a, b)
```

**Answer.**

```text
4 8
```

*Why:* Line by line, `b` sees the new `a`.

**Q34.** *(E · 14.6)*

```python
x, y = divmod(47, 10)
print(x, y, divmod(47, 10))
```

**Answer.**

```text
4 7 (4, 7)
```


**Q35.** *(M · 14.6)*

```python
a, b = (1, 2, 3)
print(a)
```

**Answer.**

```text
ValueError: too many values to unpack (expected 2)
```


**Q36.** *(H · 14.6)*

```python
p = (1, 2)
q, = (5,)
print(q, p[0] + q)
```

**Answer.**

```text
5 6
```

*Why:* `q,` is a left side of one name.

**Q37.** *(E · 14.7)*

```python
T = ((1, 2), (3, 4), (5, 6))
print(T[2], T[0][1], T[-1][-1])
```

**Answer.**

```text
(5, 6) 2 6
```


**Q38.** *(E · 14.7)*

```python
T = ((1, 2), (3, 4))
for a, b in T:
    print(a * b)
```

**Answer.**

```text
2
12
```


**Q39.** *(M · 14.7)*

```python
T = ((1, 2), (3,))
print(len(T), len(T[0]), len(T[1]))
```

**Answer.**

```text
2 2 1
```


**Q40.** *(M · 14.7)*

```python
T = ((1, 2), (3,))
print(T[1][1])
```

**Answer.**

```text
IndexError: tuple index out of range
```

*Why:* Row 1 has only position 0.

**Q41.** *(M · 14.7)*

```python
print(len((1, 2, (3, 4, 5), [6, 7])))
```

**Answer.**

```text
4
```


**Q42.** *(E · 14.8)*

```python
s = "user@mail.in"
u, a, d = s.partition("@")
print(d, u)
```

**Answer.**

```text
mail.in user
```


**Q43.** *(E · 14.8)*

```python
print("a/b/c".partition("/"), "a/b/c".split("/"))
```

**Answer.**

```text
('a', '/', 'b/c') ['a', 'b', 'c']
```


**Q44.** *(M · 14.8)*

```python
print("abc".partition("c"), "abc".partition("a"))
```

**Answer.**

```text
('ab', 'c', '') ('', 'a', 'bc')
```


**Q45.** *(M · 14.1)*

```python
t = ()
if t:
    print("Has items")
else:
    print("Empty")
```

**Answer.**

```text
Empty
```

*Why:* The empty tuple counts as `False`.

**Q46.** *(M · 14.3)*

```python
print((1, 2) == (2, 1), (1, 2) < (2, 1))
```

**Answer.**

```text
False True
```

*Why:* The order matters; the first items, 1 and 2, decide `<`.

