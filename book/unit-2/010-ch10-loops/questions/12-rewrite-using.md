# Chapter 10: Loops: Rewrite using for / while (12)

*Chapter 10 · Questions (online). Two marks each. Every pair was run: both print the same. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** Rewrite using a `while` loop. *(M · 10.6)*

```python
for i in range(4, 20, 4):
    print(i)
```

**Answer.**

```python
i = 4
while i < 20:
    print(i)
    i = i + 4
```

Both print: 4, 8, 12, 16.

**Q2.** Rewrite using a `while` loop. *(M · 10.6)*

```python
for k in range(9, 0, -3):
    print(k)
```

**Answer.**

```python
k = 9
while k > 0:
    print(k)
    k = k - 3
```

Both print: 9, 6, 3.

**Q3.** Rewrite using a `while` loop. *(M · 10.6)*

```python
for c in range(10):
    print(c * c)
```

**Answer.**

```python
c = 0
while c < 10:
    print(c * c)
    c = c + 1
```

Both print: 0, 1, 4, 9, 16, 25, 36, 49, 64, 81.

**Q4.** Rewrite using a `while` loop. *(M · 10.6)*

```python
for n in range(-5, 6, 5):
    print(n)
```

**Answer.**

```python
n = -5
while n < 6:
    print(n)
    n = n + 5
```

Both print: -5, 0, 5.

**Q5.** Rewrite using a `while` loop. *(M · 10.6)*

```python
t = 0
for i in range(1, 11):
    t = t + i
print(t)
```

**Answer.**

```python
t = 0
i = 1
while i < 11:
    t = t + i
    i = i + 1
print(t)
```

Both print: 55.

**Q6.** Rewrite using a `for` loop. *(M · 10.6)*

```python
x = 1
while x <= 9:
    print(x)
    x = x + 2
```

**Answer.**

```python
for x in range(1, 10, 2):
    print(x)
```

Both print: 1, 3, 5, 7, 9.

**Q7.** Rewrite using a `for` loop. *(M · 10.6)*

```python
y = 30
while y > 0:
    print(y)
    y = y - 10
```

**Answer.**

```python
for y in range(30, 0, -10):
    print(y)
```

Both print: 30, 20, 10.

**Q8.** Rewrite using a `for` loop. *(M · 10.6)*

```python
a = 0
while a < 5:
    print("Hi", a)
    a = a + 1
```

**Answer.**

```python
for a in range(5):
    print("Hi", a)
```

Both print: Hi 0, Hi 1, Hi 2, Hi 3, Hi 4.

**Q9.** Rewrite using a `for` loop. *(M · 10.6)*

```python
m = 2
while m <= 64:
    print(m)
    m = m * 2
```

**Answer.**

A `for` over a range cannot do it: `m` is **multiplied** by 2, so the values 2, 4, 8, … are not an equal step apart. Keep the `while`, or use `for e in range(1, 7): print(2 ** e)`.

**Q10.** Rewrite using a `for` loop. *(M · 10.6)*

```python
n = 100
while n >= 10:
    print(n)
    n = n - 15
```

**Answer.**

```python
for n in range(100, 9, -15):
    print(n)
```

Both print: 100, 85, 70, 55, 40, 25, 10.

**Q11.** Rewrite using a `for` loop. *(M · 10.6)*

```python
s = 0
j = 3
while j <= 15:
    s = s + j
    j = j + 3
print(s)
```

**Answer.**

```python
s = 0
for j in range(3, 16, 3):
    s = s + j
print(s)
```

Both print: 45.

**Q12.** Rewrite using a `while` loop. *(M · 10.6)*

```python
for i in range(5, 0, -1):
    print("*" * i)
```

**Answer.**

```python
i = 5
while i > 0:
    print("*" * i)
    i = i - 1
```

Both print: *****, ****, ***, **, *.

