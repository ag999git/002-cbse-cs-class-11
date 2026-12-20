# Online for 14.3: positions, slices and operations

*Chapter 14 · section 14.3. Positions both ways on more tuples, slices that run past the end, `a * 3` against `(a, a, a)`, `+`, `*`, `in` and `+=` with every kind of operand, one program on a list and a tuple, and, sometimes asked, comparing two tuples.*

## Practice: Positions both ways

`days = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')`

| Item | `'Mon'` | `'Tue'` | `'Wed'` | `'Thu'` | `'Fri'` | `'Sat'` | `'Sun'` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Backward position | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

`sales = (12, 7, 15, 9, 15, 4, 11)`

| Item | `12` | `7` | `15` | `9` | `15` | `4` | `11` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Backward position | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

## Explained: Positions that work and positions that do not

The positions of a tuple of n items are 0 to n − 1 and −1 to −n; any other whole number is an `IndexError`, and anything that is not a whole number is a `TypeError`.

| Expression | Python gives |
|---|---|
| `days[0]` | `'Mon'` |
| `days[6]` | `'Sun'` |
| `days[-1]` | `'Sun'` |
| `days[-7]` | `'Mon'` |
| `days[len(days) - 1]` | `'Sun'` |
| `days[7]` | error: `IndexError: tuple index out of range` |
| `days[-8]` | error: `IndexError: tuple index out of range` |
| `days[2.0]` | error: `TypeError: tuple indices must be integers or slices, not float` |
| `days["1"]` | error: `TypeError: tuple indices must be integers or slices, not str` |
| `()[0]` | error: `IndexError: tuple index out of range` |

## Explained: Slices that run past the end

A slice never gives an `IndexError`. A start or stop past either end is moved to that end; a slice that takes nothing is the **empty tuple** `()`. `a[1:1]` starts and stops at the same place, so it takes nothing. With a step of +1 the slice moves right, so `a[3:1]` takes nothing either; with a negative step it moves left, and the start must be to the right of the stop.

`a = (10, 20, 30, 40, 50)`

| Item | `10` | `20` | `30` | `40` | `50` |
|---|:-:|:-:|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 | 3 | 4 |
| Backward position | -5 | -4 | -3 | -2 | -1 |

| Expression | Python gives |
|---|---|
| `a[1:3]` | `(20, 30)` |
| `a[3:100]` | `(40, 50)` |
| `a[100:]` | `()` |
| `a[-100:2]` | `(10, 20)` |
| `a[1:1]` | `()` |
| `a[3:1]` | `()` |
| `a[::2]` | `(10, 30, 50)` |
| `a[4:1:-1]` | `(50, 40, 30)` |
| `a[2]` | `30` |
| `a[2:3]` | `(30,)` |
| `type(a[2:3])` | `<class 'tuple'>` |

`a[2]` is an **item**, the number 30; `a[2:3]` is a **tuple** of one item, `(30,)`.

## Explained: `a * 3`, `(a, a, a)` and `a + a + a`

They look alike and are not all the same. `a * 3` repeats the **items** of `a`: one tuple of 9 numbers; `a + a + a` joins three copies of the items, which is the same tuple. `(a, a, a)` is a tuple of 3 items, each the **whole** tuple `a`: a nested tuple (section 14.7).

| Expression | Python gives |
|---|---|
| `a * 3` | `(1, 2, 3, 1, 2, 3, 1, 2, 3)` |
| `len(a * 3)` | `9` |
| `(a, a, a)` | `((1, 2, 3), (1, 2, 3), (1, 2, 3))` |
| `len((a, a, a))` | `3` |
| `a + a + a` | `(1, 2, 3, 1, 2, 3, 1, 2, 3)` |
| `a * 3 == a + a + a` | `True` |
| `(a, a, a)[1]` | `(1, 2, 3)` |
| `(a * 3)[1]` | `2` |
| `(a,) * 3 == (a, a, a)` | `True` |

`(a, a, a)[1]` is the whole tuple `(1, 2, 3)`; `(a * 3)[1]` is the number 2. To repeat `a` as one item, repeat a one-item tuple that holds it: `(a,) * 3`.

## Practice: `+`, `*` and `in` with every kind of operand

`+` joins a tuple only to another tuple: `sizes + ()` is the same items, and `sizes + (("L",),)` adds **one** item, the tuple `("L",)`. `*` takes a whole number on either side; 0 or a negative number gives `()`. `in` compares the value with each **item** with `==`: `"s"` is not `"S"`, and in `(("S", "M"),)` the only item is a tuple, so `"S"` is not an item of it.

