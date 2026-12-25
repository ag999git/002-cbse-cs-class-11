# Half-yearly paper 2 (Chapters 1–12)

*A half-yearly paper on Chapters 1–12 of this book, in the Class XI pattern, with its answers. Try each question first, then open its answer. Every output, error message and possible output was made by running Python 3.12; every program was run on the test inputs given with it. For a timed practice, print the paper: [Half-yearly paper 2 as a PDF, with the answers at the end](../assets/model-papers/half-yearly-paper-2.pdf).*

The marks in brackets in each answer show how an examiner usually divides the question's marks. Any correct program gets full marks, even if it differs from the one here.

**Computer Science (083), Class XI.** Half-yearly examination: Chapters 1–12 of this book. Time allowed: 3 hours. Maximum marks: 70.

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

Some languages write `then` after the condition of an `if`. Which of these is **not** a keyword of Python?

(a) `del`  
(b) `with`  
(c) `then`  
(d) `True`

??? success "Show the answer"

    **(c) `then`.** Python has no `then`: the colon at the end of an `if` line does its work. `del`, `with` and `True` are among Python's 35 keywords.

### Question 2

A banking app checks whether the password typed has at least 8 characters. Which part of the CPU makes this comparison?

(a) The control unit  
(b) The ALU  
(c) The registers  
(d) The cache

??? success "Show the answer"

    **(b) The ALU** (arithmetic logic unit): it does the arithmetic **and the comparisons**. The control unit only directs the work; the registers and the cache hold values.

### Question 3

What is the output?

```python
s = "PLAYLIST"
print(s[-3], s[2])
```

(a) `I A`  
(b) `S A`  
(c) `I L`  
(d) `L A`

??? success "Show the answer"

    **(a) `I A`.** Backward positions count from −1 at the last character: T is −1, S is −2, I is −3. Forward positions count from 0: P is 0, L is 1, A is 2.

### Question 4

The ASCII code of `A` is 65 and that of `a` is 97. What is the ASCII code of `d`?

(a) 68  
(b) 100  
(c) 101  
(d) 132

??? success "Show the answer"

    **(b) 100.** Small letters run in order from 97: a 97, b 98, c 99, d 100. (68 is the code of the capital `D`: each small letter is 32 more than its capital.)

### Question 5

What does `print(type(10 / 5))` show?

(a) `<class 'int'>`  
(b) `<class 'float'>`  
(c) `2.0`  
(d) `<class 'str'>`

??? success "Show the answer"

    **(b).** `/` always gives a `float`, even when the division is exact: `10 / 5` is 2.0, not 2. (`10 // 5` would give the `int` 2.)

### Question 6

The truth table of a Boolean expression has 16 rows. How many inputs does the expression have?

(a) 3  
(b) 4  
(c) 8  
(d) 16

??? success "Show the answer"

    **(b) 4.** Each input doubles the number of rows, so n inputs give 2ⁿ rows: 2⁴ = 16.

### Question 7

Which of these operators has the **highest** precedence (is worked out first)?

(a) `and`  
(b) `*`  
(c) `**`  
(d) `>`

??? success "Show the answer"

    **(c) `**`.** The order is `**`, then `*` (with `/`, `//`, `%`), then `+` and `-`, then comparisons such as `>`, then `not`, `and`, `or`. So `2 * 3 ** 2` is 2 × 9 = 18.

### Question 8

A phone's processor finds the data it needs in its cache instead of in RAM, so the app responds sooner. Why?

(a) The cache is larger than RAM  
(b) The cache is faster than RAM and closer to the CPU  
(c) The cache keeps its data when the power is off  
(d) The cache is a kind of secondary storage

??? success "Show the answer"

    **(b).** The cache is a small, very fast memory between the CPU and RAM, which keeps the data used most recently and most often. It is **smaller** than RAM, and volatile like RAM. In speed the order is registers, cache, RAM, then secondary storage.

### Question 9

What is the output?

```python
w = "SNAPSHOT"
print(w[6:1:-2])
```

(a) `OSA`  
(b) `OHSPA`  
(c) `TSP`  
(d) `ASO`

??? success "Show the answer"

    **(a) `OSA`.** The slice starts at position 6 (O) and goes **backwards** in steps of 2: positions 6, 4, 2, that is O, S, A. It stops **before** position 1.

