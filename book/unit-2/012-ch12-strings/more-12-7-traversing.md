# Online for 12.7: traversing a string

*Chapter 12 · section 12.7. The flowchart of every program of the section, NCERT's way of printing a string backwards, and the counter mistake run.*

## Flowcharts: every program of this section

Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Each character and its code (12.7) {#each}

*In the book: section 12.7.* Print each character of `"BLU"` with its code.

![Flowchart of Each character and its code (12.7): its path in orange](../../assets/images/ch12/c12-web-each-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for ch in "BLU":
 2      print(ch, ord(ch))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Take the items of "BLU" | 1: `for ch in "BLU":` |
| 3 | An item left? | 1: `for ch in "BLU":` |
| 4 | ch = the next item | 1: `for ch in "BLU":` |
| 5 | Print ch, ord(ch) | 2: `print(ch, ord(ch))` |

*The screen:*

```text
B 66
L 76
U 85
```

**Answer.** `for ch in "BLU"` takes the items of the string one by one.

### Positions with `for` (12.7) {#pos-for}

*In the book: section 12.7.* Print each position of `size = "XL"` with the character there, using `for` and `range(len(size))`.

![Flowchart of Positions with for (12.7): its path in orange](../../assets/images/ch12/c12-web-pos-for-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  size = "XL"
 2  for i in range(len(size)):
 3      print(i, size[i])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | size = "XL" | 1: `size = "XL"` |
| 3 | i = 0 | 2: `for i in range(len(size)):` |
| 4 | i < len(size)? | 2: `for i in range(len(size)):` |
| 5 | Print i, size[i] | 3: `print(i, size[i])` |
| 6 | i = i + 1 | 2: `for i in range(len(size)):` |

*The screen:*

```text
0 X
1 L
```

**Answer.** `range(len(size))` is drawn in its `while` form: `i` from 0 while `i < len(size)`.

### Positions with `while` (12.7) {#pos-while}

*In the book: section 12.7.* The same with a `while` loop.

![Flowchart of Positions with while (12.7): its path in orange](../../assets/images/ch12/c12-web-pos-while-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  size = "XL"
 2  i = 0
 3  while i < len(size):
 4      print(i, size[i])
 5      i = i + 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | size = "XL" i = 0 | 1: `size = "XL"`; 2: `i = 0` |
| 3 | i < len(size)? | 3: `while i < len(size):` |
| 4 | Print i, size[i] | 4: `print(i, size[i])` |
| 5 | i = i + 1 | 5: `i = i + 1` |

*The screen:*

```text
0 X
1 L
```

**Answer.** The same run as the `for` version: the start, the test and the update are written by hand.

### Count the digits, Pattern 1 (12.7) {#count-digits}

*In the book: section 12.7.* Count the digits in the product code `"TSH-BLU-M-0499"`.

![Flowchart of Count the digits, Pattern 1 (12.7): its path in orange](../../assets/images/ch12/c12-web-count-digits-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  digits = 0
 3  for ch in code:
 4      if ch.isdigit():
 5          digits = digits + 1
 6  print("Digits:", digits)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" digits = 0 | 1: `code = "TSH-BLU-M-0499"`; 2: `digits = 0` |
| 3 | Take the items of code | 3: `for ch in code:` |
| 4 | An item left? | 3: `for ch in code:` |
| 5 | ch = the next item | 3: `for ch in code:` |
| 6 | ch.isdigit()? | 4: `if ch.isdigit():` |
| 7 | digits = digits + 1 | 5: `digits = digits + 1` |
| 8 | Print "Digits:", digits | 6: `print("Digits:", digits)` |

*The screen:*

```text
Digits: 4
```

**Answer.** The counter starts before the loop; the decision adds 1 for each digit.

### The first digit, Pattern 2 (12.7) {#first-digit}

*In the book: section 12.7.* Find the position of the first digit in the product code `"TSH-BLU-M-0499"` (−1 if there is none).

![Flowchart of The first digit, Pattern 2 (12.7): its path in orange](../../assets/images/ch12/c12-web-first-digit-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  where = -1
 3  for i in range(len(code)):
 4      if code[i].isdigit():
 5          where = i
 6          break
 7  print("First digit at:", where)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" where = -1 | 1: `code = "TSH-BLU-M-0499"`; 2: `where = -1` |
| 3 | i = 0 | 3: `for i in range(len(code)):` |
| 4 | i < len(code)? | 3: `for i in range(len(code)):` |
| 5 | code[i].isdigit()? | 4: `if code[i].isdigit():` |
| 6 | where = i | 5: `where = i` |
| 7 | i = i + 1 | 3: `for i in range(len(code)):` |
| 8 | Print "First digit at:", where | 7: `print("First digit at:", where)` |

*The screen:*

```text
First digit at: 10
```

**Answer.** The `break` leaves the loop at the first digit: the boxes after it are never reached again.

## Explained: The counter mistake, run

Section 12.7 warns: the counter must get its first value **before** the loop. Here the mistake is made on purpose. The line `digits = 0` is inside the loop, so it runs on every iteration and wipes out the count. At the end the count is 1 if the **last** character is a digit, otherwise 0, whatever the code holds.

### The counter mistake, run (12.7) {#counter-wrong}

*Section 12.7, Common mistake.* Count the digits in a product code, **with the common mistake**: the counter is given its first value inside the loop.

![Flowchart of The counter mistake, run (12.7): the path of "TSH-BLU-M-0499" in orange](../../assets/images/ch12/c12-web-counter-wrong-path.png){ width="480" }

*The orange path is the run with the input "TSH-BLU-M-0499".*

```text
 1  code = input("Code: ")
 2  for ch in code:
 3      digits = 0
 4      if ch.isdigit():
 5          digits = digits + 1
 6  print("Digits:", digits)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input code | 1: `code = input("Code: ")` |
| 3 | Take the items of code | 2: `for ch in code:` |
| 4 | An item left? | 2: `for ch in code:` |
| 5 | ch = the next item | 2: `for ch in code:` |
| 6 | digits = 0 | 3: `digits = 0` |
| 7 | ch.isdigit()? | 4: `if ch.isdigit():` |
| 8 | digits = digits + 1 | 5: `digits = digits + 1` |
| 9 | Print "Digits:", digits | 6: `print("Digits:", digits)` |

*The screen for "TSH-BLU-M-0499":*

```text
Code: TSH-BLU-M-0499
Digits: 1
```

**Answer.** Box 5 (`digits = 0`) is inside the loop: the orange path passes it on every iteration.

*Other inputs:* "0499-TSH" → `Digits: 0`.

## Explained: NCERT's way: backwards by negative positions

NCERT prints a string backwards with a loop over the positions −1, −2, …, `-len(s)`: `range(-1, -len(s) - 1, -1)` starts at −1, steps by −1, and stops **before** `-len(s) - 1`. Nothing new is built: each character is printed as it is reached, with `end=""` so that they stay on one line (`end` is taught in Chapter 10). The last `print()` ends the line. The book prints the same program as Way 2 of Program 5 in section 12.9 ([its flowchart](more-12-9-programs.md#reverse2)).

### NCERT's reverse by negative positions (12.7) {#ncert-reverse}

*NCERT Program 8-3, in this book's words.* Read a string and print it backwards **without making a new string**, using negative positions.

![Flowchart of NCERT's reverse by negative positions (12.7): the path of "BLUE" in orange](../../assets/images/ch12/c12-web-ncert-reverse-path.png){ width="480" }

*The orange path is the run with the input "BLUE".*

```text
 1  s = input("Text: ")
 2  for i in range(-1, -len(s) - 1, -1):
 3      print(s[i], end="")
 4  print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | i = -1 | 2: `for i in range(-1, -len(s) - 1, -1):` |
| 4 | i > -len(s) - 1? | 2: `for i in range(-1, -len(s) - 1, -1):` |
| 5 | Print s[i], no new line | 3: `print(s[i], end="")` |
| 6 | i = i − 1 | 2: `for i in range(-1, -len(s) - 1, -1):` |
| 7 | Print: end the line | 4: `print()` |

*The screen for "BLUE":*

```text
Text: BLUE
EULB
```

**Answer.** `i` runs −1, −2, … down to `-len(s)`, so `s[i]` is the string backwards.

*Other inputs:* "Riya" → `ayiR`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
