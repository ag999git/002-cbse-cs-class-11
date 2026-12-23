# Revise: Exam Bytes of Chapter 8

*Chapter 8 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 5 of them, with their sections.*

## Section 8.4: `not` is weaker than `==`

`not 3 == 4` means `not (3 == 4)`, which is `True`. But `3 == not 4` stops with a `SyntaxError`: `not` cannot follow `==` without brackets. Write `3 == (not 4)`, which is `False`.

## Section 8.4: `and` before `or`, always

`True or False and False` is `True`: Python reads it as `True or (False and False)`. A student who works from the left gets `(True or False) and False`, which is `False`. When a question mixes `and` and `or`, put brackets around each `and` first, then work out the `or`.

## Section 8.6: The empty string is in every string

`"" in "Riya"` is `True`: a piece of no characters can be found anywhere, even in `""` itself. For a list it is different: `"" in ["S", "M"]` is `False`, because no item is equal to `""`.

## Section 8.8: Convert before you calculate

`input()` always gives a `str` (section 7.8), so without `int()` or `float()` the arithmetic goes wrong without any error: if the user types 5, `input() * 2` is `"55"`, not 10. In a "write a program" answer, the conversion is often worth a mark of its own.

## Questions: Write a run under every program you write

Under the program, copy what the screen shows for one input: the prompt with the value you typed, then the result. A run shows that the program works and that you know its output; many papers ask for one, and it costs only two lines.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
