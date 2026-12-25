# Half-yearly paper 1 (Chapters 1–11)

*A half-yearly paper on Chapters 1–11 of this book, in the Class XI pattern, with its answers. Try each question first, then open its answer. Every output, error message and possible output was made by running Python 3.12; every program was run on the test inputs given with it. For a timed practice, print the paper: [Half-yearly paper 1 as a PDF, with the answers at the end](../assets/model-papers/half-yearly-paper-1.pdf).*

The marks in brackets in each answer show how an examiner usually divides the question's marks. Any correct program gets full marks, even if it differs from the one here.

**Computer Science (083), Class XI.** Half-yearly examination: Chapters 1–11 of this book. Time allowed: 3 hours. Maximum marks: 70.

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

Which of these is a valid identifier in Python?

(a) `total_2`  
(b) `2total`  
(c) `total-2`  
(d) `for`

??? success "Show the answer"

    **(a) `total_2`.** An identifier may have letters, digits and `_`, but may not begin with a digit (`2total`), may not have other symbols such as `-` (`total-2` is read as `total` minus 2), and may not be a keyword (`for`).

### Question 2

Which of these is an output device?

(a) Barcode reader  
(b) Projector  
(c) Touchpad  
(d) Joystick

??? success "Show the answer"

    **(b) Projector.** It shows the computer's output as a large picture on a screen or a wall. A barcode reader, a touchpad and a joystick send data **into** the computer: they are input devices.

### Question 3

A user types `25` when `input()` asks. What is the type of the value `input()` gives back?

(a) `int`  
(b) `float`  
(c) `str`  
(d) It depends on what is typed

??? success "Show the answer"

    **(c) `str`.** `input()` always gives back a **string**, whatever is typed: here `'25'`. To do arithmetic, convert it, as in `int(input())`.

### Question 4

A store's alarm should ring when the front-door sensor **or** the back-door sensor (or both) gives 1. Which gate gives this rule?

(a) AND  
(b) OR  
(c) NOT  
(d) XOR

??? success "Show the answer"

    **(b) OR.** OR gives 0 only when every input is 0. AND needs **all** inputs 1; XOR (with two inputs) gives 0 when both are 1; NOT has only one input.

### Question 5

What does `print(7 % 3 ** 2 // 2)` show?

(a) `3`  
(b) `0`  
(c) `1`  
(d) `3.5`

??? success "Show the answer"

    **(a) `3`.** `**` comes first: 3 ** 2 = 9. `%` and `//` have the same precedence and are worked out from left to right: 7 % 9 = 7, then 7 // 2 = 3.

### Question 6

When counting in octal, which number comes right after (17)₈?

(a) (18)₈  
(b) (20)₈  
(c) (10)₈  
(d) (27)₈

??? success "Show the answer"

    **(b) (20)₈.** Octal digits go only up to 7, so after 7 the units place rolls over to 0 and 1 is carried to the next place: (17)₈ + 1 = (20)₈, which is 16 in decimal. 8 is not an octal digit, so (18)₈ cannot exist.

### Question 7

This program has a syntax error in line 3. When does Python report it?

```python
print("Start")
total = 10
if total > 5
    print("Big")
```

(a) Before any line of the program runs  
(b) When Python reaches the wrong line, after the lines before it have run  
(c) Only when the output is wrong  
(d) Never: Python corrects it by itself

??? success "Show the answer"

    **(a).** Python first reads (parses) the **whole** program; the missing colon in line 3 stops it there, so not even line 1 runs: `Start` is never printed. A run-time error, in contrast, appears only when its line is reached, after the earlier lines have run.

### Question 8

Which of these statements is true?

(a) RAM keeps its data when the power is off  
(b) ROM is volatile  
(c) The data in RAM is lost when the power goes off  
(d) A hard disk loses its data when the power goes off

??? success "Show the answer"

    **(c).** RAM is **volatile**: what it holds is lost when the power goes, which is why unsaved work is lost in a power cut. ROM and a hard disk are **non-volatile**: they keep their contents without power.

