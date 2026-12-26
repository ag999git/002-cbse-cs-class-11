# Model paper 1: answers and marking points

*The paper is Appendix C of the book. Every output, error message and possible output here was made by running Python 3.12; every program was run on the test inputs given with it.*

The marks in brackets show how an examiner usually divides a question's marks. Any correct program gets full marks, even if it differs from the one here.

## Section A

### Question 1

State True or False: `2nd_size` is a valid identifier in Python.

**Answer.** **False.** An identifier may contain letters, digits and the underscore, but it cannot **begin with a digit**; `size_2` would be valid. *(1 mark for False.)*

### Question 2

Ira runs `qty = input("Quantity: ")` and types 3. What is the type of `qty`?

(a) `int`   (b) `float`   (c) `str`   (d) `bool`

**Answer.** **(c) `str`.** `input()` always gives back what was typed as a **string**, here `'3'`; `int(input(...))` would make it a number.

### Question 3

What does `print("dark BLUE jeans".title())` show?

(a) `Dark Blue Jeans`   (b) `Dark blue jeans`   (c) `DARK BLUE JEANS`   (d) `dark Blue Jeans`

**Answer.** **(a) `Dark Blue Jeans`.** `title()` makes the first letter of every word capital and **every other letter small**, so `BLUE` becomes `Blue`.

### Question 4

What is the output of `print(17 % 5, 17 // 5, 2 ** 3)`?

(a) `2 3 8`   (b) `3 2 8`   (c) `2 3.4 6`   (d) `3.4 2 8`

**Answer.** **(a) `2 3 8`.** `17 % 5` is the remainder 2, `17 // 5` the whole quotient 3, and `2 ** 3` is 2 × 2 × 2 = 8.

### Question 5

After `import math`, what does `print(math.floor(-4.2) + math.ceil(2.1))` show?

(a) `-1`   (b) `-2`   (c) `-3`   (d) `0`

**Answer.** **(b) `-2`.** `floor()` goes down to the next whole number, so `floor(-4.2)` is **−5** (not −4); `ceil(2.1)` goes up to 3; −5 + 3 = −2.

### Question 6

`sizes = ["S", "M", "L", "M"]`. Which statement removes the first `"M"` by its value?

(a) `sizes.pop("M")`   (b) `sizes.remove("M")`   (c) `del sizes["M"]`   (d) `sizes.clear("M")`

**Answer.** **(b) `sizes.remove("M")`.** `remove()` takes a **value** and removes its first copy: `sizes` becomes `['S', 'L', 'M']`. `pop()` and `del` take a **position** (`pop("M")` and `del sizes["M"]` give a `TypeError`), and `clear()` takes nothing and empties the list.

### Question 7

`t = (4, 8, 15)`. What does `print(t[1:] * 2)` show?

(a) `(16, 30)`   (b) `(8, 15, 8, 15)`   (c) `(8, 8, 15, 15)`   (d) Error

**Answer.** **(b) `(8, 15, 8, 15)`.** `t[1:]` is `(8, 15)`; `*` on a tuple **repeats** it, it does not multiply the items.

### Question 8

A phone's specification sheet lists 8 GB RAM and 128 GB storage. Which of them is volatile memory?

(a) The 128 GB storage   (b) The 8 GB RAM   (c) Both of them   (d) Neither of them

**Answer.** **(b) The 8 GB RAM.** RAM is **volatile**: it holds the apps and data in use only while it has power. The 128 GB storage is secondary memory (flash), which keeps photos and apps when the phone is off.

### Question 9

Which translator translates the whole program before any of it runs, and lists all the errors it finds together?

(a) Interpreter   (b) Compiler   (c) Assembler   (d) Device driver

**Answer.** **(b) Compiler.** A compiler translates the **whole program first** and lists every error at the end; an interpreter translates and runs **one statement at a time** and stops at the first error.

### Question 10

The ASCII code of `A` is 65. What is the ASCII code of `E`?

(a) 68   (b) 69   (c) 70   (d) 101

**Answer.** **(b) 69.** The capital letters have codes in order: A 65, B 66, C 67, D 68, **E 69**. (101 is the code of small `e`.)

### Question 11

Which of these adds to your **active** digital footprint?

