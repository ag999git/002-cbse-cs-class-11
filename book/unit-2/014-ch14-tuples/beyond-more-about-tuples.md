# More about tuples: further study

*Chapter 14 · sections 14.4, 14.6, 14.8 and 14.10. Not in the syllabus: `*rest` and `_`, a puzzle with `+=`, tuples from `enumerate()` and `zip()`, a tuple as a dictionary key, `rpartition()`, the truth value of a tuple, `any()` and `reversed()`, whether a slice is a new tuple, and a function that gives back a tuple.*

## `*rest`: the rest of the items

One name on the left may have a star: it takes **all the items left over**, as a **list** (even when the right side is a tuple). The other names take one item each.

| Line | `first` after it | `rest` after it | `front` after it | `last` after it | `mid` after it |
|---|---|---|---|---|---|
| `first, *rest = (12, 7, 15, 9)` | `12` | `[7, 15, 9]` | – | – | – |
| `*front, last = (12, 7, 15, 9)` | `12` | `[7, 15, 9]` | `[12, 7, 15]` | `9` | – |
| `a, *mid, z = "Cap"` | `12` | `[7, 15, 9]` | `[12, 7, 15]` | `9` | `['a']` |

## `_`: a name for "not needed"

When unpacking gives a value the program does not need, programmers name it `_` (an underscore, a valid name). It may appear more than once; it keeps the last value it was given.

| Line | `size` after it | `q` after it | `_` after it |
|---|---|---|---|
| `_, size, _ = ("T-shirt", "M", 499)` | `'M'` | – | `499` |
| `q, _ = divmod(29, 6)` | `'M'` | `4` | `5` |

## A puzzle: an error, and yet the list changed

Item 1 of `t` is a list. What does `t[1] += [4]` do? (The program uses `try` and `except` to go on after the error; they are explained on the Chapter 11 pages.)

```text
 1  t = (1, [2, 3])
 2  try:
 3      t[1] += [4]
 4  except TypeError as e:
 5      print("Error:", e)
 6  print(t)
```

*The screen:*

```text
Error: 'tuple' object does not support item assignment
(1, [2, 3, 4])
```

`t[1] += [4]` does two things, in order. First the list `t[1]` adds 4 **to itself** (for a list, `+=` changes the same list). Then Python puts the result back at position 1 of the tuple, `t[1] = …`, and the tuple refuses. The error comes after the list has changed. `t[1].append(4)` or `t[1].extend([4])` does the same without the error.

## Tuples everywhere: `enumerate()`, `zip()` and `items()`

Some functions give their answers as tuples, which a `for` loop unpacks. `enumerate()` gives (position, item) pairs; `zip()` joins two sequences into pairs; a dictionary's `items()` gives (key, value) pairs (Chapter 15).

```text
 1  for i, size in enumerate(("S", "M", "L")):
 2      print(i, size)
 3  for name, mark in zip(("Aman", "Geet"), (85, 90)):
 4      print(name, mark)
 5  print(tuple(zip(("Aman", "Geet"), (85, 90))))
 6  print(tuple({"S": 499, "M": 549}.items()))
```

*The screen:*

```text
0 S
1 M
2 L
Aman 85
Geet 90
(('Aman', 85), ('Geet', 90))
(('S', 499), ('M', 549))
```

## A tuple as a dictionary key

A dictionary (Chapter 15) finds a value by its key, and a key must never change. So a tuple can be a key, for instance an item with its size; a list cannot.

```text
 1  price = {("T-shirt", "M"): 499, ("T-shirt", "L"): 549}
 2  print(price[("T-shirt", "L")])
 3  bad = {["T-shirt", "M"]: 499}
```

*The screen:*

```text
549
TypeError: unhashable type: 'list'
```

## `rpartition()`: cut at the last separator

`rpartition()` works like `partition()` from the right: it cuts at the **last** separator. When the separator is missing, the whole string is the **third** part. It finds the type of a file from its name, after the last dot.

| Expression | Python gives |
|---|---|
| `"TSH-BLU-M".rpartition("-")` | `('TSH-BLU', '-', 'M')` |
| `"Cap".rpartition("-")` | `('', '', 'Cap')` |
| `"report.final.pdf".rpartition(".")[2]` | `'pdf'` |
| `"report.final.pdf".partition(".")[2]` | `'final.pdf'` |

## The truth value of a tuple; `any()`, `all()` and `reversed()`

The empty tuple counts as `False` in a condition, and every other tuple as `True`, even `(0,)`: it has an item. `any()` asks "is any item true?", `all()` "is every item true?" (`all(())` is `True`: no item is false). `reversed()` goes through the items from the end; `tuple()` collects them.

| Expression | Python gives |
|---|---|
| `bool(())` | `False` |
| `bool((0,))` | `True` |
| `bool(((),))` | `True` |
| `bool((None,))` | `True` |
| `any((0, 0, 3))` | `True` |
| `any(())` | `False` |
| `all((1, 2, 0))` | `False` |
| `all(())` | `True` |
| `tuple(reversed((1, 2, 3)))` | `(3, 2, 1)` |

## Does a slice always make a new tuple?

No. A slice of the **whole** tuple, and `tuple()` of a tuple, give back the **same** tuple: a copy of something that cannot change would only waste memory. A slice of a list is always a new list, because the two may later change apart (section 13.4).

| Expression | Python gives |
|---|---|
| `a[:] is a` | `True` |
| `a[0:3] is a` | `True` |
| `tuple(a) is a` | `True` |
| `a[1:] is a` | `False` |
| `b[:] is b` | `False` |
| `a[:] == a` | `True` |

## A function giving back a tuple

User-defined functions, written with `def`, are in the Class XII syllabus; this is NCERT's example, rewritten. `return area, circumference` **packs** the two values into one tuple; the caller **unpacks** it into two names.

```text
 1  def circle(r):
 2      area = 3.14 * r * r
 3      circumference = 2 * 3.14 * r
 4      return area, circumference
 5  
 6  a, c = circle(5)
 7  print("Area:", a)
 8  print("Circumference:", c)
 9  print(circle(5))
```

*The screen:*

```text
Area: 78.5
Circumference: 31.400000000000002
(78.5, 31.400000000000002)
```

`31.400000000000002`: 3.14 cannot be kept exactly in binary, so the product is a little off (Chapter 7); `round(c, 2)` prints 31.4.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
