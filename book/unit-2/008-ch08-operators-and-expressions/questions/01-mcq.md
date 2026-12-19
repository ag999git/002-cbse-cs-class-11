# Chapter 8: Operators and Expressions: Multiple-choice questions (42)

*Chapter 8 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

## Ideas

**Q1.** Which operator gives the remainder of a division? (a) `/` (b) `//` (c) `%` (d) `**` *(E · 8.2)*

**Answer.** (c) `%`. *Why:* `%` is the modulus: what is left over after floor division.

**Q2.** Which operator always gives a `float`? (a) `//` (b) `/` (c) `%` (d) `*` *(E · 8.2)*

**Answer.** (b) `/`. *Why:* `/` gives the exact answer, as a float, even when it is whole: `6 / 2` is `3.0`.

**Q3.** `^` in Python means: (a) power (b) XOR (bitwise) (c) not equal (d) floor division *(M · 8.2)*

**Answer.** (b) XOR (bitwise). *Why:* `^` works on bits (XOR); power is `**`.

**Q4.** Which of these is a unary operator? (a) `and` (b) `not` (c) `==` (d) `in` *(E · 8.1)*

**Answer.** (b) `not`. *Why:* `not` takes one operand; the others take two.

**Q5.** Which operator is used to compare two values for equality? (a) `=` (b) `==` (c) `is` (d) `:=` *(E · 8.3)*

**Answer.** (b) `==`. *Why:* `==` compares values; `=` assigns; `is` asks about the object.

**Q6.** The value of a relational expression is always of type: (a) `int` (b) `str` (c) `bool` (d) the type of its operands *(E · 8.3)*

**Answer.** (c) `bool`. *Why:* A comparison answers yes or no: `True` or `False`.

**Q7.** Which operator has the HIGHEST precedence? (a) `*` (b) `+` (c) `**` (d) `and` *(E · 8.7)*

**Answer.** (c) `**`. *Why:* `**` is level 2, after brackets; `*` is 4, `+` 5, `and` 8.

**Q8.** Which operator has the LOWEST precedence? (a) `not` (b) `and` (c) `or` (d) `==` *(E · 8.7)*

**Answer.** (c) `or`. *Why:* `or` is level 9, the lowest of the chapter.

**Q9.** Which operator groups from the right? (a) `-` (b) `//` (c) `**` (d) `%` *(M · 8.7)*

**Answer.** (c) `**`. *Why:* `2 ** 3 ** 2` is `2 ** 9`: the right power is worked out first.

**Q10.** `x += 3` is the same as: (a) `x = 3` (b) `x = x + 3` (c) `x == x + 3` (d) `x + 3` *(E · 8.5)*

**Answer.** (b) `x = x + 3`. *Why:* Augmented assignment: work out `x + 3`, then tie `x` to it.

**Q11.** Which of these is NOT an assignment operator? (a) `+=` (b) `//=` (c) `==` (d) `**=` *(E · 8.5)*

**Answer.** (c) `==`. *Why:* `==` compares; the others assign.

**Q12.** Which identity check is right for "no value"? (a) `x == None` (b) `x is None` (c) `x = None` (d) `x in None` *(M · 8.6)*

**Answer.** (b) `x is None`. *Why:* There is one `None` object; Python's style guide asks for `is None`.

**Q13.** Which membership test is `True`? (a) `"P" in "python"` (b) `3 in [1, 2]` (c) `"th" in "python"` (d) `[1] in [1, 2]` *(M · 8.6)*

**Answer.** (c) `"th" in "python"`. *Why:* "th" appears in "python"; capital P does not; 3 and [1] are not items.

**Q14.** In `A and B`, when is `B` NOT worked out? (a) when A counts as true (b) when A counts as false (c) never (d) always *(M · 8.4)*

**Answer.** (b) when A counts as false. *Why:* If A is false, `and` is already false: short-circuit.

**Q15.** In `A or B`, when is `B` NOT worked out? (a) when A counts as true (b) when A counts as false (c) never (d) always *(M · 8.4)*

