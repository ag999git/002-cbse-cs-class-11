# Chapter 7: Data Types, Input and Output: Fill in the blanks (30)

*Chapter 7 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** The type of `True` is ______. *(E · 7.4)*

**Answer.** `bool`. *Why:* True is one of the two Boolean values.

**Q2.** The type of `None` is ______. *(E · 7.4)*

**Answer.** `NoneType`. *Why:* None is the only value of its type.

**Q3.** A collection whose items are kept in numbered places is called a ______. *(E · 7.5)*

**Answer.** sequence. *Why:* str, list and tuple are sequences.

**Q4.** A dictionary finds a value by its ______. *(E · 7.5)*

**Answer.** key. *Why:* not by a position.

**Q5.** An object that can be changed in place is called ______. *(E · 7.6)*

**Answer.** mutable. *Why:* list and dict are mutable.

**Q6.** Conversion that Python does by itself is called implicit conversion or ______. *(M · 7.9)*

**Answer.** coercion. *Why:* as in 3 + 2.5 (Chapter 8).

**Q7.** `int(9.99)` is ______. *(E · 7.9)*

**Answer.** `9`. *Why:* int() cuts off; it does not round.

**Q8.** `float(4)` is ______. *(E · 7.9)*

**Answer.** `4.0`. *Why:* a float always shows a point.

**Q9.** `str(10) + str(5)` is ______. *(M · 7.9)*

**Answer.** `'105'`. *Why:* two strings are joined.

**Q10.** `len([3, 6, 9, 12])` is ______. *(E · 7.5)*

**Answer.** `4`. *Why:* four items.

**Q11.** `type(2 ** 100)` is ______. *(E · 7.3)*

**Answer.** `<class 'int'>`. *Why:* an int has no size limit.

**Q12.** `1e2` is the float ______. *(E · 7.3)*

**Answer.** `100.0`. *Why:* 1 × 10².

**Q13.** `bool("0.0")` is ______. *(M · 7.9)*

**Answer.** `True`. *Why:* the string holds three characters, so it is not empty; only the empty string is False.

**Q14.** `round(3.14159, 3)` is ______. *(E · 7.1)*

**Answer.** `3.142`. *Why:* three digits after the point.

**Q15.** `abs(-15)` is ______. *(E · 7.1)*

**Answer.** `15`. *Why:* the distance from 0.

**Q16.** `(3 + 4j) + (2 - 1j)` is ______. *(M · 7.3)*

**Answer.** `(5+3j)`. *Why:* real with real, imaginary with imaginary.

**Q17.** `{"a": 1, "a": 2}["a"]` is ______. *(H · 7.5)*

**Answer.** `2`. *Why:* a key written twice keeps its last value.

**Q18.** The function that converts a value to text is ______. *(E · 7.9)*

**Answer.** `str()`. *Why:* it works on every value.

**Q19.** `"7" * 3` is ______, not 21. *(E · 7.2)*

**Answer.** `'777'`. *Why:* * with a string and an int repeats the string.

**Q20.** The message that tells a user what to type is called the ______. *(E · 7.8)*

**Answer.** prompt. *Why:* the text in the brackets of input().

**Q21.** A value that is very close to the true value but not equal to it is an ______. *(E · 7.3)*

**Answer.** approximation. *Why:* as most floats are.

**Q22.** `int("  7  ")` is ______. *(M · 7.9)*

**Answer.** `7`. *Why:* spaces at the two ends are allowed.

**Q23.** `[1, 2, 3][0]` is ______. *(E · 7.5)*

**Answer.** `1`. *Why:* position 0 is the first item.

**Q24.** `type((5))` is ______. *(H · 7.5)*

**Answer.** `<class 'int'>`. *Why:* brackets around one value without a comma only group it.

**Q25.** `type((5,))` is ______. *(H · 7.5)*

**Answer.** `<class 'tuple'>`. *Why:* the comma makes a tuple.

**Q26.** `0.1 + 0.2 == 0.3` is ______. *(M · 7.3)*

**Answer.** `False`. *Why:* the sum is 0.30000000000000004.

**Q27.** `True + True + True` is ______. *(M · 7.4)*

**Answer.** `3`. *Why:* True counts as 1.

**Q28.** A function call is replaced in its line by its ______. *(E · 7.1)*

**Answer.** return value. *Why:* Python works from the inside out.

**Q29.** `print()` with no values writes ______. *(E · 7.7)*

**Answer.** an empty line. *Why:* only its new line.

**Q30.** Python's word for a type is a ______; `type()` shows it as `<class 'int'>`. *(M · 7.2)*

**Answer.** class. *Why:* in this book, "type" is enough.

