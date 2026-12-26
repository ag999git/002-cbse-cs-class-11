# Model paper 5

*An annual paper in the Class XI pattern, with its answers. Try each question first, then open its answer. Every output, error message and possible output was made by running Python 3.12; every program was run on the test inputs given with it. For a timed practice, print the paper: [Model paper 5 as a PDF, with the answers at the end](../assets/model-papers/model-paper-5.pdf).*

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

Which of these is a keyword of Python?

(a) `print`  
(b) `None`  
(c) `input`  
(d) `main`

??? success "Show the answer"

    **(b) `None`.** `None` is one of Python's 35 keywords (like `True` and `False`, it is written with a capital). `print` and `input` are names of built-in **functions**, not keywords; `main` is an ordinary name.

### Question 2

What does `print("Total", 5 + 3, "items")` show?

(a) `Total 8 items`  
(b) `Total5 + 3items`  
(c) `Total 5 + 3 items`  
(d) `Total8items`

??? success "Show the answer"

    **(a) `Total 8 items`.** `5 + 3` is worked out first, to 8. `print()` shows its values one after another, with one space between each two, because the default separator is a space.

### Question 3

What does `print(len("A\tB\n"))` show?

(a) `4`  
(b) `6`  
(c) `3`  
(d) `5`

??? success "Show the answer"

    **(a) `4`.** An escape sequence such as `\t` (a tab) or `\n` (a new line) is written with two characters but is **one** character in the string: A, tab, B, new line.

### Question 4

What does `print(2 + 3 * 4 ** 2 // 10)` show?

(a) `6`  
(b) `8`  
(c) `22`  
(d) `20`

??? success "Show the answer"

    **(a) `6`.** `**` first: 4 ** 2 = 16. Then `*` and `//`, from left to right: 3 * 16 = 48, and 48 // 10 = 4. Last `+`: 2 + 4 = 6.

### Question 5

What does this show?

```python
import math
print(math.floor(-6.5) + math.ceil(4.2))
```

(a) `-1`  
(b) `-2`  
(c) `-3`  
(d) `-2.0`

??? success "Show the answer"

    **(b) `-2`.** `floor()` goes **down** to a whole number: down from −6.5 is −7 (not −6). `ceil()` goes **up**: up from 4.2 is 5. −7 + 5 = −2; both give back an `int`, so it is −2, not −2.0.

### Question 6

What is the output?

```python
a = [1, 2]
b = a
a = a + [3]
print(b)
```

(a) `[1, 2]`  
(b) `[1, 2, 3]`  
(c) `[3]`  
(d) An error

??? success "Show the answer"

    **(a) `[1, 2]`.** `b = a` gives the list a second name. But `a + [3]` makes a **new** list, and `a = …` moves only the name `a` to it; `b` still names the old list. (`a.append(3)`, or `a += [3]`, would change the shared list, and `b` would show `[1, 2, 3]`.)

### Question 7

Which string method always gives back a tuple of three items?

(a) `split()`  
(b) `partition()`  
(c) `find()`  
(d) `join()`

??? success "Show the answer"

    **(b) `partition()`.** It cuts the string at the first match: the part before, the separator, the part after. `"10-12-2026".partition("-")` gives `('10', '-', '12-2026')`; even when there is no match it gives three items. `split()` gives a list.

### Question 8

Why does a computer have cache memory?

(a) To keep data when the power is off  
(b) To keep the data and instructions the CPU uses most often close to it, so that it waits less for RAM  
(c) To store files for years  
(d) To connect the keyboard and the mouse

??? success "Show the answer"

    **(b).** **Cache** is a small, very fast memory between the CPU and RAM. It keeps copies of what the CPU is using most, so most of the time the CPU finds it there and does not wait for the slower RAM. Like RAM, it loses its data when the power goes.

### Question 9

Which of these is utility software?

(a) An antivirus program  
(b) A word processor  
(c) A music player  
(d) A photo editor

??? success "Show the answer"

    **(a).** **Utility software** looks after the computer itself: an antivirus, a disk cleaner, a backup or compression program. A word processor, a music player and a photo editor are application software: each does a task for the user.

### Question 10

(1A)₁₆ in decimal is:

