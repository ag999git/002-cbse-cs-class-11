# Revise: Chapter 7 cheat sheet

*Chapter 7 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch07-cheat-sheet.pdf){ .md-button .md-button--primary }

## Functions (7.1)

A **call**: name + brackets + **arguments**; the **return value** takes the place of the call. Three kinds: built-in (always ready), in modules (Ch 16), your own with `def` (Class XII).

```python
print(type(7.65), abs(-7.5), round(7.65), round(2.5))
```

*Output:* `<class 'float'> 7.5 8 2`

Exact halves go to the **even** neighbour: `round(2.5)` is 2.

## The types (7.2–7.5)

| | |
|---|---|
| `int` | `45` `-7` `1_000`: whole, any size |
| `float` | `48250.75` `7.0` `1e3`: a point or an e |
| `complex` | `3 + 4j`: two parts |
| `bool` | `True` `False` (capitals; a kind of int) |
| `NoneType` | `None`: no value exists |
| `str` | `"Alice"` `""`: text, a sequence |
| `list` | `["Alice", 45]`: a sequence, mutable |
| `tuple` | `(28.61, 77.21)`: a sequence, immutable |
| `dict` | `{"sales": 45}`: a mapping, by key, mutable |

The look does not decide the type: `"42"` is a str, `42` an int.

## Numbers (7.3)

```python
print(0.1 + 0.2, round(0.1 + 0.2, 2))
```

*Output:* `0.30000000000000004 0.3`

```python
print(10 / 5, type(10 / 5))
```

*Output:* `2.0 <class 'float'>`

A float keeps about 15–17 significant digits in binary: usually an approximation. An int never overflows. Keep money in paise.

## None is not 0 (7.4)

| | |
|---|---|
| `None` | no value exists (NoneType) |
| `0` | a real number |
| `""` | a real, empty string |
| `False` | a real answer: no |

Which type? Ask in order: text? yes or no? a point? a whole number?

## Collections (7.5)

```python
row = ["Alice", 45, 48250.75, True]
print(row[0], row[1], len(row))
```

*Output:* `Alice 45 4`

```python
d = {"name": "Alice", "sales": 45}
print(d["sales"])
```

*Output:* `45`

Positions start at **0**. A dictionary has keys, not positions: `d[0]` is a KeyError.

## Mutable or immutable (7.6)

```python
L = [45, 52]
i = id(L)
L[0] = 50
print(L, id(L) == i)
```

*Output:* `[50, 52] True`

```python
x = 45
i = id(x)
x = 50
print(x, id(x) == i)
```

*Output:* `50 False`

Mutable: **list, dict**. Immutable: int, float, complex, bool, **str, tuple**. `name[0] = "a"` is a TypeError. Two names, one list: after `b = a`, a change through `b` shows through `a`; a new value for `b` moves only `b`.

## print() and input() (7.7, 7.8)

```python
result = print("Hi")
print(result)
```

*Output:* `Hi
None`

`print()`: a space between values, a new line at the end; returns `None`. `input(prompt)`: shows the prompt, waits for Enter, returns a **str**, always. `raw_input()` was Python 2; in Python 3 it is a NameError.

## Conversion (7.9)

```python
print(int(7.9), int("16"), float("12.5"), str(2.5))
```

*Output:* `7 16 12.5 2.5`

```python
print(bool("0"), bool(""), bool([]), bool(None))
```

*Output:* `True False False False`

| Program | Python says |
|---|---|
| `int("12.5")` | `ValueError: invalid literal for int() with base 10: '12.5'` |
| `int(None)` | `TypeError: int() argument must be a string, a bytes-like object or a r` |
| `"Total: " + 50` | `TypeError: can only concatenate str (not "int") to str` |

`int()` cuts off (it can lose information). Read numbers: `int(input("Age: "))`, worked from the inside out. Implicit conversion (coercion): `3 + 2.5` → 5.5.