(a) A website records your IP address  
(b) You post a review of a jacket you bought  
(c) A shopping app stores cookies on your phone  
(d) An app records your location in the background

**Answer.** **(b).** An active footprint is the data you share **on purpose**: the review. The other three are collected **without your doing anything**: they make the passive footprint.

### Question 12

Which statement describes open-source software?

(a) Its source code is available, and may be changed and shared  
(b) It is free to use, but its source code is kept secret  
(c) It can be used only after buying a licence  
(d) It can be used only for a trial period

**Answer.** **(a).** Open-source software makes its **source code** available, and its licence lets anyone study, change and share it. (b) is freeware, (c) proprietary software, (d) a trial version.

### Question 13

Since Kavya installed a free wallpaper app, her phone shows advertisements all the time, even on the home screen. Which malware is the likely cause?

(a) Adware   (b) Ransomware   (c) Worm   (d) Virus

**Answer.** **(a) Adware:** software that shows unwanted advertisements; it often comes in hidden inside a free app (the app was a trojan that brought it in).

### Question 14

Which error does `print(10 / (5 - 5))` give?

(a) `SyntaxError`   (b) `ZeroDivisionError`   (c) `NameError`   (d) `TypeError`

**Answer.** **(b) `ZeroDivisionError`**, a run-time error: the line is written correctly, but when it runs `5 - 5` is 0, and Python's message is `ZeroDivisionError: division by zero`.

### Question 15

What does this code show?

```python
stock = {"S": 4, "M": 6}
stock.update({"L": 2})
print(stock.pop("M"), len(stock))
```

(a) `6 2`   (b) `6 3`   (c) `M 2`   (d) Error

**Answer.** **(a) `6 2`.** `update()` adds `"L"`, so there are 3 keys; `pop("M")` gives back its **value** 6 and removes the key, leaving 2.

### Question 16

`x = 5`. What does `print(not x > 3 or x == 5)` show?

(a) `True`   (b) `False`   (c) `5`   (d) Error

**Answer.** **(a) `True`.** Comparisons first: `x > 3` is True and `x == 5` is True. Then `not`: `not True` is False. Last `or`: `False or True` is **True**.

### Question 17

What is the right way to get rid of an old mobile phone that cannot be repaired?

(a) Throw it in the household dustbin  
(b) Burn it to get the metals out  
(c) Give it to a registered e-waste collector or recycler  
(d) Bury it in the ground

**Answer.** **(c).** A **registered recycler** recovers the materials safely. Burning, burying or the dustbin let lead, mercury and other harmful substances into the air, soil and water.

### Question 18

How many times does the body of `for i in range(2, 15, 4):` run?

(a) 3   (b) 4   (c) 13   (d) 15

**Answer.** **(b) 4.** `range(2, 15, 4)` starts at 2 and goes up in steps of 4 while it stays **below** 15: 2, 6, 10, 14.

### Question 19

What is the output of this program?

```python
amount = 2500
if amount >= 3000:
    print("Free delivery")
elif amount >= 2000:
    print("Delivery Rs 40")
else:
    print("Delivery Rs 80")
```

(a) `Free delivery`   (b) `Delivery Rs 40`   (c) `Delivery Rs 80`   (d) `Delivery Rs 40` and `Delivery Rs 80`

**Answer.** **(b) `Delivery Rs 40`.** 2500 >= 3000 is False, so Python tries the `elif`: 2500 >= 2000 is True, it prints `Delivery Rs 40`, and the `else` is skipped (only one branch runs).

### Question 20

**Assertion (A):** `s = "shirt"` followed by `s[0] = "S"` gives an error.  
**Reason (R):** Strings in Python are immutable.

**Answer.** **(a).** Both are true, and R explains A: a string cannot be changed in place, so `s[0] = "S"` gives `TypeError: 'str' object does not support item assignment`. (A new string can be made: `s = "S" + s[1:]`.)

### Question 21

**Assertion (A):** `t = ()` makes an empty tuple.  
**Reason (R):** `tuple()`, called with nothing inside the brackets, also gives an empty tuple.

**Answer.** **(b).** Both are true: `()` is the empty tuple, and `tuple()` with nothing to convert also gives `()`. But R does not explain A: A is about the empty brackets, R about a function; each is true on its own.

