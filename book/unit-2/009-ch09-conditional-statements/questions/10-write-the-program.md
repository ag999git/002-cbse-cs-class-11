# Chapter 9: Conditional Statements: Write the program (20)

*Chapter 9 · Questions (online). Two to four marks each. Each answer was run on the inputs shown. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

**Q1.** Read a number and print "Positive" if it is above 0. *(E · 9.3)*

**Answer.**

```python
n = float(input("n: "))
if n > 0:
    print("Positive")
```

*Runs:* 5 → `Positive`; -2 → .

**Q2.** Read the price and the quantity; print the total, with a ₹50 handling charge only if the total is below ₹500. *(E · 9.3)*

**Answer.**

```python
price = float(input("Price: "))
qty = int(input("Quantity: "))
total = price * qty
if total < 500:
    total = total + 50
print("Total:", total)
```

*Runs:* 120, 3 → `Total: 410.0`; 200, 3 → `Total: 600.0`.

**Q3.** Read two numbers and print the smaller one. *(E · 9.4)*

**Answer.**

```python
a = float(input("a: "))
b = float(input("b: "))
if a < b:
    print("Smaller:", a)
else:
    print("Smaller:", b)
```

*Runs:* 4, 9 → `Smaller: 4.0`; 9, 4 → `Smaller: 4.0`.

**Q4.** Read a whole number and print whether it is a multiple of 5. *(E · 9.4)*

**Answer.**

```python
n = int(input("n: "))
if n % 5 == 0:
    print(n, "is a multiple of 5")
else:
    print(n, "is not a multiple of 5")
```

*Runs:* 35 → `35 is a multiple of 5`; 36 → `36 is not a multiple of 5`.

**Q5.** Read a whole number and print whether its last digit is 7. *(E · 9.4)*

**Answer.**

```python
n = int(input("n: "))
if n % 10 == 7:
    print("Ends in 7")
else:
    print("Does not end in 7")
```

*Runs:* 157 → `Ends in 7`; 170 → `Does not end in 7`.

**Q6.** Read a temperature in °C and print "Freezing" (below 0), "Cold" (below 15), "Pleasant" (below 30) or "Hot". *(E · 9.5)*

**Answer.**

```python
t = float(input("Temperature: "))
if t < 0:
    print("Freezing")
elif t < 15:
    print("Cold")
elif t < 30:
    print("Pleasant")
else:
    print("Hot")
```

*Runs:* -2 → `Freezing`; 10 → `Cold`; 25 → `Pleasant`; 38 → `Hot`.

**Q7.** Read the marks (out of 100) and print the grade: A1 for 91 and above, A2 for 81–90, B1 for 71–80, B2 for 61–70, C for 33–60, and E below 33. *(M · 9.5)*

**Answer.**

```python
m = int(input("Marks: "))
if m >= 91:
    print("A1")
elif m >= 81:
    print("A2")
elif m >= 71:
    print("B1")
elif m >= 61:
    print("B2")
elif m >= 33:
    print("C")
else:
    print("E")
```

*Runs:* 95 → `A1`; 81 → `A2`; 70 → `B2`; 33 → `C`; 32 → `E`.

**Q8.** Read a day number (1–7) and print the day of the week (1 is Monday); print "Invalid" for any other number. *(E · 9.5)*

**Answer.**

```python
d = int(input("Day number: "))
if d == 1:
    print("Monday")
elif d == 2:
    print("Tuesday")
elif d == 3:
    print("Wednesday")
elif d == 4:
    print("Thursday")
elif d == 5:
    print("Friday")
elif d == 6:
    print("Saturday")
elif d == 7:
    print("Sunday")
else:
    print("Invalid")
```

*Runs:* 3 → `Wednesday`; 7 → `Sunday`; 9 → `Invalid`.

**Q9.** Read three numbers and print the smallest. *(M · 9.8)*

**Answer.**

```python
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
small = a
if b < small:
    small = b
if c < small:
    small = c
print("Smallest:", small)
```

*Runs:* 4, -2, 9 → `Smallest: -2.0`; 5, 5, 6 → `Smallest: 5.0`.

**Q10.** Read three numbers and print the middle one (the one neither largest nor smallest). *(H · 9.8)*

**Answer.**

```python
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
if a <= b <= c or c <= b <= a:
    print("Middle:", b)
elif b <= a <= c or c <= a <= b:
    print("Middle:", a)
else:
    print("Middle:", c)
```

*Runs:* 9, 4, 7 → `Middle: 7.0`; 1, 2, 3 → `Middle: 2.0`; 5, 9, 1 → `Middle: 5.0`.

