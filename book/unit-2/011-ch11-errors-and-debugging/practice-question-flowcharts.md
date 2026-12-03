# Practice: the flowcharts of the questions

*Chapter 11 · Practice, all sections. Every printed question of Chapter 11 that has a program, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. When a program stops with a **run-time error**, the orange path ends at the box whose line Python could not carry out, and the boxes after it stay pale. A program with a **syntax error** never runs, so it has no path: its flowchart is drawn for the corrected program.

**Check yourself questions.** The Check yourself questions of this chapter have one-line programs only (such as `print("Marks: " + 45)`); a one-box flowchart would show nothing, so they are not drawn here.

| Question | Where in the book |
|---|---|
| [Exam Corner, rewrite: pass or fail, corrected](#q-ec) | Exam Corner, rewrite [2] |
| [Q5: the even numbers up to n, corrected](#q5) | Q5 [2] |
| [Q6: the bills until 0, corrected](#q6) | Q6 [3] |
| [Q7: as given (average and ratio)](#q7) | Q7 [3], as given |
| [Q7: corrected](#q7-fixed) | Q7 [3], corrected |
| [Q8: the largest until 0, as written](#q8) | Q8 [4], as written |
| [Q8: the largest until 0, corrected](#q8-fixed) | Q8 [4], corrected |

## Exam Corner, rewrite: pass or fail, corrected {#q-ec}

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

## Q5: the even numbers up to n, corrected {#q5}

*Q5 [2].* Rewrite the following code after removing the errors and underline each correction: `n = int(input("n: "))` / `for i in range(1, n + 1)` / `if i % 2 = 0:` (indented) / `print(i, "is even")` (indented twice).

![Flowchart of Q5: the even numbers up to n, corrected: the path of 4 in orange](../../assets/images/ch11/c11-web-q5-path.png){ width="480" }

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

## Q6: the bills until 0, corrected {#q6}

*Q6 [3].* Rewrite the following code after removing the errors and underline each correction (a bill of 0 ends the input): `total = 0` / `count = 0` / `While True:` / `bill = float(input("Bill: ")` / `if bill == 0:` / `break` / `total = total + bill` / `count = count + 1` / `print("Bills:", count "Total:", total)`.

![Flowchart of Q6: the bills until 0, corrected: the path of 450, 1200, 0 in orange](../../assets/images/ch11/c11-web-q6-path.png){ width="480" }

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

## Q7: as given (average and ratio) {#q7}

*Q7 [3], as given.* Identify the kind of each error and correct it: `a = int(input("a: "))` / `b = int(input("b: "))` / `print("Average:", a + b / 2)` / `print("Ratio:", a / b)`.

![Flowchart of Q7: as given (average and ratio): the path of 450, 1200 in orange](../../assets/images/ch11/c11-web-q7-path.png){ width="480" }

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

## Q7: corrected {#q7-fixed}

*Q7 [3], corrected.* The same program with both errors corrected: brackets round `a + b`, and the ratio printed only when `b` is not 0.

![Flowchart of Q7: corrected: the path of 450, 1200 in orange](../../assets/images/ch11/c11-web-q7-fixed-path.png){ width="480" }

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

## Q8: the largest until 0, as written {#q8}

*Q8 [4], as written.* A student's program is meant to print the largest of the numbers typed until 0: `x = int(input("Number: "))` / `big = x` / `while x != 0:` / `x = int(input("Number: "))` / `if x > big:` / `big = x` / `print("Largest:", big)` (indented into the `if`). For 9, 4, 2, 0 it prints no answer at all. Find the logical error and correct the program.

![Flowchart of Q8: the largest until 0, as written: the path of 9, 4, 2, 0 in orange](../../assets/images/ch11/c11-web-q8-path.png){ width="480" }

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

## Q8: the largest until 0, corrected {#q8-fixed}

*Q8 [4], corrected.* The same program with `print("Largest:", big)` moved back to the left edge, after the loop.

![Flowchart of Q8: the largest until 0, corrected: the path of 9, 4, 2, 0 in orange](../../assets/images/ch11/c11-web-q8-fixed-path.png){ width="480" }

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


---

*Every output and every error message on this page was made by running Python 3.12.7.*
