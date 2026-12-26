# Revise: Exam Bytes of Chapter 11

*Chapter 11 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 9 of them: the 7 printed in the book, with their sections, and 2 more that are online only (the book had no room for them on the page).*

## Section 11.1: How many kinds of error

Three: syntax, run-time and logical (a logical error is also called a semantic error). Learn them in the order Python meets them: syntax before the program runs, run-time while it runs, logical after it ends.

## Section 11.4: "An illegal operation during execution"

**"An illegal operation during execution"** is the papers' phrase for a run-time error: a line that is written correctly but cannot be carried out when it runs.

## Section 11.4: `int("17.5")` is a `ValueError`

**`int("17.5")` is a `ValueError`,** because the text is not a whole number; `float("17.5")` gives 17.5, and `int(17.5)` (a number, not text) gives 17.

## Section 11.4: When are logical errors detected

During testing, when the output is compared with the right answer: not before the program runs, and not by a message.

## Section 11.6: A syntax error hides every other error

While one syntax error is left, no line runs, so no run-time or logical error can show itself: correct the syntax errors first.

## Section 11.7: Testing or debugging

Testing runs a program with inputs whose answers you know, to show *that* something is wrong; debugging finds *where and why*, and corrects it.

## Questions: In a "rewrite" answer, write every line

**In a "rewrite" answer, write every line,** the lines without errors too, and underline only what you changed: the examiner checks each correction in its place.

## Online only (not in the printed book)

### Questions: Python's own debugger is `pdb`

**Python's own debugger is `pdb`**, started with `python -m pdb program.py`; in IDLE the debugger opens from **Debug → Debugger**.

### Questions: `IndentationError` is a syntax error

Its name ends in "Error" like the run-time errors, but Python finds it before any line runs: in a "name the kind" answer, write "syntax error".

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
