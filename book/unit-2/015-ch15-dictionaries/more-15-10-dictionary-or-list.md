# Online for 15.10: dictionary or list?

*Chapter 15 · section 15.10. The book's table with every cell run by Python, `==` on more pairs of dictionaries (two recent papers' questions answered in full), `<` and `>` refused, ordered or unordered, and ten situations to choose for.*

## The table, run

| Expression | Python gives |
|---|---|
| `d["Cap"]` | `299` |
| `L[0]` | `299` |
| `d[0]` | error: `KeyError: 0` |
| `L[0:1]` | `[299]` |
| `d[0:1]` | error: `KeyError: slice(0, 1, None)` |
| `{"a": 1, "a": 2}` | `{'a': 2}` |
| `[1, 1]` | `[1, 1]` |
| `299 in d` | `False` |
| `299 in L` | `True` |
| `d == {"Cap": 299}` | `True` |
| `{"a": 1, "b": 2} == {"b": 2, "a": 1}` | `True` |
| `[1, 2] == [2, 1]` | `False` |

## `==` on more pairs

Two dictionaries are equal when they hold the **same pairs**; the order in which the pairs were added does not matter. `!=` is the opposite. Two questions of recent school papers, rewritten:

**Question 1.** Predict the output of the program below, and say what a last line `print(d1 > d2)` would do.

```text
 1  d1 = {"alice": 32000, "bob": 28000}
 2  d2 = {"bob": 28000, "alice": 32000}
 3  d3 = {"alice": 32000}
 4  print("alice" in d1, 32000 in d1)
 5  print(d1 == d2, d1 != d3)
 6  print(d1 == d3)
```

??? success "The answer (try first)"

    ```text
    True False
    True True
    False
    ```

    `32000 in d1` is `False`: `in` tests the keys. `d1` and `d2` hold the same two pairs, so they are equal. `print(d1 > d2)` stops with `TypeError: '>' not supported between instances of 'dict' and 'dict'`: dictionaries cannot be put in order.

**Question 2.** Predict the output.

```text
 1  d1 = {1: "Cap", 2: "Socks", 4: "Belt"}
 2  d3 = d1
 3  d1.update({5: "Scarf"})
 4  d1.pop(4)
 5  print(d1)
 6  print(d1 == d3, d1 is d3)
```

??? success "The answer (try first)"

    ```text
    {1: 'Cap', 2: 'Socks', 5: 'Scarf'}
    True True
    ```

    Line 2 does **not** copy: `d1` and `d3` are two names for one dictionary, so after any change they are still equal, and `is` is `True`. With `d3 = d1.copy()`, line 6 would print `False False`.

## Ordered or unordered?

A dictionary has **no positions**: in that sense it is unordered, as the syllabus says, and `d[0]` is a key, never "the first pair". Since Python 3.7 it **keeps the order in which the pairs were added**: loops and `print()` show that order, and `popitem()` takes the newest pair. `==` ignores the order. For the assertion "(A) Items in dictionaries are unordered. (R) We may not get back the data in the order in which we entered it", the answer is (c): A is true, R is false.

## Dictionary or list? Ten situations

Ask: is each value found by a **name** (a dictionary), or are the values kept in an **order** and reached by position (a list)?

| Situation | Choose |
|---|---|
| The price of each item, found by its name | Dictionary |
| The items in a customer's cart, in the order added | List |
| The marks of each roll number | Dictionary |
| The sizes sold today, one after another, with repeats | List |
| How many times each size was sold | Dictionary |
| The top three items, in order | List |
| The phone number of each friend | Dictionary |
| The temperature at each hour from 0 to 23 | List (the hour is the position) |
| The capital of each state | Dictionary |
| The steps of a recipe in an app | List |


---

*Every output and every error message on this page was made by running Python 3.12.7.*
