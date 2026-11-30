# Answer key: homework sheets of Chapter 7

*Every output and error message below was made by running Python.*

## Sheet A

1. `type()`.
2. A string (`str`), whatever the user types.
3. A type whose objects can be changed in place, keeping their identity: `list`, `dict`.
4. A type whose objects cannot be changed in place; a "change" makes a new object: `int`, `str`, `tuple` (also `float`, `bool`).
5. `0` is a real value, the number zero (`int`); `None` means that no value exists (type `NoneType`).
6. A conversion asked for by the programmer with a function such as `int()`: `int("16")` gives 16. It is also called type casting.
7. A conversion Python makes by itself, also called coercion: in `3 + 2.5`, 3 becomes 3.0.
8. `str`, `list` and `tuple`.
9. It links each key to one value; a value is reached by its key, not by a position.
10. Its return value. `print("Hi")` shows Hi and returns `None`.

## Sheet B

**B1.**

```text
555
```

**B2.**

```text
7 8
```

**B3.**

```text
<class 'float'>
```

**B4.**

```text
False True False
```

**B5.**

```text
{'a': 2}
```

**B6.**

```text
A e
```

**B7.**

```text
[85, 95, 78]
```

**B8.**

```text
Age: 16
TypeError: can only concatenate str (not "int") to str
```

B8: `input()` returned the string "16", and `+` cannot join a string and a number. The right form: `age = int(input("Age: "))`.

## Sheet C: model programs, each run with the input shown

**C1.** Read the length and breadth of a room in metres (they may have a point) and print its area.

```python
length = float(input("Length (m): "))
breadth = float(input("Breadth (m): "))
print("Area:", length * breadth, "square metres")
```

Input typed: 4.5, 3. The screen shows:

```text
Length (m): 4.5
Breadth (m): 3
Area: 13.5 square metres
```

**C2.** Read a temperature in °F and print it in °C, rounded to one place. (C = (F − 32) × 5 ÷ 9)

```python
f = float(input("Temperature in F: "))
c = (f - 32) * 5 / 9
print("In C:", round(c, 1))
```

Input typed: 98.6. The screen shows:

```text
Temperature in F: 98.6
In C: 37.0
```

**C3.** Read a name and an age; print the name and the age the person will be next year.

```python
name = input("Name: ")
age = int(input("Age: "))
print(name, "will be", age + 1, "next year")
```

Input typed: Riya, 16. The screen shows:

```text
Name: Riya
Age: 16
Riya will be 17 next year
```

**C4.** Read the price of a phone and a discount in per cent; print the price after the discount, to the paisa.

```python
price = float(input("Price (Rs): "))
disc = float(input("Discount (%): "))
print("Pay Rs", round(price * (1 - disc / 100), 2))
```

Input typed: 15999, 12.5. The screen shows:

```text
Price (Rs): 15999
Discount (%): 12.5
Pay Rs 13999.12
```

**C5.** Read a number of minutes; print it as hours and minutes.

```python
m = int(input("Minutes: "))
print(m // 60, "hours and", m % 60, "minutes")
```

Input typed: 135. The screen shows:

```text
Minutes: 135
2 hours and 15 minutes
```

