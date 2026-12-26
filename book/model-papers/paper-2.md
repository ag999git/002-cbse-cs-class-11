# Model paper 2

*An annual paper in the Class XI pattern, with its answers. Try each question first, then open its answer. Every output, error message and possible output was made by running Python 3.12; every program was run on the test inputs given with it. For a timed practice, print the paper: [Model paper 2 as a PDF, with the answers at the end](../assets/model-papers/model-paper-2.pdf).*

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

Which of these lines does Python ignore completely when the program runs?

(a) `print("#1 seller")`  
(b) `# price before the discount`  
(c) `size = "M#2"`  
(d) `print(5)  # five items`

??? success "Show the answer"

    **(b).** A line that **begins** with `#` is a comment: Python skips all of it. In (a) and (c) the `#` is inside a string, so it is just a character; in (d) only the part after `#` is a comment, and `print(5)` still runs.

### Question 2

After which of these can `v` be changed in place, without making a new object?

(a) `v = (1, 2)`  
(b) `v = "12"`  
(c) `v = [1, 2]`  
(d) `v = 12`

??? success "Show the answer"

    **(c) `v = [1, 2]`.** A list is **mutable**: `v[0] = 5` changes the same list. A tuple, a string and an int are **immutable**: `v[0] = 5` on the tuple or the string gives a `TypeError`, and `v = v + 1` on the int makes a new object.

### Question 3

`code = "SUMMER26"`. What does `print(code[-6:-2])` show?

(a) `'MMER'`  
(b) `'MMER2'`  
(c) `'UMME'`  
(d) `'ER26'`

??? success "Show the answer"

    **(a) `MMER`.** Counting back from the end, position −6 is the first `M` and −2 is `2`; a slice stops **before** its end, so it gives positions −6 to −3: `M`, `M`, `E`, `R`.

### Question 4

What is the value of `n` after these lines run one after the other?

```python
n = 7
n += 3
n *= 2
n //= 3
```

(a) `20`  
(b) `6.67`  
(c) `6`  
(d) `10`

??? success "Show the answer"

    **(c) `6`.** `n += 3` makes 10, `n *= 2` makes 20, and `n //= 3` makes 20 // 3 = 6 (the whole quotient, not 6.67).

### Question 5

A program uses `mean([72, 85, 64])`. Which module must it import?

(a) `math`  
(b) `random`  
(c) `statistics`  
(d) `string`

??? success "Show the answer"

    **(c) `statistics`.** `mean()`, `median()` and `mode()` are in the `statistics` module: `import statistics` and then `statistics.mean(...)`, or `from statistics import mean`.

### Question 6

What is the output?

```python
L = [[1, 2, 3], ["S", "M"], [10, 20]]
print(L[2][1] - L[0][2])
```

(a) `-1`  
(b) `17`  
(c) `7`  
(d) Error

??? success "Show the answer"

    **(b) `17`.** `L[2]` is the third inner list `[10, 20]`, and its item 1 is 20; `L[0][2]` is item 2 of `[1, 2, 3]`, which is 3; 20 − 3 = 17.

### Question 7

What does `print(len((1, (2, 3), "ab", [4, 5, 6])))` show?

(a) `7`  
(b) `9`  
(c) `4`  
(d) `3`

??? success "Show the answer"

    **(c) `4`.** `len()` counts only the **outer** items: `1`, the tuple `(2, 3)`, the string `"ab"` and the list `[4, 5, 6]`. What is inside them is not counted.

### Question 8

Which of these is the largest?

(a) 1 GB  
(b) 1 PB  
(c) 1000 TB  
(d) 1024 MB

??? success "Show the answer"

    **(b) 1 PB.** 1 PB (petabyte) = 1024 TB, so it is larger than 1000 TB; 1024 MB is only 1 GB. The order: KB < MB < GB < TB < PB, each 1024 times the one before.

### Question 9

Which of these is system software?

(a) A spreadsheet  
(b) A printer's device driver  
(c) A photo editor  
(d) A web browser

