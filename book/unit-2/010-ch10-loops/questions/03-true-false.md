# Chapter 10: Loops: True or false (30)

*Chapter 10 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** A `while` loop always runs at least once. *(E · 10.2)*

**Answer.** False. *Why:* Its test comes first; it may run 0 times.

**Q2.** A `for` loop over a range needs no update written by you. *(E · 10.5)*

**Answer.** True. *Why:* `for` and `range()` give the next value.

**Q3.** `range(1, 5)` includes 5. *(E · 10.4)*

**Answer.** False. *Why:* The stop is left out: 1 to 4.

**Q4.** `range(5, 1, -1)` gives 5, 4, 3, 2. *(E · 10.4)*

**Answer.** True. *Why:* Down by 1 while above 1.

**Q5.** `range(1, 5, -1)` gives 1, 2, 3, 4. *(M · 10.4)*

**Answer.** False. *Why:* It is empty: a negative step from below the stop.

**Q6.** `range()` makes a list of all its values at once. *(M · 10.4)*

**Answer.** False. *Why:* It makes each value when it is asked; `print(range(3))` shows `range(0, 3)`.

**Q7.** The arguments of `range()` may be floats. *(M · 10.4)*

**Answer.** False. *Why:* `range(2.5)` is a `TypeError`.

**Q8.** An accumulator for a product starts at 1. *(E · 10.3)*

**Answer.** True. *Why:* Starting at 0 makes every product 0.

**Q9.** A loop adding 0.1 to 0.0 reaches exactly 1.0 after ten iterations. *(H · 10.3)*

**Answer.** False. *Why:* 0.1 is not stored exactly: the sum is 0.9999999999999999.

**Q10.** `while True:` without `break` never stops by itself. *(E · 10.3)*

**Answer.** True. *Why:* True never becomes false.

**Q11.** Changing the loop variable inside a `for` body changes its next value. *(M · 10.5)*

**Answer.** False. *Why:* The `for` gives the next value of the range anyway.

**Q12.** After a loop, the loop variable keeps the last value it was given. *(M · 10.5)*

**Answer.** True. *Why:* After `for i in range(5)`, `i` is 4.

**Q13.** `for ch in "abc":` takes the characters one by one. *(E · 10.5)*

**Answer.** True. *Why:* A string is iterable.

**Q14.** Every `while` loop can be rewritten as a `for` over a range. *(M · 10.6)*

**Answer.** False. *Why:* Not when the number of iterations is unknown (read until 0).

**Q15.** Every `for` over a range can be rewritten as a `while` loop. *(E · 10.6)*

**Answer.** True. *Why:* Start, test, update.

**Q16.** `continue` ends the loop. *(E · 10.7)*

**Answer.** False. *Why:* It ends only the current iteration.

**Q17.** `break` in an inner loop also ends the outer loop. *(M · 10.8)*

**Answer.** False. *Why:* It leaves only the loop it is written in.

**Q18.** Python has a `do … while` loop. *(M · 10.7)*

**Answer.** False. *Why:* It writes it with `while True:` and `break`.

**Q19.** `pass` and `continue` do the same thing. *(M · 10.7)*

**Answer.** False. *Why:* `pass` does nothing; `continue` jumps to the next iteration.

**Q20.** A line written straight after `break` in the same block never runs. *(M · 10.7)*

**Answer.** True. *Why:* `break` has already left the loop.

**Q21.** In a nested loop, the inner loop makes all its iterations for every iteration of the outer loop. *(E · 10.8)*

**Answer.** True. *Why:* Like minutes for every hour.

**Q22.** `print("x", end="")` moves to a new line after x. *(E · 10.8)*

**Answer.** False. *Why:* `end=""` keeps the line open.

**Q23.** `sep` can be given before the values in `print()`. *(M · 10.8)*

**Answer.** False. *Why:* Keyword arguments come after the values (a `SyntaxError` otherwise).

**Q24.** 0 has one digit, and a digit counter with `while m > 0:` says so. *(H · 10.9)*

**Answer.** False. *Why:* For 0 the loop runs 0 times and the counter says 0.

**Q25.** 1 is a prime number. *(E · 10.9)*

**Answer.** False. *Why:* A prime has exactly two factors; 1 has one.

**Q26.** 153 is an Armstrong number. *(M · 10.9)*

**Answer.** True. *Why:* 1³ + 5³ + 3³ = 153.

**Q27.** 28 is a perfect number. *(E · 10.9)*

**Answer.** True. *Why:* 1 + 2 + 4 + 7 + 14 = 28.

**Q28.** `for i in range(0):` runs its body once. *(E · 10.5)*

**Answer.** False. *Why:* The range is empty: 0 times.

**Q29.** A counter usually starts at 0. *(E · 10.3)*

**Answer.** True. *Why:* Nothing has been counted yet.

**Q30.** `range(-3, 3)` gives six values. *(M · 10.4)*

**Answer.** True. *Why:* −3, −2, −1, 0, 1, 2.

