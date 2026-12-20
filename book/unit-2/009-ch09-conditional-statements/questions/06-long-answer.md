# Chapter 9: Conditional Statements: Long-answer questions (8)

*Chapter 9 · Questions (online). Three to five marks each. Every program was run on the inputs shown. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.0.*

**Q1.** Explain the three forms of the `if` statement with the syntax and an example of each. [5] *(E · 9.3–9.5)*

**Answer.**

```python
n = -4
if n < 0:
    n = -n
print(n)
if n % 2 == 0:
    print("even")
else:
    print("odd")
if n > 10:
    print("large")
elif n > 0:
    print("small")
else:
    print("zero")
```

*Output:* `4` / `even` / `small`.

**`if`** runs a block only when its condition is true (lines 2–3: −4 becomes 4). **`if`–`else`** runs exactly one of two blocks (lines 5–8). **`if`–`elif`–`else`** asks the conditions from the top and runs the block of the first true one (lines 9–14); `else` catches the rest.

**Q2.** A shop gives a discount of 15% on a bill of ₹10000 or more, 10% on ₹5000 or more, 5% on ₹2000 or more, and none below. Write a program that reads the bill and prints the discount and the amount to pay. [4] *(M · 9.5)*

**Answer.**

```python
bill = float(input("Bill: "))
if bill >= 10000:
    rate = 15
elif bill >= 5000:
    rate = 10
elif bill >= 2000:
    rate = 5
else:
    rate = 0
discount = bill * rate / 100
print("Discount:", discount)
print("To pay:", bill - discount)
```

*Runs:* 12500 → `Discount: 1875.0` / `To pay: 10625.0`; 7000 → `Discount: 700.0` / `To pay: 6300.0`; 1500 → `Discount: 0.0` / `To pay: 1500.0`.

A chain from the highest slab down; it decides only `rate`, and the formula is written once after it (habit 4).

**Q3.** A weather app shows a word for the temperature in °C: below 0 "Freezing", below 16 "Cold", up to 30 "Pleasant", and above 30 "Hot". Write a program that reads the temperature and prints the word. [4] *(M · 9.5)*

**Answer.**

```python
t = float(input("Temperature: "))
if t < 0:
    print("Freezing")
elif t < 16:
    print("Cold")
elif t <= 30:
    print("Pleasant")
else:
    print("Hot")
```

*Runs:* -3 → `Freezing`; 10 → `Cold`; 30 → `Pleasant`; 30.5 → `Hot`.

A chain from the lowest range up; each `elif` is asked only when the lines above said No, so it needs no lower limit. "Up to 30" includes 30, so the test is `<=`.

**Q4.** Write a program that reads a year and a month number (1–12) and prints the number of days in that month. [5] *(H · 9.5, 9.6)*

**Answer.**

```python
y = int(input("Year: "))
m = int(input("Month (1-12): "))
if m == 2:
    if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
        print(29)
    else:
        print(28)
elif m == 4 or m == 6 or m == 9 or m == 11:
    print(30)
elif 1 <= m <= 12:
    print(31)
else:
    print("Not a month")
```

*Runs:* 2024, 2 → `29`; 1900, 2 → `28`; 2026, 4 → `30`; 2026, 13 → `Not a month`.

February needs the leap-year test, nested inside its branch; the 30-day months are listed with `or`; every other month from 1 to 12 has 31 days, and the `else` catches 0, 13 and so on.

**Q5.** Write a program that reads a number and prints whether it is a positive even number, a positive odd number, zero, or negative. Use a nested `if`, then write it again without nesting. [5] *(M · 9.6)*

**Answer.**

```python
n = int(input("n: "))
if n > 0:
    if n % 2 == 0:
        print("positive even")
    else:
        print("positive odd")
elif n == 0:
    print("zero")
else:
    print("negative")
```

*Runs:* 8 → `positive even`; 7 → `positive odd`; 0 → `zero`; -3 → `negative`.

Without nesting: `if n > 0 and n % 2 == 0:` positive even; `elif n > 0:` positive odd; `elif n == 0:` zero; `else:` negative. Both give the same output for every number.

**Q6.** A cinema charges ₹100 for children below 12, ₹250 for adults, and ₹150 for people of 60 or more; on Tuesdays every ticket is ₹50 less. Write a program that reads the age and the day and prints the price. [4] *(M · 9.5)*

**Answer.**

```python
age = int(input("Age: "))
day = input("Day: ")
if age < 12:
    price = 100
elif age >= 60:
    price = 150
else:
    price = 250
if day == "Tuesday":
    price = price - 50
print("Price:", price)
```

*Runs:* 10, Monday → `Price: 100`; 30, Tuesday → `Price: 200`; 65, Friday → `Price: 150`.

Two separate decisions on purpose: the age chain sets the price, then a second, independent `if` lowers it on Tuesdays.

**Q7.** Explain with an example why the order of conditions matters in an `if`–`elif` chain, and how to choose the right order. [3] *(M · 9.5)*

**Answer.**

```python
m = 95
if m >= 40:
    print("Pass")
elif m >= 90:
    print("Distinction")
```

*Output:* `Pass`.

This prints Pass for 95: `m >= 40` is true first, so the distinction line can never run. When one range lies inside another, test the narrower (higher) one first: `if m >= 90:` then `elif m >= 40:`.

**Q8.** Write a program that reads a character and prints whether it is a vowel, a consonant, or not a letter (small and capital letters). [4] *(M · 9.7)*

**Answer.**

```python
ch = input("Character: ")
if ch in "aeiouAEIOU":
    print("Vowel")
elif "a" <= ch <= "z" or "A" <= ch <= "Z":
    print("Consonant")
else:
    print("Not a letter")
```

*Runs:* e → `Vowel`; K → `Consonant`; 7 → `Not a letter`.

The vowels are tested first with `in` (section 8.6); every other letter is a consonant. (This program expects one character: `in` would also accept "ae".)

