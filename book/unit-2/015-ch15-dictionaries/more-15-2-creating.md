# Online for 15.2: creating a dictionary

*Chapter 15 · section 15.2. Every way to make a dictionary on more examples, what `dict()` refuses, why `1`, `1.0` and `True` are one key, how to test for an empty dictionary, and values of every type.*

## Explained: Every way to make a dictionary

`dict()` takes a list (or tuple) of **pairs**: anything of exactly two items is a pair, so even the two-character string `"ab"` gives the key `"a"` and the value `"b"`. `fromkeys()` takes anything that can be gone through item by item: a string gives one key per character, `range(3)` the keys 0, 1, 2.

| Expression | Python gives |
|---|---|
| `{}` | `{}` |
| `dict()` | `{}` |
| `{"S": 1, "M": 2}` | `{'S': 1, 'M': 2}` |
| `dict([("S", 1), ("M", 2)])` | `{'S': 1, 'M': 2}` |
| `dict((("S", 1), ("M", 2)))` | `{'S': 1, 'M': 2}` |
| `dict(S=1, M=2)` | `{'S': 1, 'M': 2}` |
| `dict({"S": 1})` | `{'S': 1}` |
| `dict(["ab", "cd"])` | `{'a': 'b', 'c': 'd'}` |
| `dict.fromkeys("SML", 0)` | `{'S': 0, 'M': 0, 'L': 0}` |
| `dict.fromkeys(["S", "M"])` | `{'S': None, 'M': None}` |
| `dict.fromkeys(range(3), "")` | `{0: '', 1: '', 2: ''}` |

## Explained: What `dict()` refuses

Each item given to `dict()` must be a pair. A number is not a pair; a tuple of three is one item too many. `dict()` takes at most **one** thing to go through, and the names written with `=` must be valid names, so `1=2` is refused before the program runs.

| Line | Python's message |
|---|---|
| `d = dict([1, 2])` | `TypeError: cannot convert dictionary update sequence element #0 to a sequence` |
| `d = dict([("S", 1, 2)])` | `ValueError: dictionary update sequence element #0 has length 3; 2 is required` |
| `d = dict(5)` | `TypeError: 'int' object is not iterable` |
| `d = dict("S", 1)` | `TypeError: dict expected at most 1 argument, got 2` |
| `d = {["S"]: 1}` | `TypeError: unhashable type: 'list'` |
| `d = dict(1=2)` | `SyntaxError: expression cannot contain assignment, perhaps you meant "=="?` |

## Sometimes asked: Equal keys are one key

Two keys are the **same key** when they are equal with `==`. `1`, `1.0` and `True` are equal (`True` counts as 1), so a dictionary keeps only **one** of them: the key **written first** stays, with the value **written last**. `"1"` is a string, not equal to the number 1, so it is another key.

| Expression | Python gives |
|---|---|
| `{1: "a", 1.0: "b"}` | `{1: 'b'}` |
| `{1.0: "a", 1: "b"}` | `{1.0: 'b'}` |
| `{1: "a", True: "b"}` | `{1: 'b'}` |
| `{0: "x", False: "y"}` | `{0: 'y'}` |
| `len({1: "a", 1.0: "b", True: "c"})` | `1` |
| `{"1": "a", 1: "b"}` | `{'1': 'a', 1: 'b'}` |
| `1 == 1.0 == True` | `True` |
| `"1" == 1` | `False` |

The book's **Q10** asks this about `1`, `"1"` and `1.0`. **Try the same with 0.** Predict the output, and justify it.

```text
 1  d = {0: "zero"}
 2  d[False] = "no"
 3  d[0.0] = "nothing"
 4  d["0"] = "text"
 5  print(d)
 6  print(len(d))
```

??? success "The answer (try first)"

    ```text
    {0: 'nothing', '0': 'text'}
    2
    ```

    `False == 0` and `0.0 == 0`, so lines 2 and 3 change the value of the key 0 already there, and the key stays as it was first written, `0`. Line 4 adds a **new** key, the string `"0"`. Two keys remain.

## Explained: Is the dictionary empty?

An empty dictionary counts as `False` in a condition, and every other dictionary as `True`, even one whose only value is 0: it has a pair (truth values, Chapter 9). Three tests say the same: `not d`, `len(d) == 0` and `d == {}`.

| Expression | Python gives |
|---|---|
| `bool(cart)` | `False` |
| `bool(full)` | `True` |
| `not cart` | `True` |
| `len(cart) == 0` | `True` |
| `cart == {}` | `True` |
| `cart == dict()` | `True` |
| `bool({"Cap": 0})` | `True` |
| `bool({0: 0})` | `True` |

```text
 1  cart = {}
 2  if not cart:
 3      print("Your cart is empty")
 4  cart["Cap"] = 1
 5  if cart:
 6      print(len(cart), "item in the cart")
```

*The screen:*

```text
Your cart is empty
1 item in the cart
```

## Explained: Values of every type

Only keys have rules; a value may be a number, a string, `None`, a truth value, a tuple, a list or another dictionary. A value that is a collection is read in two steps: first the key, then the position (or the key) inside the value.

| Expression | Python gives |
|---|---|
| `len(order)` | `7` |
| `type(order["price"])` | `<class 'float'>` |
| `order["sizes"][1]` | `'M'` |
| `order["items"][-1]` | `'Socks'` |
| `order["stock"]["S"]` | `3` |
| `order["gift"] is None` | `True` |
| `type(order["stock"])` | `<class 'dict'>` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
