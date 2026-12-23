# Online for 15.10: dictionary or list?

*Chapter 15 · section 15.10. The book's table with every cell run by Python, `==` on more pairs of dictionaries (two recent papers' questions answered in full), `<` and `>` refused, ordered or unordered, and ten situations to choose for.*

## Explained: The table, run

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


The table was run by Python 3.12. Before Python 3.12, `d[0:1]` stops with `TypeError: unhashable type: 'slice'` instead: older school computers and answer keys may show that form, and either is accepted.
## Practice: `==` on more pairs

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

**Question 2.** The book's **Q9** asks about two names for one dictionary. Here a copy and a second name meet. Predict the output.

```text
 1  a = {"S": 1}
 2  b = a.copy()
 3  c = a
 4  a["M"] = 2
 5  print(a == b, a == c, b != c)
 6  print(len(b), len(c))
```

??? success "The answer (try first)"

    ```text
    False True True
    1 2
    ```

    `b` is a copy made in line 2, so the pair added in line 4 is not in it: `a == b` is `False`. `c` is a second name for `a`, so it sees the new pair: `a == c` is `True`, and `b != c` is `True`.

## Explained: Ordered or unordered?

A dictionary has **no positions**: in that sense it is unordered, as the syllabus says, and `d[0]` is a key, never "the first pair". Since Python 3.7 it **keeps the order in which the pairs were added**: loops and `print()` show that order, and `popitem()` takes the newest pair. `==` ignores the order. For the assertion "(A) Items in dictionaries are unordered. (R) We may not get back the data in the order in which we entered it", the answer is (c): A is true, R is false.

**Dictionary, list or tuple?** The book's figure of section 15.10 asks two questions about the values: is each value found by a name (a dictionary), and if not, will the values change (a list) or not (a tuple)?

![Two questions about the values: found by a key? Yes: a dictionary. No: will it change? Yes: a list; No: a tuple](../../assets/images/ch15/c15-choose-v5-2.png){ width="990" }

## Practice: Dictionary or list? Ten situations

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

*Every output and every error message on this page was made by running Python 3.12.0.*
