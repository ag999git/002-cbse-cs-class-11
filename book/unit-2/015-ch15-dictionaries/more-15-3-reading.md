# Online for 15.3: reading a value

*Chapter 15 · section 15.3. `d[k]`, `get()` and `in` on more dictionaries, the trap of a value 0, ten situations to choose for, and keys that differ by a capital letter, a space or quotes.*

## Practice: Three ways to read, on the stock of each size

```python
stock = {"S": 12, "M": 0, "L": 5}
```

| Expression | Python gives |
|---|---|
| `stock["S"]` | `12` |
| `stock["XL"]` | error: `KeyError: 'XL'` |
| `stock.get("M")` | `0` |
| `stock.get("XL")` | `None` |
| `stock.get("XL", 0)` | `0` |
| `"XL" in stock` | `False` |
| `0 in stock` | `False` |
| `0 in stock.values()` | `True` |
| `"M" not in stock` | `False` |
| `stock.get("S", 0) + 1` | `13` |

`get()` only reads: after both calls the dictionary still has three pairs.

| Line | `x` after it | `y` after it | `n` after it |
|---|---|---|---|
| `stock = {"S": 12, "M": 0, "L": 5}` | – | – | – |
| `x = stock.get("XL")` | `None` | – | – |
| `y = stock.get("XL", 0)` | `None` | `0` | – |
| `n = len(stock)` | `None` | `0` | `3` |

## Explained: A value 0 is a value

`stock.get("M")` gives 0: the key is there, with the value 0. In a condition 0 counts as `False`, so `if stock.get(size):` cannot tell "no stock" from "no such size". `in` asks only about the key.

```text
 1  stock = {"S": 12, "M": 0, "L": 5}
 2  size = "M"
 3  if stock.get(size):
 4      print(size, "in stock")
 5  else:
 6      print(size, "not in stock")
 7  if size in stock:
 8      print(size, "is a size we sell")
```

*The screen:*

```text
M not in stock
M is a size we sell
```

## Practice: Which to use? Ten situations

| Situation | Use |
|---|---|
| A customer types an item name; it may be one the store does not sell | `get(item)` or `in` first |
| The price of an item the program itself added a line earlier | `d[item]` |
| Show "not on the list" for a name that is missing | `get(name, "not on the list")` |
| Count a character: the count so far, or 0 | `get(ch, 0)` |
| Decide whether to add a new key or change an old one | `if key in d:` |
| A missing key would mean the program has a mistake | `d[key]`: the `KeyError` shows it at once |
| Ask whether some item costs 299 | `299 in d.values()` |
| Read the stock of a size, where a missing size means 0 in stock | `get(size, 0)` |
| Check a user name before reading its PIN | `if user in users:` |
| Read one field of a record kept under a roll number that exists | `d[roll][0]` |

## Explained: A key must match exactly

Single and double quotes make the same string. But a capital letter, a space, or missing quotes give another key, or no key at all: without quotes, `prices[Socks]` looks for a **name** `Socks` and stops with `NameError: name 'Socks' is not defined`. To read an item a customer types, tidy the string first (Chapter 12): `strip()` removes the spaces and `capitalize()` makes the first letter a capital. Watch `title()`: it capitalises after the hyphen too.

| Expression | Python gives |
|---|---|
| `prices["Cap"]` | `299` |
| `prices['Cap']` | `299` |
| `prices["cap"]` | error: `KeyError: 'cap'` |
| `prices["Cap "]` | error: `KeyError: 'Cap '` |
| `prices["CAP"]` | error: `KeyError: 'CAP'` |
| `"cap".capitalize()` | `'Cap'` |
| `prices["cap".capitalize()]` | `299` |
| `"t-shirt".title()` | `'T-Shirt'` |
| `"t-shirt".capitalize()` | `'T-shirt'` |

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  item = input("Item: ").strip().capitalize()
 3  print(item, prices.get(item, "not sold here"))
```

*The screen for '  cap ':*

```text
Item:   cap 
Cap 299
```

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  item = input("Item: ").strip().capitalize()
 3  print(item, prices.get(item, "not sold here"))
```

*The screen for 'HAT':*

```text
Item: HAT
Hat not sold here
```


---

*Every output and every error message on this page was made by running Python 3.12.0.*