## Section B

### Question 22

`L = [10, 20, 30, 40, 50, 60]`. Give the output of each, run one after the other:

(a) `print(L[4::-2])` *(1)*   (b) `L.insert(1, 15)` and then `print(L[:3])` *(1)* [2]

**Answer.** (a) **`[50, 30, 10]`**: start at position 4 (50) and step back by 2: 50, 30, 10. *(1)*

(b) **`[10, 15, 20]`**: `insert(1, 15)` puts 15 at position 1 and moves the others right; the first three items are then 10, 15, 20. *(1)*

### Question 23

A clothing store gives a 10% discount when a bill is more than Rs 1000. Write an algorithm and draw a flowchart that reads the price of an item and the quantity bought, and prints the amount to pay. [2]

**Answer.** **Algorithm.** 1 Start. 2 Input price, qty. 3 bill = price × qty. 4 If bill > 1000, then bill = bill − 10% of bill. 5 Print bill. 6 Stop. *(1 mark)*

![Flowchart: the bill with a discount](../assets/images/model-papers/mp1-q23-flowchart.png){ width="300" }

*(1 mark for the flowchart: the right symbols (oval, parallelogram, rectangle, diamond), the decision with Yes and No, arrows in order.)* Checked: price 500, qty 3 gives 1350.0; price 200, qty 4 gives 800.0; price 250, qty 4 gives 1000.0 (not more than 1000: no discount).

### Question 24

Evaluate as Python would, showing each step: `15 - 4 * 2 ** 2 // 3 + 7 % 4` [2]

**Answer.** Step by step (`**` first, then `*` and `//` from left to right, then `%`, then `-` and `+` from left to right): 2 ** 2 = 4 → 4 * 4 = 16 → 16 // 3 = 5 → 7 % 4 = 3 → 15 − 5 = 10 → 10 + 3 = **13**. *(½ mark for each correct pair of steps, 2 in all.)*

### Question 24, OR

What possible outputs are expected from this program? Also give the least and the greatest value `start` can take. [2]

```python
import random
picks = ["Red", "Blue", "Green", "Black"]
start = random.randint(1, 2)
for i in range(start, 4):
    print(picks[i], end="#")
```

(i) `Red#Blue#Green#`   (ii) `Blue#Green#Black#`   (iii) `Green#Black#`   (iv) `Blue#Green#`

**Answer.** **(ii) and (iii).** `randint(1, 2)` gives 1 or 2. With 1 the loop prints positions 1, 2, 3: `Blue#Green#Black#`; with 2 it prints positions 2, 3: `Green#Black#`. The loop always ends with position 3 (`Black`), and position 0 (`Red`) is never printed, so (i) and (iv) are not possible. `start`: least **1**, greatest **2**. *(1 mark for the outputs, ½ each for the two values.)* Checked by running the program 400 times.

### Question 25

(a) Convert (213)₁₀ to octal. *(1)*   (b) Convert (1011101011)₂ to hexadecimal. *(1)* [2]

**Answer.** (a) 213 ÷ 8 = 26 remainder **5**; 26 ÷ 8 = 3 remainder **2**; 3 ÷ 8 = 0 remainder **3**. Read the remainders from the last: **(325)₈**. Check: 3 × 64 + 2 × 8 + 5 = 213. *(1)*

(b) Group in fours from the right, adding 0s at the left: 0010 1110 1011 → 2, E (14), B (11): **(2EB)₁₆**. *(1)*

### Question 26

Give two differences between a patent and a trademark. [2]

**Answer.** | Basis of difference | Patent | Trademark |
|---|---|---|
| What it protects | A new invention: a new product or process | A brand's mark: a name, logo, symbol or slogan that tells its goods from others' |
| What it stops others doing | Making, using or selling the invention without permission | Using the same or a confusingly similar mark on their goods |
| How long | A fixed period; it cannot be renewed | As long as it is renewed |

*(1 mark for each of any two differences.)*

### Question 27

A phone app reads the battery level as a whole number from 0 to 100. It prints `Charge now` below 20, `Battery OK` from 20 to 80, and `Unplug the charger` above 80. Write the program. [2]

