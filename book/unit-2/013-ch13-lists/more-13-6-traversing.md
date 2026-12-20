# Online for 13.6: traversing a list

*Chapter 13 · section 13.6. The flowcharts of the section's programs, the removing-while-looping mistake line by line, and two right ways.*

## Explained: The removing mistake, iteration by iteration

A `for` loop over a list keeps a hidden position: 0, then 1, then 2, and so on, until the position reaches the length of the list, **as the list is now**. Removing an item moves the later ones left, under the loop's feet.

| Position the loop is at | `x` | `stock` after this iteration |
|:-:|:-:|---|
| 0 | 5 | `[5, 0, 0, 7]` |
| 1 | 0 | `[5, 0, 7]` |
| 2 | 7 | `[5, 0, 7]` |

The loop runs only three times on a list that had four items: at position 1 the first 0 is removed, the second 0 moves to position 1, and the loop goes on to position 2, the 7. Then position 3 is past the end of the three-item list, and the loop ends.

## Explained: Three right ways

**Loop over a copy.** `stock[:]` is a new list; the loop walks through the copy while `remove()` changes the original.

```text
 1  stock = [5, 0, 0, 7]
 2  for x in stock[:]:
 3      if x == 0:
 4          stock.remove(x)
 5  print(stock)
```

*The screen:*

```text
[5, 7]
```

**Build a new list of the items to keep** (start empty, loop, append; section 13.10). This never changes the list being walked through.

```text
 1  stock = [5, 0, 0, 7]
 2  kept = []
 3  for x in stock:
 4      if x != 0:
 5          kept.append(x)
 6  stock = kept
 7  print(stock)
```

*The screen:*

```text
[5, 7]
```

**Remove while there is something to remove.** `0 in stock` is asked again before each removal.

```text
 1  stock = [5, 0, 0, 7]
 2  while 0 in stock:
 3      stock.remove(0)
 4  print(stock)
```

*The screen:*

```text
[5, 7]
```

## Flowcharts: the six programs of this section

Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### By item (13.6) {#by-item}

*In the book: section 13.6.* Print each item of `cart = ["T-shirt", "Jeans", "Cap"]` on its own line.

![Flowchart of By item (13.6): its path in orange](../../assets/images/ch13/c13-web-by-item-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  for item in cart:
 3      print(item)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] | 1: `cart = ["T-shirt", "Jeans", "Cap"]` |
| 3 | Take the items of cart | 2: `for item in cart:` |
| 4 | An item left? | 2: `for item in cart:` |
| 5 | item = the next item | 2: `for item in cart:` |
| 6 | Print item | 3: `print(item)` |

*The screen:*

```text
T-shirt
Jeans
Cap
```

**Answer.** `for item in cart` is drawn as three boxes: take the items, an item left?, item = the next item.

### By position, to change items (13.6) {#by-position}

*In the book: section 13.6.* Add a delivery charge of 50 to every price in `prices = [499, 1299, 299]`, in the list itself.