**Q11.** Read a year and print whether it is a leap year, using one condition. *(M · 9.8)*

**Answer.**

```python
y = int(input("Year: "))
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")
```

*Runs:* 2024 → `Leap year`; 2100 → `Not a leap year`; 2000 → `Leap year`.

**Q12.** Read a whole number and print whether it is divisible by 3, by 7, by both or by neither. *(M · 9.5)*

**Answer.**

```python
n = int(input("n: "))
if n % 3 == 0 and n % 7 == 0:
    print("Both")
elif n % 3 == 0:
    print("By 3")
elif n % 7 == 0:
    print("By 7")
else:
    print("Neither")
```

*Runs:* 21 → `Both`; 9 → `By 3`; 14 → `By 7`; 10 → `Neither`.

**Q13.** Read the coordinates x and y of a point and print its quadrant (I to IV), or "On an axis". *(M · 9.5)*

**Answer.**

```python
x = float(input("x: "))
y = float(input("y: "))
if x == 0 or y == 0:
    print("On an axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")
```

*Runs:* 3, 4 → `Quadrant I`; -3, 4 → `Quadrant II`; -3, -4 → `Quadrant III`; 3, -4 → `Quadrant IV`; 0, 5 → `On an axis`.

**Q14.** Read a salary; tax is 0 up to ₹3 lakh, 5% of the part above ₹3 lakh up to ₹7 lakh, and ₹20000 plus 10% of the part above ₹7 lakh. Print the tax. *(M · 9.5)*

**Answer.**

```python
s = float(input("Salary: "))
if s <= 300000:
    tax = 0
elif s <= 700000:
    tax = (s - 300000) * 5 / 100
else:
    tax = 20000 + (s - 700000) * 10 / 100
print("Tax:", tax)
```

*Runs:* 250000 → `Tax: 0`; 500000 → `Tax: 10000.0`; 900000 → `Tax: 40000.0`.

**Q15.** Read the amount spent at a store and whether the customer has a coupon (y/n). A customer with a coupon gets ₹100 off a bill of ₹1000 or more; print the amount to pay. *(E · 9.3)*

**Answer.**

```python
amount = float(input("Amount: "))
coupon = input("Coupon? (y/n): ")
if coupon == "y" and amount >= 1000:
    amount = amount - 100
print("Pay:", amount)
```

*Runs:* 1500, y → `Pay: 1400.0`; 1500, n → `Pay: 1500.0`; 800, y → `Pay: 800.0`.

**Q16.** Read a character and print "Digit" if it is a digit, otherwise "Not a digit". *(E · 9.7)*

**Answer.**

```python
ch = input("Character: ")
if "0" <= ch <= "9":
    print("Digit")
else:
    print("Not a digit")
```

*Runs:* 7 → `Digit`; x → `Not a digit`.

**Q17.** Read the number of units of mobile data used (in GB) and print the plan to recommend: up to 1.5 "Basic", up to 3 "Regular", above 3 "Unlimited". *(E · 9.5)*

**Answer.**

```python
gb = float(input("GB per day: "))
if gb <= 1.5:
    print("Basic")
elif gb <= 3:
    print("Regular")
else:
    print("Unlimited")
```

*Runs:* 1 → `Basic`; 2.5 → `Regular`; 4 → `Unlimited`.

**Q18.** Read a number and print its absolute value without using `abs()`, using `if`–`else`. *(E · 9.4)*

**Answer.**

```python
n = float(input("n: "))
if n < 0:
    print(-n)
else:
    print(n)
```

*Runs:* -6.5 → `6.5`; 3 → `3.0`.

**Q19.** Read the lengths of the sides of a rectangle and print "Square" if they are equal, else "Rectangle", and the area in either case. *(E · 9.4)*

**Answer.**

```python
l = float(input("Length: "))
b = float(input("Breadth: "))
if l == b:
    print("Square")
else:
    print("Rectangle")
print("Area:", l * b)
```

*Runs:* 4, 4 → `Square` / `Area: 16.0`; 4, 6 → `Rectangle` / `Area: 24.0`.

**Q20.** Read a person's age and print the ticket type for a metro: under 5 "Free", under 18 "Student", 60 and over "Senior", else "Regular". *(E · 9.5)*

**Answer.**

```python
age = int(input("Age: "))
if age < 5:
    print("Free")
elif age < 18:
    print("Student")
elif age >= 60:
    print("Senior")
else:
    print("Regular")
```

*Runs:* 3 → `Free`; 12 → `Student`; 70 → `Senior`; 30 → `Regular`.

