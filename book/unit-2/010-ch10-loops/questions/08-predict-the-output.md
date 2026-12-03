# Chapter 10: Loops: Predict the output (48)

*Chapter 10 · Questions (online). One or two marks each. Write the output, then check. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

## while loops

**Q1.** *(E · 10.2)*

```python
x = 1
while x < 10:
    print(x)
    x = x + 3
```

**Answer.** `1` / `4` / `7` *Why:* x starts at 1 and goes up by 3; the loop ends when `x < 10` becomes false.

**Q2.** *(E · 10.2)*

```python
x = 2
while x < 20:
    print(x)
    x = x + 5
```

**Answer.** `2` / `7` / `12` / `17` *Why:* x starts at 2 and goes up by 5; the loop ends when `x < 20` becomes false.

**Q3.** *(E · 10.2)*

```python
x = 10
while x > 0:
    print(x)
    x = x - 3
```

**Answer.** `10` / `7` / `4` / `1` *Why:* x starts at 10 and goes down by 3; the loop ends when `x > 0` becomes false.

**Q4.** *(E · 10.2)*

```python
x = 5
while x < 30:
    print(x)
    x = x + 7
```

**Answer.** `5` / `12` / `19` / `26` *Why:* x starts at 5 and goes up by 7; the loop ends when `x < 30` becomes false.

**Q5.** *(E · 10.2)*

```python
x = 100
while x > 10:
    print(x)
    x = x - 25
```

**Answer.** `100` / `75` / `50` / `25` *Why:* x starts at 100 and goes down by 25; the loop ends when `x > 10` becomes false.

**Q6.** *(M · 10.2)*

```python
n = 1
while n < 100:
    n = n * 2
print(n)
```

**Answer.** `128` *Why:* The test is asked before each multiplication; the first value that is not below 100 is printed.

**Q7.** *(M · 10.2)*

```python
n = 1
while n < 100:
    n = n * 3
print(n)
```

**Answer.** `243` *Why:* The test is asked before each multiplication; the first value that is not below 100 is printed.

**Q8.** *(M · 10.2)*

```python
n = 1
while n < 100:
    n = n * 4
print(n)
```

**Answer.** `256` *Why:* The test is asked before each multiplication; the first value that is not below 100 is printed.

## Accumulators

**Q9.** *(E · 10.3)*

```python
total = 0
for i in range(1, 4):
    total = total + i * i
print(total)
```

**Answer.** `14` *Why:* 1² + … + 3².

**Q10.** *(E · 10.3)*

```python
total = 0
for i in range(1, 5):
    total = total + i * i
print(total)
```

**Answer.** `30` *Why:* 1² + … + 4².

**Q11.** *(E · 10.3)*

```python
total = 0
for i in range(1, 7):
    total = total + i * i
print(total)
```

**Answer.** `91` *Why:* 1² + … + 6².

**Q12.** *(E · 10.3)*

```python
p = 1
for i in range(2, 5):
    p = p * i
print(p)
```

**Answer.** `24` *Why:* 4! (1 is left out, it changes nothing).

**Q13.** *(E · 10.3)*

```python
p = 1
for i in range(2, 6):
    p = p * i
print(p)
```

**Answer.** `120` *Why:* 5! (1 is left out, it changes nothing).

**Q14.** *(M · 10.3)*

```python
p = 0
for i in range(1, 5):
    p = p * i
print(p)
```

**Answer.** `0` *Why:* A product that starts at 0 stays 0.

## range and for

**Q15.** *(E · 10.4)*

```python
for i in range(4):
    print(i, end=" ")
print("|")
```

**Answer.** `0 1 2 3 |` *Why:* The values: 0, 1, 2, 3; then `|`.

**Q16.** *(E · 10.4)*

```python
for i in range(3, 9):
    print(i, end=" ")
print("|")
```

**Answer.** `3 4 5 6 7 8 |` *Why:* The values: 3, 4, 5, 6, 7, 8; then `|`.

**Q17.** *(E · 10.4)*

```python
for i in range(2, 15, 4):
    print(i, end=" ")
print("|")
```

**Answer.** `2 6 10 14 |` *Why:* The values: 2, 6, 10, 14; then `|`.

**Q18.** *(E · 10.4)*

```python
for i in range(20, 5, -5):
    print(i, end=" ")
print("|")
```

**Answer.** `20 15 10 |` *Why:* The values: 20, 15, 10; then `|`.

**Q19.** *(E · 10.4)*

```python
for i in range(-2, 3):
    print(i, end=" ")
print("|")
```

**Answer.** `-2 -1 0 1 2 |` *Why:* The values: -2, -1, 0, 1, 2; then `|`.

**Q20.** *(E · 10.4)*

```python
for i in range(6, 2):
    print(i, end=" ")
print("|")
```

**Answer.** `|` *Why:* The values: none (an empty range); then `|`.

**Q21.** *(E · 10.4)*

```python
for i in range(0, 10, 3):
    print(i, end=" ")
print("|")
```

**Answer.** `0 3 6 9 |` *Why:* The values: 0, 3, 6, 9; then `|`.

**Q22.** *(M · 10.5)*

```python
for ch in "CODE":
    print(ch * 2, end="-")
print()
```

**Answer.** `CC-OO-DD-EE-` *Why:* Each character twice, each followed by `-`.

**Q23.** *(M · 10.5)*

```python
for ch in "Py":
    print(ch * 2, end="-")
print()
```

**Answer.** `PP-yy-` *Why:* Each character twice, each followed by `-`.

**Q24.** *(E · 10.5)*

```python
for size in ["S", "M", "L"]:
    print("Size", size)
```

