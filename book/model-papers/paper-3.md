# Model paper 3

*An annual paper in the Class XI pattern, with its answers. Try each question first, then open its answer. Every output, error message and possible output was made by running Python 3.12; every program was run on the test inputs given with it. For a timed practice, print the paper: [Model paper 3 as a PDF, with the answers at the end](../assets/model-papers/model-paper-3.pdf).*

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

In the statement `total = price * 2`, what kind of token is `*`?

(a) A keyword  
(b) An identifier  
(c) A literal  
(d) An operator

??? success "Show the answer"

    **(d) An operator.** `*` acts on the values `price` and `2`. In the same line, `total` and `price` are identifiers, `2` is a literal, and `=` is the assignment operator.

### Question 2

What are the data types of `7`, `7.0`, `"7"` and `True`, in that order?

(a) `int`, `int`, `str`, `bool`  
(b) `int`, `float`, `str`, `bool`  
(c) `int`, `float`, `int`, `str`  
(d) `float`, `float`, `str`, `int`

??? success "Show the answer"

    **(b).** `7` is a whole number (`int`); `7.0` has a decimal point (`float`); `"7"` is in quotes (`str`); `True` is a Boolean value (`bool`), not a string.

### Question 3

`s = "cap"`. Which of these statements gives an error?

(a) `s = s.replace("c", "C")`  
(b) `s += "s"`  
(c) `del s[0]`  
(d) `t = s * 2`

??? success "Show the answer"

    **(c) `del s[0]`**: a string is **immutable**, so a character cannot be deleted from it (`TypeError: 'str' object doesn't support item deletion`). The other three do not change `s`: each makes a **new** string (and the first two then tie the name `s` to it).

### Question 4

In `a + b * c ** 2`, which operator is worked out first?

(a) `+`  
(b) `*`  
(c) `**`  
(d) They are worked out from left to right

??? success "Show the answer"

    **(c) `**`.** It has the highest precedence of the three, then `*`, then `+`: with a, b, c = 2, 3, 4 the value is 2 + 3 × 16 = 50.

### Question 5

After `from math import sqrt`, which call works?

(a) `math.sqrt(16)`  
(b) `sqrt(16)`  
(c) `math(sqrt(16))`  
(d) `import.sqrt(16)`

??? success "Show the answer"

    **(b) `sqrt(16)`**, which gives 4.0. `from math import sqrt` brings only the name `sqrt` into the program, not the name `math`, so `math.sqrt(16)` gives `NameError: name 'math' is not defined`. (After `import math`, it is the other way round.)

### Question 6

`L = [3, 6, 9, 12, 15, 18, 21]`. What does `print(L[1:6:2])` show?

(a) `[6, 12, 18, 21]`  
(b) `[6, 12, 18]`  
(c) `[6, 9, 12, 15, 18]`  
(d) `[3, 9, 15]`

??? success "Show the answer"

    **(b) `[6, 12, 18]`.** Start at position 1 (6), take every second item, and stop **before** position 6: positions 1, 3 and 5.

### Question 7

`t = (2, 4, 6)`. Which statement gives an error?

(a) `x = t[1]`  
(b) `u = t + (8,)`  
(c) `t[0] = 1`  
(d) `n = t.count(4)`

??? success "Show the answer"

    **(c) `t[0] = 1`**: a tuple is **immutable**, so an item cannot be replaced (`TypeError: 'tuple' object does not support item assignment`). Reading an item, joining to make a new tuple and `count()` do not change `t`.

### Question 8

Which statement about compilers and interpreters is true?

(a) A compiler runs the program one line at a time  
(b) An interpreter stops at the first error it meets  
(c) An interpreter makes an executable file to run later  
(d) A compiler cannot find syntax errors

??? success "Show the answer"

    **(b).** An interpreter translates and runs **one statement at a time**, so it stops at the first error. A compiler translates the **whole program first**, lists all the errors it finds, and makes an executable file that runs later (that is (a) and (c) turned round).

