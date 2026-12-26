# Twelve project ideas, with the first steps

*Chapter 22 · The twelve ideas of section 22.3 (Table 22.2), each with the data the program keeps and the first two steps of its plan. Choose one you understand, ask your teacher, then plan the rest yourself.*

## 1. Quiz with a score

**The data to keep:** A dictionary of questions and their answers; the score.

**The first two steps of the plan:**

1. Write ten questions and their answers as a dictionary, question as the key.
2. Plan the loop: ask each question, compare the answer (ignoring capitals), add 1 to the score when it is right.

## 2. Report card

**The data to keep:** A dictionary of students; for each, a list of five marks.

**The first two steps of the plan:**

1. Decide the key (the roll number) and the value (the name and a list of marks), and write two students by hand.
2. Write the steps for one student first: the total, the percentage, the grade from a ladder of `if`–`elif`.

## 3. Library register

**The data to keep:** A dictionary of books by code: title and who has it (or nobody).

**The first two steps of the plan:**

1. Write five books as a dictionary, with the value a list `[title, borrower]`, the borrower an empty string when the book is in.
2. Plan the menu: list, issue (check the book is in), return (check it is out), books not returned.

## 4. Number converter

**The data to keep:** The number, the base, and the list of remainders.

**The first two steps of the plan:**

1. Write the division method of Chapter 4 as numbered steps for base 2, then see what changes for 8 and 16.
2. Plan how to show each step: keep the remainders in a list, and print them in reverse order at the end.

## 5. Truth-table maker

**The data to keep:** The chosen gate and the input values.

**The first two steps of the plan:**

1. Write each gate as an expression in Python's `and`, `or` and `not` (NAND is `not (a and b)`), and check two rows by hand.
2. Plan nested loops over 0 and 1, two for two inputs and three for three, and print one row of the table at each turn.

## 6. Password checker

**The data to keep:** The password, and four counters or flags.

**The first two steps of the plan:**

1. Write the rules of a strong password: a length, a capital, a small letter, a digit, a symbol.
2. Plan one loop over the characters that sets a flag for each rule, then a message for each rule that is not met.

## 7. Word guess

**The data to keep:** A list of words, the chosen word, the letters guessed, the tries left.

**The first two steps of the plan:**

1. Write a list of ten words and pick one with `random.choice()`.
2. Plan how the word is shown: a letter guessed is shown, any other letter as `_`; the loop ends when no `_` is left or the tries run out.

## 8. Noughts and crosses

**The data to keep:** A 3 × 3 nested list; whose turn it is.

**The first two steps of the plan:**

1. Write the empty board as a nested list and print it as three rows.
2. List the eight ways to win (three rows, three columns, two diagonals) before writing the check.

## 9. Expense tracker

**The data to keep:** A list of a month's daily expenses; the day of each.

**The first two steps of the plan:**

1. Write a week of expenses as a list, and work out the total and the mean by hand.
2. Plan the menu: add a day, show the total and mean, the median and mode with `statistics`, the costliest day.

## 10. Electricity bill

**The data to keep:** The units, the slabs and their rates; the bills of the year.

**The first two steps of the plan:**

1. Write the slabs as a table (for example 0–100, 101–200, above 200) with a rate for each, and work out one bill by hand.
2. Plan the steps for one bill as an `if`–`elif` ladder, then keep each month's bill in a list for the year's total.

## 11. Secret messages

**The data to keep:** The message, the shift, the encoded text.

**The first two steps of the plan:**

1. Write the rule for one letter: its place in the alphabet, plus the shift, wrapping round after Z (`%` 26).
2. Plan the loop over the message: change a letter, keep a space or a digit as it is; decoding shifts the other way.

## 12. Dice race

**The data to keep:** The two players' scores; whose turn it is.

**The first two steps of the plan:**

1. Write the rules: each roll is `random.randint(1, 6)`, added to the player's score; the first to 50 wins.
2. Plan the loop that changes the turn after each roll, and the check for a winner after every roll, not only at the end.

**After the first two steps:** build one choice at a time, run it, and test it with a normal, a boundary and a wrong input (section 22.1, steps 3 and 4).
