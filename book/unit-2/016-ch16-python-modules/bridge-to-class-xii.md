---
syllabus: further
---

# Bridge to Class XII: a module of your own with functions

*Chapter 16 · section 16.3. Not in the Class XI syllabus: the store's `store_info.py` grown into a module with functions, as Class XII writes it; and two modules Class XII uses for files.*

## The module with two functions

In Class XI, `store_info.py` holds **values**. In Class XII, a module also holds **functions of your own**, written with `def` (define). `store_info.py`:

```text
 1  # The store's settings and its rules
 2  import math
 3  BAG_SIZE = 5
 4  DELIVERY_CHARGE = 49
 5  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299}
 6  
 7  def bags_needed(items):
 8      return math.ceil(items / BAG_SIZE)
 9  
10  def bill(item, qty):
11      return prices[item] * qty + DELIVERY_CHARGE
```

- **Line 2.** A module may import other modules.
- **Line 7.** `def bags_needed(items):` begins a function named `bags_needed`; `items` is its **parameter**, the name its argument is tied to when it is called.
- **Line 8.** `return` gives back the value of the call: the ceiling of the items divided by the bag size.
- **Lines 10 and 11.** A second function, with two parameters: the bill for `qty` items of one kind, with the delivery charge.

A program in the same folder imports the module and calls its functions with the dot, exactly as it calls `math.ceil()`:

```text
 1  import store_info
 2  print(store_info.bags_needed(23))
 3  print(store_info.bill("Cap", 2))
```

*The screen:*

```text
5
647
```

`bags_needed(23)` gives 5, as `bags.py` did; `bill("Cap", 2)` gives 299 × 2 + 49 = 647.

## Two modules Class XII uses for files

| Module | What Class XII uses it for |
|---|---|
| `pickle` | Saving Python values (lists, dictionaries) in a **binary file** and reading them back |
| `csv` | Reading and writing **CSV files**, the comma-separated tables a spreadsheet opens |

Both come with Python, like `math`: `import pickle`, `import csv`.


---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
