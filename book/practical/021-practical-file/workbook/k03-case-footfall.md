# Program 33: Case: the week’s footfall

*The practical workbook · Chapter 21 · Program 33. Type your own work in the boxes below: it is saved in this browser only, as you type, and nothing is sent anywhere. When your file is ready, print it from the [start page](index.md).*

<div class="wb-aim" data-wb="k03" markdown="0"></div>

## The data and the tasks

Copy the data into a new program, then do every task in the same program, one after another, each under a comment with its number. The examiner may set one task or all of them.

```python
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
# the customers who came in each day
footfall = (120, 95, 140, 80, 160, 210, 190)
```

1. Print the total footfall of the week.
2. Print the average footfall a day, to two decimal places.
3. Print the busiest day and the quietest day, with their footfall.
4. Count the days with a footfall above 150.
5. Print the footfall of the weekend (Saturday and Sunday) with one slice and sum().
6. Try to change Monday’s footfall to 125. Write down what Python says, and why.
7. Read a day and say whether the footfall rose from the day before.

??? note "Check your output (open this only after you have run your program)"

    What a correct program prints for each task. If yours differs, find out why before you look again: the examiner runs your program, not this list.

    1. 995
    2. 142.14
    3. Sat 210 and Thu 80
    4. 3
    5. 400
    6. TypeError: 'tuple' object does not support item assignment
    7. Thu: did not rise; Fri: rose; Mon: No day before it; Funday: No such day

**Before you start.** A tuple cannot be changed, but every task except one only reads it. The two tuples go together: the day at a position belongs with the footfall at the same position.

## Your entry, parts A to H

<div class="wb-entry" data-wb="k03" markdown="0"></div>

*Your file shows only what you type here, never a model answer: the examiner wants your own program, and the viva will ask you about it.*