### Question 9

Which memory keeps its contents when the power is off, and holds the instructions a computer runs first when it is switched on?

(a) RAM  
(b) ROM  
(c) Cache  
(d) Registers

??? success "Show the answer"

    **(b) ROM.** ROM (read-only memory) is **non-volatile**: it keeps the start-up (boot) instructions without power. RAM, cache and registers are volatile.

### Question 10

How many bits does ISCII use for each character?

(a) 7  
(b) 8  
(c) 16  
(d) 32

??? success "Show the answer"

    **(b) 8.** ISCII (Indian Script Code for Information Interchange) is an 8-bit code: its first 128 codes are the same as ASCII, and the other 128 hold the letters of Indian scripts.

### Question 11

A person posts insulting comments under other people's posts only to upset them and start arguments. What is such a person called?

(a) A netizen  
(b) A cyber troll  
(c) A blogger  
(d) A moderator

??? success "Show the answer"

    **(b) A cyber troll.** A **netizen** is any citizen of the net, a person who uses the internet; a responsible netizen follows netiquette. The best answer to a troll is not to reply, and to report and block.

### Question 12

Under which licence must every changed version of a program that is shared also be shared under the same licence, with its source code?

(a) Apache licence  
(b) GNU GPL  
(c) Freeware licence  
(d) A trial licence

??? success "Show the answer"

    **(b) GNU GPL.** The GPL is a **copyleft** licence: the freedoms pass on to the next user. The Apache licence is **permissive**: a changed version may even be closed. Freeware and trial software give no source code at all.

### Question 13

Tanya sends messages over an open café Wi-Fi. Another person on the same network secretly reads them as they travel. What is this?

(a) Eavesdropping  
(b) Phishing  
(c) Ransomware  
(d) Spamming

??? success "Show the answer"

    **(a) Eavesdropping:** secretly listening to, or reading, data while it travels over a network. An encrypted connection (`https`, a trusted VPN) keeps it from being read.

### Question 14

A program stops when its second line runs, with the message `NameError: name 'totl' is not defined`. Which kind of error is this?

(a) A syntax error  
(b) A run-time error  
(c) A logical error  
(d) Not an error

??? success "Show the answer"

    **(b) A run-time error.** Python read the whole program and started running it (so it is not a syntax error); it stopped only when the line using the misspelt name `totl` ran. (Python 3.12 adds the hint "Did you mean: 'total'?".)

### Question 15

`d = {"a": 1, "b": 2, "c": 3}`. What does `print(d.pop("b"), d.popitem())` show?

(a) `b ('c', 3)`  
(b) `2 ('c', 3)`  
(c) `2 ('a', 1)`  
(d) `2 3`

??? success "Show the answer"

    **(b).** `pop("b")` removes the key `"b"` and gives back its **value**, 2. `popitem()` removes the **last** pair put in and gives it back as a tuple: `('c', 3)`.

### Question 16

What is the output?

```python
for n in range(1, 10):
    if n % 4 == 0:
        break
    print(n, end=" ")
```

(a) `1 2 3`  
(b) `1 2 3 4`  
(c) `1 2 3 5 6 7 9`  
(d) `4 8`

??? success "Show the answer"

    **(a) `1 2 3`.** When `n` is 4, `n % 4 == 0` is True and `break` ends the whole loop at once, before 4 is printed. (`continue` in its place would skip only 4 and 8.)

### Question 17

Which is the right way to place a computer screen?

(a) The top of the screen at or a little below eye level  
(b) The screen well above the eyes, so that you look up  
(c) The keyboard on the lap  
(d) Leaning forward, close to the screen

??? success "Show the answer"

    **(a).** With the top of the screen at or a little below eye level, and about an arm's length away, the neck stays straight and the eyes look slightly down: less neck pain and eye strain.

### Question 18

