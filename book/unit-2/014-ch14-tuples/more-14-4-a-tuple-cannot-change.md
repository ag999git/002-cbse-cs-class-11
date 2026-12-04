# Online for 14.4: a tuple cannot change

*Chapter 14 · section 14.4. Every change a tuple refuses, with its message; `del` of the name; a third way to "change" a tuple; NCERT's exercise 7 answered with `is`; and a list kept inside a tuple.*

**See it move:** the interactive page [Changed or new?](see-it-changed-or-new.md) steps through short programs on a tuple and on a list and draws the names and the values after every line.

## Every change refused

Each line is run on its own after `t = (10, 20, 30)`. A line that replaces or deletes an item, or a slice, is a `TypeError`; a list method that would change the tuple does not exist for a tuple, so it is an `AttributeError`. `t[-1] += 1` is refused too: it means `t[-1] = t[-1] + 1`, a new value for an item. (Python 3.12 words the two deletions a little differently, "doesn't" for an item and "does not" for a slice; the meaning is the same.)

| Line | Python's message |
|---|---|
| `t[0] = 5` | `TypeError: 'tuple' object does not support item assignment` |
| `t[-1] += 1` | `TypeError: 'tuple' object does not support item assignment` |
| `t[0:2] = (1, 2)` | `TypeError: 'tuple' object does not support item assignment` |
| `del t[0]` | `TypeError: 'tuple' object doesn't support item deletion` |
| `del t[1:]` | `TypeError: 'tuple' object does not support item deletion` |
| `t.append(40)` | `AttributeError: 'tuple' object has no attribute 'append'` |
| `t.insert(0, 5)` | `AttributeError: 'tuple' object has no attribute 'insert'` |
| `t.extend((40,))` | `AttributeError: 'tuple' object has no attribute 'extend'` |
| `t.remove(10)` | `AttributeError: 'tuple' object has no attribute 'remove'` |
| `t.pop()` | `AttributeError: 'tuple' object has no attribute 'pop'` |
| `t.sort()` | `AttributeError: 'tuple' object has no attribute 'sort'` |
| `t.reverse()` | `AttributeError: 'tuple' object has no attribute 'reverse'` |
| `t.clear()` | `AttributeError: 'tuple' object has no attribute 'clear'` |

### The eleven list methods, and the two a tuple has

| Method | A list has it | A tuple has it |
|---|:-:|:-:|
| `append()` | Yes | No |
| `extend()` | Yes | No |
| `insert()` | Yes | No |
| `remove()` | Yes | No |
| `pop()` | Yes | No |
| `clear()` | Yes | No |
| `index()` | Yes | Yes |
| `count()` | Yes | Yes |
| `sort()` | Yes | No |
| `reverse()` | Yes | No |
| `copy()` | Yes | No |

`index()` and `count()` only read; every other list method changes the list, or (`copy()`) has no use for something that cannot change.

## `del` removes a name, not the tuple

`del week` unties the name `week`. The tuple itself is not touched: the name `kept`, tied to the same tuple at line 2, still shows it at line 4. Line 5 asks for a name that no longer exists.

```text
 1  week = (12, 7, 15)
 2  kept = week
 3  del week
 4  print(kept)
 5  print(week)
```

*The screen:*

```text
(12, 7, 15)
NameError: name 'week' is not defined
```

## A third way to "change" a tuple: unpack, change, pack

The book showed two ways: through a list, and by slicing. For a record with few fields there is a third: **unpack** it into names (section 14.6), give one name a new value, and **pack** the names into a new tuple. The customer changes the quantity to 3:

```text
 1  order = ("ORD-1027", "T-shirt", "M", 2, 499)
 2  code, item, size, qty, price = order
 3  qty = 3
 4  order = code, item, size, qty, price
 5  print(order)
```

*The screen:*

```text
('ORD-1027', 'T-shirt', 'M', 3, 499)
```

Line 3 changes only the name `qty`; line 4 makes a new tuple and ties `order` to it. The three ways side by side are on the [Sometimes-asked page](sometimes-asked-more-on-tuples.md).

## NCERT's exercise 7: the name is tied to a new value

*NCERT exercise 7, in our words.* Show with an example that, for a type that cannot change, a name given a "changed" value is tied to a **new** value.

**Answer.** `is` tells whether two names are tied to the very same value (Chapter 8). Before line 4, `t` and `same` are tied to one tuple; after `t = t + (3,)`, they are not: `+` made a new tuple, and `t` was moved to it.

```text
 1  t = (1, 2)
 2  same = t
 3  print(t is same)
 4  t = t + (3,)
 5  print(t is same)
 6  print(t, same)
```

*The screen:*

```text
True
False
(1, 2, 3) (1, 2)
```

For a list, which can change, `+=` changes the same list, and both names still name it:

```text
 1  L = [1, 2]
 2  same = L
 3  print(L is same)
 4  L += [3]
 5  print(L is same)
 6  print(L, same)
```

*The screen:*

```text
True
True
[1, 2, 3] [1, 2, 3]
```

NCERT checks this with `id()`, which prints a long number that differs from computer to computer; `is` gives the same answer as a plain `True` or `False`.

## A list inside a tuple, line by line

Item 1 of `kit` is a list. The list can change in every way a list can (lines 2 to 4), and the tuple shows each change, because it still holds the **same** list. Line 5 tries to put a **different** list at position 1 of the tuple: that is a change of the tuple, and it is refused.

| Line | `kit` after it |
|---|---|
| `kit = ("Cap", ["S"], 299)` | `('Cap', ['S'], 299)` |
| `kit[1].append("M")` | `('Cap', ['S', 'M'], 299)` |
| `kit[1].extend(["L", "XL"])` | `('Cap', ['S', 'M', 'L', 'XL'], 299)` |
| `kit[1][0] = "XS"` | `('Cap', ['XS', 'M', 'L', 'XL'], 299)` |
| `kit[1] = ["M"]` | stops: `TypeError: 'tuple' object does not support item assignment` |

### `+=` on a tuple

| Line | `marks` after it | `old` after it | `same` after it |
|---|---|---|---|
| `marks = (65, 70)` | `(65, 70)` | – | – |
| `old = marks` | `(65, 70)` | `(65, 70)` | – |
| `marks += (80,)` | `(65, 70, 80)` | `(65, 70)` | – |
| `same = marks is old` | `(65, 70, 80)` | `(65, 70)` | `False` |

### `+=` on a list

| Line | `marks` after it | `old` after it | `same` after it |
|---|---|---|---|
| `marks = [65, 70]` | `[65, 70]` | – | – |
| `old = marks` | `[65, 70]` | `[65, 70]` | – |
| `marks += [80]` | `[65, 70, 80]` | `[65, 70, 80]` | – |
| `same = marks is old` | `[65, 70, 80]` | `[65, 70, 80]` | `True` |

Two tables, one difference: after `+=`, the tuple's `old` still shows `(65, 70)` and `same` is `False`; the list's `old` shows the 80 and `same` is `True`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
