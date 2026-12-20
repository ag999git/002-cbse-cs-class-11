# Practice: the flowcharts of the programs

*Chapter 9 · Practice, all sections. Every program of Chapter 9, in the sections and in the questions (the Check yourself answers included), with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered; where the book prints a flowchart, the numbers are the book's. The path of one input is drawn in thick orange; the pale boxes and arrows are the branches that input did not take. The table under each program says which box is which line. To watch a program run box by box with your own inputs, open [Which branch runs?](see-it-which-branch-runs.md).

**Drawing a flowchart in the exam.** Start and Stop in rounded boxes; input and output in parallelograms; work in rectangles; one diamond for every condition, with its two arrows labelled Yes and No. An `elif` chain is a ladder of diamonds, each No going down to the next; an `else` is the last No; a nested `if` is a diamond on a Yes (or No) branch of another. Number the boxes, and every branch must reach Stop.

| Program | In the book |
|---|---|
| [`pass` holds the place (9.2)](#pass) | section 9.2 |
| [Free delivery above ₹999 (9.3)](#free) | section 9.3 |
| [absolute.py (9.3): the one-way if](#abs) | section 9.3 |
| [Member price or normal price (9.4)](#cy-member) | section 9.4 |
| [even_odd.py (9.4): if–else](#evenodd) | section 9.4 |
| [The discount slabs (9.5)](#cy-discount) | section 9.5 |
| [Only the first true condition counts (9.5)](#first) | section 9.5 |
| [grade.py (9.5): the grade ladder](#grade) | section 9.5 |
| [The wrong order (9.5): per > 50 first](#wrong) | section 9.5 |
| [The right order (9.5): per > 90 first](#right) | section 9.5 |
| [Two separate ifs (9.5)](#twoifs) | section 9.5 |
| [One chain (9.5)](#chain) | section 9.5 |
| [nested.py (9.6): a nested if](#nested) | section 9.6 |
| [flat.py (9.6): the same without nesting](#flat) | section 9.6 |
| [The `else` under the inner `if` (9.6)](#else-inner) | section 9.6 |
| [The `else` under the outer `if` (9.6)](#else-outer) | section 9.6 |
| [sort3.py (9.8): three numbers in order](#sort3) | section 9.8 |
| [divisible.py (9.8): divisibility](#divisible) | section 9.8 |
| [largest.py (9.8): the largest of three](#largest) | section 9.8 |
| [The shortcut that is wrong for 5, 5, 2 (9.8)](#shortcut) | section 9.8 |
| [leap.py (9.8): leap year](#leap) | section 9.8 |
| [Leap year in one condition (9.8)](#leap-one) | section 9.8 |
| [quadratic.py (9.8): the roots of a quadratic](#quadratic) | section 9.8 |
| [triangle.py (9.8): a triangle from three sticks](#triangle) | section 9.8 |
| [Exam Corner: positive, negative or zero](#q-sign) | Exam Corner, write code |
| [Exam Corner: five grades and "Needs improvement"](#q-grade5) | Exam Corner, write code |
| [MCQ 7: two statements, W, X, Y or Z](#mcq7) | MCQ 7 |
| [Q1: pass or fail with > 33](#q1) | Q1 |
| [Q5: the corrected program](#q5) | Q5 |
| [Q6: both, three, five or neither](#q6) | Q6 |
| [Q7: the flowchart of even_odd.py](#q7) | Q7 |
| [Q9: the delivery charge](#q9) | Q9 |
| [Q10 (a): points with a nested if](#q10a) | Q10 (a) |
| [Q10 (b): points without nesting](#q10b) | Q10 (b) |
| [Q11: what kind of character?](#q11) | Q11 |
| [Q12: the menu-driven calculator](#q12) | Q12 |
| [Q13: the corrected program](#q13) | Q13 |
| [Q14: the positive difference](#q14) | Q14 |
| [Q15: the traffic signal typed as Red](#q15) | Q15 |
| [Q16: the grade table with gaps, fixed](#q16) | Q16 |
| [Q17: the driving licence](#q17) | Q17 |
| [Q18: average or the larger](#q18) | Q18 |
| [Q19: socks in a slab](#q19) | Q19 |
| [Q20: the kind of triangle](#q20) | Q20 |
| [Q21: a vowel or not](#q21) | Q21 |
| [Check yourself 9.3 (1): free delivery for 999?](#cy-free) | Check yourself, section 9.3 |
| [Check yourself 9.3 (2): out of stock](#cy-stock) | Check yourself, section 9.3 |
| [Check yourself 9.3 (3): the smart heater](#cy-heater) | Check yourself, section 9.3 |
| [Check yourself 9.4 (2): pass or fail with >= 33](#cy-pass) | Check yourself, section 9.4 |
| [Check yourself 9.6 (2): one header with and](#cy-and) | Check yourself, section 9.6 |

## The programs of the sections

### `pass` holds the place (9.2) {#pass}

*Section 9.2.* A block that has nothing to do yet: `pass` keeps the place.

![Flowchart of `pass` holds the place (9.2)](../../assets/images/ch09/c09-ast-pass-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  bill = 1200
 2  if bill > 999:
 3      pass
 4  print("Bill:", bill)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | bill = 1200 | 1: `bill = 1200` |
| 3 | bill > 999? | 2: `if bill > 999:` |
| 4 | pass: nothing is done | 3: `pass` |
| 5 | Print "Bill:", bill | 4: `print("Bill:", bill)` |

**Answer.** Box 4 is `pass`: it does nothing, but the `if` has its block, so the program runs and prints the bill.

*It prints:* `Bill: 1200`.

### Free delivery above ₹999 (9.3) {#free}

*Section 9.3.* Delivery costs ₹49, but it is free when the bill is above ₹999.

![Flowchart of Free delivery above ₹999 (9.3)](../../assets/images/ch09/c09-ast-free-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  bill = 1250
 2  delivery = 49
 3  if bill > 999:
 4      delivery = 0
 5  print(bill + delivery)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | bill = 1250 delivery = 49 | 1: `bill = 1250`; 2: `delivery = 49` |
| 3 | bill > 999? | 3: `if bill > 999:` |
| 4 | delivery = 0 | 4: `delivery = 0` |
| 5 | Print bill + delivery | 5: `print(bill + delivery)` |

**Answer.** A one-way `if`: for 1250 the block (box 4) runs and delivery becomes 0. With a bill of 999 the path goes straight from box 3 to box 5.

*It prints:* `1250`.

### absolute.py (9.3): the one-way if {#abs}

*Section 9.3.*

![Flowchart of absolute.py (9.3): the one-way if: the path of -7 in orange](../../assets/images/ch09/c09-web-abs-path.png){ width="480" }

*The orange path is the input -7.*

```text
 1  n = int(input("Enter a number: "))
 2  if n < 0:
 3      n = -n
 4  print("Absolute value:", n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Enter a number: "))` |
| 3 | Is n < 0? | 2: `if n < 0:` |
| 4 | n = −n | 3: `n = -n` |
| 5 | Print n | 4: `print("Absolute value:", n)` |

*Watch:* Try a negative number, then a positive one: the No side skips box 4.

*Other inputs* (what is typed): 7 → `Absolute value: 7`; 0 → `Absolute value: 0`.

### Member price or normal price (9.4) {#cy-member}

*Member price or normal price (section 9.4, and its Check yourself (1)).* In the member-price program (price ₹1000, members pay 90%), what is `pay` when `member` is `True`? Why is it a `float`?

![Flowchart of Member price or normal price (9.4): the path of 1000, True in orange](../../assets/images/ch09/c09-web-cy-member-path.png){ width="480" }

*The orange path is the run with 1000, True in the first line.*

```text
 1  price = 1000
 2  member = False
 3  if member:
 4      pay = price * 0.9
 5  else:
 6      pay = price
 7  print(pay)  # 1000
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input price, member | 1: `price = 1000`; 2: `member = False` |
| 3 | member? | 3: `if member:` |
| 4 | pay = price × 0.9 | 4: `pay = price * 0.9` |
| 5 | pay = price | 6: `pay = price` |
| 6 | Print pay | 7: `print(pay)  # 1000` |

**Answer.** 900.0. `price * 0.9` multiplies an `int` by a `float`, and the answer is a `float` (section 8.7).

*Other inputs* (the values in the first line): 1000, False → `1000`.

### even_odd.py (9.4): if–else {#evenodd}

*Section 9.4.*

![Flowchart of even_odd.py (9.4): if–else: the path of 7 in orange](../../assets/images/ch09/c09-web-evenodd-path.png){ width="480" }

*The orange path is the input 7.*

```text
 1  n = int(input("Whole number: "))
 2  if n % 2 == 0:
 3      print(n, "is even")
 4  else:
 5      print(n, "is odd")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Whole number: "))` |
| 3 | Is n % 2 == 0? | 2: `if n % 2 == 0:` |
| 4 | Print: n is even | 3: `print(n, "is even")` |
| 5 | Print: n is odd | 5: `print(n, "is odd")` |

*Watch:* Exactly one of boxes 4 and 5 runs, never both.

*Other inputs* (what is typed): 8 → `8 is even`; -7 → `-7 is odd`; 0 → `0 is even`.

### The discount slabs (9.5) {#cy-discount}

*The discount slabs (section 9.5, and its Check yourself (1)).* In the discount program (20% from ₹5000, 10% from ₹2000, 5% from ₹1000, none below), what are `d` and the amount to pay for a bill of 999?

![Flowchart of The discount slabs (9.5): the path of 999 in orange](../../assets/images/ch09/c09-web-cy-discount-path.png){ width="480" }

*The orange path is the run with 999 in the first line.*

```text
 1  bill = 2400
 2  if bill >= 5000:
 3      d = 20
 4  elif bill >= 2000:
 5      d = 10
 6  elif bill >= 1000:
 7      d = 5
 8  else:
 9      d = 0
10  pay = bill - bill * d / 100
11  print(d, pay)  # 10 2160.0
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input bill | 1: `bill = 2400` |
| 3 | bill ≥ 5000? | 2: `if bill >= 5000:` |
| 4 | d = 20 | 3: `d = 20` |
| 5 | bill ≥ 2000? | 4: `elif bill >= 2000:` |
| 6 | d = 10 | 5: `d = 10` |
| 7 | bill ≥ 1000? | 6: `elif bill >= 1000:` |
| 8 | d = 5 | 7: `d = 5` |
| 9 | d = 0 | 9: `d = 0` |
| 10 | pay = bill − bill × d / 100 | 10: `pay = bill - bill * d / 100` |
| 11 | Print d, pay | 11: `print(d, pay)  # 10 2160.0` |

**Answer.** 0 and 999.0. All three decisions say No, so box 9, the `else`, sets `d = 0`.

*Other inputs* (the values in the first line): 2400 → `10 2160.0`; 5000 → `20 4000.0`; 1000 → `5 950.0`.

### Only the first true condition counts (9.5) {#first}

*Section 9.5.*

![Flowchart of Only the first true condition counts (9.5): the path of -2 in orange](../../assets/images/ch09/c09-web-first-path.png){ width="480" }

*The orange path is the run with -2 in the first line.*

```text
 1  n = -2
 2  if n > 0:
 3      print("positive")  # (not run)
 4  elif n > -5:
 5      print("-4 to 0")  # -4 to 0
 6  elif n % 2 == 0:
 7      print("even")  # (not run)
 8  else:
 9      print("other")  # (not run)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = -2` |
| 3 | Is n > 0? | 2: `if n > 0:` |
| 4 | Print positive | 3: `print("positive")  # (not run)` |
| 5 | Is n > −5? | 4: `elif n > -5:` |
| 6 | Print -4 to 0 | 5: `print("-4 to 0")  # -4 to 0` |
| 7 | Is n % 2 == 0? | 6: `elif n % 2 == 0:` |
| 8 | Print even | 7: `print("even")  # (not run)` |
| 9 | Print other | 9: `print("other")  # (not run)` |

*Watch:* For −2 two conditions are true (n > −5 and n % 2 == 0), but only box 6 prints.

*Other inputs* (the values in the first line): 8 → `positive`; -8 → `even`; -7 → `other`.

### grade.py (9.5): the grade ladder {#grade}

*Section 9.5.*

![Flowchart of grade.py (9.5): the grade ladder: the path of 80 in orange](../../assets/images/ch09/c09-web-grade-path.png){ width="480" }

*The orange path is the input 80.*

```text
 1  per = float(input("Percentage: "))
 2  if per >= 90:  # box 3
 3      print("Grade A")
 4  elif per >= 75:  # box 5
 5      print("Grade B")
 6  elif per >= 60:  # box 7
 7      print("Grade C")
 8  else:
 9      print("Grade D")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input per | 1: `per = float(input("Percentage: "))` |
| 3 | per ≥ 90? | 2: `if per >= 90:  # box 3` |
| 4 | Print Grade A | 3: `print("Grade A")` |
| 5 | per ≥ 75? | 4: `elif per >= 75:  # box 5` |
| 6 | Print Grade B | 5: `print("Grade B")` |
| 7 | per ≥ 60? | 6: `elif per >= 60:  # box 7` |
| 8 | Print Grade C | 7: `print("Grade C")` |
| 9 | Print Grade D | 9: `print("Grade D")` |

*Watch:* Try exactly 75: the >= gives the boundary to the higher grade. Then try −5.

*Other inputs* (what is typed): 95 → `Grade A`; 75 → `Grade B`; 60 → `Grade C`; 59.9 → `Grade D`; -5 → `Grade D`.

### The wrong order (9.5): per > 50 first {#wrong}

*Section 9.5.*

![Flowchart of The wrong order (9.5): per > 50 first: the path of 95 in orange](../../assets/images/ch09/c09-web-wrong-path.png){ width="480" }

*The orange path is the input 95.*

```text
 1  per = float(input("Percentage: "))
 2  if per > 50:
 3      print("Pass")
 4  elif per > 90:
 5      print("A")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input per | 1: `per = float(input("Percentage: "))` |
| 3 | per > 50? | 2: `if per > 50:` |
| 4 | Print Pass | 3: `print("Pass")` |
| 5 | per > 90? | 4: `elif per > 90:` |
| 6 | Print A | 5: `print("A")` |

*Watch:* No number reaches box 6: try 95, 99, 100. Every mark above 90 is also above 50.

*Other inputs* (what is typed): 70 → `Pass`; 30 → nothing printed.

### The right order (9.5): per > 90 first {#right}

*Section 9.5.*

![Flowchart of The right order (9.5): per > 90 first: the path of 95 in orange](../../assets/images/ch09/c09-web-right-path.png){ width="480" }

*The orange path is the input 95.*

```text
 1  per = float(input("Percentage: "))
 2  if per > 90:
 3      print("A")
 4  elif per > 50:
 5      print("Pass")
 6  else:
 7      print("Fail")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input per | 1: `per = float(input("Percentage: "))` |
| 3 | per > 90? | 2: `if per > 90:` |
| 4 | Print A | 3: `print("A")` |
| 5 | per > 50? | 4: `elif per > 50:` |
| 6 | Print Pass | 5: `print("Pass")` |
| 7 | Print Fail | 7: `print("Fail")` |

*Watch:* Now 95 gets A. Compare with the wrong order.

*Other inputs* (what is typed): 70 → `Pass`; 30 → `Fail`.

### Two separate ifs (9.5) {#twoifs}

*Section 9.5.*

![Flowchart of Two separate ifs (9.5): the path of 95 in orange](../../assets/images/ch09/c09-web-twoifs-path.png){ width="480" }

*The orange path is the run with 95 in the first line.*

```text
 1  m = 95
 2  if m >= 90:
 3      print("A")  # A
 4  if m >= 75:
 5      print("B")  # B
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input m | 1: `m = 95` |
| 3 | m ≥ 90? | 2: `if m >= 90:` |
| 4 | Print A | 3: `print("A")  # A` |
| 5 | m ≥ 75? | 4: `if m >= 75:` |
| 6 | Print B | 5: `print("B")  # B` |

*Watch:* For 95 both A and B are printed: two statements, two questions.

*Other inputs* (the values in the first line): 80 → `B`; 50 → nothing printed.

### One chain (9.5) {#chain}

*Section 9.5.*

![Flowchart of One chain (9.5): the path of 95 in orange](../../assets/images/ch09/c09-web-chain-path.png){ width="480" }

*The orange path is the run with 95 in the first line.*

```text
 1  m = 95
 2  if m >= 90:
 3      print("A")  # A
 4  elif m >= 75:
 5      print("B")  # (not run)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input m | 1: `m = 95` |
| 3 | m ≥ 90? | 2: `if m >= 90:` |
| 4 | Print A | 3: `print("A")  # A` |
| 5 | m ≥ 75? | 4: `elif m >= 75:` |
| 6 | Print B | 5: `print("B")  # (not run)` |

*Watch:* For 95 only A: after box 4 the chain is over.

*Other inputs* (the values in the first line): 80 → `B`; 50 → nothing printed.

### nested.py (9.6): a nested if {#nested}

*Section 9.6.*

![Flowchart of nested.py (9.6): a nested if: the path of 7, 6 in orange](../../assets/images/ch09/c09-web-nested-path.png){ width="480" }

*The orange path is the input 7, 6.*

```text
 1  a = int(input("First: "))
 2  b = int(input("Second: "))
 3  if a % 2 == 0:
 4      print("first even")
 5      if b % 2 == 0:
 6          print("second even")
 7      else:
 8          print("second odd")
 9  else:
10      print("first odd")
11      if b % 2 == 0:
12          print("second even")
13      else:
14          print("second odd")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("First: "))`; 2: `b = int(input("Second: "))` |
| 3 | Is a even? | 3: `if a % 2 == 0:` |
| 4 | Print: first even | 4: `print("first even")` |
| 5 | Is b even? | 5: `if b % 2 == 0:` |
| 6 | Print: second even | 6: `print("second even")` |
| 7 | Print: second odd | 8: `print("second odd")` |
| 8 | Print: first odd | 10: `print("first odd")` |
| 9 | Is b even? | 11: `if b % 2 == 0:` |
| 10 | Print: second even | 12: `print("second even")` |
| 11 | Print: second odd | 14: `print("second odd")` |

*Watch:* The inner question "Is b even?" is asked in both branches, but only one of them runs.

*Other inputs* (what is typed): 4, 6 → `first even` / `second even`; 4, 9 → `first even` / `second odd`; 7, 9 → `first odd` / `second odd`.

### flat.py (9.6): the same without nesting {#flat}

*Section 9.6.*

![Flowchart of flat.py (9.6): the same without nesting: the path of 7, 6 in orange](../../assets/images/ch09/c09-web-flat-path.png){ width="480" }

*The orange path is the input 7, 6.*

```text
 1  a = int(input("First: "))
 2  b = int(input("Second: "))
 3  if a % 2 == 0 and b % 2 == 0:
 4      print("both even")
 5  elif a % 2 == 0:
 6      print("first even, second odd")
 7  elif b % 2 == 0:
 8      print("first odd, second even")
 9  else:
10      print("both odd")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("First: "))`; 2: `b = int(input("Second: "))` |
| 3 | a and b even? | 3: `if a % 2 == 0 and b % 2 == 0:` |
| 4 | Print both even | 4: `print("both even")` |
| 5 | Is a even? | 5: `elif a % 2 == 0:` |
| 6 | Print: first even, second odd | 6: `print("first even, second odd")` |
| 7 | Is b even? | 7: `elif b % 2 == 0:` |
| 8 | Print: first odd, second even | 8: `print("first odd, second even")` |
| 9 | Print both odd | 10: `print("both odd")` |

*Watch:* One ladder of three questions; compare the number of steps with nested.py.

*Other inputs* (what is typed): 4, 6 → `both even`; 4, 9 → `first even, second odd`; 7, 9 → `both odd`.

### The `else` under the inner `if` (9.6) {#else-inner}

*Section 9.6.* The same two `if`s; the `else` lines up with the inner one.

![Flowchart of The `else` under the inner `if` (9.6)](../../assets/images/ch09/c09-ast-else-inner-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  a, b = 5, -1
 2  if a > 0:
 3      if b > 0:
 4          print("both")
 5      else:
 6          print("b is not")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a, b = 5, -1 | 1: `a, b = 5, -1` |
| 3 | a > 0? | 2: `if a > 0:` |
| 4 | b > 0? | 3: `if b > 0:` |
| 5 | Print "both" | 4: `print("both")` |
| 6 | Print "b is not" | 6: `print("b is not")` |

**Answer.** The `else` belongs to "Is b > 0?" (box 4): a is positive and b is not, so box 6 runs.

*It prints:* `b is not`.

### The `else` under the outer `if` (9.6) {#else-outer}

*Section 9.6.* The same two `if`s; the `else` lines up with the outer one.

![Flowchart of The `else` under the outer `if` (9.6)](../../assets/images/ch09/c09-ast-else-outer-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  a, b = 5, -1
 2  if a > 0:
 3      if b > 0:
 4          print("both")
 5  else:
 6      print("a is not")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a, b = 5, -1 | 1: `a, b = 5, -1` |
| 3 | a > 0? | 2: `if a > 0:` |
| 4 | b > 0? | 3: `if b > 0:` |
| 5 | Print "both" | 4: `print("both")` |
| 6 | Print "a is not" | 6: `print("a is not")` |

**Answer.** The `else` belongs to "Is a > 0?" (box 3). a is positive, so the outer block runs, the inner `if` says No and has no `else`: nothing is printed.

*It prints:* nothing after the input.

### sort3.py (9.8): three numbers in order {#sort3}

*Section 9.8.*

![Flowchart of sort3.py (9.8): three numbers in order: the path of 9, 4, 7 in orange](../../assets/images/ch09/c09-web-sort3-path.png){ width="480" }

*The orange path is the input 9, 4, 7.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  c = int(input("c: "))
 4  if a > b:
 5      a, b = b, a
 6  if b > c:
 7      b, c = c, b
 8  if a > b:
 9      a, b = b, a
10  print("In order:", a, b, c)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b, c | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))`; 3: `c = int(input("c: "))` |
| 3 | Is a > b? | 4: `if a > b:` |
| 4 | Swap a, b | 5: `a, b = b, a` |
| 5 | Is b > c? | 6: `if b > c:` |
| 6 | Swap b, c | 7: `b, c = c, b` |
| 7 | Is a > b? | 8: `if a > b:` |
| 8 | Swap a, b | 9: `a, b = b, a` |
| 9 | Print a, b, c | 10: `print("In order:", a, b, c)` |

*Watch:* Try 3, 2, 1: all three swaps run. Try 1, 2, 3: none does.

*Other inputs* (what is typed): 4, 7, 9 → `In order: 4 7 9`; 4, 9, 7 → `In order: 4 7 9`; 7, 4, 9 → `In order: 4 7 9`; 7, 9, 4 → `In order: 4 7 9`; 9, 7, 4 → `In order: 4 7 9`; 3, 2, 1 → `In order: 1 2 3`; 5, 5, 2 → `In order: 2 5 5`.

### divisible.py (9.8): divisibility {#divisible}

*Section 9.8.*

![Flowchart of divisible.py (9.8): divisibility: the path of 119, 7 in orange](../../assets/images/ch09/c09-web-divisible-path.png){ width="480" }

*The orange path is the input 119, 7.*

```text
 1  n = int(input("Number: "))
 2  d = int(input("Divide by: "))
 3  if d == 0:
 4      print("Cannot divide by 0")
 5  elif n % d == 0:
 6      print(n, "is divisible by", d)
 7  else:
 8      print(n, "is not divisible by", d)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n, d | 1: `n = int(input("Number: "))`; 2: `d = int(input("Divide by: "))` |
| 3 | Is d == 0? | 3: `if d == 0:` |
| 4 | Print: cannot divide by 0 | 4: `print("Cannot divide by 0")` |
| 5 | n % d == 0? | 5: `elif n % d == 0:` |
| 6 | Print: divisible | 6: `print(n, "is divisible by", d)` |
| 7 | Print: not divisible | 8: `print(n, "is not divisible by", d)` |

*Watch:* Type 0 as the divisor: box 3 catches it before % could stop the program.

*Other inputs* (what is typed): 119, 3 → `119 is not divisible by 3`; 119, 0 → `Cannot divide by 0`; -12, 4 → `-12 is divisible by 4`.

### largest.py (9.8): the largest of three {#largest}

*Section 9.8.*

![Flowchart of largest.py (9.8): the largest of three: the path of 12, 45.5, 30 in orange](../../assets/images/ch09/c09-web-largest-path.png){ width="480" }

*The orange path is the input 12, 45.5, 30.*

```text
 1  a = float(input("a: "))
 2  b = float(input("b: "))
 3  c = float(input("c: "))
 4  big = a
 5  if b > big:
 6      big = b
 7  if c > big:
 8      big = c
 9  print("Largest:", big)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b, c | 1: `a = float(input("a: "))`; 2: `b = float(input("b: "))`; 3: `c = float(input("c: "))` |
| 3 | big = a | 4: `big = a` |
| 4 | Is b > big? | 5: `if b > big:` |
| 5 | big = b | 6: `big = b` |
| 6 | Is c > big? | 7: `if c > big:` |
| 7 | big = c | 8: `big = c` |
| 8 | Print big | 9: `print("Largest:", big)` |

*Watch:* Try 5, 5, 2: two equal largest numbers.

*Other inputs* (what is typed): 5, 5, 2 → `Largest: 5.0`; -4, -9, -1 → `Largest: -1.0`; 1, 2, 3 → `Largest: 3.0`.

### The shortcut that is wrong for 5, 5, 2 (9.8) {#shortcut}

*Section 9.8.* The largest of three written with `and` in a chain, run for 5, 5, 2.

![Flowchart of The shortcut that is wrong for 5, 5, 2 (9.8)](../../assets/images/ch09/c09-ast-shortcut-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  a, b, c = 5, 5, 2
 2  if a > b and a > c:
 3      print(a)
 4  elif b > a and b > c:
 5      print(b)
 6  else:
 7      print(c)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a, b, c = 5, 5, 2 | 1: `a, b, c = 5, 5, 2` |
| 3 | a > b and a > c? | 2: `if a > b and a > c:` |
| 4 | Print a | 3: `print(a)` |
| 5 | b > a and b > c? | 4: `elif b > a and b > c:` |
| 6 | Print b | 5: `print(b)` |
| 7 | Print c | 7: `print(c)` |

**Answer.** Both "Is a > b and a > c?" and "Is b > a and b > c?" say No, because 5 is not greater than 5; the `else` prints c, which is 2. That is why largest.py uses one-way `if`s instead.

*It prints:* `2`.

### leap.py (9.8): leap year {#leap}

*Section 9.8.*

![Flowchart of leap.py (9.8): leap year: the path of 1900 in orange](../../assets/images/ch09/c09-web-leap-path.png){ width="480" }

*The orange path is the input 1900.*

```text
 1  y = int(input("Year: "))
 2  if y % 400 == 0:
 3      print(y, "is a leap year")
 4  elif y % 100 == 0:
 5      print(y, "is not a leap year")
 6  elif y % 4 == 0:
 7      print(y, "is a leap year")
 8  else:
 9      print(y, "is not a leap year")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input y | 1: `y = int(input("Year: "))` |
| 3 | y % 400 == 0? | 2: `if y % 400 == 0:` |
| 4 | Print: leap year | 3: `print(y, "is a leap year")` |
| 5 | y % 100 == 0? | 4: `elif y % 100 == 0:` |
| 6 | Print: not a leap year | 5: `print(y, "is not a leap year")` |
| 7 | y % 4 == 0? | 6: `elif y % 4 == 0:` |
| 8 | Print: leap year | 7: `print(y, "is a leap year")` |
| 9 | Print: not a leap year | 9: `print(y, "is not a leap year")` |

*Watch:* 1900 and 2000 are both divisible by 100; only one is a leap year.

*Other inputs* (what is typed): 2000 → `2000 is a leap year`; 2024 → `2024 is a leap year`; 2026 → `2026 is not a leap year`.

### Leap year in one condition (9.8) {#leap-one}

*Section 9.8.* The leap-year rule as one condition joined by `or` and `and`.

![Flowchart of Leap year in one condition (9.8)](../../assets/images/ch09/c09-ast-leap-one-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  y = 1900
 2  if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
 3      print(y, "is a leap year")
 4  else:
 5      print(y, "is not a leap year")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | y = 1900 | 1: `y = 1900` |
| 3 | y % 400 == 0 or (y % 4 == 0 and y % 100 ≠ 0)? | 2: `if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):` |
| 4 | Print y, "is a leap year" | 3: `print(y, "is a leap year")` |
| 5 | Print y, "is not a leap year" | 5: `print(y, "is not a leap year")` |

**Answer.** One decision box asks the whole rule; for 1900 it is false, so the `else` prints "is not a leap year".

*It prints:* `1900 is not a leap year`.

### quadratic.py (9.8): the roots of a quadratic {#quadratic}

*Section 9.8.*

![Flowchart of quadratic.py (9.8): the roots of a quadratic: the path of 1, -3, 2 in orange](../../assets/images/ch09/c09-web-quadratic-path.png){ width="480" }

*The orange path is the input 1, -3, 2.*

```text
 1  a = float(input("a: "))
 2  b = float(input("b: "))
 3  c = float(input("c: "))
 4  if a == 0:
 5      print("Not a quadratic")
 6  else:
 7      d = b * b - 4 * a * c
 8      if d > 0:
 9          r1 = (-b + d ** 0.5) / (2 * a)
10          r2 = (-b - d ** 0.5) / (2 * a)
11          print("Two roots:", r1, r2)
12      elif d == 0:
13          r = -b / (2 * a)
14          print("Equal roots:", r, r)
15      else:
16          print("No real roots")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b, c | 1: `a = float(input("a: "))`; 2: `b = float(input("b: "))`; 3: `c = float(input("c: "))` |
| 3 | Is a = 0? | 4: `if a == 0:` |
| 4 | Print: not a quadratic | 5: `print("Not a quadratic")` |
| 5 | d = b² − 4ac | 7: `d = b * b - 4 * a * c` |
| 6 | Is d > 0? | 8: `if d > 0:` |
| 7 | Print two roots (−b ± √d) / 2a | 9: `r1 = (-b + d ** 0.5) / (2 * a)`; 10: `r2 = (-b - d ** 0.5) / (2 * a)`; 11: `print("Two roots:", r1, r2)` |
| 8 | Is d = 0? | 12: `elif d == 0:` |
| 9 | Print equal roots −b / 2a | 13: `r = -b / (2 * a)`; 14: `print("Equal roots:", r, r)` |
| 10 | Print: no real roots | 16: `print("No real roots")` |

*Watch:* Try 1, 2, 1 (equal roots) and 1, 1, 1 (no real roots).

*Other inputs* (what is typed): 1, 2, 1 → `Equal roots: -1.0 -1.0`; 1, 1, 1 → `No real roots`; 0, 2, 1 → `Not a quadratic`; 2, -7, 3 → `Two roots: 3.0 0.5`.

### triangle.py (9.8): a triangle from three sticks {#triangle}

*Section 9.8.*

![Flowchart of triangle.py (9.8): a triangle from three sticks: the path of 1, 1, 12 in orange](../../assets/images/ch09/c09-web-triangle-path.png){ width="480" }

*The orange path is the input 1, 1, 12.*

```text
 1  a = float(input("a: "))
 2  b = float(input("b: "))
 3  c = float(input("c: "))
 4  if a > b + c or b > a + c or c > a + b:
 5      print("No triangle")
 6  else:
 7      print("Triangle")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b, c | 1: `a = float(input("a: "))`; 2: `b = float(input("b: "))`; 3: `c = float(input("c: "))` |
| 3 | a > b + c or b > a + c or c > a + b? | 4: `if a > b + c or b > a + c or c > a + b:` |
| 4 | Print: No triangle | 5: `print("No triangle")` |
| 5 | Print: Triangle | 7: `print("Triangle")` |

*Watch:* One decision box, one condition joined by or.

*Other inputs* (what is typed): 4, 5, 6 → `Triangle`; 6, 2, 3 → `No triangle`; 1, 2, 3 → `Triangle`.

## The questions

### Exam Corner: positive, negative or zero {#q-sign}

*Exam Corner, write code [2].* Write a program to read a number and print whether it is positive, negative or zero.

![Flowchart of Exam Corner: positive, negative or zero: the path of -12 in orange](../../assets/images/ch09/c09-web-q-sign-path.png){ width="480" }

*The orange path is the input -12.*

```text
 1  n = float(input("Enter a number: "))
 2  if n > 0:
 3      print("Positive")
 4  elif n < 0:
 5      print("Negative")
 6  else:
 7      print("Zero")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = float(input("Enter a number: "))` |
| 3 | Is n > 0? | 2: `if n > 0:` |
| 4 | Print Positive | 3: `print("Positive")` |
| 5 | Is n < 0? | 4: `elif n < 0:` |
| 6 | Print Negative | 5: `print("Negative")` |
| 7 | Print Zero | 7: `print("Zero")` |

**Answer.** Three cases need `if`–`elif`–`else`. Zero needs no condition of its own: it is the only number neither above nor below 0, so the last box (the `else`) is exactly "zero".

*Other inputs* (what is typed): 5 → `Positive`; 0 → `Zero`.

### Exam Corner: five grades and "Needs improvement" {#q-grade5}

*Exam Corner, write code [3].* Write a program that reads a percentage and prints the grade: A for 90 and above, B above 80, C above 60, D above 50, E above 33, and "Needs improvement" otherwise.

![Flowchart of Exam Corner: five grades and "Needs improvement": the path of 80 in orange](../../assets/images/ch09/c09-web-q-grade5-path.png){ width="480" }

*The orange path is the input 80.*

```text
 1  per = float(input("Percentage: "))
 2  if per >= 90:
 3      print("A")
 4  elif per > 80:
 5      print("B")
 6  elif per > 60:
 7      print("C")
 8  elif per > 50:
 9      print("D")
10  elif per > 33:
11      print("E")
12  else:
13      print("Needs improvement")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input per | 1: `per = float(input("Percentage: "))` |
| 3 | per ≥ 90? | 2: `if per >= 90:` |
| 4 | Print A | 3: `print("A")` |
| 5 | per > 80? | 4: `elif per > 80:` |
| 6 | Print B | 5: `print("B")` |
| 7 | per > 60? | 6: `elif per > 60:` |
| 8 | Print C | 7: `print("C")` |
| 9 | per > 50? | 8: `elif per > 50:` |
| 10 | Print D | 9: `print("D")` |
| 11 | per > 33? | 10: `elif per > 33:` |
| 12 | Print E | 11: `print("E")` |
| 13 | Print: Needs improvement | 13: `print("Needs improvement")` |

**Answer.** One chain from the highest grade down, `else` last. Read the words exactly: "90 and above" is `>=`, "above 80" is `>`, so exactly 80 gets C (the orange path).

*Other inputs* (what is typed): 95 → `A`; 90 → `A`; 81 → `B`; 61 → `C`; 51 → `D`; 34 → `E`; 33 → `Needs improvement`.

### MCQ 7: two statements, W, X, Y or Z {#mcq7}

*MCQ 7 [1].* What does this print? (a) W (b) X (c) X and Z (d) X, Y and Z.

![Flowchart of MCQ 7: two statements, W, X, Y or Z](../../assets/images/ch09/c09-ast-mcq7-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  a, b = 1, -1
 2  if a > 0 and b > 0:
 3      print("W")
 4  elif a > 0:
 5      print("X")
 6  if b > 0:
 7      print("Y")
 8  else:
 9      print("Z")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | a, b = 1, -1 | 1: `a, b = 1, -1` |
| 3 | a > 0 and b > 0? | 2: `if a > 0 and b > 0:` |
| 4 | Print "W" | 3: `print("W")` |
| 5 | a > 0? | 4: `elif a > 0:` |
| 6 | Print "X" | 5: `print("X")` |
| 7 | b > 0? | 6: `if b > 0:` |
| 8 | Print "Y" | 7: `print("Y")` |
| 9 | Print "Z" | 9: `print("Z")` |

**Answer.** (c). These are two `if` statements, one after the other. The first chain prints X (box 3 says No, box 5 Yes); then box 7, the second `if`, is asked as well, and its `else` (box 9) prints Z.

*It prints:* `X` / `Z`.

### Q1: pass or fail with > 33 {#q1}

*Q1 [1].* What is the output? `marks = 33`, then `if marks > 33: print("Pass")`, `else: print("Fail")`.

![Flowchart of Q1: pass or fail with > 33: the path of 33 in orange](../../assets/images/ch09/c09-web-q1-path.png){ width="480" }

*The orange path is the run with 33 in the first line.*

```text
 1  marks = 33
 2  if marks > 33:
 3      print("Pass")
 4  else:
 5      print("Fail")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input marks | 1: `marks = 33` |
| 3 | marks > 33? | 2: `if marks > 33:` |
| 4 | Print Pass | 3: `print("Pass")` |
| 5 | Print Fail | 5: `print("Fail")` |

**Answer.** `Fail`. Box 3 asks "33 > 33?", which is No, so the path goes down to box 5. The boundary 33 needs `>=`.

*Other inputs* (the values in the first line): 34 → `Pass`; 20 → `Fail`.

### Q5: the corrected program {#q5}

*Q5 [2].* Find the errors in this program and correct them: `n = int(input("n: "))`, `if n % 2 = 0`, `print("even")`, `else n % 2 == 1:`, `print("odd")` (the second and fourth lines are indented as usual).

![Flowchart of Q5: the corrected program: the path of 7 in orange](../../assets/images/ch09/c09-web-q5-path.png){ width="480" }

*The orange path is the input 7.*

```text
 1  n = int(input("n: "))
 2  if n % 2 == 0:
 3      print("even")
 4  else:
 5      print("odd")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | Is n % 2 == 0? | 2: `if n % 2 == 0:` |
| 4 | Print even | 3: `print("even")` |
| 5 | Print odd | 5: `print("odd")` |

**Answer.** Line 2 needs `==` and a colon: `if n % 2 == 0:`. Line 4: `else` takes no condition: `else:`. The flowchart is of the corrected program: one decision, two outputs.

*Other inputs* (what is typed): 10 → `even`.

### Q6: both, three, five or neither {#q6}

*Q6 [3].* Predict the output of the program for each input: (a) 15 (b) 6 (c) 7.

![Flowchart of Q6: both, three, five or neither: the path of 15 in orange](../../assets/images/ch09/c09-web-q6-path.png){ width="480" }

*The orange path is the input 15.*

```text
 1  n = int(input())
 2  if n % 3 == 0 and n % 5 == 0:
 3      print("both")
 4  elif n % 3 == 0:
 5      print("three")
 6  elif n % 5 == 0:
 7      print("five")
 8  else:
 9      print("neither")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input())` |
| 3 | n % 3 == 0 and n % 5 == 0? | 2: `if n % 3 == 0 and n % 5 == 0:` |
| 4 | Print both | 3: `print("both")` |
| 5 | n % 3 == 0? | 4: `elif n % 3 == 0:` |
| 6 | Print three | 5: `print("three")` |
| 7 | n % 5 == 0? | 6: `elif n % 5 == 0:` |
| 8 | Print five | 7: `print("five")` |
| 9 | Print neither | 9: `print("neither")` |

**Answer.** (a) `both` (the orange path): 15 is divisible by 3 and by 5, and box 3 catches it. (b) `three`. (c) `neither`. If the `n % 3 == 0` test came first, 15 would print `three`: the order matters.

*Other inputs* (what is typed): 6 → `three`; 7 → `neither`; 10 → `five`.

### Q7: the flowchart of even_odd.py {#q7}

*Q7 [2].* Draw the flowchart of the even-or-odd program of section 9.4, and say which flowchart box is which line.

**Answer.** The flowchart is the one of even_odd.py above, with its table of boxes and lines. [Go to it](#evenodd).

### Q9: the delivery charge {#q9}

*Q9 [3].* Write a program to read the bill amount and print the delivery charge: free for ₹1000 or more, ₹49 for ₹500 to ₹999, ₹79 below ₹500. Print the total too.

![Flowchart of Q9: the delivery charge: the path of 650 in orange](../../assets/images/ch09/c09-web-q7-path.png){ width="480" }

*The orange path is the input 650.*

```text
 1  bill = float(input("Bill: "))
 2  if bill >= 1000:
 3      delivery = 0
 4  elif bill >= 500:
 5      delivery = 49
 6  else:
 7      delivery = 79
 8  print("Delivery:", delivery)
 9  print("Total:", bill + delivery)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input bill | 1: `bill = float(input("Bill: "))` |
| 3 | bill ≥ 1000? | 2: `if bill >= 1000:` |
| 4 | delivery = 0 | 3: `delivery = 0` |
| 5 | bill ≥ 500? | 4: `elif bill >= 500:` |
| 6 | delivery = 49 | 5: `delivery = 49` |
| 7 | delivery = 79 | 7: `delivery = 79` |
| 8 | Print delivery | 8: `print("Delivery:", delivery)` |
| 9 | Print bill + delivery | 9: `print("Total:", bill + delivery)` |

**Answer.** Three slabs, so a chain with the highest slab first; box 5 needs no `bill < 1000`, because it is asked only when box 3 said No. Every branch sets `delivery`, so boxes 8 and 9 can always print it.

*Other inputs* (what is typed): 1000 → `Delivery: 0` / `Total: 1000.0`; 499.5 → `Delivery: 79` / `Total: 578.5`; 500 → `Delivery: 49` / `Total: 549.0`.

### Q10 (a): points with a nested if {#q10a}

*Q10 (a) [4].* The store gives points: a member with a bill above ₹2000 gets 100 points, a member with a smaller bill 20, and a non-member 0. Write it with a nested `if`.

![Flowchart of Q10 (a): points with a nested if: the path of True, 2500 in orange](../../assets/images/ch09/c09-web-q10a-path.png){ width="480" }

*The orange path is the run with True, 2500 in the first line.*

```text
 1  member, bill = True, 2500
 2  if member:
 3      if bill > 2000:
 4          points = 100
 5      else:
 6          points = 20
 7  else:
 8      points = 0
 9  print(points)  # 100
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input member, bill | 1: `member, bill = True, 2500` |
| 3 | member? | 2: `if member:` |
| 4 | bill > 2000? | 3: `if bill > 2000:` |
| 5 | points = 100 | 4: `points = 100` |
| 6 | points = 20 | 6: `points = 20` |
| 7 | points = 0 | 8: `points = 0` |
| 8 | Print points | 9: `print(points)  # 100` |

**Answer.** The outer decision (box 3) asks about membership; only for a member does the inner decision (box 4) ask about the bill.

*Other inputs* (the values in the first line): True, 1500 → `20`; False, 2500 → `0`; True, 2000 → `20`.

### Q10 (b): points without nesting {#q10b}

*Q10 (b) [4].* The same points (member with a bill above ₹2000: 100; other members: 20; non-members: 0), written without nesting.

![Flowchart of Q10 (b): points without nesting: the path of True, 1500 in orange](../../assets/images/ch09/c09-web-q10b-path.png){ width="480" }

*The orange path is the run with True, 1500 in the first line.*

```text
 1  member, bill = True, 2500
 2  if member and bill > 2000:
 3      points = 100
 4  elif member:
 5      points = 20
 6  else:
 7      points = 0
 8  print(points)  # 100
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input member, bill | 1: `member, bill = True, 2500` |
| 3 | member and bill > 2000? | 2: `if member and bill > 2000:` |
| 4 | points = 100 | 3: `points = 100` |
| 5 | member? | 4: `elif member:` |
| 6 | points = 20 | 5: `points = 20` |
| 7 | points = 0 | 7: `points = 0` |
| 8 | Print points | 8: `print(points)  # 100` |

**Answer.** `and` joins the two questions for the first case (box 3); box 5, `elif member:`, is reached only when box 3 said No, so it means "a member with a bill of ₹2000 or less". The orange path is a member with ₹1500.

*Other inputs* (the values in the first line): True, 2500 → `100`; False, 2500 → `0`; True, 2000 → `20`.

### Q11: what kind of character? {#q11}

*Q11 [4].* Write a program that reads a character and says whether it is a capital letter, a small letter, a digit or something else. Why does the order of the conditions not matter here?

![Flowchart of Q11: what kind of character?: the path of g in orange](../../assets/images/ch09/c09-web-q11-path.png){ width="480" }

*The orange path is the input g.*

```text
 1  ch = input("One character: ")
 2  if "A" <= ch <= "Z":
 3      print("Capital letter")
 4  elif "a" <= ch <= "z":
 5      print("Small letter")
 6  elif "0" <= ch <= "9":
 7      print("Digit")
 8  else:
 9      print("Something else")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input ch | 1: `ch = input("One character: ")` |
| 3 | "A" ≤ ch ≤ "Z"? | 2: `if "A" <= ch <= "Z":` |
| 4 | Print: Capital letter | 3: `print("Capital letter")` |
| 5 | "a" ≤ ch ≤ "z"? | 4: `elif "a" <= ch <= "z":` |
| 6 | Print: Small letter | 5: `print("Small letter")` |
| 7 | "0" ≤ ch ≤ "9"? | 6: `elif "0" <= ch <= "9":` |
| 8 | Print Digit | 7: `print("Digit")` |
| 9 | Print: Some- thing else | 9: `print("Something else")` |

**Answer.** Each range is a chain of comparisons of character codes (capitals 65–90, small letters 97–122, digits 48–57). The ranges do not overlap, so at most one decision can say Yes, and any order gives the same answer.

*Other inputs* (what is typed): Q → `Capital letter`; 7 → `Digit`; # → `Something else`;   → `Something else`.

### Q12: the menu-driven calculator {#q12}

*Q12 [4].* Write a menu-driven program for a simple calculator: it reads two whole numbers, shows the four operations as numbered choices, reads the user's choice and prints the result. It must refuse division by 0 and a choice that is not on the menu.

![Flowchart of Q12: the menu-driven calculator: the path of 12, 5, 4 in orange](../../assets/images/ch09/c09-web-q12-path.png){ width="480" }

*The orange path is the input 12, 5, 4.*

```text
 1  a = int(input("First number: "))
 2  b = int(input("Second number: "))
 3  print("1. Add  2. Subtract  3. Multiply  4. Divide")
 4  choice = int(input("Your choice (1-4): "))
 5  if choice == 1:
 6      print("Sum:", a + b)
 7  elif choice == 2:
 8      print("Difference:", a - b)
 9  elif choice == 3:
10      print("Product:", a * b)
11  elif choice == 4:
12      if b == 0:
13          print("Cannot divide by 0")
14      else:
15          print("Quotient:", a / b)
16  else:
17      print("Not a choice on the menu")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("First number: "))`; 2: `b = int(input("Second number: "))` |
| 3 | Print the menu | 3: `print("1. Add  2. Subtract  3. Multiply  4. Divide")` |
| 4 | Input choice | 4: `choice = int(input("Your choice (1-4): "))` |
| 5 | choice == 1? | 5: `if choice == 1:` |
| 6 | Print a + b | 6: `print("Sum:", a + b)` |
| 7 | choice == 2? | 7: `elif choice == 2:` |
| 8 | Print a − b | 8: `print("Difference:", a - b)` |
| 9 | choice == 3? | 9: `elif choice == 3:` |
| 10 | Print a × b | 10: `print("Product:", a * b)` |
| 11 | choice == 4? | 11: `elif choice == 4:` |
| 12 | Is b == 0? | 12: `if b == 0:` |
| 13 | Print: cannot divide by 0 | 13: `print("Cannot divide by 0")` |
| 14 | Print: not a choice | 17: `print("Not a choice on the menu")` |
| 15 | Print a / b | 15: `print("Quotient:", a / b)` |

**Answer.** One chain asks about the choice (boxes 5, 7, 9, 11): exactly one branch runs. Division has its own decision inside its branch (box 12, a nested `if`), so 0 is refused before `a / b` could stop the program. Box 14 is the `else`: any other choice.

*Other inputs* (what is typed): 12, 5, 1 → `1. Add  2. Subtract  3. Multiply  4. Divide` / `Sum: 17`; 12, 5, 2 → `1. Add  2. Subtract  3. Multiply  4. Divide` / `Difference: 7`; 12, 5, 3 → `1. Add  2. Subtract  3. Multiply  4. Divide` / `Product: 60`; 12, 0, 4 → `1. Add  2. Subtract  3. Multiply  4. Divide` / `Cannot divide by 0`; 12, 5, 7 → `1. Add  2. Subtract  3. Multiply  4. Divide` / `Not a choice on the menu`.

### Q13: the corrected program {#q13}

*Q13 [2].* Find the errors and correct them: `x = int(input("x: "))`, `IF x % 4 = 0:`, `print(x * 4)`, `Else:`, `print(x + 3)` (the third and fifth lines indented).

![Flowchart of Q13: the corrected program](../../assets/images/ch09/c09-ast-q13-path.png){ width="480" }

*The orange path is the input 8.*

```text
 1  x = int(input("x: "))
 2  if x % 4 == 0:
 3      print(x * 4)
 4  else:
 5      print(x + 3)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x | 1: `x = int(input("x: "))` |
| 3 | x % 4 == 0? | 2: `if x % 4 == 0:` |
| 4 | Print x × 4 | 3: `print(x * 4)` |
| 5 | Print x + 3 | 5: `print(x + 3)` |

**Answer.** The keywords are small letters (`if`, `else`) and the comparison needs `==`. The flowchart is of the corrected program: one decision, two outputs. For 8, `8 % 4 == 0` is true, so box 4 prints 32.

*It prints:* `32`.

*Other inputs:* 5 → `8`; 0 → `0`.

### Q14: the positive difference {#q14}

*Q14 [3].* Write a program that reads two whole numbers and prints their positive difference: the larger minus the smaller. Draw its flowchart.

![Flowchart of Q14: the positive difference](../../assets/images/ch09/c09-ast-q14-path.png){ width="480" }

*The orange path is the input 5, 7.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  if a > b:
 4      d = a - b
 5  else:
 6      d = b - a
 7  print("Positive difference:", d)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))` |
| 3 | a > b? | 3: `if a > b:` |
| 4 | d = a - b | 4: `d = a - b` |
| 5 | d = b - a | 6: `d = b - a` |
| 6 | Print "Positive difference:", d | 7: `print("Positive difference:", d)` |

**Answer.** One decision, two ways, and the print once after them: line 3 is box 3, line 4 box 4 (Yes), line 6 box 5 (No), line 7 box 6. It is the flowchart printed beside Q14 in the book. For 5 and 7, `5 > 7` is `False`, so box 5 gives 2.

*It prints:* `Positive difference: 2`.

*Other inputs:* 9, 4 → `Positive difference: 5`; 3, 3 → `Positive difference: 0`.

### Q15: the traffic signal typed as Red {#q15}

*Q15 [2].* (a) What does this program print when the user types `Red`? Why? (b) Change it so that it also tells the user when the colour is not one of the three.

![Flowchart of Q15: the traffic signal typed as Red](../../assets/images/ch09/c09-ast-q15-path.png){ width="480" }

*The orange path is the input Red.*

```text
 1  signal = input("Colour: ")
 2  if signal == "red" or signal == "RED":
 3      print("Stop")
 4  elif signal == "orange" or signal == "ORANGE":
 5      print("Slow down")
 6  elif signal == "green" or signal == "GREEN":
 7      print("Go")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input signal | 1: `signal = input("Colour: ")` |
| 3 | signal == "red" or signal == "RED"? | 2: `if signal == "red" or signal == "RED":` |
| 4 | Print "Stop" | 3: `print("Stop")` |
| 5 | signal == "orange" or signal == "ORANGE"? | 4: `elif signal == "orange" or signal == "ORANGE":` |
| 6 | Print "Slow down" | 5: `print("Slow down")` |
| 7 | signal == "green" or signal == "GREEN"? | 6: `elif signal == "green" or signal == "GREEN":` |
| 8 | Print "Go" | 7: `print("Go")` |

**Answer.** (a) Nothing after the input line: `"Red"` is neither `"red"` nor `"RED"`, so all three decisions say No and the path goes to Stop (the orange path). (b) An `else` at the end, with `print("Not a signal colour")`, is one more output box on the last No.

*It prints:* nothing after the input.

*Other inputs:* red → `Stop`; GREEN → `Go`; orange → `Slow down`.

### Q16: the grade table with gaps, fixed {#q16}

*Q16 [3].* A school's grade table says: above 85: A; below 85 and from 75: B; below 75 and from 50: C; above 30 and up to 50: D; below 30: Reappear. (a) Which percentages get no grade from this table? (b) Write the ladder in Python so that every percentage gets exactly one grade.

![Flowchart of Q16: the grade table with gaps, fixed](../../assets/images/ch09/c09-ast-q16-path.png){ width="480" }

*The orange path is the run of the program with the values in its first line.*

```text
 1  per = 85
 2  if per >= 85:
 3      print("A")
 4  elif per >= 75:
 5      print("B")
 6  elif per >= 50:
 7      print("C")
 8  elif per >= 30:
 9      print("D")
10  else:
11      print("Reappear")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | per = 85 | 1: `per = 85` |
| 3 | per ≥ 85? | 2: `if per >= 85:` |
| 4 | Print "A" | 3: `print("A")` |
| 5 | per ≥ 75? | 4: `elif per >= 75:` |
| 6 | Print "B" | 5: `print("B")` |
| 7 | per ≥ 50? | 6: `elif per >= 50:` |
| 8 | Print "C" | 7: `print("C")` |
| 9 | per ≥ 30? | 8: `elif per >= 30:` |
| 10 | Print "D" | 9: `print("D")` |
| 11 | Print "Reappear" | 11: `print("Reappear")` |

**Answer.** (a) 85 and 30 get no grade; 50 is in two slabs. (b) A ladder from the top with `>=`: the orange path is 85, which gets A at the first decision.

*It prints:* `A`.

### Q17: the driving licence {#q17}

*Q17 [2].* Write a program that reads a person's name and age, and says whether the person may apply for a driving licence (18 years or older) or how many years they must wait.

![Flowchart of Q17: the driving licence](../../assets/images/ch09/c09-ast-q17-path.png){ width="480" }

*The orange path is the input Riya, 16.*

```text
 1  name = input("Name: ")
 2  age = int(input("Age: "))
 3  if age >= 18:
 4      print(name, "may apply now")
 5  else:
 6      print("Wait", 18 - age, "years")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input name, age | 1: `name = input("Name: ")`; 2: `age = int(input("Age: "))` |
| 3 | age ≥ 18? | 3: `if age >= 18:` |
| 4 | Print name, "may apply now" | 4: `print(name, "may apply now")` |
| 5 | Print "Wait", 18 - age, "years" | 6: `print("Wait", 18 - age, "years")` |

**Answer.** One two-way decision. For Riya, 16: `16 >= 18` is `False`, so box 5 prints the years still to wait.

*It prints:* `Wait 2 years`.

*Other inputs:* Arjun, 18 → `Arjun may apply now`; Meena, 25 → `Meena may apply now`.

### Q18: average or the larger {#q18}

*Q18 [3].* Write a program that reads two numbers. If both are greater than 10, it prints their average; otherwise it prints the larger of the two.

![Flowchart of Q18: average or the larger](../../assets/images/ch09/c09-ast-q18-path.png){ width="480" }

*The orange path is the input 12, 30.*

```text
 1  a = float(input("a: "))
 2  b = float(input("b: "))
 3  if a > 10 and b > 10:
 4      print("Average:", (a + b) / 2)
 5  elif a > b:
 6      print("Larger:", a)
 7  else:
 8      print("Larger:", b)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = float(input("a: "))`; 2: `b = float(input("b: "))` |
| 3 | a > 10 and b > 10? | 3: `if a > 10 and b > 10:` |
| 4 | Print "Average:", (a + b) / 2 | 4: `print("Average:", (a + b) / 2)` |
| 5 | a > b? | 5: `elif a > b:` |
| 6 | Print "Larger:", a | 6: `print("Larger:", a)` |
| 7 | Print "Larger:", b | 8: `print("Larger:", b)` |

**Answer.** The first decision joins two tests with `and`; the second is asked only when the first said No. For 12 and 30 both are above 10, so box 4 prints the average.

*It prints:* `Average: 21.0`.

*Other inputs:* 4, 30 → `Larger: 30.0`; 9, 5 → `Larger: 9.0`; 7, 7 → `Larger: 7.0`.

### Q19: socks in a slab {#q19}

*Q19 [2].* The store sells socks at ₹100 a pair, but at ₹70 a pair for an order of 100 pairs or more. Write a program that reads the number of pairs and prints the cost.

![Flowchart of Q19: socks in a slab](../../assets/images/ch09/c09-ast-q19-path.png){ width="480" }

*The orange path is the input 120.*

```text
 1  n = int(input("Pairs: "))
 2  if n >= 100:
 3      price = 70
 4  else:
 5      price = 100
 6  print("Cost:", n * price)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Pairs: "))` |
| 3 | n ≥ 100? | 2: `if n >= 100:` |
| 4 | price = 70 | 3: `price = 70` |
| 5 | price = 100 | 5: `price = 100` |
| 6 | Print "Cost:", n × price | 6: `print("Cost:", n * price)` |

**Answer.** The decision chooses the price (box 4 or 5); the cost is worked out once, in box 6. For 120 pairs: 120 × 70 = 8400.

*It prints:* `Cost: 8400`.

*Other inputs:* 99 → `Cost: 9900`; 100 → `Cost: 7000`.

### Q20: the kind of triangle {#q20}

*Q20 [3].* Three sides a, b and c make a triangle. Write a program that says whether it is equilateral (all sides equal), isosceles (two sides equal) or scalene (no two equal).

![Flowchart of Q20: the kind of triangle](../../assets/images/ch09/c09-ast-q20-path.png){ width="480" }

*The orange path is the input 5, 5, 8.*

```text
 1  a = float(input("a: "))
 2  b = float(input("b: "))
 3  c = float(input("c: "))
 4  if a == b == c:
 5      print("Equilateral")
 6  elif a == b or b == c or a == c:
 7      print("Isosceles")
 8  else:
 9      print("Scalene")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b, c | 1: `a = float(input("a: "))`; 2: `b = float(input("b: "))`; 3: `c = float(input("c: "))` |
| 3 | a == b == c? | 4: `if a == b == c:` |
| 4 | Print "Equilateral" | 5: `print("Equilateral")` |
| 5 | a == b or b == c or a == c? | 6: `elif a == b or b == c or a == c:` |
| 6 | Print "Isosceles" | 7: `print("Isosceles")` |
| 7 | Print "Scalene" | 9: `print("Scalene")` |

**Answer.** The equilateral test comes first: three equal sides also have two equal sides. For 5, 5, 8 the second decision says Yes.

*It prints:* `Isosceles`.

*Other inputs:* 6, 6, 6 → `Equilateral`; 4, 5, 6 → `Scalene`.

### Q21: a vowel or not {#q21}

*Q21 [2].* Write a program that reads a letter and says whether it is a vowel.

![Flowchart of Q21: a vowel or not](../../assets/images/ch09/c09-ast-q21-path.png){ width="480" }

*The orange path is the input e.*

```text
 1  ch = input("One letter: ")
 2  if ch in "aeiouAEIOU":
 3      print(ch, "is a vowel")
 4  else:
 5      print(ch, "is not a vowel")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input ch | 1: `ch = input("One letter: ")` |
| 3 | ch in "aeiouAEIOU"? | 2: `if ch in "aeiouAEIOU":` |
| 4 | Print ch, "is a vowel" | 3: `print(ch, "is a vowel")` |
| 5 | Print ch, "is not a vowel" | 5: `print(ch, "is not a vowel")` |

**Answer.** One decision with the membership operator `in`. For `e` it says Yes. (The empty string is in every string, so pressing Enter alone also says "vowel": the book's trap.)

*It prints:* `e is a vowel`.

*Other inputs:* K → `K is not a vowel`; U → `U is a vowel`.

### Check yourself 9.3 (1): free delivery for 999? {#cy-free}

*Check yourself, section 9.3.* What does the free-delivery program print when `bill` is exactly 999? (Delivery is ₹49, free when the bill is above ₹999.)

![Flowchart of Check yourself 9.3 (1): free delivery for 999?: the path of 999 in orange](../../assets/images/ch09/c09-web-cy-free-path.png){ width="480" }

*The orange path is the run with 999 in the first line.*

```text
 1  bill = 999
 2  delivery = 49
 3  if bill > 999:
 4      delivery = 0
 5  print(bill + delivery)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input bill | 1: `bill = 999` |
| 3 | delivery = 49 | 2: `delivery = 49` |
| 4 | bill > 999? | 3: `if bill > 999:` |
| 5 | delivery = 0 | 4: `delivery = 0` |
| 6 | Print bill + delivery | 5: `print(bill + delivery)` |

**Answer.** 1048. Box 4 asks "999 > 999?", which is No, so box 5 is skipped and the ₹49 stays. "Above ₹999" means 1000 or more.

*Other inputs* (the values in the first line): 1250 → `1250`; 1000 → `1000`.

### Check yourself 9.3 (2): out of stock {#cy-stock}

*Check yourself, section 9.3.* Write one `if` statement that prints "Out of stock" when `qty` is 0.

![Flowchart of Check yourself 9.3 (2): out of stock: the path of 0 in orange](../../assets/images/ch09/c09-web-cy-stock-path.png){ width="480" }

*The orange path is the input 0.*

```text
 1  qty = int(input("Quantity: "))
 2  if qty == 0:
 3      print("Out of stock")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input qty | 1: `qty = int(input("Quantity: "))` |
| 3 | qty == 0? | 2: `if qty == 0:` |
| 4 | Print: Out of stock | 3: `print("Out of stock")` |

**Answer.** A one-way `if`: for 0 the path goes through box 4; for any other quantity it goes straight to Stop and nothing is printed.

*Other inputs* (what is typed): 5 → nothing printed.

### Check yourself 9.3 (3): the smart heater {#cy-heater}

*Check yourself, section 9.3.* A smart heater must switch on when the room is below 20 °C, and off at 20 °C or more. Write it.

![Flowchart of Check yourself 9.3 (3): the smart heater: the path of 18.5 in orange](../../assets/images/ch09/c09-web-cy-heater-path.png){ width="480" }

*The orange path is the input 18.5.*

```text
 1  temp = float(input("Room temperature: "))
 2  if temp < 20:
 3      heater = "on"
 4  else:
 5      heater = "off"
 6  print("Heater", heater)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input temp | 1: `temp = float(input("Room temperature: "))` |
| 3 | temp < 20? | 2: `if temp < 20:` |
| 4 | heater = "on" | 3: `heater = "on"` |
| 5 | heater = "off" | 5: `heater = "off"` |
| 6 | Print heater | 6: `print("Heater", heater)` |

**Answer.** `if temp < 20:` sets `heater = "on"`; the `else` (box 5) sets it to "off". Exactly 20 is not below 20.

*Other inputs* (what is typed): 20 → `Heater off`; 25 → `Heater off`.

### Check yourself 9.4 (2): pass or fail with >= 33 {#cy-pass}

*Check yourself, section 9.4.* Write an `if`–`else` that prints "Pass" for `marks` of 33 or more, and "Fail" otherwise.

![Flowchart of Check yourself 9.4 (2): pass or fail with >= 33: the path of 33 in orange](../../assets/images/ch09/c09-web-cy-pass-path.png){ width="480" }

*The orange path is the input 33.*

```text
 1  marks = int(input("Marks: "))
 2  if marks >= 33:
 3      print("Pass")
 4  else:
 5      print("Fail")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input marks | 1: `marks = int(input("Marks: "))` |
| 3 | marks ≥ 33? | 2: `if marks >= 33:` |
| 4 | Print Pass | 3: `print("Pass")` |
| 5 | Print Fail | 5: `print("Fail")` |

**Answer.** `if marks >= 33:` then `print("Pass")`; `else:` then `print("Fail")`. Compare with Q1: with `>=`, 33 passes.

*Other inputs* (what is typed): 32 → `Fail`; 70 → `Pass`.

### Check yourself 9.6 (2): one header with and {#cy-and}

*Check yourself, section 9.6.* Rewrite with `and`: `if bill > 999:` with, inside it, `if member:` and `points = 50`.

![Flowchart of Check yourself 9.6 (2): one header with and: the path of 1200, True in orange](../../assets/images/ch09/c09-web-cy-and-path.png){ width="480" }

*The orange path is the run with 1200, True in the first line.*

```text
 1  bill, member = 1200, True
 2  points = 0
 3  if bill > 999 and member:
 4      points = 50
 5  print(points)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input bill, member | 1: `bill, member = 1200, True` |
| 3 | points = 0 | 2: `points = 0` |
| 4 | bill > 999 and member? | 3: `if bill > 999 and member:` |
| 5 | points = 50 | 4: `points = 50` |
| 6 | Print points | 5: `print(points)` |

**Answer.** `if bill > 999 and member:` with `points = 50` in its block: one decision box (box 4), no nesting.

*Other inputs* (the values in the first line): 1200, False → `0`; 500, True → `0`.


---

*Every output on this page was made by running Python 3.12.0.*
