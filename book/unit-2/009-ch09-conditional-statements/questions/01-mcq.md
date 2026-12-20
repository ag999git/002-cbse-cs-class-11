# Chapter 9: Conditional Statements: Multiple-choice questions (40)

*Chapter 9 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.0.*

**Q1.** Which of these is a simple statement? (a) `if x > 0:` and its block (b) `while n > 0:` and its block (c) `total = price * 2` (d) `else:` and its block *(E · 9.1)*

**Answer.** (c) `total = price * 2`. *Why:* An assignment is complete on one line; the other three are a header with a block under it (compound).

**Q2.** The order in which the statements of a program run is called its: (a) syntax (b) flow of control (c) indentation (d) algorithm *(E · 9.1)*

**Answer.** (b) flow of control. *Why:* The flow of control: sequential, conditional or iterative.

**Q3.** Conditional flow is also called: (a) iteration (b) repetition (c) selection (d) sequence *(E · 9.1)*

**Answer.** (c) selection. *Why:* A condition selects which lines run.

**Q4.** A loop gives which kind of flow? (a) sequential (b) conditional (c) iterative (d) nested *(E · 9.1)*

**Answer.** (c) iterative. *Why:* Iterative: lines run again and again.

**Q5.** Which of these is a compound statement? (a) `x = 5` (b) `print(x)` (c) `if x > 5:` with its block (d) `pass` *(E · 9.1)*

**Answer.** (c) `if x > 5:` with its block. *Why:* A compound statement is a header ending in a colon, with a block.

**Q6.** A header line of an `if` statement ends with: (a) a semicolon (b) a colon (c) a full stop (d) a bracket *(E · 9.2)*

**Answer.** (b) a colon. *Why:* The colon says "a block comes next".

**Q7.** How many spaces does PEP 8 ask for at each level of indentation? (a) 2 (b) 4 (c) 8 (d) any number *(E · 9.2)*

**Answer.** (b) 4. *Why:* Four spaces; IDLE puts them in when you press Tab.

**Q8.** Another name for a block is: (a) suite (b) module (c) token (d) literal *(M · 9.2)*

**Answer.** (a) suite. *Why:* Python's documentation calls a block a suite; it is also called the body.

**Q9.** When does Python report an indentation error? (a) when it reaches the wrong line (b) before the first line runs (c) only if the block runs (d) never; it fixes it *(M · 9.2)*

**Answer.** (b) before the first line runs. *Why:* Python checks the whole program first; nothing runs.

**Q10.** Which statement does nothing? (a) `break` (b) `pass` (c) `None` (d) `else` *(E · 9.2)*

**Answer.** (b) `pass`. *Why:* `pass` is the empty (null) statement.

**Q11.** A block that contains only a comment: (a) runs and does nothing (b) is skipped (c) stops with "expected an indented block" (d) prints the comment *(M · 9.2)*

**Answer.** (c) stops with "expected an indented block". *Why:* A comment is not a statement, so the block is empty.

**Q12.** Which error do tabs and spaces mixed in one block give? (a) `SyntaxError` (b) `TabError` (c) `ValueError` (d) `NameError` *(M · 9.2)*

**Answer.** (b) `TabError`. *Why:* `TabError: inconsistent use of tabs and spaces in indentation`.

**Q13.** `if x > 5:` runs its block when `x > 5` is: (a) `False` (b) `True` (c) `None` (d) an error *(E · 9.3)*

**Answer.** (b) `True`. *Why:* The block runs only when the condition counts as true.

**Q14.** What does this print? `x = 3` / `if x > 5: print("big")` / `print("done")` (a) big (b) done (c) big and done (d) nothing *(E · 9.3)*

**Answer.** (b) done. *Why:* 3 > 5 is False, so the block is skipped; the last line is not in the block.

**Q15.** In an `if`–`else`, how many blocks run? (a) none (b) exactly one (c) both (d) one or both *(E · 9.4)*

**Answer.** (b) exactly one. *Why:* Exactly one: the `if` block when the condition is true, the `else` block otherwise.

**Q16.** How many conditions does `else` have? (a) one (b) two (c) none (d) as many as the `if` *(E · 9.4)*

**Answer.** (c) none. *Why:* `else` has no condition of its own.

**Q17.** `elif` is short for: (a) else if (b) element if (c) end if (d) either if *(E · 9.5)*

**Answer.** (a) else if. *Why:* `elif` = `else` + `if`.

**Q18.** In an `if`–`elif`–`else` chain, which block runs? (a) every block whose condition is true (b) the block of the first true condition (c) the block of the last true condition (d) the `else` block always *(E · 9.5)*

**Answer.** (b) the block of the first true condition. *Why:* Python stops at the first true condition.

**Q19.** How many `elif`s can a chain have? (a) none (b) one (c) at most two (d) any number *(E · 9.5)*

**Answer.** (d) any number. *Why:* There is no limit.

**Q20.** How many `else`s can one `if` statement have? (a) at most one (b) one for each `elif` (c) exactly two (d) any number *(E · 9.5)*

**Answer.** (a) at most one. *Why:* At most one, and it comes last.

**Q21.** Where may the `else` of a chain stand? (a) first (b) anywhere (c) last (d) before every `elif` *(E · 9.5)*

**Answer.** (c) last. *Why:* An `elif` after the `else` is a `SyntaxError`.

**Q22.** What does this print for `m = 95`? `if m >= 75: print("B")` / `elif m >= 90: print("A")` (a) A (b) B (c) A and B (d) nothing *(M · 9.5)*

