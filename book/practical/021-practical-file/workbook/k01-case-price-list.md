# Program 31: Case: the price list

*The practical workbook · Chapter 21 · Program 31. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k01" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299,
          "Socks": 149, "Jacket": 2499}
```

1. Print each item with its price, one item to a line.
2. Print the number of items in the list.
3. Read the name of an item and print its price, or "Not in the list".
4. Print the costliest item and the cheapest item, with their prices.
5. Print the total price of one of each item.
6. Raise every price by 10%, rounded to whole rupees with round(), and print the new dictionary.
7. Print the names of the items that cost less than ₹500.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 5 lines, the first T-shirt 499
    2. 5
    3. Cap gives 299; cap gives Not in the list; Shoes gives Not in the list
    4. Jacket 2499 and Socks 149
    5. 4745
    6. {'T-shirt': 549, 'Jeans': 1429, 'Cap': 329, 'Socks': 164, 'Jacket': 2749}
    7. T-shirt, Cap, Socks

**Before you start.** Do the tasks one at a time, each under a comment with its number. A loop over the keys, `len()`, `in`, and `max()` with the prices compared: Chapter 15 has each of them.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k01" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
