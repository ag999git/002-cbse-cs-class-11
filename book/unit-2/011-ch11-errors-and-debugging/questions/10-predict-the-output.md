# Chapter 11: Errors and Debugging: Predict the output or the error (30)

*Chapter 11 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.0.*

Write exactly what the screen shows. If the program stops with an error, write the lines printed before it and the last line of the message. Where something is typed, it is given.

**Q1.** *(M · 11.3)*

```python
print("A")
print(45 / 0)
print("B")
```

**Answer.**

```text
A
ZeroDivisionError: division by zero
```

*Why:* Line 1 runs; line 2 stops the program, so B is never printed.

**Q2.** *(M · 11.2)*

```python
print("A")
print("B"
print("C")
```

**Answer.**

```text
SyntaxError: '(' was never closed
```

*Why:* A syntax error: nothing is printed, not even A.

**Q3.** *(E · 11.5)*

```python
x = "4"
print(x * 3)
```

**Answer.**

```text
444
```

*Why:* A string times 3 repeats it.

**Q4.** *(E · 11.5)*

```python
x = "4"
print(int(x) * 3)
```

**Answer.**

```text
12
```

*Why:* Converted first, then multiplied.

**Q5.** *(M · 11.3)*

```python
for d in [5, 1, 0, 2]:
    print(10 // d)
```

**Answer.**

```text
2
10
ZeroDivisionError: integer division or modulo by zero
```

*Why:* Two answers, then 10 // 0 stops the loop.

**Q6.** *(E · 11.5)*

```python
total = 0
for i in range(1, 4):
    total = total + i
    print(total)
```

**Answer.**

```text
1
3
6
```

*Why:* The print is inside the loop.

**Q7.** *(E · 11.5)* Typed: 4.

```python
n = int(input("n: "))
print(10 / n)
```

**Answer.**

```text
n: 4
2.5
```

*Why:* 10 / 4.

**Q8.** *(M · 11.3)* Typed: 4.0.

```python
n = int(input("n: "))
print(10 / n)
```

**Answer.**

```text
n: 4.0
ValueError: invalid literal for int() with base 10: '4.0'
```

*Why:* `int()` refuses "4.0".

**Q9.** *(E · 11.5)* Typed: 21.

```python
a = input("a: ")
print(a * 2)
```

**Answer.**

```text
a: 21
2121
```

*Why:* The string "21" is repeated.

**Q10.** *(E · 11.5)*

```python
print(int("0012"))
```

**Answer.**

```text
12
```

*Why:* Leading zeros are allowed in text given to `int()`.

**Q11.** *(E · 11.5)*

```python
print(float(".5"))
```

**Answer.**

```text
0.5
```

*Why:* A float may begin with a point.

**Q12.** *(E · 11.5)*

```python
print(int(7.9))
```

**Answer.**

```text
7
```

*Why:* `int()` of a float drops the fraction; no error.

**Q13.** *(M · 11.3)*

```python
print(int("7.9"))
```

**Answer.**

```text
ValueError: invalid literal for int() with base 10: '7.9'
```

*Why:* Text with a point is not whole-number text.

**Q14.** *(E · 11.5)*

```python
print(int(float("7.9")))
```

**Answer.**

```text
7
```

*Why:* First a float, then its whole part.

**Q15.** *(E · 11.5)*

```python
print("Total: " + str(450))
```

**Answer.**

```text
Total: 450
```

*Why:* `str()` makes the number a string, so `+` joins them.

**Q16.** *(E · 11.5)*

```python
print("Total:", 450)
```

**Answer.**

```text
Total: 450
```

*Why:* A comma: a space is put between the two values.

**Q17.** *(E · 11.5)*

```python
marks = [45, 38, 50]
print(marks[-1])
```

**Answer.**

```text
50
```

*Why:* Position -1 is the last item; no error.

**Q18.** *(M · 11.3)*

```python
marks = [45, 38, 50]
print(marks[-4])
```

**Answer.**

```text
IndexError: list index out of range
```

*Why:* Three items have the positions -1 to -3 only.

**Q19.** *(E · 11.5)*

```python
x = 5
if x > 3:
    print("big")
else:
    prnt("small")
```

**Answer.**

```text
big
```

*Why:* The `else` branch never runs, so `prnt` is never checked.

**Q20.** *(M · 11.3)*

```python
x = 1
if x > 3:
    print("big")
else:
    prnt("small")
```

**Answer.**

```text
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

*Why:* Now the `else` branch runs.

**Q21.** *(E · 11.5)*

```python
print(7 // 2, 7 % 2)
```

**Answer.**

```text
3 1
```

*Why:* Whole part and remainder.

**Q22.** *(E · 11.5)*

```python
print(-7 // 2)
```

**Answer.**

```text
-4
```

*Why:* `//` rounds down, towards minus infinity.

**Q23.** *(E · 11.5)*

```python
print(0.1 + 0.2)
```

**Answer.**

```text
0.30000000000000004
```

*Why:* Floats are not stored exactly; no error, but not 0.3 either.

**Q24.** *(E · 11.5)*

```python
print(2 ** 0.5 ** 2)
```

**Answer.**

```text
1.189207115002721
```

*Why:* `**` works from the right: 2 ** 0.25.

**Q25.** *(E · 11.5)*

```python
print(True + True)
```

**Answer.**

```text
2
```

*Why:* `True` counts as 1 in arithmetic.

**Q26.** *(E · 11.5)*

```python
print("5" + "5")
```

**Answer.**

```text
55
```

*Why:* Two strings joined.

**Q27.** *(M · 11.3)*

```python
print(5 + "5")
```

**Answer.**

```text
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

*Why:* A number and a string cannot be added.

**Q28.** *(E · 11.5)*

```python
print(len("") == 0)
```

**Answer.**

```text
True
```

*Why:* The empty string has 0 characters.

**Q29.** *(E · 11.5)*

```python
n = 3
while n > 0:
    print(n)
    n = n - 2
```

**Answer.**

```text
3
1
```

*Why:* 3, then 1, then n is -1 and the loop ends.

**Q30.** *(E · 11.5)*

```python
print(10 / 2 * 5)
```

**Answer.**

```text
25.0
```

*Why:* `/` and `*` from left to right: 5.0 × 5.