??? success "Show the answer"

    **(b).** A device driver lets the operating system work with a device, so it is **system software**. A spreadsheet, a photo editor and a web browser are application software: each does a task for the user.

### Question 10

Which of these is **not** a valid octal number?

(a) (127)₈  
(b) (480)₈  
(c) (777)₈  
(d) (100)₈

??? success "Show the answer"

    **(b) (480)₈.** Octal is base 8, so its digits are only 0 to 7; `8` cannot appear (no digit can be equal to the base). (777)₈ is the largest three-digit octal number.

### Question 11

In a class group, Kabir disagrees with a classmate's post about a project. Which reply shows good netiquette?

(a) Reply in capital letters so that the point is seen  
(b) Reply politely and give the reason for your view  
(c) Post the same reply several times  
(d) Share his number in the group so that others can call him

??? success "Show the answer"

    **(b).** Be **respectful**: disagree with the idea, politely and with a reason, not with the person. Capital letters read as shouting, repeated posts are spam, and sharing someone's number without asking breaks his privacy.

### Question 12

Rohit copies three paragraphs from a website into his project report and hands it in as his own work, without naming the website. What has he done?

(a) Plagiarism  
(b) Trademark infringement  
(c) Hacking  
(d) Patent infringement

??? success "Show the answer"

    **(a) Plagiarism:** using someone else's words or ideas and presenting them as your own, without credit. Naming the website and putting the copied lines in quotation marks would have avoided it.

### Question 13

Neel gets an email that looks as if it comes from his shopping app. It asks him to "confirm his account" by typing his password on a page it links to. What is this?

(a) Phishing  
(b) Ransomware  
(c) Cyber bullying  
(d) Eavesdropping

??? success "Show the answer"

    **(a) Phishing:** a false message that pretends to come from a trusted company, to make someone give away a password or bank details. The real app never asks for a password by email.

### Question 14

Which of these lines has a syntax error?

(a) `print("Total")`  
(b) `x = 5 +`  
(c) `y = len("ab")`  
(d) `z = int("7")`

??? success "Show the answer"

    **(b) `x = 5 +`.** The `+` needs a value on its right; Python cannot read the line and stops before running anything: `SyntaxError: invalid syntax`. The other three are correct Python.

### Question 15

What is the output?

```python
d = {"M": 6, "S": 4, "XL": 1}
print(len(d), max(d), sorted(d))
```

(a) `3 XL ['M', 'S', 'XL']`  
(b) `3 6 [1, 4, 6]`  
(c) `3 M ['M', 'S', 'XL']`  
(d) `11 XL ['XL', 'S', 'M']`

??? success "Show the answer"

    **(a).** On a dictionary, `len()`, `max()` and `sorted()` work on the **keys**: 3 keys; the largest string is `'XL'` (`X` comes after `M` and `S`); `sorted()` gives the keys in a list, in order.

### Question 16

What does `print("art" in "smart", 5 in [15, 25])` show?

(a) `True False`  
(b) `True True`  
(c) `False False`  
(d) `False True`

??? success "Show the answer"

    **(a) `True False`.** On strings, `in` looks for a **part** of the string: `"art"` is inside `"smart"`. On a list, `in` looks for a whole **item**: 5 is not an item of `[15, 25]` (15 is).

### Question 17

After an injury to both hands, Zoya cannot use a keyboard or a mouse for some months. Which of these helps her most to keep writing her assignments?

(a) Voice typing (speech-to-text) software  
(b) A larger monitor  
(c) A printer  
(d) A webcam

??? success "Show the answer"

    **(a).** Voice typing turns what she says into text, and voice commands can open and save files, so she can work without her hands. Such **assistive technology** makes computers usable for people with a disability, for a while or for life.

### Question 18

What is the output?

```python
n = 1
while n < 30:
    n = n * 3
print(n)
```

(a) `27`  
(b) `81`  
(c) `30`  
(d) `243`

