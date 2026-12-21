# Practice: the flowcharts of the programs

*Chapter 15 · Practice, all sections. Every program of Chapter 15, in the sections and in the questions, with its flowchart, the program matched to the boxes, the screen and what other inputs give.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order. A `for` over `range()` is drawn in its `while` form (Chapter 10). When a program stops with an error, the orange path ends at the box whose line Python could not carry out.

## The programs of the sections

**Sections 15.1 and 15.5 to 15.9.** Their programs are drawn on the page of their section; each link opens the flowchart.

| Program | Where in the book |
|---|---|
| [Searching a list of pairs (15.1)](more-15-1-why-a-dictionary.md#searched) | Section 15.1 |
| [A size name with `if`–`elif` (15.1)](more-15-1-why-a-dictionary.md#with-elif) | Section 15.1 |
| [A size name with a dictionary (15.1)](more-15-1-why-a-dictionary.md#with-dict) | Section 15.1 |
| [Finding a key from a value (15.5)](more-15-5-traversing.md#reverse) | Section 15.5 |
| [Removing the cheap items: the cure (15.5)](more-15-5-traversing.md#cure) | Section 15.5 |
| [The dearest item (15.6)](more-15-6-functions.md#dearest) | Section 15.6 |
| [Sale prices on a copy (15.7)](more-15-7-copying.md#sale) | Section 15.7 |
| [The names of the students above 75 (15.8)](more-15-8-records.md#records) | Section 15.8 |
| [Count each character (15.9, `count.py`)](more-15-9-programs.md#count) | Section 15.9 |
| [Count each character with `get()` (15.9, `count2.py`)](more-15-9-programs.md#count2) | Section 15.9 |
| [Employees and their salaries (15.9, `salaries.py`)](more-15-9-programs.md#salaries) | Section 15.9 |
| [Students with marks above 75 (15.9, `above75.py`)](more-15-9-programs.md#above75) | Section 15.9 |
| [The size sold most (15.9, `mode.py`)](more-15-9-programs.md#mode) | Section 15.9 |
| [A number in words (15.9, `words.py`)](more-15-9-programs.md#words) | Section 15.9 |

**The short programs of 15.1 to 15.6.** These programs show one idea each, line after line, mostly without a loop or a decision, so most flowcharts are one straight column; some stop with the error the section is about.

| Program | Where in the book |
|---|---|
| [Looked up (15.1)](#d-looked-up) | Section 15.1 |
| [Making dictionaries (15.2)](#d-making) | Section 15.2 |
| [Values of any type (15.2)](#d-values-any) | Section 15.2 |
| [A tuple key (15.2)](#d-tuple-key) | Section 15.2 |
| [A list key (15.2)](#d-list-key) | Section 15.2 |
| [Reading (15.3)](#d-reading) | Section 15.3 |
| [A missing key (15.3)](#d-missing-key) | Section 15.3 |
| [Add and modify (15.4)](#d-add-modify) | Section 15.4 |
| [update() (15.4)](#d-update) | Section 15.4 |
| [setdefault() (15.4)](#d-setdefault) | Section 15.4 |
| [Removing (15.4)](#d-removing) | Section 15.4 |
| [pop() a missing key (15.4)](#d-pop-missing) | Section 15.4 |
| [popitem() when empty (15.4)](#d-popitem-empty) | Section 15.4 |
| [del of the whole dictionary (15.4)](#d-del-whole) | Section 15.4 |
| [Three loops (15.5)](#d-three-loops) | Section 15.5 |
| [The three views (15.5)](#d-three-views) | Section 15.5 |
| [A view (15.5)](#d-view) | Section 15.5 |
| [A view has no positions (15.5)](#d-view-positions) | Section 15.5 |
| [Deleting in the loop (15.5)](#d-deleting) | Section 15.5 |
| [Keys and values (15.6)](#d-keys-values) | Section 15.6 |
| [Keys as numbers (15.6)](#d-keys-numbers) | Section 15.6 |

### Looked up (15.1) {#d-looked-up}

*Section 15.1.* The program *Looked up*, as printed in section 15.1.

![Flowchart of Looked up (15.1): its path in orange](../../assets/images/ch15/c15-web-d-looked-up-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499,
 2            "Jeans": 1299,
 3            "Cap": 299, "Socks": 149}
 4  print(prices["Cap"])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1–3: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Print prices["Cap"] | 4: `print(prices["Cap"])` |

*The screen:*

```text
299
```

### Making dictionaries (15.2) {#d-making}

*Section 15.2.* The program *Making dictionaries*, as printed in section 15.2.

![Flowchart of Making dictionaries (15.2): its path in orange](../../assets/images/ch15/c15-web-d-making-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  empty = {}
 2  print(empty, dict())
 3  pairs = [("Cap", 299), ("Socks", 149)]
 4  print(dict(pairs))
 5  print(dict(name="Alice", sales=45))
 6  stock = dict.fromkeys(("S", "M", "L", "XL"), 0)
 7  print(stock)
 8  print(dict.fromkeys(("S", "M")))
 9  print(len(stock))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | empty = {} | 1: `empty = {}` |
| 3 | Print empty, dict() | 2: `print(empty, dict())` |
| 4 | pairs = [("Cap", 299), ("Socks", 149)] | 3: `pairs = [("Cap", 299), ("Socks", 149)]` |
| 5 | Print dict(pairs) | 4: `print(dict(pairs))` |
| 6 | Print dict(name="Alice", sales=45) | 5: `print(dict(name="Alice", sales=45))` |
| 7 | stock = dict.fromkeys(("S", "M", "L", "XL"), 0) | 6: `stock = dict.fromkeys(("S", "M", "L", "XL"), 0)` |
| 8 | Print stock | 7: `print(stock)` |
| 9 | Print dict.fromkeys(("S", "M")) | 8: `print(dict.fromkeys(("S", "M")))` |
| 10 | Print len(stock) | 9: `print(len(stock))` |

*The screen:*

```text
{} {}
{'Cap': 299, 'Socks': 149}
{'name': 'Alice', 'sales': 45}
{'S': 0, 'M': 0, 'L': 0, 'XL': 0}
{'S': None, 'M': None}
4
```

### Values of any type (15.2) {#d-values-any}

*Section 15.2.* The program *Values of any type*, as printed in section 15.2.

![Flowchart of Values of any type (15.2): its path in orange](../../assets/images/ch15/c15-web-d-values-any-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  order = {"id": 1042, "paid": True,
 2           "items": ["Cap", "Socks"]}
 3  print(order["items"])
 4  print(order["items"][1])
 5  print(len(order))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | order = {"id": 1042, "paid": True, "items": ["Cap", "Socks"]} | 1–2: `order = {"id": 1042, "paid": True, "items": ["Cap", "Socks"]}` |
| 3 | Print order["items"] | 3: `print(order["items"])` |
| 4 | Print order["items"][1] | 4: `print(order["items"][1])` |
| 5 | Print len(order) | 5: `print(len(order))` |

*The screen:*

```text
['Cap', 'Socks']
Socks
3
```

### A tuple key (15.2) {#d-tuple-key}

*Section 15.2.* The program *A tuple key*, as printed in section 15.2.

![Flowchart of A tuple key (15.2): its path in orange](../../assets/images/ch15/c15-web-d-tuple-key-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  stock = {("T-shirt", "M"): 12,
 2           ("T-shirt", "L"): 9,
 3           ("Jeans", "M"): 5}
 4  print(stock[("Jeans", "M")])
 5  print(stock["T-shirt", "L"])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | stock = {("T-shirt", "M"): 12, ("T-shirt", "L"): 9, ("Jeans", "M"): 5} | 1–3: `stock = {("T-shirt", "M"): 12, ("T-shirt", "L"): 9, ("Jeans", "M"): 5}` |
| 3 | Print stock["Jeans", "M"] | 4: `print(stock[("Jeans", "M")])` |
| 4 | Print stock["T-shirt", "L"] | 5: `print(stock["T-shirt", "L"])` |

*The screen:*

```text
5
9
```

### A list key (15.2) {#d-list-key}

*Section 15.2.* The program *A list key*, as printed in section 15.2.

![Flowchart of A list key (15.2): its path in orange](../../assets/images/ch15/c15-web-d-list-key-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 2: Python cannot carry out that line and stops with `TypeError: unhashable type: 'list'`.*

```text
 1  bad = {["Jeans", "M"]: 5}
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | bad = {["Jeans", "M"]: 5} | 1: `bad = {["Jeans", "M"]: 5}` |

*The screen:*

```text
TypeError: unhashable type: 'list'
```

### Reading (15.3) {#d-reading}

*Section 15.3.* The program *Reading*, as printed in section 15.3.

![Flowchart of Reading (15.3): its path in orange](../../assets/images/ch15/c15-web-d-reading-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  print(prices["Jeans"])
 4  print("Cap" in prices)
 5  print(299 in prices)
 6  print(299 in prices.values())
 7  print("Hat" not in prices)
 8  print(prices.get("Cap"))
 9  print(prices.get("Hat"))
10  print(prices.get("Hat", 0))
11  print(len(prices))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Print prices["Jeans"] | 3: `print(prices["Jeans"])` |
| 4 | Print "Cap" in prices | 4: `print("Cap" in prices)` |
| 5 | Print 299 in prices | 5: `print(299 in prices)` |
| 6 | Print 299 in prices.values() | 6: `print(299 in prices.values())` |
| 7 | Print "Hat" not in prices | 7: `print("Hat" not in prices)` |
| 8 | Print prices.get("Cap") | 8: `print(prices.get("Cap"))` |
| 9 | Print prices.get("Hat") | 9: `print(prices.get("Hat"))` |
| 10 | Print prices.get("Hat", 0) | 10: `print(prices.get("Hat", 0))` |
| 11 | Print len(prices) | 11: `print(len(prices))` |

*The screen:*

```text
1299
True
False
True
True
299
None
0
4
```

### A missing key (15.3) {#d-missing-key}

*Section 15.3.* The program *A missing key*, as printed in section 15.3.

![Flowchart of A missing key (15.3): its path in orange](../../assets/images/ch15/c15-web-d-missing-key-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `KeyError: 'Hat'`.*

```text
 1  prices = {"Cap": 299, "Socks": 149}
 2  print(prices["Hat"])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299, "Socks": 149} | 1: `prices = {"Cap": 299, "Socks": 149}` |
| 3 | Print prices["Hat"] | 2: `print(prices["Hat"])` |

*The screen:*

```text
KeyError: 'Hat'
```

### Add and modify (15.4) {#d-add-modify}

*Section 15.4.* The program *Add and modify*, as printed in section 15.4.

![Flowchart of Add and modify (15.4): its path in orange](../../assets/images/ch15/c15-web-d-add-modify-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499,
 2            "Jeans": 1299,
 3            "Cap": 299, "Socks": 149}
 4  prices["Wallet"] = 399
 5  prices["Cap"] = 249
 6  print(len(prices))
 7  print(prices["Cap"])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} prices["Wallet"] = 399 prices["Cap"] = 249 | 1–3: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`; 4: `prices["Wallet"] = 399`; 5: `prices["Cap"] = 249` |
| 3 | Print len(prices) | 6: `print(len(prices))` |
| 4 | Print prices["Cap"] | 7: `print(prices["Cap"])` |

*The screen:*

```text
5
249
```

### update() (15.4) {#d-update}

*Section 15.4.* The program *update()*, as printed in section 15.4.

![Flowchart of update() (15.4): its path in orange](../../assets/images/ch15/c15-web-d-update-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  new = {"Jeans": 1199, "Scarf": 349}
 4  result = prices.update(new)
 5  print(result)
 6  print(prices["Jeans"])
 7  print(prices["Scarf"])
 8  print(len(prices))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} new = {"Jeans": 1199, "Scarf": 349} result = prices.update(new) | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`; 3: `new = {"Jeans": 1199, "Scarf": 349}`; 4: `result = prices.update(new)` |
| 3 | Print result | 5: `print(result)` |
| 4 | Print prices["Jeans"] | 6: `print(prices["Jeans"])` |
| 5 | Print prices["Scarf"] | 7: `print(prices["Scarf"])` |
| 6 | Print len(prices) | 8: `print(len(prices))` |

*The screen:*

```text
None
1199
349
5
```

### setdefault() (15.4) {#d-setdefault}

*Section 15.4.* The program *setdefault()*, as printed in section 15.4.

![Flowchart of setdefault() (15.4): its path in orange](../../assets/images/ch15/c15-web-d-setdefault-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  stock = dict.fromkeys(("S", "M", "L"), 0)
 2  print(stock.setdefault("M", 7))
 3  print(stock.setdefault("XL", 7))
 4  print(stock)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | stock = dict.fromkeys(("S", "M", "L"), 0) | 1: `stock = dict.fromkeys(("S", "M", "L"), 0)` |
| 3 | Print stock.setdefault("M", 7) | 2: `print(stock.setdefault("M", 7))` |
| 4 | Print stock.setdefault("XL", 7) | 3: `print(stock.setdefault("XL", 7))` |
| 5 | Print stock | 4: `print(stock)` |

*The screen:*

```text
0
7
{'S': 0, 'M': 0, 'L': 0, 'XL': 7}
```

### Removing (15.4) {#d-removing}

*Section 15.4.* The program *Removing*, as printed in section 15.4.

![Flowchart of Removing (15.4): its path in orange](../../assets/images/ch15/c15-web-d-removing-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  del prices["Socks"]
 4  print(prices.pop("Cap"))
 5  print(prices.pop("Hat", 0))
 6  print(prices.popitem())
 7  print(prices)
 8  prices.clear()
 9  print(prices, len(prices))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} del prices["Socks"] | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}`; 3: `del prices["Socks"]` |
| 3 | Print prices.pop("Cap") | 4: `print(prices.pop("Cap"))` |
| 4 | Print prices.pop("Hat", 0) | 5: `print(prices.pop("Hat", 0))` |
| 5 | Print prices.popitem() | 6: `print(prices.popitem())` |
| 6 | Print prices | 7: `print(prices)` |
| 7 | prices.clear() | 8: `prices.clear()` |
| 8 | Print prices, len(prices) | 9: `print(prices, len(prices))` |

*The screen:*

```text
299
0
('Jeans', 1299)
{'T-shirt': 499}
{} 0
```

### pop() a missing key (15.4) {#d-pop-missing}

*Section 15.4.* The program *pop() a missing key*, as printed in section 15.4.

![Flowchart of pop() a missing key (15.4): its path in orange](../../assets/images/ch15/c15-web-d-pop-missing-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 2: Python cannot carry out that line and stops with `KeyError: 'Hat'`.*

```text
 1  prices = {"Cap": 299}
 2  prices.pop("Hat")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299} prices.pop("Hat") | 1: `prices = {"Cap": 299}`; 2: `prices.pop("Hat")` |

*The screen:*

```text
KeyError: 'Hat'
```

### popitem() when empty (15.4) {#d-popitem-empty}

*Section 15.4.* The program *popitem() when empty*, as printed in section 15.4.

![Flowchart of popitem() when empty (15.4): its path in orange](../../assets/images/ch15/c15-web-d-popitem-empty-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 2: Python cannot carry out that line and stops with `KeyError: 'popitem(): dictionary is empty'`.*

```text
 1  prices = {}
 2  prices.popitem()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {} prices.popitem() | 1: `prices = {}`; 2: `prices.popitem()` |

*The screen:*

```text
KeyError: 'popitem(): dictionary is empty'
```

### del of the whole dictionary (15.4) {#d-del-whole}

*Section 15.4.* The program *del of the whole dictionary*, as printed in section 15.4.

![Flowchart of del of the whole dictionary (15.4): its path in orange](../../assets/images/ch15/c15-web-d-del-whole-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'prices' is not defined`.*

```text
 1  prices = {"Cap": 299}
 2  del prices
 3  print(prices)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299} del prices | 1: `prices = {"Cap": 299}`; 2: `del prices` |
| 3 | Print prices | 3: `print(prices)` |

*The screen:*

```text
NameError: name 'prices' is not defined
```

### Three loops (15.5) {#d-three-loops}

*Section 15.5.* The program *Three loops*, as printed in section 15.5.

![Flowchart of Three loops (15.5): its path in orange](../../assets/images/ch15/c15-web-d-three-loops-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  for item in prices:
 4      print(item, end=" ")
 5  print()
 6  for price in prices.values():
 7      print(price, end=" ")
 8  print()
 9  for item, price in prices.items():
10      print(item, ":", price)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Take the keys of prices | 3: `for item in prices:` |
| 4 | A key left? | 3: `for item in prices:` |
| 5 | item = the next key | 3: `for item in prices:` |
| 6 | Print item, then a space | 4: `print(item, end=" ")` |
| 7 | Print: end the line | 5: `print()` |
| 8 | Take the values of prices.values() | 6: `for price in prices.values():` |
| 9 | A value left? | 6: `for price in prices.values():` |
| 10 | price = the next value | 6: `for price in prices.values():` |
| 11 | Print price, then a space | 7: `print(price, end=" ")` |
| 12 | Print: end the line | 8: `print()` |
| 13 | Take the pairs of prices.items() | 9: `for item, price in prices.items():` |
| 14 | A pair left? | 9: `for item, price in prices.items():` |
| 15 | item, price = the next pair | 9: `for item, price in prices.items():` |
| 16 | Print item, ":", price | 10: `print(item, ":", price)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
T-shirt Jeans Cap Socks 
499 1299 299 149 
T-shirt : 499
Jeans : 1299
Cap : 299
Socks : 149
```

### The three views (15.5) {#d-three-views}

*Section 15.5.* The program *The three views*, as printed in section 15.5.

![Flowchart of The three views (15.5): its path in orange](../../assets/images/ch15/c15-web-d-three-views-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  print(prices.keys())
 3  print(prices.values())
 4  print(list(prices.items())[2])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Print prices.keys() | 2: `print(prices.keys())` |
| 4 | Print prices.values() | 3: `print(prices.values())` |
| 5 | Print list(prices.items())[2] | 4: `print(list(prices.items())[2])` |

*The screen:*

```text
dict_keys(['T-shirt', 'Jeans', 'Cap', 'Socks'])
dict_values([499, 1299, 299, 149])
('Cap', 299)
```

### A view (15.5) {#d-view}

*Section 15.5.* The program *A view*, as printed in section 15.5.

![Flowchart of A view (15.5): its path in orange](../../assets/images/ch15/c15-web-d-view-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"Cap": 299, "Socks": 149}
 2  k = prices.keys()
 3  print(k)
 4  prices["Wallet"] = 399
 5  print(k)
 6  names = list(prices.keys())
 7  print(names[0], len(names))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299, "Socks": 149} k = prices.keys() | 1: `prices = {"Cap": 299, "Socks": 149}`; 2: `k = prices.keys()` |
| 3 | Print k | 3: `print(k)` |
| 4 | prices["Wallet"] = 399 | 4: `prices["Wallet"] = 399` |
| 5 | Print k | 5: `print(k)` |
| 6 | names = list(prices.keys()) | 6: `names = list(prices.keys())` |
| 7 | Print names[0], len(names) | 7: `print(names[0], len(names))` |

*The screen:*

```text
dict_keys(['Cap', 'Socks'])
dict_keys(['Cap', 'Socks', 'Wallet'])
Cap 3
```

### A view has no positions (15.5) {#d-view-positions}

*Section 15.5.* The program *A view has no positions*, as printed in section 15.5.

![Flowchart of A view has no positions (15.5): its path in orange](../../assets/images/ch15/c15-web-d-view-positions-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `TypeError: 'dict_keys' object is not subscriptable`.*

```text
 1  prices = {"Cap": 299, "Socks": 149}
 2  print(prices.keys()[0])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299, "Socks": 149} | 1: `prices = {"Cap": 299, "Socks": 149}` |
| 3 | Print prices.keys()[0] | 2: `print(prices.keys()[0])` |

*The screen:*

```text
TypeError: 'dict_keys' object is not subscriptable
```

### Deleting in the loop (15.5) {#d-deleting}

*Section 15.5.* The program *Deleting in the loop*, as printed in section 15.5.

![Flowchart of Deleting in the loop (15.5): its path in orange](../../assets/images/ch15/c15-web-d-deleting-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 4: Python cannot carry out that line and stops with `RuntimeError: dictionary changed size during iteration`.*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299,
 2            "Cap": 299, "Socks": 149}
 3  for item in prices:
 4      if prices[item] < 300:
 5          del prices[item]
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1–2: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Take the keys of prices | 3: `for item in prices:` |
| 4 | A key left? | 3: `for item in prices:` |
| 5 | item = the next key | 3: `for item in prices:` |
| 6 | prices[item] < 300? | 4: `if prices[item] < 300:` |
| 7 | del prices[item] | 5: `del prices[item]` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
RuntimeError: dictionary changed size during iteration
```

### Keys and values (15.6) {#d-keys-values}

*Section 15.6.* The program *Keys and values*, as printed in section 15.6.

![Flowchart of Keys and values (15.6): its path in orange](../../assets/images/ch15/c15-web-d-keys-values-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  print(max(prices), min(prices))
 3  print(sorted(prices))
 4  print(max(prices.values()))
 5  print(sorted(prices.values()))
 6  print(sum(prices.values()))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149} | 1: `prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}` |
| 3 | Print max(prices), min(prices) | 2: `print(max(prices), min(prices))` |
| 4 | Print sorted(prices) | 3: `print(sorted(prices))` |
| 5 | Print max(prices.values()) | 4: `print(max(prices.values()))` |
| 6 | Print sorted(prices.values()) | 5: `print(sorted(prices.values()))` |
| 7 | Print sum(prices.values()) | 6: `print(sum(prices.values()))` |

*The screen:*

```text
T-shirt Cap
['Cap', 'Jeans', 'Socks', 'T-shirt']
1299
[149, 299, 499, 1299]
2246
```

### Keys as numbers (15.6) {#d-keys-numbers}

*Section 15.6.* The program *Keys as numbers*, as printed in section 15.6.

![Flowchart of Keys as numbers (15.6): its path in orange](../../assets/images/ch15/c15-web-d-keys-numbers-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  numbers = {1: 100, 2: 200,
 2             3: 300, 4: 400}
 3  print(min(numbers), max(numbers))
 4  print(sum(numbers))
 5  print(sum(numbers.values()))
 6  print(tuple({1: "1", 2: "2"}))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | numbers = {1: 100, 2: 200, 3: 300, 4: 400} | 1–2: `numbers = {1: 100, 2: 200, 3: 300, 4: 400}` |
| 3 | Print min(numbers), max(numbers) | 3: `print(min(numbers), max(numbers))` |
| 4 | Print sum(numbers) | 4: `print(sum(numbers))` |
| 5 | Print sum(numbers.values()) | 5: `print(sum(numbers.values()))` |
| 6 | Print tuple({1: "1", 2: "2"}) | 6: `print(tuple({1: "1", 2: "2"}))` |

*The screen:*

```text
1 4
10
1000
(1, 2)
```

## The programs of the questions

Every question with a program, under the numbers of the book. In the book their tag line says "flowchart online" where the question asks you to write a program. The other questions ask for a value or an explanation (such as `len(d)` or "what is a key-value pair?"); they have no program to draw. **Q16** prints a program with three errors, one of them a missing colon, so Python cannot run it at all: its **corrected** program is drawn.

| Question | Where in the book |
|---|---|
| [Q6: add, pop() and in](#q6) | Questions with answers |
| [Q7: update() and a loop over items()](#q7) | Questions with answers |
| [Q8: == and in](#q8) | Questions with answers |
| [Q9: two names, update() and pop()](#q9) | Questions with answers |
| [Q10: 1, "1" and 1.0 as keys](#q10) | Questions with answers |
| [Q11: keys(), values(), items() and get()](#q11) | Questions with answers |
| [Q12: get(), in and del on the branches](#q12) | Questions with answers |
| [Q15: a key without quotes, with the error](#q15) | Questions with answers |
| [Q16: each key with its value, corrected](#q16) | Questions with answers |
| [Q17: the students below 33](#q17) | Questions with answers |
| [Q18: the frequency of each word](#q18) | Questions with answers |
| [Q21: the minimum, maximum and sum of the keys](#q21) | Questions with answers |
| [Q22: a staff login check](#q22) | Questions with answers |
| [Q23: the total of two weeks](#q23) | Questions with answers |
| [Q24: states and capitals, with a search](#q24) | Questions with answers |
| [Q25: a menu of customers' phone numbers](#q25) | Questions with answers |

### Q6: add, pop() and in {#q6}

*Q6 [2].* Predict the output.

![Flowchart of Q6: add, pop() and in: its path in orange](../../assets/images/ch15/c15-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  kit = {"pen": 20, "pencil": 5,
 2         "eraser": 3}
 3  kit["ruler"] = 15
 4  print(kit.pop("pencil"))
 5  print(kit)
 6  print(len(kit), "pen" in kit)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | kit = {"pen": 20, "pencil": 5, "eraser": 3} kit["ruler"] = 15 | 1–2: `kit = {"pen": 20, "pencil": 5, "eraser": 3}`; 3: `kit["ruler"] = 15` |
| 3 | Print kit.pop("pencil") | 4: `print(kit.pop("pencil"))` |
| 4 | Print kit | 5: `print(kit)` |
| 5 | Print len(kit), "pen" in kit | 6: `print(len(kit), "pen" in kit)` |

*The screen:*

```text
5
{'pen': 20, 'eraser': 3, 'ruler': 15}
3 True
```

**Answer.** A program without a loop or a decision is one straight column. Box 2 adds `"ruler"` at the end; `pop("pencil")` removes that pair and gives back its value, 5. Three pairs remain, and `"pen"` is a key.

### Q7: update() and a loop over items() {#q7}

*Q7 [2].* Predict the output.

![Flowchart of Q7: update() and a loop over items(): its path in orange](../../assets/images/ch15/c15-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  d1 = {"a": 1, "b": 2}
 2  d2 = {"b": 5, "c": 7}
 3  d1.update(d2)
 4  print(d1)
 5  for k, v in d1.items():
 6      print(k, v * 2)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | d1 = {"a": 1, "b": 2} d2 = {"b": 5, "c": 7} d1.update(d2) | 1: `d1 = {"a": 1, "b": 2}`; 2: `d2 = {"b": 5, "c": 7}`; 3: `d1.update(d2)` |
| 3 | Print d1 | 4: `print(d1)` |
| 4 | Take the pairs of d1.items() | 5: `for k, v in d1.items():` |
| 5 | A pair left? | 5: `for k, v in d1.items():` |
| 6 | k, v = the next pair | 5: `for k, v in d1.items():` |
| 7 | Print k, v × 2 | 6: `print(k, v * 2)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'a': 1, 'b': 5, 'c': 7}
a 2
b 10
c 14
```

**Answer.** `update()` changes `"b"` to 5 and adds `"c"`. The loop takes the pairs of `d1.items()`; box 6 unpacks each pair into `k` and `v`, and box 7 prints the key with its value doubled.

### Q8: == and in {#q8}

*Q8 [2].* Predict the output.

![Flowchart of Q8: == and in: its path in orange](../../assets/images/ch15/c15-web-q8-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  d1 = {"Cap": 299, "Socks": 149}
 2  d2 = {"Socks": 149, "Cap": 299}
 3  d3 = {"Cap": 249, "Socks": 149}
 4  print(d1 == d2, d1 == d3)
 5  print("Cap" in d3, 249 in d3)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | d1 = {"Cap": 299, "Socks": 149} d2 = {"Socks": 149, "Cap": 299} d3 = {"Cap": 249, "Socks": 149} | 1: `d1 = {"Cap": 299, "Socks": 149}`; 2: `d2 = {"Socks": 149, "Cap": 299}`; 3: `d3 = {"Cap": 249, "Socks": 149}` |
| 3 | Print d1 == d2, d1 == d3 | 4: `print(d1 == d2, d1 == d3)` |
| 4 | Print "Cap" in d3, 249 in d3 | 5: `print("Cap" in d3, 249 in d3)` |

*The screen:*

```text
True False
True False
```

**Answer.** `d1` and `d2` hold the same pairs, so they are equal, though the order differs; `d3` has another price for `"Cap"`. `in` tests the keys, so `249 in d3` is `False`.

### Q9: two names, update() and pop() {#q9}

*Q9 [3].* Predict the output.

![Flowchart of Q9: two names, update() and pop(): its path in orange](../../assets/images/ch15/c15-web-q9-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  d1 = {1: "one", 2: "two",
 2        3: "three", 4: "four"}
 3  d2 = {5: "five", 6: "six"}
 4  d3 = d1
 5  d1.update(d2)
 6  print(d1.pop(4))
 7  print(d3)
 8  print(d1 == d3, len(d3))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | d1 = {1: "one", 2: "two", 3: "three", 4: "four"} d2 = {5: "five", 6: "six"} d3 = d1 | 1–2: `d1 = {1: "one", 2: "two", 3: "three", 4: "four"}`; 3: `d2 = {5: "five", 6: "six"}`; 4: `d3 = d1` |
| 3 | d1.update(d2) | 5: `d1.update(d2)` |
| 4 | Print d1.pop(4) | 6: `print(d1.pop(4))` |
| 5 | Print d3 | 7: `print(d3)` |
| 6 | Print d1 == d3, len(d3) | 8: `print(d1 == d3, len(d3))` |

*The screen:*

```text
four
{1: 'one', 2: 'two', 3: 'three', 5: 'five', 6: 'six'}
True 5
```

**Answer.** Line 4 gives the one dictionary a second name, `d3`, so every change through `d1` shows through `d3` (section 15.7). Line 5 adds 5 and 6; line 6 removes 4 and prints its value. `d1` and `d3` are the same dictionary, so they are equal: five pairs.

### Q10: 1, "1" and 1.0 as keys {#q10}

*Q10 [2].* Predict the output, and justify it.

![Flowchart of Q10: 1, "1" and 1.0 as keys: its path in orange](../../assets/images/ch15/c15-web-q10-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  my_dict = {}
 2  my_dict[1] = 1
 3  my_dict["1"] = 2
 4  my_dict[1.0] = 4
 5  print(my_dict)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | my_dict = {} my_dict[1] = 1 my_dict["1"] = 2 | 1: `my_dict = {}`; 2: `my_dict[1] = 1`; 3: `my_dict["1"] = 2` |
| 3 | my_dict[1.0] = 4 | 4: `my_dict[1.0] = 4` |
| 4 | Print my_dict | 5: `print(my_dict)` |

*The screen:*

```text
{1: 4, '1': 2}
```

**Answer.** `1` and `1.0` are equal (`1 == 1.0` is `True`), so line 4 does not add a key: it changes the value of the key `1` to 4, and the key keeps its first form, `1`. `"1"` is a string, a different key.

### Q11: keys(), values(), items() and get() {#q11}

*Q11 [3].* A store keeps the item on each shelf in `shelf = {1: "Caps", 3: "Socks", 5: "Belts", 7: "Scarves", 9: "Wallets"}`. Predict the output.

![Flowchart of Q11: keys(), values(), items() and get(): its path in orange](../../assets/images/ch15/c15-web-q11-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  shelf = {1: "Caps", 3: "Socks", 5: "Belts", 7: "Scarves", 9: "Wallets"}
 2  print(shelf.keys())
 3  print(shelf.values())
 4  print(shelf.items())
 5  print(len(shelf), 7 in shelf, 2 in shelf)
 6  print(shelf.get(9), shelf.get(2))
 7  del shelf[9]
 8  print(shelf)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | shelf = {1: "Caps", 3: "Socks", 5: "Belts", 7: "Scarves", 9: "Wallets"} | 1: `shelf = {1: "Caps", 3: "Socks", 5: "Belts", 7: "Scarves", 9: "Wallets"}` |
| 3 | Print shelf.keys() | 2: `print(shelf.keys())` |
| 4 | Print shelf.values() | 3: `print(shelf.values())` |
| 5 | Print shelf.items() | 4: `print(shelf.items())` |
| 6 | Print len(shelf), 7 in shelf, 2 in shelf | 5: `print(len(shelf), 7 in shelf, 2 in shelf)` |
| 7 | Print shelf.get(9), shelf.get(2) | 6: `print(shelf.get(9), shelf.get(2))` |
| 8 | del shelf[9] | 7: `del shelf[9]` |
| 9 | Print shelf | 8: `print(shelf)` |

*The screen:*

```text
dict_keys([1, 3, 5, 7, 9])
dict_values(['Caps', 'Socks', 'Belts', 'Scarves', 'Wallets'])
dict_items([(1, 'Caps'), (3, 'Socks'), (5, 'Belts'), (7, 'Scarves'), (9, 'Wallets')])
5 True False
Wallets None
{1: 'Caps', 3: 'Socks', 5: 'Belts', 7: 'Scarves'}
```

**Answer.** Lines 2 to 4 print the three views, each with its name (`dict_keys`, `dict_values`, `dict_items`). Line 5: five pairs; 7 is a key, 2 is not. Line 6: `get()` gives `None` for the missing key 2, not an error. Line 7 removes the shelf 9.

### Q12: get(), in and del on the branches {#q12}

*Q12 [3].* The store's main branch in each state is kept in `city = {"Kerala": "Kochi", "Bihar": "Patna", "Punjab": "Ludhiana", "Assam": "Guwahati"}`. Predict the output.

![Flowchart of Q12: get(), in and del on the branches: its path in orange](../../assets/images/ch15/c15-web-q12-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  city = {"Kerala": "Kochi", "Bihar": "Patna",
 2          "Punjab": "Ludhiana", "Assam": "Guwahati"}
 3  print(city.get("Bihar"), city.get("Goa"))
 4  print(list(city.values()))
 5  print(len(city), "Punjab" in city)
 6  print("Patna" in city)
 7  city["Goa"] = "Panaji"
 8  del city["Kerala"]
 9  print(list(city))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | city = {"Kerala": "Kochi", "Bihar": "Patna", "Punjab": "Ludhiana", "Assam": "Guwahati"} | 1–2: `city = {"Kerala": "Kochi", "Bihar": "Patna", "Punjab": "Ludhiana", "Assam": "Guwahati"}` |
| 3 | Print city.get("Bihar"), city.get("Goa") | 3: `print(city.get("Bihar"), city.get("Goa"))` |
| 4 | Print list(city.values()) | 4: `print(list(city.values()))` |
| 5 | Print len(city), "Punjab" in city | 5: `print(len(city), "Punjab" in city)` |
| 6 | Print "Patna" in city | 6: `print("Patna" in city)` |
| 7 | city["Goa"] = "Panaji" del city["Kerala"] | 7: `city["Goa"] = "Panaji"`; 8: `del city["Kerala"]` |
| 8 | Print list(city) | 9: `print(list(city))` |

*The screen:*

```text
Patna None
['Kochi', 'Patna', 'Ludhiana', 'Guwahati']
4 True
False
['Bihar', 'Punjab', 'Assam', 'Goa']
```

**Answer.** Line 3: `"Goa"` is not yet a key, so `get()` gives `None`. Line 6: `in` tests the keys, and `"Patna"` is a value, so `False`. Lines 7 and 8 add Goa at the end and remove Kerala, so line 9 prints the keys in their new order.

### Q15: a key without quotes, with the error {#q15}

*Q15 [2].* The program below should print the price of the socks, but stops with an error. Find it and correct it.

![Flowchart of Q15: a key without quotes, with the error: its path in orange](../../assets/images/ch15/c15-web-q15-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'Socks' is not defined`.*

```text
 1  prices = {"Cap": 299, "Socks": 149}
 2  print(prices[Socks])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299, "Socks": 149} | 1: `prices = {"Cap": 299, "Socks": 149}` |
| 3 | Print prices[Socks] | 2: `print(prices[Socks])` |

*The screen:*

```text
NameError: name 'Socks' is not defined
```

**Answer.** The orange path ends at box 3: without quotes, `Socks` is a name, and no name `Socks` exists. A string key needs its quotes: `print(prices["Socks"])` prints 149.

### Q16: each key with its value, corrected {#q16}

*Q16 [3].* The program below should print each key of `student` with its value, but it has three errors. Find them and write the program correctly.

![Flowchart of Q16: each key with its value, corrected: its path in orange](../../assets/images/ch15/c15-web-q16-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  student = {"Name": "Aman", "Class": 7}
 2  A = student.keys()
 3  for k in A:
 4      print(k, student[k])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | student = {"Name": "Aman", "Class": 7} A = student.keys() | 1: `student = {"Name": "Aman", "Class": 7}`; 2: `A = student.keys()` |
| 3 | Take the items of A | 3: `for k in A:` |
| 4 | An item left? | 3: `for k in A:` |
| 5 | k = the next item | 3: `for k in A:` |
| 6 | Print k, student[k] | 4: `print(k, student[k])` |

*The screen:*

```text
Name Aman
Class 7
```

**Answer.** (1) Line 2: a method is written after the dictionary and a dot, `student.keys()`; `keys.student()` looks for a name `keys`. (2) Line 3: the `for` line ends with a colon. (3) Line 4: a value is read with square brackets, `student[k]`; round brackets would call the dictionary as if it were a function, a `TypeError`.

### Q17: the students below 33 {#q17}

*Q17 [3].* The dictionary `result = {"Aman": 45, "Geet": 28, "Riya": 67, "Kabir": 31}` holds marks out of 100. Write a program that prints the names of the students with marks less than 33.

![Flowchart of Q17: the students below 33: its path in orange](../../assets/images/ch15/c15-web-q17-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  result = {"Aman": 45, "Geet": 28,
 2            "Riya": 67, "Kabir": 31}
 3  for name in result:
 4      if result[name] < 33:
 5          print(name)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | result = {"Aman": 45, "Geet": 28, "Riya": 67, "Kabir": 31} | 1–2: `result = {"Aman": 45, "Geet": 28, "Riya": 67, "Kabir": 31}` |
| 3 | Take the keys of result | 3: `for name in result:` |
| 4 | A key left? | 3: `for name in result:` |
| 5 | name = the next key | 3: `for name in result:` |
| 6 | result[name] < 33? | 4: `if result[name] < 33:` |
| 7 | Print name | 5: `print(name)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
Geet
Kabir
```

**Answer.** The loop gives each key, a name; the test reads its marks. Geet (28) and Kabir (31) are below 33.

### Q18: the frequency of each word {#q18}

*Q18 [3].* Write a program that counts the frequency of each word in the sentence `"Python is fun and Python is easy"` using a dictionary, and prints the dictionary.

![Flowchart of Q18: the frequency of each word: its path in orange](../../assets/images/ch15/c15-web-q18-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sentence = "Python is fun and Python is easy"
 2  freq = {}
 3  for word in sentence.split():
 4      freq[word] = freq.get(word, 0) + 1
 5  print(freq)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sentence = "Python is fun and Python is easy" freq = {} | 1: `sentence = "Python is fun and Python is easy"`; 2: `freq = {}` |
| 3 | Take the items of sentence.split() | 3: `for word in sentence.split():` |
| 4 | An item left? | 3: `for word in sentence.split():` |
| 5 | word = the next item | 3: `for word in sentence.split():` |
| 6 | freq[word] = freq.get(word, 0) + 1 | 4: `freq[word] = freq.get(word, 0) + 1` |
| 7 | Print freq | 5: `print(freq)` |

*The screen:*

```text
{'Python': 2, 'is': 2, 'fun': 1, 'and': 1, 'easy': 1}
```

**Answer.** `split()` (Chapter 13) gives the list of words; each word is counted as Program 1 counts characters: `freq.get(word, 0)` is the count so far, or 0 for a new word.

### Q21: the minimum, maximum and sum of the keys {#q21}

*Q21 [3].* Write a program that prints the minimum, the maximum and the sum of the **keys** of the dictionary `numbers = {1: 100, 2: 200, 3: 300, 4: 400}`, and then the sum of its values.

![Flowchart of Q21: the minimum, maximum and sum of the keys: its path in orange](../../assets/images/ch15/c15-web-q21-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  numbers = {1: 100, 2: 200, 3: 300, 4: 400}
 2  print("Minimum key:", min(numbers))
 3  print("Maximum key:", max(numbers))
 4  print("Sum of keys:", sum(numbers))
 5  print("Sum of values:", sum(numbers.values()))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | numbers = {1: 100, 2: 200, 3: 300, 4: 400} | 1: `numbers = {1: 100, 2: 200, 3: 300, 4: 400}` |
| 3 | Print "Minimum key:", min(numbers) | 2: `print("Minimum key:", min(numbers))` |
| 4 | Print "Maximum key:", max(numbers) | 3: `print("Maximum key:", max(numbers))` |
| 5 | Print "Sum of keys:", sum(numbers) | 4: `print("Sum of keys:", sum(numbers))` |
| 6 | Print "Sum of values:", sum(numbers.values()) | 5: `print("Sum of values:", sum(numbers.values()))` |

*The screen:*

```text
Minimum key: 1
Maximum key: 4
Sum of keys: 10
Sum of values: 1000
```

**Answer.** `min()`, `max()` and `sum()` all work on the keys (section 15.6); for the values, give them `numbers.values()`.

### Q22: a staff login check {#q22}

*Q22 [4].* The store's app keeps each member of staff's user name and PIN in the dictionary `users = {"alice": "4821", "bob": "7365", "carol": "1094"}`. Write a program that reads a user name and a PIN and prints "Not a valid user" if the user name is not in `users`, "Wrong PIN" if the PIN does not match, and "Logged in" otherwise.

![Flowchart of Q22: a staff login check: the path of "bob", "1234" in orange](../../assets/images/ch15/c15-web-q22-path.png){ width="480" }

*The orange path is the run with the input "bob", "1234".*

```text
 1  users = {"alice": "4821", "bob": "7365",
 2           "carol": "1094"}
 3  user = input("User name: ")
 4  pin = input("PIN: ")
 5  if user not in users:
 6      print("Not a valid user")
 7  elif users[user] != pin:
 8      print("Wrong PIN")
 9  else:
10      print("Logged in")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | users = {"alice": "4821", "bob": "7365", "carol": "1094"} | 1–2: `users = {"alice": "4821", "bob": "7365", "carol": "1094"}` |
| 3 | Input user, pin | 3: `user = input("User name: ")`; 4: `pin = input("PIN: ")` |
| 4 | user not in users? | 5: `if user not in users:` |
| 5 | Print "Not a valid user" | 6: `print("Not a valid user")` |
| 6 | users[user] ≠ pin? | 7: `elif users[user] != pin:` |
| 7 | Print "Wrong PIN" | 8: `print("Wrong PIN")` |
| 8 | Print "Logged in" | 10: `print("Logged in")` |

*The screen for "bob", "1234":*

```text
User name: bob
PIN: 1234
Wrong PIN
```

**Answer.** The PIN is kept as a string, as `input()` gives one. The first decision tests the key, so the second never reads a missing key.

*Other inputs:* "carol", "1094" → `Logged in`; "dave", "1111" → `Not a valid user`.

### Q23: the total of two weeks {#q23}

*Q23 [4].* The items sold in two weeks are `week1 = {"Cap": 12, "Socks": 30, "Jeans": 5}` and `week2 = {"Socks": 25, "Jeans": 8, "Scarf": 6}`. Write a program that makes a third dictionary `total` with the items sold in the two weeks together, and prints it.

![Flowchart of Q23: the total of two weeks: its path in orange](../../assets/images/ch15/c15-web-q23-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  week1 = {"Cap": 12, "Socks": 30,
 2           "Jeans": 5}
 3  week2 = {"Socks": 25, "Jeans": 8,
 4           "Scarf": 6}
 5  total = week1.copy()
 6  for item, n in week2.items():
 7      total[item] = total.get(item, 0) + n
 8  print(total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | week1 = {"Cap": 12, "Socks": 30, "Jeans": 5} week2 = {"Socks": 25, "Jeans": 8, "Scarf": 6} total = week1.copy() | 1–2: `week1 = {"Cap": 12, "Socks": 30, "Jeans": 5}`; 3–4: `week2 = {"Socks": 25, "Jeans": 8, "Scarf": 6}`; 5: `total = week1.copy()` |
| 3 | Take the pairs of week2.items() | 6: `for item, n in week2.items():` |
| 4 | A pair left? | 6: `for item, n in week2.items():` |
| 5 | item, n = the next pair | 6: `for item, n in week2.items():` |
| 6 | total[item] = total.get(item, 0) + n | 7: `total[item] = total.get(item, 0) + n` |
| 7 | Print total | 8: `print(total)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'Cap': 12, 'Socks': 55, 'Jeans': 13, 'Scarf': 6}
```

**Answer.** `total` starts as a copy of `week1`, so `week1` is not changed. Each pair of `week2` is added: an item already in `total` gets the sum (Socks 30 + 25 = 55), a new item (Scarf) its own count.

### Q24: states and capitals, with a search {#q24}

*Q24 [4].* Write a program that reads the names of n states and their capitals into a dictionary, displays them as a table, and then reads a state and displays its capital, or a message if the state is not in the dictionary.

![Flowchart of Q24: states and capitals, with a search: the path of "3", "Kerala", "Thiruvananthapuram", "Assam", "Dispur", "Goa", "Panaji", "Bihar" in orange](../../assets/images/ch15/c15-web-q24-path.png){ width="480" }

*The orange path is the run with the input "3", "Kerala", "Thiruvananthapuram", "Assam", "Dispur", "Goa", "Panaji", "Bihar".*

```text
 1  n = int(input("How many states? "))
 2  capital = {}
 3  for i in range(n):
 4      state = input("State: ")
 5      capital[state] = input("Capital: ")
 6  print("State", "Capital", sep=" | ")
 7  for state, city in capital.items():
 8      print(state, city, sep=" | ")
 9  s = input("Search: ")
10  if s in capital:
11      print("Capital:", capital[s])
12  else:
13      print(s, "is not in the list")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many states? "))` |
| 3 | capital = {} | 2: `capital = {}` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input state, typed | 4: `state = input("State: ")`; 5: `capital[state] = input("Capital: ")` |
| 7 | capital[state] = typed | 5: `capital[state] = input("Capital: ")` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Print "State", "Capital" | 6: `print("State", "Capital", sep=" \| ")` |
| 10 | Take the pairs of capital.items() | 7: `for state, city in capital.items():` |
| 11 | A pair left? | 7: `for state, city in capital.items():` |
| 12 | state, city = the next pair | 7: `for state, city in capital.items():` |
| 13 | Print state, city | 8: `print(state, city, sep=" \| ")` |
| 14 | Input s | 9: `s = input("Search: ")` |
| 15 | s in capital? | 10: `if s in capital:` |
| 16 | Print "Capital:", capital[s] | 11: `print("Capital:", capital[s])` |
| 17 | Print s, "is not in the list" | 13: `print(s, "is not in the list")` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen for "3", "Kerala", "Thiruvananthapuram", "Assam", "Dispur", "Goa", "Panaji", "Bihar":*

```text
How many states? 3
State: Kerala
Capital: Thiruvananthapuram
State: Assam
Capital: Dispur
State: Goa
Capital: Panaji
State | Capital
Kerala | Thiruvananthapuram
Assam | Dispur
Goa | Panaji
Search: Bihar
Bihar is not in the list
```

**Answer.** The state is the key and the capital the value (line 5). Lines 7 and 8 show one row per pair, with `sep` putting a bar between the columns (Chapter 10). Line 10 asks `in` before line 11 reads the key, so a missing state gives the message, never a `KeyError`. For `Goa` the last line is `Capital: Panaji`. A paper may also ask for the currency of each country: the value is then a tuple, `(capital, currency)`, as in 15.8.

*Other inputs:* "2", "Bihar", "Patna", "Punjab", "Chandigarh", "Punjab" → `State | Capital` / `Bihar | Patna` / `Punjab | Chandigarh` / `Capital: Chandigarh`.

### Q25: a menu of customers' phone numbers {#q25}

*Q25 [4].* The store's app keeps its customers' phone numbers in a dictionary, the name as the key. Write a menu-driven program that can (1) add a customer, (2) find a number, (3) delete a customer, (4) show all the customers in the order of their names, and (5) exit.

![Flowchart of Q25: a menu of customers' phone numbers: the path of "1", "Riya", "90000 11111", "1", "Aman", "90000 22222", "4", "3", "Dev", "2", "Riya", "5" in orange](../../assets/images/ch15/c15-web-q25-path.png){ width="480" }

*The orange path is the run with the input "1", "Riya", "90000 11111", "1", "Aman", "90000 22222", "4", "3", "Dev", "2", "Riya", "5".*

```text
 1  contacts = {}
 2  while True:
 3      c = input("Choice (1 to 5): ")
 4      if c == "1":
 5          name = input("Name: ")
 6          contacts[name] = input("Phone: ")
 7      elif c == "2":
 8          name = input("Name: ")
 9          print(contacts.get(name, "not found"))
10      elif c == "3":
11          name = input("Name: ")
12          if name in contacts:
13              del contacts[name]
14          else:
15              print("not found")
16      elif c == "4":
17          for name in sorted(contacts):
18              print(name, contacts[name])
19      elif c == "5":
20          break
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | contacts = {} | 1: `contacts = {}` |
| 3 | Input c | 3: `c = input("Choice (1 to 5): ")` |
| 4 | c == "1"? | 4: `if c == "1":` |
| 5 | Input name, phone | 5: `name = input("Name: ")`; 6: `contacts[name] = input("Phone: ")` |
| 6 | contacts[name] = phone | 6: `contacts[name] = input("Phone: ")` |
| 7 | c == "2"? | 7: `elif c == "2":` |
| 8 | Input name | 8: `name = input("Name: ")` |
| 9 | Print contacts.get(name, "not found") | 9: `print(contacts.get(name, "not found"))` |
| 10 | c == "3"? | 10: `elif c == "3":` |
| 11 | Input name | 11: `name = input("Name: ")` |
| 12 | name in contacts? | 12: `if name in contacts:` |
| 13 | del contacts[name] | 13: `del contacts[name]` |
| 14 | Print "not found" | 15: `print("not found")` |
| 15 | c == "4"? | 16: `elif c == "4":` |
| 16 | Take the items of sorted(contacts) | 17: `for name in sorted(contacts):` |
| 17 | An item left? | 17: `for name in sorted(contacts):` |
| 18 | name = the next item | 17: `for name in sorted(contacts):` |
| 19 | Print name, contacts[name] | 18: `print(name, contacts[name])` |
| 20 | c == "5"? | 19: `elif c == "5":` |
| – | The arrow back to box 3 (no box: there is no test) | 2: `while True:` |

*The screen for "1", "Riya", "90000 11111", "1", "Aman", "90000 22222", "4", "3", "Dev", "2", "Riya", "5":*

```text
Choice (1 to 5): 1
Name: Riya
Phone: 90000 11111
Choice (1 to 5): 1
Name: Aman
Phone: 90000 22222
Choice (1 to 5): 4
Aman 90000 22222
Riya 90000 11111
Choice (1 to 5): 3
Name: Dev
not found
Choice (1 to 5): 2
Name: Riya
90000 11111
Choice (1 to 5): 5
```

**Answer.** Line 3 reads a choice; the loop runs until choice 5 reaches `break`. Choice 1 adds a pair, or changes the number of a name that is there. Choices 2 and 3 use `get()` and `in`, so a missing name never gives a `KeyError`. Choice 4 sorts the **keys**, the names.
## Summarise · Visualise · Remember

*Other inputs:* "3", "Asha", "5" → `not found`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
