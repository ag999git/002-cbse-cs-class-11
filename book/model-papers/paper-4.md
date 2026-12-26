# Model paper 4

*An annual paper in the Class XI pattern, with its answers. Try each question first, then open its answer. Every output, error message and possible output was made by running Python 3.12; every program was run on the test inputs given with it. For a timed practice, print the paper: [Model paper 4 as a PDF, with the answers at the end](../assets/model-papers/model-paper-4.pdf).*

The marks in brackets in each answer show how an examiner usually divides the question's marks. Any correct program gets full marks, even if it differs from the one here.

**Computer Science (083), Class XI.** Time allowed: 3 hours. Maximum marks: 70.

*General instructions.* The paper has 37 questions in five sections, A to E; all are compulsory. Seven questions (24, 27, 28, 29, 30, 31 and 32) have an internal choice: answer either the question or its OR. Programming questions are to be answered in Python only. The marks of each question are at its right.

| Section | Questions | Marks |
|:-:|:-:|:-:|
| A | 1–21 (1 mark each) | 21 |
| B | 22–28 (2 marks each) | 14 |
| C | 29–31 (3 marks each) | 9 |
| D | 32–35 (4 marks each) | 16 |
| E | 36–37 (5 marks each) | 10 |
| **All** | **37** | **70** |

## Section A (21 × 1 = 21 marks)

### Question 1

What does IDLE stand for, and in which of its two modes does each statement run as soon as you press Enter?

(a) Integrated Development and Learning Environment; script mode  
(b) Integrated Development and Learning Environment; interactive mode  
(c) Interactive Data and Logic Editor; interactive mode  
(d) Internal Debugging and Learning Environment; script mode

??? success "Show the answer"

    **(b).** IDLE is Python's **Integrated Development and Learning Environment**. In **interactive mode** (the shell, with the `>>>` prompt) each statement runs at once; in **script mode** you write a whole program in a file, save it and run it with F5.

### Question 2

What does `print(type(int("12") + 3.0))` show?

(a) `<class 'int'>`  
(b) `<class 'float'>`  
(c) `<class 'str'>`  
(d) An error

??? success "Show the answer"

    **(b).** `int("12")` converts the string to the int 12 (an explicit conversion); 12 + 3.0 mixes an int and a float, so Python converts the int to a float itself (an implicit conversion) and the result, 15.0, is a `float`.

### Question 3

`w = "DELIVERY"`. What does `print(w[2], w[-3])` show?

(a) `E R`  
(b) `L E`  
(c) `L V`  
(d) `E E`

??? success "Show the answer"

    **(b) `L E`.** Forward positions start at 0: D 0, E 1, **L 2**. Backward positions start at −1 from the end: Y −1, R −2, **E −3**.

### Question 4

What does `print(not 7 > 4 or 3 == 3.0 and 5 != 5)` show?

(a) `True`  
(b) `False`  
(c) An error  
(d) `None`

??? success "Show the answer"

    **(b) `False`.** The comparisons are worked out first: `7 > 4` is True, `3 == 3.0` is True, `5 != 5` is False. Then `not` comes before `and`, and `and` before `or`: `not True` is False; `True and False` is False; `False or False` is **False**.

### Question 5

What does this show?

```python
import statistics
print(statistics.median([7, 2, 9, 4]))
```

(a) `9`  
(b) `4`  
(c) `5.5`  
(d) `5`

??? success "Show the answer"

    **(c) `5.5`.** `median()` puts the values in order: 2, 4, 7, 9. With an even number of values the median is the mean of the middle two: (4 + 7) ÷ 2 = 5.5.

### Question 6

What is the output?

```python
cart = ["cap"]
cart.extend("ab")
print(cart)
```

(a) `['cap', 'ab']`  
(b) `['cap', 'a', 'b']`  
(c) `['capab']`  
(d) An error

??? success "Show the answer"

    **(b).** `extend()` adds **each item** of what it is given, and the items of a string are its characters, so `'a'` and `'b'` are added one by one. `cart.append("ab")` would have added the whole string as one item.

