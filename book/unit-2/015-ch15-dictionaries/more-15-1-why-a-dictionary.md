# Online for 15.1: why a dictionary?

*Chapter 15 · section 15.1. The mapping picture in colour, a list against a dictionary on three more examples, the flowcharts of the section's three programs, and lookup times measured.*

![A list reaches an item by its position; a dictionary reaches a value by its key: Cap and Belt both lead to 299, and Hat has no arrow](../../assets/images/ch15/c15-col-mapping.png){ width="680" }

*The book's Figure in colour. On the left, the positions 0 to 4 are only the order of the boxes; on the right, each key has one arrow, two keys may share a value (299), and `"Hat"` has no arrow, so `prices["Hat"]` is a `KeyError`.*

## Practice: A list against a dictionary, on three more examples

In each example the same facts are kept twice: as a list, read by **position**, and as a dictionary, read by **key**. Look at which question each one answers easily.

### Size names

```python
names_list = ["Small", "Medium", "Large"]
names = {"S": "Small", "M": "Medium", "L": "Large"}
```

| Expression | Python gives |
|---|---|
| `names_list[2]` | `'Large'` |
| `names["L"]` | `'Large'` |
| `names["XL"]` | error: `KeyError: 'XL'` |
| `names[2]` | error: `KeyError: 2` |

The list needs the reader to remember that position 2 is the large size; the dictionary is read by the code printed on the label.

### Salaries of the staff

```python
pay_list = [32000, 28000, 30000, 26000]
pay = {"Alice": 32000, "Bob": 28000, "Carol": 30000, "Dave": 26000}
```

| Expression | Python gives |
|---|---|
| `pay_list[2]` | `30000` |
| `pay["Carol"]` | `30000` |
| `"Eve" in pay` | `False` |
| `pay_list.index(30000)` | `2` |

In the list, nothing says that position 2 is Carol's; in the dictionary her name is the key.

### PIN codes of cities

```python
pin = {"Noida": 201301, "Pune": 411001, "Kochi": 682001}
```

| Expression | Python gives |
|---|---|
| `pin["Pune"]` | `411001` |
| `len(pin)` | `3` |
| `pin["pune"]` | error: `KeyError: 'pune'` |
| `pin.get("Agra", "not listed")` | `'not listed'` |

A city is found by its name; a city that is not there can be answered without an error by `get()`.

## Explained: The flowcharts of this section's programs

Section 15.1 compares a search through a list of pairs with a lookup, and a chain of `if`–`elif` with a dictionary of size names. Drawn as flowcharts, the difference shows at once: the search and the chain have decision boxes that grow with the data; the lookup has none.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Searching a list of pairs (15.1) {#searched}

*In the book: section 15.1.* The prices are kept as a list of (item, price) tuples. Find the price of the cap by looking at the pairs one by one.

![Flowchart of Searching a list of pairs (15.1): its path in orange](../../assets/images/ch15/c15-web-searched-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  pairs = [("T-shirt", 499),
 2           ("Jeans", 1299),
 3           ("Cap", 299), ("Socks", 149)]
 4  for item, price in pairs:
 5      if item == "Cap":
 6          print(price)
 7          break
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | pairs = [("T-shirt", 499), ("Jeans", 1299), ("Cap", 299), ("Socks", 149)] | 1–3: `pairs = [("T-shirt", 499), ("Jeans", 1299), ("Cap", 299), ("Socks", 149)]` |
| 3 | Take the items of pairs | 4: `for item, price in pairs:` |
| 4 | An item left? | 4: `for item, price in pairs:` |
| 5 | item, price = the next item | 4: `for item, price in pairs:` |
| 6 | item == "Cap"? | 5: `if item == "Cap":` |
| 7 | Print price | 6: `print(price)` |

*The screen:*

```text
299
```

**Answer.** The loop looks at each pair in turn until it finds the cap; the dictionary goes straight to it.

### A size name with `if`–`elif` (15.1) {#with-elif}

*In the book: section 15.1.* The size code is `"L"`. Print the full name of the size (Small, Medium or Large) with `if` and `elif`.

![Flowchart of A size name with if–elif (15.1): its path in orange](../../assets/images/ch15/c15-web-with-elif-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  size = "L"
 2  if size == "S":
 3      print("Small")
 4  elif size == "M":
 5      print("Medium")
 6  elif size == "L":
 7      print("Large")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | size = "L" | 1: `size = "L"` |
| 3 | size == "S"? | 2: `if size == "S":` |
| 4 | Print "Small" | 3: `print("Small")` |
| 5 | size == "M"? | 4: `elif size == "M":` |
| 6 | Print "Medium" | 5: `print("Medium")` |
| 7 | size == "L"? | 6: `elif size == "L":` |
| 8 | Print "Large" | 7: `print("Large")` |

*The screen:*

```text
Large
```

**Answer.** Every new size needs one more decision box; the dictionary version needs only one more pair.

### A size name with a dictionary (15.1) {#with-dict}

*In the book: section 15.1.* The same problem with a dictionary of size names: print the full name of the size `"L"`.

![Flowchart of A size name with a dictionary (15.1): its path in orange](../../assets/images/ch15/c15-web-with-dict-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  names = {"S": "Small",
 2           "M": "Medium",
 3           "L": "Large"}
 4  size = "L"
 5  print(names[size])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | names = {"S": "Small", "M": "Medium", "L": "Large"} size = "L" | 1–3: `names = {"S": "Small", "M": "Medium", "L": "Large"}`; 4: `size = "L"` |
| 3 | Print names[size] | 5: `print(names[size])` |

*The screen:*

```text
Large
```

**Answer.** No decision at all: the key leads straight to the value.

## Beyond the syllabus: Lookup times, measured

The book says that a lookup takes about the same time in a dictionary of four pairs as in one of a million. Here it is measured. For each size n, a list of n strings `"0"`, `"1"`, … and a dictionary with the same strings as keys were made, and Python's `timeit` timed the question "is the **last** string there?" (`k in L` and `k in D`) many times; the table gives the time of one question. Measured with Python 3.12.0 on the computer that made this page; another computer gives other times, but the same pattern.

| n (items) | List: `k in L` | Dictionary: `k in D` |
|:-:|:-:|:-:|
| 10 | 457 ns | 128 ns |
| 1,000 | 29 µs | 59 ns |
| 100,000 | 2,273 µs | 50 ns |

**What the table shows.** The list looks at its items one by one, so 10,000 times as many items take thousands of times as long. The dictionary works out where the key must be and looks only there, so its time hardly changes. (1 µs, a microsecond, is a millionth of a second; 1 ns, a nanosecond, a thousandth of a microsecond.)


---

*Every output and every error message on this page was made by running Python 3.12.0.*
