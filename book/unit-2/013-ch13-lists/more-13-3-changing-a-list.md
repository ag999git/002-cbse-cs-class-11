# Online for 13.3: a list can change

*Chapter 13 · section 13.3. New values and `del` on more lists, step by step; `del` with a step and `del` of the whole name; and, sometimes asked, changing a whole slice.*

## Practice: New values, line by line

`L[i] = value` changes the item at position `i`; the list keeps its length. A position that does not exist cannot be given a value: to add an item, use `append()` or `insert()` (section 13.7).

| Line | `sizes` after it |
|---|---|
| `sizes = ["S", "M", "L"]` | `['S', 'M', 'L']` |
| `sizes[0] = "XS"` | `['XS', 'M', 'L']` |
| `sizes[-1] = "XL"` | `['XS', 'M', 'XL']` |
| `sizes[1] = sizes[1] + "+"` | `['XS', 'M+', 'XL']` |
| `sizes[3] = "XXL"` | stops: `IndexError: list assignment index out of range` |

Note the message: `IndexError: list assignment index out of range`. Reading a missing position says "list index out of range"; assigning to one says "list **assignment** index out of range".

## Practice: `del`, line by line

After each delete, the later items move one place left. `del stock[:]` removes every item: the list is still there, empty (as `clear()` does, section 13.7).

| Line | `stock` after it |
|---|---|
| `stock = [5, 0, 8, 0, 7, 3]` | `[5, 0, 8, 0, 7, 3]` |
| `del stock[0]` | `[0, 8, 0, 7, 3]` |
| `del stock[-1]` | `[0, 8, 0, 7]` |
| `del stock[1:3]` | `[0, 7]` |
| `del stock[:]` | `[]` |

## Explained: `del` with a step

*NCERT exercise 4(c), in our words.* `myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`. What is `myList` after `del myList[::2]`?

| Line | `myList` after it |
|---|---|
| `myList = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` | `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` |
| `del myList[::2]` | `[2, 4, 6, 8, 10]` |

**Answer.** `[2, 4, 6, 8, 10]`. The slice `myList[::2]` is the items at positions 0, 2, 4, 6, 8: the numbers 1, 3, 5, 7, 9. `del` removes exactly those, and the even numbers stay.

## Explained: `del` of the whole name

`del cart[0]` removes an item; `del cart` removes the **name** `cart`. After it, the name does not exist, and using it is a `NameError`, as for a name never given a value (Chapter 11).

```text
 1  cart = ["Cap"]
 2  del cart
 3  print(cart)
```

*The screen:*

```text
NameError: name 'cart' is not defined
```

`del cart[:]` and `cart.clear()` leave an empty list named `cart`; `del cart` leaves no name at all.

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

## Sometimes asked: Changing a slice

A slice can stand on the left of `=`. The items of that slice are **replaced** by the items on the right, which may be more or fewer: the list grows or shrinks. The right side must be something that can be gone through item by item, such as a list or a string.

| Line | `m` after it |
|---|---|
| `m = [10, 20, 30, 40]` | `[10, 20, 30, 40]` |
| `m[2:3] = []` | `[10, 20, 40]` |

| Line | `a` after it |
|---|---|
| `a = [1, 2, 3]` | `[1, 2, 3]` |
| `a[1:1] = [4]` | `[1, 4, 2, 3]` |

| Line | `a` after it |
|---|---|
| `a = [1, 2, 3]` | `[1, 2, 3]` |
| `a[0:2] = [7, 8, 9]` | `[7, 8, 9, 3]` |

| Line | `L` after it |
|---|---|
| `L = [1, 2]` | `[1, 2]` |
| `L[10:20] = "ab"` | `[1, 2, 'a', 'b']` |

| Line | `a` after it |
|---|---|
| `a = [1, 2, 3]` | `[1, 2, 3]` |
| `a[1:2] = 4` | stops: `TypeError: can only assign an iterable` |

Reading the tables: `m[2:3] = []` replaces one item by none, so it removes the 30 (as `del m[2]` would). `a[1:1]` is an empty slice just before position 1, so `a[1:1] = [4]` inserts 4 there and removes nothing. `a[0:2] = [7, 8, 9]` replaces two items by three. `L[10:20]` starts past the end, so the characters of `"ab"` are added at the end. `a[1:2] = 4`: a number cannot be gone through; Python 3.12 says `TypeError: can only assign an iterable`.

*A question from older school papers:* `my_lst = [3, 6, 9, 12]`, then `my_lst[2:3] = []`; what is `my_lst`? **Answer.** `[3, 6, 12]`: the item at position 2 is removed.

</div>


---

*Every output and every error message on this page was made by running Python 3.12.0.*