### Question 7

Which of these makes a tuple with one item?

(a) `t = (5)`  
(b) `t = (5,)`  
(c) `t = [5]`  
(d) `t = {5}`

??? success "Show the answer"

    **(b) `t = (5,)`.** The **comma** makes a tuple, not the brackets: `(5)` is just the int 5 in brackets. `[5]` is a list and `{5}` is a set.

### Question 8

While the ALU adds two numbers, where inside the CPU are the two numbers and the result kept?

(a) In the hard disk  
(b) In the registers  
(c) In the ROM  
(d) In the control unit

??? success "Show the answer"

    **(b).** **Registers** are the small, fastest memory places inside the CPU; they hold the values the ALU is working on at that moment. The control unit only directs the work; the hard disk and the ROM are outside the CPU and far slower.

### Question 9

Which of these is **not** a function of an operating system?

(a) Managing the memory  
(b) Managing files and folders  
(c) Deciding which program gets the CPU  
(d) Checking the spelling of a letter

??? success "Show the answer"

    **(d).** Checking spelling is a task of an application (a word processor). Memory management, file management and process management (deciding which program runs on the CPU) are functions of the operating system.

### Question 10

(45)₁₀ in binary is:

(a) (101101)₂  
(b) (110101)₂  
(c) (101011)₂  
(d) (100101)₂

??? success "Show the answer"

    **(a) (101101)₂.** Divide by 2 and read the remainders from the bottom up: 45 → 22 r 1 → 11 r 0 → 5 r 1 → 2 r 1 → 1 r 0 → 0 r 1, giving 101101. Check: 32 + 8 + 4 + 1 = 45.

### Question 11

Which of these is a good social media etiquette?

(a) Accept every friend request so that more people see your posts  
(b) Think before you upload: once posted, it may stay online for ever  
(c) Share a friend's photo in a group without asking, if it is funny  
(d) Use one easy password for all your accounts

??? success "Show the answer"

    **(b).** **Be reliable:** a post or photo can be copied and kept by others even after you delete it. Accepting strangers and one easy password break **be secure**; sharing a friend's photo without consent breaks their privacy.

### Question 12

A start-up invents a new hinge that lets a phone fold without a crease. Which right protects the invention?

(a) Copyright  
(b) Trademark  
(c) Patent  
(d) A Creative Commons licence

??? success "Show the answer"

    **(c) A patent.** A patent gives the inventor the sole right to make and sell a new **invention** for a fixed time. Copyright protects creative works (books, songs, programs); a trademark protects a brand's name or logo.

### Question 13

The IT Act, 2000 gives legal recognition to:

(a) Electronic records and digital signatures  
(b) The copyright of printed books  
(c) The trademarks of companies  
(d) Patents on new medicines

??? success "Show the answer"

    **(a).** The Information Technology Act makes **electronic records and digital signatures** valid in law, so that online contracts and e-filing count; it also defines cyber crimes and their penalties. Copyright, trademarks and patents have their own Acts.

### Question 14

A billing program runs to the end with no message, but the total it prints is wrong. What kind of error is this?

(a) A syntax error  
(b) A run-time error  
(c) A logical error  
(d) No error

??? success "Show the answer"

    **(c).** A **logical error**: the program is correct Python and nothing fails while it runs, but its logic (a wrong formula or condition) gives a wrong result. Python cannot detect it; only testing with a known answer finds it.

### Question 15

Which of these **cannot** be a key of a dictionary?

(a) `"M"`  
(b) `7`  
(c) `(1, 2)`  
(d) `[1, 2]`

??? success "Show the answer"

    **(d) `[1, 2]`.** A key must be **immutable**: strings, numbers and tuples (of immutable items) can be keys, but a list can change, so `{[1, 2]: 'x'}` gives `TypeError: unhashable type: 'list'`.

### Question 16

What is the output?

