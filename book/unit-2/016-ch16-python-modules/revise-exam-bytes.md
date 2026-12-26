# Revise: Exam Bytes of Chapter 16

*Chapter 16 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 11 of them: the 8 printed in the book, with their sections, and 3 more that are online only (the book had no room for them on the page).*

## Section 16.6: Items on one line

`print(x, end="#")` puts a `#` after each item instead of a new line, so a loop prints its items side by side, `S#M#L#`. Read the `end=` and `sep=` of every `print()` before you choose an option.

## Section 16.6: An int or a float

`math.ceil(4.2)` is the int 5 and `math.floor(4.7)` the int 4; but `math.sqrt(16)`, `math.pow(2, 3)` and `math.fabs(-4)` are the floats 4.0, 8.0 and 4.0. When a question asks for the output, write 4.0, not 4: Python prints a float with its `.0`.

## Section 16.7: `ceil()` and `floor()` of a whole number

`math.ceil(5)` and `math.floor(5)` are both 5: there is nothing to go up or down to. `math.ceil(5.0)` is also the int 5, not 5.0.

## Section 16.7: `math.sin(math.pi)` is not 0.0

It prints `1.2246467991473532e-16`, a tiny float: `math.pi` is only close to π, as floats are close to their values (Chapter 7). Expect such tiny numbers in trigonometry outputs.

## Questions: Each function in its own module

After `import math`, `math.randint(1, 6)` stops with `AttributeError: module 'math' has no attribute 'randint'`: `randint()` is in `random`. Learn which module holds each name (Figure 16.1).

## Questions: Give one list, not separate numbers

`statistics.mean(4, 8)` stops with `TypeError: mean() takes 1 positional argument but 2 were given`; write `statistics.mean([4, 8])`. The same holds for `median()` and `mode()`.

## End of the chapter: A tie in `mode()`

`statistics.mode([1, 1, 2, 2])` is 1: when two values are equally common, the one met first wins (Python 3.8 and later).

## End of the chapter: `from` adds no module name

After `from math import sqrt`, `math.sqrt(4)` is a `NameError`: write `sqrt(4)`.

## Online only (not in the printed book)

### Section 16.3: `import` takes the name, not the file

`import store_info.py` stops with `ModuleNotFoundError: No module named 'store_info.py'; 'store_info' is not a package`. Write `import store_info`, without `.py`.

### Questions: An empty range is an error

`random.randint(5, 3)` stops with `ValueError: empty range in randrange(5, 4)`: the smaller end comes first.

### Questions: No square root of a negative number

`math.sqrt(-1)` stops with `ValueError: math domain error`; test the number first, as `roots.py` does.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
