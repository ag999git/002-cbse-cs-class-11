# Chapter 11: Errors and Debugging: Identify the kind (30)

*Chapter 11 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.0.*

Each program says what it is meant to do. Is it a syntax error, a run-time error, a logical error, or no error? Where something is typed, it is given.

**Q1.** Meant to: print a notice. *(E · 11.2)*

```python
print("Sale ends today)
```

**Answer.** A syntax error, at line 1: `SyntaxError: unterminated string literal (detected at line 1)`. The string is never closed.


**Q2.** Meant to: print the remainder of 15 divided by a number. *(E · 11.3)*

```python
print(15 % 0)
```

**Answer.** A run-time error, at line 1: `ZeroDivisionError: integer modulo by zero`. `%` also divides, and 0 cannot be a divisor.


**Q3.** Meant to: print the marks with a label. *(E · 11.3)*

```python
print("Marks: " + 95)
```

**Answer.** A run-time error, at line 1: `TypeError: can only concatenate str (not "int") to str`. A string cannot be joined to a number.


**Q4.** Meant to: print 95.5 as a whole number. *(E · 11.3)*

```python
print(int("95.5"))
```

**Answer.** A run-time error, at line 1: `ValueError: invalid literal for int() with base 10: '95.5'`. Text with a decimal point is not whole-number text (`int(95.5)`, without quotes, would give 95).


**Q5.** Meant to: print 0 to 4. *(E · 11.2)*

```python
for i in range(5)
    print(i)
```

**Answer.** A syntax error, at line 1: `SyntaxError: expected ':'`. The `for` header has no colon.


**Q6.** Meant to: print the total. *(E · 11.3)*

```python
total = 100
print(Total)
```

**Answer.** A run-time error, at line 2: `NameError: name 'Total' is not defined. Did you mean: 'total'?`. `Total` and `total` are different names.


**Q7.** Meant to: print (5 + 3) × 2. *(E · 11.2)*

```python
print((5 + 3) * 2
```

**Answer.** A syntax error, at line 1: `SyntaxError: '(' was never closed`. One bracket is never closed.


**Q8.** Meant to: print the second size. *(E · 11.3)*

```python
sizes = ["S", "M"]
print(sizes[2])
```

**Answer.** A run-time error, at line 2: `IndexError: list index out of range`. Two items have the positions 0 and 1 only; the second is `sizes[1]`.


**Q9.** Meant to: keep 5 in a name. *(E · 11.2)*

```python
else = 5
```

**Answer.** A syntax error, at line 1: `SyntaxError: invalid syntax`. `else` is a keyword and cannot be a name.


**Q10.** Meant to: print the area of a square of side 5. *(M · 11.4)*

```python
side = 5
print("Area:", side * 2)
```

**Answer.** A logical error: no message, but a wrong answer. The area is side × side; `side * 2` is twice the side. It prints:

```text
Area: 10
```

**Q11.** Meant to: keep two numbers. *(E · 11.2)*

```python
x = 10
  y = 20
```

**Answer.** A syntax error, at line 2: `IndentationError: unexpected indent`. Line 2 is indented with no block above it.


**Q12.** Meant to: print how many digits 2024 has. *(E · 11.3)*

```python
print(len(2024))
```

**Answer.** A run-time error, at line 1: `TypeError: object of type 'int' has no len()`. A number has no length; `len(str(2024))` counts the characters of its text.


**Q13.** Meant to: print 1 to 5. *(M · 11.4)*

```python
for i in range(1, 5):
    print(i)
```

**Answer.** A logical error: no message, but a wrong answer. The stop of `range()` is left out, so 5 is missing. It prints:

```text
1
2
3
4
```

**Q14.** Meant to: print "Yes" because 7 is more than 5. *(E · 11.5)*

```python
if 7 > 5:
    print("Yes")
else:
    print("No")
```

**Answer.** No error. The test is true, so the `if` branch runs. It prints:

```text
Yes
```

**Q15.** Meant to: print the square of the number typed. Typed: seven. *(E · 11.3)*

```python
n = int(input("n: "))
print(n * n)
```

