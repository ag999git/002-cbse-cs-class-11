# Chapter 7: Data Types, Input and Output: Multiple-choice questions (45)

*Chapter 7 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

## Ideas (7.1–7.9)

**Q1.** Which built-in function gives the identity number of an object? (a) `type()` (b) `id()` (c) `len()` (d) `abs()` *(E · 7.6)*

**Answer.** (b) `id()`. *Why:* `id()` gives the identity; `type()` the type; `len()` the number of items.

**Q2.** Which of these types is mutable? (a) `str` (b) `tuple` (c) `dict` (d) `int` *(E · 7.6)*

**Answer.** (c) `dict`. *Why:* of the syllabus types, only `list` and `dict` can be changed in place.

**Q3.** Which of these is NOT a sequence? (a) `str` (b) `list` (c) `tuple` (d) `dict` *(E · 7.5)*

**Answer.** (d) `dict`. *Why:* a dictionary has keys, not positions: it is a mapping.

**Q4.** Python's mapping type is: (a) `list` (b) `dict` (c) `tuple` (d) `set` *(E · 7.5)*

**Answer.** (b) `dict`. *Why:* each key leads to one value.

**Q5.** A list has 6 items. The position of its last item is: (a) 6 (b) 5 (c) 0 (d) −6 *(E · 7.5)*

**Answer.** (b) 5. *Why:* positions start at 0, so the last is one less than the number of items.

**Q6.** `None` means: (a) zero (b) an empty string (c) that no value exists (d) False *(E · 7.4)*

**Answer.** (c) that no value exists. *Why:* None is about whether a value exists, not about its size (7.4).

**Q7.** Which statement changes an object in place? (a) `x = x + 1` (b) `marks[0] = 95` (c) `name = "Riya"` (d) `t = (1, 2)` *(M · 7.6)*

**Answer.** (b) `marks[0] = 95`. *Why:* it changes one item inside the same list; the others tie a name to a new object.

**Q8.** Which conversion is asked for by the programmer? (a) implicit (b) explicit (c) automatic (d) coercion *(E · 7.9)*

**Answer.** (b) explicit. *Why:* explicit conversion (type casting) is written by the programmer, as `int("16")`; coercion is the other name for implicit conversion.

**Q9.** `input()` waits until the user: (a) types a digit (b) presses Enter (c) types a space (d) stops typing for a second *(E · 7.8)*

**Answer.** (b) presses Enter. *Why:* Enter ends the input; everything typed before it is returned (7.8).

**Q10.** A value is called the ______ of a function when it is given inside the brackets of the call. (a) return value (b) argument (c) type (d) identity *(E · 7.1)*

**Answer.** (b) argument. *Why:* an argument goes in; a return value comes back (7.1).

**Q11.** Which function is in a module, not built in? (a) `print()` (b) `round()` (c) `math.sqrt()` (d) `len()` *(E · 7.1)*

**Answer.** (c) `math.sqrt()`. *Why:* the module name in front shows it: `math` must be imported first (Chapter 16).

**Q12.** Which type would you choose for a phone's PIN, such as 0472? (a) `int` (b) `float` (c) `str` (d) `bool` *(M · 7.5)*

**Answer.** (c) `str`. *Why:* nobody does arithmetic with a PIN, and as an `int` the leading 0 would be lost.

**Q13.** Which is an ordered collection that cannot be changed? (a) `list` (b) `tuple` (c) `dict` (d) `set` *(E · 7.5)*

**Answer.** (b) `tuple`. *Why:* a tuple keeps its items in order, but it is immutable.

**Q14.** The error Python gives for `int("4.5")` is: (a) TypeError (b) ValueError (c) NameError (d) SyntaxError *(M · 7.9)*

**Answer.** (b) ValueError. *Why:* the type is right (a string), but the characters are not a whole number.

**Q15.** The error Python gives for `int(None)` is: (a) TypeError (b) ValueError (c) NameError (d) OverflowError *(M · 7.9)*

**Answer.** (a) TypeError. *Why:* None has no number at all: this type cannot be converted.

## Values (decided by Python)

**Q16.** The type of `2.5e2` is: (a) `float` (b) `dict` (c) `str` (d) `tuple` *(E · 7.2–7.5)*

**Answer.** (a) `float`. *Why:* the e-notation always gives a float.

**Q17.** The type of `"3.14"` is: (a) `complex` (b) `NoneType` (c) `str` (d) `float` *(E · 7.2–7.5)*

**Answer.** (c) `str`. *Why:* it is in quotes, so it is text, whatever the characters look like.

**Q18.** The type of `-0` is: (a) `bool` (b) `str` (c) `int` (d) `float` *(E · 7.2–7.5)*

**Answer.** (c) `int`. *Why:* a whole number: digits only, no point.

**Q19.** The type of `4j` is: (a) `list` (b) `str` (c) `float` (d) `complex` *(E · 7.2–7.5)*

**Answer.** (d) `complex`. *Why:* the j marks an imaginary part.

**Q20.** The type of `False` is: (a) `bool` (b) `tuple` (c) `float` (d) `dict` *(E · 7.2–7.5)*

**Answer.** (a) `bool`. *Why:* only True and False are bool values, written with a capital letter and no quotes.

**Q21.** The type of `(7,)` is: (a) `float` (b) `str` (c) `tuple` (d) `complex` *(E · 7.2–7.5)*

**Answer.** (c) `tuple`. *Why:* the comma makes a tuple of one item, even inside round brackets.

**Q22.** The type of `{"a": 1}` is: (a) `str` (b) `int` (c) `dict` (d) `float` *(E · 7.2–7.5)*

