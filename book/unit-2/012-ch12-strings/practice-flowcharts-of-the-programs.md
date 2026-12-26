# Practice: the flowcharts of the programs

*Chapter 12 · Practice, all sections. Every program of Chapter 12, in the sections and in the questions, with its flowchart, the program matched to the boxes, the screen and what other inputs give.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a string is drawn as three boxes: *take the items*, *an item left?*, and *ch = the next item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). A line such as `s = input("Sentence: ").strip()` is drawn as **two** boxes: the input, then the method that makes the tidied new string. Lines that follow each other with no decision between them may share one box. When a program stops with an error, the orange path ends at the box whose line Python could not carry out.

## The programs of the sections

**Sections 12.7 and 12.9.** Their programs are drawn on the page of their section; each link opens the flowchart.

| Program | Where in the book |
|---|---|
| [Each character and its code (12.7)](more-12-7-traversing.md#each) | Section 12.7 |
| [Positions with `for` (12.7)](more-12-7-traversing.md#pos-for) | Section 12.7 |
| [Positions with `while` (12.7)](more-12-7-traversing.md#pos-while) | Section 12.7 |
| [Count the digits, Pattern 1 (12.7)](more-12-7-traversing.md#count-digits) | Section 12.7 |
| [The first digit, Pattern 2 (12.7)](more-12-7-traversing.md#first-digit) | Section 12.7 |
| [Transform each character (12.9, `transform.py`)](more-12-9-programs.md#transform) | Section 12.9 |
| [Count each kind of character (12.9, `stats.py`)](more-12-9-programs.md#stats) | Section 12.9 |
| [Vowels and consonants (12.9, `vowels.py`)](more-12-9-programs.md#vowels) | Section 12.9 |
| [Count the words (12.9, `words.py`)](more-12-9-programs.md#words) | Section 12.9 |
| [Reverse a string with a loop (12.9, `reverse.py`)](more-12-9-programs.md#reverse) | Section 12.9, Program 5, Way 1 |
| [Reverse by negative positions, Way 2 (12.9, `reverse2.py`)](more-12-9-programs.md#reverse2) | Section 12.9, Program 5, Way 2 |
| [Palindrome by a slice (12.9, `palindrome1.py`)](more-12-9-programs.md#palindrome1) | Section 12.9 |
| [Palindrome by two positions (12.9, `palindrome2.py`)](more-12-9-programs.md#palindrome2) | Section 12.9 |
| [The order form (12.9, `order.py`)](more-12-9-programs.md#order) | Section 12.9 |

**The short programs of 12.1 to 12.6 and 12.8.** These programs show one idea each, line after line, without a loop or a decision, so each flowchart is one straight column; some stop with the error the section is about. One program, *A quote inside* (section 12.4), has a syntax error: Python runs none of its lines, so it has no path to draw.

| Program | Where in the book |
|---|---|
| [Lengths (12.1)](#d-lengths) | Section 12.1 |
| [Positions (12.2)](#d-positions) | Section 12.2 |
| [Position 14 (12.2)](#d-position-14) | Section 12.2 |
| [Change one character (12.3)](#d-change-one) | Section 12.3 |
| [A new string, not a changed one (12.3)](#d-new-string) | Section 12.3 |
| [Escape sequences (12.4)](#d-escapes) | Section 12.4 |
| [Join and repeat (12.5)](#d-join-repeat) | Section 12.5 |
| [Membership (12.5)](#d-membership) | Section 12.5 |
| [Codes and comparing (12.5)](#d-codes) | Section 12.5 |
| [Slices (12.6)](#d-slices) | Section 12.6 |
| [Steps (12.6)](#d-steps) | Section 12.6 |
| [Slices make changed copies (12.6)](#d-changed-copies) | Section 12.6 |
| [Keep the result (12.8)](#d-keep-result) | Section 12.8 |
| [index() of text not there (12.8)](#d-index-missing) | Section 12.8 |
| [The order form tidied (12.8)](#d-order-tidied) | Section 12.8 |

### Lengths (12.1) {#d-lengths}

*Section 12.1.* The program *Lengths*, as printed in section 12.1.

![Flowchart of Lengths (12.1): its path in orange](../../assets/images/ch12/c12-web-d-lengths-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  print(len(code))  # 14
 3  print(len("  riya sharma "))  # 14
 4  print(len(" "))  # 1
 5  print(len(""))  # 0
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print len(code) | 2: `print(len(code))  # 14` |
| 4 | Print len("  riya sharma ") | 3: `print(len("  riya sharma "))  # 14` |
| 5 | Print len(" ") | 4: `print(len(" "))  # 1` |
| 6 | Print len("") | 5: `print(len(""))  # 0` |

*The screen:*

```text
14
14
1
0
```

### Positions (12.2) {#d-positions}

*Section 12.2.* The program *Positions*, as printed in section 12.2.

![Flowchart of Positions (12.2): its path in orange](../../assets/images/ch12/c12-web-d-positions-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  print(code[0])  # T
 3  print(code[8])  # M
 4  print(code[13])  # 9
 5  print(code[-1])  # 9
 6  print(code[-14])  # T
 7  print(code[len(code) - 1])  # 9
 8  print(code[2 + 2])  # B
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print code[0] | 2: `print(code[0])  # T` |
| 4 | Print code[8] | 3: `print(code[8])  # M` |
| 5 | Print code[13] | 4: `print(code[13])  # 9` |
| 6 | Print code[-1] | 5: `print(code[-1])  # 9` |
| 7 | Print code[-14] | 6: `print(code[-14])  # T` |
| 8 | Print code[len(code) - 1] | 7: `print(code[len(code) - 1])  # 9` |
| 9 | Print code[2 + 2] | 8: `print(code[2 + 2])  # B` |

*The screen:*

```text
T
M
9
9
T
9
B
```

### Position 14 (12.2) {#d-position-14}

*Section 12.2.* The program *Position 14*, as printed in section 12.2.

![Flowchart of Position 14 (12.2): its path in orange](../../assets/images/ch12/c12-web-d-position-14-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 3: Python cannot carry out that line and stops with `IndexError: string index out of range`.*

```text
 1  code = "TSH-BLU-M-0499"
 2  print(code[14])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print code[14] | 2: `print(code[14])` |

*The screen:*

```text
IndexError: string index out of range
```

### Change one character (12.3) {#d-change-one}

*Section 12.3.* The program *Change one character*, as printed in section 12.3.

![Flowchart of Change one character (12.3): its path in orange](../../assets/images/ch12/c12-web-d-change-one-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 2: Python cannot carry out that line and stops with `TypeError: 'str' object does not support item assignment`.*

```text
 1  code = "TSH-BLU-M-0499"
 2  code[0] = "P"
 3  print(code)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" code[0] = "P" | 1: `code = "TSH-BLU-M-0499"`; 2: `code[0] = "P"` |
| 3 | Print code | 3: `print(code)` |

*The screen:*

```text
TypeError: 'str' object does not support item assignment
```

### A new string, not a changed one (12.3) {#d-new-string}

*Section 12.3.* The program *A new string, not a changed one*, as printed in section 12.3.

![Flowchart of A new string, not a changed one (12.3): its path in orange](../../assets/images/ch12/c12-web-d-new-string-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  old = code
 3  code = "PSH-BLU-M-0499"
 4  print(code)  # PSH-BLU-M-0499
 5  print(old)  # TSH-BLU-M-0499
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" old = code code = "PSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"`; 2: `old = code`; 3: `code = "PSH-BLU-M-0499"` |
| 3 | Print code | 4: `print(code)  # PSH-BLU-M-0499` |
| 4 | Print old | 5: `print(old)  # TSH-BLU-M-0499` |

*The screen:*

```text
PSH-BLU-M-0499
TSH-BLU-M-0499
```

### Escape sequences (12.4) {#d-escapes}

*Section 12.4.* The program *Escape sequences*, as printed in section 12.4.

![Flowchart of Escape sequences (12.4): its path in orange](../../assets/images/ch12/c12-web-d-escapes-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  print("Line 1\nLine 2")  # \n: a new line
 2  print("Size\tPrice")  # \t: a tab
 3  print("M\t499")  # \t: a tab
 4  print('It\'s open')  # \': a quote
 5  print("Say \"Hi\"")  # \": a quote
 6  print("C:\\orders")  # \\: one backslash
 7  print(len("A\nB"))  # \n counts as 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print "Line 1\nLine 2" | 1: `print("Line 1\nLine 2")  # \n: a new line` |
| 3 | Print "Size\tPrice" | 2: `print("Size\tPrice")  # \t: a tab` |
| 4 | Print "M\t499" | 3: `print("M\t499")  # \t: a tab` |
| 5 | Print "It"s open" | 4: `print('It\'s open')  # \': a quote` |
| 6 | Print "Say "Hi"" | 5: `print("Say \"Hi\"")  # \": a quote` |
| 7 | Print "C:\\orders" | 6: `print("C:\\orders")  # \\: one backslash` |
| 8 | Print len("A\nB") | 7: `print(len("A\nB"))  # \n counts as 1` |

*The screen:*

```text
Line 1
Line 2
Size	Price
M	499
It's open
Say "Hi"
C:\orders
3
```

### Join and repeat (12.5) {#d-join-repeat}

*Section 12.5.* The program *Join and repeat*, as printed in section 12.5.

![Flowchart of Join and repeat (12.5): its path in orange](../../assets/images/ch12/c12-web-d-join-repeat-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  first = "Riya"
 2  last = "Sharma"
 3  print(first + last)  # RiyaSharma
 4  print(first + " " + last)  # Riya Sharma
 5  print("-" * 12)  # ------------
 6  print("Ab" * 3)  # AbAbAb
 7  print("Ab" * 0 == "")  # True
 8  print("Rs " + str(499))  # Rs 499
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | first = "Riya" last = "Sharma" | 1: `first = "Riya"`; 2: `last = "Sharma"` |
| 3 | Print first + last | 3: `print(first + last)  # RiyaSharma` |
| 4 | Print first + " " + last | 4: `print(first + " " + last)  # Riya Sharma` |
| 5 | Print "-" × 12 | 5: `print("-" * 12)  # ------------` |
| 6 | Print "Ab" × 3 | 6: `print("Ab" * 3)  # AbAbAb` |
| 7 | Print "Ab" × 0 == "" | 7: `print("Ab" * 0 == "")  # True` |
| 8 | Print "Rs " + str(499) | 8: `print("Rs " + str(499))  # Rs 499` |

*The screen:*

```text
RiyaSharma
Riya Sharma
------------
AbAbAb
True
Rs 499
```

### Membership (12.5) {#d-membership}

*Section 12.5.* The program *Membership*, as printed in section 12.5.

![Flowchart of Membership (12.5): its path in orange](../../assets/images/ch12/c12-web-d-membership-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  print("BLU" in code)  # True
 3  print("blu" in code)  # False
 4  print("BM" in code)  # False
 5  print("RED" not in code)  # True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print "BLU" in code | 2: `print("BLU" in code)  # True` |
| 4 | Print "blu" in code | 3: `print("blu" in code)  # False` |
| 5 | Print "BM" in code | 4: `print("BM" in code)  # False` |
| 6 | Print "RED" not in code | 5: `print("RED" not in code)  # True` |

*The screen:*

```text
True
False
False
True
```

### Codes and comparing (12.5) {#d-codes}

*Section 12.5.* The program *Codes and comparing*, as printed in section 12.5.

![Flowchart of Codes and comparing (12.5): its path in orange](../../assets/images/ch12/c12-web-d-codes-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  print(ord("A"), ord("a"))  # 65 97
 2  print(ord("0"), ord(" "))  # 48 32
 3  print(chr(66), chr(98))  # B b
 4  print("apple" < "banana")  # True
 5  print("Zebra" < "apple")  # True
 6  print("10" < "9")  # True
 7  print("cap" < "caps")  # True
 8  print("Cap" == "cap")  # False
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print ord("A"), ord("a") | 1: `print(ord("A"), ord("a"))  # 65 97` |
| 3 | Print ord("0"), ord(" ") | 2: `print(ord("0"), ord(" "))  # 48 32` |
| 4 | Print chr(66), chr(98) | 3: `print(chr(66), chr(98))  # B b` |
| 5 | Print "apple" < "banana" | 4: `print("apple" < "banana")  # True` |
| 6 | Print "Zebra" < "apple" | 5: `print("Zebra" < "apple")  # True` |
| 7 | Print "10" < "9" | 6: `print("10" < "9")  # True` |
| 8 | Print "cap" < "caps" | 7: `print("cap" < "caps")  # True` |
| 9 | Print "Cap" == "cap" | 8: `print("Cap" == "cap")  # False` |

*The screen:*

```text
65 97
48 32
B b
True
True
True
True
False
```

### Slices (12.6) {#d-slices}

*Section 12.6.* The program *Slices*, as printed in section 12.6.

![Flowchart of Slices (12.6): its path in orange](../../assets/images/ch12/c12-web-d-slices-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  print(code[0:3])  # TSH
 3  print(code[:3])  # TSH
 4  print(code[4:7])  # BLU
 5  print(code[8])  # M
 6  print(code[10:])  # 0499
 7  print(code[-4:])  # 0499
 8  print(code[-4:-1])  # 049
 9  print(code[10:100])  # 0499
10  print(code[7:2] == "")  # True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print code[0:3] | 2: `print(code[0:3])  # TSH` |
| 4 | Print code[:3] | 3: `print(code[:3])  # TSH` |
| 5 | Print code[4:7] | 4: `print(code[4:7])  # BLU` |
| 6 | Print code[8] | 5: `print(code[8])  # M` |
| 7 | Print code[10:] | 6: `print(code[10:])  # 0499` |
| 8 | Print code[-4:] | 7: `print(code[-4:])  # 0499` |
| 9 | Print code[-4:-1] | 8: `print(code[-4:-1])  # 049` |
| 10 | Print code[10:100] | 9: `print(code[10:100])  # 0499` |
| 11 | Print code[7:2] == "" | 10: `print(code[7:2] == "")  # True` |

*The screen:*

```text
TSH
TSH
BLU
M
0499
0499
049
0499
True
```

### Steps (12.6) {#d-steps}

*Section 12.6.* The program *Steps*, as printed in section 12.6.

![Flowchart of Steps (12.6): its path in orange](../../assets/images/ch12/c12-web-d-steps-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  print(code[0:7:2])  # THBU
 3  print(code[::3])  # T-U-9
 4  print(code[::-1])  # 9940-M-ULB-HST
 5  print(code[6:3:-1])  # ULB
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print code[0:7:2] | 2: `print(code[0:7:2])  # THBU` |
| 4 | Print code[::3] | 3: `print(code[::3])  # T-U-9` |
| 5 | Print code[::-1] | 4: `print(code[::-1])  # 9940-M-ULB-HST` |
| 6 | Print code[6:3:-1] | 5: `print(code[6:3:-1])  # ULB` |

*The screen:*

```text
THBU
T-U-9
9940-M-ULB-HST
ULB
```

### Slices make changed copies (12.6) {#d-changed-copies}

*Section 12.6.* The program *Slices make changed copies*, as printed in section 12.6.

![Flowchart of Slices make changed copies (12.6): its path in orange](../../assets/images/ch12/c12-web-d-changed-copies-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  code = "TSH-BLU-M-0499"
 2  n = 3
 3  short = code[:n] + code[n + 1:]
 4  print(short)  # TSHBLU-M-0499
 5  print(code)  # TSH-BLU-M-0499
 6  polo = "P" + code[1:]
 7  print(polo)  # PSH-BLU-M-0499
 8  code = polo
 9  print(code)  # PSH-BLU-M-0499
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" n = 3 short = code[:n] + code[n + 1:] | 1: `code = "TSH-BLU-M-0499"`; 2: `n = 3`; 3: `short = code[:n] + code[n + 1:]` |
| 3 | Print short | 4: `print(short)  # TSHBLU-M-0499` |
| 4 | Print code | 5: `print(code)  # TSH-BLU-M-0499` |
| 5 | polo = "P" + code[1:] | 6: `polo = "P" + code[1:]` |
| 6 | Print polo | 7: `print(polo)  # PSH-BLU-M-0499` |
| 7 | code = polo | 8: `code = polo` |
| 8 | Print code | 9: `print(code)  # PSH-BLU-M-0499` |

*The screen:*

```text
TSHBLU-M-0499
TSH-BLU-M-0499
PSH-BLU-M-0499
PSH-BLU-M-0499
```

### Keep the result (12.8) {#d-keep-result}

*Section 12.8.* The program *Keep the result*, as printed in section 12.8.

![Flowchart of Keep the result (12.8): its path in orange](../../assets/images/ch12/c12-web-d-keep-result-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  coupon = " save10"
 2  coupon.upper()
 3  print("[" + coupon + "]")  # [ save10]
 4  coupon = coupon.strip().upper()
 5  print("[" + coupon + "]")  # [SAVE10]
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | coupon = " save10" coupon.upper() (result not kept) | 1: `coupon = " save10"`; 2: `coupon.upper()` |
| 3 | Print "[" + coupon + "]" | 3: `print("[" + coupon + "]")  # [ save10]` |
| 4 | coupon = coupon.strip().upper() | 4: `coupon = coupon.strip().upper()` |
| 5 | Print "[" + coupon + "]" | 5: `print("[" + coupon + "]")  # [SAVE10]` |

*The screen:*

```text
[ save10]
[SAVE10]
```

### index() of text not there (12.8) {#d-index-missing}

*Section 12.8.* The program *index() of text not there*, as printed in section 12.8.

![Flowchart of index() of text not there (12.8): its path in orange](../../assets/images/ch12/c12-web-d-index-missing-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 4: Python cannot carry out that line and stops with `ValueError: substring not found`.*

```text
 1  code = "TSH-BLU-M-0499"
 2  print(code.find("RED"))
 3  print(code.index("RED"))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | code = "TSH-BLU-M-0499" | 1: `code = "TSH-BLU-M-0499"` |
| 3 | Print code.find("RED") | 2: `print(code.find("RED"))` |
| 4 | Print code.index("RED") | 3: `print(code.index("RED"))` |

*The screen:*

```text
-1
ValueError: substring not found
```

### The order form tidied (12.8) {#d-order-tidied}

*Section 12.8.* The program *The order form tidied*, as printed in section 12.8.

![Flowchart of The order form tidied (12.8): its path in orange](../../assets/images/ch12/c12-web-d-order-tidied-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  name = "  riya sharma "
 2  print(name.strip().title())  # Riya Sharma
 3  phone = "98765 43210".replace(" ", "")
 4  print(phone, phone.isdigit())  # 9876543210 True
 5  print(len(phone) == 10)  # True
 6  c = " save10".strip().upper()
 7  print(c, c.startswith("SAVE"))  # SAVE10 True
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | name = "  riya sharma " | 1: `name = "  riya sharma "` |
| 3 | Print name.strip().title() | 2: `print(name.strip().title())  # Riya Sharma` |
| 4 | phone = "98765 43210".replace(" ", "") | 3: `phone = "98765 43210".replace(" ", "")` |
| 5 | Print phone, phone.isdigit() | 4: `print(phone, phone.isdigit())  # 9876543210 True` |
| 6 | Print len(phone) == 10 | 5: `print(len(phone) == 10)  # True` |
| 7 | c = " save10".strip().upper() | 6: `c = " save10".strip().upper()` |
| 8 | Print c, c.startswith("SAVE") | 7: `print(c, c.startswith("SAVE"))  # SAVE10 True` |

*The screen:*

```text
Riya Sharma
9876543210 True
True
SAVE10 True
```

## The programs of the questions

Every question with a program, under the numbers of the book, the Check yourself question first. The other questions ask for a value or an explanation (such as `code[-4]` or "what is slicing?"); they have no program to draw.

| Question | Where in the book |
|---|---|
| [Check yourself 12.7 (1): the characters at even positions](#cy-even) | Check yourself 12.7 (1) |
| [Q5: slices and methods of "Cbse2026"](#q5) | Q5 [2] |
| [Q6: a new string built in three ways](#q6) | Q6 [3] |
| [Q7: every vowel replaced by *](#q7) | Q7 [3] |
| [Q8: how many times a character appears](#q8) | Q8 [3] |
| [Q9: each letter moved to the next one](#q9) | Q9 [2] |
| [Q10: two characters of every second position](#q10) | Q10 [2] |
| [Q12: even positions, then odd positions](#q12) | Q12 [2] |
| [Q13: forward and backward positions](#q13) | Q13 [2] |
| [Q16: the first letter of every word a capital](#q16) | Q16 [3] |
| [Q17: delete every copy of a character](#q17) | Q17 [3] |
| [Q18: the sum of the digits](#q18) | Q18 [3] |
| [Q19: every blank a hyphen, two ways](#q19) | Q19 [2] |
| [Q20: words that start with a capital](#q20) | Q20 [3] |
| [Q21: strong or weak password](#q21) | Q21 [3] |
| [Q23: capitals, small letters, digits and words](#q23) | Q23 [4] |
| [Q24: the initials of a full name](#q24) | Q24 [3] |

### Check yourself 12.7 (1): the characters at even positions {#cy-even}

*Check yourself 12.7 (1).* Write a program to print only the characters at even positions (0, 2, 4 …) of `s = "SHIRTS"`, one per line.

![Flowchart of Check yourself 12.7 (1): the characters at even positions: its path in orange](../../assets/images/ch12/c12-web-cy-even-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "SHIRTS"
 2  for i in range(len(s)):
 3      if i % 2 == 0:
 4          print(s[i])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "SHIRTS" | 1: `s = "SHIRTS"` |
| 3 | i = 0 | 2: `for i in range(len(s)):` |
| 4 | i < len(s)? | 2: `for i in range(len(s)):` |
| 5 | i % 2 == 0? | 3: `if i % 2 == 0:` |
| 6 | Print s[i] | 4: `print(s[i])` |
| 7 | i = i + 1 | 2: `for i in range(len(s)):` |

*The screen:*

```text
S
I
T
```

**Answer.** The `for` over `range(len(s))` is drawn in its `while` form: `i` starts at 0, the test `i < len(s)`, the update `i = i + 1`. The decision `i % 2 == 0` lets only positions 0, 2 and 4 reach the output box: `S`, `I`, `T`.

### Q5: slices and methods of "Cbse2026" {#q5}

*Q5 [2].* Predict the output: `s = "Cbse2026"` / `print(s[:4].upper(), s[4:])` / `print(s[::-1], len(s))` / `print(s[-3:], s.isalnum())`.

![Flowchart of Q5: slices and methods of "Cbse2026": its path in orange](../../assets/images/ch12/c12-web-q5-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "Cbse2026"
 2  print(s[:4].upper(), s[4:])
 3  print(s[::-1], len(s))
 4  print(s[-3:], s.isalnum())
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "Cbse2026" | 1: `s = "Cbse2026"` |
| 3 | Print s[:4].upper(), s[4:] | 2: `print(s[:4].upper(), s[4:])` |
| 4 | Print s[::-1], len(s) | 3: `print(s[::-1], len(s))` |
| 5 | Print s[-3:], s.isalnum() | 4: `print(s[-3:], s.isalnum())` |

*The screen:*

```text
CBSE 2026
6202esbC 8
026 True
```

**Answer.** A program without a loop or a decision is one straight column: each box runs once, in order. `s[:4]` is `"Cbse"`, made capitals; `s[4:]` is `"2026"`; the reverse of the whole string and its length 8; the last three characters, and `True`, because every character is a letter or a digit.

### Q6: a new string built in three ways {#q6}

*Q6 [3].* Predict the output: `s = "Ab2#c"` / `r = ""` / `for ch in s:` / `if ch.isupper():` `r = r + "*"` / `elif ch.isdigit():` `r = r + ch * 2` / `elif ch.isalpha():` `r = ch + r` / `else:` `r = r + "-"` / `print(r)`.

![Flowchart of Q6: a new string built in three ways: its path in orange](../../assets/images/ch12/c12-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "Ab2#c"
 2  r = ""
 3  for ch in s:
 4      if ch.isupper():
 5          r = r + "*"
 6      elif ch.isdigit():
 7          r = r + ch * 2
 8      elif ch.isalpha():
 9          r = ch + r
10      else:
11          r = r + "-"
12  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "Ab2#c" r = "" | 1: `s = "Ab2#c"`; 2: `r = ""` |
| 3 | Take the items of s | 3: `for ch in s:` |
| 4 | An item left? | 3: `for ch in s:` |
| 5 | ch = the next item | 3: `for ch in s:` |
| 6 | ch.isupper()? | 4: `if ch.isupper():` |
| 7 | r = r + "*" | 5: `r = r + "*"` |
| 8 | ch.isdigit()? | 6: `elif ch.isdigit():` |
| 9 | r = r + ch × 2 | 7: `r = r + ch * 2` |
| 10 | ch.isalpha()? | 8: `elif ch.isalpha():` |
| 11 | r = ch + r | 9: `r = ch + r` |
| 12 | r = r + "-" | 11: `r = r + "-"` |
| 13 | Print r | 12: `print(r)` |

*The screen:*

```text
cb*22-
```

**Answer.** `cb*22-`. Follow the orange path five times round the loop: `A` takes the first branch (`*`), `b` the third, which puts it **in front** (`b*`), `2` the second (`b*22`), `#` the `else` (`b*22-`), `c` the third again (`cb*22-`).

### Q7: every vowel replaced by * {#q7}

*Q7 [3].* Write a program that reads a string and prints it with every vowel replaced by `*`.

![Flowchart of Q7: every vowel replaced by *: the path of "Strings are fun" in orange](../../assets/images/ch12/c12-web-q7-path.png){ width="480" }

*The orange path is the run with the input "Strings are fun".*

```text
 1  s = input("Text: ")
 2  r = ""
 3  for ch in s:
 4      if ch.lower() in "aeiou":
 5          r = r + "*"
 6      else:
 7          r = r + ch
 8  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | r = "" | 2: `r = ""` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | ch.lower() in "aeiou"? | 4: `if ch.lower() in "aeiou":` |
| 8 | r = r + "*" | 5: `r = r + "*"` |
| 9 | r = r + ch | 7: `r = r + ch` |
| 10 | Print r | 8: `print(r)` |

*The screen for "Strings are fun":*

```text
Text: Strings are fun
Str*ngs *r* f*n
```

**Answer.** The decision tests the small-letter form of each character, so capital vowels are caught too; the new string `r` is built up one character at a time, because the old one cannot be changed.

*Other inputs:* "AEIOU xyz" → `***** xyz`.

### Q8: how many times a character appears {#q8}

*Q8 [3].* Write a program that reads a string and a character, and prints how many times the character appears in the string, without using `count()`.

![Flowchart of Q8: how many times a character appears: the path of "banana", "a" in orange](../../assets/images/ch12/c12-web-q8-path.png){ width="480" }

*The orange path is the run with the input "banana", "a".*

```text
 1  s = input("Text: ")
 2  c = input("Character: ")
 3  n = 0
 4  for ch in s:
 5      if ch == c:
 6          n = n + 1
 7  print(c, "appears", n, "times")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s, c | 1: `s = input("Text: ")`; 2: `c = input("Character: ")` |
| 3 | n = 0 | 3: `n = 0` |
| 4 | Take the items of s | 4: `for ch in s:` |
| 5 | An item left? | 4: `for ch in s:` |
| 6 | ch = the next item | 4: `for ch in s:` |
| 7 | ch == c? | 5: `if ch == c:` |
| 8 | n = n + 1 | 6: `n = n + 1` |
| 9 | Print c, "appears", n, "times" | 7: `print(c, "appears", n, "times")` |

*The screen for "banana", "a":*

```text
Text: banana
Character: a
a appears 3 times
```

**Answer.** Pattern 1, count while you go: `n` starts at 0 before the loop and goes up by 1 each time the decision says Yes. `s.count(c)` gives the same number.

*Other inputs:* "shirts", "z" → `z appears 0 times`.

### Q9: each letter moved to the next one {#q9}

*Q9 [2].* Predict the output: `s = "HAL 9000"` / `r = ""` / `for ch in s:` / `if ch.isalpha():` `r = r + chr(ord(ch) + 1)` / `else:` `r = r + ch` / `print(r)`.

![Flowchart of Q9: each letter moved to the next one: its path in orange](../../assets/images/ch12/c12-web-q9-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "HAL 9000"
 2  r = ""
 3  for ch in s:
 4      if ch.isalpha():
 5          r = r + chr(ord(ch) + 1)
 6      else:
 7          r = r + ch
 8  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "HAL 9000" r = "" | 1: `s = "HAL 9000"`; 2: `r = ""` |
| 3 | Take the items of s | 3: `for ch in s:` |
| 4 | An item left? | 3: `for ch in s:` |
| 5 | ch = the next item | 3: `for ch in s:` |
| 6 | ch.isalpha()? | 4: `if ch.isalpha():` |
| 7 | r = r + chr(ord(ch) + 1) | 5: `r = r + chr(ord(ch) + 1)` |
| 8 | r = r + ch | 7: `r = r + ch` |
| 9 | Print r | 8: `print(r)` |

*The screen:*

```text
IBM 9000
```

**Answer.** `IBM 9000`. Each letter takes the Yes arrow, where `chr(ord(ch) + 1)` is the next character in the code list: H, A, L become I, B, M. The space and the digits take the No arrow and are copied as they are.

### Q10: two characters of every second position {#q10}

*Q10 [2].* Predict the output: `s = "PROGRAM"` / `i = 0` / `r = ""` / `while i < len(s) - 3:` `r = r + s[i] * 2` / `i = i + 2` / `print(r)`.

![Flowchart of Q10: two characters of every second position: its path in orange](../../assets/images/ch12/c12-web-q10-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "PROGRAM"
 2  i = 0
 3  r = ""
 4  while i < len(s) - 3:
 5      r = r + s[i] * 2
 6      i = i + 2
 7  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "PROGRAM" i = 0 r = "" | 1: `s = "PROGRAM"`; 2: `i = 0`; 3: `r = ""` |
| 3 | i < len(s) - 3? | 4: `while i < len(s) - 3:` |
| 4 | r = r + s[i] × 2 i = i + 2 | 5: `r = r + s[i] * 2`; 6: `i = i + 2` |
| 5 | Print r | 7: `print(r)` |

*The screen:*

```text
PPOO
```

**Answer.** `PPOO`. `len(s) - 3` is 4, so the decision says Yes for `i` = 0 (`PP`) and `i` = 2 (`OO`); when `i` is 4 it says No, and the loop ends before the end of the string.

### Q12: even positions, then odd positions {#q12}

*Q12 [2].* Write a program that reads a string and prints a new string made of its characters at even positions followed by those at odd positions. For `ABCDEFG` it prints `ACEGBDF`.

![Flowchart of Q12: even positions, then odd positions: the path of "ABCDEFG" in orange](../../assets/images/ch12/c12-web-q12-path.png){ width="480" }

*The orange path is the run with the input "ABCDEFG".*

```text
 1  s = input("Text: ")
 2  even = odd = ""
 3  for i in range(len(s)):
 4      if i % 2 == 0:
 5          even = even + s[i]
 6      else:
 7          odd = odd + s[i]
 8  print(even + odd)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | even = odd = "" | 2: `even = odd = ""` |
| 4 | i = 0 | 3: `for i in range(len(s)):` |
| 5 | i < len(s)? | 3: `for i in range(len(s)):` |
| 6 | i % 2 == 0? | 4: `if i % 2 == 0:` |
| 7 | even = even + s[i] | 5: `even = even + s[i]` |
| 8 | odd = odd + s[i] | 7: `odd = odd + s[i]` |
| 9 | i = i + 1 | 3: `for i in range(len(s)):` |
| 10 | Print even + odd | 8: `print(even + odd)` |

*The screen for "ABCDEFG":*

```text
Text: ABCDEFG
ACEGBDF
```

**Answer.** The decision `i % 2 == 0` sends each character to `even` or to `odd`; the two are joined once, after the loop. `s[::2] + s[1::2]` gives the same.

*Other inputs:* "Riya" → `Ryia`; "" → nothing printed.

### Q13: forward and backward positions {#q13}

*Q13 [2].* Write a program that reads a string and prints each character with its forward and its backward position.

![Flowchart of Q13: forward and backward positions: the path of "CAP" in orange](../../assets/images/ch12/c12-web-q13-path.png){ width="480" }

*The orange path is the run with the input "CAP".*

```text
 1  s = input("Text: ")
 2  n = len(s)
 3  for i in range(n):
 4      print(s[i], i, i - n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | n = len(s) | 2: `n = len(s)` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Print s[i], i, i - n | 4: `print(s[i], i, i - n)` |
| 7 | i = i + 1 | 3: `for i in range(n):` |

*The screen for "CAP":*

```text
Text: CAP
C 0 -3
A 1 -2
P 2 -1
```

**Answer.** One output box inside the loop: `i` is the forward position, `i - n` the backward one (the position minus the length).

*Other inputs:* "Hi!" → `H 0 -3` / `i 1 -2` / `! 2 -1`.

### Q16: the first letter of every word a capital {#q16}

*Q16 [3].* Without using `title()`, write a program that reads a line and makes the first letter of every word a capital.

![Flowchart of Q16: the first letter of every word a capital: the path of "two blue shirts" in orange](../../assets/images/ch12/c12-web-q16-path.png){ width="480" }

*The orange path is the run with the input "two blue shirts".*

```text
 1  s = input("Line: ")
 2  r = ""
 3  prev = " "
 4  for ch in s:
 5      if prev == " ":
 6          r = r + ch.upper()
 7      else:
 8          r = r + ch
 9      prev = ch
10  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Line: ")` |
| 3 | r = "" prev = " " | 2: `r = ""`; 3: `prev = " "` |
| 4 | Take the items of s | 4: `for ch in s:` |
| 5 | An item left? | 4: `for ch in s:` |
| 6 | ch = the next item | 4: `for ch in s:` |
| 7 | prev == " "? | 5: `if prev == " ":` |
| 8 | r = r + ch.upper() | 6: `r = r + ch.upper()` |
| 9 | r = r + ch | 8: `r = r + ch` |
| 10 | prev = ch | 9: `prev = ch` |
| 11 | Print r | 10: `print(r)` |

*The screen for "two blue shirts":*

```text
Line: two blue shirts
Two Blue Shirts
```

**Answer.** `prev` holds the character before `ch`. It starts as a space, so the first letter takes the Yes arrow too. After a space the letter is made a capital; every other character is copied as it is. Unlike `title()`, the program does not make the letter after an apostrophe a capital: `riya's` stays `Riya's`.

*Other inputs:* "riya's blue cap" → `Riya's Blue Cap`.

### Q17: delete every copy of a character {#q17}

*Q17 [3].* Write a program that reads a string and a character, and prints the string with every occurrence of the character removed.

![Flowchart of Q17: delete every copy of a character: the path of "banana", "a" in orange](../../assets/images/ch12/c12-web-q17-path.png){ width="480" }

*The orange path is the run with the input "banana", "a".*

```text
 1  s = input("Text: ")
 2  c = input("Character: ")
 3  r = ""
 4  for ch in s:
 5      if ch != c:
 6          r = r + ch
 7  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s, c | 1: `s = input("Text: ")`; 2: `c = input("Character: ")` |
| 3 | r = "" | 3: `r = ""` |
| 4 | Take the items of s | 4: `for ch in s:` |
| 5 | An item left? | 4: `for ch in s:` |
| 6 | ch = the next item | 4: `for ch in s:` |
| 7 | ch ≠ c? | 5: `if ch != c:` |
| 8 | r = r + ch | 6: `r = r + ch` |
| 9 | Print r | 7: `print(r)` |

*The screen for "banana", "a":*

```text
Text: banana
Character: a
bnn
```

**Answer.** Every character that is **not** `c` takes the Yes arrow and is copied into the new string `r`; a `c` takes the No arrow and is left out. `s.replace(c, "")` gives the same.

*Other inputs:* "banana", "z" → `banana`.

### Q18: the sum of the digits {#q18}

*Q18 [3].* Write a program that reads a string and prints the sum of the digits in it.

![Flowchart of Q18: the sum of the digits: the path of "Order 2026 item 7" in orange](../../assets/images/ch12/c12-web-q18-path.png){ width="480" }

*The orange path is the run with the input "Order 2026 item 7".*

```text
 1  s = input("Text: ")
 2  total = 0
 3  for ch in s:
 4      if ch.isdigit():
 5          total = total + int(ch)
 6  print("Sum of digits:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | ch.isdigit()? | 4: `if ch.isdigit():` |
| 8 | total = total + int(ch) | 5: `total = total + int(ch)` |
| 9 | Print "Sum of digits:", total | 6: `print("Sum of digits:", total)` |

*The screen for "Order 2026 item 7":*

```text
Text: Order 2026 item 7
Sum of digits: 17
```

**Answer.** Only a digit takes the Yes arrow, where `int(ch)` turns it into its number before it is added: 2 + 0 + 2 + 6 + 7 is 17. A string without digits gives 0.

*Other inputs:* "no digits" → `Sum of digits: 0`.

### Q19: every blank a hyphen, two ways {#q19}

*Q19 [2].* Write a program that reads a line and prints it with every blank (space) replaced by a hyphen, in two ways: with a method, and with a loop.

![Flowchart of Q19: every blank a hyphen, two ways: the path of "Two blue shirts" in orange](../../assets/images/ch12/c12-web-q19-path.png){ width="480" }

*The orange path is the run with the input "Two blue shirts".*

```text
 1  s = input("Line: ")
 2  print(s.replace(" ", "-"))
 3  r = ""
 4  for ch in s:
 5      if ch == " ":
 6          r = r + "-"
 7      else:
 8          r = r + ch
 9  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Line: ")` |
| 3 | Print s.replace(" ", "-") | 2: `print(s.replace(" ", "-"))` |
| 4 | r = "" | 3: `r = ""` |
| 5 | Take the items of s | 4: `for ch in s:` |
| 6 | An item left? | 4: `for ch in s:` |
| 7 | ch = the next item | 4: `for ch in s:` |
| 8 | ch == " "? | 5: `if ch == " ":` |
| 9 | r = r + "-" | 6: `r = r + "-"` |
| 10 | r = r + ch | 8: `r = r + ch` |
| 11 | Print r | 9: `print(r)` |

*The screen for "Two blue shirts":*

```text
Line: Two blue shirts
Two-blue-shirts
Two-blue-shirts
```

**Answer.** Box 3, the first output, is `replace()` in one step; the loop after it builds the same string a character at a time. The two output boxes print the same line.

*Other inputs:* "one" → `one` / `one`.

### Q20: words that start with a capital {#q20}

*Q20 [3].* Without using `split()`, write a program that counts the words of a sentence that start with a capital letter.

![Flowchart of Q20: words that start with a capital: the path of "Riya ordered Two Blue shirts" in orange](../../assets/images/ch12/c12-web-q20-path.png){ width="480" }

*The orange path is the run with the input "Riya ordered Two Blue shirts".*

```text
 1  s = input("Sentence: ")
 2  n = 0
 3  for i in range(len(s)):
 4      if s[i].isupper():
 5          if i == 0 or s[i - 1] == " ":
 6              n = n + 1
 7  print("Words with a capital:", n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ")` |
| 3 | n = 0 | 2: `n = 0` |
| 4 | i = 0 | 3: `for i in range(len(s)):` |
| 5 | i < len(s)? | 3: `for i in range(len(s)):` |
| 6 | s[i].isupper()? | 4: `if s[i].isupper():` |
| 7 | i == 0 or s[i - 1] == " "? | 5: `if i == 0 or s[i - 1] == " ":` |
| 8 | n = n + 1 | 6: `n = n + 1` |
| 9 | i = i + 1 | 3: `for i in range(len(s)):` |
| 10 | Print "Words with a capital:", n | 7: `print("Words with a capital:", n)` |

*The screen for "Riya ordered Two Blue shirts":*

```text
Sentence: Riya ordered Two Blue shirts
Words with a capital: 3
```

**Answer.** Two decisions in a row: is the character a capital? Is it the first character, or after a space? Only a Yes to both counts. `i == 0` is tested first, so `s[i - 1]` is never asked for the first character.

*Other inputs:* "riya ordered a Cap" → `Words with a capital: 1`.

### Q21: strong or weak password {#q21}

*Q21 [3].* Write a program that reads a password and prints `Strong` if it has at least 8 characters, at least one capital letter and at least one digit, and `Weak` otherwise.

![Flowchart of Q21: strong or weak password: the path of "Save2026x" in orange](../../assets/images/ch12/c12-web-q21-path.png){ width="480" }

*The orange path is the run with the input "Save2026x".*

```text
 1  p = input("Password: ")
 2  cap = digit = False
 3  for ch in p:
 4      if ch.isupper():
 5          cap = True
 6      elif ch.isdigit():
 7          digit = True
 8  if len(p) >= 8 and cap and digit:
 9      print("Strong")
10  else:
11      print("Weak")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input p | 1: `p = input("Password: ")` |
| 3 | cap = digit = False | 2: `cap = digit = False` |
| 4 | Take the items of p | 3: `for ch in p:` |
| 5 | An item left? | 3: `for ch in p:` |
| 6 | ch = the next item | 3: `for ch in p:` |
| 7 | ch.isupper()? | 4: `if ch.isupper():` |
| 8 | cap = True | 5: `cap = True` |
| 9 | ch.isdigit()? | 6: `elif ch.isdigit():` |
| 10 | digit = True | 7: `digit = True` |
| 11 | len(p) ≥ 8 and cap and digit? | 8: `if len(p) >= 8 and cap and digit:` |
| 12 | Print "Strong" | 9: `print("Strong")` |
| 13 | Print "Weak" | 11: `print("Weak")` |

*The screen for "Save2026x":*

```text
Password: Save2026x
Strong
```

**Answer.** The loop only sets the two flags `cap` and `digit`; the one decision after the loop asks all three conditions with `and`.

*Other inputs:* "save2026x" → `Weak`; "Save1" → `Weak`.

### Q23: capitals, small letters, digits and words {#q23}

*Q23 [4].* Write a program that reads a sentence and prints how many capital letters, small letters, digits and words it has. Show its output for `My 2 Cats Sleep`.

![Flowchart of Q23: capitals, small letters, digits and words: the path of "My 2 Cats Sleep" in orange](../../assets/images/ch12/c12-web-q23-path.png){ width="480" }

*The orange path is the run with the input "My 2 Cats Sleep".*

```text
 1  s = input("Sentence: ").strip()
 2  caps = smalls = digits = 0
 3  for ch in s:
 4      if ch.isupper():
 5          caps = caps + 1
 6      elif ch.islower():
 7          smalls = smalls + 1
 8      elif ch.isdigit():
 9          digits = digits + 1
10  print("Capitals:", caps)
11  print("Small letters:", smalls)
12  print("Digits:", digits)
13  print("Words:", s.count(" ") + 1)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ").strip()` |
| 3 | s = s.strip() caps = smalls = digits = 0 | 1: `s = input("Sentence: ").strip()`; 2: `caps = smalls = digits = 0` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | ch.isupper()? | 4: `if ch.isupper():` |
| 8 | caps = caps + 1 | 5: `caps = caps + 1` |
| 9 | ch.islower()? | 6: `elif ch.islower():` |
| 10 | smalls = smalls + 1 | 7: `smalls = smalls + 1` |
| 11 | ch.isdigit()? | 8: `elif ch.isdigit():` |
| 12 | digits = digits + 1 | 9: `digits = digits + 1` |
| 13 | Print "Capitals:", caps | 10: `print("Capitals:", caps)` |
| 14 | Print "Small letters:", smalls | 11: `print("Small letters:", smalls)` |
| 15 | Print "Digits:", digits | 12: `print("Digits:", digits)` |
| 16 | Print "Words:", s.count(" ") + 1 | 13: `print("Words:", s.count(" ") + 1)` |

*The screen for "My 2 Cats Sleep":*

```text
Sentence: My 2 Cats Sleep
Capitals: 3
Small letters: 8
Digits: 1
Words: 4
```

**Answer.** Line 1 is drawn as two boxes: the input box, then `s = s.strip()`, which makes the new string without spaces at the ends. A space takes the No arrow of all three decisions: it is not counted. The words are the spaces plus 1, worked out once after the loop, in the last line; this works when the words are separated by single spaces.

*Other inputs:* "ABC def 12" → `Capitals: 3` / `Small letters: 3` / `Digits: 2` / `Words: 3`.

### Q24: the initials of a full name {#q24}

*Q24 [3].* Without using `split()`, write a program that reads a full name and prints its initials: for `riya kumari sharma` it prints `R. K. S.`

![Flowchart of Q24: the initials of a full name: the path of "riya kumari sharma" in orange](../../assets/images/ch12/c12-web-q24-path.png){ width="480" }

*The orange path is the run with the input "riya kumari sharma".*

```text
 1  name = input("Full name: ")
 2  initials = name[0].upper() + "."
 3  for i in range(1, len(name)):
 4      if name[i - 1] == " ":
 5          initials = initials + " " + name[i].upper() + "."
 6  print(initials)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input name | 1: `name = input("Full name: ")` |
| 3 | initials = name[0].upper() + "." | 2: `initials = name[0].upper() + "."` |
| 4 | i = 1 | 3: `for i in range(1, len(name)):` |
| 5 | i < len(name)? | 3: `for i in range(1, len(name)):` |
| 6 | name[i - 1] == " "? | 4: `if name[i - 1] == " ":` |
| 7 | initials = initials + " " + name[i].upper() + "." | 5: `initials = initials + " " + name[i].upper() + "."` |
| 8 | i = i + 1 | 3: `for i in range(1, len(name)):` |
| 9 | Print initials | 6: `print(initials)` |

*The screen for "riya kumari sharma":*

```text
Full name: riya kumari sharma
R. K. S.
```

**Answer.** A word starts at position 0 and after every space. The box before the loop takes the first letter; inside the loop the decision asks whether the character **before** position `i` is a space, and only a Yes adds `name[i]` as a capital with a dot. A one-word name never takes the Yes arrow: `Aman` gives `A.`

*Other inputs:* "Aman" → `A.`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
