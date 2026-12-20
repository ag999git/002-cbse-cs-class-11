# Revise: Exam Bytes of Chapter 10

*Chapter 10 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 24 of them, with their sections.*

## Section 10.2: A `while` line ends with a colon

`while i <= 5` without its `:` stops with `SyntaxError: expected ':'` before anything runs. A missing colon is the commonest fault in "find the error" questions.

## Section 10.2: A `while` test is asked once more than its body runs

In the book's program (`spam = 0`, `while spam < 3:`, `spam = spam + 1`), `spam < 3` is asked four times: three times the answer is Yes and the body runs, and the fourth time it is No and the loop ends. A "how many times" question means the body, unless it says the test.

## Section 10.2: One run of the body is one iteration

"The loop makes 5 iterations" and "the loop runs 5 times" say the same thing: the body ran 5 times. Questions use both forms.

## Section 10.2: The test can be a number

`while n:` runs while `n` is not 0 (truth values, section 9.7): with `n = 3` and `n = n - 1` in the body, it prints 3, 2, 1 and stops when `n` becomes 0.

## Section 10.3: Start a total before the loop, never inside it

`total = 0` written inside the body sets the total back to 0 in every iteration, so only the last bill is left in it at the end.

## Section 10.3: `total + price` alone changes nothing

Python works out the sum and throws it away; only `total = total + price` puts the new total back into `total`.

## Section 10.3: `count = count + 1` can also be written `count += 1`

**`count = count + 1` can also be written `count += 1`** (augmented assignment, section 8.5): both add 1 to the counter. Either is right in an answer; this book writes the longer form, so the four parts of a loop are easy to see.

## Section 10.5: `range()` takes whole numbers only

`range(1, 5.0)` stops with `TypeError: 'float' object cannot be interpreted as an integer`, even though 5.0 equals 5.

## Section 10.6: A `for` and its `while` can leave different values

After `for i in range(5):`, `i` is 4; after the `while i < 5:` that does the same work, `i` is 5, the value that made the test false.

## Section 10.6: The stop of `range()` is never reached

`while i <= 9:` becomes `range(1, 10)`, one past the limit; `while i < 10:` becomes `range(1, 10)` too, the limit itself. Check the last value before you write the range.

## Section 10.7: `break` and `continue` are keywords, not functions

**`break` and `continue` are keywords, not functions:** they take no brackets. `break()` and `continue()` stop the program with a `SyntaxError`.

## Section 10.7: `break` and `continue` work only inside a loop

Written in an `if` that is not inside a loop, `break` stops the program before it runs with `SyntaxError: 'break' outside loop`, and `continue` with `SyntaxError: 'continue' not properly in loop`. An `if` is not a loop: there is nothing for them to leave or to go back to.

## Section 10.7: `True` has a capital T

`while true:` stops with `NameError: name 'true' is not defined`: Python reads `true` as a name that was never given a value.

## Section 10.7: `while True:` is not an error, but it needs a `break`

Its test is always true, so only a `break` that can run ends it; without one, it is an infinite loop.

## Section 10.8: Count the inner runs by multiplying

An outer loop of 3 iterations with an inner loop of 4 runs the inner body 3 × 4 = 12 times. When the inner range depends on the outer variable, as `range(i)` does, add instead: 0 + 1 + 2 = 3.

## Section 10.8: `end=" "` keeps the next value on the same line

A pattern row is printed by the inner loop with `print(x, end=" ")`; after the inner loop, an empty `print()` ends the row. Forget it, and every row runs on into the next one.

## Section 10.8: Indentation decides which loop a line belongs to

With 3 outer and 4 inner iterations, a `print()` indented under the inner loop runs 12 times; one level less, under the outer loop, it runs 3 times.

## Section 10.9: A prime number has exactly two factors: 1 and itself

So 1 is not prime (it has only one factor), and 2 is the only even prime. A prime program must give the right answer for 0, 1 and 2 as well.

## Section 10.9: A negative number gives 0 in digits.py

For −4721 the test `m > 0` is false at once: the loop runs 0 times, and the sum and the reversed number are both 0. Make the number positive first (`if n < 0: n = -n`).

## End of the chapter: Write-code answers: try n = 0 and n = 1 in your head

The body should run 0 times and once; most wrong loop answers fail on one of these two.

## Questions: Convert the input before it goes into `range()`

`range(input("n: "))` stops with `TypeError: 'str' object cannot be interpreted as an integer`: write `n = int(input("n: "))` first.

## Questions: A sentinel ends the input

A loop that reads until a negative number (or 0) is typed uses that value only as a stop signal: test it first, and do not count it or add it.

## Questions: Pattern answers: write row r as a formula first

**Pattern answers: write row r as a formula first** (stars `2r − 1`, spaces `n − r`), and check it on row 1 and on row n before you write the loops.

## End of the chapter: Predict-the-output questions: count the iterations first

Then write one output line for each iteration, or all on one line when `end=` keeps the values together.


---

*Every output on this page was made by running Python 3.12.0.*