(a) (26)₁₀  
(b) (16)₁₀  
(c) (110)₁₀  
(d) (10)₁₀

??? success "Show the answer"

    **(a) 26.** A is 10, so (1A)₁₆ = 1 × 16 + 10 × 1 = 26.

### Question 11

The unique number that identifies a device on a network, so that data can be sent to it, is:

(a) Its IP address  
(b) Its URL  
(c) A cookie  
(d) Its password

??? success "Show the answer"

    **(a).** An **IP address** (such as `192.0.2.15`) identifies a device on a network. A URL is the address of a web page; a cookie is a small file a website keeps in your browser.

### Question 12

Which of these is a way to protect your personal data?

(a) Share your OTP with a friend who asks for it  
(b) Use the same password for every account  
(c) Give an app only the permissions its work needs  
(d) Post your phone number in your profile

??? success "Show the answer"

    **(c).** A torch app needs the camera's flash, not your contacts or location: refuse permissions an app does not need. An OTP is never shared; one password for all accounts opens all of them when it leaks; a public phone number invites spam and fraud.

### Question 13

Which of these is a safe practice online?

(a) Clicking a link in an SMS from an unknown number to claim a prize  
(b) Using public Wi-Fi for net banking  
(c) Turning on two-step verification for your accounts  
(d) Writing your password on a note stuck to the screen

??? success "Show the answer"

    **(c).** With **two-step verification**, a stolen password alone is not enough: a code on your phone is needed too. The other three are what criminals hope for: a phishing link, an open network that others can watch, and a password anyone can read.

### Question 14

Riya's bill program runs, but prints 15 where the total should be 20. She goes through it line by line with the same values to find the wrong line, and corrects it. What is she doing?

(a) Compiling  
(b) Debugging  
(c) Documenting  
(d) Executing

??? success "Show the answer"

    **(b) Debugging.** **Testing** shows **that** there is an error (the output differs from the right answer); **debugging** finds **where and why**, and corrects it. Compiling translates a program; executing runs it.

### Question 15

What is the output?

```python
d = {"S": 4}
e = d.copy()
e["S"] = 9
print(d["S"], d.get("M", "none"))
```

(a) `4 none`  
(b) `9 none`  
(c) `4 None`  
(d) `KeyError`

??? success "Show the answer"

    **(a) `4 none`.** `copy()` makes a separate dictionary, so changing `e` leaves `d` alone. `get()` gives the second argument, the string `"none"`, for a missing key, instead of the `KeyError` that `d["M"]` would give.

### Question 16

What does `print(-17 // 5, -17 % 5, 2 ** -1)` show?

(a) `-4 3 0.5`  
(b) `-3 -2 0.5`  
(c) `-4 -2 -2`  
(d) `-3 3 0.5`

??? success "Show the answer"

    **(a) `-4 3 0.5`.** `//` rounds **down**: −17 ÷ 5 = −3.4, and down from −3.4 is −4. The remainder keeps the rule −17 = 5 × (−4) + 3, so `%` gives 3. A negative power is one over the power: 2 ** −1 = ½ = 0.5.

### Question 17

Which of these is part of your **passive** digital footprint?

(a) A review you write of a pair of shoes  
(b) A photo you upload of your trip  
(c) A comment you post on a video  
(d) The list of items you looked at, kept by a shopping site

??? success "Show the answer"

    **(d).** A **passive** footprint is data collected **without your doing anything** on purpose, such as the items you only looked at, which the site records to show you advertisements later. A review, a photo and a comment are **active**: you share them yourself.

### Question 18

Which of these loops never ends?

(a) `i = 5`, then `while i > 0: i = i - 1`  
(b) `i = 1`, then `while i < 10: i = i * 2`  
(c) `i = 1`, then `while i != 10: i = i + 2`  
(d) `i = 10`, then `while i > 1: i = i // 2`

??? success "Show the answer"

    **(c).** `i` goes 1, 3, 5, 7, 9, 11, …: it is always odd, so it is never **equal** to 10, and `i != 10` stays True for ever. The others end: (a) at 0, (b) at 16, (d) at 1. A condition with `<` or `>` (here `while i < 10:`) would have ended it.

### Question 19

What is the output?