**Answer.** ```python
level = int(input("Battery (%): "))
if level < 20:
    print("Charge now")
elif level <= 80:
    print("Battery OK")
else:
    print("Unplug the charger")
```

*(½ for reading the level as an `int`, 1 for the two conditions with the right boundaries, ½ for the `else`.)* Checked: 15 → Charge now; 20 and 80 → Battery OK; 81 and 100 → Unplug the charger. With `elif`, the second test needs no `level >= 20`: it is reached only when `level < 20` was False.

### Question 27, OR

Write a program that reads a sentence, prints it with every space changed to an underscore `_`, and prints how many spaces were changed. Do not use `replace()`. [2]

**Answer.** ```python
s = input("Enter a sentence: ")
new = ""
count = 0
for ch in s:
    if ch == " ":
        new = new + "_"
        count = count + 1
    else:
        new = new + ch
print(new)
print("Spaces replaced:", count)
```

*(½ for the input, 1 for the loop that builds the new string, ½ for the count and the output.)* Checked: `Linen shirt size M` gives `Linen_shirt_size_M` and `Spaces replaced: 3`; `Jacket` gives `Jacket` and 0. (A string cannot be changed in place, so the program builds a new one.)

### Question 28

Someone guessed the password of Arjun's school email account, opened it and sent messages from it to his classmates. Name the cyber crime, and give one way Arjun could have prevented it. [2]

**Answer.** **Hacking**: getting into someone's account or computer **without permission**. *(1)* To prevent it: a long, strong password that is not easy to guess, used for no other account, and two-step verification (an OTP) turned on. *(1)*

### Question 28, OR

Meher gets an SMS: "Your parcel is held. Pay Rs 25 at this link to release it." The link opens a page that asks for her card number and OTP. Name the cyber crime, and say what she should do. [2]

**Answer.** **Phishing** (by SMS): a false message that pretends to come from a trusted company, to steal personal or bank details. *(1)* She should not open the link or give any detail; she can check the parcel on the courier's own app or site, and report the message at cybercrime.gov.in (or call 1930 if money is lost). *(1)*

## Section C

### Question 29

Write a program that uses nested loops to print this pattern: [3]

```output
1
1 2
1 2 3
1 2 3 4
```

**Answer.** ```python
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
```

*(1 for the outer loop of four rows, 1 for the inner loop that depends on `i`, ½ for `end=" "`, ½ for `print()` to end each row.)*

### Question 29, OR

Write a program that uses nested loops to print this pattern: [3]

```output
A
B B
C C C
D D D D
```

**Answer.** ```python
for i in range(4):
    for j in range(i + 1):
        print(chr(65 + i), end=" ")
    print()
```

`chr(65 + i)` is `A` when `i` is 0, `B` when `i` is 1, and so on. *(1 for the outer loop, 1 for the inner loop, 1 for printing the right letter with `end=" "` and ending each row.)*

### Question 30

Rahul's laptop files suddenly cannot be opened, and a message says they will be unlocked only if he pays money within two days.

(a) Which malware is this? *(1)*   (b) Give two ways to protect a computer from such attacks. *(2)* [3]

**Answer.** (a) **Ransomware**: malware that locks a computer or scrambles its files and demands money (a ransom) to unlock them. *(1)*

(b) Any two *(1 each)*: keep a **backup** of important files on another drive or in the cloud; keep the operating system and antivirus **up to date**; do not open attachments or links from unknown senders; download software only from official sites. (Paying does not guarantee the files come back.)

### Question 30, OR

A caller tells Sana he is from her bank and asks for the OTP she has just received "to stop a wrong payment". She tells him, and money is taken from her account.

(a) Name the cyber crime. *(1)*   (b) Give two things she should do now. *(2)* [3]

**Answer.** (a) **Phishing by a phone call** (also called vishing), leading to online **fraud**: the caller pretended to be the bank to get her OTP. *(1)*

(b) Any two *(1 each)*: call **1930** and her bank at once and ask the bank to block the card or account; report it at **cybercrime.gov.in**; change her banking password and PIN; never share an OTP with anyone (a bank never asks for it).

### Question 31

What is the output of this program? [3]

