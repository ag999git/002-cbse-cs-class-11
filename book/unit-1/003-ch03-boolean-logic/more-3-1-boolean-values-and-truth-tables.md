# Online for 3.1: Boolean values, gates and truth tables

*Chapter 3 · section 3.1. The book explains the two Boolean values, logical statements, inputs, outputs and gates, and why a truth table has 2ⁿ rows. This page links the switches page, counts in 0s and 1s up to 1111, and gives twenty sentences to sort into logical statements and the rest, each with its reason.*

| Online page | What you will find |
|---|---|
| [Add switches, watch the rows](see-it-switches-and-rows.md) | Add switches one at a time and see every row of the truth table appear; count from 0000 to 1111 |
| [Boolean playground (opens in Google Colab)](https://colab.research.google.com/github/ag999git/002-cbse-cs-class-11/blob/main/notebooks/ch03-boolean-playground.ipynb) | Make truth tables in Python, and test your own expressions |

## Counting in 0s and 1s up to 1111

The rows of every truth table are written in **counting order**. With four inputs there are 2⁴ = 16 rows, from 0000 to 1111: the numbers 0 to 15 written in binary (you will meet binary properly in Chapter 4). Read down the columns: the right-hand column changes every row, the next every 2 rows, the next every 4, the left-hand one every 8.

| Row | A | B | C | D | Read as a number |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 1 | 1 |
| 3 | 0 | 0 | 1 | 0 | 2 |
| 4 | 0 | 0 | 1 | 1 | 3 |
| 5 | 0 | 1 | 0 | 0 | 4 |
| 6 | 0 | 1 | 0 | 1 | 5 |
| 7 | 0 | 1 | 1 | 0 | 6 |
| 8 | 0 | 1 | 1 | 1 | 7 |
| 9 | 1 | 0 | 0 | 0 | 8 |
| 10 | 1 | 0 | 0 | 1 | 9 |
| 11 | 1 | 0 | 1 | 0 | 10 |
| 12 | 1 | 0 | 1 | 1 | 11 |
| 13 | 1 | 1 | 0 | 0 | 12 |
| 14 | 1 | 1 | 0 | 1 | 13 |
| 15 | 1 | 1 | 1 | 0 | 14 |
| 16 | 1 | 1 | 1 | 1 | 15 |

**Why counting order?** It is the only easy way to be sure that every combination is there once: start at all 0s and add 1 each row, until every input is 1.

## Twenty sentences: logical statement or not?

A **logical statement** is a sentence that is either **true or false**. Only a logical statement can be a Boolean value. Decide for each, then open the answer.

**1. "The store opens at 10 a.m."**

??? success "The answer (try first)"

    **Yes**: it is either true or false (it can be checked).

**2. "Please close the app."**

??? success "The answer (try first)"

    **No**: a request is neither true nor false.

**3. "5 + 3 = 9."**

??? success "The answer (try first)"

    **Yes**: it is false (0); a false statement is still a logical statement.

**4. "Is the Wi-Fi on?"**

??? success "The answer (try first)"

    **No**: a question has no truth value; its answer would be a statement.

**5. "The battery is above 20%."**

??? success "The answer (try first)"

    **Yes**: at any moment it is true or false: a phone checks exactly this.

**6. "Wow, what a goal!"**

??? success "The answer (try first)"

    **No**: an exclamation is neither true nor false.

**7. "Every even number is divisible by 2."**

??? success "The answer (try first)"

    **Yes**: it is true (1).

**8. "Download the update now."**

??? success "The answer (try first)"

    **No**: an order is neither true nor false.

**9. "The password has at least 8 characters."**

??? success "The answer (try first)"

    **Yes**: it is true or false for any password: a login page checks it.

**10. "Let's meet after school."**

??? success "The answer (try first)"

    **No**: a suggestion is neither true nor false.

**11. "10 is greater than 20."**

??? success "The answer (try first)"

    **Yes**: it is false (0).

**12. "Who scored the most runs?"**

??? success "The answer (try first)"

    **No**: a question has no truth value.

**13. "The order has been delivered."**

??? success "The answer (try first)"

    **Yes**: the app shows it as true or false.

**14. "Have a nice day!"**

??? success "The answer (try first)"

    **No**: a wish is neither true nor false.

**15. "x > 5", where x is the marks a student typed**

??? success "The answer (try first)"

    **Yes**: once x has a value, it is true or false: this is what an if in Python checks (Chapter 9).

**16. "Mumbai is in Gujarat."**

??? success "The answer (try first)"

    **Yes**: it is false (0).

**17. "Don't share your OTP."**

??? success "The answer (try first)"

    **No**: a warning, an order, is neither true nor false.

**18. "The light is on."**

??? success "The answer (try first)"

    **Yes**: it is true or false: the light is a Boolean value.

**19. "Blue is the best colour."**

??? success "The answer (try first)"

    **No**: an opinion: people disagree, and it cannot be checked as true or false.

**20. "The cart is empty."**

??? success "The answer (try first)"

    **Yes**: it is true or false at any moment.

**In one line:** a **Boolean value** is one of only two values, 1 (true, on, yes) or 0 (false, off, no); a **truth table** lists the output for every combination of inputs: 2ⁿ rows for n inputs.