`x = input("Enter: ")` and the user types `4`. What does `print(x * 2)` show?

(a) `8`  
(b) `44`  
(c) `4 4`  
(d) An error

??? success "Show the answer"

    **(b) `44`.** `input()` always gives back a **string**, here `'4'`, and `*` repeats a string. `int(x) * 2` would give 8.

### Question 19

Which statement does nothing, and is used where Python needs a statement but nothing is to be done yet (for example, an empty `if` block)?

(a) `break`  
(b) `continue`  
(c) `pass`  
(d) `None`

??? success "Show the answer"

    **(c) `pass`.** Without a statement in the block, Python gives an `IndentationError`; `pass` fills the place. `break` and `continue` change the flow of a loop, and `None` is a value, not a statement.

*For questions 20 and 21, choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

### Question 20

**Assertion (A):** This loop runs only three times, although its body sets `i` back to 0: `for i in range(3):` with `print(i)` and then `i = 0` in its body.  
**Reason (R):** A `for` loop takes its next value from `range()` at the start of every turn, so a change to `i` inside the body does not change the turns.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: it prints 0, 1 and 2 and stops. A `while i < 3:` loop that set `i = 0` in its body would never end (an **infinite loop**), because a `while` loop tests the variable itself.

### Question 21

**Assertion (A):** After `L = [5, 2, 8, 2]` and `L.remove(2)`, `L` is `[5, 8, 2]`.  
**Reason (R):** `remove()` deletes the item at the position given in its brackets.

??? success "Show the answer"

    **(c).** A is true: `remove(2)` deletes the first item whose **value** is 2. R is false: `remove()` takes a value; `pop(2)` or `del L[2]` would delete by **position** (the item 8).

## Section B (7 × 2 = 14 marks)

### Question 22

`t = (4, 1, 4, 7, 4)`. Give the output of: (a) `print(t.count(4), t.index(7))` *(1)*   (b) `print(sorted(t), t)` *(1)* [2]

??? success "Show the answer"

    (a) **`3 3`**: 4 comes three times; 7 is at position 3. *(1)*
    
    (b) **`[1, 4, 4, 4, 7] (4, 1, 4, 7, 4)`**: `sorted()` gives a new **list** in order; the tuple `t` itself does not change. *(1)*

### Question 23

What is decomposition? Decompose a music-streaming app into at least four smaller problems, and give one reason why decomposition helps. [2]

??? success "Show the answer"

    **Decomposition** is breaking a big problem into smaller parts that can be solved one by one and then joined. *(½)*
    
    A music-streaming app *(1 for any four parts)*: signing up and logging in; searching for songs and artists; playing a song (play, pause, skip, volume); making and saving playlists; payments for a plan; suggesting songs from what the user has heard.
    
    Why it helps *(½)*: each part is simpler, can be built and tested on its own, at the same time, by different teams.

### Question 24

Name three kinds of operators in Python, and give one example of each. [2]

??? success "Show the answer"

    *(Any three, with an example each; ½ mark each, and ½ for using them correctly.)*
    
    - **Arithmetic**: work out numbers: `+`, `-`, `*`, `/`, `//`, `%`, `**`, as in `7 + 2`, which is 9.
    - **Relational** (comparison): compare two values and give True or False: `==`, `!=`, `<`, `>`, `<=`, `>=`, as in `7 > 2`, which is True.
    - **Logical**: join conditions: `and`, `or`, `not`, as in `7 > 2 and 2 > 7`, which is False.
    - **Assignment**: `=` and the augmented `+=`, `-=` …, as in `n += 1`.

### Question 24, OR

A 2500 KB file is uploaded in parts of 1024 KB each. Explain which function of the `math` module gives the number of parts needed, and which gives the number of full parts, with the value each gives. [2]