**Answer.** (a) when A counts as true. *Why:* If A is true, `or` is already true.

**Q16.** Which value counts as false? (a) `"0"` (b) `[0]` (c) `0.0` (d) `" "` *(M · 8.4)*

**Answer.** (c) `0.0`. *Why:* Zero is false; `"0"`, `[0]` and `" "` are not empty, so they count as true.

**Q17.** Python converts `int` to `float` by itself in `4 + 0.5`. This is called: (a) explicit conversion (b) type promotion (coercion) (c) casting (d) rounding *(M · 8.7)*

**Answer.** (b) type promotion (coercion). *Why:* Implicit conversion to the wider type: type promotion, or coercion.

**Q18.** Which of these stops with a `TypeError`? (a) `"5" * 3` (b) `"5" + "3"` (c) `"10" + 5` (d) `5 + 3.0` *(E · 8.7)*

**Answer.** (c) `"10" + 5`. *Why:* Python never mixes text and numbers by itself.

**Q19.** Which is an operand in `total = price * qty`? (a) `*` (b) `=` (c) `qty` (d) the whole line *(E · 8.1)*

**Answer.** (c) `qty`. *Why:* Operands are the values operators work on: `price` and `qty`.

**Q20.** `x++` in Python gives: (a) x + 1 (b) a SyntaxError (c) x (d) 0 *(E · 8.5)*

**Answer.** (b) a SyntaxError. *Why:* Python has no `++`; write `x += 1`.

## Values

**Q21.** What is the value of `11 // 3 + 11 % 3`? (a) `5` (b) `6` (c) `4` (d) `5.666666666666666` *(E · 8.2)*

**Answer.** (a) `5`. *Why:* `11 // 3 + 11 % 3` → `3 + 11 % 3` → `3 + 2` → `5`.

**Q22.** What is the value of `20 / 4 * 2`? (a) `11.0` (b) `9.0` (c) `10.0` *(E · 8.2)*

**Answer.** (c) `10.0`. *Why:* `20 / 4 * 2` → `5.0 * 2` → `10.0`.

**Q23.** What is the value of `2 ** 4 // 3`? (a) `5.333333333333333` (b) `2` (c) `6` (d) `5` *(M · 8.2)*

**Answer.** (d) `5`. *Why:* `2 ** 4 // 3` → `16 // 3` → `5`.

**Q24.** What is the value of `9 % 4 ** 2`? (a) `10` (b) `9` (c) `2` (d) `0` *(M · 8.7)*

**Answer.** (b) `9`. *Why:* `9 % 4 ** 2` → `9 % 16` → `9`.

**Q25.** What is the value of `-11 // 4`? (a) `-2.75` (b) `-3` (c) `-2` (d) `-4` *(M · 8.2)*

**Answer.** (b) `-3`. *Why:* `-11 // 4` → `-3` (−11 ÷ 4 is −2.75; `//` goes down to the floor below it, −3).

**Q26.** What is the value of `-11 % 4`? (a) `1` (b) `2` (c) `-3` (d) `0` *(H · 8.2)*