```python
code = "Shirt42Xl"
new = ""
for ch in code:
    if ch.isupper():
        new = new + ch.lower()
    elif ch.isdigit():
        new = new + "*"
    else:
        new = new + ch.upper()
print(new)
```

**Answer.** **`sHIRT**xL`**. Each character in turn: a capital letter becomes small (`S` → `s`, `X` → `x`), a digit becomes `*` (`4`, `2`), and every other character becomes capital (`h`, `i`, `r`, `t`, `l` → `HIRT`, `L`). *(3 marks for the whole output; 1 mark off for each wrong group.)*

### Question 31, OR

Rewrite this program with a `for` loop, so that it gives the same output, and give the output. [3]

```python
total = 0
n = 1
while n <= 9:
    total = total + n
    n = n + 2
print(total)
```

**Answer.** ```python
total = 0
for n in range(1, 10, 2):
    total = total + n
print(total)
```

Output: **25** (1 + 3 + 5 + 7 + 9). *(2 for the `for` loop with `range(1, 10, 2)`, 1 for the output.)*

## Section D

### Question 32

(i) What is the output of this loop? [1]

```python
for ch in "SUMMER":
    if ch == "M":
        continue
    print(ch, end="")
```

(ii) Write a program that reads a word and prints it with every repeated letter removed, keeping each letter only where it first comes. For example, `COTTON` gives `COTN`. [3]

**Answer.** (i) **`SUER`**. `continue` skips the rest of the body for that character only: both `M`s are not printed, and the loop goes on with the next character (`break` would have ended the loop at the first `M`, printing only `SU`). *(1)*

(ii) ```python  
w = input("Enter a word: ")  
new = ""  
for ch in w:  
    if ch not in new:  
        new = new + ch  
print(new)
```

Checked: `COTTON` gives `COTN`; `BALLOON` gives `BALON`. `ch not in new` asks whether the letter is already in the new string. *(½ input, 1 the loop, 1 the `not in` test and joining, ½ output.)*

### Question 32, OR

Rewrite this code after removing all the errors. Underline each correction. [4]

```python
marks = input("Marks: ")
if marks >= 33
    print("Pass")
else if marks < 33:
print("Fail")
```

**Answer.** ```python
marks = int(input("Marks: "))
if marks >= 33:
    print("Pass")
elif marks < 33:
    print("Fail")
```

The four corrections *(1 each)*: `int(...)` round `input()` (a string cannot be compared with 33: `TypeError`); the colon after `if marks >= 33`; `elif` for `else if`; the indent before the second `print`. (`else:` in place of `elif marks < 33:` is also correct.) Checked: 40 → Pass, 20 → Fail.

### Question 33

(a) Write a program that reads the prices of n items into a list, raises every price below 500 by 10% in the same list, and prints the list. [2]

(b) Write a program that reads a whole number and prints how many of its digits are even (for 40962: 4). [2]

**Answer.** (a) ```python  
n = int(input("How many items? "))  
prices = []  
for i in range(n):  
    prices.append(float(input("Price: ")))  
for i in range(len(prices)):  
    if prices[i] < 500:  
        prices[i] = prices[i] + prices[i] * 10 / 100  
print(prices)
```

Checked: 450, 1200, 300 gives `[495.0, 1200.0, 330.0]`. A list is mutable, so `prices[i] = …` changes the item in place; the loop goes over the **positions** (`range(len(prices))`), because a loop over the items (`for x in prices`) would only change the name `x`. *(½ input into a list, 1 the loop with the change in place, ½ output.)*

(b) ```python
n = int(input("Enter a number: "))
count = 0
while n > 0:
    if (n % 10) % 2 == 0:
        count = count + 1
    n = n // 10
print("Even digits:", count)
```

Checked: 40962 gives 4 (4, 0, 6, 2; 0 is even); 1357 gives 0. *(½ input, 1 the loop with `% 10` and `// 10`, ½ the even test and output.)*

### Question 34

Write a program that reads the marks of six students into a tuple `T` and then: (i) shows the highest and the lowest marks; (ii) shows the mean; (iii) reads a mark and shows how many times it comes in `T`; (iv) makes a new tuple with 5 grace marks added to each mark, and shows it. [4]

