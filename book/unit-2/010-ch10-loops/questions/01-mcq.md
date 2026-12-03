# Chapter 10: Loops: Multiple-choice questions (45)

*Chapter 10 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** A loop is used to: (a) make a decision (b) repeat statements (c) end a program (d) define a function *(E · 10.1)*

**Answer.** (b) repeat statements. *Why:* A loop runs a group of statements again and again.

**Q2.** One run of the body of a loop is called: (a) a block (b) an iteration (c) a condition (d) a jump *(E · 10.1)*

**Answer.** (b) an iteration. *Why:* Each run is one iteration.

**Q3.** Which is a conditional loop in Python? (a) `for` (b) `while` (c) `if` (d) `range` *(E · 10.1)*

**Answer.** (b) `while`. *Why:* `while` runs as long as its condition is true.

**Q4.** Which loop suits "print the table of 7 from × 1 to × 10"? (a) `while` only (b) `for` (c) `if`–`else` (d) no loop *(E · 10.1)*

**Answer.** (b) `for`. *Why:* Ten iterations, known before the loop starts: a counting loop, `for`.

**Q5.** Which loop suits "read marks until −1 is typed"? (a) `for` over `range(10)` (b) `while` (c) `if` (d) `range()` *(E · 10.1)*

**Answer.** (b) `while`. *Why:* The number of inputs is not known in advance.

**Q6.** Which is NOT one of the four parts of a `while` loop? (a) initialise (b) test (c) update (d) import *(E · 10.2)*

**Answer.** (d) import. *Why:* Initialise, test, body, update.

**Q7.** The test of a `while` loop is asked: (a) once (b) after the body (c) before every iteration (d) only at the end *(E · 10.2)*

**Answer.** (c) before every iteration. *Why:* Before every iteration: an entry-controlled loop.

**Q8.** `while` is called entry-controlled because: (a) it has a `break` (b) its test comes before the body (c) it always runs once (d) it uses `range()` *(M · 10.2)*

**Answer.** (b) its test comes before the body. *Why:* If the test is false at the start, the body never runs.

**Q9.** How many times does this print "Hi"? `n = 5` / `while n < 5:` / `print("Hi")` / `n = n + 1` (a) 0 (b) 1 (c) 5 (d) for ever *(E · 10.2)*

**Answer.** (a) 0. *Why:* 5 < 5 is false at the start.

**Q10.** An accumulator for a product should start at: (a) 0 (b) 1 (c) −1 (d) the first value only *(E · 10.3)*

**Answer.** (b) 1. *Why:* Starting at 0 makes every product 0.

**Q11.** An accumulator for a sum should start at: (a) 0 (b) 1 (c) None (d) 10 *(E · 10.3)*

**Answer.** (a) 0. *Why:* 0 changes nothing in a sum.

**Q12.** A loop that never stops is called: (a) a nested loop (b) an infinite loop (c) a counting loop (d) an empty loop *(E · 10.3)*

**Answer.** (b) an infinite loop. *Why:* Its test never becomes false.

**Q13.** Which makes a `while` loop infinite? (a) a missing update (b) a colon (c) a `print()` (d) an `else` *(E · 10.3)*

**Answer.** (a) a missing update. *Why:* Without an update the test never changes.

**Q14.** In IDLE, a program stuck in an infinite loop is stopped with: (a) Ctrl+Z (b) Ctrl+C (c) F5 (d) Alt+F4 only *(E · 10.3)*

**Answer.** (b) Ctrl+C. *Why:* Ctrl+C stops it with `KeyboardInterrupt`.

**Q15.** `range(6)` gives: (a) 1 to 6 (b) 0 to 6 (c) 0 to 5 (d) 1 to 5 *(E · 10.4)*

**Answer.** (c) 0 to 5. *Why:* The start is 0 and the stop is left out.

**Q16.** `range(2, 8, 2)` gives: (a) 2, 4, 6, 8 (b) 2, 4, 6 (c) 4, 6, 8 (d) 2, 8 *(E · 10.4)*

**Answer.** (b) 2, 4, 6. *Why:* The stop 8 is left out.

**Q17.** `range(9, 2, -3)` gives: (a) 9, 6, 3 (b) 9, 6 (c) 9, 6, 3, 0 (d) 3, 6, 9 *(M · 10.4)*

**Answer.** (a) 9, 6, 3. *Why:* Down by 3 while above 2.

**Q18.** `range(4, 4)` gives: (a) 4 (b) nothing (empty) (c) an error (d) 0 to 4 *(M · 10.4)*

**Answer.** (b) nothing (empty). *Why:* Start equals stop: no values.

**Q19.** `range(1, 10, 0)` gives: (a) 1 to 9 (b) an endless range (c) a `ValueError` (d) empty *(M · 10.4)*

**Answer.** (c) a `ValueError`. *Why:* The step cannot be 0.

**Q20.** `range(2.5)` gives: (a) 0, 1, 2 (b) a `TypeError` (c) 0, 1, 2, 2.5 (d) 2.5 *(M · 10.4)*

**Answer.** (b) a `TypeError`. *Why:* The arguments must be whole numbers.

**Q21.** Which range gives 10, 20, 30, 40, 50? (a) `range(10, 50, 10)` (b) `range(10, 51, 10)` (c) `range(1, 6) * 10` (d) `range(50, 10, -10)` *(M · 10.4)*

**Answer.** (b) `range(10, 51, 10)`. *Why:* The stop must be past 50.

**Q22.** `range(5)` is the same as: (a) `range(1, 5)` (b) `range(0, 5, 1)` (c) `range(0, 6)` (d) `range(5, 0)` *(E · 10.4)*