??? success "Show the answer"

    *(1 mark each: the function and why ½, the value ½.)*
    
    - `math.ceil(2500 / 1024)` is **3**: `ceil()` goes **up** to the next whole number, and the last, part-filled piece still needs a part of its own (2500 / 1024 is about 2.44).
    - `math.floor(2500 / 1024)` is **2**: `floor()` goes **down**, so it counts only the parts that are completely full (the same as `2500 // 1024`).

### Question 25

(a) Add the binary numbers 10110 and 1101. *(1)*   (b) Write the ASCII codes of the letters of `Cab`. *(1)* [2]

??? success "Show the answer"

    (a) Column by column from the right, with carries: **100011**. Check: 10110 is 22, 1101 is 13, and 22 + 13 = 35 = 100011. *(1)*
    
    (b) **67 97 98**: `C` is 67 (A is 65), `a` is 97 and `b` is 98 (small letters start at 97). *(1)*

### Question 26

Ananya's project report uses a photograph from a website.

(a) She gives no credit and says she took it herself. *(1)*   (b) She names the photographer, but the website says the photo may not be used without permission, and she did not ask. *(1)*

Name what she has done wrong in each case. [2]

??? success "Show the answer"

    (a) **Plagiarism**: presenting someone else's work as her own, without credit. *(1)*
    
    (b) **Copyright infringement**: using a protected work **without the owner's permission**; giving credit does not make it allowed. *(1)* (She could ask for permission, or use a photo with a Creative Commons licence and credit it as the licence asks.)

### Question 27

Rewrite this code after removing all the errors. Underline each correction. [2]

```python
temp = float(input("Temperature: ")
If temp > 37.5:
    print("Fever")
elif temp => 36:
    print("Normal")
```

??? success "Show the answer"

    ```python
    temp = float(input("Temperature: "))
    if temp > 37.5:
        print("Fever")
    elif temp >= 36:
        print("Normal")
    ```
    
    The three corrections: the closing bracket of `float(input(...))`; `if` in small letters (Python is case-sensitive: `If` is not a keyword); `>=` for `=>`. *(½ each, and ½ for a program that then runs.)* Checked: 38.2 → Fever; 36.6 → Normal; 35 → nothing is printed.

### Question 27, OR

`w = "MONSOON"`. What does `print(w[1:4], w[-3:], w[::2], w[::-1])` show? [2]

??? success "Show the answer"

    **`ONS OON MNON NOOSNOM`** *(½ for each slice)*: `w[1:4]` is positions 1 to 3; `w[-3:]` the last three; `w[::2]` every second character from the start (positions 0, 2, 4, 6); `w[::-1]` the whole string backwards.

### Question 28

Give two ways in which a computer virus spreads, and two signs that a computer may have one. [2]

??? success "Show the answer"

    Ways it spreads *(any two, ½ each)*: opening an infected email attachment; a program or game downloaded from an unknown site; an infected pen drive; a link in a message that downloads a file.
    
    Signs *(any two, ½ each)*: the computer becomes very slow; files change, disappear or will not open; programs open or close by themselves; strange messages or pop-ups appear; the antivirus is turned off without your doing it.

### Question 28, OR

Give two safe habits to follow when you use a free public Wi-Fi network at a station or a café. [2]

??? success "Show the answer"

    *(Any two, 1 each.)* Do not log in to a bank or open payment apps on it (or use mobile data for them); open only sites with `https` (the lock in the address bar); turn off file sharing and automatic joining of open networks; forget the network after use; use a trusted VPN if one is needed. Anyone on the same open network may try to read what is sent (eavesdropping).

## Section C (3 × 3 = 9 marks)

### Question 29

Rewrite this program with a `for` loop, so that it gives the same output, and give the output. [3]

```python
count = 0
n = 1
while n <= 20:
    if n % 3 == 0:
        count = count + 1
    n = n + 1
print(count)
```