```python
s = "ab"
s *= 2
s += "!"
print(s)
```

(a) `abab!`  
(b) `ab!ab!`  
(c) `ab2!`  
(d) An error

??? success "Show the answer"

    **(a) `abab!`.** `s *= 2` means `s = s * 2`: the string repeated twice, `"abab"`; then `s += "!"` joins `"!"` at the end. Augmented assignment works on strings as well as numbers.

### Question 17

Unwanted messages sent in bulk to many people, usually advertisements or frauds, are called:

(a) Spam  
(b) Phishing  
(c) Trolling  
(d) Cookies

??? success "Show the answer"

    **(a) Spam.** Do not reply to spam or open its attachments. Phishing is a message that pretends to come from a trusted sender to steal details; trolling is posting to provoke people.

### Question 18

What is the output?

```python
for i in range(12, 0, -2):
    if i % 4 == 0:
        continue
    print(i, end=" ")
```

(a) `10 6 2`  
(b) Nothing is printed  
(c) `12 8 4`  
(d) `12 10 8 6 4 2`

??? success "Show the answer"

    **(a) `10 6 2`.** `range(12, 0, -2)` gives 12, 10, 8, 6, 4, 2. `continue` skips the rest of the body for that turn only, so 12, 8 and 4 (the multiples of 4) are not printed, and the loop goes on. `break` would have ended the loop at once, at 12, and nothing would be printed.

### Question 19

Which line of this program has an error?

```python
stock = 4
if stock == 0
    print("Sold out")
else:
    print("Available")
```

(a) Line 1  
(b) Line 2  
(c) Line 4  
(d) There is no error

??? success "Show the answer"

    **(b) Line 2.** An `if` line must end with a colon: `if stock == 0:`. Python stops before running anything, with `SyntaxError: expected ':'`. The `else:` on line 4 is correct.

*For questions 20 and 21, choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

### Question 20

**Assertion (A):** After `a = 5`, `b = a` and `a = a + 1`, `print(b)` shows `5`.  
**Reason (R):** An int is immutable: `a + 1` makes a new object and `a` now refers to it, while `b` still refers to 5.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: `b = a` makes `b` refer to the same object 5; `a + 1` cannot change that 5, so it makes a new object 6 and `a` moves to it. `b` is not changed.

### Question 21

**Assertion (A):** After `t = (1, [2, 3])`, the line `t[1].append(4)` runs without an error.  
**Reason (R):** A tuple is immutable, so nothing inside it can ever change.

??? success "Show the answer"

    **(c).** A is true, but R is false. A tuple is immutable in that its items cannot be **replaced** (`t[1] = [9]` gives a `TypeError`), but an item that is itself mutable, such as the list `[2, 3]`, can still change in place: `t` becomes `(1, [2, 3, 4])`.

## Section B (7 × 2 = 14 marks)

### Question 22

A canteen app keeps its prices in a dictionary. Give the output of each `print()` line. *(1 each)* [2]

```python
d = {"tea": 20, "coffee": 35}
d.update({"tea": 25, "juice": 40})
print(d.get("milk", 0), d.get("tea"))
print(list(d.items())[-1])
```

??? success "Show the answer"

    ```output
    0 25
    ('juice', 40)
    ```
    
    `update()` changes the value of a key that is there (`"tea"` becomes 25) and adds a key that is not (`"juice"`, at the end). `get()` gives the value of a key, or the second argument (0) when the key is missing, without an error. `items()` gives (key, value) pairs; the last is `('juice', 40)`. *(1 each.)*

### Question 23

Riya runs her new billing program for 2 shirts at Rs 600 each, and it prints a total of Rs 600. (a) Is running the program on such an input testing or debugging? What does the other one mean here? *(1)*   (b) Give one more input she should test, and say why. *(1)* [2]

