# Online for 5.8: comparing algorithms

*Chapter 5 · section 5.8. The book compares one-by-one search with halving, and four ways to test whether a number is prime, by time and by space. This page links the halving search look by look and the prime tests worked for many numbers, and holds halving for a number from 1 to 1,000, Euclid against listing divisors, and the sum of 1 to n by a loop and by the formula.*

| Online page | What you will find |
|---|---|
| [Halving search, step by step](step-by-step-halving-search.md) | *Step by step:* the halving search, look by look, for more names; why 100 contacts need 7 looks, 1,000 need 10 and 1,00,000 need 17; the guessing game from 1 to 100 |
| [The four prime tests, worked](explained-prime-tests.md) | *Helps you understand:* the four prime tests worked for many numbers, and why each shorter test is still right |
| [Euclid's GCD](step-by-step-euclid-gcd.md#6-why-not-just-list-the-divisors) | *Helps you understand:* Euclid against listing all the divisors |

## Halving: a number from 1 to 1,000

*Helps you understand.* A friend thinks of a number from 1 to 1,000 and answers only "bigger", "smaller" or "yes". Halving always guesses the middle of what is left. The friend's number is 737:

| Look | Still possible | Guess (the middle) | Answer |
|:-:|:-:|:-:|---|
| 1 | 1 to 1000 | 500 | No: it is bigger |
| 2 | 501 to 1000 | 750 | No: it is smaller |
| 3 | 501 to 749 | 625 | No: it is bigger |
| 4 | 626 to 749 | 687 | No: it is bigger |
| 5 | 688 to 749 | 718 | No: it is bigger |
| 6 | 719 to 749 | 734 | No: it is bigger |
| 7 | 735 to 749 | 742 | No: it is smaller |
| 8 | 735 to 741 | 738 | No: it is smaller |
| 9 | 735 to 737 | 736 | No: it is bigger |
| 10 | 737 to 737 | 737 | Yes: found |

*Reading the table:* each "No" throws away half of what is left, so 10 looks found it. Tried for every number from 1 to 1,000, halving never needed more than **10** looks, because 2¹⁰ = 1,024 is more than 1,000. One by one, the number 1,000 would need 1,000 looks.

## Euclid against listing divisors

*Helps you understand.* To find the GCD by listing divisors, divide each number by 1, 2, 3 … up to itself (a trial division for every number up to it), then pick the largest common divisor. Euclid's method divides only until the remainder is 0.

| Pair | GCD | Trial divisions, listing divisors | Divisions, Euclid |
|:-:|:-:|:-:|:-:|
| 30 and 21 | 3 | 51 | 3 |
| 84 and 36 | 12 | 120 | 2 |
| 1071 and 462 | 21 | 1,533 | 3 |
| 987 and 610 | 1 | 1,597 | 14 |

*Reading the table:* the first row is the book's pair: 3 divisions against 51. 987 and 610 are two numbers of the Fibonacci series, the slowest pairs for Euclid's method, and it still needs only 14.

## The sum of 1 to n: a loop or the formula

*Helps you understand.* A loop adds 1, 2, 3 … n one at a time: n additions. The formula n(n + 1) ÷ 2 needs one addition, one multiplication and one division, whatever n is.

| n | Sum | Additions by the loop | Operations by the formula |
|:-:|:-:|:-:|:-:|
| 10 | 55 | 10 | 3 |
| 100 | 5,050 | 100 | 3 |
| 1,000 | 500,500 | 1,000 | 3 |
| 100,000 | 5,000,050,000 | 100,000 | 3 |

*Reading the table:* both give the same sum (55 for n = 10), but the loop's work grows with n and the formula's does not. That is a difference in **time**; neither needs extra memory, so their **space** is the same.

**In one line:** algorithms are compared by **time** (how many steps) and **space** (how much memory); halving needs a list **in order**.
