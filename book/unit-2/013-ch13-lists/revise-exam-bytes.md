# Revise: Exam Bytes of Chapter 13

*Chapter 13 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all twelve of them, with their sections.*

## Section 13.2: `L[len(L)]` is always an `IndexError`

The last position is `len(L) - 1`, one less than the count, and `L[-len(L)]` is the first item: for `cart`, `cart[2]` and `cart[-3]`.

## Section 13.5: A list of zeros in one step

`[0] * 5` is `[0, 0, 0, 0, 0]`: repetition is a quick way to start a list of counters or totals, one for each day or each item, before a loop adds to them. The item inside the brackets is repeated, so `[0] * 5` has five items, and `[0, 1] * 2` has four.

## Section 13.6: A `while` loop moves only if you move it

`while i < len(L):` needs `i = i + 1` inside the loop: without it, `i` stays 0 and the loop never ends. A `for` loop moves to the next item by itself.

## Section 13.7: `len()` is a function, not a method

Write `len(L)`; `L.len()` stops the program with `AttributeError: 'list' object has no attribute 'len'`.

## Section 13.7: A list has no `find()`

`find()` is a string method; for a list use `index()`, and test with `in` first: `[1, 2].index(5)` is `ValueError: 5 is not in list`.

## Section 13.7: `del` is a statement, not a function

It gives nothing back, so `x = del L[0]` stops the program with `SyntaxError: invalid syntax`. To keep the item as you remove it, write `x = L.pop(0)`.

## Section 13.8: Rows first

For a table `marks`, `len(marks)` counts the **rows** and `len(marks[0])` the items of row 0; `marks[1][2]` is row 1, item 2, never column 1, row 2.

## Section 13.10: A search that stops, and one that does not

With `break`, a linear search ends at the **first** match, as `index()` does: 15 is found at position 2 of `[12, 7, 15, 9, 15, 4, 11]`. Without `break`, every item is looked at, and a program can print every position where the value appears (2 and 4), as Q27 does.

## Section 13.10: `max()`, `min()` and `sum()` need the right items

`max()` and `min()` compare the items with one another: `max(["S", "M", "L"])` is `'S'` (letters compare by their codes), but `max([3, "a"])` is a `TypeError`. `sum()` adds numbers only: `sum(["S", "M"])` is a `TypeError`; `"".join()` joins strings.

## Questions: Even and odd positions

`range(0, len(L), 2)` gives the even positions 0, 2, 4 …; `range(1, len(L), 2)` the odd ones. The slice `L[::2]` gives the items at the even positions as a new list, `L[1::2]` those at the odd ones.

## Questions: Positions backwards

`range(len(L) - 1, -1, -1)` gives the positions from the last down to 0: for a list of 4 items, 3, 2, 1, 0. The stop is -1 because the stop itself is never reached; `range(3, 0, -1)` stops at 1.

## Questions: `split()` or `split(" ")`?

With nothing in the brackets, `split()` treats any run of spaces as one cut: `"a  b".split()` is `['a', 'b']`. With `" "` it cuts at every single space, so two spaces leave an empty piece: `"a  b".split(" ")` is `['a', '', 'b']`. To read words, write `split()`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
