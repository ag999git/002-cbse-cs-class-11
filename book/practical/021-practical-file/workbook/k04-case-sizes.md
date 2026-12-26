# Program 34: Case: the sizes sold

*The practical workbook · Chapter 21 · Program 34. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k04" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
# the T-shirts sold today, in order
sizes = ["M", "L", "S", "M", "XL", "M", "L", "S"]
```

1. Print how many T-shirts were sold.
2. Print how many of them were size M.
3. Print each size once, with how many times it was sold, in the order the sizes first appear.
4. Add "XXL" at the end, then remove the first "S", and print the list.
5. On the list of task 4, print the position of the first "XL".
6. Sort a copy of the original list and print it; then print the original list, to show it did not change.
7. Read a size and say whether it was sold, and how many times.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 8
    2. 3
    3. M 3, L 2, S 2, XL 1
    4. ['M', 'L', 'M', 'XL', 'M', 'L', 'S', 'XXL']
    5. 3
    6. ['L', 'L', 'M', 'M', 'M', 'S', 'S', 'XL'], then ['M', 'L', 'S', 'M', 'XL', 'M', 'L', 'S']
    7. L: sold 2 times; XL: sold once; m: not sold; XXXL: not sold

**Before you start.** Task 4 changes the list, and task 6 needs the list as it was: keep the original, and make the changes of task 4 on a copy. A copy is made with `copy()` or a slice (Chapter 13).

## Your entry, parts A to H

<div class="wb-entry" data-wb="k04" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
