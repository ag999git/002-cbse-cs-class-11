# Online for 15.7: copying a dictionary

*Chapter 15 · section 15.7. Two names and a copy traced line by line, a shallow copy that shares a list kept as a value, and the flowchart of the sale program.*

## Explained: Two names and a copy, line by line

`b = a` ties a second name to the same dictionary; `a.copy()` and `dict(a)` make new ones. A change through `b` shows in `a`; a change to `c` does not.

| Line | `a` after it | `b` after it | `c` after it |
|---|---|---|---|
| `a = {"Cap": 299}` | `{'Cap': 299}` | – | – |
| `b = a` | `{'Cap': 299}` | `{'Cap': 299}` | – |
| `c = a.copy()` | `{'Cap': 299}` | `{'Cap': 299}` | `{'Cap': 299}` |
| `b["Cap"] = 249` | `{'Cap': 249}` | `{'Cap': 249}` | `{'Cap': 299}` |
| `c["Socks"] = 149` | `{'Cap': 249}` | `{'Cap': 249}` | `{'Cap': 299, 'Socks': 149}` |
| `d = dict(a)` | `{'Cap': 249}` | `{'Cap': 249}` | `{'Cap': 299, 'Socks': 149}` |

`is` asks "the same dictionary?", `==` asks "the same pairs?" (Chapter 8):

| Expression | Python gives |
|---|---|
| `a is b` | `True` |
| `a is c` | `False` |
| `a == b` | `True` |
| `a == c` | `False` |
| `d == a` | `True` |
| `d is a` | `False` |

## Beyond the syllabus: A shallow copy shares a list

`copy()` makes a new dictionary with the same keys and the **same values**. When a value is a list, both dictionaries hold that one list: an `append()` through the copy shows in the original (line 3). Giving a key a **new** value, as lines 4 and 5 do, changes only the copy. (A copy that copies the lists too, a deep copy, is on the Further-study page.)

| Line | `sizes` after it | `new` after it |
|---|---|---|
| `sizes = {"Cap": ["S", "M"]}` | `{'Cap': ['S', 'M']}` | – |
| `new = sizes.copy()` | `{'Cap': ['S', 'M']}` | `{'Cap': ['S', 'M']}` |
| `new["Cap"].append("L")` | `{'Cap': ['S', 'M', 'L']}` | `{'Cap': ['S', 'M', 'L']}` |
| `new["Belt"] = ["M"]` | `{'Cap': ['S', 'M', 'L']}` | `{'Cap': ['S', 'M', 'L'], 'Belt': ['M']}` |
| `new["Cap"] = ["XL"]` | `{'Cap': ['S', 'M', 'L']}` | `{'Cap': ['XL'], 'Belt': ['M']}` |

## Explained: The flowchart of the sale prices on a copy

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Sale prices on a copy (15.7) {#sale}

*In the book: section 15.7.* Take 10% off every price on a **copy** of the price list, so that the old prices stay; then show that an assignment `same = prices` is not a copy.

![Flowchart of Sale prices on a copy (15.7): its path in orange](../../assets/images/ch15/c15-web-sale-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  same = prices
 3  sale = prices.copy()
 4  for item in sale:
 5      sale[item] = sale[item] * 90 // 100
 6  print(sale)
 7  print(prices["Cap"], same["Cap"])
 8  same["Cap"] = 279
 9  print(prices["Cap"])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} same = prices sale = prices.copy() | 1: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`; 2: `same = prices`; 3: `sale = prices.copy()` |
| 3 | Take the keys of sale | 4: `for item in sale:` |
| 4 | A key left? | 4: `for item in sale:` |
| 5 | item = the next key | 4: `for item in sale:` |
| 6 | sale[item] = sale[item] × 90 // 100 | 5: `sale[item] = sale[item] * 90 // 100` |
| 7 | Print sale | 6: `print(sale)` |
| 8 | Print prices["Cap"], same["Cap"] | 7: `print(prices["Cap"], same["Cap"])` |
| 9 | same["Cap"] = 279 | 8: `same["Cap"] = 279` |
| 10 | Print prices["Cap"] | 9: `print(prices["Cap"])` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'T-shirt': 449, 'Jeans': 1169, 'Cap': 269, 'Socks': 134}
299 299
279
```

**Answer.** The loop runs over the copy `sale` and changes only its **values**, which is allowed in a loop: the size stays the same. `prices` keeps the old prices until the change made through `same`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