??? success "Show the answer"

    (a) Running it on an input whose right answer is known (Rs 1200) is **testing**: it shows **that** there is an error. **Debugging** is what comes next: finding **where** and **why** (tracing the program line by line shows the quantity is never multiplied) and correcting it (`total = qty * price`). *(1)*
    
    (b) For example 0 shirts, which should give Rs 0: a test at the edge of the inputs; or 1 shirt, which should give Rs 600 and shows the program is right only by chance for one item. Each test needs its right answer worked out first. *(1)*

### Question 24

(a) Give the difference between `is` and `==`. *(1)*   (b) What does `print("ap" in "app", 3 not in (1, 2, 3))` show? *(1)* [2]

??? success "Show the answer"

    (a) `==` compares **values**: are the two equal? `is` checks **identity**: are they the very same object? After `a = [1, 2]`, `b = [1, 2]` and `c = a`: `a == b` is True, `a is b` is False (two separate lists), and `a is c` is True (one list, two names). *(1)*
    
    (b) **`True False`**: `"ap"` is a part of `"app"`, so `in` gives True; 3 **is** an item of the tuple, so `not in` gives False. *(1)*

### Question 24, OR

A program starts with `from math import sqrt` and then has `print(math.sqrt(16))`. What happens when it runs, and why? Give two ways to correct it. [2]

??? success "Show the answer"

    It stops with **`NameError: name 'math' is not defined. Did you forget to import 'math'?`**. `from math import sqrt` brings in only the name `sqrt`; the name `math` itself is never made, so `math.sqrt` cannot be found. *(1)*
    
    Two corrections *(½ each)*: keep the import and write `print(sqrt(16))`; or write `import math` instead, and keep `print(math.sqrt(16))`. Both print 4.0.

### Question 25

(a) Convert (10.625)₁₀ to binary. *(1)*   (b) Convert (110.011)₂ to decimal. *(1)* [2]

??? success "Show the answer"

    (a) The whole part: 10 = (1010)₂. The fraction: multiply by 2 and take the whole part each time: 0.625 × 2 = **1**.25; 0.25 × 2 = **0**.5; 0.5 × 2 = **1**.0 (now 0, so stop). Read the whole parts from the top: .101. So **(1010.101)₂**. *(1)*
    
    (b) 110 = 4 + 2 = 6; after the point the places are ½, ¼, ⅛: 0 × 0.5 + 1 × 0.25 + 1 × 0.125 = 0.375. So **(6.375)₁₀**. *(1)*

### Question 26

(a) A photographer puts her photo online under a Creative Commons licence with the element BY. What may others do with it, and what must they do? *(1)*   (b) Give one difference between the GPL and the Apache licence. *(1)* [2]

??? success "Show the answer"

    (a) Others may **use, copy and share** the photo without asking each time, but must **credit the photographer** (BY is *Attribution*, the element every CC licence has). *(1)*
    
    (b) Under the **GPL** a changed version, when shared, must stay under the GPL with its source code open (copyleft); the **Apache** licence is permissive: a changed version may be used even inside a closed, paid product. *(1)*

### Question 27

A music app gives a discount on its plans. Draw the flowchart of its program. [2]

```python
student = input("Student (y/n): ")
months = int(input("Months: "))
if student == "y":
    if months >= 12:
        print("Discount 30%")
    else:
        print("Discount 10%")
else:
    print("No discount")
```

