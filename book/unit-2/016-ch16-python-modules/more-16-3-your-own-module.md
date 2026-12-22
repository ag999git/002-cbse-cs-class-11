# Online for 16.3: a module of your own

*Chapter 16 · section 16.3. `store_info.py` with a second program that uses it; a module runs once in each run, and once in each IDLE shell session; and the file-name trap with `random.py`, `statistics.py` and `copy.py`, each run.*

## Explained: The module and the book's program

Both files are in the same folder. `store_info.py`:

```text
 1  # The store's settings
 2  print("store_info is loading")
 3  BAG_SIZE = 5
 4  DELIVERY_CHARGE = 49
 5  prices = {"T-shirt": 499,
 6            "Jeans": 1299, "Cap": 299}
```

`bill.py`, which imports it:

```text
 1  import store_info
 2  import store_info
 3  item = "Cap"
 4  total = (store_info.prices[item]
 5           + store_info.DELIVERY_CHARGE)
 6  print(item, total)
```

*The screen:*

```text
store_info is loading
Cap 348
```

## Explained: A second program using the same module

The packing program of section 16.4 can read the bag size from the store's settings instead of writing 5 into the program. If the store changes to bags of 6, only `store_info.py` changes, and every program that imports it follows:

```text
 1  import math
 2  import store_info
 3  items = 23
 4  bags = math.ceil(items / store_info.BAG_SIZE)
 5  print("Bags:", bags)
 6  print("Delivery:", store_info.DELIVERY_CHARGE)
```

*The screen:*

```text
store_info is loading
Bags: 5
Delivery: 49
```

A program may import a module of the standard library and one of its own, in any order.

With `BAG_SIZE = 6` in `store_info.py`, the same program prints `Bags: 4` (`math.ceil(23 / 6)` is 4), without one change to the program itself.

## Explained: A module runs once in each run

However often a program imports a module, the module's code runs only the first time; after that Python finds the module already loaded and only ties the name again:

```text
 1  import store_info
 2  import store_info
 3  import store_info
 4  print(store_info.BAG_SIZE)
```

*The screen:*

```text
store_info is loading
5
```

**In the IDLE shell, a module runs once in each session.** Suppose you import `store_info` in the shell, then change `DELIVERY_CHARGE` to 59 in the file and save it, then type `import store_info` again: the shell still shows 49. The module was loaded the first time, and the second `import` does nothing. Choose **Shell → Restart Shell** (or press Ctrl+F6): the shell starts again with no modules loaded, and the next import reads the changed file. Running a program with F5 restarts the shell first, so a program run with F5 always reads the file as it is now.

## Explained: The file-name trap, three times

When Python imports a module, it looks **first in the program's own folder**. Each program below was saved under the name shown and run, so each imports itself instead of the real module.

### A file saved as `random.py`

```text
 1  import random
 2  print(random.randint(1, 6))
```

*The screen:*

```text
Traceback (most recent call last):
  File "random.py", line 1, in <module>
    import random
  File "random.py", line 2, in <module>
    print(random.randint(1, 6))
          ^^^^^^^^^^^^^^
AttributeError: partially initialized module 'random' has no attribute 'randint' (most likely due to a circular import)
```

"Partially initialized module" means that the `random` Python found is this file, still being loaded, which has no such function.

### A file saved as `statistics.py`

```text
 1  import statistics
 2  print(statistics.mean([2, 4]))
```

*The screen:*

```text
Traceback (most recent call last):
  File "statistics.py", line 1, in <module>
    import statistics
  File "statistics.py", line 2, in <module>
    print(statistics.mean([2, 4]))
          ^^^^^^^^^^^^^^^
AttributeError: partially initialized module 'statistics' has no attribute 'mean' (most likely due to a circular import)
```

"Partially initialized module" means that the `statistics` Python found is this file, still being loaded, which has no such function.

### A file saved as `copy.py`

```text
 1  import copy
 2  cart = ["Cap"]
 3  print(copy.copy(cart))
```

*The screen:*

```text
Traceback (most recent call last):
  File "copy.py", line 1, in <module>
    import copy
  File "copy.py", line 3, in <module>
    print(copy.copy(cart))
          ^^^^^^^^^^^^^^^
TypeError: 'module' object is not callable
```

This message is different, but the cause is the same. Inside the file, `import copy` ties the name `copy` to the file itself, so `copy.copy` is again the file, a module, and a module cannot be called like a function. The fix is the same: rename the file.

**The cure** is to rename the file (`dice.py`, `average.py`, `cart_copy.py`) and to delete any file `random.pyc` or folder `__pycache__` that the failed run left beside it. Names to avoid for your own files: `math.py`, `random.py`, `statistics.py`, `copy.py`, `string.py`, and the name of any module you import.


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
