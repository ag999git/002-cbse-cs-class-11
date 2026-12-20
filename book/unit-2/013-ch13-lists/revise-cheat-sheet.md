# Revise: Chapter 13 cheat sheet

*Chapter 13 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch13-cheat-sheet.pdf){ .md-button .md-button--primary }

## Lists (13.1)

A **list** = items in square brackets, any types: `["Cap", 499, True]`. `[]` is the **empty list** (counts as `False`). `len()` counts the items; a list inside counts as one.

| | |
|---|---|
| `len([&quot;Cap&quot;, [1, 2], 499])` | `3` |
| `list(&quot;SML&quot;)` | `[&#x27;S&#x27;, &#x27;M&#x27;, &#x27;L&#x27;]` |
| `list(range(3))` | `[0, 1, 2]` |
| `bool([])` | `False` |

## Positions and slices (13.2)

With `s = [12, 7, 15, 9, 4]`:

| | |
|---|---|
| `s[0]` | `12` |
| `s[-1]` | `4` |
| `s[1:3]` | `[7, 15]` |
| `s[:2]` | `[12, 7]` |
| `s[::2]` | `[12, 15, 4]` |
| `s[::-1]` | `[4, 9, 15, 7, 12]` |
| `s[3:99]` | `[9, 4]` |

Positions 0 to len − 1, −1 to −len; others: `IndexError`. A slice is a **new list**, stop left out, never an error.

## Mutable (13.3)

```python
L = [10, 20, 30]
L[0] = 5
del L[1]
print(L)
```

*Output:*

```text
[5, 30]
```

After `del`, later items move one place left.

## Two names and copies (13.4)

After `a = [1, 2]`, `b = a`, `c = a[:]`, `b.append(3)`:

| | |
|---|---|
| `a` | `[1, 2, 3]` |
| `c` | `[1, 2]` |
| `a is b` | `True` |
| `a == c` | `False` |
| `a is c` | `False` |

`b = a`: one list, two names (**alias**). Copies: `a[:]`, `list(a)`, `a.copy()`. `a += [x]` changes the list; `a = a + [x]` makes a new one.

## Operations (13.5)

| | |
|---|---|
| `[1, 2] + [3]` | `[1, 2, 3]` |
| `[0] * 3` | `[0, 0, 0]` |
| `&quot;Cap&quot; in [&quot;Cap&quot;]` | `True` |
| `&quot;Ca&quot; in [&quot;Cap&quot;]` | `False` |

`L + 5`: `TypeError`; write `L + [5]`.

## Traversing (13.6)

| | |
|---|---|
| `for x in L:` | each item |
| `for i in range(len(L)):` | each position: to change `L[i]` |
| `range(len(L) - 1, -1, -1)` | positions backward |

Never remove from the list you loop over: loop over `L[:]` or build a new list (start empty, loop, append).

## Functions and methods (13.7)

| | |
|---|---|
| Functions (never change) | `len()` `list()` `max()` `min()` `sum()` `sorted()` |
| Add (give `None`) | `append(x)` `extend(L)` `insert(i, x)` |
| Remove | `remove(x)` (value) `pop(i)` (gives the item) `clear()` `del L[i]` |
| Order (give `None`) | `sort()` `sort(reverse=True)` `reverse()` |
| Tell | `count(x)` `index(x)` (ValueError if absent) |

With `m = [4, 9, 4, 1]`:

| | |
|---|---|
| `m.count(4)` | `2` |
| `m.index(4)` | `0` |
| `sorted(m)` | `[1, 4, 4, 9]` |
| `max(m) + min(m)` | `10` |
| `m.pop()` | `1` |

| | |
|---|---|
| `L.pop(i)` | by position; gives back the item |
| `L.remove(x)` | by value (the first); gives back `None` |
| `del L[i]` | a statement: by position or slice; gives nothing |

`L.sort()` changes `L` and gives `None`; `sorted(L)` gives a new list and leaves `L` as it was. So `s = s.sort()` makes `s` `None`: write `s.sort()` alone.

## Nested lists (13.8) and split/join (13.9)

With `T = [["Riya", 78], ["Aman", 85]]`:

| | |
|---|---|
| `T[1]` | `[&#x27;Aman&#x27;, 85]` |
| `T[1][0]` | `&#x27;Aman&#x27;` |
| `&quot;S-M-L&quot;.split(&quot;-&quot;)` | `[&#x27;S&#x27;, &#x27;M&#x27;, &#x27;L&#x27;]` |
| `&quot;+&quot;.join([&quot;a&quot;, &quot;b&quot;])` | `&#x27;a+b&#x27;` |

Read numbers: `for w in input().split(): nums.append(int(w))`. `join()` needs strings.