```python
w = ""
for ch in "cab":
    w = w + chr(ord(ch) + 1)
print(w)
```

(a) `dbc`  
(b) `bza`  
(c) `cab1`  
(d) `dcb`

??? success "Show the answer"

    **(a) `dbc`.** `ord()` gives a character's code and `chr()` the character for a code, so `chr(ord(ch) + 1)` is the **next letter**: c → d, a → b, b → c, joined in order.

*For questions 20 and 21, choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

### Question 20

**Assertion (A):** In an `if`–`elif`–`else` chain, at most one block runs, even when several of the conditions are True.  
**Reason (R):** Python tests the conditions in order and, after the first True one, skips the rest of the chain.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: with `n = 75`, both `n > 50` and `n > 20` are True, but only the first block runs (it prints `A`). Two separate `if` statements would test both and print twice.

### Question 21

**Assertion (A):** For a dictionary `d`, `d[0]` gives its first item.  
**Reason (R):** The items of a dictionary are reached by their keys, not by their positions.

??? success "Show the answer"

    **(d).** A is false, but R is true. A dictionary has no positions: `d[0]` looks for the **key** 0, and if there is none it stops with `KeyError: 0`. To reach the first key, a loop such as `for k in d:` is used.

## Section B (7 × 2 = 14 marks)

### Question 22

Give the output of each `print()` line. *(1 each)* [2]

```python
s = "red,blue,green"
L = s.split(",")
print(L[1], len(L))
print("-".join(L).upper())
```

??? success "Show the answer"

    ```output
    blue 3
    RED-BLUE-GREEN
    ```
    
    `split(",")` cuts the string at each comma and gives the **list** `['red', 'blue', 'green']`; its item 1 is `'blue'`, and it has 3 items. `"-".join(L)` joins the strings with `-` between them, and `upper()` makes the whole string capital. *(1 each.)*

### Question 23

(a) Draw the flowchart symbol for Start or Stop, and for a process. *(1)*   (b) Which kind of flow of control does each of these need: (i) printing the 5-times table, (ii) printing `Pass` or `Fail` from the marks, (iii) reading two numbers and printing their sum? *(1)* [2]

??? success "Show the answer"

    (a) **Start or Stop** (the terminal) is an **oval** (a box with rounded ends); a **process** (a calculation or an assignment) is a **rectangle**. *(½ each.)*
    
    (b) (i) **Iteration** (repetition, a loop): the same step runs again for 1 to 10. (ii) **Selection** (selective): one of two ways is chosen by a condition. (iii) **Sequential**: the steps run one after another, once each. *(1 for all three.)*

### Question 24

A store's app reads the price of an item and the discount in per cent, and shows the amount to pay. Write the program. [2]

??? success "Show the answer"

    ```python
    price = float(input("Price: "))
    disc = float(input("Discount %: "))
    pay = price - price * disc / 100
    print("Amount to pay: Rs", pay)
    ```
    
    Checked: a price of 1200 with a 15% discount gives `Amount to pay: Rs 1020.0`; 499 with 0% gives 499.0. *(½ the two inputs with `float()`, 1 the formula, ½ the output.)*

### Question 24, OR

Write a program that throws a dice three times with the `random` module, shows each throw, and shows the total. [2]

??? success "Show the answer"

    ```python
    import random
    total = 0
    for i in range(3):
        d = random.randint(1, 6)
        print("Throw", i + 1, "gives", d)
        total = total + d
    print("Total:", total)
    ```
    
    A possible output (each run gives other numbers):
    
    ```output
    Throw 1 gives 6
    Throw 2 gives 4
    Throw 3 gives 5
    Total: 15
    ```
    
    `randint(1, 6)` gives a whole number from 1 to 6, **both included**, so the total is always from 3 to 18 (checked on 300 runs). *(½ `import random`, 1 the loop with `randint(1, 6)`, ½ the total and the output.)*

### Question 25

(a) Give one difference between UTF-8 and UTF-32. *(1)*   (b) What is the full form of ISCII, and how does it differ from ASCII? *(1)* [2]

