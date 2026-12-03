# Chapter 10: Loops: Case studies (5)

*Chapter 10 · Questions (online). Four to five marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

## Case 1: The store's loyalty points

A customer gets 1 point for every ₹100 of a bill. The cashier types the bills of one customer for the month, ending with 0. (a) Which loop suits this, and why? (b) Write the program to print the total spent and the points. (c) What does it print for 450, 1200, 80, 0? *(M · 10.2–10.8)*

**Answer.**

```python
total = 0
bill = float(input("Bill: "))
while bill != 0:
    total = total + bill
    bill = float(input("Bill: "))
print("Spent:", total)
print("Points:", int(total // 100))
```

*Output (typed: 450, 1200, 80, 0):* `Spent: 1730.0` / `Points: 17`

(a) `while`: the number of bills is not known. (b) The program. (c) See the output.

## Case 2: A school sports day

The time of each of n runners (in seconds) is typed. (a) Print the fastest time. (b) How many runners took less than 15 seconds? (c) Why must the fastest time start at the first runner's time? *(M · 10.2–10.8)*

**Answer.**

```python
n = int(input("Runners: "))
best = float(input("Time: "))
fast = 0
if best < 15:
    fast = 1
for i in range(n - 1):
    t = float(input("Time: "))
    if t < best:
        best = t
    if t < 15:
        fast = fast + 1
print("Fastest:", best)
print("Under 15 s:", fast)
```

*Output (typed: 4, 16.2, 14.8, 15.0, 13.9):* `Fastest: 13.9` / `Under 15 s: 2`

(a), (b) The program; (c) starting at 0 would always say 0 seconds.

## Case 3: A savings plan

Riya saves ₹500 in the first month and ₹100 more every month than the month before. (a) In which month do her savings first reach ₹10,000? (b) Why is this a `while` loop? *(M · 10.2–10.8)*

**Answer.**

```python
month = 1
save = 500
total = 500
while total < 10000:
    month = month + 1
    save = save + 100
    total = total + save
print("Month:", month)
print("Total:", total)
```

*Output:* `Month: 11` / `Total: 11000`

(b) The number of months is what we want to find: it is not known when the loop starts.

## Case 4: Printing a receipt number pattern

A printer prints the row numbers of a 4-row seating chart as 1 / 2 2 / 3 3 3 / 4 4 4 4. (a) Write it with two loops. (b) How many numbers are printed in all? (c) What changes for 6 rows? *(M · 10.2–10.8)*

**Answer.**

```python
n = 4
count = 0
for r in range(1, n + 1):
    for c in range(r):
        print(r, end=" ")
        count = count + 1
    print()
print("Numbers printed:", count)
```

*Output:* `1 ` / `2 2 ` / `3 3 3 ` / `4 4 4 4 ` / `Numbers printed: 10`

(b) 1 + 2 + 3 + 4 = 10. (c) Only `n = 6`: then 21 numbers.

## Case 5: A PIN with three tries

An app asks for a 4-digit PIN (1234) at most three times. (a) Write the program with `while` and `break`. (b) What is printed for 1111, 1234? (c) What is printed for three wrong PINs? *(M · 10.2–10.8)*

**Answer.**

```python
tries = 0
while tries < 3:
    pin = int(input("PIN: "))
    tries = tries + 1
    if pin == 1234:
        print("Welcome")
        break
if pin != 1234:
    print("Card blocked")
```

*Output (typed: 1111, 1234):* `Welcome`

(c) "Card blocked" after the third try.

