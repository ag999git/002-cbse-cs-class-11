# Chapter 8: Operators and Expressions: Fill in the blanks (30)

*Chapter 8 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** The operator `______` gives the whole-number part of a division, going down to the floor. *(E · 8.2)*

**Answer.** `//`. *Why:* floor division.

**Q2.** `7 ______ 2` gives 1, the remainder. *(E · 8.2)*

**Answer.** `%`. *Why:* the modulus.

**Q3.** `______` and `______` are the identity operators. *(E · 8.6)*

**Answer.** `is`, `is not`. *Why:* they ask about the object.

**Q4.** `______` and `______` are the membership operators. *(E · 8.6)*

**Answer.** `in`, `not in`. *Why:* they ask whether a value is one of the items.

**Q5.** An operator with one operand is called a ______ operator. *(E · 8.1)*

**Answer.** unary. *Why:* `-5`, `not x`.

**Q6.** When two operators of the same level meet, Python works out the ______ one first (except `**`). *(E · 8.7)*

**Answer.** left. *Why:* associativity.

**Q7.** Not working out the right side of `and`/`or` when the left side decides is called ______ evaluation. *(E · 8.4)*

**Answer.** short-circuit. *Why:* `False and x` never looks at x.

**Q8.** Converting `int` to `float` by itself in `2 + 0.5` is ______ conversion. *(E · 8.7)*

**Answer.** implicit. *Why:* also called coercion or type promotion.

**Q9.** `x **= 2` means `x = ______`. *(E · 8.5)*

**Answer.** `x ** 2`. *Why:* every arithmetic operator has a short form.

**Q10.** The order of strength of operators is called ______. *(E · 8.7)*

**Answer.** precedence. *Why:* higher level first.

**Q11.** The value of `3 > 2 > 1` is ______. *(M · 8.3)*

**Answer.** `True`. *Why:* `3 > 2 > 1` → `True` (a chain: 3 > 2 and 2 > 1, both True).

**Q12.** The value of `1 < 3 > 2` is ______. *(H · 8.3)*

**Answer.** `True`. *Why:* `1 < 3 > 2` → `True` (a chain: 1 < 3 and 3 > 2, both True).

**Q13.** The value of `5 and 0 or 7` is ______. *(H · 8.4)*

**Answer.** `7`. *Why:* `5 and 0 or 7` → `0 or 7` → `7`.

**Q14.** The value of `0 and 5 or 0` is ______. *(H · 8.4)*

**Answer.** `0`. *Why:* `0 and 5 or 0` → `0 or 0` → `0`.

**Q15.** The value of `"a" or "b"` is ______. *(M · 8.4)*

**Answer.** `'a'`. *Why:* `"a" or "b"` → `'a'` ("a" is not empty, so it counts as true, and `or` gives it back).

**Q16.** The value of `"" and "b"` is ______. *(M · 8.4)*

**Answer.** `''`. *Why:* `"" and "b"` → `''` (the empty string counts as false, so `and` gives it back).

**Q17.** The value of `not ""` is ______. *(M · 8.4)*

**Answer.** `True`. *Why:* `not ""` → `True` (the empty string counts as false; `not` gives True).

**Q18.** The value of `10 > 5 and 10 % 5` is ______. *(H · 8.4)*

**Answer.** `0`. *Why:* `10 > 5 and 10 % 5` → `True and 10 % 5` → `10 % 5` → `0`.

**Q19.** The value of `"py" * 2 + "!"` is ______. *(E · 8.2)*

**Answer.** `'pypy!'`. *Why:* `"py" * 2 + "!"` → `'pypy' + '!'` → `'pypy!'` (`*` first (repeat), then `+` (join)).

**Q20.** The value of `"3" + "4"` is ______. *(E · 8.2)*

**Answer.** `'34'`. *Why:* `"3" + "4"` → `'34'` (two strings are joined, not added).

**Q21.** The value of `3 + 4.0` is ______. *(E · 8.7)*

**Answer.** `7.0`. *Why:* `3 + 4.0` → `7.0` (int + float gives a float).

**Q22.** The value of `True + True` is ______. *(M · 8.7)*

**Answer.** `2`. *Why:* `True + True` → `2` (`True` counts as 1 (type promotion: bool to int)).

**Q23.** The value of `9 // 2.0` is ______. *(M · 8.2)*

**Answer.** `4.0`. *Why:* `9 // 2.0` → `4.0` (`//` with a float gives a float: the floor of 4.5 is 4.0).

**Q24.** The value of `7.5 // 2` is ______. *(M · 8.2)*

**Answer.** `3.0`. *Why:* `7.5 // 2` → `3.0` (the floor of 3.75 is 3, as a float because 7.5 is a float).

**Q25.** The value of `2 + 3 * 2.0` is ______. *(M · 8.7)*

**Answer.** `8.0`. *Why:* `2 + 3 * 2.0` → `2 + 6.0` → `8.0`.

**Q26.** The value of `12 % 5 // 2` is ______. *(M · 8.7)*

**Answer.** `1`. *Why:* `12 % 5 // 2` → `2 // 2` → `1`.

**Q27.** The value of `1 + 2 * 3 ** 2 // 4` is ______. *(H · 8.7)*

**Answer.** `5`. *Why:* `1 + 2 * 3 ** 2 // 4` → `1 + 2 * 9 // 4` → `1 + 18 // 4` → `1 + 4` → `5`.

**Q28.** The value of `(1 + 2) * 3 ** 2 // 4` is ______. *(H · 8.7)*

**Answer.** `6`. *Why:* `(1 + 2) * 3 ** 2 // 4` → `(1 + 2) * 9 // 4` → `3 * 9 // 4` → `27 // 4` → `6`.

**Q29.** The value of `"ab" < "b"` is ______. *(M · 8.3)*

**Answer.** `True`. *Why:* `"ab" < "b"` → `True` (the first characters decide: a (97) comes before b (98)).

**Q30.** The value of `"Z" < "a" < "b"` is ______. *(H · 8.3)*

**Answer.** `True`. *Why:* `"Z" < "a" < "b"` → `True` (a chain: Z (90) < a (97) and a < b).

