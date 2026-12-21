# Online for 15.5: traversing a dictionary

*Chapter 15 · section 15.5. The three loops on more dictionaries, views on more examples, the flowcharts of the reverse lookup and of the cure for deleting in a loop, and swapping keys and values.*

## Practice: The three loops on the stock

The keys to add up the stock (reading each value by its key), the values to find a size sold out, and the pairs to draw a bar of stars for each size.

```text
 1  stock = {"S": 12, "M": 0, "L": 5}
 2  total = 0
 3  for size in stock:
 4      total = total + stock[size]
 5  print("Pieces:", total)
 6  for n in stock.values():
 7      if n == 0:
 8          print("A size is sold out")
 9  for size, n in stock.items():
10      print(size, "*" * n)
```

*The screen:*

```text
Pieces: 17
A size is sold out
S ************
M 
L *****
```

## Explained: Views on more examples

A view can be counted with `len()`, asked with `in`, turned into a list, and sorted (`sorted()` gives a list), but not read by position. `in` on `items()` asks about a whole pair.

| Expression | Python gives |
|---|---|
| `type(stock.keys())` | `<class 'dict_keys'>` |
| `list(stock.items())` | `[('S', 12), ('M', 0), ('L', 5)]` |
| `len(stock.values())` | `3` |
| `"S" in stock.keys()` | `True` |
| `12 in stock.values()` | `True` |
| `("S", 12) in stock.items()` | `True` |
| `sorted(stock.items())` | `[('L', 5), ('M', 0), ('S', 12)]` |
| `list(stock)[-1]` | `'L'` |
| `stock.items()[0]` | error: `TypeError: 'dict_items' object is not subscriptable` |

## Explained: `tuple()` and `list()` of a dictionary

Like a loop, `tuple()` and `list()` go through a dictionary by its **keys**, so `tuple({1: "1", 2: "2"})` is `(1, 2)`, the keys only. To keep the values or the pairs, convert the view instead.

| Expression | Python gives |
|---|---|
| `tuple({1: "1", 2: "2"})` | `(1, 2)` |
| `tuple(stock)` | `('S', 'M', 'L')` |
| `tuple(stock.values())` | `(12, 0, 5)` |
| `tuple(stock.items())` | `(('S', 12), ('M', 0), ('L', 5))` |

## Explained: The flowcharts of this section's programs

Finding a key from a value needs a loop over the pairs; deleting needs a list of the keys made before the loop.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Finding a key from a value (15.5) {#reverse}

*In the book: section 15.5.* The prices are `{"Cap": 299, "Socks": 149}`. Print the item that costs 299 (a value is known; find its key).

![Flowchart of Finding a key from a value (15.5): its path in orange](../../assets/images/ch15/c15-web-reverse-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"Cap": 299, "Socks": 149}
 2  for item, price in prices.items():
 3      if price == 299:
 4          print(item)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299, "Socks": 149} | 1: `prices = {"Cap": 299, "Socks": 149}` |
| 3 | Take the pairs of prices.items() | 2: `for item, price in prices.items():` |
| 4 | A pair left? | 2: `for item, price in prices.items():` |
| 5 | item, price = the next pair | 2: `for item, price in prices.items():` |
| 6 | price == 299? | 3: `if price == 299:` |
| 7 | Print item | 4: `print(item)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
Cap
```

**Answer.** The loop takes each pair and tests the **value**; every key whose value matches is printed, so two items at 299 would both be printed.

### Removing the cheap items: the cure (15.5) {#cure}

*In the book: section 15.5, the cure.* Take every item under ₹300 off the price list `{"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` with a loop, without the `RuntimeError`.

![Flowchart of Removing the cheap items: the cure (15.5): its path in orange](../../assets/images/ch15/c15-web-cure-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  for item in list(prices):
 4      if prices[item] < 300:
 5          del prices[item]
 6  print(prices)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Take the keys of list(prices) | 3: `for item in list(prices):` |
| 4 | A key left? | 3: `for item in list(prices):` |
| 5 | item = the next key | 3: `for item in list(prices):` |
| 6 | prices[item] < 300? | 4: `if prices[item] < 300:` |
| 7 | del prices[item] | 5: `del prices[item]` |
| 8 | Print prices | 6: `print(prices)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'T-shirt': 499, 'Jeans': 1299}
```

**Answer.** The loop runs over `list(prices)`, a list of the keys made before it starts, so deleting from the dictionary does not disturb it.

## Sometimes asked: Swapping keys and values

Swapping keys and values builds a **new** dictionary, with each value as a key.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Swapping keys and values {#invert}

*A program for this page.* Make a dictionary `by_price` that maps each price of `{"T-shirt": 499, "Cap": 299, "Belt": 299}` to its item (the keys and values swapped).

![Flowchart of Swapping keys and values: its path in orange](../../assets/images/ch15/c15-web-invert-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Cap": 299, "Belt": 299}
 2  by_price = {}
 3  for item, price in prices.items():
 4      by_price[price] = item
 5  print(by_price)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Cap": 299, "Belt": 299} by_price = {} | 1: `prices = {"T-shirt": 499, "Cap": 299, "Belt": 299}`; 2: `by_price = {}` |
| 3 | Take the pairs of prices.items() | 3: `for item, price in prices.items():` |
| 4 | A pair left? | 3: `for item, price in prices.items():` |
| 5 | item, price = the next pair | 3: `for item, price in prices.items():` |
| 6 | by_price[price] = item | 4: `by_price[price] = item` |
| 7 | Print by_price | 5: `print(by_price)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{499: 'T-shirt', 299: 'Belt'}
```

**Answer.** 299 is the price of the cap and of the belt: the belt comes later and replaces the cap.

!!! warning "Common mistake: thinking that swapping keys and values keeps every pair"

    **The wrong idea:** `by_price` has as many pairs as `prices`.

    **Why it is wrong:** two items with the same price give the same new key; keys are unique, so the later item replaces the earlier one: 299 keeps only `"Belt"`.

    **The right form:** swap only when the values are all different, or keep a **list** of items for each price, as the grouping program of section 15.9's online page does.

## Explained: Changing the values in a loop is allowed

Only adding or removing keys disturbs the loop; changing a value keeps the size the same.

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  for item in prices:
 3      prices[item] = prices[item] + 50
 4  print(prices)
```

*The screen:*

```text
{'T-shirt': 549, 'Jeans': 1349, 'Cap': 349, 'Socks': 199}
```


---

*Every output and every error message on this page was made by running Python 3.12.0.*
