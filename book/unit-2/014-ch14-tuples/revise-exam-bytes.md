# Revise: Exam Bytes of Chapter 14

*Chapter 14 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 11 of them: the 6 printed in the book, with their sections, and 5 more that are online only (the book had no room for them on the page).*

## Section 14.2: Four programs to know well

The syllabus asks for four tuple programs: the largest, smallest and mean; a linear search; the frequency of each item; and reading values into a tuple. All four are in section 14.9.

## Section 14.4: NCERT's own form

After `t = (1, 2, 3, [8, 9])`, the line `t[3][1] = 10` works: `t[3]` is the list, and `[1] = 10` changes the **list**, not the tuple. `t` is now `(1, 2, 3, [8, 10])`.

## Section 14.7: The old values are used

In `x, y = y, x + 2` the right side is worked out first, with the old `x`: after `x, y = 4, 2` it gives `x` the value 2 and `y` the value 6, not 4.

## Questions: A slice never gives an error

`(10, 20, 30)[5:9]` is `()`, the empty tuple, although position 5 does not exist; the position alone, `(10, 20, 30)[5]`, stops with `IndexError: tuple index out of range`.

## Questions: Three names too

After `a, b, c = 1, 2, 3`, the line `c, b, a = a, b, c` makes `a` 3 and `c` 1.

## End of the chapter: An inner tuple is one item

For the two students of Q25, `len(marks)` is 2, not 6, and `sum(marks[0])` is 225, the first student's total; `sum(marks)` would be a `TypeError`.

## Online only (not in the printed book)

### Section 14.3: A tuple is never equal to a list

`(1, 2) == [1, 2]` is `False`: `==` compares the type as well as the items. To compare the items only, turn one into the other: `(1, 2) == tuple([1, 2])` is `True`.

### Section 14.9: The mean of a tuple in one line

`sum(t) / len(t)`. For an empty tuple it stops with `ZeroDivisionError: division by zero`, because `len(())` is 0.

### Section 14.9: `index()` searches too

`orders.index(k)` gives the position of the first match in one call, but for an order number that is not there it stops with `ValueError: tuple.index(x): x not in tuple`. Test `k in orders` first, or write the loop of Program 2, which can say "not in the tuple".

### Questions: Write `t[0]`, not `t(0)`

Round brackets make a tuple, but its items are still read with square brackets: `t(0)` stops with `TypeError: 'tuple' object is not callable`.

### Questions: The separator may be a word

**The separator may be a word,** and the spaces round it stay in the first and third strings: `"Delhi is a big city".partition("is")` is `('Delhi ', 'is', ' a big city')`.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