**Answer.** (b) `range(0, 5, 1)`. *Why:* The start is 0 and the step 1 when not given.

**Q23.** `range(3)` will yield an iterable sequence like: (a) [1, 2, 3] (b) [0, 1, 2] (c) [0, 1, 2, 3] (d) [3] *(E · 10.4)*

**Answer.** (b) [0, 1, 2]. *Why:* From 0, leaving 3 out.

**Q24.** What does `print(range(4))` print? (a) [0, 1, 2, 3] (b) 0 1 2 3 (c) range(0, 4) (d) 4 *(M · 10.4)*

**Answer.** (c) range(0, 4). *Why:* A range is not a list.

**Q25.** In `for i in range(3):`, `i` is called the: (a) loop variable (b) accumulator (c) iterable (d) step *(E · 10.5)*

**Answer.** (a) loop variable. *Why:* It takes each value in turn.

**Q26.** After `for i in range(4): pass`, `i` is: (a) 0 (b) 3 (c) 4 (d) not defined *(M · 10.5)*

**Answer.** (b) 3. *Why:* The last value it was given.

**Q27.** `for ch in "LOOP":` runs how many times? (a) 1 (b) 3 (c) 4 (d) an error *(E · 10.5)*

**Answer.** (c) 4. *Why:* Once per character.

**Q28.** Which of these is NOT iterable? (a) `range(3)` (b) `"abc"` (c) `[1, 2]` (d) `5` *(M · 10.5)*

**Answer.** (d) `5`. *Why:* A number cannot give values one by one.

**Q29.** How many iterations does `for k in range(0, 20, 5):` make? (a) 3 (b) 4 (c) 5 (d) 20 *(E · 10.5)*

**Answer.** (b) 4. *Why:* 0, 5, 10, 15.

**Q30.** `for i in range(5): i = i + 2` changes the next value of `i`? (a) yes, by 2 (b) no (c) only once (d) it is an error *(M · 10.5)*

**Answer.** (b) no. *Why:* The `for` gives `i` its next value anyway.

**Q31.** `for i in range(1, 7, 2)` rewritten with `while` starts with: (a) `i = 1` (b) `i = 7` (c) `i = 2` (d) `i = 0` *(E · 10.6)*

**Answer.** (a) `i = 1`. *Why:* The start becomes the first assignment.

**Q32.** A `while` loop that should become `for i in range(10, 0, -1)` has the test: (a) `i < 0` (b) `i > 0` (c) `i >= 10` (d) `i != 10` *(M · 10.6)*

**Answer.** (b) `i > 0`. *Why:* A negative step: values stay above the stop.

**Q33.** Which loop cannot be a `for` over a range? (a) print 1 to 100 (b) a table of 9 (c) read until 0 is typed (d) sum of 1 to n *(E · 10.6)*

**Answer.** (c) read until 0 is typed. *Why:* The number of iterations is not known when it starts.

**Q34.** `break` inside a loop: (a) skips one iteration (b) leaves the loop at once (c) stops the whole program (d) does nothing *(E · 10.7)*

**Answer.** (b) leaves the loop at once. *Why:* The program goes on after the loop.

**Q35.** `continue` inside a loop: (a) leaves the loop (b) ends only the current iteration (c) restarts the program (d) is an error *(E · 10.7)*

**Answer.** (b) ends only the current iteration. *Why:* The loop goes on with the next iteration.

**Q36.** `break` and `continue` together are called: (a) jump statements (b) loop variables (c) keywords of `if` (d) accumulators *(E · 10.7)*

**Answer.** (a) jump statements. *Why:* They send the program to another place.

**Q37.** Which does nothing at all? (a) `break` (b) `continue` (c) `pass` (d) `return` *(E · 10.7)*

**Answer.** (c) `pass`. *Why:* `pass` only fills a block.

**Q38.** Python has no: (a) `while` loop (b) `for` loop (c) `do … while` loop (d) `break` *(M · 10.7)*

**Answer.** (c) `do … while` loop. *Why:* Write `while True:` with `break` at the end instead.

**Q39.** A `break` in an inner loop: (a) ends both loops (b) ends only the inner loop (c) ends only the outer loop (d) is not allowed *(M · 10.8)*

**Answer.** (b) ends only the inner loop. *Why:* It leaves the loop it is written in.

**Q40.** If the outer loop makes 4 iterations and the inner loop 5 for each, the inner body runs: (a) 9 times (b) 20 times (c) 5 times (d) 4 times *(E · 10.8)*

**Answer.** (b) 20 times. *Why:* 4 × 5 = 20.

**Q41.** `print("a", "b", sep="")` prints: (a) a b (b) ab (c) a,b (d) "a""b" *(E · 10.8)*

**Answer.** (b) ab. *Why:* `sep=""` puts nothing between.

**Q42.** `print("*", end="")` then `print("*")` prints: (a) * on two lines (b) ** (c) * * (d) *\n* *(E · 10.8)*

**Answer.** (b) **. *Why:* `end=""` keeps the line open.

**Q43.** `sep` and `end` are given to `print()` as: (a) keyword arguments (b) loop variables (c) operators (d) modules *(M · 10.8)*

**Answer.** (a) keyword arguments. *Why:* By name, after the values.

**Q44.** The sum of the digits of 507 found with `% 10` and `// 10` is: (a) 12 (b) 57 (c) 5 (d) 7 *(E · 10.9)*

**Answer.** (a) 12. *Why:* 7 + 0 + 5.

**Q45.** A number equal to the sum of its factors below it is: (a) prime (b) perfect (c) Armstrong (d) palindrome *(E · 10.9)*

**Answer.** (b) perfect. *Why:* 6 = 1 + 2 + 3.

