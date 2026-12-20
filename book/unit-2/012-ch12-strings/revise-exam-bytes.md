# Revise: Exam Bytes of Chapter 12

*Chapter 12 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all eight of them, with their sections.*

## Section 12.6: Count before you write

With step 1, `s[a:b]` has b − a characters: `"COMPUTER"[2:6]` is `'MPUT'`, 4 characters. If your answer has a different number, look again at the stop.

## Section 12.6: Backward, one or two at a time

`s[::-1]` is the whole string reversed; `s[::-2]` takes every second character from the end. For `s = "Computer"`: `s[::-1]` is `'retupmoC'` and `s[::-2]` is `'rtpo'`. Questions on slices ask both.

## Section 12.9: `isupper()`, not `ch.upper() == ch`

`"5".upper() == "5"` is `True`, because a digit has no capital, but `"5".isupper()` is `False`: to test for a capital letter, use `isupper()`.

## Questions: `print()` or the shell?

`print("Hi")` shows `Hi`, without quotes; the shell shows the string `"Hi"` as `'Hi'`. In a "predict the output" answer, write what `print()` shows.

## Questions: `ord()` takes one character, `chr()` one whole number

`ord("A")` is 65 and `chr(65)` is `"A"`; `ord("AB")` gives `TypeError: ord() expected a character, but string of length 2 found`.

## Questions: Never name a variable `str`

Some papers do; it is allowed, but afterwards `str(5)` gives `TypeError: 'str' object is not callable`, because the name now means the variable, not the function.

## Questions: Not there?

`find()` gives −1 and the program goes on; `index()` stops it with `ValueError: substring not found`.

## Questions: The last character

**The last character** is `s[-1]` or `s[len(s) - 1]`, never `s[len(s)]`, which gives `IndexError: string index out of range`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