### Question 9

(157)₈ in decimal is:

(a) (111)₁₀  
(b) (157)₁₀  
(c) (103)₁₀  
(d) (87)₁₀

??? success "Show the answer"

    **(a) 111.** (157)₈ = 1 × 64 + 5 × 8 + 7 × 1 = 64 + 40 + 7 = 111.

### Question 10

How many times does this loop run?

```python
for k in range(2, 30, 6):
    print(k)
```

(a) 4  
(b) 5  
(c) 6  
(d) 28

??? success "Show the answer"

    **(b) 5 times**, for k = 2, 8, 14, 20, 26. `range(2, 30, 6)` starts at 2 and adds 6 each time; it stops **before** 30, so 32 is not reached.

### Question 11

Which translator reads the whole program in a high-level language and translates it at once, before it runs, listing the errors it finds?

(a) Interpreter  
(b) Compiler  
(c) Loader  
(d) Debugger

??? success "Show the answer"

    **(b) Compiler.** A **compiler** translates the whole program in one go into machine code; an **interpreter** (such as Python's) translates and runs one statement at a time, and stops at the first error.

### Question 12

Which of these statements gives a **run-time** error?

(a) `x = int("12")`  
(b) `x = int("twelve")`  
(c) `x = "12" * 2`  
(d) `x = 12 // 5`

??? success "Show the answer"

    **(b).** It is written correctly, so it starts to run; but `int()` cannot turn the text `"twelve"` into a number, and Python stops with `ValueError: invalid literal for int() with base 10: 'twelve'`. The others run: `"12" * 2` is `'1212'`, and `12 // 5` is 2.

### Question 13

Which encoding uses exactly four bytes for every character?

(a) ASCII  
(b) UTF-8  
(c) UTF-32  
(d) ISCII

??? success "Show the answer"

    **(c) UTF-32.** Every character, an English letter or a Hindi one, takes 4 bytes (32 bits). UTF-8 uses 1 to 4 bytes (1 for an English letter); ASCII uses 7 bits and ISCII 8 bits.

### Question 14

In Python, a single-line comment begins with:

(a) `#`  
(b) `//`  
(c) `/*`  
(d) `--`

??? success "Show the answer"

    **(a) `#`.** Python ignores everything from `#` to the end of the line. `//` is floor division in Python (and a comment only in languages such as C and Java).

### Question 15

A food-delivery app keeps the minutes an order took in `m`. What is the output?

```python
m = 38
if m > 60:
    print("Very late")
elif m > 30:
    print("Late")
elif m > 20:
    print("On time")
else:
    print("Early")
```

(a) `Late`  
(b) `Very late`  
(c) `Late` and `On time`  
(d) `Early`

??? success "Show the answer"

    **(a) `Late`.** The order took 38 minutes: 38 > 60 is False; 38 > 30 is True, so `Late` is printed and the rest of the chain is skipped, even though 38 > 20 is also True.

### Question 16

What does `print(not 5 > 3 or 2 == 2.0 and "a" < "B")` show?

(a) `True`  
(b) `False`  
(c) An error  
(d) `None`

??? success "Show the answer"

    **(b) `False`.** The comparisons first: `5 > 3` is True, `2 == 2.0` is True, and `"a" < "B"` is False (the code of `a` is 97, of `B` 66). Then `not` (not True is False), then `and` (True and False is False), last `or`: False or False is False.

### Question 17

What is the output?

```python
n = 20
while n > 2:
    print(n, end=" ")
    n = n - 6
```

(a) `20 14 8`  
(b) `20 14 8 2`  
(c) `14 8 2`  
(d) `20 14`

??? success "Show the answer"

    **(a) `20 14 8`.** n is printed and then made 6 smaller: 20, 14, 8. Then n is 2, and `2 > 2` is False, so the loop ends before printing 2.

### Question 18

Which statement ends a loop at once, skipping all the turns that are left?

(a) `continue`  
(b) `break`  
(c) `pass`  
(d) `else`

??? success "Show the answer"

    **(b) `break`.** `continue` skips only the **rest of the current turn** and goes on with the next one; `pass` does nothing.

### Question 19

Which list of units is in order from the smallest to the largest?

(a) bit, nibble, byte, kilobyte  
(b) nibble, bit, byte, kilobyte  
(c) bit, byte, nibble, kilobyte  
(d) byte, bit, nibble, kilobyte

??? success "Show the answer"

    **(a).** A **bit** is one 0 or 1; a **nibble** is 4 bits; a **byte** is 8 bits; a **kilobyte** is 1024 bytes.

*For questions 20 and 21, choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

### Question 20

**Assertion (A):** An operating system is system software.  
**Reason (R):** It manages the computer's hardware and provides the platform on which application software runs.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: system software is the software that runs and manages the computer itself, which is exactly what an operating system does; application software (a browser, a game) does a task for the user on top of it.

### Question 21

**Assertion (A):** Any logic circuit can be built using only NAND gates.  
**Reason (R):** NOT, AND and OR can each be made from NAND gates alone.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: every circuit is made of NOT, AND and OR, and each of these can be made from NANDs (a NAND with its two inputs joined is a NOT; a NAND followed by such a NOT is an AND). That is why NAND is called a **universal gate**.

## Section B (7 × 2 = 14 marks)

### Question 22

This program should read the prices of 5 items and print how many are above Rs 500. Rewrite it after removing all the errors, and underline each correction. [2]

```python
count = 0
for i in range(5)
    price = int(input("Price: ")
    if price > 500
        count += 1
print("Above 500:" count)
```

??? success "Show the answer"

    ```python
    count = 0
    for i in range(5):
        price = int(input("Price: "))
        if price > 500:
            count += 1
    print("Above 500:", count)
    ```
    
    The four corrections *(½ each)*: the colon at the end of the `for` line; the second closing bracket of `int(input(...))`; the colon at the end of the `if` line; the comma between the two values in `print()`. Checked: the prices 450, 799, 1200, 500 and 650 give `Above 500: 3` (500 is not **above** 500).

### Question 23

Draw a flowchart that reads a number and prints whether it is even or odd. [2]

??? success "Show the answer"

    ![The flowchart: read n; if n % 2 == 0, print Even, else print Odd](../assets/images/model-papers/hy1-q23-even-odd.png){ width=\"420\" }
    
    *(½ Start and Stop, ½ the input, ½ the decision with its Yes and No, ½ the two outputs.)* Checked against its program on 14, 7, 0 and −3: a negative odd number gives `Odd` too, because `-3 % 2` is 1 in Python.

### Question 24

Evaluate each expression as Python would, showing the steps. *(1 each)* [2]

(a) `(15 - 3) % 5 * 2 ** 3`   (b) `10 > 3 and not 4 == 4 or 7 % 2 == 1`

??? success "Show the answer"

    (a) The bracket first: 15 − 3 = 12. Then `**`: 2 ** 3 = 8. Then `%` and `*`, from left to right: 12 % 5 = 2, and 2 * 8 = **16**. *(1)*
    
    (b) The comparisons (and `%`, which comes before them) first: `10 > 3` is True; `4 == 4` is True; 7 % 2 is 1, so `7 % 2 == 1` is True. Then `not`: not True is False. Then `and`: True and False is False. Last `or`: False or True is **True**. *(1)*

### Question 24, OR

What is the output? Explain the difference between `is` and `==`. [2]

```python
a = [1, 2]
b = [1, 2]
c = a
print(a == b, a is b, a is c)
print("ab" in "cabin", 3 in [1, 2, 33])
```

??? success "Show the answer"

    ```output
    True False True
    True False
    ```
    
    `==` asks whether two values are **equal**; `is` asks whether two names are the **same object**. `a` and `b` are two separate lists with equal items, so `a == b` is True but `a is b` is False; `c = a` gives the same list a second name, so `a is c` is True. *(1)*
    
    `in` is the membership operator: `"ab"` is inside `"cabin"`; but 3 is not an **item** of `[1, 2, 33]` (33 is a different item). *(1)*

### Question 25

On her phone, Sara plays songs in a music app while a large file downloads and the screen shows both. Name two functions of the operating system at work here, and say what each one does. [2]

??? success "Show the answer"

    *(Any two, 1 each: ½ the name, ½ what it does here.)* The **operating system** (OS) is the system software that manages the phone's hardware and software.
    
    Functions: **process management** (runs the music app and the download together, sharing the CPU between them); **memory management** (gives memory to programs and takes it back); **file management** (keeps files in folders, opens, saves and deletes them); **device management** (controls the printer, keyboard and other devices through their drivers); **security** (passwords and permissions); a **user interface**.

### Question 26

What is the difference between a mutable and an immutable type? Give one example of each, with a line of code. [2]

??? success "Show the answer"

    A value of a **mutable** type can be changed **in place**, without making a new value; a value of an **immutable** type cannot: a change makes a new value. *(1)*
    
    Mutable: a **list**. `L = [5, 8, 3]` and then `L[0] = 9` changes the same list to `[9, 8, 3]`. Immutable: a **string** (also `int`, `float`, `tuple`). `s = "Java"` and then `s[0] = "K"` stops with `TypeError: 'str' object does not support item assignment`. *(½ each example.)*

### Question 27

Convert (181)₁₀ to binary and to hexadecimal. *(1 each)* [2]

??? success "Show the answer"

    Binary, by dividing by 2 and reading the remainders from the bottom up:
    
    | Division | Quotient | Remainder |
    |:-:|:-:|:-:|
    | 181 ÷ 2 | 90 | 1 |
    | 90 ÷ 2 | 45 | 0 |
    | 45 ÷ 2 | 22 | 1 |
    | 22 ÷ 2 | 11 | 0 |
    | 11 ÷ 2 | 5 | 1 |
    | 5 ÷ 2 | 2 | 1 |
    | 2 ÷ 2 | 1 | 0 |
    | 1 ÷ 2 | 0 | 1 |
    
    So (181)₁₀ = **(10110101)₂**. *(1)*
    
    Hexadecimal: 181 ÷ 16 = 11, remainder 5; 11 is B. So (181)₁₀ = **(B5)₁₆**. (Check by grouping the binary in fours from the right: 1011 0101 = B 5.) *(1)*

### Question 27, OR

How many rows does the truth table of an expression with three inputs have, and why? Draw the truth table of F = A' · B + C. [2]

??? success "Show the answer"

    **8 rows**: each input can be 0 or 1, and each new input doubles the combinations, so three inputs give 2 × 2 × 2 = 2³ = 8. *(½)*
    
    | A | B | C | A' | A' · B | F |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 1 | 0 | 0 |
    | 0 | 0 | 1 | 1 | 0 | 1 |
    | 0 | 1 | 0 | 1 | 1 | 1 |
    | 0 | 1 | 1 | 1 | 1 | 1 |
    | 1 | 0 | 0 | 0 | 0 | 0 |
    | 1 | 0 | 1 | 0 | 0 | 1 |
    | 1 | 1 | 0 | 0 | 0 | 0 |
    | 1 | 1 | 1 | 0 | 0 | 1 |
    
    F is 1 when C is 1, and also when A is 0 and B is 1. *(1½: the eight rows in order, the middle columns, F.)*

### Question 28

The power fails while Kabir is typing a document on his laptop, and the text he had not saved is lost. Yet the laptop starts normally the next morning. Explain both, using two differences between RAM and ROM. [2]

??? success "Show the answer"

    The unsaved text was only in **RAM**, which is volatile, so it was lost when the power went. The laptop's start-up instructions are in **ROM** (firmware), which is non-volatile, so they were still there in the morning. *(Two differences, any two, 1 each:)*
    
    | Basis of difference | RAM | ROM |
    |---|---|---|
    | Contents when the power goes | Lost (volatile) | Kept (non-volatile) |
    | Reading and writing | Read and written all the time | Read only (written once, by the maker) |
    | What it holds | The programs and data in use now | The start-up instructions (firmware), such as those that start the computer |
    | Size | Large (several GB) | Small |

### Question 28, OR

What is utility software? Give two examples. [2]

??? success "Show the answer"

    **Utility software** is system software that looks after the computer itself: it keeps it working well, safe and tidy, rather than doing a user's task. *(1)*
    
    Examples *(any two, ½ each)*: an antivirus; a disk cleaner or defragmenter; a backup program; a file compression program; a disk formatting tool.

## Section C (3 × 3 = 9 marks)

### Question 29

Write a program that prints this pattern using nested loops. [3]

```output
5
5 4
5 4 3
5 4 3 2
5 4 3 2 1
```

??? success "Show the answer"

    ```python
    for i in range(1, 6):
        for j in range(5, 5 - i, -1):
            print(j, end=" ")
        print()
    ```
    
    Row i has i numbers, counting down from 5: `range(5, 5 - i, -1)` gives 5 alone for i = 1, and 5, 4, 3, 2, 1 for i = 5. `print()` with nothing inside ends each row. *(1 the outer loop, 1½ the inner `range()` with its negative step, ½ `end=" "` and the new line.)* Checked: the output is the pattern above.

### Question 29, OR

A phone shows the mobile data used in MB. Write a program that reads it and prints it as whole GB and the MB left over (1 GB = 1024 MB), and how many MB are left of a 3 GB plan. [3]

??? success "Show the answer"

    ```python
    mb = int(input("Data used in MB: "))
    gb = mb // 1024
    rest = mb % 1024
    print(mb, "MB is", gb, "GB and", rest, "MB")
    print("Left of a 3 GB plan:", 3 * 1024 - mb, "MB")
    ```
    
    Checked: 2600 MB is 2 GB and 552 MB (2 × 1024 = 2048, and 2600 − 2048 = 552), with 472 MB left of 3072; 1024 MB is exactly 1 GB and 0 MB. `//` gives the whole GB and `%` the MB left over. *(½ input, 1 `//`, 1 `%`, ½ the MB left of the plan and the output.)*

### Question 30

(a) What is the output of this program? Explain each line. *(2)*

```python
x, y = 5, 9
x, y = y, x + y
z = x = x - 4
print(x, y, z)
```

(b) In the statement `total = price * qty`, which name is the L-value, and which are R-values? *(1)* [3]

??? success "Show the answer"

    (a) **`5 14 5`**. Line 1 is a multiple assignment: x = 5, y = 9. In line 2 the right side is worked out **first**, with the old values: (9, 5 + 9) = (9, 14), and then x = 9, y = 14. In line 3, x − 4 = 5 is given to both `x` and `z` (a chained assignment). *(½ for each line, ½ for the output.)*
    
    (b) `total` is the **L-value**: it is on the left, the name that receives the value. `price` and `qty` are **R-values**: their values are used to work out the right side. *(1)*

### Question 30, OR

(a) What does this line show? *(2)*

```python
print(int("42") + 8, float(7), str(3) * 2, int(9.99))
```

(b) What is the difference between implicit and explicit type conversion? *(1)* [3]

??? success "Show the answer"

    (a) **`50 7.0 33 9`** *(½ each)*: `int("42")` is 42, and 42 + 8 = 50; `float(7)` is 7.0; `str(3)` is `'3'`, and a string times 2 is the string twice, `'33'`; `int(9.99)` cuts off the fraction (it does not round), giving 9.
    
    (b) **Implicit** conversion is done by Python itself, as in `3 + 2.5`, where 3 becomes a `float` and the result is 5.5. **Explicit** conversion is asked for by the programmer with a function such as `int()`, `float()` or `str()`, as in (a). *(1)*

### Question 31

Rewrite this program using a `for` loop instead of the `while` loop, so that it gives the same output. What is the output? [3]

```python
total = 0
i = 3
while i <= 30:
    total = total + i
    i = i + 3
print(total)
```

??? success "Show the answer"

    ```python
    total = 0
    for i in range(3, 31, 3):
        total = total + i
    print(total)
    ```
    
    The `while` loop starts `i` at 3, adds 3 each turn and stops after 30, so the `for` loop uses `range(3, 31, 3)`: 31, because `range()` stops **before** its end. *(2)*
    
    Both print **`165`**: 3 + 6 + … + 30 = 3 × (1 + 2 + … + 10) = 3 × 55. *(1)*

### Question 31, OR

A courier app chooses the box for a parcel from its weight. Draw the flowchart of this program. [3]

```python
w = float(input("Weight in kg: "))
if w > 20:
    print("Too heavy")
elif w <= 2:
    print("Standard box")
else:
    print("Large box")
```

??? success "Show the answer"

    ![The flowchart: read w; if w > 20, print Too heavy; else if w <= 2, print Standard box; else print Large box](../assets/images/model-papers/hy1-q31-parcel.png){ width=\"420\" }
    
    *(½ Start and Stop, ½ the input, 1 the two decisions in the right order, 1 the three outputs on the right branches.)* Checked against the program on 1.5, 2, 2.5, 20 and 20.5 kg.

## Section D (4 × 4 = 16 marks)

### Question 32

(a) Draw the block diagram of a computer. Then follow the sum 25 + 17, typed into a calculator app, through its units until 42 appears on the screen. *(3)*   (b) What is cache memory, and where is it placed? *(1)* [4]

??? success "Show the answer"

    (a) The diagram *(1)*: **Input unit → CPU (control unit, ALU, registers) → Output unit**, with **memory** joined to the CPU by arrows both ways (data and instructions go to the CPU and results come back); arrows from the control unit to every other unit show its control signals.
    
    The path of the sum *(½ each step, any four)*:
    
    - **Input unit** (the touch screen or keyboard): takes in 25, + and 17 and turns them into binary.
    - **Memory** (RAM): holds the two numbers and the app's instructions.
    - **Control unit**: fetches the add instruction, decodes it, and sends the numbers to the ALU.
    - **ALU** (arithmetic logic unit): adds them, giving 42, which goes back to memory (through a register).
    - **Output unit** (the screen): the control unit sends 42 there, turned back into a form people can read.
    
    (b) **Cache** is a small, very fast memory placed **between the CPU and the RAM** (today on the CPU chip itself). It holds copies of the data and instructions used most often, so that the CPU need not wait for the slower RAM. *(1)*

### Question 32, OR

(a) Convert (9.625)₁₀ to binary. *(2)*   (b) Convert (365)₈ to hexadecimal. *(2)* [4]

??? success "Show the answer"

    (a) The whole part: 9 = (1001)₂. The fraction, by multiplying by 2 and taking the whole part each time: 0.625 × 2 = 1.25 → 1; 0.25 × 2 = 0.5 → 0; 0.5 × 2 = 1.0 → 1, and the fraction is now 0. Read from the top: .101. So (9.625)₁₀ = **(1001.101)₂**. *(2)*
    
    (b) Each octal digit as 3 bits: 3 = 011, 6 = 110, 5 = 101, so (365)₈ = (011 110 101)₂ = (11110101)₂. In groups of 4 from the right: 1111 0101 = F 5. So (365)₈ = **(F5)₁₆**. *(1 for each step.)* (Check: 3 × 64 + 6 × 8 + 5 = 245 = 15 × 16 + 5.)

### Question 33

A cab app charges Rs 60 for a ride of up to 5 km; Rs 60 and Rs 12 for every km after the fifth, up to 15 km; and above 15 km, Rs 180 and Rs 10 for every km after the fifteenth. A ride that starts from 22:00 to before 06:00 costs 25% more. Write a program that reads the distance and the starting hour (0 to 23) and prints the fare, or `Invalid distance` if the distance is 0 or less. [4]

??? success "Show the answer"

    ```python
    km = float(input("Distance in km: "))
    hour = int(input("Start hour (0-23): "))
    if km <= 0:
        print("Invalid distance")
    else:
        if km <= 5:
            fare = 60
        elif km <= 15:
            fare = 60 + 12 * (km - 5)
        else:
            fare = 180 + 10 * (km - 15)
        if hour >= 22 or hour < 6:
            fare = fare * 1.25
        print("Fare: Rs", fare)
    ```
    
    Checked: 3 km at 10 o'clock gives Rs 60; 10 km at 9 gives Rs 120.0 (60 + 12 × 5); 20 km at 11 gives Rs 230.0 (180 + 10 × 5); 10 km at 23 gives Rs 150.0 (120 × 1.25); 3 km at 5 in the morning gives Rs 75.0; 0 km gives `Invalid distance`. The night test uses `or`: the hour is 22 **or more**, or **less than** 6. *(½ the inputs, ½ the invalid case, 2 the three slabs in the right order, 1 the night extra with the nested `if`.)*

### Question 34

Neha's program for a quiz app should read n scores and print their average. She runs it with n = 3 and the scores 7, 8 and 10:

```python
n = int(input("How many scores? "))
total = 0
for i in range(n):
    s = input("Score: ")
    total = total + s
print("Average:", total // n)
```

Python stops with this message:

```error
Traceback (most recent call last):
  File "quiz.py", line 5, in <module>
    total = total + s
            ~~~~~~^~~
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

(a) What kind of error is this? Which line has it, why does it happen, and how is it corrected? *(2)*  
(b) After this correction the program prints `Average: 8`, but the average of 7, 8 and 10 is 8.33. What kind of error is left? Correct it. *(1)*  
(c) Which kind of error would stop the program before even its first line ran? Give an example of such an error in this program. *(1)* [4]

??? success "Show the answer"

    (a) A **run-time error** (an exception, here a `TypeError`). The message names **line 5**, `total = total + s`: `input()` gives a **string**, and `+` cannot add an `int` (`total`) and a `str` (`s`). Lines 1 to 4 had already run, which is why Python could ask for the scores. Correct: `total = total + int(s)`. *(½ the kind, ½ the line, ½ the reason, ½ the correction.)*
    
    (b) A **logical error**: the program runs with no message but gives a wrong result, because `//` is floor division and drops the fraction (25 // 3 = 8). Correct: `print("Average:", total / n)`, which prints `Average: 8.333333333333334`. *(1)*
    
    (c) A **syntax error**: Python reads the whole program before running it, so a syntax error anywhere stops it before line 1 runs. Example: leaving out the colon in `for i in range(n)`. *(1)*

### Question 35

A team is making a food-delivery app. Answer in one or two lines each (1 mark each). [4]

(i) What is an algorithm?  
(ii) Write an algorithm, in steps, that reads the prices of the n items in an order and gives the total.  
(iii) What is decomposition?  
(iv) Decompose the app into four smaller parts.

??? success "Show the answer"

    (i) An **algorithm** is a finite list of clear, ordered steps that solves a problem, starting from the input and ending with the output.
    
    (ii) Step 1: Read n. Step 2: Set total to 0 and count to 1. Step 3: If count is more than n, go to step 6. Step 4: Read a price and add it to total. Step 5: Add 1 to count and go to step 3. Step 6: Print total. Step 7: Stop.
    
    (iii) **Decomposition** is breaking a large problem into smaller parts that can each be understood, solved and tested on its own.
    
    (iv) *(Any four.)* Sign-in and the customer's account; the list of restaurants and their menus; the cart and placing the order; payment; tracking the delivery; ratings and reviews.

## Section E (2 × 5 = 10 marks)

### Question 36

Look at this circuit and answer the questions. [5]

![The circuit of question 36: gate 1 gives P, gate 2 gives Q, gate 3 gives Z](../assets/images/model-papers/hy1-q36-circuit.png){ width=\"420\" }

(i) Write the Boolean expressions for P and for Q. *(1)*  
(ii) Write the Boolean expression for Z. *(1)*  
(iii) What are P, Q and Z when A = 0, B = 1 and C = 1? *(1)*  
(iv) Use De Morgan's second law to write Q without a bracket. *(1)*  
(v) Show that the expression of (iv) gives the same Q as gate 2 for B = 1, C = 0 and for B = 1, C = 1. *(1)*

??? success "Show the answer"

    (i) Gate 1 is an OR gate: **P = A + B**. Gate 2 is a NAND gate: **Q = (B · C)'**. *(½ each)*
    
    (ii) Gate 3 is an AND gate: **Z = P · Q = (A + B) · (B · C)'**. *(1)*
    
    (iii) P = 0 + 1 = **1**; B · C = 1 · 1 = 1, so Q = 1' = **0**; Z = 1 · 0 = **0**. *(1)*
    
    (iv) De Morgan's second law says (X · Y)' = X' + Y': the complement of a product is the sum of the complements. So Q = (B · C)' = **B' + C'**. *(1)*
    
    (v) B = 1, C = 0: gate 2 gives (1 · 0)' = 0' = **1**; B' + C' = 0 + 1 = **1**. B = 1, C = 1: gate 2 gives (1 · 1)' = 1' = **0**; B' + C' = 0 + 0 = **0**. The same both times. *(½ each.)* (All four rows, checked by program:)
    
    | B | C | B · C | (B · C)' | B' | C' | B' + C' |
    |:-:|:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
    | 0 | 1 | 0 | 1 | 1 | 0 | 1 |
    | 1 | 0 | 0 | 1 | 0 | 1 | 1 |
    | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

### Question 37

(i) Write a program that reads n and prints the first n terms of the series 1, 3, 6, 10, 15, … (each term adds the next whole number to the one before: 1, 1 + 2, 1 + 2 + 3, …) and their sum. *(2½)*

(ii) A savings app puts away Rs 100 in the first week, and each week Rs 20 more than the week before (100, 120, 140, …). Write a program that reads a target amount and prints in how many weeks the savings first reach it, and the amount saved by then. *(2½)* [5]

??? success "Show the answer"

    (i) Each turn of the loop adds k to the previous term, so there is no need for a formula. *(½ input, 1 the loop that builds each term from the one before, ½ printing the terms, ½ the sum.)*
    
    ```python
    n = int(input("How many terms? "))
    term = 0
    total = 0
    for k in range(1, n + 1):
        term = term + k
        print(term, end=" ")
        total = total + term
    print()
    print("Sum:", total)
    ```
    
    Checked with n = 5:
    
    ```output
    1 3 6 10 15
    Sum: 35
    ```
    
    (ii)
    
    ```python
    target = int(input("Target amount: "))
    save = 100
    total = 0
    weeks = 0
    while total < target:
        total = total + save
        weeks = weeks + 1
        save = save + 20
    print("Weeks:", weeks)
    print("Saved: Rs", total)
    ```
    
    Checked with a target of 1000: after 6 weeks the total is 900 (100 + 120 + 140 + 160 + 180 + 200), still short, and the 7th week's 220 brings it to 1120:
    
    ```output
    Weeks: 7
    Saved: Rs 1120
    ```
    
    A `while` loop is used because the number of weeks is not known in advance; it runs **while** the total is below the target. *(½ input, 1 the `while` condition, 1 adding the week's saving, counting the week and raising the next saving by 20, ½ the output.)*

## The other papers

[Model paper 1: answers and marking points](paper-1-answers.md) · [Model paper 2](paper-2.md) · [Model paper 3](paper-3.md) · [Model paper 4](paper-4.md) · [Model paper 5](paper-5.md) · [Half-yearly paper 2](half-yearly-2.md)
