# Online for 10.1: why loops

*Chapter 10 · section 10.1. Ten everyday tasks to sort into a counting loop, a conditional loop or no loop at all, and the same loops in three other languages.*

## Practice: Counting or conditional?

Section 10.1 names two kinds of loop. A **counting loop** runs a known number of times: Python's `for`. A **conditional loop** runs as long as a condition is true: Python's `while`. A task that is done only once needs **no loop** at all. For each task, decide first, then open the answers.

| | Task |
|:-:|---|
| 1 | At closing time, add up the bills of the day until 0 is typed. |
| 2 | Print one receipt line for each of the 5 items in a cart. |
| 3 | Ask for the OTP again until the right one is typed. |
| 4 | Print the table of 7, from 7 × 1 to 7 × 10. |
| 5 | Take 10% off one bill and print the new amount. |
| 6 | Charge a phone from 70% until it is full. |
| 7 | Send the same reminder to each of the 30 students of a class. |
| 8 | Say whether one number typed by the user is even or odd. |
| 9 | Show the menu of an app again and again until the user chooses Exit. |
| 10 | Add up the digits of a number, 4721 or 98765. |

??? note "Answers"

    | | Loop | Reason |
    |:-:|---|---|
    | 1 | Conditional loop (`while`) | Nobody knows how many bills there will be: the loop ends when 0 is typed. |
    | 2 | Counting loop (`for`) | The number of items, 5, is known before the loop starts. |
    | 3 | Conditional loop (`while`) | It may be right the first time or the fourth: the number of tries is not known. |
    | 4 | Counting loop (`for`) | Ten lines, known in advance. |
    | 5 | No loop | It is done once: one calculation, one print. |
    | 6 | Conditional loop (`while`) | The loop runs while the battery is below 100%: a condition, not a count. |
    | 7 | Counting loop (`for`) | Thirty students: the number of iterations is known. |
    | 8 | No loop | One decision with `if` (Chapter 9), done once. |
    | 9 | Conditional loop (`while`) | The menu comes back until a choice is made: `while True:` with `break` (section 10.7). |
    | 10 | Conditional loop (`while`) | The loop takes off one digit at a time while the number is above 0; how many digits it has is not given. |

**The question to ask** is the one of section 10.1: *do I know, before the loop starts, how many times it will run?* Yes: a counting loop. No, it depends on what happens inside: a conditional loop. Section 10.6 shows that a counting loop can always be written as a `while` too.

## Compare: Loops in C, Java and JavaScript

The loops of this chapter, written in three other languages and each run, are on [the Compare page](compare-loops-in-c-java-javascript.md): the three-part `for` of C, Java and JavaScript, `i++`, the `while` loop, the `do … while` loop that Python does not have, and `break` and `continue`, which work as in Python. It shows why Python needs no counter in its `for`: the range gives the values.

---

*Every output on this page was made by running Python 3.12.0.*
