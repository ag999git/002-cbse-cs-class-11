# Revise: Chapter 15 cheat sheet

*Chapter 15 · Revise. The whole chapter on one A4 page, to print and keep. Every value on it was made by running Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch15-cheat-sheet.pdf){ .md-button .md-button--primary }

## Dictionaries (15.1) and making them (15.2)

A **dictionary** = **key: value** pairs in curly brackets; you reach a value by its **key**, not a position. Keys are **unique** and **immutable** (str, int, float, tuple); values any type.

| | |
|---|---|
| `{}` | `{}` |
| `dict(a=1, b=2)` | `{'a': 1, 'b': 2}` |
| `dict([("x", 5)])` | `{'x': 5}` |
| `{1: "a", 1.0: "b"}` | `{1: 'b'}` |
| `{"k": 1, "k": 2}` | `{'k': 2}` |

A list as a key: `TypeError: unhashable type: 'list'`.

## Reading (15.3)

With `p = {"Cap": 499, "Belt": 799}`:

| | |
|---|---|
| `p["Cap"]` | `499` |
| `p.get("Hat")` | `None` |
| `p.get("Hat", 0)` | `0` |
| `"Belt" in p` | `True` |
| `499 in p` | `False` |
| `len(p)` | `2` |

`p["Hat"]` stops with `KeyError: 'Hat'`. `in` looks at **keys** only.

## Adding, changing, removing (15.4)

Stock by size. Each row starts again from `s = {"S": 12, "M": 30}`; under it, `s` afterwards (or `x`, the value given back):

| | |
|---|---|
| `s["L"] = 9` | `{'S': 12, 'M': 30, 'L': 9}` |
| `s["S"] = 10` | `{'S': 10, 'M': 30}` |
| `s.update({"M": 25, "L": 4})` | `{'S': 12, 'M': 25, 'L': 4}` |
| `del s["S"]` | `{'M': 30}` |
| `x = s.pop("M")` | `30` |
| `x = s.pop("L", None)` | `None` |
| `x = s.popitem()` | `('M', 30)` |
| `s.setdefault("L", 0)` | `{'S': 12, 'M': 30, 'L': 0}` |
| `s.clear()` | `{}` |

`d[k] = v` **adds** a new key or **replaces** the value. `del` and `pop(k)`: `KeyError` if missing.

## Traversing (15.5)

`for k in d:` gives the **keys**, in the order added. `for k, v in d.items():` gives each pair. Views:

| | |
|---|---|
| `list(p.keys())` | `['Cap', 'Belt']` |
| `list(p.values())` | `[499, 799]` |
| `list(p.items())` | `[('Cap', 499), ('Belt', 799)]` |

Adding or removing a key inside `for k in d:`: `RuntimeError: dictionary changed size during iteration`.

## Functions (15.6) and copying (15.7)

With `m = {"Ravi": 64, "Asha": 81}`, functions work on the **keys**:

| | |
|---|---|
| `max(m)` | `'Ravi'` |
| `sorted(m)` | `['Asha', 'Ravi']` |
| `tuple(m)` | `('Ravi', 'Asha')` |
| `max(m.values())` | `81` |
| `sum(m.values())` | `145` |

`b = a`: a second name, the **same** dictionary. `c = a.copy()` or `dict(a)`: a **new** dictionary (a list inside is still shared).

## Counting and records (15.8, 15.9)

Count: `counts[ch] = counts.get(ch, 0) + 1` in a loop. After it on `"noon"`:

| | |
|---|---|
| `for ch in "noon": counts[ch] = counts.get(ch, 0) + 1` | `{'n': 2, 'o': 2}` |

A record: `{"name": "Asha", "marks": 81}`; a **list of records** for many rows.

## Dictionary or list? (15.10)

| | |
|---|---|
| List | reach by position; order matters; items may repeat |
| Dictionary | reach by a name (key); fast lookup; keys unique |
| `==` | dictionaries equal if the same pairs, order ignored |

