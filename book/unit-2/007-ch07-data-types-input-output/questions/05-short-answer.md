# Chapter 7: Data Types, Input and Output: Short-answer questions (25)

*Chapter 7 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** What is a data type? Give two examples. *(2 marks · 7.1–7.9)*

**Answer.** The kind of a value: it decides what the value means, what can be done with it and how it is stored. Examples: `int` (45), `str` ("Alice").

**Q2.** What is the difference between `45` and `"45"`? *(2 marks · 7.1–7.9)*

**Answer.** `45` is an int, a number you can add; `"45"` is a str, the two characters 4 and 5. `45 + 1` is 46; `"45" + 1` is a TypeError.

**Q3.** Why is `True + True` equal to 2? *(2 marks · 7.1–7.9)*

**Answer.** Inside Python, `bool` is a kind of `int`: True counts as 1, so 1 + 1 = 2.

**Q4.** Why is 0.1 + 0.2 not exactly 0.3 in Python? *(2 marks · 7.1–7.9)*

**Answer.** 0.1 and 0.2 never end in binary, so Python stores the nearest values that fit in 64 bits; their tiny errors add up and show in the 17th digit.

**Q5.** Name the three kinds of number in Python, with an example of each. *(2 marks · 7.1–7.9)*

**Answer.** `int` (7), `float` (7.5), `complex` (3 + 4j).

**Q6.** What is the difference between `None`, `0` and `""`? *(2 marks · 7.1–7.9)*

**Answer.** `None` means no value exists (NoneType); `0` is a real number (int); `""` is a real string with no characters (str).

**Q7.** What is a sequence? Name the three sequences of the syllabus. *(2 marks · 7.1–7.9)*

**Answer.** An ordered collection: its items are kept in numbered places, from 0. `str`, `list`, `tuple`.

**Q8.** Why is a dictionary called a mapping? *(2 marks · 7.1–7.9)*

**Answer.** It links each key to one value, as a map links each place to one point.

**Q9.** Why does `{"Riya": 92}[0]` give a KeyError? *(2 marks · 7.1–7.9)*

**Answer.** A dictionary has keys, not positions; 0 is looked for as a key, and there is none.

**Q10.** What is the difference between a list and a tuple? *(2 marks · 7.1–7.9)*

**Answer.** Both are ordered sequences; a list (square brackets) can be changed in place, a tuple (round brackets) cannot.

**Q11.** What does `id()` give? How is it used to test whether an object changed? *(2 marks · 7.1–7.9)*

**Answer.** The identity number of the object a name is tied to. If the number is the same before and after, the same object was changed in place; if it differs, a new object was made.

**Q12.** Explain: "immutable describes the object, not the name". *(2 marks · 7.1–7.9)*

**Answer.** An immutable object can never change; but a name tied to it can be given a new value: `x = x + 1` ties x to a new object.

**Q13.** Why does `input()` return a string even when a number is typed? *(2 marks · 7.1–7.9)*

**Answer.** A keyboard sends characters, and input() cannot know what they mean (an age, a PIN with a leading 0), so it keeps them as text.

**Q14.** Write one line that reads a number with a point from the user. *(2 marks · 7.1–7.9)*

**Answer.** `weight = float(input("Weight (kg): "))`

**Q15.** What is a prompt? Why should it end with a space? *(2 marks · 7.1–7.9)*

**Answer.** The message that tells the user what to type; the space keeps the typed answer away from the colon.

**Q16.** What is explicit conversion? Give an example. *(2 marks · 7.1–7.9)*

**Answer.** A conversion asked for by the programmer with a function such as `int()`: `int("16")` gives 16.

**Q17.** What is implicit conversion (coercion)? Give an example. *(2 marks · 7.1–7.9)*

**Answer.** A conversion Python makes by itself: in `3 + 2.5`, 3 becomes 3.0 and the result is 5.5.

**Q18.** Why can explicit conversion lose information? *(2 marks · 7.1–7.9)*

**Answer.** Because a value may not fit the new type exactly: `int(7.9)` drops the .9.

**Q19.** What is the difference between ValueError and TypeError in conversions? *(2 marks · 7.1–7.9)*

**Answer.** ValueError: the type is right but the value is not (`int("abc")`); TypeError: the type cannot be converted at all (`int(None)`).

**Q20.** Which values count as False? *(2 marks · 7.1–7.9)*

**Answer.** Zero (0, 0.0), the empty string, None, False, and an empty list, tuple or dictionary.

**Q21.** What is a function call? Name its parts in `round(2.718, 2)`. *(2 marks · 7.1–7.9)*

**Answer.** Using a function: its name `round`, brackets, and the arguments `2.718` and `2`; the return value 2.72 takes the place of the call.

**Q22.** What are the three kinds of function? *(2 marks · 7.1–7.9)*

**Answer.** Built-in (always ready), in modules (import first, Chapter 16), user-defined (written with `def`, Class XII).

**Q23.** What is the difference between showing a value and returning it? *(2 marks · 7.1–7.9)*

**Answer.** `print()` shows a value on the screen and gives back `None`, so nothing useful can be stored from it; `round(7.65)` returns 8, which can be stored in a name and used again.

**Q24.** Why is a PIN code kept as a string? *(2 marks · 7.1–7.9)*

**Answer.** Nobody does arithmetic with it, and as a number a leading 0 would be lost.

**Q25.** Why do apps keep money in paise? *(2 marks · 7.1–7.9)*

**Answer.** A float such as 10.10 is stored only approximately; 1010 paise, an int, is exact.

