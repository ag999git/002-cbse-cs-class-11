# Chapter 8: Operators and Expressions: Long-answer questions (8)

*Chapter 8 · Questions (online). Four or five marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Explain the arithmetic operators of Python with an example of each, and the type of each result. *(4–5 marks · 8)*

**Answer.** `+ - *` give an int for two ints and a float if either is a float; `/` always a float (`7 / 2` is 3.5); `//` the floor (`7 // 2` is 3, `-7 // 2` is −4); `%` the remainder (`7 % 2` is 1), so that `a == (a // b) * b + a % b`; `**` power (`2 ** 10` is 1024).

**Q2.** Explain relational operators. How are strings and floats compared? *(4–5 marks · 8)*

**Answer.** Six operators `< > <= >= == !=` compare and give True/False. Strings: character by character by code (capitals before small letters). Floats: approximations, so compare with a tolerance. A chain `1 < x < 10` means both.

**Q3.** Explain logical operators, truth values and short-circuit evaluation with examples. *(4–5 marks · 8)*

**Answer.** `and`, `or`, `not` combine conditions; any value counts as true or false (0, empty, None are false). `and`/`or` give back the operand that decided; the right side is worked out only if needed: `n != 0 and 10 / n > 1` never divides by 0.

**Q4.** Explain the precedence table and associativity. Evaluate `4 + 3 * 2 ** 2 - 6 // 4` step by step. *(4–5 marks · 8)*

**Answer.** Levels: brackets, `**`, unary, `* / // %`, `+ -`, comparisons, `not`, `and`, `or`; ties from the left except `**`. Steps: `4 + 3 * 2 ** 2 - 6 // 4` → `4 + 3 * 4 - 6 // 4` → `4 + 12 - 6 // 4` → `4 + 12 - 1` → `16 - 1` → `15`.

**Q5.** Explain identity and membership operators with examples, and when `is` is the right choice. *(4–5 marks · 8)*

**Answer.** `is`/`is not` ask about the object; `in`/`not in` about items or a piece of text. Use `is` with None and types; compare values with `==`.

**Q6.** Explain implicit and explicit conversion in expressions, with examples of each and of an error. *(4–5 marks · 8)*

**Answer.** Implicit: `4 + 0.5` → 4.5 (type promotion). Explicit: `int("7") + 3` → 10. Error: `"7" + 3` → TypeError.

**Q7.** Write a program that reads a number of minutes and shows it as hours and minutes. Explain the operators used. *(4–5 marks · 8)*

**Answer.** `h = m // 60` (whole hours) and `r = m % 60` (minutes left); for 135: 2 hours 15 minutes.

**Q8.** Explain augmented assignment operators and write a program that keeps a running total of three prices. *(4–5 marks · 8)*

**Answer.** `total = 0`, then `total += p` for each price; `+=` reads the current value, adds, and ties the name to the new value.