??? success "Show the answer"

    **(b) `81`.** `n` goes 1 → 3 → 9 → 27; 27 < 30 is still True, so it becomes 81; now 81 < 30 is False and the loop ends. The loop tests the condition **before** each turn, not after.

### Question 19

What is the output?

```python
x = 12
if x > 10:
    print("A")
if x > 5:
    print("B")
else:
    print("C")
```

(a) `A`  
(b) `A` and then `B`  
(c) `B`  
(d) `A` and then `C`

??? success "Show the answer"

    **(b).** These are **two separate** `if` statements: the first prints `A`; the second is tested on its own, 12 > 5 is True, so it prints `B`. The `else` belongs only to the second `if`. With `elif x > 5:` only `A` would be printed.

*For questions 20 and 21, choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

### Question 20

**Assertion (A):** After `a = [1, 2]`, `b = a` and `b.append(3)`, `print(a)` shows `[1, 2, 3]`.  
**Reason (R):** A list is mutable, so `append()` changes the one list that both names refer to.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: `b = a` gives the **same** list a second name, and `append()` changes that list in place, so `a` shows the change too. (`b = a.copy()` would make a separate list.)

### Question 21

**Assertion (A):** `d = {"S": 1, "S": 2}` makes the dictionary `{'S': 2}`.  
**Reason (R):** The keys of a dictionary are unique; a later value for the same key replaces the earlier one.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: a key can appear only once, so the second `"S": 2` replaces `"S": 1`, and Python gives no error.

## Section B (7 × 2 = 14 marks)

### Question 22

`s = "WINTER SALE"`. Give the output of: (a) `print(s[-4])` *(1)*   (b) `print(s.find("E"), s.count("E"))` *(1)* [2]

??? success "Show the answer"

    (a) **`S`**: position −4 counts four from the end: `E` −1, `L` −2, `A` −3, `S` −4. *(1)*
    
    (b) **`4 2`**: `find()` gives the position of the **first** `E` (W 0, I 1, N 2, T 3, E 4); `count()` counts every `E`: one in WINTER, one in SALE. *(1)*

### Question 23

Write an algorithm that reads a student's marks in three subjects, finds the average, and prints `Pass` if the average is 33 or more, else `Fail`. Dry-run it with a trace table for the marks 40, 25 and 30. [2]

??? success "Show the answer"

    **Algorithm.** 1 Start. 2 Input m1, m2, m3. 3 avg = (m1 + m2 + m3) ÷ 3. 4 If avg ≥ 33, print "Pass"; else print "Fail". 5 Stop. *(1)*
    
    **Dry run** *(1)*:
    
    | Step | m1 | m2 | m3 | avg | avg ≥ 33? | Output |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | 2 | 40 | 25 | 30 |  |  |  |
    | 3 |  |  |  | 31.67 |  |  |
    | 4 |  |  |  |  | No | Fail |
    
    (95 ÷ 3 = 31.67, so the student fails although one subject is above 33.)

### Question 24

Explain the operators `//` and `%` with an example of each. [2]

??? success "Show the answer"

    `//` is **floor division**: it divides and gives the whole quotient, rounded down: `23 // 4` is 5. *(1)*
    
    `%` is the **remainder** (modulus) operator: it gives what is left after the division: `23 % 4` is 3. *(1)*
    
    Together they split a number: 23 = 4 × 5 + 3. A common use: `n % 10` is the last digit of `n`, and `n // 10` is `n` without it.

### Question 24, OR

What is the output of this program? [2]

```python
import math
print(math.sqrt(81), math.pow(3, 2), math.fabs(-2.5))
```

??? success "Show the answer"

    **`9.0 9.0 2.5`**. `sqrt(81)` is 9.0 and `pow(3, 2)` is 9.0: both give back a `float`, even for whole numbers; `fabs(-2.5)` is the size of the number without its sign, 2.5. *(½ for each value, ½ for writing them as floats.)*

### Question 25