??? success "Show the answer"

    ```python
    count = 0
    for n in range(1, 21):
        if n % 3 == 0:
            count = count + 1
    print(count)
    ```
    
    Output: **6**: the multiples of 3 from 1 to 20 are 3, 6, 9, 12, 15 and 18. `range(1, 21)` gives the values 1 to 20, so the lines `n = 1` and `n = n + 1` are not needed. *(2 for the `for` loop with the right `range()`, 1 for the output.)*

### Question 29, OR

What is the output of this program? [3]

```python
for i in range(1, 4):
    for j in range(i, 4):
        print(i * j, end=" ")
    print()
```

??? success "Show the answer"

    ```output
    1 2 3
    4 6
    9
    ```
    
    The inner loop starts at `i` each time: for `i` = 1, `j` is 1, 2, 3 (products 1 2 3); for `i` = 2, `j` is 2, 3 (4 6); for `i` = 3, only `j` = 3 (9). `print()` ends each row. *(1 mark for each row.)*

### Question 30

Ritu looks at running shoes on a shopping website. Later, on a news website, she sees advertisements for the same shoes.

(a) What is a cookie? *(1)*   (b) How did the news website's advertisements know what she had looked at? *(2)* [3]

??? success "Show the answer"

    (a) A **cookie** is a small file that a website keeps in the browser, so that it can recognise the same browser on the next visit (a cart or a login stays). *(1)*
    
    (b) An advertising company whose advertisements appear on both websites keeps its own **third-party cookie** in her browser. When the shopping page opened, its advertisement box sent that cookie back with what she was looking at; when the news page opened, the same cookie was sent again, so the company knew it was the same browser and showed the shoes. *(2)* She can block third-party cookies in the browser's settings.

### Question 30, OR

Give one example of something that is protected by each of these: a copyright, a patent and a trademark. [3]

??? success "Show the answer"

    *(1 mark each.)*
    
    - **Copyright**: a creative work such as a song, a novel, a film, a photograph or a computer program's code.
    - **Patent**: a new invention, such as a new kind of battery or a new way of purifying water.
    - **Trademark**: a brand's name, logo or slogan, such as the logo of a clothing brand that tells its products from others'.

### Question 31

What is the output of this program? [3]

```python
s = "  Linen Shirt-XL  "
t = s.strip()
print(t.lower(), t.isalpha())
print(t.split("-"))
print(t.replace("Shirt", "Kurta").upper())
```

??? success "Show the answer"

    ```output
    linen shirt-xl False
    ['Linen Shirt', 'XL']
    LINEN KURTA-XL
    ```
    
    `strip()` takes away the spaces at both ends; `lower()` makes every letter small; `isalpha()` is False, because the string has a space and a `-` as well as letters. `split("-")` cuts at the `-` and gives a list of the parts. `replace()` and `upper()` each make a new string. *(1 mark for each line.)*

### Question 31, OR

What is the output of this program? Explain why `a` changes but `s` does not. [3]

```python
a = [1, 2, 3]
b = a
b[0] = 10
s = "abc"
t = s
t = t + "d"
print(a, b)
print(s, t)
```

??? success "Show the answer"

    ```output
    [10, 2, 3] [10, 2, 3]
    abc abcd
    ```
    
    `b = a` gives the **same list** a second name, and a list is mutable: `b[0] = 10` changes that one list, so `a` shows it too. A string is immutable: `t + "d"` makes a **new** string, and `t` is tied to it, while `s` still refers to `"abc"`. *(1 for each line, 1 for the reason.)*

## Section D (4 × 4 = 16 marks)

### Question 32

(i) What is the output of this program? Explain each line. *(2)*

```python
L = [30, 10, 20]
print(sorted(L), L)
print(L.sort(), L)
```

(ii) What is the output of this program? *(2)* [4]

```python
items = "cap,belt,sock".split(",")
print(items, len(items))
print(" + ".join(items))
```

