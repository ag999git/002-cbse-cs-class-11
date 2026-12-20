# Online for 9.8: more programs

*Chapter 9 · section 9.8. Five more programs with their flowcharts, and the quadratic with complex roots (beyond the syllabus).*

Each program is stated in full, then its flowchart (the path of one input in orange) and the program with its output. All of them can be run box by box in [Which branch runs?](see-it-which-branch-runs.md) under "More programs". For "what kind of character is it?" see Q11 on the [flowcharts of the programs](practice-flowcharts-of-the-programs.md#q11) page.

## Program: A calculator with an operator symbol

*Problem:* Read two numbers and an operator symbol (`+`, `-`, `*` or `/`), and print the result. Refuse division by 0 and any other symbol. (Compare Q12 of the book, where the user types a number from a menu, and division has a nested `if`: here one flat chain does it, with `and` in line 10.)

![A calculator with an operator symbol.](../../assets/images/ch09/c09-web-m-opcalc-path.png){ width="420" }

*A calculator with an operator symbol. The orange path is the input 12, /, 0; boxes are numbered as in the book.*

```python
a = float(input("a: "))
op = input("Operator (+ - * /): ")
b = float(input("b: "))
if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/" and b != 0:
    print(a / b)
elif op == "/":
    print("Cannot divide by 0")
else:
    print("Unknown operator")
```

*Output (typed: 12, /, 0):*

```text
a: 12
Operator (+ - * /): /
b: 0
Cannot divide by 0
```

*Other inputs:* 12, +, 5 → `17.0`; 12, *, 5 → `60.0`; 12, /, 5 → `2.4`; 12, %, 5 → `Unknown operator`.

## Program: A triangle from three angles

*Problem:* Read three angles in degrees (whole numbers). They make a triangle only if every angle is above 0 and they add up to 180. If so, say whether the triangle is right-angled (one angle is 90), obtuse-angled (one is above 90) or acute-angled (all below 90).

![A triangle from three angles.](../../assets/images/ch09/c09-web-m-angles-path.png){ width="420" }

*A triangle from three angles. The orange path is the input 30, 60, 90; boxes are numbered as in the book.*

```python
a = int(input("Angle 1: "))
b = int(input("Angle 2: "))
c = int(input("Angle 3: "))
if a <= 0 or b <= 0 or c <= 0 or a + b + c != 180:
    print("Not a triangle")
elif a == 90 or b == 90 or c == 90:
    print("Right-angled")
elif a > 90 or b > 90 or c > 90:
    print("Obtuse-angled")
else:
    print("Acute-angled")
```

*Output (typed: 30, 60, 90):*

```text
Angle 1: 30
Angle 2: 60
Angle 3: 90
Right-angled
```

*Other inputs:* 60, 60, 60 → `Acute-angled`; 100, 50, 30 → `Obtuse-angled`; 90, 90, 0 → `Not a triangle`; 50, 50, 50 → `Not a triangle`.

## Program: BMI slabs

*Problem:* Read a weight in kilograms and a height in metres, work out the body mass index (BMI = weight ÷ height²) and print the category: below 18.5 underweight, below 25 normal, below 30 overweight, otherwise obese.

![BMI slabs.](../../assets/images/ch09/c09-web-m-bmi-path.png){ width="420" }

*BMI slabs. The orange path is the input 60, 1.7; boxes are numbered as in the book.*

```python
weight = float(input("Weight in kg: "))
height = float(input("Height in m: "))
bmi = weight / (height * height)
if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")
```

*Output (typed: 60, 1.7):*

```text
Weight in kg: 60
Height in m: 1.7
Normal
```

*Other inputs:* 45, 1.7 → `Underweight`; 80, 1.7 → `Overweight`; 95, 1.7 → `Obese`.

For 60 kg and 1.7 m: 60 ÷ (1.7 × 1.7) is about 20.76, below 25: Normal.

## Program: An electricity bill in slabs

*Problem:* Read the units used. The first 100 units cost ₹5 each, the next 100 ₹7 each, and every unit above 200 ₹10. Print the bill.

![An electricity bill in slabs.](../../assets/images/ch09/c09-web-m-electric-path.png){ width="420" }

*An electricity bill in slabs. The orange path is the input 250; boxes are numbered as in the book.*

```python
units = int(input("Units used: "))
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 500 + (units - 100) * 7
else:
    bill = 1200 + (units - 200) * 10
print("Bill:", bill)
```

*Output (typed: 250):*

```text
Units used: 250
Bill: 1700
```

*Other inputs:* 80 → `Bill: 400`; 100 → `Bill: 500`; 150 → `Bill: 850`; 200 → `Bill: 1200`.

*Working for 250:* 100 × 5 = 500, 100 × 7 = 700, 50 × 10 = 500: 1700. Lines 5 and 7 start from 500 and 1200, the cost of the slabs already full.

## Program: The sum of the numbers that are not repeated

*Problem:* Read three whole numbers and print the sum of those that appear only once (if all three are equal, the sum is 0).

![The sum of the numbers that are not repeated.](../../assets/images/ch09/c09-web-m-unique-path.png){ width="420" }

*The sum of the numbers that are not repeated. The orange path is the input 4, 7, 4; boxes are numbered as in the book.*

```python
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))
if a == b == c:
    total = 0
elif a == b:
    total = c
elif b == c:
    total = a
elif a == c:
    total = b
else:
    total = a + b + c
print("Sum of the numbers that are not repeated:", total)
```

*Output (typed: 4, 7, 4):*

```text
a: 4
b: 7
c: 4
Sum of the numbers that are not repeated: 7
```

*Other inputs:* 5, 5, 5 → `Sum of the numbers that are not repeated: 0`; 2, 2, 9 → `Sum of the numbers that are not repeated: 9`; 3, 8, 8 → `Sum of the numbers that are not repeated: 3`; 1, 2, 3 → `Sum of the numbers that are not repeated: 6`.

Line 4 must come first: with 5, 5, 5, `a == b` is also true, and line 6 would give 5. The order matters because the ranges overlap (section 9.5).

## Three of the book's programs in pictures

### A triangle from three sticks

*Problem (the book's triangle.py):* three sticks have lengths a, b and c. Can they make a triangle? Not if one stick is longer than the other two put together: their ends cannot meet. The program asks one question joined by `or`: `a > b + c or b > a + c or c > a + b`. If it is True the screen says "No triangle"; otherwise "Triangle".

![Sticks of 4, 5 and 6 meet in a triangle; sticks of 1, 1 and 12 cannot meet: a gap of 10 is left](../../assets/images/ch09/c09-col-sticks.png){ width="720" }

*Drawn to scale. For 4, 5, 6 all three parts are False: Triangle. For 1, 1, 12 the third part, 12 > 1 + 1, is True, and one True part is enough for `or`: No triangle.*

### Leap year

*Problem (the book's leap.py):* a year is a leap year, with a 29 February, when it is divisible by 4, except a century year (divisible by 100), which must also be divisible by 400. The program asks `y % 400 == 0` first, then `y % 100 == 0`, then `y % 4 == 0`, and stops at the first True one.

![February of 1900, 2000, 2024 and 2026 drawn as calendars, with the questions the program asks for each year](../../assets/images/ch09/c09-col-leap.png){ width="720" }

*2000 and 2024 have a 29 February; 1900 and 2026 do not. For 2000 one question decides; for 1900 two; for 2024 and 2026 three (and for 2026 the `else`).*

### The roots of a quadratic equation

*Problem (the book's quadratic.py):* read a, b and c of ax² + bx + c = 0 and print its roots. The discriminant d = b² − 4ac decides: two different roots if d > 0, two equal roots if d = 0, no real roots if d < 0 (and "Not a quadratic" if a is 0). The roots are the values of x where the curve y = ax² + bx + c meets the x-axis, so the three branches are three pictures.

![Three parabolas: one crosses the x-axis at 1 and 2, one touches it at -1, one never meets it](../../assets/images/ch09/c09-col-parabolas.png){ width="720" }

*The inputs 1, −3, 2 (d = 1), 1, 2, 1 (d = 0) and 1, 1, 1 (d = −3), with what quadratic.py prints for each.*

## Beyond: The quadratic with complex roots

The book's quadratic.py prints "No real roots" when `d` is negative. Mathematics (Class XI, complex numbers) says there are two roots then too, of the form p ± qi. Python's `complex` type (section 7.3) can print them: Python writes the imaginary unit as `j`, as engineers do. The square root of a negative `d` is the imaginary number √(−d) times j.

![The quadratic with complex roots: flowchart](../../assets/images/ch09/c09-ast-complexroots-path.png){ width="420" }

*The quadratic with complex roots. The orange path is the input 1, 2, 5; the boxes are numbered in the order of the program.*

```python
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
d = b * b - 4 * a * c
if a == 0:
    print("Not a quadratic")
elif d >= 0:
    r = d ** 0.5
    print("Real roots:", (-b + r) / (2 * a), (-b - r) / (2 * a))
else:
    r = complex(0, (-d) ** 0.5)
    print("Complex roots:", (-b + r) / (2 * a), (-b - r) / (2 * a))
```

*Output (typed: 1, 2, 5):*

```text
a: 1
b: 2
c: 5
Complex roots: (-1+2j) (-1-2j)
```

*Other inputs:* 1, -3, 2 → `Real roots: 2.0 1.0`; 1, 0, 4 → `Complex roots: 2j (-0-2j)`.

For x² + 2x + 5: d = 4 − 20 = −16, √16 = 4, so the roots are (−2 ± 4j) ÷ 2, that is −1 + 2j and −1 − 2j. Line 11 builds the imaginary part with `complex(0, …)`, so the program never asks Python for the square root of a negative number.

---

*Every output on this page was made by running Python 3.12.0.*
