# Chapter 7: Data Types, Input and Output: Predict the output (40)

*Chapter 7 · Questions (online). One or two marks each. Write the output before you look. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** Predict the output. *(M · 7.1–7.9)*

```python
a = "7"
b = 7
print(a * 2, b * 2)
```

**Answer.**

```text
77 14
```

*Why:* a string times 2 is repeated; a number is multiplied.

**Q2.** Predict the output. *(M · 7.1–7.9)*

```python
x = 10
y = 4
print(x / y, type(x / y))
```

**Answer.**

```text
2.5 <class 'float'>
```

*Why:* / always gives a float.

**Q3.** Predict the output. *(M · 7.1–7.9)*

```python
print(int(8.75), round(8.75), round(8.75, 1))
```

**Answer.**

```text
8 9 8.8
```

*Why:* int() cuts off; round() rounds (8.75 is stored exactly, so 8.8).

**Q4.** Predict the output. *(M · 7.1–7.9)*

```python
print(bool(""), bool(" "), bool("0"))
```

**Answer.**

```text
False True True
```

*Why:* only the empty string is False.

**Q5.** Predict the output. *(M · 7.1–7.9)*

```python
print(type(None), None)
```

**Answer.**

```text
<class 'NoneType'> None
```

*Why:* NoneType; print shows None.

**Q6.** Predict the output. *(M · 7.1–7.9)*

```python
marks = [72, 85, 90]
marks[1] = 88
print(marks, len(marks))
```

**Answer.**

```text
[72, 88, 90] 3
```

*Why:* one item replaced in place.

**Q7.** Predict the output. *(M · 7.1–7.9)*

```python
t = ("Delhi", 110001)
print(t[0], type(t[1]))
```

**Answer.**

```text
Delhi <class 'int'>
```

*Why:* a tuple is read with square brackets.

**Q8.** Predict the output. *(M · 7.1–7.9)*

```python
d = {"bat": 1500, "ball": 350}
print(d["ball"] * 2)
```

**Answer.**

```text
700
```

*Why:* the key leads to 350.

**Q9.** Predict the output. *(M · 7.1–7.9)*

```python
s = "Python"
print(s[0], s[5], len(s))
```

**Answer.**

```text
P n 6
```

*Why:* positions 0 to 5.

**Q10.** Predict the output. *(M · 7.1–7.9)*

```python
z = 2 + 3j
print(z * 2, z + 1)
```

**Answer.**

```text
(4+6j) (3+3j)
```

*Why:* both parts are doubled; 1 is added to the real part.

**Q11.** Predict the output. The user types 21. *(M · 7.1–7.9)*

```python
n = input("n: ")
print(n + n)
```

**Answer.**

```text
n: 21
2121
```

*Why:* input() gives the string "21": + joins.

**Q12.** Predict the output. The user types 21. *(M · 7.1–7.9)*

```python
n = int(input("n: "))
print(n + n)
```

**Answer.**

```text
n: 21
42
```

*Why:* int() converts first: 21 + 21.

**Q13.** Predict the output. The user types 9.9. *(M · 7.1–7.9)*

```python
a = float(input("a: "))
print(a, int(a))
```

**Answer.**

```text
a: 9.9
9.9 9
```

*Why:* float keeps 9.9; int() cuts off.

**Q14.** Predict the output. The user types 3.14. *(M · 7.1–7.9)*

```python
x = input("x: ")
print(type(x), len(x))
```

**Answer.**

```text
x: 3.14
<class 'str'> 4
```

*Why:* four characters, one string.

**Q15.** Predict the output. *(M · 7.1–7.9)*

```python
p = 5
q = p
p = p + 1
print(p, q)
```

**Answer.**

```text
6 5
```

*Why:* p moves to a new int; q stays on 5.

**Q16.** Predict the output. *(M · 7.1–7.9)*

```python
L = [1, 2]
M = L
M[0] = 9
print(L)
```

**Answer.**

```text
[9, 2]
```

*Why:* one list with two names.

**Q17.** Predict the output. *(M · 7.1–7.9)*

```python
print(1e3, 2.5e-2)
```

**Answer.**

```text
1000.0 0.025
```

*Why:* e-notation gives floats.

**Q18.** Predict the output. *(M · 7.1–7.9)*

```python
print(round(0.1 + 0.7, 1), 0.1 + 0.7)
```

**Answer.**

```text
0.8 0.7999999999999999
```

*Why:* 0.1 + 0.7 is stored a tiny bit below 0.8.

**Q19.** Predict the output. *(M · 7.1–7.9)*

```python
print(int("0012") + 1)
```

**Answer.**

```text
13
```

