# Chapter 7: Data Types, Input and Output: Convert it (30)

*Chapter 7 · Questions (online). Half a mark each. Give the value Python returns, or the error it stops with. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** What does `int(6.999)` give? *(E · 7.9)*

**Answer.** `6`: int() cuts off the fraction, towards 0.

**Q2.** What does `int(-0.5)` give? *(E · 7.9)*

**Answer.** `0`: int() cuts off the fraction, towards 0.

**Q3.** What does `int("-15")` give? *(E · 7.9)*

**Answer.** `-15`: converted.

**Q4.** What does `int(" 8 ")` give? *(E · 7.9)*

**Answer.** `8`: converted.

**Q5.** What does `int("8.0")` give? *(E · 7.9)*

**Answer.** `ValueError`: int() of a string needs a whole number in digits; the point is not allowed (float("8.0") works).

**Q6.** What does `int(True)` give? *(E · 7.9)*

**Answer.** `1`: converted.

**Q7.** What does `int([])` give? *(E · 7.9)*

**Answer.** `TypeError`: a list has no number: this type cannot be converted at all.

**Q8.** What does `float(3)` give? *(E · 7.9)*

**Answer.** `3.0`: converted.

**Q9.** What does `float("-2.25")` give? *(E · 7.9)*

**Answer.** `-2.25`: converted.

**Q10.** What does `float("1e-3")` give? *(E · 7.9)*

**Answer.** `0.001`: converted.

**Q11.** What does `float("ten")` give? *(E · 7.9)*

**Answer.** `ValueError`: float() needs digits; the word ten is not a number to Python.

**Q12.** What does `float(False)` give? *(E · 7.9)*

**Answer.** `0.0`: converted.

**Q13.** What does `float(None)` give? *(E · 7.9)*

**Answer.** `TypeError`: None has no number: this type cannot be converted at all.

**Q14.** What does `str(0.5)` give? *(E · 7.9)*

**Answer.** `'0.5'`: str() writes the value as Python shows it.

**Q15.** What does `str(-3)` give? *(E · 7.9)*

**Answer.** `'-3'`: str() writes the value as Python shows it.

**Q16.** What does `str(True)` give? *(E · 7.9)*

**Answer.** `'True'`: str() writes the value as Python shows it.

**Q17.** What does `str([1, 2])` give? *(E · 7.9)*

**Answer.** `'[1, 2]'`: str() writes the value as Python shows it.

**Q18.** What does `str(None)` give? *(E · 7.9)*

**Answer.** `'None'`: str() writes the value as Python shows it.

**Q19.** What does `bool(-0.0)` give? *(E · 7.9)*

**Answer.** `False`: False only for zero, empty and None.

**Q20.** What does `bool(0.001)` give? *(E · 7.9)*

**Answer.** `True`: not zero and not empty, so True.

**Q21.** What does `bool("None")` give? *(E · 7.9)*

**Answer.** `True`: not zero and not empty, so True.

**Q22.** What does `bool([None])` give? *(E · 7.9)*

**Answer.** `True`: not zero and not empty, so True.

**Q23.** What does `bool(())` give? *(E · 7.9)*

**Answer.** `False`: False only for zero, empty and None.

**Q24.** What does `bool({})` give? *(E · 7.9)*

**Answer.** `False`: False only for zero, empty and None.

**Q25.** What does `complex(4)` give? *(E · 7.9)*

**Answer.** `(4+0j)`: converted.

**Q26.** What does `complex("2-3j")` give? *(E · 7.9)*

**Answer.** `(2-3j)`: converted.

**Q27.** What does `complex("2 - 3j")` give? *(E · 7.9)*

**Answer.** `ValueError`: complex() of a string allows no spaces around the sign: complex("2-3j") works.

**Q28.** What does `int(float("9.9"))` give? *(E · 7.9)*

**Answer.** `9`: from the inside out.

**Q29.** What does `float(int("9"))` give? *(E · 7.9)*

**Answer.** `9.0`: from the inside out.

**Q30.** What does `str(int(4.9))` give? *(E · 7.9)*

**Answer.** `'4'`: str() writes the value as Python shows it.

