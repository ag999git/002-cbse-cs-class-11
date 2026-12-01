# Chapter 8: Operators and Expressions: Write the program (20)

*Chapter 8 · Questions (online). Two or three marks each. Write it first, then compare. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Read the price of an item and the GST rate (%); print the GST amount and the total. *(2–3 marks · 8.8)*

**Answer.**

```python
price = float(input("Price: "))
rate = float(input("GST %: "))
gst = price * rate / 100
print("GST:", round(gst, 2))
print("Total:", round(price + gst, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Price: 999
GST %: 18
GST: 179.82
Total: 1178.82
```

**Q2.** Read a number of days; print it as weeks and days. *(2–3 marks · 8.8)*

**Answer.**

```python
d = int(input("Days: "))
print(d // 7, "weeks", d % 7, "days")
```

*A run (the typed values are shown after the prompts):*

```text
Days: 45
6 weeks 3 days
```

**Q3.** Read a whole number; print True if it is even. *(2–3 marks · 8.8)*

**Answer.**

```python
n = int(input("Number: "))
print(n % 2 == 0)
```

*A run (the typed values are shown after the prompts):*

```text
Number: 14
True
```

**Q4.** Read the length of a side; print the area and perimeter of the square. *(2–3 marks · 8.8)*

**Answer.**

```python
s = float(input("Side: "))
print("Area:", s ** 2)
print("Perimeter:", 4 * s)
```

*A run (the typed values are shown after the prompts):*

```text
Side: 2.5
Area: 6.25
Perimeter: 10.0
```

**Q5.** Read marks out of 80; print the percentage, rounded to 1 place. *(2–3 marks · 8.8)*

**Answer.**

```python
m = float(input("Marks: "))
print(round(m / 80 * 100, 1))
```

*A run (the typed values are shown after the prompts):*

```text
Marks: 67
83.8
```

**Q6.** Read a temperature in °F; print it in °C. *(2–3 marks · 8.8)*

**Answer.**

```python
f = float(input("°F: "))
c = (f - 32) * 5 / 9
print(round(c, 1))
```

*A run (the typed values are shown after the prompts):*

```text
°F: 98.6
37.0
```

**Q7.** Read two numbers; print their sum, difference, product and both kinds of quotient. *(2–3 marks · 8.8)*

**Answer.**

```python
a = int(input("a: "))
b = int(input("b: "))
print(a + b, a - b, a * b, a / b, a // b)
```

*A run (the typed values are shown after the prompts):*

```text
a: 17
b: 5
22 12 85 3.4 3
```

**Q8.** Read a two-digit number; print the sum of its digits. *(2–3 marks · 8.8)*

**Answer.**

```python
n = int(input("Number: "))
print(n // 10 + n % 10)
```

*A run (the typed values are shown after the prompts):*

```text
Number: 58
13
```

**Q9.** Read a principal, rate and years; print the simple interest. *(2–3 marks · 8.8)*

**Answer.**

```python
p = float(input("P: "))
r = float(input("R: "))
t = float(input("T: "))
print(p * r * t / 100)
```

*A run (the typed values are shown after the prompts):*

```text
P: 5000
R: 6
T: 2
600.0
```

**Q10.** Read a total and print whether delivery is free (above 999) or the customer is a member (True/False typed as 1/0). *(2–3 marks · 8.8)*

**Answer.**

```python
t = float(input("Total: "))
m = int(input("Member (1/0): "))
print(t > 999 or m == 1)
```

*A run (the typed values are shown after the prompts):*

```text
Total: 850
Member (1/0): 1
True
```

**Q11.** Read a number of seconds; print minutes and seconds. *(2–3 marks · 8.8)*

**Answer.**

```python
s = int(input("Seconds: "))
print(s // 60, "min", s % 60, "s")
```

*A run (the typed values are shown after the prompts):*

```text
Seconds: 200
3 min 20 s
```

**Q12.** Read a number of rupees; print the number of ₹500 notes and the rest. *(2–3 marks · 8.8)*

**Answer.**

```python
r = int(input("Rupees: "))
print(r // 500, "notes of 500, rest", r % 500)
```

*A run (the typed values are shown after the prompts):*

```text
Rupees: 2730
5 notes of 500, rest 230
```

**Q13.** Read the radius of a circle; print its area (π as 3.14), rounded to 2 places. *(2–3 marks · 8.8)*

**Answer.**

```python
r = float(input("Radius: "))
print(round(3.14 * r ** 2, 2))
```

*A run (the typed values are shown after the prompts):*

```text
Radius: 7
153.86
```

**Q14.** Read a year; print True if it is divisible by 4. *(2–3 marks · 8.8)*

**Answer.**

```python
y = int(input("Year: "))
print(y % 4 == 0)
```

*A run (the typed values are shown after the prompts):*

```text
Year: 2028
True
```

**Q15.** Read three marks; print their average and whether it is at least 33. *(2–3 marks · 8.8)*

**Answer.**

```python
a = float(input("1: "))
b = float(input("2: "))
c = float(input("3: "))
avg = (a + b + c) / 3
print(round(avg, 2), avg >= 33)
```

*A run (the typed values are shown after the prompts):*

```text
1: 30
2: 35
3: 40
35.0 True
```

**Q16.** Read a number; print its square and cube. *(2–3 marks · 8.8)*

**Answer.**

```python
n = int(input("n: "))
print(n ** 2, n ** 3)
```

*A run (the typed values are shown after the prompts):*

```text
n: 7
49 343
```

**Q17.** Read a distance in metres; print it in km and metres. *(2–3 marks · 8.8)*

**Answer.**

```python
m = int(input("Metres: "))
print(m // 1000, "km", m % 1000, "m")
```

*A run (the typed values are shown after the prompts):*

```text
Metres: 4250
4 km 250 m
```

**Q18.** Read a price and a discount %; print the price after the discount. *(2–3 marks · 8.8)*

**Answer.**

```python
p = float(input("Price: "))
d = float(input("Discount %: "))
print(round(p * (1 - d / 100), 2))
```

*A run (the typed values are shown after the prompts):*

```text
Price: 1499
Discount %: 15
1274.15
```

**Q19.** Read a number; print True if it is between 1 and 100 (both included). *(2–3 marks · 8.8)*

**Answer.**

```python
n = int(input("n: "))
print(1 <= n <= 100)
```

*A run (the typed values are shown after the prompts):*

```text
n: 100
True
```

**Q20.** Read the number of students and the seats in a bus; print the buses needed. *(2–3 marks · 8.8)*

**Answer.**

```python
s = int(input("Students: "))
b = int(input("Seats: "))
print(-(-s // b))
```

*A run (the typed values are shown after the prompts):*

```text
Students: 95
Seats: 40
3
```

`-(-s // b)` rounds **up**: −95 // 40 is −3 (down), and −(−3) is 3. A neat trick with floor division.