**Answer.** (c) `dict`. *Why:* key: value pairs in curly brackets make a dictionary.

**Q23.** The type of `7.` is: (a) `float` (b) `bool` (c) `list` (d) `complex` *(E · 7.2–7.5)*

**Answer.** (a) `float`. *Why:* it has a decimal point.

**Q24.** The type of `1_00_000` is: (a) `dict` (b) `NoneType` (c) `float` (d) `int` *(E · 7.2–7.5)*

**Answer.** (d) `int`. *Why:* Python ignores the underscores in a number; a whole number is an int.

**Q25.** The type of `[None]` is: (a) `dict` (b) `list` (c) `float` (d) `bool` *(E · 7.2–7.5)*

**Answer.** (b) `list`. *Why:* square brackets make a list.

**Q26.** `round(4.5)` gives: (a) `3` (b) `4.0` (c) `4` (d) `8` *(M · 7.1–7.9)*

**Answer.** (c) `4`. *Why:* exact halves go to the even neighbour.

**Q27.** `round(5.5)` gives: (a) `6.0` (b) `7` (c) `6` (d) `12` *(M · 7.1–7.9)*

**Answer.** (c) `6`. *Why:* exact halves go to the even neighbour.

**Q28.** `int(-3.99)` gives: (a) `-3` (b) `-6` (c) `-2` (d) `-3.0` *(M · 7.1–7.9)*

**Answer.** (a) `-3`. *Why:* int() cuts off the fraction, towards 0.

**Q29.** `float("3")` gives: (a) `3.0` (b) `0.3` (c) `3.5` (d) `3` *(M · 7.1–7.9)*

**Answer.** (a) `3.0`. *Why:* float() of a whole number gives a point.

**Q30.** `bool([])` gives: (a) `0` (b) `False` (c) `None` (d) `True` *(M · 7.1–7.9)*

**Answer.** (b) `False`. *Why:* an empty list counts as False.

**Q31.** `bool([[]])` gives: (a) `True` (b) `0` (c) `None` (d) `False` *(M · 7.1–7.9)*

**Answer.** (a) `True`. *Why:* the list holds one item (an empty list), so it is not empty.

**Q32.** `str(3.0)` gives: (a) `3.0` (b) `'3.0'` (c) `'3'` (d) `'3.00'` *(M · 7.1–7.9)*

**Answer.** (b) `'3.0'`. *Why:* str() writes the float as Python shows it.

**Q33.** `len("New Delhi")` gives: (a) `9.0` (b) `10` (c) `8` (d) `9` *(M · 7.1–7.9)*

**Answer.** (d) `9`. *Why:* the space is a character too.

**Q34.** `abs(-0.5)` gives: (a) `0.5` (b) `0.05` (c) `0` (d) `1.0` *(M · 7.1–7.9)*

**Answer.** (a) `0.5`. *Why:* abs() drops the minus sign.

**Q35.** `type(3 + 4.0).__name__` gives: (a) `TypeError` (b) `'complex'` (c) `'float'` (d) `'int'` *(M · 7.1–7.9)*

**Answer.** (c) `'float'`. *Why:* an int with a float gives a float (implicit conversion).

**Q36.** `round(7.256, 1)` gives: (a) `7.3` (b) `7` (c) `0.73` (d) `7.8` *(M · 7.1–7.9)*

**Answer.** (a) `7.3`. *Why:* one digit is kept after the point.

**Q37.** `int(True) + int(False)` gives: (a) `0` (b) `1` (c) `2` (d) `1.0` *(M · 7.1–7.9)*

**Answer.** (b) `1`. *Why:* True counts as 1 and False as 0.

**Q38.** `[10, 20, 30][2]` gives: (a) `29` (b) `60` (c) `30.0` (d) `30` *(M · 7.1–7.9)*

**Answer.** (d) `30`. *Why:* position 2 is the third item.

**Q39.** `{"x": 5, "y": 7}["y"]` gives: (a) `8` (b) `7` (c) `7.0` (d) `14` *(M · 7.1–7.9)*

**Answer.** (b) `7`. *Why:* the key "y" leads to 7.

**Q40.** `(4, 5, 6)[-1]` gives: (a) `6` (b) `7` (c) `6.0` (d) `12` *(M · 7.1–7.9)*

**Answer.** (a) `6`. *Why:* position −1 is the last item (Chapter 12).

**Q41.** `"Hi" * 3` gives: (a) `'HiHiHi'` (b) `TypeError` (c) `'Hi Hi Hi'` (d) `'Hi3'` *(M · 7.1–7.9)*

**Answer.** (a) `'HiHiHi'`. *Why:* * with a string repeats it.

**Q42.** `len(str(12345))` gives: (a) `6` (b) `10` (c) `5.0` (d) `5` *(M · 7.1–7.9)*

**Answer.** (d) `5`. *Why:* str() makes the five characters 1, 2, 3, 4, 5.

**Q43.** `float("  2.50 ")` gives: (a) `2` (b) `3.0` (c) `0.25` (d) `2.5` *(M · 7.1–7.9)*

**Answer.** (d) `2.5`. *Why:* spaces at the two ends are allowed.

**Q44.** `int("0042")` gives: (a) `43` (b) `41` (c) `84` (d) `42` *(M · 7.1–7.9)*

**Answer.** (d) `42`. *Why:* int() of a string accepts leading zeros.

**Q45.** `bool(0.0)` gives: (a) `True` (b) `0` (c) `False` (d) `None` *(M · 7.1–7.9)*

**Answer.** (c) `False`. *Why:* 0.0 is a zero, so False.

