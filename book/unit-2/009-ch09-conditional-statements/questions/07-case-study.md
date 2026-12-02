# Chapter 9: Conditional Statements: Case studies (6)

*Chapter 9 · Questions (online). Four to five marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

**Case 1.** **The parking app.** A mall's parking app charges ₹30 for the first 2 hours, then ₹20 for each further hour, with a cap of ₹150 for the day. (a) Write the program for whole hours. (b) What does it charge for 1, 5 and 12 hours? (c) Which condition must come first if parking is free for 15 minutes or less (0 hours)? *(M · 9.5)*

**Answer.**

```python
hours = int(input("Hours: "))
if hours == 0:
    fee = 0
elif hours <= 2:
    fee = 30
else:
    fee = 30 + (hours - 2) * 20
if fee > 150:
    fee = 150
print("Fee:", fee)
```

*Runs:* 1 → `Fee: 30`; 5 → `Fee: 90`; 12 → `Fee: 150`; 0 → `Fee: 0`.

(b) as run above. (c) `hours == 0` first: it is also `<= 2`, so it would be hidden below that line. The cap is a separate `if` after the chain.

**Case 2.** **The exam result.** A student passes if every one of three marks is 33 or more; with a pass, the division is first for an average of 60 or more, second for 45 or more, third otherwise. Write the program and run it for 70, 65, 80 and for 70, 30, 90. *(M · 9.6)*

**Answer.**

```python
a = int(input("Mark 1: "))
b = int(input("Mark 2: "))
c = int(input("Mark 3: "))
if a >= 33 and b >= 33 and c >= 33:
    avg = (a + b + c) / 3
    if avg >= 60:
        print("Pass, first division")
    elif avg >= 45:
        print("Pass, second division")
    else:
        print("Pass, third division")
else:
    print("Fail")
```

*Runs:* 70, 65, 80 → `Pass, first division`; 70, 30, 90 → `Fail`; 50, 45, 40 → `Pass, second division`.

The division is asked only for a pass: a nested chain inside the `if` block. The average 71.67 of the first student is first division.

**Case 3.** **The smart thermostat.** A thermostat reads the room temperature: below 18 it turns the heater on, above 26 the cooler on, otherwise both off. (a) Write it. (b) A developer wrote two `if`s, `if t < 18:` heater, `if t > 26:` cooler, with no `else`. What goes wrong? *(E · 9.5)*

**Answer.**

```python
t = float(input("Temperature: "))
if t < 18:
    print("Heater on")
elif t > 26:
    print("Cooler on")
else:
    print("Both off")
```

*Runs:* 15 → `Heater on`; 30 → `Cooler on`; 22 → `Both off`.

(b) Nothing is printed between 18 and 26: no branch says "both off". Two `if`s here can never both run, but the missing `else` loses the third case.

**Case 4.** **The online order.** An app ships free when the order is ₹499 or more, or when the customer is a member; otherwise shipping is ₹40. (a) Write the condition. (b) Fill the table for (member, order): (True, 200), (False, 600), (False, 300). *(E · 9.4)*

**Answer.**

```python
member = False
order = 300
if member or order >= 499:
    ship = 0
else:
    ship = 40
print("Shipping:", ship)
```
(b) True, 200 → 0 (member); False, 600 → 0 (large order); False, 300 → 40. `or` needs only one true side.

**Case 5.** **The ticket booth.** A water park lets in children under 12 only with an adult. Write a program that reads the age and whether an adult is present (y/n), and prints "Allowed" or "Not allowed". *(E · 9.6)*

**Answer.**

```python
age = int(input("Age: "))
adult = input("Adult with you? (y/n): ")
if age >= 12 or adult == "y":
    print("Allowed")
else:
    print("Not allowed")
```

*Runs:* 10, n → `Not allowed`; 10, y → `Allowed`; 15, n → `Allowed`.

The rule "under 12 only with an adult" turns round into "allowed when 12 or older, or with an adult".

**Case 6.** **The password check.** A form accepts a password only if it is at least 8 characters long and is not the same as the user name. Write the check with `len()` (section 7.8) and print a different message for each problem. *(M · 9.5)*

**Answer.**

```python
user = input("User name: ")
pwd = input("Password: ")
if len(pwd) < 8:
    print("Too short")
elif pwd == user:
    print("Must differ from the user name")
else:
    print("Accepted")
```

*Runs:* alice, abc → `Too short`; alicesmith, alicesmith → `Must differ from the user name`; alice, sunflower9 → `Accepted`.

One problem is reported at a time, the first that is found; the `else` is the only way to "Accepted".