### Question 10

(110101101)₂ in octal is:

(a) (655)₈  
(b) (556)₈  
(c) (1AD)₈  
(d) (435)₈

??? success "Show the answer"

    **(a) (655)₈.** Group the bits in threes from the right: 110 101 101, and write each group as an octal digit: 6, 5, 5. (1AD is the **hexadecimal** form, from groups of four.)

### Question 11

This program should print 1 to 5, but it prints 1 again and again, for ever. Why?

```python
i = 1
while i <= 5:
    print(i)
i = i + 1
```

(a) The condition should be `i < 5`  
(b) `i = i + 1` is not indented, so it is outside the loop and `i` never changes  
(c) `print(i)` should come after `i = i + 1`  
(d) A `while` loop cannot count

??? success "Show the answer"

    **(b).** Only the indented lines belong to the loop, so the body is just `print(i)`. `i` stays 1, `i <= 5` is always True, and the loop never ends. Indenting `i = i + 1` puts it inside the loop and the program prints 1 to 5.

### Question 12

A new printer is connected to a computer. Which software lets the operating system work with it?

(a) A device driver  
(b) A compiler  
(c) An antivirus  
(d) A spreadsheet

??? success "Show the answer"

    **(a) A device driver.** It is system software that tells the operating system how to talk to one particular device: a printer, a scanner, a graphics card.

### Question 13

This program should change 5 km into metres. It runs, and prints `0.005`. What kind of error does it have?

```python
km = 5
m = km / 1000
print(m)
```

(a) A syntax error  
(b) A run-time error  
(c) A logical error  
(d) No error

??? success "Show the answer"

    **(c) A logical error.** The program runs with no message, but the result is wrong: 1 km is 1000 m, so it should **multiply**: `km * 1000` gives 5000.

### Question 14

How many lines does `print("A\nB\tC\nD")` show?

(a) 1  
(b) 2  
(c) 3  
(d) 4

??? success "Show the answer"

    **(c) 3.** Each `\n` (new line) starts a new line, and there are two of them: `A`, then `B` and `C` with a tab between them (`\t`), then `D`.

### Question 15

What is the output?

```python
x = 17
x %= 5
x += 10
x /= 4
print(x)
```

(a) `3`  
(b) `3.0`  
(c) `4.25`  
(d) `2.0`

??? success "Show the answer"

    **(b) `3.0`.** `x %= 5` makes x the remainder 17 % 5 = 2; `x += 10` makes it 12; `x /= 4` makes it 12 / 4, and `/` always gives a `float`: 3.0.

### Question 16

An `if`–`else` statement is an example of which kind of flow of control?

(a) Sequential  
(b) Selection  
(c) Iteration  
(d) Recursion

??? success "Show the answer"

    **(b) Selection** (selective, or conditional): one of the ways is chosen by a condition. Sequential runs the statements one after another; iteration (a loop) repeats them.

### Question 17

How many numbers does this program print?

```python
for i in range(10, 0, -3):
    print(i)
```

(a) 3  
(b) 4  
(c) 10  
(d) It does not run at all

??? success "Show the answer"

    **(b) 4**: 10, 7, 4 and 1. A negative step counts **down**; the next value, −2, is past the end 0, so the loop stops.

### Question 18

After `b = a`, `print(id(a) == id(b))` shows `True`. What does this tell you?

(a) `a` and `b` have the same type, but may be different objects  
(b) `a` and `b` are tied to the same object  
(c) `a` and `b` are the same name  
(d) `a` was copied into a new object `b`

??? success "Show the answer"

    **(b).** `id()` gives an object's identity number, which stays the same as long as the object exists. `b = a` makes no copy: it ties a second name to the object `a` is tied to, so both give the same `id()`.

### Question 19

In a flowchart of a shopping app, the box "Is the cart total above Rs 499?" has a Yes way out and a No way out. In which symbol is it drawn?

(a) An oval  
(b) A rectangle  
(c) A parallelogram  
(d) A diamond

??? success "Show the answer"

    **(d) A diamond.** An oval is Start or Stop, a rectangle a process, a parallelogram input or output.

*For questions 20 and 21, choose:* (a) Both A and R are true, and R is the correct explanation of A. (b) Both A and R are true, but R is not the correct explanation of A. (c) A is true, but R is false. (d) A is false, but R is true.

