# More about dictionaries: further study

*Chapter 15 · sections 15.2, 15.7 and 15.9. Not in the syllabus: `hash()`, `fromkeys()` with a list, `zip()`, a comprehension, a deep copy, `json`, `Counter`, and tuple keys for a grid with few filled cells.*

## `hash()`: how a dictionary finds a key

`hash()` works a whole number out of a value; the dictionary uses it to choose where to keep the pair. Equal values give equal hashes, which is why `1`, `1.0` and `True` are one key. A list or a dictionary has no hash, because it could change; a tuple holding a list has none either. (The hash of a string differs from one run of Python to the next, so the numbers themselves are not shown.)

| Expression | Python gives |
|---|---|
| `hash("Cap") == hash("Cap")` | `True` |
| `hash(1) == hash(1.0) == hash(True)` | `True` |
| `hash((1, 2)) == hash((1, 2))` | `True` |
| `hash([1, 2])` | error: `TypeError: unhashable type: 'list'` |
| `hash({"a": 1})` | error: `TypeError: unhashable type: 'dict'` |
| `hash((1, [2]))` | error: `TypeError: unhashable type: 'list'` |

## `fromkeys()` with a list as the value

Every key gets the **same** list, not a list of its own, so an `append()` for one customer shows for all. A loop, or the comprehension below, gives each key its own list.

```text
 1  carts = dict.fromkeys(["Riya", "Aman"], [])
 2  carts["Riya"].append("Cap")
 3  print(carts)
```

*The screen:*

```text
{'Riya': ['Cap'], 'Aman': ['Cap']}
```

## `zip()` and a comprehension

`zip(items, prices)` pairs the two lists position by position, and `dict()` makes the pairs a dictionary: the "dictionary from two lists" program in one line. A **dictionary comprehension**, `{key: value for … in …}`, builds a dictionary in one line from a loop (Class XII).

```text
 1  items = ["T-shirt", "Jeans", "Cap"]
 2  prices = [499, 1299, 299]
 3  print(dict(zip(items, prices)))
 4  carts = {name: [] for name in ["Riya", "Aman"]}
 5  carts["Riya"].append("Cap")
 6  print(carts)
 7  sale = {k: v * 90 // 100 for k, v in zip(items, prices)}
 8  print(sale)
```

*The screen:*

```text
{'T-shirt': 499, 'Jeans': 1299, 'Cap': 299}
{'Riya': ['Cap'], 'Aman': []}
{'T-shirt': 449, 'Jeans': 1169, 'Cap': 269}
```

## A deep copy

`copy.deepcopy()`, from the module `copy` (modules: Chapter 16), copies the lists inside as well, so the copy shares nothing.

```text
 1  import copy
 2  sizes = {"Cap": ["S", "M"]}
 3  shallow = sizes.copy()
 4  deep = copy.deepcopy(sizes)
 5  sizes["Cap"].append("L")
 6  print(shallow)
 7  print(deep)
```

*The screen:*

```text
{'Cap': ['S', 'M', 'L']}
{'Cap': ['S', 'M']}
```

## A dictionary as JSON

Apps send dictionaries to each other as **JSON** text. `json.dumps()` writes a dictionary in that form: double quotes always, `true`, `false` and `null` for `True`, `False` and `None`.

```text
 1  import json
 2  order = {"id": 1042, "paid": True, "items": ["Cap", "Socks"], "note": None}
 3  print(json.dumps(order))
```

*The screen:*

```text
{"id": 1042, "paid": true, "items": ["Cap", "Socks"], "note": null}
```

## `Counter`: counting done for you

`collections.Counter` counts each item of what it is given, as the book's Program 1 does, and `most_common()` gives the commonest first (a tie keeps the order first met).

```text
 1  from collections import Counter
 2  tally = Counter("good fit good price")
 3  print(tally["o"], tally[" "])
 4  print(tally.most_common(2))
```

*The screen:*

```text
4 3
[('o', 4), (' ', 3)]
```

## Tuple keys for a grid with few filled cells

A hall of 3 rows and 4 seats has two seats booked. A nested list would keep all 12 seats; a dictionary with (row, seat) keys keeps only the two booked ones.

```text
 1  seats = {(1, 4): "Riya", (3, 2): "Aman"}
 2  for row in range(1, 4):
 3      line = ""
 4      for col in range(1, 5):
 5          line = line + ("X" if (row, col) in seats else ".")
 6      print(line)
```

*The screen:*

```text
...X
....
.X..
```


---

*Every output and every error message on this page was made by running Python 3.12.7.*