**Answer.** (b) B. *Why:* The wide condition comes first and wins; "A" can never print (the wrong order).

**Q23.** Two separate `if`s with conditions `m >= 90` and `m >= 75`, for `m = 95`, print: (a) only the first (b) only the second (c) both (d) neither *(M · 9.5)*

**Answer.** (c) both. *Why:* Two statements: Python asks both, and both are true.

**Q24.** An `if` inside the block of another `if` is called: (a) a chain (b) a nested `if` (c) a compound condition (d) a loop *(E · 9.6)*

**Answer.** (b) a nested `if`. *Why:* A nested `if`; the outer one contains the inner one.

**Q25.** In Python, an `else` belongs to: (a) the nearest `if` above it (b) the first `if` of the program (c) the `if` it lines up with (d) the outer `if` always *(M · 9.6)*

**Answer.** (c) the `if` it lines up with. *Why:* The indentation decides.

**Q26.** Which is the same as `if a > 0:` with, inside it, `if b > 0:`? (a) `if a > 0 or b > 0:` (b) `if a > 0 and b > 0:` (c) `if not a > 0:` (d) `if a > b > 0:` *(M · 9.6)*

**Answer.** (b) `if a > 0 and b > 0:`. *Why:* Both must be true for the inner block to run.

**Q27.** Which value counts as false? (a) `-1` (b) `" "` (c) `0` (d) `"0"` *(E · 9.7)*

**Answer.** (c) `0`. *Why:* 0 counts as false; −1, a space and the string "0" count as true.

**Q28.** Which value counts as true? (a) `None` (b) `""` (c) `[]` (d) `[0]` *(M · 9.7)*

**Answer.** (d) `[0]`. *Why:* A list with one item is not empty.

**Q29.** `if x == 1 or 2:` runs its block when: (a) x is 1 or 2 (b) x is 1 only (c) always (d) never *(M · 9.7)*

**Answer.** (c) always. *Why:* `(x == 1) or 2`: when the left side is false, `or` gives 2, which counts as true.

**Q30.** The right way to test "x is 1 or 2" is: (a) `x == 1 or 2` (b) `x == 1 or x == 2` (c) `x == (1 or 2)` (d) `x = 1 or x = 2` *(E · 9.7)*

**Answer.** (b) `x == 1 or x == 2`. *Why:* Each side of `or` must be a whole condition.

**Q31.** `if x = 5:` gives: (a) `True` (b) a `SyntaxError` (c) `5` (d) nothing *(E · 9.7)*

**Answer.** (b) a `SyntaxError`. *Why:* `=` assigns; a condition compares with `==`.

**Q32.** Which condition can never be true? (a) `x > 5 and x < 15` (b) `x < 5 and x > 15` (c) `x < 5 or x > 15` (d) `x > 5 or x < 15` *(M · 9.7)*

**Answer.** (b) `x < 5 and x > 15`. *Why:* No number is below 5 and above 15 at once.

**Q33.** `10 <= n <= 20` is the same as: (a) `10 <= n or n <= 20` (b) `10 <= n and n <= 20` (c) `n >= 10 and n >= 20` (d) `n <= 10 and n <= 20` *(E · 9.7)*

**Answer.** (b) `10 <= n and n <= 20`. *Why:* A chain of comparisons joins them with `and`.

**Q34.** `not (x > 3 and x < 7)` is the same as: (a) `x <= 3 or x >= 7` (b) `x <= 3 and x >= 7` (c) `x > 3 or x < 7` (d) `x < 3 or x > 7` *(H · 9.7)*

**Answer.** (a) `x <= 3 or x >= 7`. *Why:* De Morgan: `not (A and B)` is `not A or not B`; `not x > 3` is `x <= 3`.

**Q35.** A leap year test must check which condition first? (a) `y % 4 == 0` (b) `y % 100 == 0` (c) `y % 400 == 0` (d) any order works *(M · 9.8)*

**Answer.** (c) `y % 400 == 0`. *Why:* The rarest case first: 400, then 100, then 4.

**Q36.** To find the largest of three numbers with one-way `if`s, `big` should start as: (a) 0 (b) the first number (c) the smallest number (d) −1 *(M · 9.8)*

**Answer.** (b) the first number. *Why:* Starting at 0 fails when all three numbers are negative.

**Q37.** A divisibility program must test `d == 0` before `n % d == 0` because: (a) 0 is even (b) `n % 0` stops with `ZeroDivisionError` (c) `d == 0` is faster (d) Python requires it *(M · 9.8)*

**Answer.** (b) `n % 0` stops with `ZeroDivisionError`. *Why:* `%` by 0 is an error; the chain asks the safe question first.

**Q38.** Which is a conditional expression (beyond the syllabus)? (a) `if a else b` (b) `a if c else b` (c) `c ? a : b` (d) `a else b if c` *(H · 9.4)*

**Answer.** (b) `a if c else b`. *Why:* Python writes `a if condition else b`; `c ? a : b` is C, Java and JavaScript.

**Q39.** In C and Java, a block is marked by: (a) indentation (b) curly brackets `{ }` (c) a colon (d) `begin` and `end` *(E · 9.2)*

**Answer.** (b) curly brackets `{ }`. *Why:* Python uses indentation instead of brackets.

**Q40.** What is printed? `x = 0` / `if x: print("yes")` / `else: print("no")` (a) yes (b) no (c) 0 (d) an error *(E · 9.7)*

**Answer.** (b) no. *Why:* 0 counts as false.

