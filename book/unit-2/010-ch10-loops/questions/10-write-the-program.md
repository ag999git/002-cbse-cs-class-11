# Chapter 10: Loops: Write the program (15)

*Chapter 10 · Questions (online). Two to four marks each. One answer is shown; others are possible. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** Print the numbers from 1 to 20 that are divisible by 3. *(M · 10.2–10.9)*

**Answer.**

```python
for i in range(3, 21, 3):
    print(i, end=" ")
print()
```

*Output:* `3 6 9 12 15 18 `

**Q2.** Read n and print the squares of 1 to n. *(M · 10.2–10.9)*

**Answer.**

```python
n = int(input("n: "))
for i in range(1, n + 1):
    print(i * i)
```

*Output (typed: 4):* `1` / `4` / `9` / `16`

**Q3.** Read n and print n, n − 1, …, 1 on one line. *(M · 10.2–10.9)*

**Answer.**

```python
n = int(input("n: "))
for i in range(n, 0, -1):
    print(i, end=" ")
print()
```

*Output (typed: 6):* `6 5 4 3 2 1 `

**Q4.** Read a number and print how many digits it has (0 has one digit). *(M · 10.2–10.9)*

**Answer.**

```python
n = int(input("Number: "))
count = 1
while n >= 10:
    n = n // 10
    count = count + 1
print("Digits:", count)
```

*Output (typed: 40521):* `Digits: 5`

**Q5.** Read numbers until 0 is typed and print the largest. *(M · 10.2–10.9)*

**Answer.**

```python
x = int(input("Number: "))
big = x
while x != 0:
    if x > big:
        big = x
    x = int(input("Number: "))
print("Largest:", big)
```

*Output (typed: 7, -2, 19, 4, 0):* `Largest: 19`

**Q6.** Print the sum of the even numbers from 2 to 100. *(M · 10.2–10.9)*

**Answer.**

```python
total = 0
for i in range(2, 101, 2):
    total = total + i
print(total)
```

*Output:* `2550`

**Q7.** Read x and n and print x to the power n with a loop (no `**`). *(M · 10.2–10.9)*

**Answer.**

```python
x = int(input("x: "))
n = int(input("n: "))
p = 1
for i in range(n):
    p = p * x
print(p)
```

*Output (typed: 3, 4):* `81`

**Q8.** Read a word and print it backwards with a loop. *(M · 10.2–10.9)*

**Answer.**

```python
w = input("Word: ")
back = ""
for ch in w:
    back = ch + back
print(back)
```

*Output (typed: LOOP):* `POOL`

**Q9.** Read a word and count its vowels. *(M · 10.2–10.9)*

**Answer.**

```python
w = input("Word: ")
count = 0
for ch in w:
    if ch in "aeiouAEIOU":
        count = count + 1
print("Vowels:", count)
```

*Output (typed: Education):* `Vowels: 5`

**Q10.** Print the first 8 terms of 1, 3, 6, 10, 15, … (each term adds one more than the last). *(M · 10.2–10.9)*

**Answer.**

```python
t = 0
for i in range(1, 9):
    t = t + i
    print(t, end=" ")
print()
```

*Output:* `1 3 6 10 15 21 28 36 `

**Q11.** Read a number and print its multiplication table backwards, from × 10 to × 1. *(M · 10.2–10.9)*

**Answer.**

```python
n = int(input("Number: "))
for i in range(10, 0, -1):
    print(n, "x", i, "=", n * i)
```

*Output (typed: 9):* `9 x 10 = 90` / `9 x 9 = 81` / `9 x 8 = 72` / `9 x 7 = 63` / `9 x 6 = 54` / `9 x 5 = 45` / `9 x 4 = 36` / `9 x 3 = 27` / `9 x 2 = 18` / `9 x 1 = 9`

**Q12.** Print a 4 × 4 square of stars using two loops. *(M · 10.2–10.9)*

**Answer.**

```python
for r in range(4):
    for c in range(4):
        print("*", end=" ")
    print()
```

*Output:* `* * * * ` / `* * * * ` / `* * * * ` / `* * * * `

**Q13.** Read n and print the sum 1 − 2 + 3 − 4 + … ± n. *(M · 10.2–10.9)*

**Answer.**

```python
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    if i % 2 == 1:
        total = total + i
    else:
        total = total - i
print(total)
```

*Output (typed: 7):* `4`

**Q14.** Keep asking for a password until "open" is typed; then print how many tries it took. *(M · 10.2–10.9)*

**Answer.**

```python
tries = 1
pw = input("Password: ")
while pw != "open":
    tries = tries + 1
    pw = input("Password: ")
print("Tries:", tries)
```

*Output (typed: abc, Open, open):* `Tries: 3`

**Q15.** Print all the two-digit numbers whose digits add up to 10. *(M · 10.2–10.9)*

**Answer.**

```python
for n in range(10, 100):
    if n // 10 + n % 10 == 10:
        print(n, end=" ")
print()
```

*Output:* `19 28 37 46 55 64 73 82 91 `