**Answer.** A run-time error, at line 1: `ValueError: invalid literal for int() with base 10: 'seven'`. The program is right; the word "seven" is not digits, so `int()` cannot convert it.


**Q16.** Meant to: print the square of the number typed. Typed: -7. *(E · 11.5)*

```python
n = int(input("n: "))
print(n * n)
```

**Answer.** No error. A negative whole number is fine for `int()`, and (−7)² = 49. It prints:

```text
n: -7
49
```

**Q17.** Meant to: print the price of one shirt when 4 cost ₹2000 together. *(M · 11.4)*

```python
total = 2000
shirts = 4
print("One shirt:", shirts / total)
```

**Answer.** A logical error: no message, but a wrong answer. The division is the wrong way round: 4 / 2000 is 0.002, but one shirt costs 2000 / 4 = 500.0. It prints:

```text
One shirt: 0.002
```

**Q18.** Meant to: print the size of -5. *(E · 11.3)*

```python
print(abs("-5"))
```

**Answer.** A run-time error, at line 1: `TypeError: bad operand type for abs(): 'str'`. `abs()` needs a number; `"-5"` is a string.


**Q19.** Meant to: count three iterations. *(E · 11.5)*

```python
count = 0
for i in range(3):
    count = count + 1
print(count)
```

**Answer.** No error. The counter starts at 0 and goes up once in each of the three iterations. It prints:

```text
3
```

**Q20.** Meant to: print 12 plus 1 (12 typed with spaces round it). *(E · 11.5)*

```python
print(int("  12  ") + 1)
```

**Answer.** No error. `int()` ignores spaces at the start and end of the text. It prints:

```text
13
```

**Q21.** Meant to: print the stock of size S. *(E · 11.3)*

```python
stock = {"S": 3}
print(stock["s"])
```

**Answer.** A run-time error, at line 2: `KeyError: 's'`. Keys tell capitals from small letters: `"s"` is not `"S"`.


**Q22.** Meant to: print the two words "Hi" and "there", with a space. *(M · 11.4)*

```python
print("Hi" "there")
```

**Answer.** A logical error: no message, but a wrong answer. Two strings side by side, with no comma, are joined into one with no space. It prints:

```text
Hithere
```

**Q23.** Meant to: print "x" for ever. *(E · 11.2)*

```python
while True
    print("x")
```

**Answer.** A syntax error, at line 1: `SyntaxError: expected ':'`. No colon after `while True`.


**Q24.** Meant to: add 1 to x. *(E · 11.3)*

```python
x = 5
x = x + "1"
```

**Answer.** A run-time error, at line 2: `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. A number and a string cannot be added: `"1"` is a string.


**Q25.** Meant to: take 3 from 10 until it is no longer above 0, then print it. *(E · 11.5)*

```python
n = 10
while n > 0:
    n = n - 3
print(n)
```

**Answer.** No error. 10, 7, 4, 1, then -2, which ends the loop. It prints:

```text
-2
```

**Q26.** Meant to: print (2³)², that is 64. *(M · 11.4)*

```python
print(2 ** 3 ** 2)
```

**Answer.** A logical error: no message, but a wrong answer. `**` works from the right, so this is 2 ** 9 = 512. It prints:

```text
512
```

**Q27.** Meant to: print 10 divided by 4. *(E · 11.5)*

```python
print(10 / 4)
```

**Answer.** No error. `/` gives a float: 2.5. It prints:

```text
2.5
```

**Q28.** Meant to: print Pass for 33 or more. *(E · 11.2)*

```python
marks = 45
if marks => 33:
    print("Pass")
```

**Answer.** A syntax error, at line 2: `SyntaxError: invalid syntax`. The operator is `>=`, not `=>`.


**Q29.** Meant to: print twice the price typed. Typed: 300. *(E · 11.5)*

```python
price = int(input("Price: "))
print(price * 2)
```

**Answer.** No error. The price is converted with `int()` before it is doubled. It prints:

```text
Price: 300
600
```

**Q30.** Meant to: share ₹1200 equally among 3 items. *(M · 11.4)*

```python
items = 3
print("Each:", items / 1200)
```

**Answer.** A logical error: no message, but a wrong answer. The division is the wrong way round. It prints:

```text
Each: 0.0025
```