??? success "Show the answer"

    (i)
    
    ```output
    [10, 20, 30] [30, 10, 20]
    None [10, 20, 30]
    ```
    
    `sorted(L)` gives back a **new** sorted list and leaves `L` as it was. `L.sort()` puts `L` itself in order and gives back `None`; because the arguments of `print()` are worked out first, the second `L` is already sorted. *(1 mark for each line with its reason.)*
    
    (ii)
    
    ```output
    ['cap', 'belt', 'sock'] 3
    cap + belt + sock
    ```
    
    `split(",")` cuts the string at each comma and gives a list of 3 strings; `join()` puts them back into one string with `" + "` between them. *(1 mark for each line.)*

### Question 32, OR

A cinema's app prints the price of a ticket from the viewer's age: below 3, `Free`; from 3 to 12, `Rs 150`; 60 or more, `Rs 180`; everyone else, `Rs 250`. Write the program. [4]

??? success "Show the answer"

    ```python
    age = int(input("Age: "))
    if age < 3:
        print("Free")
    elif age <= 12:
        print("Rs 150")
    elif age >= 60:
        print("Rs 180")
    else:
        print("Rs 250")
    ```
    
    Checked: 2 → Free; 3 and 12 → Rs 150; 13 and 59 → Rs 250; 60 and 75 → Rs 180. *(½ input as `int`, 2½ for the three conditions with the right boundaries, 1 for the `else`.)* The test `age >= 60` must come before the `else`; the order of the `elif`s matters only where the ranges overlap.

### Question 33

(a) Write a program that reads n numbers into a tuple and prints the largest and the smallest of them, without using `max()` or `min()`. *(2)*  
(b) A delivery app stores a shop's location as `loc = (28.61, 77.21)`. Give two reasons why a tuple suits it better than a list. *(2)* [4]

??? success "Show the answer"

    (a)
    
    ```python
    n = int(input("How many numbers? "))
    T = ()
    for i in range(n):
        T = T + (int(input("Number: ")),)
    big = T[0]
    small = T[0]
    for x in T:
        if x > big:
            big = x
        if x < small:
            small = x
    print("Largest:", big, "Smallest:", small)
    ```
    
    Checked: 42, −7, 19, 88, 0 gives `Largest: 88 Smallest: -7`; one number, 5, gives 5 for both. Both start at the **first item**, not at 0, so that negative numbers work. *(½ the tuple, 1 the comparisons, ½ output.)*
    
    (b) *(Any two, 1 mark each.)* A tuple is **immutable**, so the two values cannot be changed or reordered by mistake (a latitude and a longitude belong together, in that order); it is a fixed **record** of two values that can be unpacked, `lat, lon = loc`; it takes less memory and is a little faster than a list; and, unlike a list, it can be a **key** of a dictionary (for example, shop names stored by location).

### Question 34

Write a program that reads two numbers and prints all the prime numbers from the first to the second (for 10 and 30: `11 13 17 19 23 29`). [4]

??? success "Show the answer"

    ```python
    a = int(input("From: "))
    b = int(input("To: "))
    for n in range(a, b + 1):
        if n < 2:
            continue
        prime = True
        for d in range(2, n):
            if n % d == 0:
                prime = False
                break
        if prime:
            print(n, end=" ")
    ```
    
    Checked: 10 to 30 gives `11 13 17 19 23 29`; 1 to 10 gives `2 3 5 7` (1 is not prime, so numbers below 2 are skipped). The inner loop looks for a divisor from 2 to n − 1 and stops at the first one with `break`. *(½ the inputs, 1 the outer loop, 1½ the inner test for a divisor, 1 printing only the primes.)* Testing divisors only up to the square root of n is faster, and also correct.

### Question 35

Answer each in one line (1 mark each). [4]

(i) A fitness app asks for Naina's date of birth, home address and contacts only to count her steps. Which principle of data protection does it break?  
(ii) True or false: a strong password alone keeps an account safe even if the same password is used on every site.  
(iii) Give one way a school can make computer classes equally welcoming to girls and boys.  
(iv) Give one change that makes a website easier to use for a student who is colour-blind.

