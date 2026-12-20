# Online for 13.2: positions and slices

*Chapter 13 · section 13.2. Positions both ways on three more lists, the flowcharts of checking a position, slices with every kind of start, stop and step (NCERT's too), and why lists, strings and tuples behave alike.*

## Practice: Positions both ways

`sizes = ['S', 'M', 'L', 'XL']`

| Item | `'S'` | `'M'` | `'L'` | `'XL'` |
|---|:-:|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 | 3 |
| Backward position | -4 | -3 | -2 | -1 |

`sales = [12, 7, 15, 9, 15, 4, 11]`

| Item | `12` | `7` | `15` | `9` | `15` | `4` | `11` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Backward position | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

`wish = ['Cap', 'Belt', 'Jeans']`

| Item | `'Cap'` | `'Belt'` | `'Jeans'` |
|---|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 |
| Backward position | -3 | -2 | -1 |

## Explained: Positions that work and positions that do not

A position may be any expression that gives a whole number. The positions of a list of n items are 0 to n − 1 and −1 to −n; any other whole number is an `IndexError`, and anything that is not a whole number (a float, a string) is a `TypeError`.

| Expression | Python gives |
|---|---|
| `sizes[0]` | `'S'` |
| `sizes[3]` | `'XL'` |
| `sizes[-1]` | `'XL'` |
| `sizes[-4]` | `'S'` |
| `sizes[len(sizes) - 1]` | `'XL'` |
| `sizes[1 + 1]` | `'L'` |
| `sizes[4]` | error: `IndexError: list index out of range` |
| `sizes[-5]` | error: `IndexError: list index out of range` |
| `sizes[1.0]` | error: `TypeError: list indices must be integers or slices, not float` |
| `sizes["1"]` | error: `TypeError: list indices must be integers or slices, not str` |
| `[][0]` | error: `IndexError: list index out of range` |

## Flowcharts: the two programs of this section

Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### A position that does not exist (13.2) {#position3}

*In the book: section 13.2.* Print the item at position 3 of `cart = ["T-shirt", "Jeans", "Cap"]`.

![Flowchart of A position that does not exist (13.2): its path in orange](../../assets/images/ch13/c13-web-position3-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `IndexError: list index out of range`.*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  print(cart[3])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] | 1: `cart = ["T-shirt", "Jeans", "Cap"]` |
| 3 | Print cart[3] | 2: `print(cart[3])` |

*The screen:*

```text
IndexError: list index out of range
```

**Answer.** The output box cannot be carried out: `cart` has no position 3.

### Check a position before using it (13.2, `check_position.py`) {#check-position}

*In the book: section 13.2.* Read a position and print the item of `cart = ["T-shirt", "Jeans", "Cap"]` at that position, or say that there is no item there (positions counted from the start).

![Flowchart of Check a position before using it (13.2, check_position.py): the path of "5" in orange](../../assets/images/ch13/c13-web-check-position-path.png){ width="480" }

*The orange path is the run with the input "5".*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  pos = int(input("Position: "))
 3  if 0 <= pos < len(cart):
 4      print("Item:", cart[pos])
 5  else:
 6      print("No item at position", pos)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] | 1: `cart = ["T-shirt", "Jeans", "Cap"]` |
| 3 | Input pos | 2: `pos = int(input("Position: "))` |
| 4 | 0 ≤ pos < len(cart)? | 3: `if 0 <= pos < len(cart):` |
| 5 | Print "Item:", cart[pos] | 4: `print("Item:", cart[pos])` |
| 6 | Print "No item at position", pos | 6: `print("No item at position", pos)` |

*The screen for "5":*

```text
Position: 5
No item at position 5
```

**Answer.** The decision `0 <= pos < len(cart)` lets only 0, 1 and 2 through; −1 is a real position of Python, but this program asks for positions counted from the start.

*Other inputs:* "1" → `Item: Jeans`; "-1" → `No item at position -1`; "-4" → `No item at position -4`.

## Practice: Slices on more lists

NCERT's list of colours (section 9.2.4 of its book), with every kind of slice. Read each as: start at `start`, take items **up to but not including** `stop`, moving by `step`.

