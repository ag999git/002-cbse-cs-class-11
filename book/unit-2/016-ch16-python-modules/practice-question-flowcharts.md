# Practice: the flowcharts of the questions

*Chapter 16 · Practice, all sections. Every printed question of Chapter 16 that has a program to draw, with its flowchart, the program matched to the boxes, the answer and other runs.*

**How to read each flowchart.** The boxes are numbered. The path of one run is drawn in thick orange; the pale boxes and arrows are the ones that run did not use. The table under each program says which box is which line. Several lines that run one after another without a decision may share one process box.

**Questions without a flowchart here.** Q1 to Q6 ask for one value or a few lines run straight down; Q8 asks for a range of values, and Q9 for one error (its line is explained in the book). They have no decision or loop to draw.

| Question | Where in the book |
|---|---|
| [Q7: three sizes picked separately](#q7) | Q7 [2] |
| [Q10: the hypotenuse](#q10) | Q10 [3] |
| [Q11: the mean, median and mode of 7 numbers](#q11) | Q11 [3] |
| [Q12: three different winning tokens](#q12) | Q12 [4] |
| [Q13: a random discount](#q13) | Q13 [4] |

## Q7: three sizes picked separately {#q7}

*Q7 [2].* What possible outputs are expected from the program below? Also give the minimum and maximum values of `a`, `b` and `c`. (a) `L#S#XS` (b) `S#XL#M` (c) `M#M#M` (d) `XS#S#M`

![Flowchart of Q7: three sizes picked separately: its path in orange](../../assets/images/ch16/c16-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  sizes = ["XS", "S", "M", "L", "XL", "XXL"]
 3  a = random.randint(2, 4) - 1
 4  b = random.randint(3, 5) - 2
 5  c = random.randint(0, 2)
 6  print(sizes[a], sizes[b], sizes[c], sep="#")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random sizes = ["XS", "S", "M", "L", "XL", "XXL"] a = random.randint(2, 4) - 1 | 1: `import random`; 2: `sizes = ["XS", "S", "M", "L", "XL", "XXL"]`; 3: `a = random.randint(2, 4) - 1` |
| 3 | b = random.randint(3, 5) - 2 c = random.randint(0, 2) | 4: `b = random.randint(3, 5) - 2`; 5: `c = random.randint(0, 2)` |
| 4 | Print sizes[a], sizes[b], sizes[c] | 6: `print(sizes[a], sizes[b], sizes[c], sep="#")` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
M#M#S
```

**Answer.** **(a) and (c).** Boxes 2 to 4 pick each position on its own: `a` and `b` are 1 to 3 (`"S"`, `"M"` or `"L"`), `c` is 0 to 2 (`"XS"`, `"S"` or `"M"`). There is no loop, so the items may go backwards, as in (a). (b) needs `b` = 4; (d) needs `a` = 0. Minimum and maximum: `a` 1 and 3, `b` 1 and 3, `c` 0 and 2. Every one of the 27 outputs is listed on the page [16.6: every shape of the papers](more-16-6-possible-outputs.md).

## Q10: the hypotenuse {#q10}

*Q10 [3].* Write a program that reads the two shorter sides of a right-angled triangle and prints the hypotenuse, using the `math` module.

![Flowchart of Q10: the hypotenuse: the path of "6", "8" in orange](../../assets/images/ch16/c16-web-q10-path.png){ width="480" }

*The orange path is the run with the input "6", "8".*

```text
 1  import math
 2  a = float(input("First side: "))
 3  b = float(input("Second side: "))
 4  h = math.sqrt(a * a + b * b)
 5  print("Hypotenuse:", h)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Input a, b | 2: `a = float(input("First side: "))`; 3: `b = float(input("Second side: "))` |
| 4 | h = math.sqrt(a × a + b × b) | 4: `h = math.sqrt(a * a + b * b)` |
| 5 | Print "Hypotenuse:", h | 5: `print("Hypotenuse:", h)` |

*The screen for "6", "8":*

```text
First side: 6
Second side: 8
Hypotenuse: 10.0
```

**Answer.** By Pythagoras, the hypotenuse is the square root of a² + b². A program without a loop or a decision is one straight column: for 6 and 8, √100 = 10.0.

*Other inputs:* "5", "12" → `Hypotenuse: 13.0`.

## Q11: the mean, median and mode of 7 numbers {#q11}

*Q11 [3].* Write a program that reads 7 numbers from the user into a list and prints their mean, median and mode, using the `statistics` module.

![Flowchart of Q11: the mean, median and mode of 7 numbers: the path of "5", "8", "8", "3", "9", "8", "4" in orange](../../assets/images/ch16/c16-web-q11-path.png){ width="480" }

*The orange path is the run with the input "5", "8", "8", "3", "9", "8", "4".*

```text
 1  import statistics
 2  nums = []
 3  for i in range(7):
 4      nums.append(int(input("Number: ")))
 5  print("Mean:", statistics.mean(nums))
 6  print("Median:", statistics.median(nums))
 7  print("Mode:", statistics.mode(nums))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import statistics nums = [] | 1: `import statistics`; 2: `nums = []` |
| 3 | i = 0 | 3: `for i in range(7):` |
| 4 | i ≤ 6? | 3: `for i in range(7):` |
| 5 | Input number | 4: `nums.append(int(input("Number: ")))` |
| 6 | nums.append(number) | 4: `nums.append(int(input("Number: ")))` |
| 7 | i = i + 1 | 3: `for i in range(7):` |
| 8 | Print "Mean:", statistics.mean(nums) | 5: `print("Mean:", statistics.mean(nums))` |
| 9 | Print "Median:", statistics.median(nums) | 6: `print("Median:", statistics.median(nums))` |
| 10 | Print "Mode:", statistics.mode(nums) | 7: `print("Mode:", statistics.mode(nums))` |

*The screen for "5", "8", "8", "3", "9", "8", "4":*

```text
Number: 5
Number: 8
Number: 8
Number: 3
Number: 9
Number: 8
Number: 4
Mean: 6.428571428571429
Median: 8
Mode: 8
```

**Answer.** The loop of boxes 3 to 6 reads the seven numbers into the list (Chapter 13). Sorted, they are 3, 4, 5, 8, 8, 8, 9: the middle one is 8, and 8 is also the most common.

## Q12: three different winning tokens {#q12}

*Q12 [4].* A school gives its parents tokens numbered 1 to 600 for a lucky draw at its Annual Day. Write a program that draws **three different** winning tokens and prints them.

![Flowchart of Q12: three different winning tokens: its path in orange](../../assets/images/ch16/c16-web-q12-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  winners = []
 3  while len(winners) < 3:
 4      t = random.randint(1, 600)
 5      if t not in winners:
 6          winners.append(t)
 7  print("Winning tokens:", winners)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random winners = [] | 1: `import random`; 2: `winners = []` |
| 3 | len(winners) < 3? | 3: `while len(winners) < 3:` |
| 4 | t = random.randint(1, 600) | 4: `t = random.randint(1, 600)` |
| 5 | t not in winners? | 5: `if t not in winners:` |
| 6 | winners.append(t) | 6: `winners.append(t)` |
| 7 | Print "Winning tokens:", winners | 7: `print("Winning tokens:", winners)` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
Winning tokens: [371, 481, 493]
```

**Answer.** `randint(1, 600)` includes tokens 1 and 600. The decision "not in winners?" adds a token only once, so the loop goes on until there are three **different** winners.

## Q13: a random discount {#q13}

*Q13 [4].* At the store's billing counter, a customer gets a random discount of 5, 10, 15 or 20 per cent. Write a program that reads the bill amount, chooses the discount with `randrange()`, and prints the discount and the amount to pay, rounded **up** to the next whole rupee.

![Flowchart of Q13: a random discount: the path of "1299" in orange](../../assets/images/ch16/c16-web-q13-path.png){ width="480" }

*The orange path is the run with the input "1299".*

```text
 1  import math
 2  import random
 3  bill = float(input("Bill: "))
 4  off = random.randrange(5, 25, 5)
 5  pay = bill * (100 - off) / 100
 6  print("Discount:", off, "%")
 7  print("To pay:", math.ceil(pay))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math import random | 1: `import math`; 2: `import random` |
| 3 | Input bill | 3: `bill = float(input("Bill: "))` |
| 4 | off = random.randrange(5, 25, 5) pay = bill × (100 - off) / 100 | 4: `off = random.randrange(5, 25, 5)`; 5: `pay = bill * (100 - off) / 100` |
| 5 | Print "Discount:", off, "%" | 6: `print("Discount:", off, "%")` |
| 6 | Print "To pay:", math.ceil(pay) | 7: `print("To pay:", math.ceil(pay))` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen for "1299":*

```text
Bill: 1299
Discount: 15 %
To pay: 1105
```

**Answer.** `randrange(5, 25, 5)` gives one of 5, 10, 15, 20 (25 is the stop, not included). In the run shown, 15% off 1299 is 1104.15, and `math.ceil()` rounds it up to 1105.

*Other inputs:* "499" → `Discount: 15 %` / `To pay: 425`.


---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
