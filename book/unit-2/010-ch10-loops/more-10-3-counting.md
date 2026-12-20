# Online for 10.3: counting and adding up

*Chapter 10 · section 10.3. Infinite loops and how to stop them; the safety limit; asking again until an input is possible; even and odd sums; the largest and the second largest; the flowcharts of factorial.py, series.py and extremes.py.*

## Explained: A loop that never stops, and how to stop it

If the update is missing or wrong, the test never becomes false and the program runs for ever (section 10.3). Python gives no error message: it does not know you meant the loop to stop. An infinite loop is a **logical error** (Chapter 11). To stop it:

| Where the program runs | How to stop it |
|---|---|
| IDLE (the shell window) | Press **Ctrl+C**: Python stops with `KeyboardInterrupt` |
| VS Code (the terminal) | Click in the terminal and press **Ctrl+C**, or click the bin icon to close it |
| Google Colab or Jupyter | Click the **stop** button (■) beside the cell, or Runtime → Interrupt execution |
| A command prompt | **Ctrl+C** |

While you are testing a new loop, a **safety limit** helps: a second counter that ends the loop after, say, 10 iterations, however wrong the update is. Remove it when the loop is right.

## Program: The forgotten update, with a safety limit {#m-safety}

*Online program.* A loop whose update was forgotten, stopped by a safety counter after 10 iterations.