*Why:* leading zeros are allowed in int() of a string.

**Q20.** Predict the output. *(M · 7.1–7.9)*

```python
print(str(5) + str(5.0))
```

**Answer.**

```text
55.0
```

*Why:* two strings joined.

**Q21.** Predict the output. *(M · 7.1–7.9)*

```python
print(abs(-3) + abs(3.0))
```

**Answer.**

```text
6.0
```

*Why:* an int plus a float gives a float.

**Q22.** Predict the output. *(M · 7.1–7.9)*

```python
print(True + 5, False * 10)
```

**Answer.**

```text
6 0
```

*Why:* True is 1, False is 0.

**Q23.** Predict the output. *(M · 7.1–7.9)*

```python
x = None
print(x == 0, x is None)
```

**Answer.**

```text
False True
```

*Why:* None is not 0 (`is` is taught in Chapter 8).

**Q24.** Predict the output. *(M · 7.1–7.9)*

```python
print(type(5 // 2), type(5 / 2))
```

**Answer.**

```text
<class 'int'> <class 'float'>
```

*Why:* // keeps an int (Chapter 8); / gives a float.

**Q25.** Predict the output. *(M · 7.1–7.9)*

```python
print(len([1, "two", 3.0, None]))
```

**Answer.**

```text
4
```

*Why:* four items of different types.

**Q26.** Predict the output. *(M · 7.1–7.9)*

```python
print(float(int(7.8)))
```

**Answer.**

```text
7.0
```

*Why:* from the inside out: 7, then 7.0.

**Q27.** Predict the output. *(M · 7.1–7.9)*

```python
print(int(float("7.8")))
```

**Answer.**

```text
7
```

*Why:* from the inside out: 7.8, then 7.

**Q28.** Predict the output. *(M · 7.1–7.9)*

```python
print(complex(2), complex(2, -1))
```

**Answer.**

```text
(2+0j) (2-1j)
```

*Why:* complex() with one and two arguments.

**Q29.** Predict the output. *(M · 7.1–7.9)*

```python
r = 3.5 + 2j
print(r.real, r.imag)
```

**Answer.**

```text
3.5 2.0
```

*Why:* both parts are floats.

**Q30.** Predict the output. *(M · 7.1–7.9)*

```python
print("Rs", 499, "x", 2, "=", 499 * 2)
```

**Answer.**

```text
Rs 499 x 2 = 998
```

*Why:* print() puts a space between values.

**Q31.** Predict the output. *(M · 7.1–7.9)*

```python
print("Rs" + str(499 * 2))
```

**Answer.**

```text
Rs998
```

*Why:* + joins with no space.

**Q32.** Predict the output. *(M · 7.1–7.9)*

```python
a, b = 3, 4
a, b = b, a
print(a, b)
```

**Answer.**

```text
4 3
```

*Why:* the right side is worked out first.

**Q33.** Predict the output. The user types Meera. *(M · 7.1–7.9)*

```python
name = input("Name: ")
print("Hello", name)
```

**Answer.**

```text
Name: Meera
Hello Meera
```

*Why:* the typed text is shown after the prompt.

**Q34.** Predict the output. The user types 4, then 2.5. *(M · 7.1–7.9)*

```python
x = int(input("x: "))
y = float(input("y: "))
print(x + y)
```

**Answer.**

```text
x: 4
y: 2.5
6.5
```

*Why:* an int plus a float.

**Q35.** Predict the output. *(M · 7.1–7.9)*

```python
print(2 ** 10, 2.0 ** 10)
```

**Answer.**

```text
1024 1024.0
```

*Why:* the same value, two types.

**Q36.** Predict the output. *(M · 7.1–7.9)*

```python
print(bool(0j), bool(0.0001))
```

**Answer.**

```text
False True
```

*Why:* zero is False, any other number True.

**Q37.** Predict the output. *(M · 7.1–7.9)*

```python
print(round(-2.5), round(-3.5))
```

**Answer.**

```text
-2 -4
```

*Why:* exact halves to the even neighbour.

**Q38.** Predict the output. *(M · 7.1–7.9)*

```python
print({"a": 1, "a": 5})
```

**Answer.**

```text
{'a': 5}
```

*Why:* a key written twice keeps its last value.

**Q39.** Predict the output. *(M · 7.1–7.9)*

```python
print((1, 2) + (3,))
```

**Answer.**

```text
(1, 2, 3)
```

*Why:* two tuples joined (Chapter 14).

**Q40.** Predict the output. *(M · 7.1–7.9)*

```python
print([0] * 3)
```

**Answer.**

```text
[0, 0, 0]
```

*Why:* a list repeated.

