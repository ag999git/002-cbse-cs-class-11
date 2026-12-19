# Revise: Exam Bytes of Chapter 7

*Chapter 7 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all of them, with their sections.*

## Section 7.3: Is it an `int` or a `float`? Look for three signs

A point (`7.0`), an `e` (`1e3`) or a `/` (`10 / 5`) makes a `float`, even when the value is whole: `type(10 / 5)` is `float`, because the result is 2.0. Without any of the three, a whole number is an `int`. "Identify the type" is asked in 9 of the 20 recent papers.

## Section 7.4: `True`, `False`, `None`: capitals and no quotes

In a "find the error" question, `true`, `false` and `none` are names, not values: the error is a `NameError`, and the correction is the capital letter. In quotes, `"True"` is a string of four letters, and `bool("False")` is `True`.

## Section 7.6: Mutable or immutable: the answer that scores

"Differentiate between mutable and immutable types" is asked in 8 of the 20 recent papers. Give the basis first (can the object be changed in place, keeping its identity?), then two examples on each side: mutable `list`, `dict`; immutable `int`, `str`, `tuple`. A "string of digits" such as `"123"` is still a `str`, so it is immutable.

## Section 7.9: Two refusals to tell apart

`int("abc")` and `int("12.5")` give a `ValueError`: the type is right, but the characters are not a whole number. `int(None)` gives a `TypeError`: this type cannot be converted at all. Name the right error; a 1-mark answer often turns on it.
