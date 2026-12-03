# Chapter 11: Errors and Debugging: Correct the code (15)

*Chapter 11 · Questions (online). Two or three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

Rewrite each program after removing **all** its errors (syntax, run-time and logical) and list the corrections. Each corrected program was run; its output is shown.

**Q1.** Read two numbers and print the larger. *(M · 11.8)* Typed: 4, 9.

```python
a = int(input("a: "))
b = int(input("b: ")
if a > b
    print(a)
else:
print(b)
```

**Answer.**

```python
a = int(input("a: "))
b = int(input("b: "))
if a > b:
    print(a)
else:
    print(b)
```

```text
a: 4
b: 9
9
```

Corrections: line 2: the bracket of `int(` closed; line 3: a colon after the `if` header; line 6: `print(b)` indented into the `else` block.

**Q2.** Print the squares of 1 to 5. *(M · 11.8)*

```python
For i in range(1, 5):
    Print(i * i)
```

**Answer.**

```python
for i in range(1, 6):
    print(i * i)
```

```text
1
4
9
16
25
```

Corrections: `For` → `for`; `range(1, 5)` → `range(1, 6)` (5 was left out: a logical error); `Print` → `print`.

**Q3.** Read marks and print Pass from 33, else Fail. *(M · 11.8)* Typed: 40.

```python
m = input("Marks: ")
if m >= 33:
    print("Pass")
else
    print("Fail")
```

**Answer.**

```python
m = int(input("Marks: "))
if m >= 33:
    print("Pass")
else:
    print("Fail")
```

```text
Marks: 40
Pass
```

Corrections: line 1: `int()` round `input()` (a string cannot be compared with 33); line 4: a colon after `else`.

**Q4.** Print the sum of the numbers typed until 0. *(M · 11.8)* Typed: 5, 7, 0.

```python
total = 0
while True:
    n = int(input("n: "))
    if n = 0:
        break
    total = total + n
print("Sum:" total)
```

**Answer.**

```python
total = 0
while True:
    n = int(input("n: "))
    if n == 0:
        break
    total = total + n
print("Sum:", total)
```

```text
n: 5
n: 7
n: 0
Sum: 12
```

Corrections: line 4: `=` → `==`; line 7: a comma between the two values.

**Q5.** Print whether a number is positive, negative or zero. *(M · 11.8)* Typed: -3.

```python
n = int(input("n: "))
if n > 0:
    print("positive")
elif n < 0
    print("negative")
else:
    print("zero")
```

**Answer.**

```python
n = int(input("n: "))
if n > 0:
    print("positive")
elif n < 0:
    print("negative")
else:
    print("zero")
```

```text
n: -3
negative
```

Corrections: line 4: a colon after the `elif` header.

**Q6.** Print the price with 18% GST. *(M · 11.8)* Typed: 500.

```python
price = float(input("Price: ")
gst = price * 18 / 100
print("To pay:", price + GST)
```

**Answer.**

```python
price = float(input("Price: "))
gst = price * 18 / 100
print("To pay:", price + gst)
```

```text
Price: 500
To pay: 590.0
```

Corrections: line 1: the bracket of `float(` closed; line 3: `GST` → `gst`.

**Q7.** Print the even numbers from 2 to 10. *(M · 11.8)*

```python
for i in range(2, 10, 2)
    print(i, end=" ")
```

**Answer.**

```python
for i in range(2, 11, 2):
    print(i, end=" ")
```

```text
2 4 6 8 10
```

Corrections: a colon after the `for` header; `range(2, 10, 2)` → `range(2, 11, 2)` (10 was left out: a logical error).

**Q8.** Count down from 5 to 1. *(M · 11.8)*

```python
n = 5
while n >= 1
    print(n)
    n = n + 1
```

**Answer.**

```python
n = 5
while n >= 1:
    print(n)
    n = n - 1
```

```text
5
4
3
2
1
```

Corrections: line 2: a colon after the `while` header; line 4: `n + 1` → `n - 1` (the loop would never end).

**Q9.** Print the average of three marks. *(M · 11.8)* Typed: 40, 50, 60.

```python
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
avg = a + b + c / 3
print("Average:", Avg)
```

**Answer.**

```python
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
avg = (a + b + c) / 3
print("Average:", avg)
```

```text
a: 40
b: 50
c: 60
Average: 50.0
```

Corrections: line 4: brackets round `a + b + c`; line 5: `Avg` → `avg`.

**Q10.** Print a 10% discount for bills of ₹1000 or more. *(M · 11.8)* Typed: 1000.

```python
bill = float(input("Bill: "))
if bill > 1000:
    bill = bill - bill * 10 / 100
print("To pay:" bill)
```

**Answer.**

```python
bill = float(input("Bill: "))
if bill >= 1000:
    bill = bill - bill * 10 / 100
print("To pay:", bill)
```

```text
Bill: 1000
To pay: 900.0
```

Corrections: line 2: `>` → `>=` (a bill of exactly 1000 got no discount: a logical error); line 4: a comma between the two values.

**Q11.** Print the factorial of n. *(M · 11.8)* Typed: 5.

```python
n = int(input("n: "))
fact = 0
for i in range(1, n + 1):
    fact = fact * i
print(Fact)
```

**Answer.**

```python
n = int(input("n: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print(fact)
```

```text
n: 5
120
```

Corrections: line 2: `fact = 0` → `fact = 1` (a product that starts at 0 stays 0: a logical error); line 5: `Fact` → `fact`.

**Q12.** Print each letter of a word on its own line. *(M · 11.8)* Typed: SALE.

```python
word = input("Word: ")
for ch in word
print(ch)
```

**Answer.**

```python
word = input("Word: ")
for ch in word:
    print(ch)
```

```text
Word: SALE
S
A
L
E
```

Corrections: line 2: a colon after the `for` header; line 3: `print(ch)` indented into the loop.

**Q13.** Read a price and quantity and print the bill. *(M · 11.8)* Typed: 250, 3.

```python
price = float(input("Price: "))
qty = input("Quantity: ")
print("Bill: " + price * qty)
```

**Answer.**

```python
price = float(input("Price: "))
qty = int(input("Quantity: "))
print("Bill:", price * qty)
```

```text
Price: 250
Quantity: 3
Bill: 750.0
```

Corrections: line 2: `int()` round `input()`; line 3: a comma instead of `+` (a string and a number cannot be joined).

**Q14.** Print the multiplication table of 7 up to 7 × 10. *(M · 11.8)*

```python
for i in range(1, 11):
    print("7 x", i, "=", 7 x i)
```

**Answer.**

```python
for i in range(1, 11):
    print("7 x", i, "=", 7 * i)
```

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

Corrections: `7 x i` → `7 * i` (`x` is not the multiplication operator).

**Q15.** Swap two numbers and print them. *(M · 11.8)*

```python
a = 5
b = 9
a = b
b = a
print(a b)
```

**Answer.**

```python
a = 5
b = 9
a, b = b, a
print(a, b)
```

```text
9 5
```

Corrections: lines 3–4: `a, b = b, a` (otherwise the 5 is lost: a logical error); line 5: a comma between `a` and `b`.

