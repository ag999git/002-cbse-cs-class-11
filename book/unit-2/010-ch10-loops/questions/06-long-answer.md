# Chapter 10: Loops: Long-answer questions (10)

*Chapter 10 · Questions (online). Three to five marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** Explain the `while` loop with its four parts, a flowchart in words, and a program that prints the even numbers from 2 to 20. *(M · 10.2)*

**Answer.**

```python
n = 2
while n <= 20:
    print(n, end=" ")
    n = n + 2
print()
```

*Output:* `2 4 6 8 10 12 14 16 18 20 `

*Explanation:* Initialise `n = 2`; the test `n <= 20` is asked before every iteration (Yes → body, No → leave the loop); the body prints `n`; the update adds 2. The flowchart: a box, a diamond, the body, and an arrow back to the diamond.

**Q2.** Explain `range()` with all three forms, the rule for a negative step and empty ranges, with an example of each. *(M · 10.4)*

**Answer.**

```python
print(list(range(4)))
print(list(range(3, 8)))
print(list(range(1, 10, 3)))
print(list(range(10, 0, -4)))
print(list(range(8, 3)))
```

*Output:* `[0, 1, 2, 3]` / `[3, 4, 5, 6, 7]` / `[1, 4, 7]` / `[10, 6, 2]` / `[]`

*Explanation:* One argument: from 0; two: from the start; three: with a step. A negative step goes down and must start above the stop. A start on the wrong side gives an empty range.

**Q3.** Compare `for` and `while` in a table (number of iterations, who writes the parts, risk of an infinite loop, typical use), and rewrite one loop each way. *(M · 10.6)*

**Answer.**

```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
total = 0
i = 1
while i <= 5:
    total = total + i
    i = i + 1
print(total)
```

*Output:* `15` / `15`

*Explanation:* `for`: the number of iterations is known, `for` and `range()` do the start, test and update, no risk over a range; `while`: depends on what happens, you write all four parts, an infinite loop if the update is wrong. Both loops print 15.

**Q4.** Explain `break` and `continue` with one program that uses both, and its output. *(M · 10.7)*

**Answer.**

```python
for n in range(1, 12):
    if n % 3 == 0:
        continue
    if n > 8:
        break
    print(n, end=" ")
print()
```

*Output:* `1 2 4 5 7 8 `

*Explanation:* Multiples of 3 are skipped by `continue`; at the first number above 8 that is not a multiple of 3 (10) the loop ends with `break`.

**Q5.** Write a program to print the pattern 5 4 3 2 1 / 5 4 3 2 / 5 4 3 / 5 4 / 5, and explain the two loops. *(H · 10.8)*

**Answer.**

```python
for r in range(1, 6):
    for c in range(5, r - 1, -1):
        print(c, end=" ")
    print()
```

*Output:* `5 4 3 2 1 ` / `5 4 3 2 ` / `5 4 3 ` / `5 4 ` / `5 `

*Explanation:* The outer loop counts the rows; row r prints from 5 down to r with the inner loop; `print()` ends the row.

**Q6.** Write a program to read n and print the sum of the series 1 + 1/2² + 1/3² + … + 1/n². *(M · 10.9)*

**Answer.**

```python
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    total = total + 1 / i ** 2
print("Sum:", total)
```

*Output (typed: 5):* `Sum: 1.4636111111111112`

*Explanation:* An accumulator from 0; the i-th term is 1 / i².

**Q7.** Write a program to read a number and print its reverse and whether it is a palindrome. *(M · 10.9)*

**Answer.**

```python
n = int(input("Number: "))
rev = 0
m = n
while m > 0:
    rev = rev * 10 + m % 10
    m = m // 10
print("Reverse:", rev)
print("Palindrome:", rev == n)
```

*Output (typed: 1331):* `Reverse: 1331` / `Palindrome: True`

*Explanation:* `m % 10` is the last digit; `rev * 10 + digit` adds it at the right of the reverse; `m // 10` drops it.

**Q8.** Write a program to read n and print the first n multiples of 7 on one line, then their sum. *(E · 10.9)*

**Answer.**

```python
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    print(7 * i, end=" ")
    total = total + 7 * i
print()
print("Sum:", total)
```

*Output (typed: 6):* `7 14 21 28 35 42 ` / `Sum: 147`

*Explanation:* The i-th multiple is 7 × i; `end=" "` keeps them on one line.

**Q9.** Write a menu program that repeats until the user chooses 3: choice 1 prints the square of a number, choice 2 its cube. *(M · 10.7)*

**Answer.**

```python
while True:
    choice = int(input("1 Square 2 Cube 3 Exit: "))
    if choice == 3:
        break
    x = int(input("Number: "))
    if choice == 1:
        print(x * x)
    elif choice == 2:
        print(x ** 3)
    else:
        print("Not on the menu")
```

*Output (typed: 1, 4, 2, 3, 7, 5, 3):* `16` / `27` / `Not on the menu`

*Explanation:* The menu is inside `while True:`, so it comes back after every choice; 3 leaves with `break`.

**Q10.** Write a program to read 10 marks and print how many are 33 or more, and the average. *(M · 10.3)*

**Answer.**

```python
passed = 0
total = 0
for i in range(10):
    m = float(input("Marks: "))
    total = total + m
    if m >= 33:
        passed = passed + 1
print("Passed:", passed)
print("Average:", total / 10)
```

*Output (typed: 45, 30, 67, 89, 12, 33, 50, 78, 90, 25):* `Passed: 7` / `Average: 51.9`

*Explanation:* A counter (passed) and an accumulator (total) in one loop of ten iterations.