### Question 20

**Assertion (A):** After `s = "cake"`, the statement `s.upper()` changes `s` to `"CAKE"`.  
**Reason (R):** A string is immutable: no method can change it in place.

??? success "Show the answer"

    **(d).** A is false, but R is true. `upper()` makes and gives back a **new** string; `s` itself stays `"cake"`. To keep the result, a name must be given to it: `t = s.upper()` gives `cake CAKE`, or `s = s.upper()` moves `s` to the new string.

### Question 21

**Assertion (A):** A computer needs secondary storage even though it has RAM.  
**Reason (R):** RAM is volatile: it loses its contents when the power is switched off.

??? success "Show the answer"

    **(a).** Both are true, and R explains A: whatever must be kept after the computer is switched off (files, apps, the operating system) has to be stored on a hard disk, an SSD or another secondary storage device, which is non-volatile.

## Section B (7 × 2 = 14 marks)

### Question 22

Give the output of each `print()` line. What would `s.index("x")` have given? *(1 for each line)* [2]

```python
s = "online sale"
print(s.find("sale"), s.find("x"))
print(s.capitalize(), "|", s.title())
```

??? success "Show the answer"

    ```output
    7 -1
    Online sale | Online Sale
    ```
    
    `find()` gives the position where `"sale"` begins (o-n-l-i-n-e and the space are positions 0 to 6, so 7), and **−1** when it is not found. `capitalize()` makes only the first character capital; `title()` makes the first letter of **every** word capital. *(1 each line.)* `s.index("x")` does the same as `find()` but stops with `ValueError: substring not found` when the text is missing.

### Question 23

A shopping app adds a delivery charge of Rs 40 to every order, even orders above Rs 499, which should be delivered free. What is the difference between testing and debugging? Explain both with this example. [2]

??? success "Show the answer"

    **Testing** is running a program on chosen inputs and comparing its outputs with the right answers, to find out **whether** it has errors: an order of Rs 600 shows Rs 640, where Rs 600 was expected, so the test fails. *(1)*
    
    **Debugging** is finding **where and why** the error happens and correcting it: tracing the code shows that the charge is added without testing the amount, so a condition such as `if amount <= 499:` is added before the charge; the program is then tested again. *(1)*

### Question 24

What is the output of this program? [2]

```python
for i in range(1, 4):
    for j in range(i):
        print(i * j, end=" ")
    print("|")
```

??? success "Show the answer"

    ```output
    0 |
    0 2 |
    0 3 6 |
    ```
    
    The inner loop runs i times, for j = 0 to i − 1, and prints i × j each time: for i = 1 only 0; for i = 2: 0, 2; for i = 3: 0, 3, 6. `print("|")` ends each row. *(⅔ for each line.)*

### Question 24, OR

What is the output? What would it be if the two lines `if n == 8:` and `break` were taken out? *(1 each)* [2]

```python
n = 0
while n < 10:
    n += 2
    if n == 6:
        continue
    if n == 8:
        break
    print(n, end=" ")
```

??? success "Show the answer"

    **`2 4`**. n becomes 2 and 4, which are printed; at 6 `continue` skips the `print()` and the loop goes on; at 8 `break` ends the whole loop. *(1)*
    
    Without the two lines: **`2 4 8 10`**. 6 is still skipped, 8 is printed, and the loop ends when n is 10 (no longer below 10) after printing it. *(1)*

### Question 25

(a) Why was ISCII made? Name two scripts whose letters it can store. *(1)*   (b) Why was Unicode needed, when ASCII and ISCII already existed? *(1)* [2]

??? success "Show the answer"

    (a) **ISCII** (Indian Script Code for Information Interchange) was made so that computers could store and show the letters of **Indian scripts** such as Devanagari, Tamil and Bengali, which ASCII cannot (any two such scripts). It is an 8-bit code. *(1)*
    
    (b) Each older code covered only a few scripts, and the same number meant different letters in different codes, so text sent between them could turn into rubbish. **Unicode** gives **one unique number to every character of every script** (Hindi, English, Arabic, emoji and others), so the same text shows the same everywhere. *(1)*

### Question 26

The user types 12 and then 30. What does this program show? Correct it so that it adds the two numbers. [2]

