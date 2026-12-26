# Revise: Exam Bytes of Chapter 12

*Chapter 12 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 10 of them, with their sections.*

## Section 12.4: Which types are immutable

Of the types you have met, `int`, `float`, `bool`, `str` and `tuple` are immutable; `list` and `dict` are mutable (Chapter 7).

## Section 12.6: Count before you write

With step 1, `s[a:b]` has b − a characters: `"COMPUTER"[2:6]` is `'MPUT'`, 4 characters. If your answer has a different number, look again at the stop.

## Section 12.7: Backward, one or two at a time

`s[::-1]` is the whole string reversed; `s[::-2]` takes every second character from the end. For `s = "Computer"`: `s[::-1]` is `'retupmoC'` and `s[::-2]` is `'rtpo'`. Questions on slices ask both.

## Section 12.7: A loop over `s` cannot change `s`

In `for ch in s:`, giving `ch` a new value changes only `ch`; to get a changed string, build a new one, as Program 1 of 12.9 does.

## Questions: `print()` or the shell

`print("Hi")` shows `Hi`, without quotes; the shell shows the string `"Hi"` as `'Hi'`. In a "predict the output" answer, write what `print()` shows.

## Questions: `isupper()`, not `ch.upper() == ch`

`"5".upper() == "5"` is `True`, because a digit has no capital, but `"5".isupper()` is `False`: to test for a capital letter, use `isupper()`.

## Questions: A digit in a string is not a number

`"7" * 2` is `"77"` and `"7" + "1"` is `"71"`; turn it into a number first: `int("7") * 2` is 14.

## Questions: `ord()` takes one character, `chr()` one whole number

`ord("A")` is 65 and `chr(65)` is `"A"`; `ord("AB")` gives `TypeError: ord() expected a character, but string of length 2 found`.

## Questions: `elif` when the kinds cannot overlap

A character is a capital, a small letter or a digit, never two of these; with `elif`, Python stops testing at the first true test, so each character is counted once.

## Questions: `startswith()` matches capitals exactly

`"Online".startswith("on")` is `False`; to ignore capitals, make the string small first: `s.lower().startswith("on")`.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
