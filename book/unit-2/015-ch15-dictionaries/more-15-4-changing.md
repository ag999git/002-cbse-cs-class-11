# Online for 15.4: changing a dictionary

*Chapter 15 · section 15.4. Adding and modifying traced line by line, `update()` in three forms, `setdefault()` for groups, the "which one do I need?" chart for removing, `popitem()` in a loop, a third dictionary from two, look up or add, and a drill. To try every method on a dictionary of your choice, open the [Dictionary lab](see-it-mapping-explorer.md).*

## Explained: Adding and modifying, line by line

A new key is added at the end; a key that is there keeps its place and gets the new value. `stock["XL"] += 1` means `stock["XL"] = stock["XL"] + 1`: the right side reads a key that is not there, so it stops.

| Line | `stock` after it |
|---|---|
| `stock = {"S": 12, "M": 0}` | `{'S': 12, 'M': 0}` |
| `stock["L"] = 5` | `{'S': 12, 'M': 0, 'L': 5}` |
| `stock["M"] = 8` | `{'S': 12, 'M': 8, 'L': 5}` |
| `stock["S"] = stock["S"] - 2` | `{'S': 10, 'M': 8, 'L': 5}` |
| `stock["XL"] += 1` | stops: `KeyError: 'XL'` |

The cure for the last line: `stock["XL"] = stock.get("XL", 0) + 1`.

## Explained: `update()` in three forms

`update()` accepts what `dict()` accepts: another dictionary, a list of pairs, or names with `=`. In every form, a new key is added at the end and a key that is there gets the new value.

```text
 1  d = {"S": 1, "M": 2}
 2  d.update({"M": 5, "L": 3})
 3  print(d)
 4  d.update([("XL", 4), ("S", 0)])
 5  print(d)
 6  d.update(XXL=1)
 7  print(d)
```

*The screen:*

```text
{'S': 1, 'M': 5, 'L': 3}
{'S': 0, 'M': 5, 'L': 3, 'XL': 4}
{'S': 0, 'M': 5, 'L': 3, 'XL': 4, 'XXL': 1}
```

**What each call gives back.** The book's figure of section 15.4: `update()` changes the dictionary and gives back `None`; `setdefault()` gives back the value (and adds the pair only when the key is missing); `get()` gives back the value and never changes the dictionary.

![What update(), setdefault() and get() give back, and what each does to the dictionary](../../assets/images/ch15/c15-gives-back-v5-2.png){ width="990" }

## Explained: `setdefault()` to start a group

