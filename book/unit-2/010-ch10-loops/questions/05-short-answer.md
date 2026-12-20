# Chapter 10: Loops: Short-answer questions (25)

*Chapter 10 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.0.*

**Q1.** What is a loop? Name Python's two loops. *(E · 10.1)*

**Answer.** A loop runs a group of statements again and again. Python has `while` (a conditional loop) and `for` (a counting loop).

**Q2.** What is an iteration? *(E · 10.1)*

**Answer.** One run of the body of a loop. A loop that prints 1 to 5 makes five iterations.

**Q3.** Name the four parts of a correct `while` loop, with an example of each. *(E · 10.2)*

**Answer.** Initialise (`i = 1`), test (`while i <= 5:`), body (`print(i)`), update (`i = i + 1`).

**Q4.** Why is `while` called an entry-controlled loop? *(E · 10.2)*

**Answer.** Its test is asked when the loop is entered, before every iteration; if it is false at the start, the body never runs.

**Q5.** What is the difference between a counter and an accumulator? *(E · 10.3)*

**Answer.** A counter adds 1 each time something happens (`count = count + 1`); an accumulator adds a value (`total = total + bill`).

**Q6.** Why does an accumulator for a product start at 1 and one for a sum at 0? *(E · 10.3)*

**Answer.** 1 changes nothing in a product and 0 changes nothing in a sum; a product starting at 0 would stay 0.

**Q7.** What is an infinite loop? Give two ways one happens by mistake. *(E · 10.3)*

**Answer.** A loop that never stops because its test never becomes false: the update is missing, or it goes the wrong way (`i = i + 1` in a loop counting down).

**Q8.** Why should a loop not test a float with `!=`? *(M · 10.3)*

**Answer.** Floats such as 0.1 are not stored exactly, so the value may jump past the number tested and `!=` stays true for ever. Use `<` or count with whole numbers.

**Q9.** What are the three arguments of `range()`, and their defaults? *(E · 10.4)*

**Answer.** `range(start, stop, step)`: start 0 and step 1 when not given; the stop is always needed and never included.

**Q10.** When is a range empty? Give two examples. *(M · 10.4)*

**Answer.** When the start is on the wrong side of the stop for the step, or equal to it: `range(5, 1)` and `range(1, 5, -1)`; also `range(3, 3)`.

**Q11.** Write the range for the odd numbers from 1 to 19. *(E · 10.4)*

**Answer.** `range(1, 20, 2)`.

**Q12.** Write the range for 50, 45, 40, …, 5. *(M · 10.4)*

**Answer.** `range(50, 4, -5)` (or any stop from 0 to 4).

**Q13.** What is an iterable? Give three examples. *(E · 10.5)*

**Answer.** Anything a `for` can take values from, one by one: a range, a string, a list.

**Q14.** What is the value of the loop variable after `for k in range(2, 11, 3):`? *(M · 10.5)*

**Answer.** 8: the last value it was given (2, 5, 8).

**Q15.** Rewrite `for n in range(4, 13, 4): print(n)` with `while`. *(E · 10.6)*

**Answer.** `n = 4`, `while n < 13:`, `print(n)`, `n = n + 4`.

**Q16.** When must a loop be a `while` and not a `for`? *(E · 10.6)*

**Answer.** When the number of iterations is not known when the loop starts: until 0 is typed, until a PIN is right, the digits of a number.

**Q17.** Which of `break` and `continue` lets the loop go on with its next iteration? What does the other one do? *(E · 10.7)*

**Answer.** `continue`: it skips the rest of the current iteration and the loop goes on. `break` leaves the whole loop at once.

**Q18.** What are jump statements? Name two. *(E · 10.7)*

**Answer.** Statements that send the program to another place: `break` and `continue`.

**Q19.** How does Python write a loop that must run at least once? *(M · 10.7)*

**Answer.** `while True:` with the work first and `if condition: break` at the end of the body.

**Q20.** In `for r in range(5):` with `for c in range(2):` inside it, how many times does the inner body run? Which loop finishes first in each round? *(E · 10.8)*

**Answer.** 5 × 2 = 10 times; the inner loop makes both its iterations before the outer loop moves on.

**Q21.** What do `sep` and `end` do in `print()`? *(E · 10.8)*

**Answer.** `sep` is put between the values (a space unless given); `end` is put after the last value (a new line unless given).

**Q22.** What is a keyword argument? Give an example. *(M · 10.8)*

**Answer.** A value given to a function by its name, after the plain values: `end=""` in `print("*", end="")`.

**Q23.** How do you take the digits of a number one by one? *(E · 10.9)*

**Answer.** `d = n % 10` gives the last digit, `n = n // 10` removes it; repeat while `n > 0`.

**Q24.** What is a perfect number? Give one. *(E · 10.9)*

**Answer.** A number equal to the sum of its factors below it: 6 = 1 + 2 + 3.

**Q25.** Why does a prime test stop the loop with `break` as soon as a divisor is found? *(E · 10.9)*

**Answer.** One divisor is enough to know the number is composite; trying more wastes time.

