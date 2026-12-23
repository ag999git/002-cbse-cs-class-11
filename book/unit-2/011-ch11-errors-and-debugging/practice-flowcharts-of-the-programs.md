# Practice: the flowcharts of the programs

*Chapter 11 · Practice, all sections. Every program of Chapter 11, in the sections and in the questions, with its flowchart. The programs of the sections are drawn on their section pages (linked below); the programs of the questions are drawn here, with the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. When a program stops with a **run-time error**, the orange path ends at the box whose line Python could not carry out, and the boxes after it stay pale. A program with a **syntax error** never runs, so it has no path: its flowchart is drawn for the corrected program.

**Questions not drawn.** Q1 to Q5, Q9 and Q10 at the end of the chapter ask about single lines (such as `print([5, 8][2])`) whose answer is the name of an error; the Check yourself programs below show how such a line looks as a flowchart.

## The programs of the sections

Each link opens the flowchart on the page of its section.

| Program | Where in the book |
|---|---|
| [The percentage calculator (11.3): a letter typed for a digit](more-11-3-run-time.md#percent) | Section 11.3 |
| [A class with no students (11.3): the error in the untested branch](more-11-3-run-time.md#noclass) | Section 11.3 |
| [Three test marks added (11.4): joined, not added](more-11-4-logical.md#marks3) | Section 11.4 |
| [Three test marks added, corrected (11.4)](more-11-4-logical.md#marks3-fixed) | Section 11.4 |
| [Meant to add 1 + 2 + … + n (11.4): one short](more-11-4-logical.md#sum1n) | Section 11.4 |
| [Meant to add 1 + 2 + … + n, corrected (11.4)](more-11-4-logical.md#sum1n-fixed) | Section 11.4 |
| [One program, three mistakes (11.5): run 3, after the two names are corrected](more-11-5-three-kinds.md#three) | Section 11.5 |
| [One program, three mistakes (11.5): all three corrected](more-11-5-three-kinds.md#three-fixed) | Section 11.5 |
| [The mistake is on line 2 (11.6)](more-11-6-reading-errors.md#line2) | Section 11.6 |
| [The mistake is on line 2, corrected (11.6)](more-11-6-reading-errors.md#line2-fixed) | Section 11.6 |
| [average.py (11.6, Figure 11.4): the mistake is on line 2](more-11-6-reading-errors.md#average) | Section 11.6, Figure 11.4 |
| [Worked example 1 (11.8): even or odd, corrected](more-11-8-correcting-code.md#we1) | Section 11.8, Worked example 1 |
| [Worked example 2 (11.8): the sum of 1 to 5, corrected](more-11-8-correcting-code.md#we2) | Section 11.8, Worked example 2 |
| [Worked example 3 (11.8): the cost of 3 shirts, corrected](more-11-8-correcting-code.md#we3) | Section 11.8, Worked example 3 |

## The programs of the questions

| Question | Where in the book |
|---|---|
| [Exam Corner, rewrite: pass or fail, corrected](#q-ec) | Exam Corner, rewrite [2] |
| [Q6: the even numbers up to n, corrected](#q6) | Q6 [2] |
| [Q7: the bills until 0, corrected](#q7) | Q7 [3] |
| [Q8: as given (average and ratio)](#q8) | Q8 [3], as given |
| [Q8: corrected](#q8-fixed) | Q8 [3], corrected |
| [Q11: prime or not, only the syntax errors corrected (Flag left as given)](#q11-flag) | Q11 [3], the syntax errors corrected, `Flag` left as given |
| [Q11: prime or not, corrected](#q11) | Q11 [3], corrected |
| [Q12: the largest until 0, as written](#q12) | Q12 [4], as written |
| [Q12: the largest until 0, corrected](#q12-fixed) | Q12 [4], corrected |

### Exam Corner, rewrite: pass or fail, corrected {#q-ec}

*Exam Corner, rewrite [2].* Rewrite the following code after removing the errors and underline each correction: `marks = int(input("Marks: "))` / `if marks >= 33` / `print("Pass")` (indented) / `Else:` / `print("Fail")` (indented).

![Flowchart of Exam Corner, rewrite: pass or fail, corrected: the path of 33 in orange](../../assets/images/ch11/c11-web-q-ec-path.png){ width="480" }

*The orange path is the run with the input 33.*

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
| 4 | Print "Pass" | 3: `print("Pass")` |
| 5 | Print "Fail" | 5: `print("Fail")` |

*The screen for 33:*

```text
Marks: 33
Pass
```

**Answer.** Two corrections: the colon after `if marks >= 33`, and `else` in small letters. The flowchart is of the corrected program (the given one never runs: Python finds the missing colon first). 33 is the edge value: `>=` makes it a pass.

*Other inputs:* 32 → `Fail`.

### Q6: the even numbers up to n, corrected {#q6}

*Q6 [2].* Rewrite the following code after removing the errors and underline each correction: `n = int(input("n: "))` / `for i in range(1, n + 1)` / `if i % 2 = 0:` (indented) / `print(i, "is even")` (indented twice).

![Flowchart of Q6: the even numbers up to n, corrected: the path of 4 in orange](../../assets/images/ch11/c11-web-q6-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("n: "))
 2  for i in range(1, n + 1):
 3      if i % 2 == 0:
 4          print(i, "is even")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | i = 1 | 2: `for i in range(1, n + 1):` |
| 4 | i ≤ n? | 2: `for i in range(1, n + 1):` |
| 5 | i % 2 == 0? | 3: `if i % 2 == 0:` |
| 6 | Print i, "is even" | 4: `print(i, "is even")` |
| 7 | i = i + 1 | 2: `for i in range(1, n + 1):` |

*The screen for 4:*

```text
n: 4
2 is even
4 is even
```

**Answer.** The colon after the `for` header, and `==` to compare in the `if`. The `for` loop is drawn in its `while` form (Chapter 10): `i` starts at 1, the test `i ≤ n`, the update `i = i + 1`; inside it the decision prints only the even numbers.

*Other inputs:* 1 → nothing printed; 7 → `2 is even` / `4 is even` / `6 is even`.

### Q7: the bills until 0, corrected {#q7}

*Q7 [3].* Rewrite the following code after removing the errors and underline each correction (a bill of 0 ends the input): `total = 0` / `count = 0` / `While True:` / `bill = float(input("Bill: ")` / `if bill == 0:` / `break` / `total = total + bill` / `count = count + 1` / `print("Bills:", count "Total:", total)`.

![Flowchart of Q7: the bills until 0, corrected: the path of 450, 1200, 0 in orange](../../assets/images/ch11/c11-web-q7-path.png){ width="480" }

*The orange path is the run with the input 450, 1200, 0.*

```text
 1  total = 0
 2  count = 0
 3  while True:
 4      bill = float(input("Bill: "))
 5      if bill == 0:
 6          break
 7      total = total + bill
 8      count = count + 1
 9  print("Bills:", count, "Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 0 count = 0 | 1: `total = 0`; 2: `count = 0` |
| 3 | Input bill | 4: `bill = float(input("Bill: "))` |
| 4 | bill == 0? | 5: `if bill == 0:` |
| 5 | total = total + bill count = count + 1 | 7: `total = total + bill`; 8: `count = count + 1` |
| 6 | Print "Bills:", count, "Total:", total | 9: `print("Bills:", count, "Total:", total)` |
| – | The arrow back to box 3 (no box: there is no test) | 3: `while True:` |

*The screen for 450, 1200, 0:*

```text
Bill: 450
Bill: 1200
Bill: 0
Bills: 2 Total: 1650.0
```

**Answer.** `while` in small letters; the bracket of `float(` closed; a comma between `count` and `"Total:"`. `while True:` has no test at the top: the arrow back goes to the input box, and the only way out is the `break` when 0 is typed.

*Other inputs:* 0 → `Bills: 0 Total: 0`.

### Q8: as given (average and ratio) {#q8}

*Q8 [3], as given.* Identify the kind of each error and correct it: `a = int(input("a: "))` / `b = int(input("b: "))` / `print("Average:", a + b / 2)` / `print("Ratio:", a / b)`.

![Flowchart of Q8: as given (average and ratio): the path of 450, 1200 in orange](../../assets/images/ch11/c11-web-q8-path.png){ width="480" }

*The orange path is the run with the input 450, 1200.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  print("Average:", a + b / 2)
 4  print("Ratio:", a / b)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))` |
| 3 | Print "Average:", a + b / 2 | 3: `print("Average:", a + b / 2)` |
| 4 | Print "Ratio:", a / b | 4: `print("Ratio:", a / b)` |

*The screen for 450, 1200:*

```text
a: 450
b: 1200
Average: 1050.0
Ratio: 0.375
```

**Answer.** The given program has no syntax error, so it runs. For 450 and 1200 it prints a wrong average, 1050.0 (a **logical** error: `/` is done before `+`). For 6 and 0 it prints the wrong average and then stops at box 4 with a `ZeroDivisionError` (a **run-time** error).

*Other inputs:* 6, 0 → `Average: 6.0`, then Python stops at box 4: `ZeroDivisionError: division by zero`.

### Q8: corrected {#q8-fixed}

*Q8 [3], corrected.* The same program with both errors corrected: brackets round `a + b`, and the ratio printed only when `b` is not 0.

![Flowchart of Q8: corrected: the path of 450, 1200 in orange](../../assets/images/ch11/c11-web-q8-fixed-path.png){ width="480" }

*The orange path is the run with the input 450, 1200.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  print("Average:", (a + b) / 2)
 4  if b != 0:
 5      print("Ratio:", a / b)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))` |
| 3 | Print "Average:", (a + b) / 2 | 3: `print("Average:", (a + b) / 2)` |
| 4 | b ≠ 0? | 4: `if b != 0:` |
| 5 | Print "Ratio:", a / b | 5: `print("Ratio:", a / b)` |

*The screen for 450, 1200:*

```text
a: 450
b: 1200
Average: 825.0
Ratio: 0.375
```

**Answer.** For 450 and 1200 the average is 825.0; for 6 and 0 the average is 3.0 and the ratio is not attempted, so the program ends normally.

*Other inputs:* 6, 0 → `Average: 3.0`.

### Q11: prime or not, only the syntax errors corrected (Flag left as given) {#q11-flag}

*Q11 [3], the syntax errors corrected, `Flag` left as given.* The program meant to say whether a number is prime: `n = int(input("Number: "))` / `flag = 0` / `for i in range(2, n)` / `if n % i == 0:` (indented) / `Flag = 1` (indented twice) / `break` (indented twice) / `if flag = 0:` / `print(n, "is prime")` (indented) / `else` / `print(n, "is not prime")` (indented). Here the three syntax errors are corrected (the colons on lines 3 and 9, `==` on line 7) but line 5 still says `Flag = 1`.

![Flowchart of Q11: prime or not, only the syntax errors corrected (Flag left as given): the path of 9 in orange](../../assets/images/ch11/c11-web-q11-flag-path.png){ width="480" }

*The orange path is the run with the input 9.*

```text
 1  n = int(input("Number: "))
 2  flag = 0
 3  for i in range(2, n):
 4      if n % i == 0:
 5          Flag = 1
 6          break
 7  if flag == 0:
 8      print(n, "is prime")
 9  else:
10      print(n, "is not prime")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | flag = 0 | 2: `flag = 0` |
| 4 | i = 2 | 3: `for i in range(2, n):` |
| 5 | i < n? | 3: `for i in range(2, n):` |
| 6 | n % i == 0? | 4: `if n % i == 0:` |
| 7 | Flag = 1 | 5: `Flag = 1` |
| 8 | i = i + 1 | 3: `for i in range(2, n):` |
| 9 | flag == 0? | 7: `if flag == 0:` |
| 10 | Print n, "is prime" | 8: `print(n, "is prime")` |
| 11 | Print n, "is not prime" | 10: `print(n, "is not prime")` |

*The screen for 9:*

```text
Number: 9
9 is prime
```

**Answer.** The program now runs, and that is how the logical error shows itself. For 9, box 5 gives 1 to a **new** name, `Flag`; `flag` stays 0, so the decision of line 7 takes its Yes arrow and the program says `9 is prime`. No message appears: only a test with a number that is not prime finds this error.

*Other inputs:* 7 → `7 is prime`.

### Q11: prime or not, corrected {#q11}

*Q11 [3], corrected.* The same program with all four errors corrected (line 5 now `flag = 1`).

![Flowchart of Q11: prime or not, corrected: the path of 9 in orange](../../assets/images/ch11/c11-web-q11-path.png){ width="480" }

*The orange path is the run with the input 9.*

```text
 1  n = int(input("Number: "))
 2  flag = 0
 3  for i in range(2, n):
 4      if n % i == 0:
 5          flag = 1
 6          break
 7  if flag == 0:
 8      print(n, "is prime")
 9  else:
10      print(n, "is not prime")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | flag = 0 | 2: `flag = 0` |
| 4 | i = 2 | 3: `for i in range(2, n):` |
| 5 | i < n? | 3: `for i in range(2, n):` |
| 6 | n % i == 0? | 4: `if n % i == 0:` |
| 7 | flag = 1 | 5: `flag = 1` |
| 8 | i = i + 1 | 3: `for i in range(2, n):` |
| 9 | flag == 0? | 7: `if flag == 0:` |
| 10 | Print n, "is prime" | 8: `print(n, "is prime")` |
| 11 | Print n, "is not prime" | 10: `print(n, "is not prime")` |

*The screen for 9:*

```text
Number: 9
9 is not prime
```

**Answer.** For 9 the loop finds 3 divides 9, box 5 sets `flag` to 1 and `break` leaves the loop: `9 is not prime`. For 7 no `i` from 2 to 6 divides it, so `flag` stays 0: `7 is prime`. For 2, `range(2, 2)` is empty, the loop body never runs, and the program says `2 is prime`.

*Other inputs:* 7 → `7 is prime`; 2 → `2 is prime`.

### Q12: the largest until 0, as written {#q12}

*Q12 [4], as written.* A student's program is meant to print the largest of the numbers typed until 0: `x = int(input("Number: "))` / `big = x` / `while x != 0:` / `x = int(input("Number: "))` / `if x > big:` / `big = x` / `print("Largest:", big)` (indented into the `if`). For 9, 4, 2, 0 it prints no answer at all. Find the logical error and correct the program.

![Flowchart of Q12: the largest until 0, as written: the path of 9, 4, 2, 0 in orange](../../assets/images/ch11/c11-web-q12-path.png){ width="480" }

*The orange path is the run with the input 9, 4, 2, 0.*

```text
 1  x = int(input("Number: "))
 2  big = x
 3  while x != 0:
 4      x = int(input("Number: "))
 5      if x > big:
 6          big = x
 7          print("Largest:", big)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x | 1: `x = int(input("Number: "))` |
| 3 | big = x | 2: `big = x` |
| 4 | x ≠ 0? | 3: `while x != 0:` |
| 5 | Input x | 4: `x = int(input("Number: "))` |
| 6 | x > big? | 5: `if x > big:` |
| 7 | big = x | 6: `big = x` |
| 8 | Print "Largest:", big | 7: `print("Largest:", big)` |

*The screen for 9, 4, 2, 0:*

```text
Number: 9
Number: 4
Number: 2
Number: 0
```

**Answer.** The output box is inside the Yes branch of the decision, so it is reached only when a larger number comes. With 9, 4, 2, 0 no larger number comes after 9: the orange path never enters the output box.

*Other inputs:* 4, 9, 12, 0 → `Largest: 9` / `Largest: 12`.

### Q12: the largest until 0, corrected {#q12-fixed}

*Q12 [4], corrected.* The same program with `print("Largest:", big)` moved back to the left edge, after the loop.

![Flowchart of Q12: the largest until 0, corrected: the path of 9, 4, 2, 0 in orange](../../assets/images/ch11/c11-web-q12-fixed-path.png){ width="480" }

*The orange path is the run with the input 9, 4, 2, 0.*

```text
 1  x = int(input("Number: "))
 2  big = x
 3  while x != 0:
 4      x = int(input("Number: "))
 5      if x > big:
 6          big = x
 7  print("Largest:", big)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x | 1: `x = int(input("Number: "))` |
| 3 | big = x | 2: `big = x` |
| 4 | x ≠ 0? | 3: `while x != 0:` |
| 5 | Input x | 4: `x = int(input("Number: "))` |
| 6 | x > big? | 5: `if x > big:` |
| 7 | big = x | 6: `big = x` |
| 8 | Print "Largest:", big | 7: `print("Largest:", big)` |

*The screen for 9, 4, 2, 0:*

```text
Number: 9
Number: 4
Number: 2
Number: 0
Largest: 9
```

**Answer.** The output box is now after the loop, on the No arrow of `x != 0`: it runs once, when 0 is typed. `Largest: 9`.

*Other inputs:* 4, 9, 12, 0 → `Largest: 12`.

## The programs of the Check yourself questions

The Check yourself questions that have code. A line given alone in the book is drawn as it is; where the book gives a single line of a bigger program, an input line is added so that it can run, and the question says so.

| Question | Where in the book |
|---|---|
| [Check yourself 11.2 (2): `while n > 0`, corrected](#cy-112) | Check yourself 11.2 (2) |
| [Check yourself 11.3 (1): `print("Marks: " + 45)`](#cy-113) | Check yourself 11.3 (1) |
| [Check yourself 11.4 (2): the average, as given](#cy-114) | Check yourself 11.4 (2), as given |
| [Check yourself 11.4 (2): the average, corrected](#cy-114-fixed) | Check yourself 11.4 (2), corrected |
| [Check yourself 11.5 (2): `print(totl)`](#cy-115) | Check yourself 11.5 (2) |
| [Check yourself 11.8 (1): `while x > 0`, corrected](#cy-118) | Check yourself 11.8 (1), corrected |
| [Check yourself 11.8 (2): `print("Total" + 50)`](#cy-118b) | Check yourself 11.8 (2) |

### Check yourself 11.2 (2): `while n > 0`, corrected {#cy-112}

*Check yourself 11.2 (2).* Find the syntax error: `while n > 0` (followed by an indented block). Here it is made into a whole program that counts down from n, with the colon put in.

![Flowchart of Check yourself 11.2 (2): `while n > 0`, corrected: the path of 3 in orange](../../assets/images/ch11/c11-web-cy-112-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  n = int(input("n: "))
 2  while n > 0:
 3      print(n)
 4      n = n - 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | n > 0? | 2: `while n > 0:` |
| 4 | Print n | 3: `print(n)` |
| 5 | n = n - 1 | 4: `n = n - 1` |

*The screen for 3:*

```text
n: 3
3
2
1
```

**Answer.** The colon is missing: `while n > 0:`. Corrected, the loop prints n, n − 1, … 1; for 0 the test is False at once and nothing is printed.

*Other inputs:* 0 → nothing printed.

### Check yourself 11.3 (1): `print("Marks: " + 45)` {#cy-113}

*Check yourself 11.3 (1).* Which error does `print("Marks: " + 45)` give, and how is it cured?

![Flowchart of Check yourself 11.3 (1): `print("Marks: " + 45)`: its path in orange](../../assets/images/ch11/c11-web-cy-113-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 2: Python cannot carry out that line and stops with `TypeError: can only concatenate str (not "int") to str`. The pale boxes were never reached.*

```text
 1  print("Marks: " + 45)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print "Marks: " + 45 | 1: `print("Marks: " + 45)` |

*The screen:*

```text
TypeError: can only concatenate str (not "int") to str
```

**Answer.** `TypeError`: a string and a number cannot be joined with `+`. The one-box flowchart shows it: Python stops at box 1 and nothing is printed. Write `print("Marks:", 45)` or `"Marks: " + str(45)`.

### Check yourself 11.4 (2): the average, as given {#cy-114}

*Check yourself 11.4 (2), as given.* `average = a + b / 2` gives 1050.0 for 450 and 1200. Correct it. Here the line is put in a whole program that reads `a` and `b`.

![Flowchart of Check yourself 11.4 (2): the average, as given: the path of 450, 1200 in orange](../../assets/images/ch11/c11-web-cy-114-path.png){ width="480" }

*The orange path is the run with the input 450, 1200.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  average = a + b / 2
 4  print(average)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))` |
| 3 | average = a + b / 2 | 3: `average = a + b / 2` |
| 4 | Print average | 4: `print(average)` |

*The screen for 450, 1200:*

```text
a: 450
b: 1200
1050.0
```

**Answer.** No message: the program ends normally with the wrong answer, 1050.0. That is a logical error: `/` is done before `+`.

### Check yourself 11.4 (2): the average, corrected {#cy-114-fixed}

*Check yourself 11.4 (2), corrected.* The same program with brackets round `a + b`.

![Flowchart of Check yourself 11.4 (2): the average, corrected: the path of 450, 1200 in orange](../../assets/images/ch11/c11-web-cy-114-fixed-path.png){ width="480" }

*The orange path is the run with the input 450, 1200.*

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  average = (a + b) / 2
 4  print(average)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("a: "))`; 2: `b = int(input("b: "))` |
| 3 | average = (a + b) / 2 | 3: `average = (a + b) / 2` |
| 4 | Print average | 4: `print(average)` |

*The screen for 450, 1200:*

```text
a: 450
b: 1200
825.0
```

**Answer.** `average = (a + b) / 2` gives 825.0 for 450 and 1200.

### Check yourself 11.5 (2): `print(totl)` {#cy-115}

*Check yourself 11.5 (2).* Name the kind: `print(totl)` when the variable is `total`.

![Flowchart of Check yourself 11.5 (2): `print(totl)`: its path in orange](../../assets/images/ch11/c11-web-cy-115-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'totl' is not defined`. The pale boxes were never reached.*

```text
 1  total = 50
 2  print(totl)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 50 | 1: `total = 50` |
| 3 | Print totl | 2: `print(totl)` |

*The screen:*

```text
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

**Answer.** A run-time error (`NameError`): the name `totl` was never given a value. Box 1 runs; Python stops at box 2, and Python 3.12 adds the hint "Did you mean: 'total'?".

### Check yourself 11.8 (1): `while x > 0`, corrected {#cy-118}

*Check yourself 11.8 (1), corrected.* Correct and underline: `while x > 0` / `print(x)` / `x = x - 1` (the last two lines indented). Here an input line is added so that `x` has a value.

![Flowchart of Check yourself 11.8 (1): `while x > 0`, corrected: the path of 3 in orange](../../assets/images/ch11/c11-web-cy-118-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  x = int(input("x: "))
 2  while x > 0:
 3      print(x)
 4      x = x - 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x | 1: `x = int(input("x: "))` |
| 3 | x > 0? | 2: `while x > 0:` |
| 4 | Print x | 3: `print(x)` |
| 5 | x = x - 1 | 4: `x = x - 1` |

*The screen for 3:*

```text
x: 3
3
2
1
```

**Answer.** The only error is the missing colon: `while x > 0:`. Corrected, for 3 it prints 3, 2, 1; for 0 it prints nothing.

*Other inputs:* 0 → nothing printed.

### Check yourself 11.8 (2): `print("Total" + 50)` {#cy-118b}

*Check yourself 11.8 (2).* Why is `print("Total" + 50)` worth checking in a "find the errors" question?

![Flowchart of Check yourself 11.8 (2): `print("Total" + 50)`: its path in orange](../../assets/images/ch11/c11-web-cy-118b-path.png){ width="480" }

*The orange path is the run with the input . It ends at box 2: Python cannot carry out that line and stops with `TypeError: can only concatenate str (not "int") to str`. The pale boxes were never reached.*

```text
 1  print("Total" + 50)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print "Total" + 50 | 1: `print("Total" + 50)` |

*The screen:*

```text
TypeError: can only concatenate str (not "int") to str
```

**Answer.** A string and a number cannot be joined with `+`: a `TypeError` when the line runs, so Python stops at box 1. Write `print("Total", 50)`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
