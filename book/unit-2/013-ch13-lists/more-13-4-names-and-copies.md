# Online for 13.4: two names and copies

*Chapter 13 · section 13.4. One list with two names against a copy, on more programs; how a list is kept in memory; `a * 3` against `[a, a, a]`; and every way to copy.*

## See it: Two names or a copy?

The interactive page [Two names or a copy?](see-it-two-names-or-a-copy.md) steps through short programs and draws the names and the lists after every line.

## Practice: Two names and a copy, line by line

`sale = prices` gives the list a second name; `kept = prices[:]` makes a new list. Watch which names show each change.

| Line | `prices` after it | `sale` after it | `kept` after it |
|---|---|---|---|
| `prices = [499, 1299]` | `[499, 1299]` | – | – |
| `sale = prices` | `[499, 1299]` | `[499, 1299]` | – |
| `sale[0] = 449` | `[449, 1299]` | `[449, 1299]` | – |
| `kept = prices[:]` | `[449, 1299]` | `[449, 1299]` | `[449, 1299]` |
| `kept[1] = 999` | `[449, 1299]` | `[449, 1299]` | `[449, 999]` |
| `prices.append(299)` | `[449, 1299, 299]` | `[449, 1299, 299]` | `[449, 999]` |

Line 3 changes the one list through the name `sale`, so `prices` shows 449 too. Line 5 changes only the copy. Line 6 changes the list that `prices` and `sale` both name; the copy, made at line 4, does not get the 299.

## Explained: Three ways to copy, and one that is not a copy

`cart[:]`, `list(cart)` and `cart.copy()` each make a **new** list with the same items; `wish = cart` makes none.

| Expression | Python gives |
|---|---|
| `wish is cart` | `True` |
| `copy1 is cart` | `False` |
| `copy2 is cart` | `False` |
| `copy3 is cart` | `False` |
| `copy1 == cart` | `True` |
| `copy1 is copy2` | `False` |

NCERT shows a fourth way, `copy.copy(cart)`, which needs the module `copy` (`import copy`); modules come in Chapter 16, and the three ways above do the same job without one.

## Explained: One list three times, or three lists?

`a * 3` and `[a, a, a]` look alike and are not. `a * 3` is a **new** list of the **items** of `a`, three times over: 9 items. `[a, a, a]` is a list of 3 items, and each item is **the list `a` itself**: the same list three times. A change to `a` shows three times in `c`, and not at all in `b`.

```text
 1  a = [1, 2, 3]
 2  b = a * 3
 3  c = [a, a, a]
 4  print(len(b), len(c))
 5  a[0] = 9
 6  print(b)
 7  print(c)
```

*The screen:*

```text
9 3
[1, 2, 3, 1, 2, 3, 1, 2, 3]
[[9, 2, 3], [9, 2, 3], [9, 2, 3]]
```

*Predict first.* With `a = ["S"]`, what do `a * 2` and `[a] * 2` give, and what does each show after `a.append("M")`? **Answer.** `a * 2` is `['S', 'S']`, a new list of strings, and stays so. `[a] * 2` is `[['S'], ['S']]`, the same list twice, and after the append it shows `[['S', 'M'], ['S', 'M']]`.

!!! warning "Common mistake: thinking that `[[0] * 3] * 2` makes a table of two rows"

    **The wrong idea:** `grid = [[0] * 3] * 2` makes two separate rows of three zeros.

    **Why it is wrong:** `* 2` repeats the **item**, which is one list: both rows are the same row. Changing `grid[0][0]` changes "both":

    **The right form:** build each row on its own, in a loop: `grid.append([0] * 3)` makes a new row every time.

```text
 1  grid = [[0] * 3] * 2
 2  grid[0][0] = 5
 3  print(grid)
```

*The screen:*

```text
[[5, 0, 0], [5, 0, 0]]
```

```text
 1  grid = []
 2  for r in range(2):
 3      grid.append([0] * 3)
 4  grid[0][0] = 5
 5  print(grid)
```

*The right form:*

```text
[[5, 0, 0], [0, 0, 0]]
```

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

## Beyond the syllabus: How a list is kept in memory

A list does not hold its items inside itself as boxes of values. Each position of the list holds a **reference**: an arrow to a value kept elsewhere in memory. The list `[499, "Cap"]` is two arrows: position 0 to the number 499, position 1 to the string `"Cap"`.

![A list of two positions, each an arrow to its value; two names tied to the same list; a copy with its own positions pointing to the same values](../../assets/images/ch13/c13-col-memory.png){ width="640" }

*The names `cart` and `wish` are tied to one list. The copy `cart[:]` is a new list with its own positions; its arrows point to the same values, which is safe, because a number or a string cannot change.*

This explains two facts of the chapter. **A list can hold any type**: an arrow can point to any value. And **`L[i] = x` changes the list but not the old value**: it turns the arrow at position `i` to point to `x`. Some books ask "what does a list store?": the answer is "references to its items (objects)".

</div>


---

*Every output and every error message on this page was made by running Python 3.12.0.*
