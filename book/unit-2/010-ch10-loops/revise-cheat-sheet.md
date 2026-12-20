# Revise: Chapter 10 cheat sheet

*Chapter 10 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch10-cheat-sheet.pdf){ .md-button .md-button--primary }

## Why loops (10.1)

| | |
|---|---|
| `while` | **conditional** loop: as long as a condition is true |
| `for` | **counting** loop: the values of a range, string, list |

One run of the body = one **iteration**.

## while (10.2)

```python
n = 1
while n <= 3:
    print(n * n)
    n = n + 1
```

*Output:*

```text
1
4
9
```

Four parts: **initialise, test, body, update**. The test comes first (**entry-controlled**): it may run **0 times**.

## Counting and adding up (10.3)

| | |
|---|---|
| Counter | `c = 0` … `c = c + 1` |
| Sum | starts at **0** |
| Product | starts at **1**; factorial: test `n < 0` first, 0! = 1 |
| Largest so far | starts at the **first** value |

**Infinite loop**: the update is missing or wrong; Ctrl+C stops it. Never test a float with `!=`: use `<`.

## range() (10.4)

| | |
|---|---|
| `range(5)` | 0, 1, 2, 3, 4 |
| `range(2, 9, 3)` | 2, 5, 8 |
| `range(10, 0, -4)` | 10, 6, 2 |
| `range(-1, -7, -2)` | -1, -3, -5 |
| `range(5, 1)` | (empty) |

`range(start, stop, step)`: start 0, step 1 if not given; the **stop is left out**. For 1 to n: `range(1, n + 1)`. Negative step: start above stop. Whole numbers only; step 0 is a ValueError.

## for (10.5)

```python
for ch in "SALE":
    print(ch)
for i in range(3):
    pass
print(i)
```

*Output:*

```text
S
A
L
E
2
```

**Iterable**: range, string, list. The loop variable keeps its **last value**; changing it in the body does not change the next one.

## for or while? (10.6)

`for i in range(a, b, c)` = `i = a`; `while i < b:` … `i = i + c`. Unknown number of iterations (until 0 is typed): `while`. After the loops, `for` leaves 4, `while i < 5` leaves 5.

## break, continue (10.7)

```python
for i in range(8):
    if i == 3:
        continue
    if i == 6:
        break
    print(i)
```

*Output:*

```text
0
1
2
4
5
```

`break`: leave the loop. `continue`: next iteration. No do…while: `while True:` … `if test: break`. Test before the body: **pre-test**; in the middle: **middle-test**; at the end: **post-test** (runs at least once).

## Nested loops, sep, end (10.8)

```python
for r in range(2):
    for c in "ab":
        print(r, c)
```

*Output:*

```text
0 a
0 b
1 a
1 b
```

```python
print(4, 5, sep="")
print("a", end="")
print("b")
```

*Output:*

```text
45
ab
```

The inner loop runs fully for **every** outer iteration. `break` leaves only its own loop.

## Programs (10.9)

| | |
|---|---|
| Digits | `d = n % 10`; `n = n // 10` while `n > 0` |
| Reverse | `rev = rev * 10 + d` |
| Prime | try d while `d * d <= n`; break at a divisor |
| Fibonacci | `a, b = b, a + b` |
| Test with | 0, 1 and a normal value |

