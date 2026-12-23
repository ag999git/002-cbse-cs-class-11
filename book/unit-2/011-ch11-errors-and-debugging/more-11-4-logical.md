# Online for 11.4: logical errors

*Chapter 11 · section 11.4. Twenty-one logical errors from Chapters 7 to 10, each with the test input that finds it; choosing tests that a wrong formula cannot pass by luck; the flowcharts and trace tables of the section's programs.*

## Practice: Twenty-one logical errors, each with the test that finds it

Every program below runs and ends normally: no message. Only the test shows the error: the answer worked out by hand does not match what the program prints. Each wrong and corrected program was run with the test input shown.

### 1. The total of three marks

```python
a = input()
b = input()
c = input()
print(a + b + c)
```

*Test (typed: 45, 38, 50).* Worked out by hand: **133**. The program prints: **453850**. *Why:* `input()` gives strings, and `+` joins strings.

*Corrected:*

```python
a = int(input())
b = int(input())
c = int(input())
print(a + b + c)
```

### 2. The sum 1 + 2 + … + n

```python
n = int(input())
s = 0
for i in range(1, n):
    s = s + i
print(s)
```

*Test (typed: 4).* Worked out by hand: **10**. The program prints: **6**. *Why:* `range(1, n)` stops before `n`.

*Corrected:*

```python
n = int(input())
s = 0
for i in range(1, n + 1):
    s = s + i
print(s)
```

### 3. Pass from 33 marks

```python
m = int(input())
if m > 33:
    print("Pass")
else:
    print("Fail")
```

*Test (typed: 33).* Worked out by hand: **Pass**. The program prints: **Fail**. *Why:* `>` leaves out the edge value 33.

*Corrected:*

```python
m = int(input())
if m >= 33:
    print("Pass")
else:
    print("Fail")
```

### 4. A weekend day

```python
d = input()
if d == "Sat" and d == "Sun":
    print("Holiday")
else:
    print("Working day")
```

*Test (typed: Sun).* Worked out by hand: **Holiday**. The program prints: **Working day**. *Why:* A day cannot be both: `and` is never true here.

*Corrected:*

```python
d = input()
if d == "Sat" or d == "Sun":
    print("Holiday")
else:
    print("Working day")
```

### 5. The total of n prices

```python
n = int(input())
for i in range(n):
    total = 0
    total = total + int(input())
print(total)
```

*Test (typed: 3, 10, 20, 30).* Worked out by hand: **60**. The program prints: **30**. *Why:* `total` is set to 0 again at every iteration.

*Corrected:*

```python
n = int(input())
total = 0
for i in range(n):
    total = total + int(input())
print(total)
```

### 6. Count the items

```python
count = 1
for item in [499, 1299, 250]:
    count = count + 1
print(count)
```

*Test (no input).* Worked out by hand: **3**. The program prints: **4**. *Why:* The counter should start at 0.

*Corrected:*

```python
count = 0
for item in [499, 1299, 250]:
    count = count + 1
print(count)
```

### 7. The average of two numbers

```python
a = int(input())
b = int(input())
print(a + b / 2)
```

*Test (typed: 450, 1200).* Worked out by hand: **825.0**. The program prints: **1050.0**. *Why:* `/` is done before `+`.

*Corrected:*

```python
a = int(input())
b = int(input())
print((a + b) / 2)
```

### 8. The exact average of 7 and 8

```python
print((7 + 8) // 2)
```

*Test (no input).* Worked out by hand: **7.5**. The program prints: **7**. *Why:* `//` drops the fraction.

*Corrected:*

```python
print((7 + 8) / 2)
```

### 9. Marks out of 50 as a percentage

```python
m = int(input())
print(m / 100 * 50)
```

*Test (typed: 40).* Worked out by hand: **80.0**. The program prints: **20.0**. *Why:* The formula is upside down.

*Corrected:*

```python
m = int(input())
print(m / 50 * 100)
```

### 10. One grade for each mark

```python
m = int(input())
if m >= 75:
    print("A")
if m >= 40:
    print("B")
```

*Test (typed: 90).* Worked out by hand: **A**. The program prints: **A / B**. *Why:* Two separate `if`s: both can be true.

