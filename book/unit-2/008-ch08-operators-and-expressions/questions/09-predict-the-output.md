# Chapter 8: Operators and Expressions: Predict the output (40)

*Chapter 8 · Questions (online). One or two marks each. Write the output before you look. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Predict the output. *(M · 8.2)*

```python
a = 17
b = 5
print(a // b, a % b, a / b)
```

**Answer.**

```text
3 2 3.4
```

**Q2.** Predict the output. *(E · 8.5)*

```python
x = 10
x -= 3
x *= 2
print(x)
```

**Answer.**

```text
14
```

**Q3.** Predict the output. *(E · 8.2)*

```python
a = 5
b = 2
print(a ** b, b ** a)
```

**Answer.**

```text
25 32
```

**Q4.** Predict the output. *(H · 8.2)*

```python
print(-15 // 4, -15 % 4)
```

**Answer.**

```text
-4 1
```

**Q5.** Predict the output. *(M · 8.2)*

```python
n = 4567
print(n % 10, n // 10 % 10, n // 1000)
```

**Answer.**

```text
7 6 4
```

**Q6.** Predict the output. *(E · 8.4)*

```python
x = 7
print(x > 5 and x < 10, x > 5 or x > 100)
```

**Answer.**

```text
True True
```

**Q7.** Predict the output. *(M · 8.4)*

```python
a = 0
b = 5
print(a and b, a or b, not a)
```

**Answer.**

```text
0 5 True
```

**Q8.** Predict the output. *(E · 8.6)*

```python
s = "Riya"
print("R" in s, "r" in s, "iy" in s)
```

**Answer.**

```text
True False True
```

**Q9.** Predict the output. *(M · 8.5)*

```python
x = 5
x += x * 2
print(x)
```

**Answer.**

```text
15
```

**Q10.** Predict the output. *(M · 8.6)*

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)
```

**Answer.**

```text
True False True
```

**Q11.** Predict the output. *(E · 8.2)*

```python
print(10 / 4, 10 // 4, 10 % 4)
```

**Answer.**

```text
2.5 2 2
```

**Q12.** Predict the output. *(M · 8.7)*

```python
print(2 + 3 * 4 ** 2)
```

**Answer.**

```text
50
```

**Q13.** Predict the output. *(M · 8.7)*

```python
print((2 + 3) * 4 ** 2)
```

**Answer.**

```text
80
```

**Q14.** Predict the output. *(E · 8.3)*

```python
price = 250
qty = 3
print(price * qty > 700, price * qty)
```

**Answer.**

```text
True 750
```

**Q15.** Predict the output. *(M · 8.3)*

```python
x = 15
print(10 < x <= 15, x != 15)
```

**Answer.**

```text
True False
```

**Q16.** Predict the output. *(E · 8.5)*

```python
t = 0
t += 499
t += 350
t -= 100
print(t)
```

**Answer.**

```text
749
```

**Q17.** Predict the output. *(E · 8.2)*

```python
print("Hi" * 3, "-" * 5)
```

**Answer.**

```text
HiHiHi -----
```

**Q18.** Predict the output. *(M · 8.7)*

```python
print(3 + 4.0, 3 * 2, True + 4)
```

**Answer.**

```text
7.0 6 5
```

**Q19.** Predict the output. *(M · 8.2)*

```python
print(type(7 / 7), type(7 // 7))
```

**Answer.**

```text
<class 'float'> <class 'int'>
```

**Q20.** Predict the output. *(H · 8.5)*

```python
a = 9
b = 4
a, b = a // b, a % b
print(a, b)
```

**Answer.**

```text
2 1
```

**Q21.** Predict the output. *(M · 8.4)*

```python
x = 3
print(not x == 3, not (x == 3))
```

**Answer.**

```text
False False
```

**Q22.** Predict the output. *(M · 8.3)*

```python
print(5 > 3 > 1, 5 > 3 < 1)
```

**Answer.**

```text
True False
```

**Q23.** Predict the output. *(E · 8.4)*

```python
n = 20
print(n % 2 == 0 and n % 5 == 0)
```

**Answer.**

```text
True
```

**Q24.** Predict the output. *(M · 8.3)*

```python
print(1 + 2 == 3, 0.1 + 0.2 == 0.3)
```

**Answer.**

```text
True False
```

**Q25.** Predict the output. *(M · 8.5)*

```python
x = 2
x **= 3
x //= 3
print(x)
```

**Answer.**

```text
2
```

**Q26.** Predict the output. *(M · 8.3)*

```python
print("abc" < "abd", "B" > "a")
```

**Answer.**

```text
True False
```

**Q27.** Predict the output. *(M · 8.4)*

```python
name = ""
print(name or "Guest")
```

**Answer.**

```text
Guest
```

**Q28.** Predict the output. *(M · 8.2)*

```python
print(7 // 2 * 2 + 7 % 2)
```

**Answer.**

```text
7
```

**Q29.** Predict the output. *(M · 8.2)*

```python
print(abs(-7) // 2, -7 // 2)
```

**Answer.**

```text
3 -4
```

**Q30.** Predict the output. *(E · 8.8)*

```python
m = 135
print(m // 60, "h", m % 60, "min")
```

**Answer.**

```text
2 h 15 min
```

**Q31.** Predict the output. *(E · 8.6)*

```python
x = None
print(x is None, x == 0)
```

**Answer.**

```text
True False
```

**Q32.** Predict the output. *(M · 8.7)*

```python
print(10 - 2 - 3, 2 ** 2 ** 2)
```

**Answer.**

```text
5 16
```

**Q33.** Predict the output. *(M · 8.2)*

```python
print(round(10 / 3, 2), 10 // 3)
```

**Answer.**

```text
3.33 3
```

**Q34.** Predict the output. *(H · 8.4)*

```python
a = 6
b = 4
print(a > b and a - b, a < b and a - b)
```

**Answer.**

```text
2 False
```

**Q35.** Predict the output. *(E · 8.6)*

```python
s = "store"
print("t" in s and "x" not in s)
```

**Answer.**

```text
True
```

**Q36.** Predict the output. *(M · 8.7)*

```python
print(3 * "ab" + "c", "a" + "b" * 2)
```

**Answer.**

```text
abababc abb
```

**Q37.** Predict the output. *(E · 8.4)*

```python
total = 1200
member = False
print(total > 999 or member, total > 999 and member)
```

**Answer.**

```text
True False
```

**Q38.** Predict the output. *(M · 8.5)*

```python
x = 8
x %= 3
x += 10
print(x)
```

**Answer.**

```text
12
```

**Q39.** Predict the output. *(H · 8.7)*

```python
print(-2 ** 2, (-2) ** 2)
```

**Answer.**

```text
-4 4
```

**Q40.** Predict the output. *(H · 8.2)*

```python
print(9 ** 0.5, 27 ** (1 / 3))
```

**Answer.**

```text
3.0 3.0
```

