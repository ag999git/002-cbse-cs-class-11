# Practice: the flowcharts of the questions

*Chapter 10 · Practice, all sections. Every printed question of Chapter 10 that has a program or a loop, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a range is drawn in its `while` form (section 10.6): the start, the test, the update.

**Drawing a loop in the exam.** One diamond for the test, with Yes going into the body and No leaving the loop; after the last box of the body, an arrow goes **back up** to the line just above the diamond. A `break` is an arrow from inside the body to the first box after the loop. For `while True:` there is no diamond at the top: the arrow back goes to the first box of the body, and the only way out is the `break`. Number the boxes, and make sure every path can reach Stop.

| Question | Where in the book |
|---|---|
| [Exam Corner: the sum 1 + 1/2 + … + 1/n](#q-ec-sum) | Exam Corner, write code [3] |
| [Exam Corner: a multiplication table](#q-ec-table) | Exam Corner, write code [2] |
| [Exam Corner: rewritten with for (20, 15, 10, 5)](#q-ec-rewrite) | Exam Corner, rewrite [2] |
| [Q1: range(20, 30, 4)](#q1) | Q1 [1] |
| [Q2: k = k * 3 while k < 50](#q2) | Q2 [1] |
| [Q5: rewritten with while (3, 7, 11, 15)](#q5) | Q5 [2] |
| [Q6: predict the output](#q6) | Q6 [2] |
| [Q7: the corrected program](#q7) | Q7 [2] |
| [Q8: the pattern 1 / 1 2 / 1 2 3](#q8) | Q8 [3] |
| [Q10: the factors of a number](#q10) | Q10 [4] |
| [Q11: even and odd until a negative number](#q11) | Q11 [4] |
| [Q12: 1, 4, 9, 16, … and their sum](#q12) | Q12 [4] |
| [Check yourself 10.2 (1): while x > 10 with x = 3](#cy-x10) | Check yourself, section 10.2 |
| [Check yourself 10.5 (1): range(3, 18, 4)](#cy-range) | Check yourself, section 10.5 |
| [Check yourself 10.6 (1): 5 down to 1 with for](#cy-rewrite) | Check yourself, section 10.6 |
| [Check yourself 10.7 (1): continue at 3](#cy-continue) | Check yourself, section 10.7 |
| [Check yourself 10.8 (1): how many times print() runs](#cy-nested) | Check yourself, section 10.8 |
| [Check yourself 10.9 (1): a digit counter given 0](#cy-count0) | Check yourself, section 10.9 |

## Exam Corner: the sum 1 + 1/2 + … + 1/n {#q-ec-sum}

*Exam Corner, write code [3].* Write a program to read n and print the sum 1 + 1/2 + 1/3 + … + 1/n.

![Flowchart of Exam Corner: the sum 1 + 1/2 + … + 1/n: the path of 4 in orange](../../assets/images/ch10/c10-web-q-ec-sum-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      total = total + 1 / i
 5  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | total = total + 1 / i | 4: `total = total + 1 / i` |
| 7 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 8 | Print "Sum:", total | 5: `print("Sum:", total)` |

*The screen for 4:*

```text
n: 4
Sum: 2.083333333333333
```

**Answer.** `total` starts at 0 before the loop. The `for` loop is drawn in its `while` form: `i` starts at 1, the test `i ≤ n` is asked before every iteration, and `i = i + 1` is the update. Each iteration adds the next term, `1 / i`. The range is `range(1, n + 1)` because the stop is left out.

*Other inputs:* 1 → `Sum: 1.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Exam Corner: the sum 1 + 1/2 + … + 1/n".*

## Exam Corner: a multiplication table {#q-ec-table}

*Exam Corner, write code [2].* Write a program to print the multiplication table of a number read from the user, from × 1 to × 10.

![Flowchart of Exam Corner: a multiplication table: the path of 7 in orange](../../assets/images/ch10/c10-web-q-ec-table-path.png){ width="480" }

*The orange path is the run with the input 7.*

```text
 1  n = int(input("Table of: "))
 2  for i in range(1, 11):
 3      print(n, "x", i, "=", n * i)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Table of: "))` |
| 3 | i = 1 | 2: `for i in range(1, 11):` |
| 4 | i ≤ 10? | 2: `for i in range(1, 11):` |
| 5 | Print n, "x", i, "=", n × i | 3: `print(n, "x", i, "=", n * i)` |
| 6 | i = i + 1 | 2: `for i in range(1, 11):` |

*The screen for 7:*

```text
Table of: 7
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

**Answer.** Ten iterations, known before the loop starts, so a `for` loop: `i` from 1 while `i ≤ 10`. The output box prints one line of the table per iteration.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Exam Corner: a multiplication table".*

## Exam Corner: rewritten with for (20, 15, 10, 5) {#q-ec-rewrite}

*Exam Corner, rewrite [2].* Rewrite using a `for` loop: `x = 20`, `while x >= 5:`, `print(x)`, `x = x - 5`.

![Flowchart of Exam Corner: rewritten with for (20, 15, 10, 5): its path in orange](../../assets/images/ch10/c10-web-q-ec-rewrite-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for x in range(20, 0, -5):
 2      print(x)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | x = 20 | 1: `for x in range(20, 0, -5):` |
| 3 | x > 0? | 1: `for x in range(20, 0, -5):` |
| 4 | Print x | 2: `print(x)` |
| 5 | x = x − 5 | 1: `for x in range(20, 0, -5):` |

*The screen:*

```text
20
15
10
5
```

**Answer.** `for x in range(20, 0, -5):` with `print(x)` in its block. A negative step, so the test is `x > 0` and the update `x = x − 5`. It prints 20, 15, 10 and 5, exactly as the `while` loop does.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Exam Corner: rewritten with for (20, 15, 10, 5)".*

## Q1: range(20, 30, 4) {#q1}

*Q1 [1].* What is printed by `for i in range(20, 30, 4): print(i)`?

![Flowchart of Q1: range(20, 30, 4): its path in orange](../../assets/images/ch10/c10-web-q1-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for i in range(20, 30, 4):
 2      print(i)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 20 | 1: `for i in range(20, 30, 4):` |
| 3 | i ≤ 29? | 1: `for i in range(20, 30, 4):` |
| 4 | Print i | 2: `print(i)` |
| 5 | i = i + 4 | 1: `for i in range(20, 30, 4):` |

*The screen:*

```text
20
24
28
```

**Answer.** 20, 24 and 28, each on its own line. After 28 the update makes `i` 32, and the test says No: 32 is past the stop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q1: range(20, 30, 4)".*

## Q2: k = k * 3 while k < 50 {#q2}

*Q2 [1].* How many iterations does `k = 1` / `while k < 50:` / `k = k * 3` make?

![Flowchart of Q2: k = k * 3 while k < 50: its path in orange](../../assets/images/ch10/c10-web-q2-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  k = 1
 2  while k < 50:
 3      k = k * 3
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | k = 1 | 1: `k = 1` |
| 3 | k < 50? | 2: `while k < 50:` |
| 4 | k = k × 3 | 3: `k = k * 3` |

*The screen:*

```text
(nothing printed)
```

**Answer.** Four. The trace table shows the test is Yes for `k` = 1, 3, 9 and 27, and No for 81. The program prints nothing: open it in [Watch the loop](see-it-watch-the-loop.md) to see the four iterations.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q2: k = k * 3 while k < 50".*

## Q5: rewritten with while (3, 7, 11, 15) {#q5}

*Q5 [2].* Rewrite using a `while` loop: `for i in range(3, 16, 4): print(i)`.

![Flowchart of Q5: rewritten with while (3, 7, 11, 15): its path in orange](../../assets/images/ch10/c10-web-q5-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  i = 3
 2  while i < 16:
 3      print(i)
 4      i = i + 4
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 3 | 1: `i = 3` |
| 3 | i < 16? | 2: `while i < 16:` |
| 4 | Print i | 3: `print(i)` |
| 5 | i = i + 4 | 4: `i = i + 4` |

*The screen:*

```text
3
7
11
15
```

**Answer.** `i = 3`, then `while i < 16:` with `print(i)` and `i = i + 4` in its block. The start becomes the first assignment, the stop the test (`<`, because the stop is left out), the step the update. Both print 3, 7, 11, 15.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q5: rewritten with while (3, 7, 11, 15)".*

## Q6: predict the output {#q6}

*Q6 [2].* Predict the output: `for i in range(1, 4):` with, in its block, `for j in range(i):` / `print(i, end="")` and then `print()`.

![Flowchart of Q6: predict the output: its path in orange](../../assets/images/ch10/c10-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for i in range(1, 4):
 2      for j in range(i):
 3          print(i, end="")
 4      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 1 | 1: `for i in range(1, 4):` |
| 3 | i ≤ 3? | 1: `for i in range(1, 4):` |
| 4 | j = 0 | 2: `for j in range(i):` |
| 5 | j < i? | 2: `for j in range(i):` |
| 6 | Print i, no new line | 3: `print(i, end="")` |
| 7 | j = j + 1 | 2: `for j in range(i):` |
| 8 | Print: end the line | 4: `print()` |
| 9 | i = i + 1 | 1: `for i in range(1, 4):` |

*The screen:*

```text
1
22
333
```

**Answer.** Three lines: `1`, `22`, `333`. For each `i` the inner loop runs `i` times and prints `i` without a new line; `print()` then ends the row. In the flowchart the inner loop is the small loop inside the big one.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q6: predict the output".*

## Q7: the corrected program {#q7}

*Q7 [2].* Find the errors and correct them: `n = 5`, `While n > 0`, `print(n)` (indented), `n = n - 1` (not indented).

![Flowchart of Q7: the corrected program: its path in orange](../../assets/images/ch10/c10-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  n = 5
 2  while n > 0:
 3      print(n)
 4      n = n - 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 5 | 1: `n = 5` |
| 3 | n > 0? | 2: `while n > 0:` |
| 4 | Print n | 3: `print(n)` |
| 5 | n = n - 1 | 4: `n = n - 1` |

*The screen:*

```text
5
4
3
2
1
```

**Answer.** `while` in lower case, with a colon: `while n > 0:`; and `n = n - 1` indented into the body. The flowchart is of the corrected program: the update is inside the loop, so the arrow back starts after it. It prints 5, 4, 3, 2, 1.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q7: the corrected program".*

## Q8: the pattern 1 / 1 2 / 1 2 3 {#q8}

*Q8 [3].* Write a program to print the pattern 1 / 1 2 / 1 2 3 / 1 2 3 4 (one row per line), for n rows read from the user.

![Flowchart of Q8: the pattern 1 / 1 2 / 1 2 3: the path of 4 in orange](../../assets/images/ch10/c10-web-q8-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("Rows: "))
 2  for r in range(1, n + 1):
 3      for c in range(1, r + 1):
 4          print(c, end=" ")
 5      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Rows: "))` |
| 3 | r = 1 | 2: `for r in range(1, n + 1):` |
| 4 | r ≤ n? | 2: `for r in range(1, n + 1):` |
| 5 | c = 1 | 3: `for c in range(1, r + 1):` |
| 6 | c ≤ r? | 3: `for c in range(1, r + 1):` |
| 7 | Print c, then a space | 4: `print(c, end=" ")` |
| 8 | c = c + 1 | 3: `for c in range(1, r + 1):` |
| 9 | Print: end the line | 5: `print()` |
| 10 | r = r + 1 | 2: `for r in range(1, n + 1):` |

*The screen for 4:*

```text
Rows: 4
1 
1 2 
1 2 3 
1 2 3 4
```

**Answer.** Two loops: the outer one counts the rows (`r` from 1 to n), the inner one prints 1 to `r` in a row with `end=" "`; `print()` ends the row. Each row has one number more than the one before, so the inner stop depends on `r`.

*Other inputs:* 1 → `1 `.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q8: the pattern 1 / 1 2 / 1 2 3".*

## Q10: the factors of a number {#q10}

*Q10 [4].* Write a program to read a number and print all its factors, then say how many there are.

![Flowchart of Q10: the factors of a number: the path of 36 in orange](../../assets/images/ch10/c10-web-q10-path.png){ width="480" }

*The orange path is the run with the input 36.*

```text
 1  n = int(input("Number: "))
 2  count = 0
 3  for d in range(1, n + 1):
 4      if n % d == 0:
 5          print(d, end=" ")
 6          count = count + 1
 7  print()
 8  print("Factors:", count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | count = 0 | 2: `count = 0` |
| 4 | d = 1 | 3: `for d in range(1, n + 1):` |
| 5 | d ≤ n? | 3: `for d in range(1, n + 1):` |
| 6 | n % d == 0? | 4: `if n % d == 0:` |
| 7 | Print d, then a space | 5: `print(d, end=" ")` |
| 8 | count = count + 1 | 6: `count = count + 1` |
| 9 | d = d + 1 | 3: `for d in range(1, n + 1):` |
| 10 | Print: end the line | 7: `print()` |
| 11 | Print "Factors:", count | 8: `print("Factors:", count)` |

*The screen for 36:*

```text
Number: 36
1 2 3 4 6 9 12 18 36 
Factors: 9
```

**Answer.** The loop tries every `d` from 1 to n. The decision inside it keeps those that divide `n` exactly (`n % d == 0`): only on its Yes side is `d` printed and counted. The counter starts at 0 before the loop.

*Other inputs:* 7 → `1 7 ` / `Factors: 2`; 1 → `1 ` / `Factors: 1`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q10: the factors of a number".*

## Q11: even and odd until a negative number {#q11}

*Q11 [4].* Write a program that reads numbers until the user types a negative number, then prints how many were even and how many odd (the negative number is not counted).

![Flowchart of Q11: even and odd until a negative number: the path of 4, 7, 10, 0, -1 in orange](../../assets/images/ch10/c10-web-q11-path.png){ width="480" }

*The orange path is the run with the input 4, 7, 10, 0, -1.*

```text
 1  even = 0
 2  odd = 0
 3  while True:
 4      x = int(input("Number: "))
 5      if x < 0:
 6          break
 7      if x % 2 == 0:
 8          even = even + 1
 9      else:
10          odd = odd + 1
11  print("Even:", even, "Odd:", odd)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | even = 0 odd = 0 | 1: `even = 0`; 2: `odd = 0` |
| 3 | Input x | 4: `x = int(input("Number: "))` |
| 4 | x < 0? | 5: `if x < 0:` |
| 5 | x % 2 == 0? | 7: `if x % 2 == 0:` |
| 6 | even = even + 1 | 8: `even = even + 1` |
| 7 | odd = odd + 1 | 10: `odd = odd + 1` |
| 8 | Print "Even:", even, "Odd:", odd | 11: `print("Even:", even, "Odd:", odd)` |
| – | The arrow back to box 3 (no box: there is no test) | 3: `while True:` |

*The screen for 4, 7, 10, 0, -1:*

```text
Number: 4
Number: 7
Number: 10
Number: 0
Number: -1
Even: 3 Odd: 1
```

**Answer.** The number of inputs is not known, so `while True:` with the test in the middle: there is no decision at the top, and the arrow back goes to the input box. The first decision is the way out (`break` on a negative number); only after it are the numbers counted. 0 is even.

*Other inputs:* -3 → `Even: 0 Odd: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q11: even and odd until a negative number".*

## Q12: 1, 4, 9, 16, … and their sum {#q12}

*Q12 [4].* Write a program to print the first n terms of the series 1, 4, 9, 16, … and their sum.

![Flowchart of Q12: 1, 4, 9, 16, … and their sum: the path of 5 in orange](../../assets/images/ch10/c10-web-q12-path.png){ width="480" }

*The orange path is the run with the input 5.*

```text
 1  n = int(input("Terms: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      print(i * i, end=" ")
 5      total = total + i * i
 6  print()
 7  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Terms: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | Print i × i, then a space | 4: `print(i * i, end=" ")` |
| 7 | total = total + i × i | 5: `total = total + i * i` |
| 8 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 9 | Print: end the line | 6: `print()` |
| 10 | Print "Sum:", total | 7: `print("Sum:", total)` |

*The screen for 5:*

```text
Terms: 5
1 4 9 16 25 
Sum: 55
```

**Answer.** The i-th term is i², for i = 1 to n: each iteration prints the square (with a space, on the same line) and adds it to the sum. After the loop, `print()` ends the line and the sum is printed.

*Other inputs:* 1 → `1 ` / `Sum: 1`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q12: 1, 4, 9, 16, … and their sum".*

## Check yourself 10.2 (1): while x > 10 with x = 3 {#cy-x10}

*Check yourself, section 10.2.* How many times does `while x > 10:` run when `x` starts at 3?

![Flowchart of Check yourself 10.2 (1): while x > 10 with x = 3: its path in orange](../../assets/images/ch10/c10-web-cy-x10-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  x = 3
 2  while x > 10:
 3      x = x - 1
 4  print("x:", x)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | x = 3 | 1: `x = 3` |
| 3 | x > 10? | 2: `while x > 10:` |
| 4 | x = x - 1 | 3: `x = x - 1` |
| 5 | Print "x:", x | 4: `print("x:", x)` |

*The screen:*

```text
x: 3
```

**Answer.** 0 times. The test is asked first and is No at once, so the arrow from the decision goes straight out of the loop: the trace table has a single row.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.2 (1): while x > 10 with x = 3".*

## Check yourself 10.5 (1): range(3, 18, 4) {#cy-range}

*Check yourself, section 10.5.* How many iterations does `for k in range(3, 18, 4):` make?

![Flowchart of Check yourself 10.5 (1): range(3, 18, 4): its path in orange](../../assets/images/ch10/c10-web-cy-range-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for k in range(3, 18, 4):
 2      print(k)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | k = 3 | 1: `for k in range(3, 18, 4):` |
| 3 | k ≤ 17? | 1: `for k in range(3, 18, 4):` |
| 4 | Print k | 2: `print(k)` |
| 5 | k = k + 4 | 1: `for k in range(3, 18, 4):` |

*The screen:*

```text
3
7
11
15
```

**Answer.** Four: 3, 7, 11, 15. After 15 the update makes `k` 19, past the stop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.5 (1): range(3, 18, 4)".*

## Check yourself 10.6 (1): 5 down to 1 with for {#cy-rewrite}

*Check yourself, section 10.6.* Rewrite with `for`: `n = 5`, `while n >= 1:`, `print(n)`, `n = n - 1`.

![Flowchart of Check yourself 10.6 (1): 5 down to 1 with for: its path in orange](../../assets/images/ch10/c10-web-cy-rewrite-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for n in range(5, 0, -1):
 2      print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 5 | 1: `for n in range(5, 0, -1):` |
| 3 | n > 0? | 1: `for n in range(5, 0, -1):` |
| 4 | Print n | 2: `print(n)` |
| 5 | n = n − 1 | 1: `for n in range(5, 0, -1):` |

*The screen:*

```text
5
4
3
2
1
```

**Answer.** `for n in range(5, 0, -1):` with `print(n)` in its block. The flowchart of the `for` is exactly the `while` you started from: start 5, test `n > 0`, update `n = n − 1`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.6 (1): 5 down to 1 with for".*

## Check yourself 10.7 (1): continue at 3 {#cy-continue}

*Check yourself, section 10.7.* What does `for n in range(1, 6):` print if its body is `if n == 3: continue` and then `print(n)`?

![Flowchart of Check yourself 10.7 (1): continue at 3: its path in orange](../../assets/images/ch10/c10-web-cy-continue-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for n in range(1, 6):
 2      if n == 3:
 3          continue
 4      print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 1 | 1: `for n in range(1, 6):` |
| 3 | n ≤ 5? | 1: `for n in range(1, 6):` |
| 4 | n == 3? | 2: `if n == 3:` |
| 5 | Print n | 4: `print(n)` |
| 6 | n = n + 1 | 1: `for n in range(1, 6):` |

*The screen:*

```text
1
2
4
5
```

**Answer.** 1, 2, 4, 5. For 3 the Yes arrow of the decision skips the print and goes straight to the update.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.7 (1): continue at 3".*

## Check yourself 10.8 (1): how many times print() runs {#cy-nested}

*Check yourself, section 10.8.* How many times does `print()` run in `for i in range(4):` / `for j in range(3):` / `print(i * j)`?

![Flowchart of Check yourself 10.8 (1): how many times print() runs: its path in orange](../../assets/images/ch10/c10-web-cy-nested-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for i in range(4):
 2      for j in range(3):
 3          print(i * j)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 0 | 1: `for i in range(4):` |
| 3 | i ≤ 3? | 1: `for i in range(4):` |
| 4 | j = 0 | 2: `for j in range(3):` |
| 5 | j ≤ 2? | 2: `for j in range(3):` |
| 6 | Print i × j | 3: `print(i * j)` |
| 7 | j = j + 1 | 2: `for j in range(3):` |
| 8 | i = i + 1 | 1: `for i in range(4):` |

*The screen:*

```text
0
0
0
0
1
2
0
2
4
0
3
6
```

**Answer.** 12 times: the inner loop makes 3 iterations for each of the 4 iterations of the outer loop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.8 (1): how many times print() runs".*

## Check yourself 10.9 (1): a digit counter given 0 {#cy-count0}

*Check yourself, section 10.9.* A digit counter is built like digits.py: `count = 0`, then `while m > 0:` with `count = count + 1` and `m = m // 10`. What does it give for 0? Is that right?

![Flowchart of Check yourself 10.9 (1): a digit counter given 0: the path of 0 in orange](../../assets/images/ch10/c10-web-cy-count0-path.png){ width="480" }

*The orange path is the run with the input 0.*

```text
 1  m = int(input("m: "))
 2  count = 0
 3  while m > 0:
 4      count = count + 1
 5      m = m // 10
 6  print("Digits:", count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input m | 1: `m = int(input("m: "))` |
| 3 | count = 0 | 2: `count = 0` |
| 4 | m > 0? | 3: `while m > 0:` |
| 5 | count = count + 1 m = m // 10 | 4: `count = count + 1`; 5: `m = m // 10` |
| 6 | Print "Digits:", count | 6: `print("Digits:", count)` |

*The screen for 0:*

```text
m: 0
Digits: 0
```

**Answer.** 0, but 0 has one digit. For 0 the test is No at once and the body never runs. Always test the input for which a loop runs 0 times.

*Other inputs:* 4721 → `Digits: 4`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.9 (1): a digit counter given 0".*


---

*Every output on this page was made by running Python 3.12.7.*