(a) Convert (2AF)₁₆ to decimal. *(1)*   (b) Convert (365)₈ to hexadecimal. *(1)* [2]

??? success "Show the answer"

    (a) 2 × 16² + 10 × 16 + 15 = 512 + 160 + 15 = **(687)₁₀** (A is 10, F is 15). *(1)*
    
    (b) Each octal digit as 3 bits: 3 → 011, 6 → 110, 5 → 101, so 011 110 101. Regroup in fours from the right: 1111 0101 → F, 5: **(F5)₁₆**. Check: 3 × 64 + 6 × 8 + 5 = 245 = 15 × 16 + 5. *(1)*

### Question 26

Give two differences between freeware and open-source software, with an example of each. [2]

??? success "Show the answer"

    | Basis of difference | Freeware | Open-source software |
    |---|---|---|
    | Source code | **Closed**: only its maker has it | **Open**: anyone may read it |
    | Changing and sharing | You may use it, but not change it, and often not share it | Anyone may change it and share the changed version, under its licence |
    | Example | A free PDF reader | Linux, Python, LibreOffice |
    
    *(½ mark for each of any two differences, ½ for each example.)* Both usually cost nothing; the difference is whether the code is open.

### Question 27

A cab app charges Rs 50 for every ride, Rs 14 for each kilometre and Rs 2 for each minute. Write a program that reads the distance (in km) and the time (in minutes) of a ride and prints the fare. [2]

??? success "Show the answer"

    ```python
    km = float(input("Distance (km): "))
    mins = int(input("Time (minutes): "))
    fare = 50 + 14 * km + 2 * mins
    print("Fare: Rs", fare)
    ```
    
    Checked: 10 km in 25 minutes gives `Fare: Rs 240.0`; 3.5 km in 12 minutes gives `Fare: Rs 123.0`. *(½ for the two inputs with `float()` and `int()`, 1 for the formula, ½ for the output.)*

### Question 27, OR

The foot of a ladder is 6 m from a wall and its top reaches 8 m up the wall. Write a program that reads these two distances and uses the `math` module to print the length of the ladder, rounded to 2 decimal places. [2]

??? success "Show the answer"

    ```python
    import math
    base = float(input("Foot of the ladder from the wall (m): "))
    height = float(input("Height it reaches (m): "))
    ladder = math.sqrt(base ** 2 + height ** 2)
    print("Length of the ladder:", round(ladder, 2), "m")
    ```
    
    The wall, the ground and the ladder make a right triangle, so the ladder is √(base² + height²). Checked: 6 and 8 give `Length of the ladder: 10.0 m`; 2 and 5 give 5.39 m. *(½ for `import math`, 1 for `sqrt` of the sum of the squares, ½ for `round(…, 2)` and the output.)*

### Question 28

What is the IT Act, and what is its main aim? [2]

??? success "Show the answer"

    The **Information Technology Act, 2000** is India's law on electronic records and cyber crime. *(1)* Its main aims: to give **legal recognition** to electronic records and digital signatures (so that online contracts, e-filing and e-governance are valid), and to define **cyber crimes** such as hacking, identity theft and publishing obscene material, with their **penalties**. *(1)*

### Question 28, OR

What is spam? Give two reasons why it is a problem. [2]

??? success "Show the answer"

    **Spam** is unwanted messages sent in bulk to many people, usually to advertise, by email, SMS or in apps. *(1)* It is a problem because *(any two, ½ each)*: it fills the inbox and hides real messages; it wastes time and data; many spam messages carry phishing links or malware; replying or clicking tells the sender the address is in use, which brings more spam.

## Section C (3 × 3 = 9 marks)

### Question 29

Write a program that reads n and prints the sum of the series 1 − 2 + 3 − 4 + … up to n terms (for n = 5: 1 − 2 + 3 − 4 + 5 = 3). [3]

