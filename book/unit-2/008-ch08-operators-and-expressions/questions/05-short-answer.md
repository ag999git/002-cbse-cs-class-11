# Chapter 8: Operators and Expressions: Short-answer questions (25)

*Chapter 8 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** What is an operator? What is an operand? Give an example. *(2 marks · 8.1)*

**Answer.** An operator tells Python what to do with values; the values are its operands. In `a + 5`, `+` is the operator and `a` and 5 are the operands.

**Q2.** Differentiate between `/` and `//` with an example. *(2 marks · 8.2)*

**Answer.** `/` gives the exact quotient, always a float: `7 / 2` is 3.5. `//` gives the floor of it: `7 // 2` is 3, and `-7 // 2` is −4.

**Q3.** Why is `-11 // 4` equal to −3 and not −2? *(2 marks · 8.2)*

**Answer.** −11 ÷ 4 is −2.75; `//` goes down to the floor at or below it, which is −3. `int(-2.75)` would cut towards 0 and give −2.

**Q4.** Differentiate between `=` and `==`. *(2 marks · 8.3)*

**Answer.** `=` assigns: it ties a name to a value and gives no answer. `==` compares two values and gives True or False.

**Q5.** What does `"abc" < "abd"` give, and why? *(2 marks · 8.3)*

**Answer.** True: the first difference is c (99) and d (100), and 99 < 100.

**Q6.** Why should two floats not be compared with `==`? *(2 marks · 8.3)*

**Answer.** Floats are approximations in binary: `0.1 + 0.2 == 0.3` is False. Ask whether they are close: `abs(a - b) < 0.000001`.

**Q7.** Explain the three logical operators with an example of each. *(2 marks · 8.4)*

**Answer.** `and` is True when both sides are true (`5 > 2 and 3 > 1`); `or` when at least one is (`5 > 9 or 3 > 1`); `not` reverses (`not 5 > 9` is True).

**Q8.** What is short-circuit evaluation? Why is it useful? *(2 marks · 8.4)*

**Answer.** Python works out the right side of `and`/`or` only if the left side has not decided the answer. It avoids errors (`n != 0 and 10 / n > 1`) and saves time.

**Q9.** What do `0 or "Guest"` and `"Riya" or "Guest"` give? Why? *(2 marks · 8.4)*

**Answer.** "Guest" (0 counts as false, so `or` gives its right side) and "Riya" (it counts as true, so `or` gives it back).

**Q10.** What is augmented assignment? Give three examples. *(2 marks · 8.5)*

**Answer.** An operator that works out a new value from a name's current value and ties the name to it: `x += 2`, `x *= 3`, `x //= 4`.

**Q11.** Why does Python have no `++` operator? *(2 marks · 8.5)*

**Answer.** Python keeps one clear way: `x += 1`. `x++` is a SyntaxError.

**Q12.** Differentiate between `is` and `==`. *(2 marks · 8.6)*

**Answer.** `==` compares values; `is` asks whether two names are tied to one object. Two lists `[1, 2]` made separately are `==` but not `is`.

**Q13.** When should `is` be used? *(2 marks · 8.6)*

**Answer.** With `None` (`x is None`), with types (`type(x) is int`) and when you mean the same object.

**Q14.** Give two uses of the `in` operator. *(2 marks · 8.6)*

**Answer.** Is a value one of a list's items (`"M" in sizes`); does a piece of text appear in a string (`"@" in email`).

**Q15.** What is precedence? What is associativity? *(2 marks · 8.7)*

**Answer.** Precedence: which operator is worked out first (the higher level). Associativity: which of two operators of the same level first (the left one, except `**`).

**Q16.** Why is `2 ** 2 ** 3` 256 and not 64? *(2 marks · 8.7)*

**Answer.** `**` groups from the right: `2 ** 3` is 8 first, and `2 ** 8` is 256. From the left it would be `4 ** 3`, 64.

**Q17.** What is implicit conversion? Give an example. *(2 marks · 8.7)*

**Answer.** A conversion Python makes by itself, to the wider type: in `4 + 0.5` the int 4 becomes 4.0, and the result is 4.5.

**Q18.** Why does `"Size " + 10` give an error? *(2 marks · 8.7)*

**Answer.** Python never converts between text and numbers by itself; `+` cannot join a str and an int (TypeError). Write `"Size " + str(10)`, which gives `'Size 10'`.

**Q19.** Name the kinds of expression with an example of each. *(2 marks · 8.7)*

**Answer.** Arithmetic `a + b`; relational `a > b`; logical `a > b and c`; string `"Hi " + name`; one that mixes them is compound.

**Q20.** Write the Python expression for: x is even and between 10 and 20. *(2 marks · 8.7)*

**Answer.** `x % 2 == 0 and 10 <= x <= 20`

**Q21.** Write the Python expression for the average of a, b, c rounded to 2 places. *(2 marks · 8.7)*

**Answer.** `round((a + b + c) / 3, 2)` (the brackets make Python add first).

**Q22.** Write the expression for the last two digits of a whole number n. *(2 marks · 8.2)*

**Answer.** `n % 100`

**Q23.** What is the difference between `x = x * 2` and `x *= 2` for a number? *(2 marks · 8.5)*

**Answer.** None in the result: both double x. The second is the short form.

**Q24.** Why do we round a float before showing money? *(2 marks · 8.8)*

**Answer.** A float may carry tiny errors in its last digits (section 7.3); nobody pays in fractions of a paisa.

**Q25.** State the input, process and output of a program that converts km to miles. *(2 marks · 8.8)*

**Answer.** Input: the distance in km (float). Process: miles = km × 0.621371. Output: the miles, rounded to 2 places.

