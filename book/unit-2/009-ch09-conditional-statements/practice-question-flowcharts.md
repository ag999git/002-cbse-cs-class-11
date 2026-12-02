# Practice: the flowcharts of the questions

*Chapter 9 · Practice, all sections. Every printed question of Chapter 9 that has a program or a decision, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered as in the book. The path of one input is drawn in thick orange; the pale boxes and arrows are the branches that input did not take. The table under each program says which box is which line. To watch any of them run box by box with your own inputs, open [Which branch runs?](see-it-which-branch-runs.md) and choose the question.

**Drawing a flowchart in the exam.** Start and Stop in rounded boxes; input and output in parallelograms; work in rectangles; one diamond for every condition, with its two arrows labelled Yes and No. An `elif` chain is a ladder of diamonds, each No going down to the next; an `else` is the last No; a nested `if` is a diamond on a Yes (or No) branch of another. Number the boxes, and every branch must reach Stop.

| Question | Where in the book |
|---|---|
| [Exam Corner: positive, negative or zero](#q-sign) | Exam Corner, write code [2] |
| [Exam Corner: five grades and "Needs improvement"](#q-grade5) | Exam Corner, write code [3] |
| [Q1: pass or fail with > 33](#q1) | Q1 [1] |
| [Q5: the corrected program](#q5) | Q5 [2] |
| [Q6: both, three, five or neither](#q6) | Q6 [3] |
| [Q7: the delivery charge](#q7) | Q7 [3] |
| [Q10 (a): points with a nested if](#q10a) | Q10 (a) [4] |
| [Q10 (b): points without nesting](#q10b) | Q10 (b) [4] |
| [Q11: what kind of character?](#q11) | Q11 [4] |
| [Q12: the menu-driven calculator](#q12) | Q12 [4] |
| [Check yourself 9.3 (1): free delivery for 999?](#cy-free) | Check yourself, section 9.3 |
| [Check yourself 9.3 (2): out of stock](#cy-stock) | Check yourself, section 9.3 |
| [Check yourself 9.3 (3): the smart heater](#cy-heater) | Check yourself, section 9.3 |
| [Check yourself 9.4 (1): the member price](#cy-member) | Check yourself, section 9.4 |
| [Check yourself 9.4 (2): pass or fail with >= 33](#cy-pass) | Check yourself, section 9.4 |
| [Check yourself 9.5 (1): the discount for 999](#cy-discount) | Check yourself, section 9.5 |
| [Check yourself 9.6 (2): one header with and](#cy-and) | Check yourself, section 9.6 |

## Exam Corner: positive, negative or zero {#q-sign}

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

## Exam Corner: five grades and "Needs improvement" {#q-grade5}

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

## Q1: pass or fail with > 33 {#q1}

*Q1 [1].* What is the output? `marks = 33`, then `if marks > 33: print("Pass")`, `else: print("Fail")`.

![Flowchart of Q1: pass or fail with > 33: the path of 33 in orange](../../assets/images/ch09/c09-web-q1-path.png){ width="480" }

*The orange path is the input 33.*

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

## Q5: the corrected program {#q5}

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

## Q6: both, three, five or neither {#q6}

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

## Q7: the delivery charge {#q7}

*Q7 [3].* Write a program to read the bill amount and print the delivery charge: free for ₹1000 or more, ₹49 for ₹500 to ₹999, ₹79 below ₹500. Print the total too.

![Flowchart of Q7: the delivery charge: the path of 650 in orange](../../assets/images/ch09/c09-web-q7-path.png){ width="480" }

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

## Q10 (a): points with a nested if {#q10a}

*Q10 (a) [4].* The store gives points: a member with a bill above ₹2000 gets 100 points, a member with a smaller bill 20, and a non-member 0. Write it with a nested `if`.

![Flowchart of Q10 (a): points with a nested if: the path of True, 2500 in orange](../../assets/images/ch09/c09-web-q10a-path.png){ width="480" }

*The orange path is the input True, 2500.*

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

## Q10 (b): points without nesting {#q10b}

*Q10 (b) [4].* The same points (member with a bill above ₹2000: 100; other members: 20; non-members: 0), written without nesting.

![Flowchart of Q10 (b): points without nesting: the path of True, 1500 in orange](../../assets/images/ch09/c09-web-q10b-path.png){ width="480" }

*The orange path is the input True, 1500.*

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

## Q11: what kind of character? {#q11}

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

## Q12: the menu-driven calculator {#q12}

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

## Check yourself 9.3 (1): free delivery for 999? {#cy-free}

*Check yourself, section 9.3.* What does the free-delivery program print when `bill` is exactly 999? (Delivery is ₹49, free when the bill is above ₹999.)

![Flowchart of Check yourself 9.3 (1): free delivery for 999?: the path of 999 in orange](../../assets/images/ch09/c09-web-cy-free-path.png){ width="480" }

*The orange path is the input 999.*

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

## Check yourself 9.3 (2): out of stock {#cy-stock}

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

## Check yourself 9.3 (3): the smart heater {#cy-heater}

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

## Check yourself 9.4 (1): the member price {#cy-member}

*Check yourself, section 9.4.* In the member-price program (price ₹1000, members pay 90%), what is `pay` when `member` is `True`? Why is it a `float`?

![Flowchart of Check yourself 9.4 (1): the member price: the path of 1000, True in orange](../../assets/images/ch09/c09-web-cy-member-path.png){ width="480" }

*The orange path is the input 1000, True.*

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

## Check yourself 9.4 (2): pass or fail with >= 33 {#cy-pass}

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

## Check yourself 9.5 (1): the discount for 999 {#cy-discount}

*Check yourself, section 9.5.* In the discount program (20% from ₹5000, 10% from ₹2000, 5% from ₹1000, none below), what are `d` and the amount to pay for a bill of 999?

![Flowchart of Check yourself 9.5 (1): the discount for 999: the path of 999 in orange](../../assets/images/ch09/c09-web-cy-discount-path.png){ width="480" }

*The orange path is the input 999.*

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

## Check yourself 9.6 (2): one header with and {#cy-and}

*Check yourself, section 9.6.* Rewrite with `and`: `if bill > 999:` with, inside it, `if member:` and `points = 50`.

![Flowchart of Check yourself 9.6 (2): one header with and: the path of 1200, True in orange](../../assets/images/ch09/c09-web-cy-and-path.png){ width="480" }

*The orange path is the input 1200, True.*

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

*Every output on this page was made by running Python 3.12.7.*