```python
x = input("x: ")
y = input("y: ")
print(x + y)
print(x * 2)
```

??? success "Show the answer"

    ```output
    1230
    1212
    ```
    
    `input()` gives **strings**: `"12" + "30"` joins them, and a string times 2 repeats it. *(1)*
    
    Corrected *(1)*: `x = int(input("x: "))` and `y = int(input("y: "))`; it then shows 42 and 24.

### Question 27

Convert (725)₈ to hexadecimal, and then convert your answer back to octal. *(1 each)* [2]

??? success "Show the answer"

    Octal to binary, three bits a digit: 7 = 111, 2 = 010, 5 = 101, so (725)₈ = (111010101)₂. In fours from the right: 1 1101 0101 = 1 D 5. So (725)₈ = **(1D5)₁₆**. *(1)*
    
    Back: each hex digit as four bits: 1 = 0001, D = 1101, 5 = 0101, so (000111010101)₂; in threes from the right: 000 111 010 101 = 0 7 2 5. So (1D5)₁₆ = **(725)₈**, as it should. *(1)*

### Question 27, OR

Add (10111)₂ and (1101)₂, and check the answer in decimal. [2]

??? success "Show the answer"

    | Carry | 1 | 1 | 1 | 1 |   |   |
    |---|:-:|:-:|:-:|:-:|:-:|:-:|
    |   |   | 1 | 0 | 1 | 1 | 1 |
    | + |   |   | 1 | 1 | 0 | 1 |
    | Sum | 1 | 0 | 0 | 1 | 0 | 0 |
    
    From the right: 1 + 1 = 10 (write 0, carry 1); 1 + 0 + 1 = 10 (0, carry 1); 1 + 1 + 1 = 11 (1, carry 1); 0 + 1 + 1 = 10 (0, carry 1); 1 + 1 = 10. So the sum is **(100100)₂**. *(1)*
    
    Check: (10111)₂ = 23 and (1101)₂ = 13; 23 + 13 = 36 = 32 + 4 = (100100)₂. *(1)*

### Question 28

What do an assembler, a compiler and an interpreter do? Give one difference between a low-level and a high-level language. [2]

??? success "Show the answer"

    *(½ each translator, ½ the difference.)* All three are **language translators**: they turn a program into machine code.
    
    - An **assembler** translates a program in **assembly language** (short codes such as `ADD`, `MOV`).
    - A **compiler** translates a whole high-level program at once, before it runs, and lists the errors.
    - An **interpreter** translates and runs a high-level program one statement at a time, and stops at the first error.
    
    A **low-level** language (machine or assembly language) is close to the machine and differs from one kind of CPU to another; a **high-level** language (Python, Java) uses English-like words, is easy for people, and runs on many machines once translated.

### Question 28, OR

A store's billing computer has 8 GB of RAM and a 512 GB SSD. (a) Which of the two is primary memory, and why must the billing app be loaded into it before it runs? (b) Why is the SSD, though larger, not primary memory? *(1 each)* [2]

??? success "Show the answer"

    (a) The **8 GB RAM** is primary memory. The CPU can read instructions and data **directly** only from primary memory, so the app is copied from the SSD into RAM before it runs. *(1)*
    
    (b) The CPU cannot work on the SSD's contents directly: they must first be loaded into RAM. The SSD is **secondary** memory: slower, much larger and cheaper per GB, and it keeps its contents without power, so it stores the app and the bills. *(1)*

## Section C (3 × 3 = 9 marks)

### Question 29

Write a program that reads an email address and prints `Not valid` unless it has exactly one `@`, not at the start, and a dot somewhere after the `@`. For a valid address, print the user name (the part before `@`) and the domain (the part after it). [3]

??? success "Show the answer"

    ```python
    email = input("Email: ")
    at = email.find("@")
    if email.count("@") != 1 or at == 0:
        print("Not valid")
    elif email.find(".", at) == -1:
        print("Not valid")
    else:
        print("User name:", email[:at])
        print("Domain:", email[at + 1:])
    ```
    
    Checked: `riya.k@shop.in` gives `User name: riya.k` and `Domain: shop.in`; `riya@shop` (no dot after `@`), `a@b@c.in` (two `@`) and `@shop.in` (`@` at the start) give `Not valid`. `count()` counts the `@`; `find(".", at)` looks for a dot only from the `@` on; the slices before and after position `at` give the two parts. *(½ input, 1 the tests with `count()` and `find()`, 1 the two slices, ½ the output.)*