*Corrected:*

```python
m = int(input())
if m >= 75:
    print("A")
elif m >= 40:
    print("B")
```

### 11. Grades A from 75, B from 40, else C

```python
m = int(input())
if m >= 40:
    print("B")
elif m >= 75:
    print("A")
else:
    print("C")
```

*Test (typed: 90).* Worked out by hand: **A**. The program prints: **B**. *Why:* The wider test comes first, so 90 never reaches `>= 75`.

*Corrected:*

```python
m = int(input())
if m >= 75:
    print("A")
elif m >= 40:
    print("B")
else:
    print("C")
```

### 12. The total, printed once at the end

```python
total = 0
for p in [100, 200, 300]:
    total = total + p
    print(total)
```

*Test (no input).* Worked out by hand: **600**. The program prints: **100 / 300 / 600**. *Why:* The `print()` is inside the loop.

*Corrected:*

```python
total = 0
for p in [100, 200, 300]:
    total = total + p
print(total)
```

### 13. Swap a and b

```python
a = 5
b = 9
a = b
b = a
print(a, b)
```

*Test (no input).* Worked out by hand: **9 5**. The program prints: **9 9**. *Why:* After `a = b`, the old value of `a` is lost.

*Corrected:*

```python
a = 5
b = 9
a, b = b, a
print(a, b)
```

### 14. Count to 3

```python
count = 0
for i in range(3):
    count == count + 1
print(count)
```

*Test (no input).* Worked out by hand: **3**. The program prints: **0**. *Why:* `==` compares and throws the answer away; it does not give a value.

*Corrected:*

```python
count = 0
for i in range(3):
    count = count + 1
print(count)
```

### 15. The largest of three numbers typed

```python
big = 0
for i in range(3):
    x = int(input())
    if x > big:
        big = x
print(big)
```

*Test (typed: -5, -2, -9).* Worked out by hand: **-2**. The program prints: **0**. *Why:* `big` starts at 0, larger than every negative number.

*Corrected:*

```python
big = int(input())
for i in range(2):
    x = int(input())
    if x > big:
        big = x
print(big)
```

### 16. The last digit of a number

```python
n = int(input())
print(n // 10)
```

*Test (typed: 4721).* Worked out by hand: **1**. The program prints: **472**. *Why:* `// 10` drops the last digit; `% 10` gives it.

*Corrected:*

```python
n = int(input())
print(n % 10)
```

### 17. 17.9 to the nearest whole number

```python
print(int(17.9))
```

*Test (no input).* Worked out by hand: **18**. The program prints: **17**. *Why:* `int()` cuts off the fraction; it does not round.

*Corrected:*

```python
print(round(17.9))
```

### 18. Fahrenheit to Celsius

```python
f = float(input())
print(f - 32 * 5 / 9)
```

*Test (typed: 212).* Worked out by hand: **100.0**. The program prints: **194.22222222222223**. *Why:* `*` and `/` are done before `-`: brackets needed.

*Corrected:*

```python
f = float(input())
print((f - 32) * 5 / 9)
```

### 19. A leap year

```python
y = int(input())
if y % 4 == 0:
    print("Leap")
else:
    print("Not leap")
```

*Test (typed: 1900).* Worked out by hand: **Not leap**. The program prints: **Leap**. *Why:* 1900 is divisible by 4 but not a leap year (divisible by 100, not by 400).

*Corrected:*

```python
y = int(input())
if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:
    print("Leap")
else:
    print("Not leap")
```

### 20. Pass from 33, marks compared

```python
m = input()
if m >= "33":
    print("Pass")
else:
    print("Fail")
```

*Test (typed: 100).* Worked out by hand: **Pass**. The program prints: **Fail**. *Why:* Strings are compared letter by letter: "100" < "33" because "1" < "3".

*Corrected:*

```python
m = int(input())
if m >= 33:
    print("Pass")
else:
    print("Fail")
```

### 21. 10% off a price

```python
price = 500
price - price * 10 / 100
print(price)
```

*Test (no input).* Worked out by hand: **450.0**. The program prints: **500**. *Why:* The line works out the new price and throws it away.

