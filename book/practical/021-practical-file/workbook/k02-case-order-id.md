# Program 32: Case: the order ID

*The practical workbook · Chapter 21 · Program 32. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k02" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
order_id = "ORD-2026-0417-XL"
```

1. Print the length of the order ID.
2. Print the year, the characters at positions 4 to 7, with one slice.
3. Split the order ID at each "-" and print the list of parts.
4. Print the size code: the last part.
5. Count the digits in the order ID with a loop and isdigit().
6. Say whether the order ID starts with "ORD".
7. Print the order ID with every "-" replaced by "/".
8. Read another order ID and say whether it is valid: four parts, and a year of four digits.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 16
    2. 2026
    3. ['ORD', '2026', '0417', 'XL']
    4. XL
    5. 8
    6. True
    7. ORD/2026/0417/XL
    8. ORD-2027-0001-M is valid; ORD-2027-0001 is not valid; hello is not valid

**Before you start.** Every task is one or two lines on the same string: slicing, `split()`, `count()` or a loop, `startswith()`, `replace()`. Write the number of each task in a comment above its lines.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k02" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