**Answer.** ```python
T = ()
for i in range(6):
    T = T + (int(input("Marks: ")),)
print("Highest:", max(T), "Lowest:", min(T))
print("Mean:", sum(T) / len(T))
m = int(input("Marks to count: "))
print(m, "comes", T.count(m), "times")
G = ()
for x in T:
    G = G + (x + 5,)
print("With grace marks:", G)
```

Checked with 62, 45, 78, 45, 90, 36, then 45:

```output
Highest: 90 Lowest: 36
Mean: 59.333333333333336
45 comes 2 times
With grace marks: (67, 50, 83, 50, 95, 41)
```

`T` itself does not change (a tuple is immutable): (iv) builds a **new** tuple, one item at a time, with `(x + 5,)`. *(1 for each part.)*

### Question 35

Answer each in one line (1 mark each). [4]

(i) Ishaan writes every message in the class group in CAPITAL LETTERS. Which etiquette is he ignoring, and why?  
(ii) True or false: before forwarding a viral health message, you should check it with a reliable source.  
(iii) A school has 30 old monitors that no longer work. What should it do with them?  
(iv) Give one habit that avoids neck pain when you use a laptop for long.

**Answer.** (i) Communication etiquette (**be polite**): capitals read as **shouting**.  
(ii) **True**: be **reliable**; forwarding unchecked messages spreads false news.  
(iii) Give them to a **registered e-waste collector or recycler** (not the dustbin, not burning).  
(iv) Use it on a table with the **screen near eye level** (and take short breaks). *(1 mark each.)*

## Section E

### Question 36

A clothing store keeps its stock in a dictionary. Write a program that:

(a) reads the code, name and quantity in stock of n items into a dictionary, with the code as the key and `[name, quantity]` as the value; *(2)*  
(b) prints the names of the items with fewer than 5 in stock, to be reordered; *(1)*  
(c) reads a code and prints that item's name and quantity, or `Not found`. *(2)* [5]

**Answer.** ```python
n = int(input("How many items? "))
items = {}
for i in range(n):
    code = input("Code: ")
    name = input("Name: ")
    qty = int(input("In stock: "))
    items[code] = [name, qty]
print("Reorder:")
for code in items:
    if items[code][1] < 5:
        print(items[code][0])
c = input("Code to search: ")
if c in items:
    print(items[c][0], items[c][1])
else:
    print("Not found")
```

Checked with J01 Denim jacket 3, T07 Linen shirt 12, S22 Running shoes 4: (b) prints Denim jacket and Running shoes; searching T07 prints `Linen shirt 12`; searching X99 prints `Not found`. *(a: ½ input of n, 1 the loop, ½ the key and value; b: 1; c: 1 the `in` test, 1 the two outputs.)*

### Question 37

Megha is testing this logic circuit with the inputs X = 0, Y = 1 and Z = 0. Answer each part (1 mark each). [5]

(i) What is the output of gate 1?   (ii) Of gate 2?   (iii) Of gate 3?   (iv) What is the final output F?  
(v) Write the expression for F, and use De Morgan's law to show that F = (X + Y + Z)'.

**Answer.** (i) Gate 1 is OR: 0 + 1 = **1**. (ii) Gate 2 is NOT: (1)' = **0**. (iii) Gate 3 is NOT: Z' = (0)' = **1**. (iv) Gate 4 is AND: 0 · 1 = **0**.

(v) F = (X + Y)' · Z'. By De Morgan's first law, (X + Y)' = X' · Y', so F = X' · Y' · Z'; by the same law read backwards for three variables, X' · Y' · Z' = (X + Y + Z)'. So F is 1 only when all three inputs are 0. *(1 mark each.)* Checked for all 8 rows of the truth table.

![The circuit](../assets/images/model-papers/mp1-q37-circuit.png){ width="420" }

## Papers 2 to 5, and the half-yearly papers

Four more annual papers in the same pattern, each with every answer under a "Show the answer" button and a printable PDF: [Model paper 2](paper-2.md) · [Model paper 3](paper-3.md) · [Model paper 4](paper-4.md) · [Model paper 5](paper-5.md). For the half-yearly examination: [Half-yearly paper 1](half-yearly-1.md) (Chapters 1 to 11) · [Half-yearly paper 2](half-yearly-2.md) (Chapters 1 to 12).
