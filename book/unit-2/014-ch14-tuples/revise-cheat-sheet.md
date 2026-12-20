# Revise: Chapter 14 cheat sheet

*Chapter 14 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch14-cheat-sheet.pdf){ .md-button .md-button--primary }

## Tuples (14.1) and making them (14.2)

A **tuple** = items in round brackets, any types, **never changed**: `("Cap", 499, True)`. The **comma** makes it: `t = 1, 2` is a tuple; `(7)` is an int.

| | |
|---|---|
| `(7,)` | `(7,)` |
| `type((7))` | `<class 'int'>` |
| `()` | `()` |
| `tuple("SML")` | `('S', 'M', 'L')` |
| `tuple([1, 2])` | `(1, 2)` |
| `tuple(range(3))` | `(0, 1, 2)` |

## Positions, slices, operations (14.3)

With `s = (12, 7, 15, 9)`:

| | |
|---|---|
| `s[0]` | `12` |
| `s[-1]` | `9` |
| `s[1:3]` | `(7, 15)` |
| `s[::-1]` | `(9, 15, 7, 12)` |
| `s[2:9]` | `(15, 9)` |
| `s + (1,)` | `(12, 7, 15, 9, 1)` |
| `s[:2] * 2` | `(12, 7, 12, 7)` |
| `15 in s` | `True` |

A slice is a **new tuple**, never an error. `s + 1`: `TypeError`; write `s + (1,)`.

## Cannot change (14.4)

After `t = (10, 20)`, `t[0] = 5` stops with `TypeError: 'tuple' object does not support item assignment`.

No `append()`, no `del t[i]`. A "change" makes a **new** tuple: `t = (5,) + t[1:]`, or `list()` → change → `tuple()`. A list **inside** a tuple can change.

## Functions and methods (14.5)

With `m = (4, 9, 4, 1)`:

| | |
|---|---|
| `len(m)` | `4` |
| `max(m)` | `9` |
| `sum(m)` | `18` |
| `m.count(4)` | `2` |
| `m.index(4)` | `0` |
| `sorted(m)` | `[1, 4, 4, 9]` |
| `tuple(sorted(m))` | `(1, 4, 4, 9)` |

Only **two methods**: `count()`, `index()` (`ValueError` if absent). `sorted()` gives a **list**.

## Tuple assignment (14.6)

After `p = 28.6, 77.2`, `lat, lon = p`, `a, b = 3, 8`, `a, b = b, a` and `q, r = divmod(29, 6)`:

| | |
|---|---|
| `p` | `(28.6, 77.2)` |
| `lon` | `77.2` |
| `a, b` | `(8, 3)` |
| `q, r` | `(4, 5)` |

**Packing**, **unpacking**, the **swap**. Names ≠ items: `ValueError` (too many / not enough values to unpack).

Brackets on the left change nothing; the right side is worked out **first**: after `a = 5`, `(x, y) = (a + 1, a * 2)` gives `x, y` = `(6, 10)`.

## Nested tuples (14.7) and partition() (14.8)

With `T = (("Riya", 78), ("Aman", 85))`:

| | |
|---|---|
| `T[1]` | `('Aman', 85)` |
| `T[1][0]` | `'Aman'` |
| `len(T)` | `2` |
| `"u@v".partition("@")` | `('u', '@', 'v')` |
| `"uv".partition("@")[0]` | `'uv'` |
| `"Noida, UP".partition(",")` | `('Noida', ',', ' UP')` |

`for name, m in T:` unpacks each record. `partition()`: always **3 strings**, cut at the first separator.

## List or tuple? (14.10)

| | |
|---|---|
| List | changes: a cart, a playlist, readings to add |
| Tuple | fixed: a date, a point, a placed order, days of the week |
| Tuple only | a dictionary key (Ch 15); a little less memory, made faster |