`list1 = ['Red', 'Green', 'Blue', 'Cyan', 'Magenta', 'Yellow', 'Black']`

| Item | `'Red'` | `'Green'` | `'Blue'` | `'Cyan'` | `'Magenta'` | `'Yellow'` | `'Black'` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Forward position | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Backward position | -7 | -6 | -5 | -4 | -3 | -2 | -1 |

| Expression | Python gives |
|---|---|
| `list1[2:6]` | `['Blue', 'Cyan', 'Magenta', 'Yellow']` |
| `list1[2:20]` | `['Blue', 'Cyan', 'Magenta', 'Yellow', 'Black']` |
| `list1[7:2]` | `[]` |
| `list1[:5]` | `['Red', 'Green', 'Blue', 'Cyan', 'Magenta']` |
| `list1[0:6:2]` | `['Red', 'Blue', 'Magenta']` |
| `list1[-6:-2]` | `['Green', 'Blue', 'Cyan', 'Magenta']` |
| `list1[::2]` | `['Red', 'Blue', 'Magenta', 'Black']` |
| `list1[::-1]` | `['Black', 'Yellow', 'Magenta', 'Cyan', 'Blue', 'Green', 'Red']` |
| `list1[-1:-4:-1]` | `['Black', 'Yellow', 'Magenta']` |
| `list1[5:2:-1]` | `['Yellow', 'Magenta', 'Cyan']` |

`list1[2:20]`: a stop past the end is no error; the slice ends at the end. `list1[7:2]`: with a step of +1 the slice moves right, and position 2 is to the left of 7, so nothing is taken: the **empty list**, no error. With a negative step the slice moves left, so the start must be to the right of the stop (`list1[5:2:-1]`).

### A position gives an item; a slice gives a list

Even a slice of one item is a list, and a slice that takes nothing is the empty list. A slice never gives an `IndexError`.

| Expression | Python gives |
|---|---|
| `sales[3]` | `9` |
| `sales[3:4]` | `[9]` |
| `type(sales[3])` | `<class 'int'>` |
| `type(sales[3:4])` | `<class 'list'>` |
| `sales[100:]` | `[]` |
| `sales[2:2]` | `[]` |

## Explained: Negative steps on a list

With a negative step a slice moves **left**: it starts at `start` and takes every step-th item going backwards, up to but not including `stop`. Without a start it begins at the **last** item; without a stop it goes on to the **first**. The figure of section 13.2, in colour: each slice has its own colour, the boxes are the items it takes, and the dotted box is the stop, which is never taken.

![The list L of ten numbers with its forward and backward positions; under it the items taken by L[7::-2], L[8:2:-2] and L[::-2], each in its own colour, with arrows going left](../../assets/images/ch13/c13-col-negstep.png){ width="720" }

| Expression | Python gives |
|---|---|
| `L[7::-2]` | `[80, 60, 40, 20]` |
| `L[8:2:-2]` | `[90, 70, 50]` |
| `L[::-2]` | `[100, 80, 60, 40, 20]` |
| `L[::-1]` | `[100, 90, 80, 70, 60, 50, 40, 30, 20, 10]` |
| `L[2:8:-2]` | `[]` |
| `L[-1:-4:-1]` | `[100, 90, 80]` |

`L[2:8:-2]` is the empty list: moving left from position 2, position 8 is never reached. With a negative step the start must be to the right of the stop.

## Explained: Strings and lists, the same tools

Lists, strings and tuples (Chapter 14) are all **sequences**: positions, slices, `len()`, `in`, `+`, `*` and the `for` loop work on each in the same way. The differences come from what the items are: a string's items are characters, a list's items are whole values.

| Expression | Python gives |
|---|---|
| `"Cap"[0]` | `'C'` |
| `["Cap"][0]` | `'Cap'` |
| `"Cap"[1:]` | `'ap'` |
| `["C", "a", "p"][1:]` | `['a', 'p']` |
| `len("Cap")` | `3` |
| `len(["Cap"])` | `1` |
| `"a" in "Cap"` | `True` |
| `"a" in ["Cap"]` | `False` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
