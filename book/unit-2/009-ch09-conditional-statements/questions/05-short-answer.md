# Chapter 9: Conditional Statements: Short-answer questions (25)

*Chapter 9 · Questions (online). One to three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

**Q1.** What is a compound statement? Give two examples. [2] *(E · 9.1)*

**Answer.** A statement made of a header line ending in a colon and a block under it. Examples: `if` and `while` (also `for`, `if`–`else`).

**Q2.** Name the three kinds of flow of control and give the Python statement for each. [2] *(E · 9.1)*

**Answer.** Sequential: lines one after another; conditional: `if`; iterative: `while` and `for`.

**Q3.** Why is indentation part of the Python language and not only a matter of style? [2] *(M · 9.2)*

**Answer.** Python has no brackets for blocks: the indentation alone says which lines belong to a header. The same lines with different spaces are a different program.

**Q4.** Write the four indentation errors Python can give. [2] *(M · 9.2)*

**Answer.** "expected an indented block", "unexpected indent", "unindent does not match any outer indentation level", and `TabError` (tabs and spaces mixed).

**Q5.** When is `pass` useful? Give an example. [2] *(E · 9.2)*

**Answer.** When a block is needed but has nothing to do yet: `if bill > 5000:` with `pass` in its block, to be written later.

**Q6.** Draw the flowchart symbol for a decision and say what its two arrows mean. [2] *(E · 9.3)*

**Answer.** A diamond with the condition inside; one arrow labelled Yes (condition true), one labelled No (false).

**Q7.** What is the difference between `if` and `if`–`else`? [2] *(E · 9.4)*

**Answer.** `if` runs its block or skips it (one way); `if`–`else` always runs exactly one of two blocks (two ways).

**Q8.** Why do we not write `if member == True:`? [2] *(M · 9.4)*

**Answer.** `member` is already `True` or `False`, so it is itself the condition: `if member:` says the same, more simply.

**Q9.** Differentiate between `elif` and a second `if`. [2] *(M · 9.5)*

**Answer.** `elif` is part of one chain and is asked only when the conditions above it were false, so at most one block of the chain runs. A second `if` is a new statement: it is always asked, so both blocks can run.

**Q10.** Why does the order of conditions matter in an `elif` chain? Give an example. [3] *(M · 9.5)*

**Answer.** Python runs only the first true block. If a wide condition (`m >= 50`) comes before a narrow one (`m >= 90`), the narrow block can never run: 95 gets the wide answer.

**Q11.** A table says "60 to 75: C, 75 to 90: B". What must you decide before writing the program? [2] *(M · 9.5)*

**Answer.** Which grade gets exactly 75 (it is in both slabs). Then choose `>=` or `>` for that boundary.

**Q12.** What is a nested `if`? When is it useful? [2] *(E · 9.6)*

**Answer.** An `if` inside the block of another `if`, `elif` or `else`. It is useful when a question makes sense only after another has been answered, such as the bill of a member.

**Q13.** How does Python decide which `if` an `else` belongs to? [2] *(E · 9.6)*

**Answer.** By indentation: the `else` belongs to the `if` at its own level, the one it lines up with.

**Q14.** Rewrite without nesting: `if a > 0:` / `    if b > 0:` / `        print("both")`. [2] *(E · 9.6)*

**Answer.** `if a > 0 and b > 0:` with `print("both")` in its block.

**Q15.** List the values that count as false in a condition. [2] *(E · 9.7)*

**Answer.** `False`, 0 (and 0.0), `None`, and empty values such as `""` and `[]`. Everything else counts as true.

**Q16.** Why is `if x == 1 or 2:` wrong? Correct it. [2] *(M · 9.7)*

**Answer.** It means `(x == 1) or 2`, and 2 counts as true, so the block always runs. Correct: `if x == 1 or x == 2:`.

**Q17.** Write a condition that is true when `n` is a two-digit positive number. [1] *(E · 9.7)*

**Answer.** `10 <= n <= 99`.

**Q18.** Write a condition that is true when `ch` is a vowel (small letters only). [1] *(E · 9.7)*

**Answer.** `ch == "a" or ch == "e" or ch == "i" or ch == "o" or ch == "u"` (or `ch in "aeiou"`, section 8.6).

**Q19.** Write a condition that is true when `y` is a leap year, in one line. [2] *(M · 9.8)*

**Answer.** `y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)`.

**Q20.** Why must a divisibility program test `d == 0` first? [2] *(M · 9.8)*

**Answer.** `n % 0` stops the program with `ZeroDivisionError`; testing 0 first means the `%` is never reached for 0.

**Q21.** Why should `big` start at the first number, not at 0, in the largest-of-three program? [2] *(M · 9.8)*

**Answer.** If all three numbers are negative, none is above 0, and the program would wrongly print 0.

**Q22.** What does "test every branch" mean? [2] *(M · 9.7)*

**Answer.** Choose inputs so that each way through the flowchart is taken at least once, and test each boundary and a value just below it.

**Q23.** Give one reason to store a long condition in a named variable. [1] *(E · 9.7)*

**Answer.** The `if` then reads like the rule: `if can_vote:` says what `age >= 18 and has_id` means.

**Q24.** What is a menu-driven program? [1] *(E · 9.8)*

**Answer.** A program that shows numbered choices (a menu) and does what the user picks.

**Q25.** How does Python's way of marking blocks differ from C and Java? [2] *(M · 9.2)*

**Answer.** C and Java mark a block with curly brackets and put the condition in round brackets; Python uses a colon and indentation.

