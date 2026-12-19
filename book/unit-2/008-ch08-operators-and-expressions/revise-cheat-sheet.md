# Revise: Chapter 8 cheat sheet

*Chapter 8 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch08-cheat-sheet.pdf){ .md-button .md-button--primary }

## Operators and operands (8.1)

An **operator** tells Python what to do with its **operands**: in `price * qty`, `*` works on `price` and `qty`. **Unary**: one operand (`-5`, `not x`); **binary**: two. Six families: arithmetic, relational, logical, assignment, identity, membership. A value or a name alone is an **expression** too; an operator alone is a **SyntaxError**.

## Arithmetic (8.2)

```python
print(7 / 2, 7 // 2, 7 % 2, 7 ** 2)
```

*Output:* `3.5 3 1 49`

```python
print(-7 // 2, -7 % 2, int(-7 / 2))
```

*Output:* `-4 1 -3`

```python
print(7.0 // 2, 6 / 2, 2 ^ 3)
```

*Output:* `3.0 3.0 1`

`/` always a float. `//` (integer division) always goes **down**. `a == (a // b) * b + a % b`. `^` is XOR, not power. Division by 0: **ZeroDivisionError**.

## Relational (8.3)

```python
print("Zebra" < "apple", "10" < "9", 1 < 5 < 10)
```

*Output:* `True True True`

```python
print(0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-6)
```

*Output:* `False True`

Answer: `True` or `False`. `==` compares; `=` assigns. `>=`, not `=>`. Strings by code: capitals before small letters.

## Logical and short-circuit (8.4)

```python
print(0 or 5, 3 and 7, "" or "Guest", not 5)
```

*Output:* `5 7 Guest False`

```python
count = 0
print(count != 0 and 100 / count > 5)
```

*Output:* `False`

`and` gives the first operand that counts as false (or the last); `or` the first that counts as true (or the last); only `not` always gives a bool. The right side is worked out only if needed.

## Assignment, identity, membership (8.5, 8.6)

```python
x = 10
x += 5
x //= 4
s = "ab"
s *= 3
print(x, s)
```

*Output:* `3 ababab`

```python
a, b = 499, 999
a, b = b, a
print(a, b)
```

*Output:* `999 499`

```python
a = [1, 2]
b = a
c = [1, 2]
print(a == c, a is c, a is b, 2 in a)
```

*Output:* `True False True True`

| Program | Python says |
|---|---|
| `x = 1
x++` | `SyntaxError: invalid syntax` |

No `++`: write `x += 1`. Use `is` with `None` (`x is None`); compare values with `==`.

## Precedence (8.7)

| | |
|---|---|
| 1 | `( )` |
| 2 | `**` (from the right) |
| 3 | unary `-` `+` |
| 4 | `*  /  //  %` |
| 5 | `+  -` |
| 6 | comparisons, `is`, `in` |
| 7 | `not` |
| 8 | `and` |
| 9 | `or` |

```python
print(2 ** 3 ** 2, -2 ** 2, 10 - 4 - 3)
```

*Output:* `512 -4 3`

```python
print(3 + 2.5, True + 1, 2 + 3j + 1.5)
```

*Output:* `5.5 2 (3.5+3j)`

```python
print(int("101", 2), int("ff", 16))
```

*Output:* `5 255`

| Program | Python says |
|---|---|
| `"5" + 3` | `TypeError: can only concatenate str (not "int") to str` |

One operator per step: the highest level first; on a tie the leftmost (`**`: the rightmost). Type promotion: bool → int → float → complex; text and numbers never mix.