*Corrected:*

```python
price = 500
price = price - price * 10 / 100
print(price)
```

## Explained: Tests that a wrong formula cannot pass by luck

The book's warning: a program that works out the price of one item as `items / total` instead of `total / items` passes a test with 5 items for ₹5, because then both give 1.0. Choose test values that are **different from each other** and **not 0 or 1**, so that a wrong formula gives a different answer:

| Test | `total / items` (right) | `items / total` (wrong) | Does the test catch it? |
|---|:-:|:-:|---|
| 5 items for ₹5 | 1.0 | 1.0 | No |
| 1 items for ₹1 | 1.0 | 1.0 | No |
| 4 items for ₹100 | 25.0 | 0.04 | Yes |
| 3 items for ₹750 | 250.0 | 0.004 | Yes |

## Flowcharts: the three test marks and "meant to add 1 + 2 + … + n", before and after the correction, with their trace tables

Each program of the book is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. When the program stops with a run-time error, the path ends at the box where Python stops.

### Three test marks added (11.4): joined, not added {#marks3}

*In the book: section 11.4.* Read the marks of three tests and print their total (as printed in the book: with the error).

![Flowchart of Three test marks added (11.4): joined, not added: the path of 45, 38, 50 in orange](../../assets/images/ch11/c11-web-marks3-path.png){ width="480" }

*The orange path is the run with the input 45, 38, 50.*

```text
 1  t1 = input("Test 1: ")
 2  t2 = input("Test 2: ")
 3  t3 = input("Test 3: ")
 4  print("Total:", t1 + t2 + t3)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input t1, t2, t3 | 1: `t1 = input("Test 1: ")`; 2: `t2 = input("Test 2: ")`; 3: `t3 = input("Test 3: ")` |
| 3 | Print "Total:", t1 + t2 + t3 | 4: `print("Total:", t1 + t2 + t3)` |

*The screen for 45, 38, 50:*

```text
Test 1: 45
Test 2: 38
Test 3: 50
Total: 453850
```

*The trace table for 45, 38, 50* (a value in bold has just changed):

| Step | Box | `t1` | `t2` | `t3` | Answer or output |
|:-:|---|:-:|:-:|:-:|---|
| 1 | 2: Input t1, t2, t3 | **'45'** | **'38'** | **'50'** |  |
| 2 | 3: Print "Total:", t1 + t2 + t3 | '45' | '38' | '50' | Total: 453850 |

**Answer.** input() gives strings, so + joins them.

### Three test marks added, corrected (11.4) {#marks3-fixed}

*In the book: section 11.4.* The same, corrected: each input converted with `int()`.

![Flowchart of Three test marks added, corrected (11.4): the path of 45, 38, 50 in orange](../../assets/images/ch11/c11-web-marks3-fixed-path.png){ width="480" }

*The orange path is the run with the input 45, 38, 50.*

```text
 1  t1 = int(input("Test 1: "))
 2  t2 = int(input("Test 2: "))
 3  t3 = int(input("Test 3: "))
 4  print("Total:", t1 + t2 + t3)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input t1, t2, t3 | 1: `t1 = int(input("Test 1: "))`; 2: `t2 = int(input("Test 2: "))`; 3: `t3 = int(input("Test 3: "))` |
| 3 | Print "Total:", t1 + t2 + t3 | 4: `print("Total:", t1 + t2 + t3)` |

*The screen for 45, 38, 50:*

```text
Test 1: 45
Test 2: 38
Test 3: 50
Total: 133
```

*The trace table for 45, 38, 50* (a value in bold has just changed):

| Step | Box | `t1` | `t2` | `t3` | Answer or output |
|:-:|---|:-:|:-:|:-:|---|
| 1 | 2: Input t1, t2, t3 | **45** | **38** | **50** |  |
| 2 | 3: Print "Total:", t1 + t2 + t3 | 45 | 38 | 50 | Total: 133 |

**Answer.** int() round every input(): the total is 133.

### Meant to add 1 + 2 + … + n (11.4): one short {#sum1n}

*In the book: section 11.4.* Read n and print 1 + 2 + … + n (as printed in the book: with the error).