![Flowchart of By position, to change items (13.6): its path in orange](../../assets/images/ch13/c13-web-by-position-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = [499, 1299, 299]
 2  for i in range(len(prices)):
 3      prices[i] = prices[i] + 50
 4  print(prices)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = [499, 1299, 299] | 1: `prices = [499, 1299, 299]` |
| 3 | i = 0 | 2: `for i in range(len(prices)):` |
| 4 | i < len(prices)? | 2: `for i in range(len(prices)):` |
| 5 | prices[i] = prices[i] + 50 | 3: `prices[i] = prices[i] + 50` |
| 6 | i = i + 1 | 2: `for i in range(len(prices)):` |
| 7 | Print prices | 4: `print(prices)` |

*The screen:*

```text
[549, 1349, 349]
```

**Answer.** `range(len(prices))` is drawn in its `while` form: `i` from 0 while `i < len(prices)`.

### With `while` (13.6) {#with-while}

*In the book: section 13.6.* Print each position of `cart` with its item, using a `while` loop.

![Flowchart of With while (13.6): its path in orange](../../assets/images/ch13/c13-web-with-while-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  cart = ["T-shirt", "Jeans", "Cap"]
 2  i = 0
 3  while i < len(cart):
 4      print(i, cart[i])
 5      i = i + 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = ["T-shirt", "Jeans", "Cap"] i = 0 | 1: `cart = ["T-shirt", "Jeans", "Cap"]`; 2: `i = 0` |
| 3 | i < len(cart)? | 3: `while i < len(cart):` |
| 4 | Print i, cart[i] | 4: `print(i, cart[i])` |
| 5 | i = i + 1 | 5: `i = i + 1` |

*The screen:*

```text
0 T-shirt
1 Jeans
2 Cap
```

**Answer.** The start, the test and the update of `i` are written by hand.

### Reading a count, then the items (13.6, `read_count.py`) {#read-count}

*In the book: section 13.6.* Read how many items there are, then read each item and keep them in a list.

![Flowchart of Reading a count, then the items (13.6, read_count.py): the path of "3", "T-shirt", "Jeans", "Cap" in orange](../../assets/images/ch13/c13-web-read-count-path.png){ width="480" }

*The orange path is the run with the input "3", "T-shirt", "Jeans", "Cap".*

```text
 1  n = int(input("How many items? "))
 2  cart = []
 3  for i in range(n):
 4      item = input("Item: ")
 5      cart.append(item)
 6  print(cart)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many items? "))` |
| 3 | cart = [] | 2: `cart = []` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input item | 4: `item = input("Item: ")` |
| 7 | cart.append(item) | 5: `cart.append(item)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Print cart | 6: `print(cart)` |

*The screen for "3", "T-shirt", "Jeans", "Cap":*

```text
How many items? 3
Item: T-shirt
Item: Jeans
Item: Cap
['T-shirt', 'Jeans', 'Cap']
```

**Answer.** Start empty, loop, append: the loop runs exactly `n` times, so a count of 0 gives the empty list.

*Other inputs:* "0" → `[]`; "1", "Belt" → `['Belt']`.

### Reading until an empty line (13.6, `read_until_empty.py`) {#read-until-empty}

*In the book: section 13.6.* Read items until the user presses Enter on an empty line, and keep them in a list.

![Flowchart of Reading until an empty line (13.6, read_until_empty.py): the path of "T-shirt", "Cap", "" in orange](../../assets/images/ch13/c13-web-read-until-empty-path.png){ width="480" }

*The orange path is the run with the input "T-shirt", "Cap", "".*

```text
 1  cart = []
 2  while True:
 3      item = input("Item (Enter ends): ")
 4      if item == "":
 5          break
 6      cart.append(item)
 7  print(cart)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | cart = [] | 1: `cart = []` |
| 3 | Input item | 3: `item = input("Item (Enter ends): ")` |
| 4 | item == ""? | 4: `if item == "":` |
| 5 | cart.append(item) | 6: `cart.append(item)` |
| 6 | Print cart | 7: `print(cart)` |
| – | The arrow back to box 3 (no box: there is no test) | 2: `while True:` |

*The screen for "T-shirt", "Cap", "":*

```text
Item (Enter ends): T-shirt
Item (Enter ends): Cap
Item (Enter ends): 
['T-shirt', 'Cap']
```

**Answer.** The arrow back (`while True`) has no test: the only way out is the `break` when an empty line is typed.

*Other inputs:* "" → `[]`.

### Removing items while looping over the same list (13.6) {#removing}

*In the book: section 13.6, the trap.* Remove every 0 from `stock = [5, 0, 0, 7]` **while looping over the same list** (the common mistake).

![Flowchart of Removing items while looping over the same list (13.6): its path in orange](../../assets/images/ch13/c13-web-removing-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  stock = [5, 0, 0, 7]
 2  for x in stock:
 3      if x == 0:
 4          stock.remove(x)
 5  print(stock)  # [5, 0, 7]
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | stock = [5, 0, 0, 7] | 1: `stock = [5, 0, 0, 7]` |
| 3 | Take the items of stock | 2: `for x in stock:` |
| 4 | An item left? | 2: `for x in stock:` |
| 5 | x = the next item | 2: `for x in stock:` |
| 6 | x == 0? | 3: `if x == 0:` |
| 7 | stock.remove(x) | 4: `stock.remove(x)` |
| 8 | Print stock | 5: `print(stock)  # [5, 0, 7]` |

*The screen:*

```text
[5, 0, 7]
```

**Answer.** The helper position goes on to the next place after each removal, but the items have moved one place left: the second 0 is never looked at.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
