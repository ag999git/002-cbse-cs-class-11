# Online for 14.5: functions and methods

*Chapter 14 · section 14.5. Every function and method on more tuples, `max()` and `min()` of names, `count()` and `index()` with `in` first, and the errors that come from giving a function the wrong shape of values.*

## Practice: The functions on more tuples

None of them changes the tuple. `sorted()` always gives a **list**. `sum()` adds numbers only, and gives 0 for the empty tuple; `max()` and `min()` need at least one item.

| Expression | Python gives |
|---|---|
| `len(days)` | `5` |
| `max(days)` | `'Wed'` |
| `min(days)` | `'Fri'` |
| `sorted(days)` | `['Fri', 'Mon', 'Thu', 'Tue', 'Wed']` |
| `max(prices)` | `1299` |
| `min(prices)` | `299` |
| `sum(prices)` | `2446` |
| `sorted(prices, reverse=True)` | `[1299, 499, 349, 299]` |
| `tuple(sorted(prices))` | `(299, 349, 499, 1299)` |
| `sum(nums)` | `9.5` |
| `max(nums)` | `8.5` |
| `sum(())` | `0` |
| `max((7,))` | `7` |
| `sum(days)` | error: `TypeError: unsupported operand type(s) for +: 'int' and 'str'` |

The figure of section 14.5, larger: a tuple in descending order in three steps. `sorted(T, reverse=True)` gives a **list**; `tuple()` of it gives a tuple; `T` itself is never changed.

![A tuple in descending order in three steps: T, then sorted(T, reverse=True), a list, then tuple(sorted(T, reverse=True)), a tuple; T unchanged](../../assets/images/ch14/c14-descending-v5-2.png){ width="720" }

## Explained: `max()` and `min()` of names

Strings are compared character by character by their codes (section 12.5): every capital letter comes before every small letter, and digits before both. So among `"riya"`, `"Aman"`, `"geet"` and `"Zoya"`, the largest is `"riya"` (small r is after every capital) and the smallest is `"Aman"`; `"Zoya"` is not the largest, though Z is the last letter. The strings `"10"`, `"9"` and `"100"` are compared as words: `"9"` is the largest, because 9 comes after 1.

| Expression | Python gives |
|---|---|
| `max(names)` | `'riya'` |
| `min(names)` | `'Aman'` |
| `sorted(names)` | `['Aman', 'Zoya', 'geet', 'riya']` |
| `max(("Cap", "cap"))` | `'cap'` |
| `min(("10", "9", "100"))` | `'10'` |
| `max(("10", "9", "100"))` | `'9'` |
| `max((10, 9, 100))` | `100` |

## Explained: `count()` and `index()`: ask with `in` first

`count()` of a value that is not there is simply 0, but `index()` of it stops the program. A second argument tells `index()` where to start looking: `sold.index("M", 1)` skips position 0 and finds the next `"M"`, at 2.

| Expression | Python gives |
|---|---|
| `sold.count("M")` | `3` |
| `sold.count("XL")` | `0` |
| `sold.index("L")` | `1` |
| `sold.index("M", 1)` | `2` |
| `sold.index("XL")` | error: `ValueError: tuple.index(x): x not in tuple` |
| `"XL" in sold` | `False` |

Testing with `in` first means `index()` is called only for a size that is there:

```text
 1  sold = ("M", "L", "M", "S", "M", "L")
 2  k = input("Size: ")
 3  if k in sold:
 4      print(k, "first sold at position", sold.index(k), "and sold", sold.count(k), "times")
 5  else:
 6      print(k, "was not sold")
```

*The screen for 'L':*

```text
Size: L
L first sold at position 1 and sold 2 times
```

```text
 1  sold = ("M", "L", "M", "S", "M", "L")
 2  k = input("Size: ")
 3  if k in sold:
 4      print(k, "first sold at position", sold.index(k), "and sold", sold.count(k), "times")
 5  else:
 6      print(k, "was not sold")
```

*The screen for 'XL':*

```text
Size: XL
XL was not sold
```

## Common mistakes: The shape errors: what the brackets give a function

Some functions take **two values**, others **one sequence**. The brackets decide which one is given. `divmod(29, 6)` gives two numbers; `divmod((29, 6))` gives one tuple, and `divmod()` needs two. `max()` accepts both shapes: several values, or one sequence. `len()` and `sum()` need one sequence. And `max()` of a record that mixes a name and numbers has to compare a string with a number, which Python cannot do.

| Expression | Python gives |
|---|---|
| `divmod(29, 6)` | `(4, 5)` |
| `divmod((29, 6))` | error: `TypeError: divmod expected 2 arguments, got 1` |
| `max(101, 85)` | `101` |
| `max((101, "Aman", 85))` | error: `TypeError: '>' not supported between instances of 'str' and 'int'` |
| `len((1, 2))` | `2` |
| `len(1, 2)` | error: `TypeError: len() takes exactly one argument (2 given)` |
| `sum((1, 2))` | `3` |
| `sum(1, 2)` | error: `TypeError: 'int' object is not iterable` |
| `min(())` | error: `ValueError: min() iterable argument is empty` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
