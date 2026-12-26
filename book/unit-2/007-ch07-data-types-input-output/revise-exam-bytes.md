# Revise: Exam Bytes of Chapter 7

*Chapter 7 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 9 of them: the 8 printed in the book, with their sections, and 1 more that is online only (the book had no room for it on the page).*

## Section 7.2: What `type()` shows

The shell writes `<class 'float'>`. In an answer, write that, or simply `float`: the word `class` and the quotes belong to the way Python displays a type, not to the type's name.

## Section 7.3: Is it an `int` or a `float`? Look for three signs

A point (`7.0`), an `e` (`1e3`) or a `/` (`10 / 5`) makes a `float`, even when the value is whole: `type(10 / 5)` is `float`, because the result is 2.0. Without any of the three, a whole number is an `int`. "Identify the type" is asked in 9 of the 20 recent papers.

## Section 7.4: `True`, `False`, `None`: capitals and no quotes

In a "find the error" question, `true`, `false` and `none` are names, not values: the error is a `NameError`, and the correction is the capital letter. In quotes, `"True"` is a string of four letters, and `bool("False")` is `True`.

## Section 7.4: Empty is not `None`

`""` is a `str` of length 0, so `len("")` is 0. `None` has no length at all: `len(None)` stops with `TypeError: object of type 'NoneType' has no len()`.

## Section 7.6: Item or name? Look left of the `=`

`alice_list[3] = False` has brackets on the left: it changes one item inside the same list, so `id()` stays the same. `alice_list = [...]` has only a name on the left: it ties the name to a new list, with a new identity.

## Section 7.6: `len()` counts items

For a list it counts the items, not their letters: `len(["Riya", "Arjun"])` is 2, although the two names have nine letters; for a string it counts the characters: `len("Riya")` is 4.

## Section 7.6: `==` compares values; `id()` tells objects apart

Two lists made separately, `[1]` and `[1]`, are equal (`==` gives `True`) but are two objects, with two identity numbers.

## Section 7.7: Mutable or immutable: the answer that scores

"Differentiate between mutable and immutable types" is asked in 8 of the 20 recent papers. Give the basis first (can the object be changed in place, keeping its identity?), then two examples on each side: mutable `list`, `dict`; immutable `int`, `str`, `tuple`. A "string of digits" such as `"123"` is still a `str`, so it is immutable.

## Online only (not in the printed book)

### Section 7.9: Two refusals to tell apart

`int("abc")` and `int("12.5")` give a `ValueError`: the type is right, but the characters are not a whole number. `int(None)` gives a `TypeError`: this type cannot be converted at all. Name the right error; a 1-mark answer often turns on it.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