`setdefault(size, [])` gives the list of a size that is there; for a new size it first adds an empty list and gives that. Either way, `append()` adds the item to the right list. (Section 15.9's online programs group the same way with `if size not in by_size`.)

```text
 1  sold = [("Cap", "M"), ("Jeans", "L"), ("Cap", "S")]
 2  by_size = {}
 3  for item, size in sold:
 4      by_size.setdefault(size, []).append(item)
 5  print(by_size)
```

*The screen:*

```text
{'M': ['Cap'], 'L': ['Jeans'], 'S': ['Cap']}
```

## Explained: Which one do I need? Removing

![A chart of questions that leads to clear(), popitem(), pop(k, None), pop(k) or del](../../assets/images/ch15/c15-remove-choice.png){ width="600" }

*Answer the questions from the top: the first Yes gives the statement to use.*

## Sometimes asked: `popitem()` in a loop

Predict the output first. `while prices:` goes on as long as the dictionary is not empty; each `popitem()` removes the pair added last and gives it back, so the pairs come out **newest first**.

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  while prices:
 3      item, price = prices.popitem()
 4      print(item, price)
 5  print(prices)
```

??? success "The answer (try first)"

    ```text
    Socks 149
    Cap 299
    Jeans 1299
    T-shirt 499
    {}
    ```

    The loop stops when `prices` is empty: `{}` counts as `False`.

## Sometimes asked: A third dictionary from two

A recent school paper asked for a third dictionary made from two, with the values of the common keys added (the book's Q23 does the same with `get()`).

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### A third dictionary from two (the common keys added) {#third}

*A program for this page.* The items sold in two weeks are `week1 = {"Cap": 3, "Socks": 5}` and `week2 = {"Socks": 2, "Belt": 4}`. Make a third dictionary `total` in which an item sold in both weeks has the two counts added, and print it.

![Flowchart of A third dictionary from two (the common keys added): its path in orange](../../assets/images/ch15/c15-web-third-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  week1 = {"Cap": 3, "Socks": 5}
 2  week2 = {"Socks": 2, "Belt": 4}
 3  total = dict(week1)
 4  for k, v in week2.items():
 5      if k in total:
 6          total[k] = total[k] + v
 7      else:
 8          total[k] = v
 9  print(total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | week1 = {"Cap": 3, "Socks": 5} week2 = {"Socks": 2, "Belt": 4} total = dict(week1) | 1: `week1 = {"Cap": 3, "Socks": 5}`; 2: `week2 = {"Socks": 2, "Belt": 4}`; 3: `total = dict(week1)` |
| 3 | Take the pairs of week2.items() | 4: `for k, v in week2.items():` |
| 4 | A pair left? | 4: `for k, v in week2.items():` |
| 5 | k, v = the next pair | 4: `for k, v in week2.items():` |
| 6 | k in total? | 5: `if k in total:` |
| 7 | total[k] = total[k] + v | 6: `total[k] = total[k] + v` |
| 8 | total[k] = v | 8: `total[k] = v` |
| 9 | Print total | 9: `print(total)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'Cap': 3, 'Socks': 7, 'Belt': 4}
```

**Answer.** `total` starts as a copy of `week1` (`dict(week1)` makes a new dictionary, as `copy()` does). For a key already in `total` the two counts are added; a new key is added with its count. `update()` alone would give the socks 2, not 7.

## Explained: Look up, or add

The owner types an item: a known item shows its price; a new one is added with the price she types.

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  item = input("Item: ")
 3  if item in prices:
 4      print("Price:", prices[item])
 5  else:
 6      prices[item] = int(input("New item. Price: "))
 7      print("Added:", item, prices[item])
 8  print(len(prices), "items")
```

*The screen for 'Cap':*

```text
Item: Cap
Price: 299
4 items
```

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  item = input("Item: ")
 3  if item in prices:
 4      print("Price:", prices[item])
 5  else:
 6      prices[item] = int(input("New item. Price: "))
 7      print("Added:", item, prices[item])
 8  print(len(prices), "items")
```

*The screen for 'Scarf', '349':*

```text
Item: Scarf
New item. Price: 349
Added: Scarf 349
5 items
```

## Practice: The dictionary after each statement

A drill. Each statement works on the dictionary the one before left. Write `d` after each, then open the answer.

```python
d = {"a": 1, "b": 2}
d["c"] = 3
d["a"] = 10
d.pop("b")
d.setdefault("d", 4)
d.setdefault("a", 0)
d.update({"a": 0, "e": 5})
d.popitem()
del d["c"]
```

??? success "The answer (try first)"

    | Statement | `d` after it |
    |---|---|
    | `d = {"a": 1, "b": 2}` | `{'a': 1, 'b': 2}` |
    | `d["c"] = 3` | `{'a': 1, 'b': 2, 'c': 3}` |
    | `d["a"] = 10` | `{'a': 10, 'b': 2, 'c': 3}` |
    | `d.pop("b")` | `{'a': 10, 'c': 3}` |
    | `d.setdefault("d", 4)` | `{'a': 10, 'c': 3, 'd': 4}` |
    | `d.setdefault("a", 0)` | `{'a': 10, 'c': 3, 'd': 4}` |
    | `d.update({"a": 0, "e": 5})` | `{'a': 0, 'c': 3, 'd': 4, 'e': 5}` |
    | `d.popitem()` | `{'a': 0, 'c': 3, 'd': 4}` |
    | `del d["c"]` | `{'a': 0, 'd': 4}` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
