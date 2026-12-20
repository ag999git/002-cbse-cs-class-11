# Online for 13.1: lists

*Chapter 13 · section 13.1. Why one list beats many names, items of every type, `list()` from a string and a `range()`, what a typed string gives, and when a list counts as `False`.*

## Explained: One name instead of many

The book's cart had three items. Here are two more lists of the store, and what one name with `len()` and a loop does for each, however long the list is.

```text
 1  sizes = ["S", "M", "L", "XL"]
 2  prices = [499, 1299, 299, 349, 799]
 3  print(len(sizes), len(prices))
 4  for p in prices:
 5      print(p, end=" ")
 6  print()
 7  print("Total:", sum(prices))
```

*The screen:*

```text
4 5
499 1299 299 349 799 
Total: 3245
```

With separate names, `price1` to `price5`, the total would need all five names in one long line, and a sixth price would need a new name and a changed program. The list needs no change.

## Explained: Items of any type

The items of one list may be of different types, even lists and `None`. A list inside a list counts as one item. **The order matters**: two lists with the same items in another order are not equal. And `[[]]` is not empty: it holds one item, the empty list.

| Expression | Python gives |
|---|---|
| `["Alice", 45, 48250.75, True]` | `['Alice', 45, 48250.75, True]` |
| `len(["Alice", 45, 48250.75, True])` | `4` |
| `[None, None]` | `[None, None]` |
| `["Cap", ["S", "M", "L"], 499][1]` | `['S', 'M', 'L']` |
| `len(["Cap", ["S", "M", "L"], 499])` | `3` |
| `type(["Cap", ["S", "M", "L"], 499][1])` | `<class 'list'>` |
| `[1, 2, 3] == [3, 2, 1]` | `False` |
| `len([[]])` | `1` |

## Explained: `list()` from a string and from a `range()`

`list()` goes through what it is given, one piece at a time, and makes each piece an item. A string gives its **characters**; a `range()` gives its numbers; a list gives a new list with the same items (a copy, section 13.4). A number cannot be gone through, so `list(499)` is a `TypeError`.

| Expression | Python gives |
|---|---|
| `list("Cap")` | `['C', 'a', 'p']` |
| `list("12 5")` | `['1', '2', ' ', '5']` |
| `list("")` | `[]` |
| `list(range(5))` | `[0, 1, 2, 3, 4]` |
| `list(range(2, 11, 2))` | `[2, 4, 6, 8, 10]` |
| `list(range(5, 0, -1))` | `[5, 4, 3, 2, 1]` |
| `list([4, 5])` | `[4, 5]` |
| `list()` | `[]` |
| `list(499)` | error: `TypeError: 'int' object is not iterable` |

### A typed string gives characters, not numbers

`input()` always gives a string. `list()` of it gives every character, spaces included; to get the words, use `split()` (section 13.9); to get numbers, `int()` of each word.

```text
 1  line = input("Sizes: ")
 2  print(list(line))
 3  print(line.split())
```

*The screen for 'S M L':*

```text
Sizes: S M L
['S', ' ', 'M', ' ', 'L']
['S', 'M', 'L']
```

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

## Beyond the syllabus: An empty list counts as `False`

Chapter 9 showed that `0`, `""` and `None` count as `False` in a condition. So does the **empty list**. Every other list counts as `True`, even one whose only item is 0, the empty string or the empty list: it has an item.

| Expression | Python gives |
|---|---|
| `bool([])` | `False` |
| `bool([0])` | `True` |
| `bool([[]])` | `True` |
| `bool([None])` | `True` |
| `bool([""])` | `True` |
| `len([0])` | `1` |

```text
 1  cart = []
 2  if cart:
 3      print("Items:", len(cart))
 4  else:
 5      print("The cart is empty")
```

*The screen:*

```text
The cart is empty
```

`if cart:` asks "does the cart have any item?". `if len(cart) > 0:` asks the same, in more words, and is easier to read for a beginner; both are right.

</div>

## Compare: Lists in other languages

A Java or C **array** has a fixed size, given when it is made, and one type for every item. The [Compare page](compare-lists-and-arrays.md) runs the same task in Python and Java.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
