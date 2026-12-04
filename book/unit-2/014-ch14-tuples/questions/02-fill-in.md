# Chapter 14: Tuples: Fill in the blanks (30)

*Chapter 14 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** The items of a tuple are written between ______ brackets. *(E · 14.1)*

**Answer.** round

**Q2.** A tuple cannot be changed after it is made: it is ______. *(E · 14.4)*

**Answer.** immutable

**Q3.** `len((3, 6, 9, 12))` is ______. *(E · 14.1)*

**Answer.** `4`

**Q4.** `(3, 6, 9)[-1]` is ______. *(E · 14.3)*

**Answer.** `9`

**Q5.** `(3, 6, 9)[:2]` is ______. *(E · 14.3)*

**Answer.** `(3, 6)`

**Q6.** A one-item tuple of the number 8 is written ______. *(E · 14.2)*

**Answer.** `(8,)`

**Q7.** `tuple()` with nothing in its brackets gives ______. *(E · 14.2)*

**Answer.** `()`

**Q8.** `tuple("hi")` is ______. *(E · 14.2)*

**Answer.** `('h', 'i')`

**Q9.** `(1,) + (2,)` is ______. *(E · 14.3)*

**Answer.** `(1, 2)`

**Q10.** `("ab",) * 2` is ______. *(M · 14.3)*

**Answer.** `('ab', 'ab')`

**Q11.** `("ab") * 2` is ______. *(M · 14.2)*

**Answer.** `'abab'`

**Q12.** `7 not in (1, 7)` is ______. *(E · 14.3)*

**Answer.** `False`

**Q13.** The only two methods of a tuple are `count()` and ______. *(E · 14.5)*

**Answer.** `index()`

**Q14.** `(2, 5, 2, 2).count(2)` is ______. *(E · 14.5)*

**Answer.** `3`

**Q15.** `(2, 5, 2).index(5)` is ______. *(E · 14.5)*

**Answer.** `1`

**Q16.** `sum((10, 20, 5))` is ______. *(E · 14.5)*

**Answer.** `35`

**Q17.** `tuple(sorted((3, 1, 2)))` is ______. *(M · 14.5)*

**Answer.** `(1, 2, 3)`

**Q18.** Putting several values into one tuple, as in `t = 1, 2`, is called ______. *(E · 14.6)*

**Answer.** packing

**Q19.** Giving the items of a tuple to as many names, as in `a, b = t`, is called ______. *(E · 14.6)*

**Answer.** unpacking

**Q20.** After `a, b = 5, 9` and `a, b = b, a`, `a` is ______. *(E · 14.6)*

**Answer.** `9`

**Q21.** `divmod(23, 4)` is ______. *(E · 14.6)*

**Answer.** `(5, 3)`

**Q22.** A tuple whose items are tuples is called a ______ tuple. *(E · 14.7)*

**Answer.** nested

**Q23.** `((1, 2), (3, 4))[0][1]` is ______. *(E · 14.7)*

**Answer.** `2`

**Q24.** `len(((),))` is ______. *(M · 14.7)*

**Answer.** `1`

**Q25.** `"x=5".partition("=")` is ______. *(E · 14.8)*

**Answer.** `('x', '=', '5')`

**Q26.** `partition()` always gives a tuple of ______ strings. *(E · 14.8)*

**Answer.** 3

**Q27.** `(4, 8)[2]` stops the program with an ______. *(E · 14.3)*

**Answer.** `IndexError`

**Q28.** `(4, 8).index(5)` stops the program with a ______. *(M · 14.5)*

**Answer.** `ValueError`

**Q29.** `(4, 8) + 5` stops the program with a ______. *(M · 14.3)*

**Answer.** `TypeError`

**Q30.** A list that must grow is kept as a list; a fixed record is kept as a ______. *(E · 14.10)*

**Answer.** tuple

