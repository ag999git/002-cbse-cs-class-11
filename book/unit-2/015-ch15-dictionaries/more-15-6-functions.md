# Online for 15.6: functions on a dictionary

*Chapter 15 · section 15.6. The functions on the keys and on the values of more dictionaries, what `sum()` of a dictionary adds, sorting the keys by their values, and the flowcharts of the dearest item and the highest two marks.*

## Explained: Keys or values?

On a dictionary, `max()`, `min()` and `sorted()` work on the **keys**: here the names, in alphabetical order. On `marks.values()` they work on the marks.

```python
marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}
```

| Expression | Python gives |
|---|---|
| `len(marks)` | `4` |
| `max(marks)` | `'Riya'` |
| `min(marks)` | `'Aman'` |
| `sorted(marks)` | `['Aman', 'Geet', 'Kabir', 'Riya']` |
| `sorted(marks, reverse=True)` | `['Riya', 'Kabir', 'Geet', 'Aman']` |
| `max(marks.values())` | `91` |
| `min(marks.values())` | `74` |
| `sorted(marks.values())` | `[74, 82, 88, 91]` |
| `sum(marks.values()) / len(marks)` | `83.75` |

## Explained: `sum()` of a dictionary adds its keys

`sum()` goes through a dictionary as a loop does, so it adds the **keys**: 1 + 2 + 3 = 6. String keys cannot be added to the starting 0. To add the values, write `sum(d.values())`. The same rule makes `max()` compare the keys: as strings, small letters come after capitals (`"a"` after `"B"`), and `"2"` after `"10"`, because the first characters decide (Chapter 12).

| Expression | Python gives |
|---|---|
| `sum({1: "a", 2: "b", 3: "c"})` | `6` |
| `sum({10: 1, 20: 1}.values())` | `2` |
| `sum({"a": 1, "b": 2})` | error: `TypeError: unsupported operand type(s) for +: 'int' and 'str'` |
| `max({"apple": 1, "Banana": 2})` | `'apple'` |
| `max({2: "x", 10: "y"})` | `10` |
| `max({"2": "x", "10": "y"})` | `'2'` |

## Practice: The names in the order of their marks

`sorted(marks)` sorts the names. To sort by the marks, make a list of (marks, name) tuples, with the marks **first**: tuples compare item by item (Chapter 14), so the list is sorted by the marks.

```text
 1  marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}
 2  pairs = []
 3  for name, m in marks.items():
 4      pairs.append((m, name))
 5  pairs.sort(reverse=True)
 6  print(pairs)
 7  for m, name in pairs:
 8      print(name, m)
```

*The screen:*

```text
[(91, 'Riya'), (88, 'Kabir'), (82, 'Aman'), (74, 'Geet')]
Riya 91
Kabir 88
Aman 82
Geet 74
```

## Explained: The flowcharts of this section's programs

`max(prices.values())` gives the highest price but not its item: a loop finds the key. NCERT's exercise asks for the highest **two** values in one loop; the book's **Q20** answers it with `sorted()`.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### The dearest item (15.6) {#dearest}

*In the book: section 15.6.* Find the item with the highest price in `{"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`, and print it with its price.

![Flowchart of The dearest item (15.6): its path in orange](../../assets/images/ch15/c15-web-dearest-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  dear = list(prices)[0]
 4  for item in prices:
 5      if prices[item] > prices[dear]:
 6          dear = item
 7  print(dear, prices[dear])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} dear = list(prices)[0] | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`; 3: `dear = list(prices)[0]` |
| 3 | Take the keys of prices | 4: `for item in prices:` |
| 4 | A key left? | 4: `for item in prices:` |
| 5 | item = the next key | 4: `for item in prices:` |
| 6 | prices[item] > prices[dear]? | 5: `if prices[item] > prices[dear]:` |
| 7 | dear = item | 6: `dear = item` |
| 8 | Print dear, prices[dear] | 7: `print(dear, prices[dear])` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
Jeans 1299
```

**Answer.** `dear` starts at the first key; the decision keeps a key whose price is higher than the price of `dear`.

### The two highest marks in one loop (NCERT's exercise; Q20 with `sorted()`) {#highest-two}

*A program for this page.* The marks of four students are `{"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}`. Print the names and marks of the two students with the highest marks, with one loop.

![Flowchart of The two highest marks in one loop (NCERT's exercise; Q20 with sorted()): its path in orange](../../assets/images/ch15/c15-web-highest-two-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}
 2  first = None
 3  second = None
 4  for name in marks:
 5      if first is None or marks[name] > marks[first]:
 6          second = first
 7          first = name
 8      elif second is None or marks[name] > marks[second]:
 9          second = name
10  print(first, marks[first])
11  print(second, marks[second])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88} first = None second = None | 1: `marks = {"Aman": 82, "Geet": 74, "Riya": 91, "Kabir": 88}`; 2: `first = None`; 3: `second = None` |
| 3 | Take the keys of marks | 4: `for name in marks:` |
| 4 | A key left? | 4: `for name in marks:` |
| 5 | name = the next key | 4: `for name in marks:` |
| 6 | first is None or marks[name] > marks[first]? | 5: `if first is None or marks[name] > marks[first]:` |
| 7 | second = first first = name | 6: `second = first`; 7: `first = name` |
| 8 | second is None or marks[name] > marks[second]? | 8: `elif second is None or marks[name] > marks[second]:` |
| 9 | second = name | 9: `second = name` |
| 10 | Print first, marks[first] | 10: `print(first, marks[first])` |
| 11 | Print second, marks[second] | 11: `print(second, marks[second])` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
Riya 91
Kabir 88
```

**Answer.** `first` and `second` start as `None`, meaning "none yet". A mark higher than the first moves the old first to second place; a mark between the two becomes the second.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
