# Practice: the flowcharts of the programs

*Chapter 10 · Practice, all sections. Every program of Chapter 10, in the sections and in the questions (the Check yourself answers included), with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a range is drawn in its `while` form (section 10.6): the start, the test, the update; a `for` over a string takes "the next item" while an item is left. To watch any program run box by box with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

**Drawing a loop in the exam.** One diamond for the test, with Yes going into the body and No leaving the loop; after the last box of the body, an arrow goes **back up** to the line just above the diamond. A `break` is an arrow from inside the body to the first box after the loop; a `continue` goes back to the test (in a `for` over a range, to the update first). For `while True:` there is no diamond at the top: the arrow back goes to the first box of the body, and the only way out is the `break`. Number the boxes, and make sure every path can reach Stop.

**The programs of the sections.** Most are drawn on their own section page, beside the rest of that section; the table links to each. The four that have no section page of their own are drawn below.

| Program | Section | Its flowchart |
|---|:-:|---|
| One loop: the same four lines (10.1) | 10.1 | [below](#oneloop) |
| With while (10.2): Hello three times | 10.2 | [below](#withwhile) |
| Squares (10.2): a while loop and its trace table | 10.2 | [on the 10.2 page](more-10-2-while.md#squares) |
| day.py (10.2): the store's day | 10.2 | [on the 10.2 page](more-10-2-while.md#day) |
| factorial.py (10.3): a product | 10.3 | [on the 10.3 page](more-10-3-counting.md#factorial) |
| series.py (10.3): 1 + x + x² + … + xⁿ | 10.3 | [on the 10.3 page](more-10-3-counting.md#series) |
| extremes.py (10.3): the largest so far | 10.3 | [on the 10.3 page](more-10-3-counting.md#extremes) |
| count.py (10.5): a for loop | 10.5 | [on the 10.5 page](more-10-5-for.md#count) |
| receipt.py (10.5): a receipt | 10.5 | [on the 10.5 page](more-10-5-for.md#receipt) |
| while, rewritten with for (10.6): 1, 3, 5, 7, 9 | 10.6 | [below](#rw-while) |
| for, rewritten with while (10.6): 10, 7, 4, 1 | 10.6 | [below](#rw-for) |
| break (10.7) | 10.7 | [on the 10.7 page](more-10-7-break-continue.md#break) |
| continue (10.7) | 10.7 | [on the 10.7 page](more-10-7-break-continue.md#continue) |
| The test in the middle (10.7) | 10.7 | [on the 10.7 page](more-10-7-break-continue.md#middle) |
| The test last (10.7) | 10.7 | [on the 10.7 page](more-10-7-break-continue.md#last) |
| calculator.py (10.7): the menu comes back | 10.7 | [on the 10.7 page](more-10-7-break-continue.md#calculator) |
| Two loops (10.8): a nested loop | 10.8 | [on the 10.8 page](more-10-8-patterns.md#twoloops) |
| Pattern 1 (10.8) | 10.8 | [on the 10.8 page](more-10-8-patterns.md#pattern1) |
| Pattern 2 (10.8) | 10.8 | [on the 10.8 page](more-10-8-patterns.md#pattern2) |
| Pattern 3 (10.8) | 10.8 | [on the 10.8 page](more-10-8-patterns.md#pattern3) |
| pyramid.py (10.8): a pattern with spaces | 10.8 | [on the 10.8 page](more-10-8-patterns.md#pyramid) |
| series2.py (10.9): three more series | 10.9 | [on the 10.9 page](more-10-9-programs.md#series2) |
| fibonacci.py (10.9): Fibonacci terms | 10.9 | [on the 10.9 page](more-10-9-programs.md#fibonacci) |
| prime.py (10.9): prime or composite | 10.9 | [on the 10.9 page](more-10-9-programs.md#prime) |
| digits.py (10.9): the digits of a number | 10.9 | [on the 10.9 page](more-10-9-programs.md#digits) |
| armstrong.py (10.9): an Armstrong number | 10.9 | [on the 10.9 page](more-10-9-programs.md#armstrong) |
| perfect.py (10.9): a perfect number | 10.9 | [on the 10.9 page](more-10-9-programs.md#perfect) |
| gcd.py (10.9): the GCD and the LCM | 10.9 | [on the 10.9 page](more-10-9-programs.md#gcd) |

## The programs of the sections

### One loop: the same four lines (10.1) {#oneloop}

*Section 10.1.* Print Note 1 to Note 4 with one loop instead of four print() lines.

![Flowchart of One loop: the same four lines (10.1): its path in orange](../../assets/images/ch10/c10-web-oneloop-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  note = 1
 2  while note <= 4:
 3      print("Note", note)
 4      note = note + 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | note = 1 | 1: `note = 1` |
| 3 | note ≤ 4? | 2: `while note <= 4:` |
| 4 | Print "Note", note | 3: `print("Note", note)` |
| 5 | note = note + 1 | 4: `note = note + 1` |

*The screen:*

```text
Note 1
Note 2
Note 3
Note 4
```

**Answer.** `note` starts at 1; the test `note <= 4` is Yes four times, and each iteration prints one note and adds 1.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "One loop: the same four lines (10.1)".*

### With while (10.2): Hello three times {#withwhile}

*Section 10.2.* The four lines of the if program with while instead of if: Hello is printed three times.

![Flowchart of With while (10.2): Hello three times: its path in orange](../../assets/images/ch10/c10-web-withwhile-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  spam = 0
 2  while spam < 3:
 3      print("Hello")
 4      spam = spam + 1
 5  # Prints Hello 3 times
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | spam = 0 | 1: `spam = 0` |
| 3 | spam < 3? | 2: `while spam < 3:` |
| 4 | Print "Hello" | 3: `print("Hello")` |
| 5 | spam = spam + 1 | 4: `spam = spam + 1` |

*The screen:*

```text
Hello
Hello
Hello
```

**Answer.** The `if` of the book asks once and goes on; the `while` goes back to the test after the body: three Yes answers (spam = 0, 1, 2), then No at 3.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "With while (10.2): Hello three times".*

### while, rewritten with for (10.6): 1, 3, 5, 7, 9 {#rw-while}

*Section 10.6.* Print 1, 3, 5, 7, 9 with a while loop (the book rewrites it with for: range(1, 10, 2)).

![Flowchart of while, rewritten with for (10.6): 1, 3, 5, 7, 9: its path in orange](../../assets/images/ch10/c10-web-rw-while-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  i = 1
 2  while i <= 9:
 3      print(i)
 4      i = i + 2
 5  # Prints, one per line: 1, 3, 5, 7, 9
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 1 | 1: `i = 1` |
| 3 | i ≤ 9? | 2: `while i <= 9:` |
| 4 | Print i | 3: `print(i)` |
| 5 | i = i + 2 | 4: `i = i + 2` |

*The screen:*

```text
1
3
5
7
9
```

**Answer.** Start 1, test `i <= 9`, update `i = i + 2`: the `for` form has the same boxes (start, stop 10, step 2).

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "while, rewritten with for (10.6): 1, 3, 5, 7, 9".*

### for, rewritten with while (10.6): 10, 7, 4, 1 {#rw-for}

*Section 10.6.* Print 10, 7, 4, 1 with for k in range(10, 0, -3) (the book rewrites it with while: k = 10, while k > 0).

![Flowchart of for, rewritten with while (10.6): 10, 7, 4, 1: its path in orange](../../assets/images/ch10/c10-web-rw-for-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for k in range(10, 0, -3):
 2      print(k)
 3  # Prints, one per line: 10, 7, 4, 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | k = 10 | 1: `for k in range(10, 0, -3):` |
| 3 | k > 0? | 1: `for k in range(10, 0, -3):` |
| 4 | Print k | 2: `print(k)` |
| 5 | k = k − 3 | 1: `for k in range(10, 0, -3):` |

*The screen:*

```text
10
7
4
1
```

**Answer.** A negative step: the test is `k > 0` and the update `k = k − 3`; 1 − 3 = −2 makes the test No.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "for, rewritten with while (10.6): 10, 7, 4, 1".*

## The questions

### Exam Corner: the sum 1 + 1/2 + … + 1/n {#q-ec-sum}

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

### Exam Corner: a multiplication table {#q-ec-table}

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

### Exam Corner: rewritten with for (20, 15, 10, 5) {#q-ec-rewrite}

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

### Q1: range(20, 30, 4) {#q1}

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

### Q2: k = k * 3 while k < 50 {#q2}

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

### Q5: rewritten with while (3, 7, 11, 15) {#q5}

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

### Q6: predict the output {#q6}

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

### Q7: the corrected program {#q7}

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

### Q8: the pattern 1 / 1 2 / 1 2 3 {#q8}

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

### Q10: the factors of a number {#q10}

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

### Q11: even and odd until a negative number {#q11}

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

### Q12: 1, 4, 9, 16, … and their sum {#q12}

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

### Q14: the four elements of a while loop {#q14}

*Q14 [2].* What are the four elements of a `while` loop? Show each in a loop that prints 1 to 5.

![Flowchart of Q14: the four elements of a while loop: its path in orange](../../assets/images/ch10/c10-web-q14-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  i = 1            # initial value
 2  while i <= 5:    # test
 3      print(i)     # body
 4      i = i + 1    # update
 5  # Prints, one per line: 1, 2, 3, 4, 5
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 1 | 1: `i = 1            # initial value` |
| 3 | i ≤ 5? | 2: `while i <= 5:    # test` |
| 4 | Print i | 3: `print(i)     # body` |
| 5 | i = i + 1 | 4: `i = i + 1    # update` |

*The screen:*

```text
1
2
3
4
5
```

**Answer.** The **initial value** gives the loop variable its first value before the loop (line 1); the **test** is asked before every iteration (line 2); the **body** is the work done in each iteration (line 3); the **update** changes the loop variable so that the test becomes false in the end (line 4). Without the update the loop never stops.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q14: the four elements of a while loop".*

### Q15: while x > 10, x = x - 3 {#q15}

*Q15 [2].* Predict the output (the program is under the flowchart, its lines numbered).

![Flowchart of Q15: while x > 10, x = x - 3: its path in orange](../../assets/images/ch10/c10-web-q15-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  x = 20
 2  while x > 10:
 3      print(x)
 4      x = x - 3
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | x = 20 | 1: `x = 20` |
| 3 | x > 10? | 2: `while x > 10:` |
| 4 | Print x | 3: `print(x)` |
| 5 | x = x - 3 | 4: `x = x - 3` |

*The screen:*

```text
20
17
14
11
```

**Answer.** 20, 17, 14 and 11, each on its own line. `x` goes down by 3 each time; at 8 the test `x > 10` is false and the loop ends, so 8 is never printed.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q15: while x > 10, x = x - 3".*

### Q16: a nested loop with break {#q16}

*Q16 [2].* Predict the output (the program is under the flowchart, its lines numbered).

![Flowchart of Q16: a nested loop with break: its path in orange](../../assets/images/ch10/c10-web-q16-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for i in range(1, 4):
 2      for j in range(1, 4):
 3          if j == i:
 4              break
 5          print(i, j)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 1 | 1: `for i in range(1, 4):` |
| 3 | i ≤ 3? | 1: `for i in range(1, 4):` |
| 4 | j = 1 | 2: `for j in range(1, 4):` |
| 5 | j ≤ 3? | 2: `for j in range(1, 4):` |
| 6 | j == i? | 3: `if j == i:` |
| 7 | Print i, j | 5: `print(i, j)` |
| 8 | j = j + 1 | 2: `for j in range(1, 4):` |
| 9 | i = i + 1 | 1: `for i in range(1, 4):` |

*The screen:*

```text
2 1
3 1
3 2
```

**Answer.** Three lines: `2 1`, `3 1`, `3 2`. For each `i` the inner loop prints `i, j` only while `j` is smaller than `i`, and `break` ends the inner loop (only) when `j` reaches `i`. For `i` = 1 it breaks at once and prints nothing.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q16: a nested loop with break".*

### Q17: continue and break in one loop {#q17}

*Q17 [2].* Predict the output (the program is under the flowchart, its lines numbered).

![Flowchart of Q17: continue and break in one loop: its path in orange](../../assets/images/ch10/c10-web-q17-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  n = 0
 2  while n < 8:
 3      n = n + 1
 4      if n % 3 == 0:
 5          continue
 6      if n == 7:
 7          break
 8      print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 0 | 1: `n = 0` |
| 3 | n < 8? | 2: `while n < 8:` |
| 4 | n = n + 1 | 3: `n = n + 1` |
| 5 | n % 3 == 0? | 4: `if n % 3 == 0:` |
| 6 | n == 7? | 6: `if n == 7:` |
| 7 | Print n | 8: `print(n)` |

*The screen:*

```text
1
2
4
5
```

**Answer.** 1, 2, 4 and 5, each on its own line. 3 and 6 are skipped by `continue` (the update comes first, in line 3, so the loop still moves on); at 7 `break` ends the loop before 7 is printed.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q17: continue and break in one loop".*

### Q18: how many digits (1 for 0) {#q18}

*Q18 [2].* Write a program that reads a whole number and prints how many digits it has. It must give 1 for 0.

![Flowchart of Q18: how many digits (1 for 0): the path of 4721 in orange](../../assets/images/ch10/c10-web-q18-path.png){ width="480" }

*The orange path is the run with the input 4721.*

```text
 1  n = int(input("Number: "))
 2  count = 0
 3  m = n
 4  while m > 0:
 5      count = count + 1
 6      m = m // 10
 7  if n == 0:
 8      count = 1
 9  print("Digits:", count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | count = 0 m = n | 2: `count = 0`; 3: `m = n` |
| 4 | m > 0? | 4: `while m > 0:` |
| 5 | count = count + 1 m = m // 10 | 5: `count = count + 1`; 6: `m = m // 10` |
| 6 | n == 0? | 7: `if n == 0:` |
| 7 | count = 1 | 8: `count = 1` |
| 8 | Print "Digits:", count | 9: `print("Digits:", count)` |

*The screen for 4721:*

```text
Number: 4721
Digits: 4
```

**Answer.** Each iteration drops the last digit (`m // 10`) and counts it, until `m` is 0. For 0 the loop runs 0 times, so lines 7 and 8 set the count to 1: 0 has one digit. *For other inputs:* 0 → 1; 7 → 1; 100 → 3.

*Other inputs:* 0 → `Digits: 1`; 7 → `Digits: 1`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q18: how many digits (1 for 0)".*

### Q19: squares until 0 is typed {#q19}

*Q19 [2].* Can the loop under the flowchart be rewritten as a `for` loop over a range? Give the reason.

![Flowchart of Q19: squares until 0 is typed: the path of 3, 5, 0 in orange](../../assets/images/ch10/c10-web-q19-path.png){ width="480" }

*The orange path is the run with the input 3, 5, 0.*

```text
 1  x = int(input("x: "))
 2  while x != 0:
 3      print(x * x)
 4      x = int(input("x: "))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x | 1: `x = int(input("x: "))` |
| 3 | x ≠ 0? | 2: `while x != 0:` |
| 4 | Print x × x | 3: `print(x * x)` |
| 5 | Input x | 4: `x = int(input("x: "))` |

*The screen for 3, 5, 0:*

```text
x: 3
9
x: 5
25
x: 0
```

**Answer.** No. A `for` over a range needs the number of iterations before it starts, but here the loop ends only when the user types 0, which nobody knows in advance: it is indefinite iteration. Only a `while` loop (or `while True:` with a `break`) can do it.

*Other inputs:* 0 → nothing printed.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q19: squares until 0 is typed".*

### Q20 (a): rewritten with while (15, 11, 7, 3) {#q20a}

*Q20 [3].* Rewrite each loop using a `while` loop. (a): `for i in range(15, 0, -4): print(i)`.

![Flowchart of Q20 (a): rewritten with while (15, 11, 7, 3): its path in orange](../../assets/images/ch10/c10-web-q20a-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  i = 15
 2  while i > 0:
 3      print(i)
 4      i = i - 4
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 15 | 1: `i = 15` |
| 3 | i > 0? | 2: `while i > 0:` |
| 4 | Print i | 3: `print(i)` |
| 5 | i = i - 4 | 4: `i = i - 4` |

*The screen:*

```text
15
11
7
3
```

**Answer.** (a) `i = 15`, then `while i > 0:` with `print(i)` and `i = i - 4` in its block. Both print 15, 11, 7, 3: with a negative step the test is `>` the stop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q20 (a): rewritten with while (15, 11, 7, 3)".*

### Q20 (b): rewritten with while, with continue {#q20b}

*Q20 [3].* Rewrite each loop using a `while` loop. (b): `for n in range(1, 8):` with `if n % 2 == 0: continue` and `print(n)`.

![Flowchart of Q20 (b): rewritten with while, with continue: its path in orange](../../assets/images/ch10/c10-web-q20b-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  n = 0
 2  while n < 7:
 3      n = n + 1
 4      if n % 2 == 0:
 5          continue
 6      print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 0 | 1: `n = 0` |
| 3 | n < 7? | 2: `while n < 7:` |
| 4 | n = n + 1 | 3: `n = n + 1` |
| 5 | n % 2 == 0? | 4: `if n % 2 == 0:` |
| 6 | Print n | 6: `print(n)` |

*The screen:*

```text
1
3
5
7
```

**Answer.** `n = 0`, then `while n < 7:` with `n = n + 1` **first**, then `if n % 2 == 0: continue` and `print(n)`. Both print 1, 3, 5, 7. The update must come before the `continue`: after it, the update would be skipped for 2 and the loop would never stop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q20 (b): rewritten with while, with continue".*

### Q21: 1, 4, 7, 10, … and their sum {#q21}

*Q21 [3].* Write a program to print the first n terms of the series 1, 4, 7, 10, … and their sum.

![Flowchart of Q21: 1, 4, 7, 10, … and their sum: the path of 5 in orange](../../assets/images/ch10/c10-web-q21-path.png){ width="480" }

*The orange path is the run with the input 5.*

```text
 1  n = int(input("Terms: "))
 2  term = 1
 3  total = 0
 4  for i in range(n):
 5      print(term, end=" ")
 6      total = total + term
 7      term = term + 3
 8  print()
 9  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Terms: "))` |
| 3 | term = 1 total = 0 | 2: `term = 1`; 3: `total = 0` |
| 4 | i = 0 | 4: `for i in range(n):` |
| 5 | i < n? | 4: `for i in range(n):` |
| 6 | Print term, then a space | 5: `print(term, end=" ")` |
| 7 | total = total + term term = term + 3 | 6: `total = total + term`; 7: `term = term + 3` |
| 8 | i = i + 1 | 4: `for i in range(n):` |
| 9 | Print: end the line | 8: `print()` |
| 10 | Print "Sum:", total | 9: `print("Sum:", total)` |

*The screen for 5:*

```text
Terms: 5
1 4 7 10 13 
Sum: 35
```

**Answer.** Each term is 3 more than the one before, so the loop adds the term to the sum and then makes the next term with `term + 3`. *For other inputs:* 1 → 1 and sum 1; 10 → sum 145.

*Other inputs:* 1 → `1 ` / `Sum: 1`; 0 → `Sum: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q21: 1, 4, 7, 10, … and their sum".*

### Q22: 0, 1, 2, 3, 6, 11, 20, … {#q22}

*Q22 [3].* Write a program to print the first n terms of the series 0, 1, 2, 3, 6, 11, 20, …, in which every term after the third is the sum of the three terms before it.

![Flowchart of Q22: 0, 1, 2, 3, 6, 11, 20, …: the path of 8 in orange](../../assets/images/ch10/c10-web-q22-path.png){ width="480" }

*The orange path is the run with the input 8.*

```text
 1  n = int(input("Terms: "))
 2  a, b, c = 0, 1, 2
 3  for i in range(n):
 4      print(a, end=" ")
 5      a, b, c = b, c, a + b + c
 6  print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Terms: "))` |
| 3 | a, b, c = 0, 1, 2 | 2: `a, b, c = 0, 1, 2` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Print a, then a space | 4: `print(a, end=" ")` |
| 7 | a, b, c = b, c, a + b + c | 5: `a, b, c = b, c, a + b + c` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Print: end the line | 6: `print()` |

*The screen for 8:*

```text
Terms: 8
0 1 2 3 6 11 20 37
```

**Answer.** `a`, `b` and `c` hold three terms in a row. Each iteration prints `a` and moves all three on by one: the new `c` is the sum of the old three. As in Fibonacci, the three are changed on one line, so every new value is made from the old ones.

*Other inputs:* 3 → `0 1 2 `.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q22: 0, 1, 2, 3, 6, 11, 20, …".*

### Q23: −5, 10, −15, 20, … {#q23}

*Q23 [3].* Write a program to print the first n terms of the sequence −5, 10, −15, 20, −25, …

![Flowchart of Q23: −5, 10, −15, 20, …: the path of 6 in orange](../../assets/images/ch10/c10-web-q23-path.png){ width="480" }

*The orange path is the run with the input 6.*

```text
 1  n = int(input("Terms: "))
 2  sign = -1
 3  for i in range(1, n + 1):
 4      print(sign * 5 * i, end=" ")
 5      sign = -sign
 6  print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Terms: "))` |
| 3 | sign = -1 | 2: `sign = -1` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | Print sign × 5 × i, then a space | 4: `print(sign * 5 * i, end=" ")` |
| 7 | sign = -sign | 5: `sign = -sign` |
| 8 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 9 | Print: end the line | 6: `print()` |

*The screen for 6:*

```text
Terms: 6
-5 10 -15 20 -25 30
```

**Answer.** The i-th term is 5 × i with a sign that changes every time: `sign` starts at −1, and `sign = -sign` changes it after each term.

*Other inputs:* 1 → `-5 `.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q23: −5, 10, −15, 20, …".*

### Q24: the sum 1 + 1/8 + 1/27 + … + 1/n³ {#q24}

*Q24 [3].* Write a program to read n and print the sum 1 + 1/8 + 1/27 + … + 1/n³.

![Flowchart of Q24: the sum 1 + 1/8 + 1/27 + … + 1/n³: the path of 3 in orange](../../assets/images/ch10/c10-web-q24-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      total = total + 1 / i ** 3
 5  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | total = total + 1 / i ** 3 | 4: `total = total + 1 / i ** 3` |
| 7 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 8 | Print "Sum:", total | 5: `print("Sum:", total)` |

*The screen for 3:*

```text
n: 3
Sum: 1.162037037037037
```

**Answer.** The i-th term is 1 / i³, for i = 1 to n. `**` comes before `/` (section 8.7), so `1 / i ** 3` is 1 / (i³). *For other inputs:* 1 → 1.0; 2 → 1.125.

*Other inputs:* 1 → `Sum: 1.0`; 2 → `Sum: 1.125`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q24: the sum 1 + 1/8 + 1/27 + … + 1/n³".*

### Q25: the pattern A / BC / CDE / DEFG {#q25}

*Q25 [3].* Write a program to print this pattern for n rows: A / BC / CDE / DEFG (one row per line).

![Flowchart of Q25: the pattern A / BC / CDE / DEFG: the path of 4 in orange](../../assets/images/ch10/c10-web-q25-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("Rows: "))
 2  for r in range(1, n + 1):
 3      i = 0
 4      for ch in "ABCDEFGHIJKL":
 5          i = i + 1
 6          if i < r:
 7              continue
 8          if i >= 2 * r:
 9              break
10          print(ch, end="")
11      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Rows: "))` |
| 3 | r = 1 | 2: `for r in range(1, n + 1):` |
| 4 | r ≤ n? | 2: `for r in range(1, n + 1):` |
| 5 | i = 0 | 3: `i = 0` |
| 6 | Take the items of "ABCDEFGHIJKL" | 4: `for ch in "ABCDEFGHIJKL":` |
| 7 | An item left? | 4: `for ch in "ABCDEFGHIJKL":` |
| 8 | ch = the next item | 4: `for ch in "ABCDEFGHIJKL":` |
| 9 | i = i + 1 | 5: `i = i + 1` |
| 10 | i < r? | 6: `if i < r:` |
| 11 | i ≥ 2 × r? | 8: `if i >= 2 * r:` |
| 12 | Print ch, no new line | 10: `print(ch, end="")` |
| 13 | Print: end the line | 11: `print()` |
| 14 | r = r + 1 | 2: `for r in range(1, n + 1):` |

*The screen for 4:*

```text
Rows: 4
A
BC
CDE
DEFG
```

**Answer.** Row `r` has `r` letters, starting with letter number `r`: row 3 is letters 3, 4 and 5. The inner loop counts the letters with `i`, skips those before `r` (`continue`) and stops at letter 2r (`break`).

*Other inputs:* 1 → `A`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q25: the pattern A / BC / CDE / DEFG".*

### Q26: the pattern 1 / 2 1 2 / 3 2 1 2 3 {#q26}

*Q26 [3].* Write a program to print this pattern for n rows: 1 / 2 1 2 / 3 2 1 2 3 / 4 3 2 1 2 3 4.

![Flowchart of Q26: the pattern 1 / 2 1 2 / 3 2 1 2 3: the path of 4 in orange](../../assets/images/ch10/c10-web-q26-path.png){ width="480" }

*The orange path is the run with the input 4.*

```text
 1  n = int(input("Rows: "))
 2  for r in range(1, n + 1):
 3      for c in range(r, 0, -1):
 4          print(c, end=" ")
 5      for c in range(2, r + 1):
 6          print(c, end=" ")
 7      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Rows: "))` |
| 3 | r = 1 | 2: `for r in range(1, n + 1):` |
| 4 | r ≤ n? | 2: `for r in range(1, n + 1):` |
| 5 | c = r | 3: `for c in range(r, 0, -1):` |
| 6 | c > 0? | 3: `for c in range(r, 0, -1):` |
| 7 | Print c, then a space | 4: `print(c, end=" ")` |
| 8 | c = c − 1 | 3: `for c in range(r, 0, -1):` |
| 9 | c = 2 | 5: `for c in range(2, r + 1):` |
| 10 | c ≤ r? | 5: `for c in range(2, r + 1):` |
| 11 | Print c, then a space | 6: `print(c, end=" ")` |
| 12 | c = c + 1 | 5: `for c in range(2, r + 1):` |
| 13 | Print: end the line | 7: `print()` |
| 14 | r = r + 1 | 2: `for r in range(1, n + 1):` |

*The screen for 4:*

```text
Rows: 4
1 
2 1 2 
3 2 1 2 3 
4 3 2 1 2 3 4
```

**Answer.** Each row has two halves. The first inner loop counts down from `r` to 1; the second counts up from 2 to `r`, so the 1 in the middle is printed only once.

*Other inputs:* 1 → `1 `.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q26: the pattern 1 / 2 1 2 / 3 2 1 2 3".*

### Q27: the primes between two numbers {#q27}

*Q27 [4].* Write a program to print all the prime numbers between two numbers read from the user.

![Flowchart of Q27: the primes between two numbers: the path of 10, 30 in orange](../../assets/images/ch10/c10-web-q27-path.png){ width="480" }

*The orange path is the run with the input 10, 30.*

```text
 1  a = int(input("From: "))
 2  b = int(input("To: "))
 3  for n in range(a, b + 1):
 4      d = 2
 5      while d * d <= n:
 6          if n % d == 0:
 7              break
 8          d = d + 1
 9      if d * d > n and n > 1:
10          print(n, end=" ")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input a, b | 1: `a = int(input("From: "))`; 2: `b = int(input("To: "))` |
| 3 | n = a | 3: `for n in range(a, b + 1):` |
| 4 | n ≤ b? | 3: `for n in range(a, b + 1):` |
| 5 | d = 2 | 4: `d = 2` |
| 6 | d × d ≤ n? | 5: `while d * d <= n:` |
| 7 | n % d == 0? | 6: `if n % d == 0:` |
| 8 | d = d + 1 | 8: `d = d + 1` |
| 9 | d × d > n and n > 1? | 9: `if d * d > n and n > 1:` |
| 10 | Print n, then a space | 10: `print(n, end=" ")` |
| 11 | n = n + 1 | 3: `for n in range(a, b + 1):` |

*The screen for 10, 30:*

```text
From: 10
To: 30
11 13 17 19 23 29
```

**Answer.** A nested loop: the outer `for` takes every number from `a` to `b`; the inner `while` is prime.py (section 10.9) for that number. It ends by `break` (a divisor found) or by its test (`d * d` past `n`); line 8 tells which. `n > 1` leaves out 0 and 1, which are not prime.

*Other inputs:* 1, 10 → `2 3 5 7 `; 24, 28 → nothing printed.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q27: the primes between two numbers".*

### Q28: a diamond of stars {#q28}

*Q28 [4].* Write a program to read n and print a diamond of stars with n rows in its upper half.

![Flowchart of Q28: a diamond of stars: the path of 3 in orange](../../assets/images/ch10/c10-web-q28-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  n = int(input("n: "))
 2  for k in range(1, 2 * n):
 3      if k <= n:
 4          r = k
 5      else:
 6          r = 2 * n - k
 7      print(" " * (n - r) + "*" * (2 * r - 1))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | k = 1 | 2: `for k in range(1, 2 * n):` |
| 4 | k < 2 × n? | 2: `for k in range(1, 2 * n):` |
| 5 | k ≤ n? | 3: `if k <= n:` |
| 6 | r = k | 4: `r = k` |
| 7 | r = 2 × n - k | 6: `r = 2 * n - k` |
| 8 | Print " " × (n - r) + "*" × (2 × r - 1) | 7: `print(" " * (n - r) + "*" * (2 * r - 1))` |
| 9 | k = k + 1 | 2: `for k in range(1, 2 * n):` |

*The screen for 3:*

```text
n: 3
  *
 ***
*****
 ***
  *
```

**Answer.** The row table first: for n = 3 the rows are 1, 2, 3, 2, 1, and row `r` has n − r spaces and 2r − 1 stars. `k` counts from 1 to 2n − 1, and `r` goes up with it to n, then down.

*Other inputs:* 1 → `*`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q28: a diamond of stars".*

### Q29: a hollow diamond {#q29}

*Q29 [4].* Write a program to read n and print a hollow diamond: only the edge of the diamond of Q28, in stars.

![Flowchart of Q29: a hollow diamond: the path of 3 in orange](../../assets/images/ch10/c10-web-q29-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  n = int(input("n: "))
 2  for k in range(1, 2 * n):
 3      if k <= n:
 4          r = k
 5      else:
 6          r = 2 * n - k
 7      left = " " * (n - r) + "*"
 8      if r == 1:
 9          print(left)
10      else:
11          print(left + " " * (2 * r - 3) + "*")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | k = 1 | 2: `for k in range(1, 2 * n):` |
| 4 | k < 2 × n? | 2: `for k in range(1, 2 * n):` |
| 5 | k ≤ n? | 3: `if k <= n:` |
| 6 | r = k | 4: `r = k` |
| 7 | r = 2 × n - k | 6: `r = 2 * n - k` |
| 8 | left = " " × (n - r) + "*" | 7: `left = " " * (n - r) + "*"` |
| 9 | r == 1? | 8: `if r == 1:` |
| 10 | Print left | 9: `print(left)` |
| 11 | Print left + " " × (2 × r - 3) + "*" | 11: `print(left + " " * (2 * r - 3) + "*")` |
| 12 | k = k + 1 | 2: `for k in range(1, 2 * n):` |

*The screen for 3:*

```text
n: 3
  *
 * *
*   *
 * *
  *
```

**Answer.** The rows of Q28, but each prints only its first and last star: row `r` has 2r − 1 places, so 2r − 3 spaces come between the two stars. Row 1 has one place: one star.

*Other inputs:* 2 → ` *` / `* *` / ` *`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q29: a hollow diamond".*

### Q30: the sum of the first n natural numbers {#q30}

*Q30 [4].* Draw the flowchart and write the program to find the sum of the first n natural numbers.

![The book's Figure 10.10: the sum of the first n natural numbers](../../assets/images/ch10/c10-q30-sum-flow-v6.png){ width="420" }

![Flowchart of Q30: the sum of the first n natural numbers: the path of 5 in orange](../../assets/images/ch10/c10-web-q30-path.png){ width="480" }

*The orange path is the run with the input 5.*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  i = 1
 4  while i <= n:
 5      total = total + i
 6      i = i + 1
 7  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | total = 0 i = 1 | 2: `total = 0`; 3: `i = 1` |
| 4 | i ≤ n? | 4: `while i <= n:` |
| 5 | total = total + i i = i + 1 | 5: `total = total + i`; 6: `i = i + 1` |
| 6 | Print "Sum:", total | 7: `print("Sum:", total)` |

*The screen for 5:*

```text
n: 5
Sum: 15
```

**Answer.** The book's Figure 10.10, larger, is first; below it the same program is drawn from its lines, with the path of 5 in orange. Box 3 is lines 2 and 3, box 4 the test of line 4, boxes 5 and 6 the body and the update; the arrow goes back to the test, and its No leads to box 7, the output. For 5: 1 + 2 + 3 + 4 + 5 = 15; for 100, 5050.

*Other inputs:* 1 → `Sum: 1`; 0 → `Sum: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Q30: the sum of the first n natural numbers".*

## Check yourself

### Check yourself 10.2 (1): while x > 10 with x = 3 {#cy-x10}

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

### Check yourself 10.3 (1): the sum 1 to 100 {#cy-sum100}

*Check yourself, section 10.3.* A loop adds 1 to 100 into `total`. Which answer tells you the loop is right?

![Flowchart of Check yourself 10.3 (1): the sum 1 to 100: its path in orange](../../assets/images/ch10/c10-web-cy-sum100-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  total = 0
 2  for i in range(1, 101):
 3      total = total + i
 4  print(total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 0 | 1: `total = 0` |
| 3 | i = 1 | 2: `for i in range(1, 101):` |
| 4 | i ≤ 100? | 2: `for i in range(1, 101):` |
| 5 | total = total + i | 3: `total = total + i` |
| 6 | i = i + 1 | 2: `for i in range(1, 101):` |
| 7 | Print total | 4: `print(total)` |

*The screen:*

```text
5050
```

**Answer.** 5050: the sum 1 + 2 + … + 100 is 100 × 101 ÷ 2. Test a loop with an input whose answer you know.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Check yourself 10.3 (1): the sum 1 to 100".*

### Check yourself 10.5 (1): range(3, 18, 4) {#cy-range}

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

### Check yourself 10.6 (1): 5 down to 1 with for {#cy-rewrite}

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

### Check yourself 10.7 (1): continue at 3 {#cy-continue}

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

### Check yourself 10.8 (1): how many times print() runs {#cy-nested}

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

### Check yourself 10.9 (1): a digit counter given 0 {#cy-count0}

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

*Check yourself 10.3 (3), series.py for x = 1 and n = 5, is one of the other inputs of [its flowchart](more-10-3-counting.md#series).*


---

*Every output on this page was made by running Python 3.12.0.*
