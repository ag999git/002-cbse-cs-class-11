# Online for 13.5: operations on lists

*Chapter 13 · section 13.5. `+`, `*`, `in` and `not in` with every kind of value, and the message of each error; `+=` with a string, a range and a number; and, sometimes asked, comparing two lists.*

## Practice: Concatenation, only a list joins a list

`+` makes a **new** list: the items of the left list, then those of the right. Both sides must be lists.

| Expression | Python gives |
|---|---|
| `cart + ["Cap"]` | `['Jeans', 'Cap']` |
| `cart + ["Cap", "Belt"]` | `['Jeans', 'Cap', 'Belt']` |
| `cart + []` | `['Jeans']` |
| `cart + [["Cap"]]` | `['Jeans', ['Cap']]` |
| `cart + "Cap"` | error: `TypeError: can only concatenate list (not "str") to list` |
| `cart + ("Cap",)` | error: `TypeError: can only concatenate list (not "tuple") to list` |
| `[1] + [2] + [3]` | `[1, 2, 3]` |
| `cart + 5` | error: `TypeError: can only concatenate list (not "int") to list` |

## Practice: Repetition, a list and a whole number

The number may be on either side. 0 or a negative number gives the empty list; a float or a list is a `TypeError`.

| Expression | Python gives |
|---|---|
| `[0] * 4` | `[0, 0, 0, 0]` |
| `["S", "M"] * 3` | `['S', 'M', 'S', 'M', 'S', 'M']` |
| `[1, 2] * 0` | `[]` |
| `[1, 2] * -1` | `[]` |
| `3 * [7]` | `[7, 7, 7]` |
| `[1] * 2.5` | error: `TypeError: can't multiply sequence by non-int of type 'float'` |
| `[1] * [2]` | error: `TypeError: can't multiply sequence by non-int of type 'list'` |
| `len([[1, 2]] * 3)` | `3` |

## Practice: `in` and `not in`, whole items

`in` compares the value with each **item** using `==`. Inside a nested list, the items are the rows: a name is not an item of `marks`, but it is an item of `marks[0]`.

| Expression | Python gives |
|---|---|
| `"Cap" in cart` | `True` |
| `"cap" in cart` | `False` |
| `"Ca" in cart` | `False` |
| `["Cap"] in cart` | `False` |
| `"Riya" in marks` | `False` |
| `["Riya", 78] in marks` | `True` |
| `"Riya" in marks[0]` | `True` |
| `78 not in marks[0]` | `False` |
| `"" in cart` | `False` |

## Explained: `+=` on a list

`L += x` is the same as `L.extend(x)`: it goes through `x` item by item and adds each item, in place. So it takes a list, a string (each character) or a range (each number), but not a single number. (`L = L + x` is stricter: `x` must be a list.)

| Line | `cart` after it |
|---|---|
| `cart = ["Jeans"]` | `['Jeans']` |
| `cart += ["Cap"]` | `['Jeans', 'Cap']` |
| `cart += "Ab"` | `['Jeans', 'Cap', 'A', 'b']` |
| `cart += range(2)` | `['Jeans', 'Cap', 'A', 'b', 0, 1]` |
| `cart += 5` | stops: `TypeError: 'int' object is not iterable` |

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

## Sometimes asked: Comparing two lists

With `==`, `<` and `>`. Two lists are **equal** when they have the same items in the same order. For `<` and `>`, Python compares them **item by item from the start**, as it compares two strings character by character (section 12.5): the **first** pair of items that differ decides. If one list runs out first, with all its items equal so far, the shorter list is the smaller.

| Expression | Python gives |
|---|---|
| `[1, 2] == [1, 2]` | `True` |
| `[1, 2] == [2, 1]` | `False` |
| `[1, 2] == [1.0, 2.0]` | `True` |
| `[1, 2, 9] < [1, 3]` | `True` |
| `[1, 2] < [1, 2, 0]` | `True` |
| `[] < [0]` | `True` |
| `["Cap", 5] > ["Belt", 99]` | `True` |
| `[2] > [1, 100, 100]` | `True` |
| `[1, "a"] < [1, 2]` | error: `TypeError: '<' not supported between instances of 'str' and 'int'` |
| `[1, "a"] == [1, 2]` | `False` |

`[1, 2, 9] < [1, 3]`: the first items are equal; the second items, 2 and 3, differ, and 2 < 3 decides; the 9 is never looked at. `[1, 2] == [1.0, 2.0]` is `True`, because `1 == 1.0`. `[1, "a"] < [1, 2]` is a `TypeError`: the first different pair is a string and a number, which cannot be ordered; but `==` between them is simply `False`.

</div>


---

*Every output and every error message on this page was made by running Python 3.12.0.*