![Flowchart of Program: The forgotten update, with a safety limit: its path in orange](../../assets/images/ch10/c10-web-m-safety-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  i = 1
 2  safety = 0
 3  while i <= 5 and safety < 10:
 4      print(i, end=" ")
 5      safety = safety + 1
 6  print()
 7  print("Stopped by the safety limit:", safety == 10)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | i = 1 safety = 0 | 1: `i = 1`; 2: `safety = 0` |
| 3 | i ≤ 5 and safety < 10? | 3: `while i <= 5 and safety < 10:` |
| 4 | Print i, then a space | 4: `print(i, end=" ")` |
| 5 | safety = safety + 1 | 5: `safety = safety + 1` |
| 6 | Print: end the line | 6: `print()` |
| 7 | Print "Stopped by the safety limit:", safety == 10 | 7: `print("Stopped by the safety limit:", safety == 10)` |

*The screen:*

```text
1 1 1 1 1 1 1 1 1 1 
Stopped by the safety limit: True
```

**Answer.** i never changes, so i <= 5 stays true; only the safety counter ends the loop.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Program: The forgotten update, with a safety limit".*

## Program: Ask again until the input is possible {#m-valid}

*Online program.* Read marks; while they are below 0 or above 100, say so and ask again.

![Flowchart of Program: Ask again until the input is possible: the path of 130, -4, 87 in orange](../../assets/images/ch10/c10-web-m-valid-path.png){ width="480" }

*The orange path is the run with the input 130, -4, 87.*

```text
 1  marks = int(input("Marks (0-100): "))
 2  while marks < 0 or marks > 100:
 3      print("Not possible, type again")
 4      marks = int(input("Marks (0-100): "))
 5  print("Marks accepted:", marks)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input marks | 1: `marks = int(input("Marks (0-100): "))` |
| 3 | marks < 0 or marks > 100? | 2: `while marks < 0 or marks > 100:` |
| 4 | Print "Not possible, type again" | 3: `print("Not possible, type again")` |
| 5 | Input marks | 4: `marks = int(input("Marks (0-100): "))` |
| 6 | Print "Marks accepted:", marks | 5: `print("Marks accepted:", marks)` |

*The screen for 130, -4, 87:*

```text
Marks (0-100): 130
Not possible, type again
Marks (0-100): -4
Not possible, type again
Marks (0-100): 87
Marks accepted: 87
```

**Answer.** A good input at once: the body runs 0 times.

*Other inputs:* 55 → `Marks accepted: 55`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Program: Ask again until the input is possible".*

## Program: The sums of the even and of the odd numbers up to n {#m-evenodd}

*Online program.* Read n and print the sum of the even numbers and the sum of the odd numbers from 1 to n.

![Flowchart of Program: The sums of the even and of the odd numbers up to n: the path of 10 in orange](../../assets/images/ch10/c10-web-m-evenodd-path.png){ width="480" }

*The orange path is the run with the input 10.*

```text
 1  n = int(input("n: "))
 2  even_sum = 0
 3  odd_sum = 0
 4  for i in range(1, n + 1):
 5      if i % 2 == 0:
 6          even_sum = even_sum + i
 7      else:
 8          odd_sum = odd_sum + i
 9  print("Even:", even_sum, "Odd:", odd_sum)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | even_sum = 0 odd_sum = 0 | 2: `even_sum = 0`; 3: `odd_sum = 0` |
| 4 | i = 1 | 4: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 4: `for i in range(1, n + 1):` |
| 6 | i % 2 == 0? | 5: `if i % 2 == 0:` |
| 7 | even_sum = even_sum + i | 6: `even_sum = even_sum + i` |
| 8 | odd_sum = odd_sum + i | 8: `odd_sum = odd_sum + i` |
| 9 | i = i + 1 | 4: `for i in range(1, n + 1):` |
| 10 | Print "Even:", even_sum, "Odd:", odd_sum | 9: `print("Even:", even_sum, "Odd:", odd_sum)` |

*The screen for 10:*

```text
n: 10
Even: 30 Odd: 25
```

**Answer.** Two accumulators; exactly one of them grows at each iteration.

*Other inputs:* 1 → `Even: 0 Odd: 1`; 0 → `Even: 0 Odd: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Program: The sums of the even and of the odd numbers up to n".*

## Program: The largest and the second largest {#m-second}

*Online program.* Read how many numbers (2 or more), then the numbers; print the largest and the second largest.

![Flowchart of Program: The largest and the second largest: the path of 5, 450, 1200, 799.5, 250, 999 in orange](../../assets/images/ch10/c10-web-m-second-path.png){ width="480" }

*The orange path is the run with the input 5, 450, 1200, 799.5, 250, 999.*

```text
 1  n = int(input("How many (2 or more): "))
 2  a = float(input("Number: "))
 3  b = float(input("Number: "))
 4  if a > b:
 5      big, second = a, b
 6  else:
 7      big, second = b, a
 8  i = 2
 9  while i < n:
10      x = float(input("Number: "))
11      if x > big:
12          second = big
13          big = x
14      elif x > second:
15          second = x
16      i = i + 1
17  print("Largest:", big, "Second:", second)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n, a, b | 1: `n = int(input("How many (2 or more): "))`; 2: `a = float(input("Number: "))`; 3: `b = float(input("Number: "))` |
| 3 | a > b? | 4: `if a > b:` |
| 4 | big, second = a, b | 5: `big, second = a, b` |
| 5 | big, second = b, a | 7: `big, second = b, a` |
| 6 | i = 2 | 8: `i = 2` |
| 7 | i < n? | 9: `while i < n:` |
| 8 | Input x | 10: `x = float(input("Number: "))` |
| 9 | x > big? | 11: `if x > big:` |
| 10 | second = big big = x | 12: `second = big`; 13: `big = x` |
| 11 | x > second? | 14: `elif x > second:` |
| 12 | second = x | 15: `second = x` |
| 13 | i = i + 1 | 16: `i = i + 1` |
| 14 | Print "Largest:", big, "Second:", second | 17: `print("Largest:", big, "Second:", second)` |

*The screen for 5, 450, 1200, 799.5, 250, 999:*

```text
How many (2 or more): 5
Number: 450
Number: 1200
Number: 799.5
Number: 250
Number: 999
Largest: 1200.0 Second: 999.0
```

**Answer.** A new largest pushes the old largest down to second place.

*Other inputs:* 2, 7, 7 → `Largest: 7.0 Second: 7.0`; 3, -1, -8, -3 → `Largest: -1.0 Second: -3.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Program: The largest and the second largest".*

## Flowcharts: factorial.py, series.py and extremes.py

Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section 10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

### factorial.py (10.3): a product {#factorial}

*In the book: section 10.3.* Read n and print n!, the product 1 × 2 × 3 × … × n (0! is 1); a negative number has no factorial.

![Flowchart of factorial.py (10.3): a product: the path of 5 in orange](../../assets/images/ch10/c10-web-factorial-path.png){ width="480" }

*The orange path is the run with the input 5.*

```text
 1  n = int(input("n: "))
 2  if n < 0:
 3      print("Negative: no factorial")
 4  else:
 5      fact = 1
 6      i = 1
 7      while i <= n:
 8          fact = fact * i
 9          i = i + 1
10      print("Factorial:", fact)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | n < 0? | 2: `if n < 0:` |
| 4 | Print "Negative: no factorial" | 3: `print("Negative: no factorial")` |
| 5 | fact = 1 i = 1 | 5: `fact = 1`; 6: `i = 1` |
| 6 | i ≤ n? | 7: `while i <= n:` |
| 7 | fact = fact × i i = i + 1 | 8: `fact = fact * i`; 9: `i = i + 1` |
| 8 | Print "Factorial:", fact | 10: `print("Factorial:", fact)` |

*The screen for 5:*

```text
n: 5
Factorial: 120
```

**Answer.** The first decision refuses a negative number: without it, −3 would print 1, because the body would run 0 times. `fact` is the accumulator of a product, so it starts at 1; `i` counts 1, 2, …, n. For 0 the body runs 0 times and `fact` stays 1, which is right: 0! = 1.

*Other inputs:* -3 → `Negative: no factorial`; 0 → `Factorial: 1`; 1 → `Factorial: 1`; 10 → `Factorial: 3628800`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "factorial.py (10.3): a product".*

### series.py (10.3): 1 + x + x² + … + xⁿ {#series}

*In the book: section 10.3.* Read x and n and print the sum of the series 1 + x + x² + … + xⁿ.

![Flowchart of series.py (10.3): 1 + x + x² + … + xⁿ: the path of 2, 4 in orange](../../assets/images/ch10/c10-web-series-path.png){ width="480" }

*The orange path is the run with the input 2, 4.*

```text
 1  x = int(input("x: "))
 2  n = int(input("n: "))
 3  total = 0
 4  term = 1
 5  i = 0
 6  while i <= n:
 7      total = total + term
 8      term = term * x
 9      i = i + 1
10  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input x, n | 1: `x = int(input("x: "))`; 2: `n = int(input("n: "))` |
| 3 | total = 0 term = 1 i = 0 | 3: `total = 0`; 4: `term = 1`; 5: `i = 0` |
| 4 | i ≤ n? | 6: `while i <= n:` |
| 5 | total = total + term term = term × x i = i + 1 | 7: `total = total + term`; 8: `term = term * x`; 9: `i = i + 1` |
| 6 | Print "Sum:", total | 10: `print("Sum:", total)` |

*The screen for 2, 4:*

```text
x: 2
n: 4
Sum: 31
```

**Answer.** Each term is the one before it times x: line 7 adds the current term and line 8 makes the next one.

*Other inputs:* 3, 2 → `Sum: 13`; 5, 0 → `Sum: 1`; 1, 5 → `Sum: 6`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "series.py (10.3): 1 + x + x² + … + xⁿ".*

### extremes.py (10.3): the largest so far {#extremes}

*In the book: section 10.3.* Read the number of bills and then the bills; print the largest and the smallest bill of the day.

![Flowchart of extremes.py (10.3): the largest so far: the path of 4, 450, 1200, 799.5, 250 in orange](../../assets/images/ch10/c10-web-extremes-path.png){ width="480" }

*The orange path is the run with the input 4, 450, 1200, 799.5, 250.*

```text
 1  n = int(input("Bills: "))
 2  bill = float(input("Bill: "))
 3  big = bill
 4  small = bill
 5  i = 1
 6  while i < n:
 7      bill = float(input("Bill: "))
 8      if bill > big:
 9          big = bill
10      if bill < small:
11          small = bill
12      i = i + 1
13  print("Largest:", big, "Smallest:", small)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n, bill | 1: `n = int(input("Bills: "))`; 2: `bill = float(input("Bill: "))` |
| 3 | big = bill small = bill i = 1 | 3: `big = bill`; 4: `small = bill`; 5: `i = 1` |
| 4 | i < n? | 6: `while i < n:` |
| 5 | Input bill | 7: `bill = float(input("Bill: "))` |
| 6 | bill > big? | 8: `if bill > big:` |
| 7 | big = bill | 9: `big = bill` |
| 8 | bill < small? | 10: `if bill < small:` |
| 9 | small = bill | 11: `small = bill` |
| 10 | i = i + 1 | 12: `i = i + 1` |
| 11 | Print "Largest:", big, "Smallest:", small | 13: `print("Largest:", big, "Smallest:", small)` |

*The screen for 4, 450, 1200, 799.5, 250:*

```text
Bills: 4
Bill: 450
Bill: 1200
Bill: 799.5
Bill: 250
Largest: 1200.0 Smallest: 250.0
```

**Answer.** `big` and `small` start at the first bill (not at 0), and each later bill replaces one of them only when it is larger or smaller.

*Other inputs:* 1, 300 → `Largest: 300.0 Smallest: 300.0`; 3, 500, 500, 500 → `Largest: 500.0 Smallest: 500.0`; 3, -5, -2, -9 → `Largest: -2.0 Smallest: -9.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "extremes.py (10.3): the largest so far".*


---

*Every output on this page was made by running Python 3.12.0.*
