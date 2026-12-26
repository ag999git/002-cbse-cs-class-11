# Program 35: Case: the sales staff

*The practical workbook · Chapter 21 · Program 35. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k05" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
# name: (items sold, amount in rupees, full-time?)
staff = {"Alice": (45, 48250.75, True),
         "Bob": (52, 61340.50, True),
         "Carol": (28, 22999.00, False),
         "Dave": (39, 40175.25, True)}
```

1. Print each name with the number of items sold.
2. Print the total amount of the four, to two decimal places.
3. Print the name of the one who sold the most items.
4. Print each one’s commission, 3% of the amount, rounded to two decimal places.
5. Print the names of the full-time staff.
6. Add Eve, who joined today: 0 items, 0.0 rupees, not full-time. Print the number of staff.
7. Read a name and print that person’s record, or "No such member".

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. Alice 45, Bob 52, Carol 28, Dave 39
    2. 172765.50
    3. Bob
    4. Alice 1447.52, Bob 1840.21, Carol 689.97, Dave 1205.26 (Bob’s 1840.215 is kept as a float a little below it, so round() gives .21: the trap of Chapter 7)
    5. Alice, Bob, Dave
    6. 5
    7. Carol: (28, 22999.0, False); Eve: (0, 0.0, False); carol: No such member; Zed: No such member

**Before you start.** The value of each name is a tuple: position 0 is the items, 1 the amount, 2 full-time. Write it down before you start, and name the parts when you unpack a record.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k05" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