??? success "Show the answer"

    ```python
    n = int(input("Enter n: "))
    total = 0
    for i in range(1, n + 1):
        if i % 2 == 1:
            total = total + i
        else:
            total = total - i
    print("Sum:", total)
    ```
    
    Checked: n = 5 gives `Sum: 3`; n = 6 gives `Sum: -3`; n = 1 gives `Sum: 1`. The odd terms are added and the even terms taken away. *(½ input, 1 the loop to n, 1 the odd and even test with the sign, ½ output.)*

### Question 29, OR

Write a program that prints the Fibonacci numbers that are less than 100, starting with 0 and 1, on one line. [3]

??? success "Show the answer"

    ```python
    a, b = 0, 1
    while a < 100:
        print(a, end=" ")
        a, b = b, a + b
    ```
    
    Output: `0 1 1 2 3 5 8 13 21 34 55 89`. Each number is the sum of the two before it; `a, b = b, a + b` moves both at once. The loop runs while the number is below 100, so a `while` loop is used (the count of numbers is not known in advance). *(1 the starting values, 1 the loop with its condition, 1 the next term and the output.)*

### Question 30

(a) What are active and passive digital footprints? Give an example of each. *(2)*   (b) What is an IP address? *(1)* [3]

??? success "Show the answer"

    (a) An **active** footprint is the data you share **on purpose**: a post, a comment, a form you fill in. An example: posting a photo of your new sneakers. *(1)* A **passive** footprint is the data collected **without your doing anything**: an example, a shopping site recording which products you looked at and for how long. *(1)*
    
    (b) An **IP address** is the number that identifies a device on a network, so that data can be sent to it, such as `192.0.2.15`. Every website you visit sees it, so it is part of your passive footprint. *(1)*

### Question 30, OR

(a) A company wants to use an open-source program inside its own product and sell the product without sharing its code. Under which kind of licence may it do this, a copyleft licence such as the GPL or a permissive one such as Apache? *(1)*   (b) A calculator app asks to see your location and your contacts. Should you allow it? Give a reason, and one more way to protect your personal data on a phone. *(2)* [3]

??? success "Show the answer"

    (a) A **permissive** licence such as **Apache**: it lets a changed version be closed, while the GPL requires every shared changed version to stay open, with its source code. *(1)*
    
    (b) **No**: a calculator needs neither, so the app may be collecting data to sell or misuse; give an app only the permissions its work needs. *(1)* One more way *(1)*: a screen lock and a strong, different password for each account with two-step verification; install apps only from the official app store; keep the phone updated.

### Question 31

What is the output of this program? [3]

```python
L = [5, 3, 8]
L.append([1, 2])
L.extend([4, 9])
L.insert(2, 7)
print(L)
print(len(L), L.index(8))
L.pop()
L.remove(3)
print(L)
```

??? success "Show the answer"

    ```output
    [5, 3, 7, 8, [1, 2], 4, 9]
    7 3
    [5, 7, 8, [1, 2], 4]
    ```
    
    `append()` adds its argument as **one** item (the whole list `[1, 2]`); `extend()` adds each item of its argument; `insert(2, 7)` puts 7 at position 2. There are then 7 items, and 8 is at position 3. `pop()` removes the last item (9), and `remove(3)` the first item equal to 3. *(1 mark for each line.)*

### Question 31, OR

What is the output of this program? [3]

```python
t = 10, 20, 30
a, b, c = t
a, c = c, a
print(a, b, c)
print(t)
x, y = "OK"
print(y, x)
```

??? success "Show the answer"

    ```output
    30 20 10
    (10, 20, 30)
    K O
    ```
    
    Line 1 **packs** three values into a tuple; line 2 **unpacks** it; `a, c = c, a` swaps `a` and `c` in one statement (the right side is packed first). The tuple `t` itself does not change. A string can be unpacked too: `x` gets `"O"` and `y` gets `"K"`. *(1 mark for each line.)*

## Section D (4 × 4 = 16 marks)

### Question 32

(i) Each of these three programs has one error. Name the kind of error in each (syntax, run-time or logical), say what Python does, and correct it. *(3)*