**Answer.** (a) `1`. *Why:* `-11 % 4` → `1` (by the rule a == (a // b) * b + a % b: −11 // 4 is −3, (−3) × 4 is −12, and −11 is 1 more than −12).

**Q27.** What is the value of `7 - 2 * 3 + 1`? (a) `2` (b) `1` (c) `3` *(E · 8.7)*

**Answer.** (a) `2`. *Why:* `7 - 2 * 3 + 1` → `7 - 6 + 1` → `1 + 1` → `2`.

**Q28.** What is the value of `(7 - 2) * (3 + 1)`? (a) `21` (b) `20` (c) `19` *(E · 8.7)*

**Answer.** (b) `20`. *Why:* `(7 - 2) * (3 + 1)` → `5 * (3 + 1)` → `5 * 4` → `20`.

**Q29.** What is the value of `100 // 7 % 3`? (a) `4` (b) `2.2857142857142865` (c) `2` (d) `3` *(M · 8.7)*

**Answer.** (c) `2`. *Why:* `100 // 7 % 3` → `14 % 3` → `2`.

**Q30.** What is the value of `2 * 3 ** 2`? (a) `19` (b) `17` (c) `18` (d) `12` *(E · 8.7)*

**Answer.** (c) `18`. *Why:* `2 * 3 ** 2` → `2 * 9` → `18`.

**Q31.** What is the value of `(2 * 3) ** 2`? (a) `36` (b) `37` (c) `12` (d) `35` *(E · 8.7)*

**Answer.** (a) `36`. *Why:* `(2 * 3) ** 2` → `6 ** 2` → `36`.

**Q32.** What is the value of `4 ** 0.5 + 1`? (a) `4.0` (b) `3.0` (c) `2.0` *(M · 8.2)*

**Answer.** (b) `3.0`. *Why:* `4 ** 0.5 + 1` → `2.0 + 1` → `3.0`.

**Q33.** What is the value of `15 / 3 // 2`? (a) `2.5` (b) `1.0` (c) `2.0` (d) `3.0` *(M · 8.2)*

**Answer.** (c) `2.0`. *Why:* `15 / 3 // 2` → `5.0 // 2` → `2.0`.

**Q34.** What is the value of `17 % 5 * 2 + 1`? (a) `5` (b) `7` (c) `6` (d) `4` *(M · 8.7)*

**Answer.** (a) `5`. *Why:* `17 % 5 * 2 + 1` → `2 * 2 + 1` → `4 + 1` → `5`.

**Q35.** What is the value of `3 + 4 * 5 - 6 / 2`? (a) `21.0` (b) `19.0` (c) `20.0` *(M · 8.7)*

**Answer.** (c) `20.0`. *Why:* `3 + 4 * 5 - 6 / 2` → `3 + 20 - 6 / 2` → `3 + 20 - 3.0` → `23 - 3.0` → `20.0`.

**Q36.** What is the value of `-3 ** 2`? (a) `-6` (b) `-8` (c) `-9` (d) `9` *(H · 8.7)*

**Answer.** (c) `-9`. *Why:* `-3 ** 2` → `-9` (`**` is stronger than the unary minus, so it is −(3 ** 2)).

**Q37.** What is the value of `(-3) ** 2`? (a) `-6` (b) `9` (c) `10` (d) `8` *(M · 8.7)*

**Answer.** (b) `9`. *Why:* `(-3) ** 2` → `9` (one operator, worked out at once).

**Q38.** What is the value of `2 ** -2`? (a) `-0.75` (b) `0.25` (c) `1.25` (d) `-4` *(H · 8.2)*

**Answer.** (b) `0.25`. *Why:* `2 ** -2` → `0.25` (a negative power gives a float: 1 ÷ 2² = 0.25).

**Q39.** What is the value of `10 - 3 - 2`? (a) `6` (b) `5` (c) `4` *(E · 8.7)*

**Answer.** (b) `5`. *Why:* `10 - 3 - 2` → `7 - 2` → `5`.

**Q40.** What is the value of `64 // 4 // 2`? (a) `8.0` (b) `8` (c) `9` (d) `7` *(M · 8.7)*

**Answer.** (b) `8`. *Why:* `64 // 4 // 2` → `16 // 2` → `8`.

**Q41.** What is the value of `2 ** 2 ** 3`? (a) `256` (b) `257` (c) `64` (d) `16` *(H · 8.7)*

**Answer.** (a) `256`. *Why:* `2 ** 2 ** 3` → `2 ** 8` → `256`.

**Q42.** What is the value of `7 / 2 * 2`? (a) `7.0` (b) `8.0` (c) `6.0` *(M · 8.2)*

**Answer.** (a) `7.0`. *Why:* `7 / 2 * 2` → `3.5 * 2` → `7.0`.

