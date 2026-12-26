# Revise: Exam Bytes of Chapter 9

*Chapter 9 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 8 of them: the 6 printed in the book, with their sections, and 2 more that are online only (the book had no room for them on the page).*

## Section 9.5: Give the name a value in every branch

If only the `if` block sets `pay`, then when the condition is false, `print(pay)` stops with `NameError: name 'pay' is not defined`. Set it in the `else` block too, or before the `if`.

## Section 9.5: `int()` refuses a decimal point

`int(input())` stops with `ValueError` when the user types `12.5`. For a price or a percentage, read it with `float(input())`.

## Section 9.5: `else if` is not `elif`

In C and Java you write `else if`; in Python, `else if x < 0:` stops with `SyntaxError: expected ':'`, because `else` must be followed at once by its colon. Write `elif`, one word, and give it its own condition and colon.

## Section 9.5: `== True` is not needed

`if member == True:` and `if member:` do the same thing when `member` is `True` or `False`: the condition is already a truth value. Both are correct; the short form is the one Python programmers write.

## Questions: Check every colon before you hand in

Each `if`, `elif` and `else` line ends with `:`. A missing colon is the commonest slip in written programs, and Python stops at once with `SyntaxError: expected ':'`: not one line of the program runs.

## Questions: In a flowchart, label both exits of every diamond

A decision box has two arrows out, one marked Yes and one marked No; an unlabelled arrow can lose a mark, because the reader cannot tell which way a true condition goes.

## Online only (not in the printed book)

### Section 9.8: From flowchart to program

Each decision box becomes an `if` or `elif` line ending in a colon; its Yes boxes become the indented block under it; a No path to another box becomes `else:` or the next `elif`. Number the boxes and the lines alike, as this book does, and the examiner can follow both.

### Section 9.8: On paper, the indent is the program

In a written answer, start each block clearly to the right of its `if`, `elif` or `else` line, the same distance for every line of the block. Python reads the indent to know which lines belong to which branch, so an examiner reads it too: a block that is not indented is a different program.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