??? success "Show the answer"

    (i) Collect **only the data that is needed** for the purpose (data minimisation): step counting needs none of these.  
    (ii) **False**: if one site leaks it, every account with the same password is open; use a different password for each.  
    (iii) Mixed teams with every role (coding, design, testing) open to all, and examples and role models of both girls and boys.  
    (iv) Never show meaning by colour alone: add words, symbols or patterns to the colours (and good contrast). *(1 mark each.)*

## Section E (2 × 5 = 10 marks)

### Question 36

A clothing store keeps each staff member's sales of the week in a dictionary, with the name as the key. Write a program that:

(a) reads the names and sales of n staff members into the dictionary; *(2)*  
(b) reads a target and prints the name and sales of every member whose sales are above it; *(1½)*  
(c) reads a name and, if it is in the dictionary, reads and stores the member's new sales, else prints `No such member`; then prints the dictionary. *(1½)* [5]

??? success "Show the answer"

    ```python
    staff = {}
    n = int(input("How many staff? "))
    for i in range(n):
        name = input("Name: ")
        sales = int(input("Sales: "))
        staff[name] = sales
    t = int(input("Target: "))
    print("Above the target:")
    for name in staff:
        if staff[name] > t:
            print(name, staff[name])
    name = input("Name to update: ")
    if name in staff:
        staff[name] = int(input("New sales: "))
    else:
        print("No such member")
    print(staff)
    ```
    
    Checked with Alice 52, Bob 38, Carol 61, the target 50 and the update Bob 45:
    
    ```output
    Above the target:
    Alice 52
    Carol 61
    {'Alice': 52, 'Bob': 45, 'Carol': 61}
    ```
    
    With the name Dave, the program prints `No such member` and the dictionary unchanged. Assigning to a key that exists **replaces** its value. *(a: ½ input of n, 1 the loop, ½ storing; b: 1½; c: 1 the `in` test and update, ½ the other case and output.)*

### Question 37

(i) Name the gate that has this truth table. *(1)*

| A | B | Output |
|:-:|:-:|:-:|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 0 |

(ii) A store's back room has two doors, A and B (1 when open). A buzzer must sound when exactly one door is open, not when both are open or both are shut. Which gate gives this? Write its expression and its truth table, and draw its symbol. *(2)*  
(iii) Show how an AND gate can be made from NAND gates only, and write the expression at each output. *(2)* [5]

??? success "Show the answer"

    (i) **NOR**: the output is 1 only when both inputs are 0 (the opposite of OR). *(1)*
    
    (ii) The **XOR** gate: its output is 1 when the inputs are **different**. Expression: A ⊕ B = A' · B + A · B'. *(½ gate, ½ expression and symbol, 1 table.)*
    
    ![The XOR gate](../assets/images/model-papers/mp3-q37-xor.png){ width="260" }
    
    | A | B | A ⊕ B |
    |:-:|:-:|:-:|
    | 0 | 0 | 0 |
    | 0 | 1 | 1 |
    | 1 | 0 | 1 |
    | 1 | 1 | 0 |
    
    (iii) The first NAND gate gives (A · B)'; the second has both its inputs joined, so it works as a NOT gate and gives ((A · B)')' = A · B. *(1 for the circuit, 1 for the two expressions.)* This is one reason NAND is called a **universal gate**: NOT, AND and OR can all be made from it.
    
    ![AND made from two NAND gates](../assets/images/model-papers/mp3-q37-nand-and.png){ width="420" }

## The other papers

[Model paper 1: answers and marking points](paper-1-answers.md) · [Model paper 2](paper-2.md) · [Model paper 4](paper-4.md) · [Model paper 5](paper-5.md) · [Half-yearly paper 1](half-yearly-1.md) · [Half-yearly paper 2](half-yearly-2.md)