| Expression | Python gives |
|---|---|
| `sizes + ("L",)` | `('S', 'M', 'L')` |
| `sizes + ("L", "XL")` | `('S', 'M', 'L', 'XL')` |
| `sizes + ()` | `('S', 'M')` |
| `sizes + (("L",),)` | `('S', 'M', ('L',))` |
| `sizes + "L"` | error: `TypeError: can only concatenate tuple (not "str") to tuple` |
| `sizes * 0` | `()` |
| `sizes * -1` | `()` |
| `2 * sizes` | `('S', 'M', 'S', 'M')` |
| `sizes * 1.5` | error: `TypeError: can't multiply sequence by non-int of type 'float'` |
| `"S" in sizes` | `True` |
| `"s" in sizes` | `False` |
| `("S",) in sizes` | `False` |
| `"S" in (("S", "M"),)` | `False` |

## Explained: `+=` on a tuple, line by line

For a tuple, `t += x` is `t = t + x`: a new tuple, and the name moves to it, so `old` keeps the first tuple. `x` must be a tuple (line 4 makes one with a comma). For a **list**, `+=` accepts any sequence and adds to the same list (section 13.5): here the two differ.

| Line | `sizes` after it | `old` after it |
|---|---|---|
| `sizes = ("S", "M")` | `('S', 'M')` | – |
| `old = sizes` | `('S', 'M')` | `('S', 'M')` |
| `sizes += ("L",)` | `('S', 'M', 'L')` | `('S', 'M')` |
| `sizes += "XL",` | `('S', 'M', 'L', 'XL')` | `('S', 'M')` |
| `sizes += ["XXL"]` | stops: `TypeError: can only concatenate tuple (not "list") to tuple` | |

## Explained: One program, a list and a tuple

The same steps on a list `c` and a tuple `t` with the same prices. Reading works the same on both, and each answer comes back in the brackets of its own type. The program stops at line 9, the first change to the tuple; line 7 changed the list without complaint.

```text
 1  c = [499, 1299, 299]
 2  t = (499, 1299, 299)
 3  print(c[0], t[0])
 4  print(c[1:], t[1:])
 5  print(len(c), len(t))
 6  print(299 in c, 299 in t)
 7  c[0] = 449
 8  print(c)
 9  t[0] = 449
10  print(t)
```

*The screen:*

```text
499 499
[1299, 299] (1299, 299)
3 3
True True
[449, 1299, 299]
TypeError: 'tuple' object does not support item assignment
```

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

## Sometimes asked: Comparing two tuples: `==`, `<`, `>`

Two tuples are **equal** when they have the same items in the same order. For `<` and `>`, Python compares them **item by item from the start**, as it compares two strings character by character (section 12.5): the **first** pair of items that differ decides, and the rest are never looked at. If one tuple runs out first, with all its items equal so far, the shorter tuple is the smaller.

| Expression | Python gives |
|---|---|
| `(1, 2) == (1, 2)` | `True` |
| `(1, 2) == (2, 1)` | `False` |
| `(2, 3) == (2.0, 3.0)` | `True` |
| `(1, 2, 9) < (1, 3)` | `True` |
| `(1, 2) < (1, 2, 0)` | `True` |
| `() < (0,)` | `True` |
| `("Cap", 5) > ("Belt", 99)` | `True` |
| `(2,) > (1, 100, 100)` | `True` |
| `(4, 12, 2026) < (5, 1, 2026)` | `True` |
| `(1, "a") < (1, 2)` | error: `TypeError: '<' not supported between instances of 'str' and 'int'` |
| `(1, "a") == (1, 2)` | `False` |
| `("S", "M") == ["S", "M"]` | `False` |
| `("S",) < ["S"]` | error: `TypeError: '<' not supported between instances of 'tuple' and 'list'` |

`(1, 2, 9) < (1, 3)`: the first items are equal; the second, 2 and 3, differ, and 2 < 3 decides. `(2, 3) == (2.0, 3.0)` is `True`, because `2 == 2.0`. `(4, 12, 2026) < (5, 1, 2026)` compares the days first, so dates written as (day, month, year) do **not** compare in date order. `(1, "a") < (1, 2)` is a `TypeError`: the first different pair is a string and a number, which cannot be ordered; `==` between them is simply `False`. A tuple and a list are never equal, and cannot be ordered.

### Sorting a list of tuples

Because tuples compare item by item, `sorted()` of a list of tuples sorts by the **first** item, and, where two first items are equal, by the second. The two `"Cap"` records are put in the order of their prices. To sort by price, put the price first in each tuple.

```text
 1  stock = [("Jeans", 1299), ("Cap", 299), ("Belt", 499), ("Cap", 249)]
 2  print(sorted(stock))
 3  print(max(stock))
 4  byprice = [(1299, "Jeans"), (299, "Cap"), (499, "Belt"), (249, "Cap")]
 5  print(sorted(byprice))
```

*The screen:*

```text
[('Belt', 499), ('Cap', 249), ('Cap', 299), ('Jeans', 1299)]
('Jeans', 1299)
[(249, 'Cap'), (299, 'Cap'), (499, 'Belt'), (1299, 'Jeans')]
```

`max(stock)` is the record with the last name in alphabetical order, not the dearest item: it compares the names first.

</div>


---

*Every output and every error message on this page was made by running Python 3.12.0.*
