# Online for 14.6: tuple assignment

*Chapter 14 · section 14.6. Packing and unpacking on more records, why the right side is worked out first, the swap traced line by line, unpacking other sequences, and `divmod()` on more numbers.*

**Try it:** the interactive page [Pack and unpack](see-it-pack-and-unpack.md) lets you choose a left side and a right side and shows what each name gets, or Python's error.

## Packing and unpacking on more records

Line 1 **packs** three values into one tuple; lines 2 to 4 **unpack** a tuple into as many names. The table shows six of the names after each line.

| Line | `student` after it | `name` after it | `roll` after it | `subject` after it | `day` after it | `w` after it |
|---|---|---|---|---|---|---|
| `student = "Meera", 41, "CS"` | `('Meera', 41, 'CS')` | – | – | – | – | – |
| `name, roll, subject = student` | `('Meera', 41, 'CS')` | `'Meera'` | `41` | `'CS'` | – | – |
| `day, month, year = (4, 12, 2026)` | `('Meera', 41, 'CS')` | `'Meera'` | `41` | `'CS'` | `4` | – |
| `w, h = (1080, 2400)` | `('Meera', 41, 'CS')` | `'Meera'` | `41` | `'CS'` | `4` | `1080` |

## The right side is worked out first

Python first works out **every** expression on the right of `=` and packs the results into a tuple; only then does it give the items to the names. NCERT's example:

| Line | `num3` after it | `num4` after it |
|---|---|---|
| `num3, num4 = 10 + 5, 20 + 5` | `15` | `25` |

This decides the answer when a name appears on both sides. In one line, `x + 20` uses the **old** `x`, 1:

| Line | `x` after it | `y` after it |
|---|---|---|
| `x = 1` | `1` | – |
| `x, y = x + 10, x + 20` | `11` | `21` |

In two lines, the second line already sees the new `x`, 11:

| Line | `x` after it | `y` after it |
|---|---|---|
| `x = 1` | `1` | – |
| `x = x + 10` | `11` | – |
| `y = x + 20` | `11` | `31` |

## The swap, line by line

With a tuple assignment:

| Line | `a` after it | `b` after it |
|---|---|---|
| `a = 499` | `499` | – |
| `b = 1299` | `499` | `1299` |
| `a, b = b, a` | `1299` | `499` |

Two plain assignments **lose** a value: after `a = b`, the old 499 is gone, so `b = a` gives `b` 1299 again.

| Line | `a` after it | `b` after it |
|---|---|---|
| `a = 499` | `499` | – |
| `b = 1299` | `499` | `1299` |
| `a = b` | `1299` | `1299` |
| `b = a` | `1299` | `1299` |

Chapter 6's way keeps the old value in a third name, `temp`:

| Line | `a` after it | `b` after it | `temp` after it |
|---|---|---|---|
| `a = 499` | `499` | – | – |
| `b = 1299` | `499` | `1299` | – |
| `temp = a` | `499` | `1299` | `499` |
| `a = b` | `1299` | `1299` | `499` |
| `b = temp` | `1299` | `499` | `499` |

Three names can be moved round in one line in the same way:

| Line | `a` after it | `b` after it | `c` after it |
|---|---|---|---|
| `a, b, c = "S", "M", "L"` | `'S'` | `'M'` | `'L'` |
| `a, b, c = b, c, a` | `'M'` | `'L'` | `'S'` |

## Unpacking other sequences

The right side may be any sequence, or a `range()`. It may even hold a tuple as one of its items. A single number is not a sequence. The brackets on the left, round or square, change nothing (NCERT writes `(num1, num2) = (10, 20)`).

| Line | What the names get |
|---|---|
| `a, b = "XL"` | `a` is `'X'`, `b` is `'L'` |
| `a, b = [499, 1299]` | `a` is `499`, `b` is `1299` |
| `a, b = range(2)` | `a` is `0`, `b` is `1` |
| `a, b = (1, 2), 3` | `a` is `(1, 2)`, `b` is `3` |
| `a, b = 5` | stops: `TypeError: cannot unpack non-iterable int object` |
| `a, b = "XXL"` | stops: `ValueError: too many values to unpack (expected 2)` |
| `(a, b) = (10, 20)` | `a` is `10`, `b` is `20` |
| `[a, b] = (10, 20)` | `a` is `10`, `b` is `20` |

## `divmod()` on more numbers

`divmod(a, b)` is `(a // b, a % b)`: the whole number of times `b` goes into `a`, and what is left over. With a float it gives floats; dividing by 0 is an error, as for `//` and `%`.

| Expression | Python gives |
|---|---|
| `divmod(135, 60)` | `(2, 15)` |
| `divmod(4599, 100)` | `(45, 99)` |
| `divmod(29, 6)` | `(4, 5)` |
| `divmod(6, 29)` | `(0, 6)` |
| `divmod(30, 6)` | `(5, 0)` |
| `divmod(7.5, 2)` | `(3.0, 1.5)` |
| `divmod(5, 0)` | error: `ZeroDivisionError: integer division or modulo by zero` |

**Minutes into hours and minutes:** 135 minutes are 2 whole hours (120 minutes) and 15 minutes.

```text
 1  total = int(input("Minutes: "))
 2  h, m = divmod(total, 60)
 3  print(h, "hours", m, "minutes")
```

*The screen for '135':*

```text
Minutes: 135
2 hours 15 minutes
```

**Paise into rupees and paise:** 100 paise make a rupee.

```text
 1  paise = int(input("Paise: "))
 2  rs, p = divmod(paise, 100)
 3  print("Rs", rs, "and", p, "paise")
```

*The screen for '4599':*

```text
Paise: 4599
Rs 45 and 99 paise
```


---

*Every output and every error message on this page was made by running Python 3.12.7.*