### Question 29, OR

What is the output? Explain how it is made. [3]

```python
s = "Pay2Win!"
t = ""
for ch in s:
    if ch.isupper():
        t = t + ch.lower()
    elif ch.isdigit():
        t = t + "#"
    elif ch.isalpha():
        t = t + ch.upper()
print(t, len(t))
```

??? success "Show the answer"

    **`pAY#wIN 7`**. *(2)* Capitals become small (P → p, W → w), small letters become capitals (a → A, y → Y, i → I, n → N), the digit 2 becomes `#`, and `!` matches none of the tests, so nothing is added for it: 7 characters. *(1)*

### Question 30

Draw the logic circuit of F = (A + B') · C, and find F when A = 0, B = 1, C = 1, and when A = 0, B = 0, C = 1. [3]

??? success "Show the answer"

    ![The circuit of F = (A + B') · C: B through a NOT gate, then an OR gate with A, then an AND gate with C](../assets/images/model-papers/hy2-q30-circuit.png){ width=\"420\" }
    
    B goes through a NOT gate to give B'; an OR gate joins A and B'; an AND gate joins that with C. *(2)*
    
    A = 0, B = 1, C = 1: B' = 0, A + B' = 0, F = 0 · 1 = **0**. A = 0, B = 0, C = 1: B' = 1, A + B' = 1, F = 1 · 1 = **1**. *(½ each.)* (The whole truth table, checked by program:)
    
    | A | B | C | B' | A + B' | F |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 1 | 1 | 0 |
    | 0 | 0 | 1 | 1 | 1 | 1 |
    | 0 | 1 | 0 | 0 | 0 | 0 |
    | 0 | 1 | 1 | 0 | 0 | 0 |
    | 1 | 0 | 0 | 1 | 1 | 0 |
    | 1 | 0 | 1 | 1 | 1 | 1 |
    | 1 | 1 | 0 | 0 | 1 | 0 |
    | 1 | 1 | 1 | 0 | 1 | 1 |

### Question 30, OR

Use De Morgan's laws to find the complement of F = A · B' + C. Check your answer with a truth table. [3]

??? success "Show the answer"

    F' = (A · B' + C)' = (A · B')' · C' by the first law; (A · B')' = A' + B by the second law (B'' = B). So **F' = (A' + B) · C'**. *(1½)*
    
    | A | B | C | F = A · B' + C | A' + B | (A' + B) · C' |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 0 | 0 | 1 | 1 |
    | 0 | 0 | 1 | 1 | 1 | 0 |
    | 0 | 1 | 0 | 0 | 1 | 1 |
    | 0 | 1 | 1 | 1 | 1 | 0 |
    | 1 | 0 | 0 | 1 | 0 | 0 |
    | 1 | 0 | 1 | 1 | 0 | 0 |
    | 1 | 1 | 0 | 0 | 1 | 1 |
    | 1 | 1 | 1 | 1 | 1 | 0 |
    
    In every row the last column is the opposite of F, so (A' + B) · C' is the complement. *(1½: the table and the conclusion.)*

### Question 31

The **digital root** of a number is found by adding its digits, then adding the digits of the result, and so on until one digit is left: 9875 → 29 → 11 → 2. Write a program that reads a positive whole number and prints its digital root. [3]

??? success "Show the answer"

    ```python
    n = int(input("Number: "))
    while n > 9:
        s = 0
        while n > 0:
            s = s + n % 10
            n = n // 10
        n = s
    print("Digital root:", n)
    ```
    
    Checked: 9875 → 2; 38 → 2 (3 + 8 = 11, 1 + 1 = 2); 7 → 7 (already one digit, so the outer loop does not run); 999 → 9; 10 → 1. The inner loop adds the digits with `% 10` and `// 10`; the outer loop repeats while the number still has more than one digit. *(½ input, 1 the inner loop, 1 the outer loop, ½ the output.)*

### Question 31, OR

A music app shows a song's length in seconds. Write a program that reads it and prints it in minutes and seconds, and how many full times the song can be played in one hour. [3]

??? success "Show the answer"

    ```python
    secs = int(input("Song length in seconds: "))
    print(secs // 60, "min", secs % 60, "s")
    print("Full plays in an hour:", 3600 // secs)
    ```
    
    Checked: 245 seconds is 4 min 5 s, and fits 14 full times in an hour (14 × 245 = 3430; a 15th play would need 3675); 180 seconds is 3 min 0 s, 20 times. *(½ input, 1 `// 60` and `% 60`, 1 `3600 // secs`, ½ the output.)*

## Section D (4 × 4 = 16 marks)

### Question 32

(a) What are hardware and software? Give two examples of each, and say why a computer needs both. *(2)*

(b) Sort these into system software and application software: Windows, a printer driver, a spreadsheet, an antivirus, a photo editor, Linux. *(2)* [4]

??? success "Show the answer"

    (a) **Hardware** is the parts of a computer that can be touched: the keyboard, the monitor, the CPU, RAM. **Software** is the programs (sets of instructions) that tell the hardware what to do: the operating system, a browser, a game. *(1)* A computer needs both: hardware without software cannot do any task, and software has nothing to run on without hardware. *(1)*
    
    (b) *(⅓ each)* **System software** (runs and looks after the computer itself): Windows, Linux, a printer driver, an antivirus. **Application software** (does a task for the user): a spreadsheet, a photo editor.

### Question 32, OR

(a) Convert (500)₁₀ to octal and to hexadecimal. *(2)*   (b) Convert (3B7)₁₆ to decimal. *(2)* [4]

??? success "Show the answer"

    (a) Octal, dividing by 8: 500 ÷ 8 = 62 r 4; 62 ÷ 8 = 7 r 6; 7 ÷ 8 = 0 r 7. Reading the remainders from the bottom up: **(764)₈**. *(1)* Hexadecimal, dividing by 16: 500 ÷ 16 = 31 r 4; 31 ÷ 16 = 1 r 15 (F); 1 ÷ 16 = 0 r 1: **(1F4)₁₆**. *(1)*
    
    (b) B is 11: (3B7)₁₆ = 3 × 256 + 11 × 16 + 7 × 1 = 768 + 176 + 7 = **951**. *(1 the place values, 1 the sum.)*

### Question 33

Write a program that reads the number of rows n and prints an upside-down triangle of stars, like this for n = 4. [4]

```output
* * * *
 * * *
  * *
   *
```

??? success "Show the answer"

    ```python
    n = int(input("Rows: "))
    for i in range(n, 0, -1):
        print(" " * (n - i) + "* " * i)
    ```
    
    Checked with n = 4: the output above. Row i (from n down to 1) has n − i spaces in front and i stars, each followed by a space, so each row moves one place to the right and is centred under the one above. *(½ input, 1 the loop counting down with `range(n, 0, -1)`, 1 the spaces, 1 the stars, ½ the output.)* (A nested loop that prints the spaces and the stars one at a time, with `end=""`, gets full marks too.)

### Question 34

This program should read a product code, print `Too short` if it has 3 characters or fewer, and otherwise print it in capitals with its length, and then the digits in it. Rewrite it after removing all the errors, and underline each correction. [4]

```python
code = input("Item code: ")
if len(code) =< 3
    print("Too short")
Else:
    print(code.upper(), len(code)
    for ch in code:
        if ch.isdigit:
            print(ch end="")
```

??? success "Show the answer"

    ```python
    code = input("Item code: ")
    if len(code) <= 3:
        print("Too short")
    else:
        print(code.upper(), len(code))
        for ch in code:
            if ch.isdigit():
                print(ch, end="")
    ```
    
    The six corrections *(½ each)*: `<=` for `=<`; the colon at the end of the `if` line; `else` in small letters; the closing bracket of the second `print()`; the brackets of `ch.isdigit()`; the comma in `print(ch, end="")`. *(1 for a program that then runs correctly.)*
    
    Checked: `sh42x` gives `SH42X 5` and then `42`; `ab` gives `Too short`. The missing brackets of `isdigit` are not a syntax error but a **logical** one: `if ch.isdigit:` tests the method itself, which is always true, so every character would be printed (`sh42x`).

### Question 35

Answer in one line each (1 mark each). [4]

(i) Name the five kinds of tokens in Python.  
(ii) Name the kind of each token in this line: `if`, `total`, `>=`, `500`, `:`

```python
if total >= 500:
```

(iii) What does IDLE stand for?  
(iv) Give one difference between IDLE's interactive mode and its script mode.

??? success "Show the answer"

    (i) Keywords, identifiers (names), literals, operators and punctuators (delimiters).
    
    (ii) `if` a keyword; `total` an identifier; `>=` an operator; `500` a literal; `:` a punctuator.
    
    (iii) **IDLE** stands for **Integrated Development and Learning Environment**.
    
    (iv) In **interactive** mode (the shell, with the `>>>` prompt) each statement runs as soon as it is typed, and is not saved; in **script** mode the whole program is written in a file, saved (as `.py`) and run together, with F5.

## Section E (2 × 5 = 10 marks)

### Question 36

(i) A car's alarm rings when a door is open **and** the engine is **not** running. Which two gates give this rule, and what is its expression (D: a door is open, E: the engine is running)? *(1)*  
(ii) A fire alarm sounds when the smoke sensor S **or** the heat sensor H gives 1. Name the gate and write its truth table. *(1)*  
(iii) to (v) Show how NOT, AND and OR can each be made using **only** NAND gates. Draw each circuit, and check the OR circuit with a truth table. *(3)* [5]

??? success "Show the answer"

    (i) An **AND** gate and a **NOT** gate: Alarm = **D · E'**. *(1)*
    
    (ii) An **OR** gate *(½)*:
    
    | S | H | Alarm |
    |:-:|:-:|:-:|
    | 0 | 0 | 0 |
    | 0 | 1 | 1 |
    | 1 | 0 | 1 |
    | 1 | 1 | 1 |
    
    *(½)*
    
    (iii)–(v)
    
    ![NOT, AND and OR made from NAND gates only](../assets/images/model-papers/hy2-q36-nand.png){ width=\"420\" }
    
    **NOT:** one NAND with its two inputs joined: (A · A)' = A'. **AND:** a NAND, and then a NAND used as a NOT: ((A · B)')' = A · B. **OR:** a NAND used as NOT on each input, and then a NAND: (A' · B')' = A + B, by De Morgan's law. *(½ each circuit.)*
    
    | A | B | A' | B' | (A' · B')' | A + B |
    |:-:|:-:|:-:|:-:|:-:|:-:|
    | 0 | 0 | 1 | 1 | 0 | 0 |
    | 0 | 1 | 1 | 0 | 1 | 1 |
    | 1 | 0 | 0 | 1 | 1 | 1 |
    | 1 | 1 | 0 | 0 | 1 | 1 |
    
    The last two columns are the same, so the circuit is an OR. *(1½: the table and the conclusion.)*

### Question 37

A mobile plan costs Rs 199 for up to 2 GB of data in a month. From 2 GB up to 5 GB, each extra GB costs Rs 50; above 5 GB, the bill is Rs 349 and Rs 80 for every GB after the fifth. Customers who have been with the company for 2 years or more get 10% off the bill. Write a program that reads the data used and the years, and prints the bill, or `Invalid data` if the data is less than 0. [5]

??? success "Show the answer"

    ```python
    gb = float(input("Data used in GB: "))
    years = int(input("Years with us: "))
    if gb < 0:
        print("Invalid data")
    else:
        if gb <= 2:
            bill = 199
        elif gb <= 5:
            bill = 199 + 50 * (gb - 2)
        else:
            bill = 349 + 80 * (gb - 5)
        if years >= 2:
            bill = bill - bill * 10 / 100
        print("Bill: Rs", round(bill, 2))
    ```
    
    Checked: 1.5 GB → Rs 199; 4 GB → Rs 299.0 (199 + 50 × 2); 5 GB → Rs 349.0; 7 GB → Rs 509.0 (349 + 80 × 2); 7 GB after 3 years → Rs 458.1 (509 − 50.9); 1 GB after 2 years → Rs 179.1; −1 GB → `Invalid data`. *(1 the inputs and the invalid case, 2 the three slabs in the right order, 1 the discount with its own `if`, 1 the output.)*

## The other papers

[Model paper 1: answers and marking points](paper-1-answers.md) · [Model paper 2](paper-2.md) · [Model paper 3](paper-3.md) · [Model paper 4](paper-4.md) · [Model paper 5](paper-5.md) · [Half-yearly paper 1](half-yearly-1.md)
