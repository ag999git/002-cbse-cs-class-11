# More about lists: further study

*Chapter 13 · sections 13.6, 13.7 and 13.4. Not in the syllabus: `enumerate()` and `reversed()`, list comprehensions (with the loop each one replaces), and a list given to a function.*

## `enumerate()`: the position and the item together

`for i, item in enumerate(cart):` gives both at once, instead of `for i in range(len(cart)):` and `cart[i]`. A second argument starts the count elsewhere.

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  for i, item in enumerate(cart):
 3      print(i, item)
```

*The screen:*

```text
0 T-shirt
1 Jeans
2 Cap
```

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  for i, item in enumerate(cart, 1):
 3      print(i, item)
```

*Counting from 1:*

```text
1 T-shirt
2 Jeans
3 Cap
```

## `reversed()`: backward, without changing the list

`reversed(cart)` goes through the items from the last to the first and leaves `cart` as it was (unlike `cart.reverse()`).

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  for item in reversed(cart):
 3      print(item)
 4  print(cart)
```

*The screen:*

```text
Cap
Jeans
T-shirt
['T-shirt', 'Jeans', 'Cap']
```

## List comprehensions

A **list comprehension** builds a list in one line: the loop and the `if` of "start empty, loop, append" are written inside the brackets. Each comprehension below makes the same list as the loop beside it. This book uses loops, which the syllabus asks for; comprehensions are shown so that you can read them in other books.

| The loop | The comprehension | Gives |
|---|---|---|
| `prices = [499, 1299, 299] ⏎ new = [] ⏎ for p in prices: ⏎     new.append(p + 50)` | `new = [p + 50 for p in prices]` | `[549, 1349, 349]` |
| `change = [5, -2, 0, 7, -3] ⏎ pos = [] ⏎ for n in change: ⏎     if n > 0: ⏎         pos.append(n)` | `pos = [n for n in change if n > 0]` | `[5, 7]` |
| `words = "Fresh stock arrives".split() ⏎ lens = [] ⏎ for w in words: ⏎     lens.append(len(w))` | `lens = [len(w) for w in words]` | `[5, 5, 7]` |
| `sq = [] ⏎ for i in range(1, 6): ⏎     sq.append(i * i)` | `sq = [i * i for i in range(1, 6)]` | `[1, 4, 9, 16, 25]` |

(⏎ marks a new line of the loop.)

## A list given to a function

User-defined functions, written with `def`, are in the Class XII syllabus; this is a first look. When a list is given to a function, the function's name for it (here `L`) is **a second name for the same list**, as in section 13.4. So a change made **in place** inside the function is seen by the caller; but giving `L` a new list only moves the function's own name, and the caller's list is untouched.

```text
 1  def add_charge(L):
 2      for i in range(len(L)):
 3          L[i] = L[i] + 50
 4  
 5  def new_list(L):
 6      L = [0, 0, 0]
 7  
 8  prices = [499, 1299, 299]
 9  same = prices
10  add_charge(prices)
11  print(prices)
12  new_list(prices)
13  print(prices)
14  print(prices is same)
```

*The screen:*

```text
[549, 1349, 349]
[549, 1349, 349]
True
```

`add_charge()` changes the items through `L`: the caller sees the new prices. `new_list()` ties its own `L` to a new list, and nothing happens to `prices`. `prices is same` is still `True`: it is the same list all along.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