```python
qty = int("4")
print("Bill:", qty * 250
```
```python
stock = {"M": 6}
print(stock["L"])
```
```python
a, b = 80, 90
avg = a + b / 2
print("Average:", avg)
```

(ii) For which of the three does Python give no message at all, and how is such an error found? *(1)* [4]

??? success "Show the answer"

    (i) *(1 mark each: the kind with what Python does ½, the correction ½)*
    
    - Program 1: a **syntax error**: the bracket of `print(` is not closed, so Python cannot read the program and runs **none** of it (`SyntaxError`). Correct: `print("Bill:", qty * 250)`.
    - Program 2: a **run-time error**: the line is written correctly, but when it runs there is no key `"L"`, and Python stops with `KeyError: 'L'`. Correct: use a key that exists, `stock["M"]`, or test first with `if "L" in stock:`.
    - Program 3: a **logical error**: it runs and prints `Average: 125.0`, which is wrong, because `/` is worked out before `+`. Correct: `avg = (a + b) / 2`, which gives 85.0.
    
    (ii) Program 3: a logical error gives **no message**; it is found only by checking the output against an answer worked out by hand for a test input, and then tracing the program line by line. *(1)*

### Question 32, OR

(i) What is an infinite loop? Give an example, and say how it can be stopped. *(2)*  
(ii) Draw the flowchart of a `while` loop that prints the numbers 1 to 5. *(2)* [4]

??? success "Show the answer"

    (i) An **infinite loop** is a loop whose condition never becomes False, so it never ends. *(1)* Example: `n = 1` and then `while n > 0:` with `print(n)` in the body: `n` never changes. It is stopped by changing the loop variable in the body (here `n = n - 1`), or by a `break` when a goal is reached; a running one is stopped with **Ctrl + C**. *(1)*
    
    (ii) The flowchart, with its program: *(2: the decision with Yes and No, the arrow back to the decision, the right symbols.)*
    
    ```python
    i = 1
    while i <= 5:
        print(i)
        i = i + 1
    ```
    
    ![Flowchart: a while loop that prints 1 to 5](../assets/images/model-papers/mp2-q32-while-flowchart.png){ width="300" }

### Question 33

A store's app keeps the items of the day's orders as one line of words, such as `shirt jeans shirt cap jeans shirt`. Write a program that reads such a line, uses a dictionary to count how many times each item comes, prints each item with its count, and prints the item that comes most often. [4]

??? success "Show the answer"

    ```python
    items = input("Enter the items: ").split()
    count = {}
    for w in items:
        if w in count:
            count[w] = count[w] + 1
        else:
            count[w] = 1
    for w in count:
        print(w, count[w])
    best = ""
    for w in count:
        if best == "" or count[w] > count[best]:
            best = w
    print("Most often:", best)
    ```
    
    Checked with `shirt jeans shirt cap jeans shirt`:
    
    ```output
    shirt 3
    jeans 2
    cap 1
    Most often: shirt
    ```
    
    *(½ the input split into words, 1½ the counting with `in` and the two branches, 1 printing each item, 1 finding the item with the largest count.)* `max(count, key=count.get)` would also find it, but a loop is what the syllabus expects.

### Question 34

Write a program that reads n shirt sizes (such as `M`, `L`, `XL`) into a list, then reads a size and prints the position where it first comes and how many times it comes, or that it is not found. Do not use `index()` or `count()`. [4]

??? success "Show the answer"

    ```python
    n = int(input("How many sizes? "))
    sizes = []
    for i in range(n):
        sizes.append(input("Size: "))
    s = input("Size to search: ")
    pos = -1
    times = 0
    for i in range(len(sizes)):
        if sizes[i] == s:
            times = times + 1
            if pos == -1:
                pos = i
    if pos == -1:
        print(s, "not found")
    else:
        print(s, "first at position", pos, "and comes", times, "times")
    ```
    
    Checked: the sizes M, L, S, L, XL and the search L give `L first at position 1 and comes 2 times`; S, M, L and the search XXL give `XXL not found`. *(1 reading the list, 1½ the linear search for the first position, 1 the count, ½ the output.)*

