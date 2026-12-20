# Online for 10.6: for or while? Ten rewrite pairs

*Chapter 10 · section 10.6. Ten loops written both ways, each run, with the same output; then the loops that cannot be a for.*

Papers often ask to rewrite a loop (9 of the 20 recent papers). The rule of section 10.6: the **initial value** of the `while` is the start of `range()`, its **test** gives the stop, its **update** gives the step. With `<` the stop is the number in the test; with `<=` it is one more (going up) or one less (going down), because `range()` leaves the stop out.

## Practice: Ten pairs to rewrite

Each `while` loop beside its `for` loop; both are run, and the output is the same.

### Pair 1

<div class="grid" markdown>

```python
i = 1
while i <= 5:
    print(i)
    i = i + 1
```

```python
for i in range(1, 6):
    print(i)
```

</div>

Both print: 1, 2, 3, 4, 5

### Pair 2

<div class="grid" markdown>

```python
n = 10
while n > 0:
    print(n)
    n = n - 2
```

```python
for n in range(10, 0, -2):
    print(n)
```

</div>

Both print: 10, 8, 6, 4, 2

### Pair 3

<div class="grid" markdown>

```python
x = 20
while x >= 5:
    print(x)
    x = x - 5
```

```python
for x in range(20, 4, -5):
    print(x)
```

</div>

Both print: 20, 15, 10, 5

### Pair 4

<div class="grid" markdown>

```python
k = 0
while k < 12:
    print(k * k)
    k = k + 3
```

```python
for k in range(0, 12, 3):
    print(k * k)
```

</div>

Both print: 0, 9, 36, 81

### Pair 5

<div class="grid" markdown>

```python
total = 0
i = 1
while i <= 100:
    total = total + i
    i = i + 1
print(total)
```

```python
total = 0
for i in range(1, 101):
    total = total + i
print(total)
```

</div>

Both print: 5050

### Pair 6

<div class="grid" markdown>

```python
c = 65
while c <= 69:
    print(c, end=" ")
    c = c + 1
print()
```

```python
for c in range(65, 70):
    print(c, end=" ")
print()
```

</div>

Both print: 65 66 67 68 69

### Pair 7

<div class="grid" markdown>

```python
i = 3
while i < 16:
    print(i)
    i = i + 4
```

```python
for i in range(3, 16, 4):
    print(i)
```

</div>

Both print: 3, 7, 11, 15

### Pair 8

<div class="grid" markdown>

```python
f = 1
n = 1
while n <= 6:
    f = f * n
    n = n + 1
print(f)
```

```python
f = 1
for n in range(1, 7):
    f = f * n
print(f)
```

</div>

Both print: 720

### Pair 9

<div class="grid" markdown>

```python
y = -3
while y <= 3:
    print(y, end=" ")
    y = y + 1
print()
```

```python
for y in range(-3, 4):
    print(y, end=" ")
print()
```

</div>

Both print: -3 -2 -1 0 1 2 3

### Pair 10

<div class="grid" markdown>

```python
m = 7
while m >= 1:
    print(m, "x 3 =", m * 3)
    m = m - 2
```

```python
for m in range(7, 0, -2):
    print(m, "x 3 =", m * 3)
```

</div>

Both print: 7 x 3 = 21, 5 x 3 = 15, 3 x 3 = 9, 1 x 3 = 3

## Explained: Loops that cannot be a `for` over a range

When the number of iterations is not known when the loop starts, there is no stop to give `range()`: bills typed until 0, a PIN until it is right, the digits of a number (the loop ends when the number reaches 0, however many digits it had), the hailstone sequence. These stay `while` loops. Converting a `for` into a `while` is always possible.

---

*Every output on this page was made by running Python 3.12.0.*