??? success "Show the answer"

    (a) **UTF-8** stores each character in **1 to 4 bytes** (an English letter in 1 byte), so English text stays small; **UTF-32** stores **every** character in **4 bytes**, so it is simple but takes more space. Both can store every Unicode character. *(1)*
    
    (b) ISCII is the **Indian Script Code for Information Interchange**. It uses **8 bits** (256 codes) and has the letters of Indian scripts such as Devanagari, while ASCII uses **7 bits** (128 codes), only for English letters, digits and symbols. *(1)*

### Question 26

Before launching its app, a store pays a security expert to try to break into it and report every weakness she finds. Is this a cyber crime? What is it called, and how does it differ from what a cracker does? [2]

??? success "Show the answer"

    It is **not** a crime: it is **ethical hacking** (white-hat hacking). **Hacking** is breaking into a computer, a network or an account by finding and using a weakness in its security. *(1)*
    
    The difference is **permission**: an **ethical hacker** (white hat) tests a system with the owner's written permission, to find its weaknesses and report them so they can be fixed; a **non-ethical hacker** (black hat) breaks in without permission, to steal, spy or damage, which is a crime. *(1)*

### Question 27

What does this program show (a) for a bill of 1500 *(1)*, and (b) for a bill of 499? *(1)* [2]

```python
amt = int(input("Bill: "))
if amt >= 2000:
    disc = 20
elif amt >= 1000:
    disc = 10
elif amt >= 500:
    disc = 5
else:
    disc = 0
print(amt - amt * disc // 100)
```

??? success "Show the answer"

    (a) **`1350`**. 1500 ≥ 2000 is False; 1500 ≥ 1000 is True, so `disc` is 10 and the rest of the chain is skipped: 1500 − 1500 × 10 // 100 = 1500 − 150 = 1350. *(1)*
    
    (b) **`499`**. 499 is below 500, so every condition is False and the `else` block makes `disc` 0: 499 − 0 = 499. *(1)*

### Question 27, OR

Which of the outputs (i) to (iv) are possible for this program? What are the smallest and the largest values `n` can take? [2]

```python
import random
sizes = ["S", "M", "L", "XL"]
n = random.randint(2, 4)
for i in range(1, n):
    print(sizes[i], end=" ")
```

(i) `M`   (ii) `S M`   (iii) `M L XL`   (iv) `L XL`

??? success "Show the answer"

    **(i) and (iii)** are possible. *(1)* `n` is from **2 to 4** (both included) *(1)*, and the loop prints positions 1 to n − 1, always **starting from `M`** (position 1): `M`, `M L` or `M L XL`. (ii) would need position 0, which `range(1, n)` never gives, and (iv) does not start with `M`. (Checked on 200 runs: only these three outputs come.)

### Question 28

Give three rules of net etiquette, with an example of each. [2]

??? success "Show the answer"

    *(Any three; ⅔ mark each with its example.)*
    
    - **Be ethical:** respect copyright: do not use a song or a photo without its owner's permission; share only what is true, so check a forward before passing it on.
    - **Be respectful:** respect others' privacy: do not post a friend's photo or number without consent; respect diversity of views and cultures.
    - **Be responsible:** never bully anyone online; do not feed a troll: do not reply to provoking posts, report and block instead.

### Question 28, OR

What is a trademark? Give one difference between a trademark and a copyright, with an example of each. [2]