### Question 35

Answer each in one line (1 mark each). [4]

(i) Aarav's computer copies itself to every pen drive put into it. Which malware is this likely to be?  
(ii) A free game app secretly records what Diya types, including her passwords. Name this kind of malware.  
(iii) Kunal's wrists hurt after long hours of typing. Give one change that would help.  
(iv) Name one health problem caused by sitting with a bent back for long hours at a computer.

??? success "Show the answer"

    (i) A **worm** (or a virus): it spreads by copying itself to other drives and computers. (A worm spreads on its own; a virus attaches to files.)  
    (ii) **Spyware** (a keylogger): it secretly watches and sends what the user does.  
    (iii) Keep the wrists **straight and level** with the keyboard, the elbows near the body, and take short breaks (a wrist rest helps).  
    (iv) **Backache** (pain in the back, neck and shoulders); sitting upright with the back supported prevents it. *(1 mark each.)*

## Section E (2 × 5 = 10 marks)

### Question 36

Write a program that reads the prices of n items into a tuple `T` (as whole numbers) and then:

(a) shows the highest and the lowest price; *(1)*  
(b) reads a price and shows its position in `T`, or `Not found`; *(2)*  
(c) uses the `statistics` module to show the mean, the median and the mode of the prices. *(2)* [5]

??? success "Show the answer"

    ```python
    import statistics
    n = int(input("How many prices? "))
    T = ()
    for i in range(n):
        T = T + (int(input("Price: ")),)
    print("Highest:", max(T), "Lowest:", min(T))
    p = int(input("Price to search: "))
    if p in T:
        print("Found at position", T.index(p))
    else:
        print("Not found")
    print("Mean:", statistics.mean(T))
    print("Median:", statistics.median(T))
    print("Mode:", statistics.mode(T))
    ```
    
    Checked with 799, 1299, 499, 799, 2499, 999 and the search 499:
    
    ```output
    Highest: 2499 Lowest: 499
    Found at position 2
    Mean: 1149
    Median: 899.0
    Mode: 799
    ```
    
    The median of six prices is the mean of the middle two (799 and 999), so it is 899.0; the mode is the price that comes most often, 799. With 100, 200, 300 and the search 150 the program prints `Not found`. *(a: 1; b: 1 the `in` test, 1 the position and the other case; c: 2, with `import statistics`.)*

### Question 37

(i) Draw the truth table of F = A · B + B' · C. *(3)*  
(ii) Name the law (A · B) · C = A · (B · C), and prove it with a truth table. *(2)* [5]

??? success "Show the answer"

    (i)
    
    | A | B | C | A · B | B' | B' · C | F |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
    | 0 | 0 | 1 | 0 | 1 | 1 | 1 |
    | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
    | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
    | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
    | 1 | 0 | 1 | 0 | 1 | 1 | 1 |
    | 1 | 1 | 0 | 1 | 0 | 0 | 1 |
    | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
    
    F is 1 in four rows: when A and B are both 1, or when B is 0 and C is 1. *(1 for the eight input rows in order, 1 for the middle columns, 1 for F.)*
    
    (ii) The **associative law** (for AND): the inputs may be grouped either way. *(1)*
    
    | A | B | C | A · B | (A · B) · C | B · C | A · (B · C) |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
    | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
    | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
    | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
    | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
    | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
    | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
    | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
    
    The columns (A · B) · C and A · (B · C) are the same in all eight rows (1 only when all three inputs are 1), so the law holds. *(1)*

## The other papers

[Model paper 1: answers and marking points](paper-1-answers.md) · [Model paper 3](paper-3.md) · [Model paper 4](paper-4.md) · [Model paper 5](paper-5.md) · [Half-yearly paper 1](half-yearly-1.md) · [Half-yearly paper 2](half-yearly-2.md)