![Flowchart of Meant to add 1 + 2 + … + n (11.4): one short: the path of 4 in orange](../../assets/images/ch11/c11-web-sum1n-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n):
 4      total = total + i
 5  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n):` |
| 5 | i < n? | 3: `for i in range(1, n):` |
| 6 | total = total + i | 4: `total = total + i` |
| 7 | i = i + 1 | 3: `for i in range(1, n):` |
| 8 | Print "Total:", total | 5: `print("Total:", total)` |

*The screen for 4:*

```text
n: 4
Total: 6
```

*The trace table for 4* (a value in bold has just changed):

| Step | Box | `n` | `total` | `i` | Answer or output |
|:-:|---|:-:|:-:|:-:|---|
| 1 | 2: Input n | **4** |  |  |  |
| 2 | 3: total = 0 | 4 | **0** |  |  |
| 3 | 4: i = 1 | 4 | 0 | **1** |  |
| 4 | 5: i < n? | 4 | 0 | 1 | Yes |
| 5 | 6: total = total + i | 4 | **1** | 1 |  |
| 6 | 7: i = i + 1 | 4 | 1 | **2** |  |
| 7 | 5: i < n? | 4 | 1 | 2 | Yes |
| 8 | 6: total = total + i | 4 | **3** | 2 |  |
| 9 | 7: i = i + 1 | 4 | 3 | **3** |  |
| 10 | 5: i < n? | 4 | 3 | 3 | Yes |
| 11 | 6: total = total + i | 4 | **6** | 3 |  |
| 12 | 7: i = i + 1 | 4 | 6 | **4** |  |
| 13 | 5: i < n? | 4 | 6 | 4 | No |
| 14 | 8: Print "Total:", total | 4 | 6 | 4 | Total: 6 |

**Answer.** range(1, n) stops before n: 4 is never added.

*Other inputs:* 1 → `Total: 0`; 5 → `Total: 10`.

### Meant to add 1 + 2 + … + n, corrected (11.4) {#sum1n-fixed}

*In the book: section 11.4.* The same, corrected.

![Flowchart of Meant to add 1 + 2 + … + n, corrected (11.4): the path of 4 in orange](../../assets/images/ch11/c11-web-sum1n-fixed-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      total = total + i
 5  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | total = total + i | 4: `total = total + i` |
| 7 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 8 | Print "Total:", total | 5: `print("Total:", total)` |

*The screen for 4:*

```text
n: 4
Total: 10
```

*The trace table for 4* (a value in bold has just changed):

| Step | Box | `n` | `total` | `i` | Answer or output |
|:-:|---|:-:|:-:|:-:|---|
| 1 | 2: Input n | **4** |  |  |  |
| 2 | 3: total = 0 | 4 | **0** |  |  |
| 3 | 4: i = 1 | 4 | 0 | **1** |  |
| 4 | 5: i ≤ n? | 4 | 0 | 1 | Yes |
| 5 | 6: total = total + i | 4 | **1** | 1 |  |
| 6 | 7: i = i + 1 | 4 | 1 | **2** |  |
| 7 | 5: i ≤ n? | 4 | 1 | 2 | Yes |
| 8 | 6: total = total + i | 4 | **3** | 2 |  |
| 9 | 7: i = i + 1 | 4 | 3 | **3** |  |
| 10 | 5: i ≤ n? | 4 | 3 | 3 | Yes |
| 11 | 6: total = total + i | 4 | **6** | 3 |  |
| 12 | 7: i = i + 1 | 4 | 6 | **4** |  |
| 13 | 5: i ≤ n? | 4 | 6 | 4 | Yes |
| 14 | 6: total = total + i | 4 | **10** | 4 |  |
| 15 | 7: i = i + 1 | 4 | 10 | **5** |  |
| 16 | 5: i ≤ n? | 4 | 10 | 5 | No |
| 17 | 8: Print "Total:", total | 4 | 10 | 5 | Total: 10 |

**Answer.** range(1, n + 1): 10 for n = 4.

*Other inputs:* 1 → `Total: 1`; 5 → `Total: 15`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
