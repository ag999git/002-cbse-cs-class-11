# Revise: Exam Bytes of Chapter 16

*Chapter 16 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 7 of them, with their sections.*

## Section 16.4: An int or a float

`math.ceil(4.2)` is the int 5 and `math.floor(4.7)` the int 4; but `math.sqrt(16)`, `math.pow(2, 3)` and `math.fabs(-4)` are the floats 4.0, 8.0 and 4.0. When a question asks for the output, write 4.0, not 4: Python prints a float with its `.0`.

## Section 16.7: `median()` sorts first

`statistics.median([12, 7, 15])` is 12, not 7: sorted, the list is 7, 12, 15. Sort the values on paper before you pick the middle one.

## Questions: `round(2.5)` is 2

Exactly halfway, `round()` goes to the even whole number: `round(2.5)` is 2 but `round(3.5)` is 4. `math.ceil()` and `math.floor()` never do this: they always go up or down.

## Questions: An empty range is an error

`random.randint(5, 3)` stops with `ValueError: empty range in randrange(5, 4)`: the smaller end comes first.

## Questions: No square root of a negative number

`math.sqrt(-1)` stops with `ValueError: math domain error`; test the number first, as `roots.py` does.

## End of the chapter: A tie in `mode()`

`statistics.mode([1, 1, 2, 2])` is 1: when two values are equally common, the one met first wins (Python 3.8 and later).

## End of the chapter: `from` adds no module name

After `from math import sqrt`, `math.sqrt(4)` is a `NameError`: write `sqrt(4)`.

Each Exam Byte is also a card on the [flashcards page](flashcards.md). Every value on this page was checked by running Python.


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