**Answer.** `Size S` / `Size M` / `Size L` *Why:* The items of the list, one by one.

**Q25.** *(H · 10.5)*

```python
for i in range(3):
    i = i * 10
    print(i, end=" ")
print(i)
```

**Answer.** `0 10 20 20` *Why:* The `for` gives `i` 0, 1, 2 whatever the body did; after the loop `i` is the last value the body made.

## break and continue

**Q26.** *(E · 10.7)*

```python
for i in range(1, 8):
    if i == 3:
        break
    print(i, end=" ")
print("end")
```

**Answer.** `1 2 end` *Why:* At 3 the loop is left.

**Q27.** *(E · 10.7)*

```python
for i in range(1, 8):
    if i == 5:
        break
    print(i, end=" ")
print("end")
```

**Answer.** `1 2 3 4 end` *Why:* At 5 the loop is left.

**Q28.** *(E · 10.7)*

```python
for i in range(1, 7):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print("end")
```

**Answer.** `1 3 5 end` *Why:* Multiples of 2 are skipped.

**Q29.** *(E · 10.7)*

```python
for i in range(1, 7):
    if i % 4 == 0:
        continue
    print(i, end=" ")
print("end")
```

**Answer.** `1 2 3 5 6 end` *Why:* Multiples of 4 are skipped.

**Q30.** *(M · 10.7)*

```python
n = 10
while True:
    n = n - 3
    if n < 0:
        break
    print(n)
```

**Answer.** `7` / `4` / `1` *Why:* The test in the middle: −2 is not printed.

**Q31.** *(M · 10.7)*

```python
i = 0
while i < 5:
    i = i + 1
    if i == 3:
        continue
    print(i)
```

**Answer.** `1` / `2` / `4` / `5` *Why:* The update comes before `continue`, so the loop goes on.

## Nested loops and print

**Q32.** *(E · 10.8)*

```python
for i in range(2):
    for j in range(3):
        print(i, j)
```

**Answer.** `0 0` / `0 1` / `0 2` / `1 0` / `1 1` / `1 2` *Why:* 2 × 3 = 6 lines.

**Q33.** *(E · 10.8)*

```python
for i in range(3):
    for j in range(2):
        print(i, j)
```

**Answer.** `0 0` / `0 1` / `1 0` / `1 1` / `2 0` / `2 1` *Why:* 3 × 2 = 6 lines.

**Q34.** *(E · 10.8)*

```python
for r in range(1, 4):
    print("#" * r)
```

**Answer.** `#` / `##` / `###` *Why:* Row r has r `#`s.

**Q35.** *(E · 10.8)*

```python
for r in range(1, 5):
    print("#" * r)
```

**Answer.** `#` / `##` / `###` / `####` *Why:* Row r has r `#`s.

**Q36.** *(H · 10.8)*

```python
for r in range(3):
    for c in range(3):
        if c == r:
            break
        print(c, end="")
    print("/")
```

**Answer.** `/` / `0/` / `01/` *Why:* The inner loop stops when c reaches r.

**Q37.** *(M · 10.8)*

```python
print("a", "b", "c", sep="-", end="!")
print("next")
```

**Answer.** `a-b-c!next` *Why:* `sep` between the values, `end` after them.

**Q38.** *(M · 10.8)*

```python
print("a", "b", "c", sep="", end=".")
print("next")
```

**Answer.** `abc.next` *Why:* `sep` between the values, `end` after them.

**Q39.** *(M · 10.8)*

```python
print("a", "b", "c", sep=", ", end="\n")
print("next")
```

**Answer.** `a, b, c` / `next` *Why:* `sep` between the values, `end` after them.

## Programs with numbers

**Q40.** *(M · 10.9)*

```python
n = 4721
s = 0
while n > 0:
    s = s + n % 10
    n = n // 10
print(s)
```

**Answer.** `14` *Why:* The sum of the digits.

**Q41.** *(M · 10.9)*

```python
n = 905
s = 0
while n > 0:
    s = s + n % 10
    n = n // 10
print(s)
```

**Answer.** `14` *Why:* The sum of the digits.

**Q42.** *(M · 10.9)*

```python
n = 7
s = 0
while n > 0:
    s = s + n % 10
    n = n // 10
print(s)
```

**Answer.** `7` *Why:* The sum of the digits.

**Q43.** *(M · 10.9)*

```python
n = 12
count = 0
for d in range(1, n + 1):
    if n % d == 0:
        count = count + 1
print(count)
```

**Answer.** `6` *Why:* The number of factors.

**Q44.** *(M · 10.9)*

```python
n = 13
count = 0
for d in range(1, n + 1):
    if n % d == 0:
        count = count + 1
print(count)
```

**Answer.** `2` *Why:* The number of factors.

**Q45.** *(M · 10.8)*

```python
x = 0
for i in range(6):
    for j in range(3):
        x = x + 1
print(x)
```

**Answer.** `18` *Why:* The inner line runs 6 × 3 times.

**Q46.** *(M · 10.8)*

```python
x = 0
for i in range(6):
    for j in range(2):
        x = x + 1
print(x)
```

**Answer.** `12` *Why:* The inner line runs 6 × 2 times.

**Q47.** *(M · 10.8)*

```python
x = 0
for i in range(5):
    for j in range(5):
        x = x + 1
print(x)
```

**Answer.** `25` *Why:* The inner line runs 5 × 5 times.

**Q48.** *(M · 10.8)*

```python
x = 0
for i in range(5):
    for j in range(3):
        x = x + 1
print(x)
```

**Answer.** `15` *Why:* The inner line runs 5 × 3 times.

