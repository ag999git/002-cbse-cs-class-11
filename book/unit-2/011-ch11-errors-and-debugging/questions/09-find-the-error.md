# Chapter 11: Errors and Debugging: Find the error and the reason (25)

*Chapter 11 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.0.*

Each program stops with an error. Find the line, give the kind of error and the reason, and correct it. The message was made by running the program.

**Q1.** *(M · 11.3)* Typed: 14.

```python
age = input("Age: ")
print("In five years:", age + 5)
```

**Answer.** Line 2, a run-time error: `TypeError: can only concatenate str (not "int") to str`. *Why:* `input()` gives a string; a string and a number cannot be added. Corrected:

```python
age = int(input("Age: "))
print("In five years:", age + 5)
```

```text
Age: 14
In five years: 19
```

**Q2.** *(M · 11.3)* Typed: 7, 2.

```python
a = input("a: ")
b = input("b: ")
print(float(a / b))
```

**Answer.** Line 3, a run-time error: `TypeError: unsupported operand type(s) for /: 'str' and 'str'`. *Why:* The division is done before `float()`, on two strings. Convert each value first. Corrected:

```python
a = input("a: ")
b = input("b: ")
print(float(a) / float(b))
```

```text
a: 7
b: 2
3.5
```

**Q3.** *(M · 11.3)*

```python
print(int("3.14"))
```

**Answer.** Line 1, a run-time error: `ValueError: invalid literal for int() with base 10: '3.14'`. *Why:* `int()` takes whole-number text only. Corrected:

```python
print(float("3.14"))
```

```text
3.14
```

**Q4.** *(E · 11.2)* Typed: -4.

```python
x = int(input("x: "))
print(abs(x)
```

**Answer.** Line 2, a syntax error: `SyntaxError: '(' was never closed`. *Why:* A bracket is not closed. Corrected:

```python
x = int(input("x: "))
print(abs(x))
```

```text
x: -4
4
```

**Q5.** *(M · 11.3)* Typed: 6.

```python
num = int(rawinput("Number: "))
print(num * 2)
```

**Answer.** Line 1, a run-time error: `NameError: name 'rawinput' is not defined`. *Why:* `rawinput` is not a function in Python 3: `input()`. Corrected:

```python
num = int(input("Number: "))
print(num * 2)
```

```text
Number: 6
12
```

**Q6.** *(E · 11.2)*

```python
n = 5
IF n > 3:
    print("big")
```

**Answer.** Line 2, a syntax error: `SyntaxError: invalid syntax`. *Why:* Keywords are in small letters. Corrected:

```python
n = 5
if n > 3:
    print("big")
```

```text
big
```

**Q7.** *(E · 11.2)*

```python
n = 4
if n % 2 == 0:
    print("even")
Else:
    print("odd")
```

**Answer.** Line 4, a syntax error: `SyntaxError: invalid syntax`. *Why:* `Else` is not the keyword `else`. Corrected:

```python
n = 4
if n % 2 == 0:
    print("even")
else:
    print("odd")
```

```text
even
```

**Q8.** *(E · 11.2)*

```python
30 = num
print(num)
```

**Answer.** Line 1, a syntax error: `SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?`. *Why:* A name goes on the left of `=`; a value cannot be given a value. Corrected:

```python
num = 30
print(num)
```

```text
30
```

**Q9.** *(E · 11.2)*

```python
x = -6
if x < 0:
    x = *-1
print(x)
```

**Answer.** Line 3, a syntax error: `SyntaxError: can't use starred expression here`. *Why:* `*` needs a value on its left. Corrected:

```python
x = -6
if x < 0:
    x = x * -1
print(x)
```

```text
6
```

**Q10.** *(E · 11.2)*

```python
total = 450
print("Total is" total)
```

**Answer.** Line 2, a syntax error: `SyntaxError: invalid syntax. Perhaps you forgot a comma?`. *Why:* A comma is missing between the two values. Corrected:

```python
total = 450
print("Total is", total)
```

```text
Total is 450
```

**Q11.** *(E · 11.2)*

```python
for i in range(1, 6):
print(i * i)
```

**Answer.** Line 2, a syntax error: `IndentationError: expected an indented block after 'for' statement on line 1`. *Why:* The loop body must be indented. Corrected:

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

**Q12.** *(M · 11.3)*

```python
marks = [40, 50]
print(marks[2])
```

**Answer.** Line 2, a run-time error: `IndexError: list index out of range`. *Why:* Position 2 does not exist; the last is 1. Corrected:

