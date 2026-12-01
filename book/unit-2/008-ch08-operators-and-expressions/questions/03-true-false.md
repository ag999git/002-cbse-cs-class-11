# Chapter 8: Operators and Expressions: True or false (35)

*Chapter 8 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** `//` always rounds towards 0. *(E · 8.2)*

**Answer.** False. *Why:* it goes down: `-7 // 2` is −4; `int()` cuts towards 0.

**Q2.** `and` and `or` always give `True` or `False`. *(E · 8.4)*

**Answer.** False. *Why:* `0 or 5` gives 5: they give back an operand.

**Q3.** `not` always gives a `bool`. *(E · 8.4)*

**Answer.** True. *Why:* `not 5` is False, `not ""` is True.

**Q4.** `=>` is an operator in Python. *(E · 8.3)*

**Answer.** False. *Why:* it is written `>=`.

**Q5.** `x += 1` and `x = x + 1` give the same value for a number. *(E · 8.5)*

**Answer.** True. *Why:* augmented assignment is a short form.

**Q6.** `is` should be used to compare two numbers. *(E · 8.6)*

**Answer.** False. *Why:* compare values with `==`; `is` mainly with None.

**Q7.** Brackets are always worked out first. *(E · 8.7)*

**Answer.** True. *Why:* they are level 1.

**Q8.** `**` is worked out before unary minus in `-2 ** 2`. *(E · 8.7)*

**Answer.** True. *Why:* so it is −4.

**Q9.** `%` gives a float when one operand is a float. *(E · 8.2)*

**Answer.** True. *Why:* `7.5 % 2` is 1.5.

**Q10.** A chain `a < b < c` means `a < b and b < c`. *(E · 8.3)*

**Answer.** True. *Why:* both comparisons must hold.

**Q11.** `11 // 3 + 11 % 3` is `5`. *(E · 8.2)*

**Answer.** True. *Why:* `11 // 3 + 11 % 3` → `3 + 11 % 3` → `3 + 2` → `5`.

**Q12.** `20 / 4 * 2` is `10.0`. *(E · 8.2)*

**Answer.** True. *Why:* `20 / 4 * 2` → `5.0 * 2` → `10.0`.

**Q13.** `2 ** 4 // 3` is `5`. *(M · 8.2)*

**Answer.** True. *Why:* `2 ** 4 // 3` → `16 // 3` → `5`.

**Q14.** `9 % 4 ** 2` is `0`. *(M · 8.7)*

**Answer.** False. *Why:* `9 % 4 ** 2` → `9 % 16` → `9`; the value is `9`.

**Q15.** `-11 // 4` is `-2.75`. *(M · 8.2)*

**Answer.** False. *Why:* `-11 // 4` → `-3` (−11 ÷ 4 is −2.75; `//` goes down to the floor below it, −3); the value is `-3`.

**Q16.** `-11 % 4` is `1`. *(H · 8.2)*

**Answer.** True. *Why:* `-11 % 4` → `1` (by the rule a == (a // b) * b + a % b: −11 // 4 is −3, (−3) × 4 is −12, and −11 is 1 more than −12).

**Q17.** `7 - 2 * 3 + 1` is `2`. *(E · 8.7)*

**Answer.** True. *Why:* `7 - 2 * 3 + 1` → `7 - 6 + 1` → `1 + 1` → `2`.

**Q18.** `(7 - 2) * (3 + 1)` is `20`. *(E · 8.7)*

**Answer.** True. *Why:* `(7 - 2) * (3 + 1)` → `5 * (3 + 1)` → `5 * 4` → `20`.

**Q19.** `100 // 7 % 3` is `2`. *(M · 8.7)*

**Answer.** True. *Why:* `100 // 7 % 3` → `14 % 3` → `2`.

**Q20.** `2 * 3 ** 2` is `18`. *(E · 8.7)*

**Answer.** True. *Why:* `2 * 3 ** 2` → `2 * 9` → `18`.

**Q21.** `(2 * 3) ** 2` is `12`. *(E · 8.7)*

**Answer.** False. *Why:* `(2 * 3) ** 2` → `6 ** 2` → `36`; the value is `36`.

**Q22.** `4 ** 0.5 + 1` is `3.0`. *(M · 8.2)*

**Answer.** True. *Why:* `4 ** 0.5 + 1` → `2.0 + 1` → `3.0`.

**Q23.** `15 / 3 // 2` is `2.5`. *(M · 8.2)*

**Answer.** False. *Why:* `15 / 3 // 2` → `5.0 // 2` → `2.0`; the value is `2.0`.

**Q24.** `17 % 5 * 2 + 1` is `5`. *(M · 8.7)*

**Answer.** True. *Why:* `17 % 5 * 2 + 1` → `2 * 2 + 1` → `4 + 1` → `5`.

**Q25.** `3 + 4 * 5 - 6 / 2` is `20.0`. *(M · 8.7)*

**Answer.** True. *Why:* `3 + 4 * 5 - 6 / 2` → `3 + 20 - 6 / 2` → `3 + 20 - 3.0` → `23 - 3.0` → `20.0`.

**Q26.** `-3 ** 2` is `-9`. *(H · 8.7)*

**Answer.** True. *Why:* `-3 ** 2` → `-9` (`**` is stronger than the unary minus, so it is −(3 ** 2)).

**Q27.** `(-3) ** 2` is `-6`. *(M · 8.7)*

**Answer.** False. *Why:* `(-3) ** 2` → `9` (one operator, worked out at once); the value is `9`.

**Q28.** `2 ** -2` is `-4`. *(H · 8.2)*

**Answer.** False. *Why:* `2 ** -2` → `0.25` (a negative power gives a float: 1 ÷ 2² = 0.25); the value is `0.25`.

**Q29.** `10 - 3 - 2` is `5`. *(E · 8.7)*

**Answer.** True. *Why:* `10 - 3 - 2` → `7 - 2` → `5`.

**Q30.** `64 // 4 // 2` is `8.0`. *(M · 8.7)*

**Answer.** False. *Why:* `64 // 4 // 2` → `16 // 2` → `8`; the value is `8`.

**Q31.** `2 ** 2 ** 3` is `16`. *(H · 8.7)*

**Answer.** False. *Why:* `2 ** 2 ** 3` → `2 ** 8` → `256`; the value is `256`.

**Q32.** `7 / 2 * 2` is `7.0`. *(M · 8.2)*

**Answer.** True. *Why:* `7 / 2 * 2` → `3.5 * 2` → `7.0`.

**Q33.** `5 % 2 == 1` is `False`. *(E · 8.3)*

**Answer.** False. *Why:* `5 % 2 == 1` → `1 == 1` → `True`; the value is `True`.

**Q34.** `3 * 4 > 10 and 5 < 2` is `False`. *(M · 8.4)*

**Answer.** True. *Why:* `3 * 4 > 10 and 5 < 2` → `12 > 10 and 5 < 2` → `True and 5 < 2` → `5 < 2` → `False`.

**Q35.** `not 4 > 3 or 2 > 1` is `True`. *(M · 8.4)*

**Answer.** True. *Why:* `not 4 > 3 or 2 > 1` → `not True or 2 > 1` → `False or 2 > 1` → `2 > 1` → `True`.

