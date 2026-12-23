# Revise: Exam Bytes of Chapter 13

*Chapter 13 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 15 of them, with their sections.*

## Start of the chapter: Four programs to know well

The syllabus names them: the maximum, minimum and mean of a list, linear search, and the frequency of each item. They are Programs 1 to 3 of section 13.10, and the papers ask them for 3 or 4 marks.

## Section 13.2: `L[len(L)]` is always an `IndexError`

The last position is `len(L) - 1`, one less than the count, and `L[-len(L)]` is the first item: for `cart`, `cart[2]` and `cart[-3]`.

## Section 13.6: A `while` loop moves only if you move it

`while i < len(L):` needs `i = i + 1` inside the loop: without it, `i` stays 0 and the loop never ends. A `for` loop moves to the next item by itself.

## Section 13.7: `len()` is a function, not a method

Write `len(L)`; `L.len()` stops the program with `AttributeError: 'list' object has no attribute 'len'`.

## Section 13.7: A list has no `find()`

`find()` is a string method; for a list use `index()`, and test with `in` first: `[1, 2].index(5)` is `ValueError: 5 is not in list`.

## Section 13.7: `count()` counts whole items

`[[1, 2], 1].count(1)` is 1: the 1 inside the inner list is not an item of the outer list, as with `in` in section 13.5.

## Section 13.7: `del` is a statement, not a function

It gives nothing back, so `x = del L[0]` stops the program with `SyntaxError: invalid syntax`. To keep the item as you remove it, write `x = L.pop(0)`.

## Section 13.8: A row is a list too

`marks[1].append(70)` adds an item to row 1 only; `marks.append(["Dev", 70, 81])` adds a whole new row, a fourth inner list.

## Section 13.8: Rows first

For a table `marks`, `len(marks)` counts the **rows** and `len(marks[0])` the items of row 0; `marks[1][2]` is row 1, item 2, never column 1, row 2.

## Section 13.10: A search that stops, and one that does not

With `break`, a linear search ends at the **first** match, as `index()` does: 15 is found at position 2 of `[12, 7, 15, 9, 15, 4, 11]`. Without `break`, every item is looked at, and a program can print every position where the value appears (2 and 4), as Q27 does.

## Section 13.10: A mean needs `/`, not `//`

`73 / 7` is 10.428…, but `73 // 7` is 10: a mean worked out with `//` loses its decimal part.

## Questions: Even and odd positions

`range(0, len(L), 2)` gives the even positions 0, 2, 4 …; `range(1, len(L), 2)` the odd ones. The slice `L[::2]` gives the items at the even positions as a new list, `L[1::2]` those at the odd ones.

## Questions: Positions backwards

`range(len(L) - 1, -1, -1)` gives the positions from the last down to 0: for a list of 4 items, 3, 2, 1, 0. The stop is -1 because the stop itself is never reached; `range(3, 0, -1)` stops at 1.

## Questions: Write a printed list exactly

Python prints a list in square brackets, with a comma and a space between items and strings in single quotes: `[1, 2]`, `['S', 'M']`. A "predict the output" answer is written the same way.

## Questions: `split()` or `split(" ")`

With nothing in the brackets, `split()` treats any run of spaces as one cut: `"a  b".split()` is `['a', 'b']`. With `" "` it cuts at every single space, so two spaces leave an empty piece: `"a  b".split(" ")` is `['a', '', 'b']`. To read words, write `split()`.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