```python
marks = [40, 50]
print(marks[1])
```

```text
50
```

**Q13.** *(M · 11.3)*

```python
stock = {"red": 5}
print(stock[red])
```

**Answer.** Line 2, a run-time error: `NameError: name 'red' is not defined`. *Why:* Without quotes, `red` is a name with no value; the key is the string `"red"`. Corrected:

```python
stock = {"red": 5}
print(stock["red"])
```

```text
5
```

**Q14.** *(M · 11.3)*

```python
rate = 5
print("Rate: " + rate + "%")
```

**Answer.** Line 2, a run-time error: `TypeError: can only concatenate str (not "int") to str`. *Why:* A number cannot be joined to strings with `+`; use `str()` or commas. Corrected:

```python
rate = 5
print("Rate: " + str(rate) + "%")
```

```text
Rate: 5%
```

**Q15.** *(M · 11.3)*

```python
n = 0
print(100 / n)
```

**Answer.** Line 2, a run-time error: `ZeroDivisionError: division by zero`. *Why:* Division by zero (here the value of `n` must change). Corrected:

```python
n = 4
print(100 / n)
```

```text
25.0
```

**Q16.** *(M · 11.3)*

```python
print(len(12345))
```

**Answer.** Line 1, a run-time error: `TypeError: object of type 'int' has no len()`. *Why:* A number has no length; count the characters of its text. Corrected:

```python
print(len(str(12345)))
```

```text
5
```

**Q17.** *(M · 11.3)*

```python
for i in range(3.0):
    print(i)
```

**Answer.** Line 1, a run-time error: `TypeError: 'float' object cannot be interpreted as an integer`. *Why:* `range()` takes whole numbers only. Corrected:

```python
for i in range(3):
    print(i)
```

```text
0
1
2
```

**Q18.** *(M · 11.3)*

```python
word = "SALE"
print(word * 1.5)
```

**Answer.** Line 2, a run-time error: `TypeError: can't multiply sequence by non-int of type 'float'`. *Why:* A string is repeated a whole number of times only. Corrected:

```python
word = "SALE"
print(word * 2)
```

```text
SALESALE
```

**Q19.** *(E · 11.2)*

```python
k = 12
if k % 4 = 0:
    print("yes")
```

**Answer.** Line 2, a syntax error: `SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?`. *Why:* `=` gives a value; `==` compares. Corrected:

```python
k = 12
if k % 4 == 0:
    print("yes")
```

```text
yes
```

**Q20.** *(M · 11.3)*

```python
Print("Welcome")
```

**Answer.** Line 1, a run-time error: `NameError: name 'Print' is not defined. Did you mean: 'print'?`. *Why:* `print` is in small letters; `Print` is an unknown name. Corrected:

```python
print("Welcome")
```

```text
Welcome
```

**Q21.** *(E · 11.2)*

```python
stock = 5
while stock >= 1
    stock = stock - 1
```

**Answer.** Line 2, a syntax error: `SyntaxError: expected ':'`. *Why:* The `while` header has no colon. Corrected:

```python
stock = 5
while stock >= 1:
    stock = stock - 1
```

```text

```

**Q22.** *(E · 11.2)*

```python
name = "Ravi
print(name)
```

**Answer.** Line 1, a syntax error: `SyntaxError: unterminated string literal (detected at line 1)`. *Why:* The string is never closed. Corrected:

```python
name = "Ravi"
print(name)
```

```text
Ravi
```

**Q23.** *(M · 11.3)* Typed: five hundred.

```python
price = float(input("Price: "))
print(price * 1.18)
```

**Answer.** Line 1, a run-time error: `ValueError: could not convert string to float: 'five hundred'`. *Why:* The program is correct; the input is not a number. Type 500.

**Q24.** *(M · 11.3)*

```python
a = 10
b = 3
print("Quotient:", a // b, "Remainder:", a % B)
```

**Answer.** Line 3, a run-time error: `NameError: name 'B' is not defined. Did you mean: 'b'?`. *Why:* `B` is not `b`. Corrected:

```python
a = 10
b = 3
print("Quotient:", a // b, "Remainder:", a % b)
```

```text
Quotient: 3 Remainder: 1
```

**Q25.** *(E · 11.2)*

```python
true_marks = 40
if true_marks > 33 and True
    print("Pass")
```

**Answer.** Line 2, a syntax error: `SyntaxError: expected ':'`. *Why:* The `if` header has no colon. Corrected:

```python
true_marks = 40
if true_marks > 33 and True:
    print("Pass")
```

```text
Pass
```