??? success "Show the answer"

    ![Flowchart of a nested if: the discount on a music app's plan](../assets/images/model-papers/mp4-q27-nested-if.png){ width=\"420\" }
    
    The inner decision (months ≥ 12?) is on the **Yes** branch of the outer one, because the inner `if` is inside the outer `if`'s block; a non-student gets no discount whatever the months. The flowchart was run on (y, 12), (y, 3) and (n, 24) and gives `Discount 30%`, `Discount 10%` and `No discount`, as the program does. *(½ the inputs, 1 the two decisions in the right places with Yes and No, ½ the three outputs and Stop.)*

### Question 27, OR

`s = "summer sale"`. (a) What does `print(s.find("z"), s.title(), s.capitalize())` show? *(1)*   (b) What happens with `s.index("z")`, and how does `index()` differ from `find()`? *(1)* [2]

??? success "Show the answer"

    (a) **`-1 Summer Sale Summer sale`**. `find()` gives −1 when the text is not found; `title()` makes the first letter of **each word** a capital; `capitalize()` only the first letter of the **string**. *(1)*
    
    (b) It stops the program with `ValueError: substring not found`. Both give the position of the first match when there is one; when there is none, `find()` gives −1 and `index()` gives an error. *(1)*

### Question 28

(a) What is data protection? *(1)*   (b) Name two personal details a student should never post publicly, and say what could happen if they were posted. *(1)* [2]

??? success "Show the answer"

    (a) **Data protection** is keeping personal data (name, address, phone number, photos, bank details) safe from being collected, used or shared without the owner's consent, by laws, by the rules companies must follow, and by our own care. *(1)*
    
    (b) Any two *(½ for the two, ½ for the harm)*: home address; phone number; date of birth; school timetable or live location; ID numbers; passwords and OTPs. Posted publicly, they can be used to find or follow the student, to pretend to be them (identity theft), or to trick them and their family with fake calls.

### Question 28, OR

Give three communication etiquettes, with a reason for each. [2]

??? success "Show the answer"

    *(Any three; ⅔ mark each: the etiquette with its reason.)*
    
    - **Be precise:** write a clear subject and come to the point, because the reader's time matters; do not send very large attachments, which fill their mailbox and use their data.
    - **Be polite:** be polite even when you disagree, and do not write in CAPITAL LETTERS, which read as shouting.
    - **Be credible:** say only what you can stand by and check facts first, because what you write builds or breaks people's trust in you.
    - Do not reply to **spam** or open its attachments, because it may carry fraud or malware.

## Section C (3 × 3 = 9 marks)

### Question 29

How many times does the body of each loop run, and what is the value of the loop variable (or `n`) after the loop? *(1 each)* [3]

(a)

```python
for i in range(30, 4, -7):
    print(i)
```

(b)

```python
n = 100
while n > 1:
    n = n // 3
```

(c)

```python
for n in range(1, 50):
    if n * n > 40:
        break
```

??? success "Show the answer"

    (a) **4 times**; `i` is **9** after the loop. `range(30, 4, -7)` counts down: 30, 23, 16, 9; the next, 2, is past the stop 4. The loop variable keeps its last value. *(1)*
    
    (b) **4 times**; `n` is **1**. `n` goes 100 → 33 → 11 → 3 → 1; then `1 > 1` is False. *(1)*
    
    (c) **7 times**; `n` is **7**. For n = 1 to 6, n × n is at most 36; at n = 7, 49 > 40, so `break` ends the loop in its 7th turn, and `n` keeps the value 7 (the rest of the range is never used). *(1)*
    
    (Each answer was checked by running the loop with a counter.)

### Question 29, OR

What is the output of this program? *(1 for each line)* [3]

```python
s = "size M, colour blue, qty 2"
parts = s.split(", ")
print(parts[1], len(parts))
print("|".join(parts[::-1]))
print(s.partition(" "))
```

??? success "Show the answer"

    ```output
    colour blue 3
    qty 2|colour blue|size M
    ('size', ' ', 'M, colour blue, qty 2')
    ```
    
    `split(", ")` cuts the string at each comma-and-space and gives a **list** of 3 parts; `parts[1]` is the second. `[::-1]` reverses the list, and `"|".join(...)` joins its strings with `|` between them. `partition(" ")` cuts at the **first** space only and always gives a **tuple of three**: the part before, the space itself, and the rest. *(1 for each line.)*

### Question 30

A clothing store is replacing its 12 old billing computers, 3 printers and a box of used batteries. (a) What is e-waste? *(1)* (b) Why should these not go out with the store's regular garbage? *(1)* (c) Give two proper ways for the store to get rid of them. *(1)* [3]

??? success "Show the answer"

    **E-waste** is electrical and electronic equipment that is thrown away: old phones, chargers, laptops, batteries, TVs. *(1)*
    
    It must not go with household waste because it contains **toxic substances** (lead, mercury, cadmium) that leak into the soil and water from a landfill, and give off poisonous fumes when burnt; the people who sort waste by hand are harmed too. *(1)*
    
    Proper disposal *(½ each, any two)*: give them to an **authorised e-waste collector or recycler**; return them to the maker or seller under a **take-back** scheme; **reuse** the ones that still work (donate them to a school or an NGO); first wipe the store's data from the computers.

### Question 30, OR

What is each of these? Give an example of each. (a) Phishing (b) Identity theft (c) Ransomware [3]

??? success "Show the answer"

    (a) **Phishing:** a fake message that pretends to come from a trusted sender, to steal details or money. Example: an SMS that looks as if it is from a bank and asks you to "update your KYC" on a link. *(1)*
    
    (b) **Identity theft:** using another person's personal details to pretend to be them. Example: someone opens a social media account with a classmate's name and photos and asks her friends for money. *(1)*
    
    (c) **Ransomware:** malware that locks or scrambles the files of a computer and demands money to unlock them. Example: a shop's billing computer shows only a message asking for payment to get its files back. *(1)*

### Question 31

What is the output of this program? [3]

```python
for i in range(3, 0, -1):
    for j in range(1, i + 1, 2):
        print(j * i, end=" ")
    print()
```

??? success "Show the answer"

    ```output
    3 9
    2
    1
    ```
    
    The outer loop gives `i` = 3, 2, 1 (a negative step counts down). For each `i` the inner loop gives `j` from 1 up to `i`, in steps of 2: for 3, `j` is 1 and 3, printing 3 and 9; for 2, only 1, printing 2; for 1, only 1, printing 1. `print()` ends each line. *(1 mark for each line.)*

### Question 31, OR

Write a program that uses nested loops to print this pattern: [3]

```output
1
2 3
4 5 6
7 8 9 10
```

??? success "Show the answer"

    ```python
    n = 1
    for i in range(1, 5):
        for j in range(i):
            print(n, end=" ")
            n = n + 1
        print()
    ```
    
    The outer loop makes 4 rows; row `i` has `i` numbers, so the inner loop runs `i` times. One counter `n`, outside both loops, goes on from row to row, so each row starts where the one before ended. *(1 the outer loop, 1 the inner loop with the right count, 1 the counter and `print()` at the end of each row.)*

## Section D (4 × 4 = 16 marks)

### Question 32

(i) Each of these runs into an error when it is run. Name the error that Python gives for each. *(½ each)*

(a)

```python
prices = [250, 400, 150]
print(prices[3])
```

(b)

```python
qty = int("3 kg")
```
(c)

```python
print("Total: " + 250)
```

(d)

```python
count = 0
print(900 / count)
```

(ii) This program has three syntax errors. Rewrite it correctly, and underline each correction. *(2)* [4]

```python
qty = int(input("Qty: ")
if qty > 10
    print("Wholesale order")
els:
    print("Retail order")
```

??? success "Show the answer"

    (i) *(½ each)* (a) `IndexError`: the list has positions 0 to 2, so `prices[3]` is out of range. (b) `ValueError`: `"3 kg"` is not a whole number, so `int()` cannot convert it. (c) `TypeError`: `+` cannot join a string and an int; write `"Total: " + str(250)`. (d) `ZeroDivisionError`: a number cannot be divided by 0.
    
    (ii) *(⅔ mark each)*
    
    ```python
    qty = int(input("Qty: "))
    if qty > 10:
        print("Wholesale order")
    else:
        print("Retail order")
    ```
    
    The corrections: the closing bracket of `int(` in line 1, the colon after `if qty > 10` in line 2, and `else` for `els` in line 4. These are **syntax** errors: Python finds them before it runs any line. Checked: 12 gives `Wholesale order`, 4 gives `Retail order`.

### Question 32, OR

(a) What is the output of this program? *(3)*

```python
a = [10, 20, 30]
b = a
c = a.copy()
b.append(40)
c[0] = 99
print(a)
print(b)
print(c)
print(a is b, a is c, a == b)
```

(b) Why does `a` change when `b` changes, but not when `c` changes? *(1)* [4]

??? success "Show the answer"

    (a)
    
    ```output
    [10, 20, 30, 40]
    [10, 20, 30, 40]
    [99, 20, 30]
    True False True
    ```
    
    *(¾ for each line.)*
    
    (b) `b = a` gives the **same** list a second name, so `append()` through `b` changes the one list that `a` also names (`a is b` is True). `a.copy()` makes a **new** list with the same items, so changing `c` leaves `a` alone (`a is c` is False, although after the append `a == b` is True). *(1)*

### Question 33

(a) What is the output? *(2)*

```python
stock = [["S", 12], ["M", 30], ["L", 8]]
print(stock[1][1] + stock[2][1])
print(stock[-1][0] * 2)
```

(b) What is the output? Give one difference between `pop()` and `remove()`. *(2)* [4]

```python
L = [5, 7, 5, 9, 2]
x = L.pop(1)
L.remove(5)
del L[-1]
print(x, L)
```

??? success "Show the answer"

    (a)
    
    ```output
    38
    LL
    ```
    
    `stock[1]` is `["M", 30]`, and its item 1 is 30; `stock[2][1]` is 8; 30 + 8 = 38. `stock[-1]` is the last inner list, `["L", 8]`; its item 0 is `"L"`, and a string × 2 repeats it. *(1 each.)*
    
    (b) **`7 [5, 9]`**. `pop(1)` removes the item at **position** 1 (7) and gives it back, so `x` is 7, leaving `[5, 5, 9, 2]`; `remove(5)` removes the **first item equal to** 5, leaving `[5, 9, 2]`; `del L[-1]` removes the last item. *(1)* A difference: `pop()` removes by position and gives back the item it removed; `remove()` removes by value and gives back `None` (an error, `ValueError`, if the value is not there). *(1)*

### Question 34

Write a program that reads a line of text and prints how many uppercase letters, lowercase letters, digits and spaces it has. [4]

??? success "Show the answer"

    ```python
    s = input("Enter a line: ")
    up = low = dig = sp = 0
    for ch in s:
        if ch.isupper():
            up = up + 1
        elif ch.islower():
            low = low + 1
        elif ch.isdigit():
            dig = dig + 1
        elif ch == " ":
            sp = sp + 1
    print("Uppercase:", up)
    print("Lowercase:", low)
    print("Digits:", dig)
    print("Spaces:", sp)
    ```
    
    Checked with `Order 25 Shipped Today`:
    
    ```output
    Uppercase: 3
    Lowercase: 14
    Digits: 2
    Spaces: 3
    ```
    
    With `OTP 4096, valid 5 min!` it gives 3, 8, 5 and 4: the comma and `!` are none of the four, so they are not counted. *(½ the input, 1 the loop over the characters, 2 the four tests with their counters, ½ the output.)*

### Question 35

Answer each in one line (1 mark each). [4]

(i) Meher checks her email on a computer in the school library. What should she do before she leaves?  
(ii) Arjun gets an SMS: "You have won a phone! Click this link in 10 minutes to claim it." What should he do?  
(iii) Tanvi's school wants an office suite whose source code its staff can read and change for their needs. What kind of software should it choose?  
(iv) Name one open-source operating system.

??? success "Show the answer"

    (i) **Log out** of her account, and do not let the browser save her password (close the browser, or use a private window).  
    (ii) **Do not click** the link or reply; delete the SMS, or report it as spam. A prize that asks you to click in a hurry is a common trick to steal details.  
    (iii) **Open source software** (for example LibreOffice): its source code is open, and it may be changed and shared under its licence.  
    (iv) **Linux**. *(1 mark each.)*

## Section E (2 × 5 = 10 marks)

### Question 36

(i) An online test opens only when the student has logged in **and** the start time has come. Which gate gives this rule? *(1)*  
(ii) Let P stand for "the shop is open" and Q for "the app is working". Write "It is not true that the shop is open or the app is working" in symbols; use De Morgan's first law to write it another way, and say the result in words. Show that both have the same truth table. *(2)*  
(iii) Draw the truth table of F = (A + B) · C'. *(2)* [5]

??? success "Show the answer"

    (i) The **AND** gate: its output is 1 only when both inputs are 1 (logged in = 1 and time started = 1). *(1)*
    
    (ii) The statement is **(P + Q)'**. By **De Morgan's first law, (P + Q)' = P' · Q'**: "the shop is **not** open **and** the app is **not** working". *(1)*
    
    | P | Q | P + Q | (P + Q)' | P' | Q' | P' · Q' |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
    | 0 | 1 | 1 | 0 | 1 | 0 | 0 |
    | 1 | 0 | 1 | 0 | 0 | 1 | 0 |
    | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
    
    The columns (P + Q)' and P' · Q' are the same in all four rows, so the two statements mean the same: "not (open or working)" is true only when the shop is closed and the app is down. *(1)*
    
    (iii)
    
    | A | B | C | A + B | C' | F |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 0 | 1 | 0 |
    | 0 | 0 | 1 | 0 | 0 | 0 |
    | 0 | 1 | 0 | 1 | 1 | 1 |
    | 0 | 1 | 1 | 1 | 0 | 0 |
    | 1 | 0 | 0 | 1 | 1 | 1 |
    | 1 | 0 | 1 | 1 | 0 | 0 |
    | 1 | 1 | 0 | 1 | 1 | 1 |
    | 1 | 1 | 1 | 1 | 0 | 0 |
    
    Three inputs give 2³ = 8 rows. F is 1 only when C is 0 and at least one of A and B is 1. *(1 the eight rows in order with the middle columns, 1 the F column.)*

### Question 37

A store's app keeps its orders in a dictionary, with the order ID as the key and `[customer, amount]` as the value. Write a program that:

(a) reads the ID, customer and amount of n orders into the dictionary; *(2)*  
(b) reads an amount and shows every order above it; *(1½)*  
(c) reads an order ID and shows its customer and amount, or that it is not found. *(1½)* [5]

??? success "Show the answer"

    ```python
    n = int(input("How many orders? "))
    orders = {}
    for i in range(n):
        oid = input("Order ID: ")
        name = input("Customer: ")
        amt = float(input("Amount: "))
        orders[oid] = [name, amt]
    limit = float(input("Show orders above: "))
    for oid in orders:
        if orders[oid][1] > limit:
            print(oid, orders[oid][0], orders[oid][1])
    key = input("Order ID to search: ")
    if key in orders:
        print(key, "is for", orders[key][0], "of Rs", orders[key][1])
    else:
        print(key, "not found")
    ```
    
    Checked with the orders A101 Riya 1499, A102 Kabir 650, A103 Zoya 2299, the amount 1000 and the search A102:
    
    ```output
    A101 Riya 1499.0
    A103 Zoya 2299.0
    A102 is for Kabir of Rs 650.0
    ```
    
    With one order B1 Dev 300, the amount 100 and the search B9, it shows `B1 Dev 300.0` and `B9 not found`. *(a: ½ the count, 1 the loop with the three inputs, ½ storing the list as the value; b: 1 the loop with the test, ½ the output; c: 1 the `in` test, ½ the two outputs.)*

## The other papers

[Model paper 1: answers and marking points](paper-1-answers.md) · [Model paper 2](paper-2.md) · [Model paper 3](paper-3.md) · [Model paper 5](paper-5.md) · [Half-yearly paper 1](half-yearly-1.md) · [Half-yearly paper 2](half-yearly-2.md)
