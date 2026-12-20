# Revise: Exam Bytes of Chapter 9

*Chapter 9 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*

## Section 9.5: `else if` is not `elif`

In C and Java you write `else if`; in Python, `else if x < 0:` stops with `SyntaxError: expected ':'`, because `else` must be followed at once by its colon. Write `elif`, one word, and give it its own condition and colon.

## Section 9.8: `int()` refuses a decimal point

If the user types `12.5` where the program says `int(input())`, Python stops with `ValueError: invalid literal for int() with base 10: '12.5'`. When a number may have a decimal point (a price, a percentage), read it with `float(input())`.

## Section 9.8: `== True` is not needed

`if member == True:` and `if member:` do the same thing when `member` is `True` or `False`: the condition is already a truth value. Both are correct; the short form is the one Python programmers write.


---

*Every output on this page was made by running Python 3.12.0.*