??? success "Show the answer"

    A **trademark** is a name, logo, symbol or slogan that marks the goods or services of one company and sets them apart from others'. *(1)*
    
    A difference *(1)*: a trademark protects a **brand's identity** (for example, the logo on a clothing store's tags); a **copyright** protects a **creative work** (for example, the photos and text of the store's catalogue, or a song in its advertisement). A trademark is registered; copyright comes with the work itself.

## Section C (3 × 3 = 9 marks)

### Question 29

(a) What is the output of this program? *(2)*   (b) What would it be if `break` were changed to `continue`? *(1)* [3]

```python
total = 0
for n in [4, -2, 7, 0, 9, 3]:
    if n < 0:
        continue
    if n == 0:
        break
    total = total + n
    print(n, total)
print("Total kept:", total)
```

??? success "Show the answer"

    (a)
    
    ```output
    4 4
    7 11
    Total kept: 11
    ```
    
    4 is added (total 4). −2 is negative, so `continue` skips only that turn. 7 is added (total 11). At 0, `break` ends the **whole loop**, so 9 and 3 are never reached, and the last line prints the sum. *(⅔ for each line.)*
    
    (b) Now 0 too is only skipped, and the loop goes on to 9 and 3:
    
    ```output
    4 4
    7 11
    9 20
    3 23
    Total kept: 23
    ```
    
    *(1)*

### Question 29, OR

What is the output of this program? *(1 for each line)* [3]

```python
T = (5, 8, 5, 2, 9)
print(T[1:4], T[::-2])
print(T + (1,), T.count(5) * 2)
print(sorted(T)[-2:])
```

??? success "Show the answer"

    ```output
    (8, 5, 2) (9, 5, 5)
    (5, 8, 5, 2, 9, 1) 4
    [8, 9]
    ```
    
    `T[1:4]` gives positions 1 to 3; `T[::-2]` goes backwards in steps of 2 from the end: 9, 5, 5. `+` joins two tuples into a new one, and `count(5)` is 2, so 2 * 2 = 4. `sorted()` gives a **list** in order, `[2, 5, 5, 8, 9]`, and `[-2:]` its last two items. *(1 for each line.)*

### Question 30

What is ergonomics? Give three ways to sit and work safely at a computer. [3]

??? success "Show the answer"

    **Ergonomics** is designing and arranging a workplace, its furniture and its equipment so that it is safe and comfortable for the person who uses it; good ergonomics prevents backache, neck pain, strained eyes and painful wrists. *(1)*
    
    Three ways *(⅔ each, any three)*: sit upright with the back supported and the feet flat on the floor; keep the top of the screen at or a little below eye level, about an arm's length away; keep the wrists straight and the elbows near the body while typing; take a short break every half hour and look at something far away to rest the eyes.

### Question 30, OR

Give three ways in which a school can make computers usable for every student, girls and students with a disability included. [3]

??? success "Show the answer"

    *(Any three, 1 each.)*
    
    - Give girls and boys **equal time and turns** at the computers, and encourage girls to take up computer science and projects; show women computer scientists as role models.
    - Provide **assistive technology**: a screen reader or large text for a student who cannot see well, captions for one who cannot hear, voice typing or a special keyboard for one who cannot use a mouse.
    - Make the lab **accessible**: a ramp and wide doors for a wheelchair, desks of the right height, apps and websites that work with a keyboard alone.
    - Train the teachers for **inclusive education**, so that every student learns together, the teaching adapted to each one's needs.

### Question 31

Write a program that reads a positive whole number and prints its largest and its smallest digit, using a loop on its digits (for 52817: 8 and 1). [3]

??? success "Show the answer"

    ```python
    n = int(input("Enter a number: "))
    big = n % 10
    small = n % 10
    while n > 0:
        d = n % 10
        if d > big:
            big = d
        if d < small:
            small = d
        n = n // 10
    print("Largest digit:", big)
    print("Smallest digit:", small)
    ```
    
    Checked: 52817 gives 8 and 1; 7 gives 7 and 7; 9040 gives 9 and 0. `n % 10` is the last digit and `n // 10` removes it, so the loop sees every digit once. `big` and `small` start from the last digit, not from 0, so a number without a 0 still gets its real smallest digit. *(½ input, 1 the loop on the digits, 1 the two tests, ½ the output.)*

### Question 31, OR

Write a program that reads a sentence and prints, reversed, each word that has more than 4 letters, and then how many such words there are. [3]

??? success "Show the answer"

    ```python
    s = input("Enter a sentence: ")
    count = 0
    for w in s.split():
        if len(w) > 4:
            print(w[::-1])
            count = count + 1
    print("Long words:", count)
    ```
    
    Checked with `Meet Riya at Connaught Place on Friday`:
    
    ```output
    thguannoC
    ecalP
    yadirF
    Long words: 3
    ```
    
    `split()` gives the words; `len(w)` tests each, and the slice `w[::-1]` gives it backwards. *(½ input, 1 the loop over the words, 1 the test and the reversed word, ½ the count and output.)*

## Section D (4 × 4 = 16 marks)

### Question 32

(i) What are packing and unpacking? Point to each in this program, and give its output. *(2)*

```python
order = "A12", 3, 899.5
oid, qty, price = order
print(oid, qty * price)
qty, price = price, qty
print(qty, price)
```

(ii) What is the output? *(2)* [4]

```python
t = (1, ("S", "M"), (2, (3, 4)))
print(len(t), len(t[2]), t[1][1], t[2][1][0])
```

??? success "Show the answer"

    (i) **Packing** is putting several values into one tuple: line 1 packs three values into `order` (the brackets may be left out). **Unpacking** is taking the items of a tuple into as many names: line 2 unpacks `order`; line 4 packs `price, qty` on the right and unpacks it into `qty, price`, which swaps them. *(1)*
    
    ```output
    A12 2698.5
    899.5 3
    ```
    
    *(1)*
    
    (ii) **`3 2 M 3`**. `t` has 3 items: `1`, the tuple `("S", "M")` and the tuple `(2, (3, 4))`; `t[2]` has 2 items; `t[1][1]` is `"M"`; `t[2][1]` is `(3, 4)`, and its item 0 is 3. *(½ for each value.)*

### Question 32, OR

What is the output of this program? [4]

```python
s = "Big Sale 50"
w = s.split()
print(w[1][::-1], len(w))
print(s.replace("a", "@").swapcase())
print(s[4:8] * 2, s.index("5"))
print(s.startswith("big"), "le" in s)
```

??? success "Show the answer"

    ```output
    elaS 3
    bIG s@LE 50
    SaleSale 9
    False True
    ```
    
    `split()` gives `['Big', 'Sale', '50']`: item 1 reversed is `elaS`, and there are 3 words. `replace()` changes every `a` to `@`, and `swapcase()` turns capitals small and small letters capital. `s[4:8]` is `Sale` (positions 4 to 7), repeated twice; the first `5` is at position 9. `startswith()` is case-sensitive, so `"big"` does not match `Big`; `"le"` is inside `Sale`. *(1 for each line.)*

### Question 33

A mall's parking app charges Rs 30 for up to 2 hours, Rs 60 for more than 2 and up to 5 hours, and above 5 hours Rs 60 and Rs 15 for every hour after the fifth. Write a program that reads the hours parked and prints the fee, or `Invalid time` if the hours are 0 or less. [4]

??? success "Show the answer"

    ```python
    hours = float(input("Hours parked: "))
    if hours <= 0:
        print("Invalid time")
    elif hours <= 2:
        print("Fee: Rs", 30)
    elif hours <= 5:
        print("Fee: Rs", 60)
    else:
        print("Fee: Rs", 60 + 15 * (hours - 5))
    ```
    
    Checked: 1.5 and 2 hours give Rs 30; 5 hours Rs 60; 7 hours Rs 90.0 (60 + 15 × 2); 0 gives `Invalid time`. The conditions are tested in order, so `hours <= 5` is reached only when the hours are more than 2. *(½ input, ½ the invalid case, 2 the three charges in the right order, 1 the formula above 5 hours.)*

### Question 34

A store keeps its price list in a dictionary: `prices = {"shirt": 799, "jeans": 1499, "cap": 299, "socks": 149}`. Write a program that reads the items bought as one line of words (such as `shirt cap shoes cap`), prints each item with its price (or that it is not sold here), and prints the total. [4]

??? success "Show the answer"

    ```python
    prices = {"shirt": 799, "jeans": 1499, "cap": 299, "socks": 149}
    items = input("Items bought: ").split()
    total = 0
    for it in items:
        if it in prices:
            total = total + prices[it]
            print(it, prices[it])
        else:
            print(it, "is not sold here")
    print("Total: Rs", total)
    ```
    
    Checked with `shirt cap shoes cap`:
    
    ```output
    shirt 799
    cap 299
    shoes is not sold here
    cap 299
    Total: Rs 1397
    ```
    
    *(½ the input split into words, 1 the loop, 1 the `in` test with the two cases, 1 adding the price from the dictionary, ½ the total.)*

### Question 35

Answer each in one line (1 mark each). [4]

(i) Ishaan gets an SMS: "Your parcel is on hold. Pay Rs 25 at this link to release it." He has ordered nothing. What is this?  
(ii) For weeks, some classmates post mocking comments on Riya's photos and send her threatening messages. Name the crime, and say what she should do.  
(iii) A website lets people download a paid video game free, without its maker's permission. Which IPR does this violate?  
(iv) A shoe maker sells shoes with a logo that looks almost the same as a well-known brand's logo. What is this violation called?

??? success "Show the answer"

    (i) **Phishing** (by SMS): a fake message that pretends to come from a trusted sender, to steal money or card details.  
    (ii) **Cyber bullying**. She should not reply; keep screenshots, block and report the accounts, tell her parents or a teacher, and report it at cybercrime.gov.in or on 1930.  
    (iii) **Copyright** (it is software piracy: copying and sharing a work without its owner's permission).  
    (iv) **Trademark infringement**: using a mark so close to another's that buyers may be misled. *(1 mark each.)*

## Section E (2 × 5 = 10 marks)

### Question 36

(i) Write the Boolean expression for the output F of this circuit, and draw its truth table. *(3)*

![The circuit of question 36: gates numbered 1 to 4](../assets/images/model-papers/mp5-q36-circuit.png){ width=\"420\" }

(ii) Name the law in each: (a) A · (B + C) = A · B + A · C   (b) A + A · B = A *(2)* [5]

??? success "Show the answer"

    (i) Gate 1 is a NAND of A and B: (A · B)'. Gate 2 is a NOT of C: C'. Gate 3 is an AND of B and C': B · C'. Gate 4 is an OR of gates 1 and 3, so **F = (A · B)' + B · C'**. *(1)*
    
    | A | B | C | A · B | (A · B)' | C' | B · C' | F |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
    | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
    | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 |
    | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |
    | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
    | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 |
    | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
    | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
    
    F is 0 in one row only, A = 1, B = 1, C = 1: there (A · B)' is 0 and C' is 0. *(2: the eight rows in order and the middle columns 1, F 1.)*
    
    (ii) (a) The **distributive law** (AND over OR): A is handed out to each term inside the bracket. (b) The **absorption law**: the term A soaks up A · B, because when A is 1 the whole is 1, and when A is 0 so is A · B. *(1 each; both checked for all eight inputs.)*

### Question 37

Write a program that reads the prices of n items into a list, and then shows this menu again and again until the user chooses 5:

`1 Largest  2 Smallest  3 Mean  4 Search  5 Exit`

Choices 1 and 2 show the largest and the smallest price, found **without** `max()` or `min()`; 3 shows the mean, rounded to 2 places; 4 reads a price and shows its position, or `Not found`. [5]

??? success "Show the answer"

    ```python
    n = int(input("How many prices? "))
    L = []
    for i in range(n):
        L.append(int(input("Price: ")))
    while True:
        print("1 Largest  2 Smallest  3 Mean  4 Search  5 Exit")
        ch = int(input("Choice: "))
        if ch == 1:
            big = L[0]
            for x in L:
                if x > big:
                    big = x
            print("Largest:", big)
        elif ch == 2:
            small = L[0]
            for x in L:
                if x < small:
                    small = x
            print("Smallest:", small)
        elif ch == 3:
            total = 0
            for x in L:
                total = total + x
            print("Mean:", round(total / len(L), 2))
        elif ch == 4:
            p = int(input("Price to search: "))
            if p in L:
                print("Found at position", L.index(p))
            else:
                print("Not found")
        elif ch == 5:
            print("Goodbye")
            break
        else:
            print("Wrong choice")
    ```
    
    Checked with the prices 450, 1299, 799, 350 and the choices 1, 2, 3, 4 (with 799), 9 and 5 (the menu line, printed before each choice, is left out here):
    
    ```output
    Largest: 1299
    Smallest: 350
    Mean: 724.5
    Found at position 2
    Wrong choice
    Goodbye
    ```
    
    *(1 reading the list, 1 the menu loop with `break` at 5, 1 the largest and smallest by a loop, 1 the mean, 1 the search with both cases.)*

## The other papers

[Model paper 1: answers and marking points](paper-1-answers.md) · [Model paper 2](paper-2.md) · [Model paper 3](paper-3.md) · [Model paper 4](paper-4.md) · [Half-yearly paper 1](half-yearly-1.md) · [Half-yearly paper 2](half-yearly-2.md)
