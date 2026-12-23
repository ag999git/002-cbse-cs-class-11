# Practice: the flowcharts of the programs

*Chapter 16 · Practice, all sections. Every program of Chapter 16, in the sections and in the questions, with its flowchart, the program matched to the boxes, the screen and what other inputs give.*

**How to read each flowchart.** The boxes are numbered. The path of one run is drawn in thick orange; the pale boxes and arrows are the ones that run did not use. The table under each program says which box is which line. Several lines that run one after another without a decision may share one process box; an `import` line is a process box of its own. A program that uses `random` is run with the seed 16, as in the book, so the run shown can be checked. When a program stops with an error, the orange path ends at the box whose line Python could not carry out.

## The programs of the sections

**Sections 16.4 to 16.7.** Their programs are drawn on the page of their section; each link opens the flowchart.

| Program | Where in the book |
|---|---|
| [The roots of a quadratic equation (16.4, `roots.py`)](more-16-4-math.md#roots) | Section 16.4 |
| [Bags for 27 items (16.4, `bags.py`)](more-16-4-math.md#bags) | Section 16.4 |
| [The lucky draw and the OTP (16.5, `draw.py`)](more-16-5-random.md#draw) | Section 16.5 |
| [Guess the number (16.5, `guess.py`)](more-16-5-random.md#guess) | Section 16.5 |
| [A range of sizes (16.6, `sizes.py`)](more-16-6-possible-outputs.md#sizes) | Section 16.6 |
| [The mean, median and mode of the week (16.7, `week.py`)](more-16-7-statistics.md#week) | Section 16.7 |
| [The same three without the module (16.7's table)](more-16-7-statistics.md#no-module) | Section 16.7 |

**Section 16.3.** `store_info.py` and `bill.py` are two files that work together, and the file saved as `random.py` imports itself: their runs are shown, by real Python, on the [16.3 page](more-16-3-your-own-module.md); `store_info.py` holds only values, and `bill.py` is one straight column.

**The short programs of 16.2, 16.4 and 16.5.** These programs show one idea each, line after line, without a loop or a decision, so each flowchart is one straight column; one stops with the error the section is about.

| Program | Where in the book |
|---|---|
| [import math (16.2)](#d-import-math) | Section 16.2 |
| [from math import (16.2)](#d-from-math) | Section 16.2 |
| [Not known (16.2)](#d-not-known) | Section 16.2 |
| [A name replaced (16.2)](#d-name-replaced) | Section 16.2 |
| [copy.copy (16.2)](#d-copy) | Section 16.2 |
| [Degrees or radians (16.4)](#d-radians) | Section 16.4 |
| [The same seed (16.5)](#d-same-seed) | Section 16.5 |
| [One run (16.5)](#d-one-run) | Section 16.5 |

### import math (16.2) {#d-import-math}

*Section 16.2.* The program *import math*, as printed in section 16.2.

![Flowchart of import math (16.2): its path in orange](../../assets/images/ch16/c16-web-d-import-math-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import math
 2  print(math.sqrt(16))
 3  print(math.pi)
 4  print(math.pow(2, 3))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Print math.sqrt(16) | 2: `print(math.sqrt(16))` |
| 4 | Print math.pi | 3: `print(math.pi)` |
| 5 | Print math.pow(2, 3) | 4: `print(math.pow(2, 3))` |

*The screen:*

```text
4.0
3.141592653589793
8.0
```

### from math import (16.2) {#d-from-math}

*Section 16.2.* The program *from math import*, as printed in section 16.2.

![Flowchart of from math import (16.2): its path in orange](../../assets/images/ch16/c16-web-d-from-math-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  from math import sqrt, pi
 2  print(sqrt(16))
 3  print(pi)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | from math import sqrt, pi | 1: `from math import sqrt, pi` |
| 3 | Print sqrt(16) | 2: `print(sqrt(16))` |
| 4 | Print pi | 3: `print(pi)` |

*The screen:*

```text
4.0
3.141592653589793
```

### Not known (16.2) {#d-not-known}

*Section 16.2.* The program *Not known*, as printed in section 16.2.

![Flowchart of Not known (16.2): its path in orange](../../assets/images/ch16/c16-web-d-not-known-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'math' is not defined. Did you forget to import 'math'?`.*

```text
 1  from math import sqrt
 2  print(math.sqrt(16))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | from math import sqrt | 1: `from math import sqrt` |
| 3 | Print math.sqrt(16) | 2: `print(math.sqrt(16))` |

*The screen:*

```text
NameError: name 'math' is not defined. Did you forget to import 'math'?
```

### A name replaced (16.2) {#d-name-replaced}

*Section 16.2.* The program *A name replaced*, as printed in section 16.2.

![Flowchart of A name replaced (16.2): its path in orange](../../assets/images/ch16/c16-web-d-name-replaced-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  e = 5
 2  from math import *
 3  print(e)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | e = 5 from math import * | 1: `e = 5`; 2: `from math import *` |
| 3 | Print e | 3: `print(e)` |

*The screen:*

```text
2.718281828459045
```

### copy.copy (16.2) {#d-copy}

*Section 16.2.* The program *copy.copy*, as printed in section 16.2.

![Flowchart of copy.copy (16.2): its path in orange](../../assets/images/ch16/c16-web-d-copy-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import copy
 2  cart = ["T-shirt", "Cap"]
 3  saved = copy.copy(cart)
 4  saved.append("Jeans")
 5  print(cart)
 6  print(saved)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import copy cart = ["T-shirt", "Cap"] saved = copy.copy(cart) | 1: `import copy`; 2: `cart = ["T-shirt", "Cap"]`; 3: `saved = copy.copy(cart)` |
| 3 | saved.append("Jeans") | 4: `saved.append("Jeans")` |
| 4 | Print cart | 5: `print(cart)` |
| 5 | Print saved | 6: `print(saved)` |

*The screen:*

```text
['T-shirt', 'Cap']
['T-shirt', 'Cap', 'Jeans']
```

### Degrees or radians (16.4) {#d-radians}

*Section 16.4.* The program *Degrees or radians*, as printed in section 16.4.

![Flowchart of Degrees or radians (16.4): its path in orange](../../assets/images/ch16/c16-web-d-radians-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import math
 2  print(math.sin(90))
 3  a = math.radians(90)
 4  print(math.sin(a))
 5  c = math.cos(math.radians(60))
 6  print(c)
 7  print(round(c, 2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Print math.sin(90) | 2: `print(math.sin(90))` |
| 4 | a = math.radians(90) | 3: `a = math.radians(90)` |
| 5 | Print math.sin(a) | 4: `print(math.sin(a))` |
| 6 | c = math.cos(math.radians(60)) | 5: `c = math.cos(math.radians(60))` |
| 7 | Print c | 6: `print(c)` |
| 8 | Print round(c, 2) | 7: `print(round(c, 2))` |

*The screen:*

```text
0.8939966636005579
1.0
0.5000000000000001
0.5
```

### The same seed (16.5) {#d-same-seed}

*Section 16.5.* The program *The same seed*, as printed in section 16.5.

![Flowchart of The same seed (16.5): its path in orange](../../assets/images/ch16/c16-web-d-same-seed-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random as r
 2  r.seed(7)
 3  print(r.randint(1, 6), r.randint(1, 6))
 4  r.seed(7)
 5  print(r.randint(1, 6), r.randint(1, 6))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random as r r.seed(7) | 1: `import random as r`; 2: `r.seed(7)` |
| 3 | Print r.randint(1, 6), r.randint(1, 6) | 3: `print(r.randint(1, 6), r.randint(1, 6))` |
| 4 | r.seed(7) | 4: `r.seed(7)` |
| 5 | Print r.randint(1, 6), r.randint(1, 6) | 5: `print(r.randint(1, 6), r.randint(1, 6))` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
3 2
3 2
```

### One run (16.5) {#d-one-run}

*Section 16.5.* The program *One run*, as printed in section 16.5.

![Flowchart of One run (16.5): its path in orange](../../assets/images/ch16/c16-web-d-one-run-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  print(random.random())
 3  print(random.randint(1, 6))
 4  print(random.randrange(10))
 5  print(random.randrange(5, 25, 5))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random | 1: `import random` |
| 3 | Print random.random() | 2: `print(random.random())` |
| 4 | Print random.randint(1, 6) | 3: `print(random.randint(1, 6))` |
| 5 | Print random.randrange(10) | 4: `print(random.randrange(10))` |
| 6 | Print random.randrange(5, 25, 5) | 5: `print(random.randrange(5, 25, 5))` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
0.36152277491407514
4
4
20
```

## The programs of the questions

Every question with a program, under the numbers of the book. In the book their tag line says "flowchart online" where the question asks you to write a program or to find the possible outputs. Q1 to Q6 ask for one value, one line or an explanation; they have no program to draw. **Q13** and **Q14** print a program that stops with an error: each is drawn as printed, to the box that stops.

| Question | Where in the book |
|---|---|
| [Q7: `ceil()`, `sqrt()` and a median](#q7) | Questions with answers |
| [Q8: `ceil()`, `sqrt()` and `pow()`, one call inside another](#q8) | Questions with answers |
| [Q9: the mean, median and mode of a tuple](#q9) | Questions with answers |
| [Q10: three sizes picked separately](#q10) | Questions with answers |
| [Q11: a badge printed a random number of times](#q11) | Questions with answers |
| [Q12: the range of two random values](#q12) | Questions with answers |
| [Q13: a dice throw that stops with an error](#q13) | Questions with answers |
| [Q14: a name that was not imported](#q14) | Questions with answers |
| [Q15: the hypotenuse](#q15) | Questions with answers |
| [Q16: the area and circumference of a circle](#q16) | Questions with answers |
| [Q17: the mean, median and mode of 7 numbers](#q17) | Questions with answers |
| [Q18: three random 3-digit multiples of 5](#q18) | Questions with answers |
| [Q19: three different winning tokens](#q19) | Questions with answers |
| [Q20: a random discount](#q20) | Questions with answers |

### Q7: `ceil()`, `sqrt()` and a median {#q7}

*Q7 [2].* Predict the output.

![Flowchart of Q7: ceil(), sqrt() and a median: its path in orange](../../assets/images/ch16/c16-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import math
 2  import statistics
 3  print(math.ceil(187.56))
 4  print(math.sqrt(169))
 5  m = [1, 2, 3, 7, 8, 9]
 6  print(statistics.median(m))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math import statistics | 1: `import math`; 2: `import statistics` |
| 3 | Print math.ceil(187.56) | 3: `print(math.ceil(187.56))` |
| 4 | Print math.sqrt(169) | 4: `print(math.sqrt(169))` |
| 5 | m = [1, 2, 3, 7, 8, 9] | 5: `m = [1, 2, 3, 7, 8, 9]` |
| 6 | Print statistics.median(m) | 6: `print(statistics.median(m))` |

*The screen:*

```text
188
13.0
5.0
```

**Answer.** `ceil()` goes up to the int 188; `sqrt()` gives the float 13.0; the six values have the middle two 3 and 7, so the median is 5.0.

### Q8: `ceil()`, `sqrt()` and `pow()`, one call inside another {#q8}

*Q8 [2].* Predict the output.

![Flowchart of Q8: ceil(), sqrt() and pow(), one call inside another: its path in orange](../../assets/images/ch16/c16-web-q8-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import math
 2  print(math.ceil(-98.9))
 3  print(math.sqrt(math.ceil(63.01)))
 4  print(math.pow(9, math.sqrt(4)))
 5  print(math.pow(4, -2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Print math.ceil(-98.9) | 2: `print(math.ceil(-98.9))` |
| 4 | Print math.sqrt(math.ceil(63.01)) | 3: `print(math.sqrt(math.ceil(63.01)))` |
| 5 | Print math.pow(9, math.sqrt(4)) | 4: `print(math.pow(9, math.sqrt(4)))` |
| 6 | Print math.pow(4, -2) | 5: `print(math.pow(4, -2))` |

*The screen:*

```text
-98
8.0
81.0
0.0625
```

**Answer.** Up from −98.9 is −98. `ceil(63.01)` is 64, whose square root is 8.0: a call inside another call, which NCERT calls **composition**; the inner call is worked out first. `sqrt(4)` is 2.0, and 9 to the power 2.0 is 81.0. 4 to the power −2 is 1 / 16, 0.0625.

### Q9: the mean, median and mode of a tuple {#q9}

*Q9 [2].* Predict the output.

![Flowchart of Q9: the mean, median and mode of a tuple: its path in orange](../../assets/images/ch16/c16-web-q9-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import statistics as st
 2  t = (7, 8, 8, 11, 7, 7)
 3  print(st.mean(t))
 4  print(st.median(t))
 5  print(st.mode(t))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import statistics as st t = (7, 8, 8, 11, 7, 7) | 1: `import statistics as st`; 2: `t = (7, 8, 8, 11, 7, 7)` |
| 3 | Print st.mean(t) | 3: `print(st.mean(t))` |
| 4 | Print st.median(t) | 4: `print(st.median(t))` |
| 5 | Print st.mode(t) | 5: `print(st.mode(t))` |

*The screen:*

```text
8
7.5
7
```

**Answer.** The six values add up to 48, and 48 / 6 is 8. Sorted they are 7, 7, 7, 8, 8, 11: the middle two are 7 and 8, so the median is 7.5. 7 appears three times: the mode. The functions work on a tuple as on a list.

### Q10: three sizes picked separately {#q10}

*Q10 [2].* What possible outputs are expected? Also give the minimum and maximum values of `a`, `b` and `c`. (a) `L#S#XS` (b) `S#XL#M` (c) `M#M#M` (d) `XS#S#M`

![Flowchart of Q10: three sizes picked separately: its path in orange](../../assets/images/ch16/c16-web-q10-path.png){ width="480" }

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

**The question above, position by position: what each position may print, and each option checked against it.**

| | `sizes[a]`: `"S"`, `"M"`, `"L"` | `sizes[b]`: `"S"`, `"M"`, `"L"` | `sizes[c]`: `"XS"`, `"S"`, `"M"` | The option |
|:-:|:-:|:-:|:-:|---|
| (a) | `"L"` ✓ | `"S"` ✓ | `"XS"` ✓ | **Possible** |
| (b) | `"S"` ✓ | `"XL"` ✗ | `"M"` ✓ | Impossible |
| (c) | `"M"` ✓ | `"M"` ✓ | `"M"` ✓ | **Possible** |
| (d) | `"XS"` ✗ | `"S"` ✓ | `"M"` ✓ | Impossible |



### Q11: a badge printed a random number of times {#q11}

*Q11 [3].* The store's app shows a badge beside each item. What possible outputs are expected from the program below? Also give the minimum and maximum values of `PICK`.

![Flowchart of Q11: a badge printed a random number of times: its path in orange](../../assets/images/ch16/c16-web-q11-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  badges = ["NEW", "SALE", "HOT"]
 3  PICK = random.randint(1, 4)
 4  for b in badges:
 5      for j in range(1, PICK):
 6          print(b, end="*")
 7      print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random badges = ["NEW", "SALE", "HOT"] PICK = random.randint(1, 4) | 1: `import random`; 2: `badges = ["NEW", "SALE", "HOT"]`; 3: `PICK = random.randint(1, 4)` |
| 3 | Take the items of badges | 4: `for b in badges:` |
| 4 | An item left? | 4: `for b in badges:` |
| 5 | b = the next item | 4: `for b in badges:` |
| 6 | j = 1 | 5: `for j in range(1, PICK):` |
| 7 | j < PICK? | 5: `for j in range(1, PICK):` |
| 8 | Print b, then "*" | 6: `print(b, end="*")` |
| 9 | j = j + 1 | 5: `for j in range(1, PICK):` |
| 10 | Print: end the line | 7: `print()` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
NEW*NEW*
SALE*SALE*
HOT*HOT*
```

**Answer.** **(a) and (c).** `PICK` is chosen **once**, in line 3, before both loops, so every badge is printed the same number of times: `PICK` − 1, because `range(1, PICK)` stops before `PICK`. The table gives every case.

**Every value of `PICK`: the inner loop runs `PICK` − 1 times for each badge.**

| `PICK` | `range(1, PICK)` | Each badge printed | The screen, line by line |
|:-:|---|:-:|---|
| 1 | `range(1, 1)`: empty | 0 | three empty lines |
| 2 | `range(1, 2)`: 1 | 1 | `NEW*` / `SALE*` / `HOT*` |
| 3 | `range(1, 3)`: 1, 2 | 2 | `NEW*NEW*` / `SALE*SALE*` / `HOT*HOT*` |
| 4 | `range(1, 4)`: 1, 2, 3 | 3 | `NEW*NEW*NEW*` / `SALE*SALE*SALE*` / `HOT*HOT*HOT*` |



### Q12: the range of two random values {#q12}

*Q12 [2].* What is the possible range of the values of `a` and `b`?

![Flowchart of Q12: the range of two random values: its path in orange](../../assets/images/ch16/c16-web-q12-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  import math
 3  a = random.random() * 6
 4  b = math.ceil(random.random() * 6 + 20)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random import math a = random.random() × 6 | 1: `import random`; 2: `import math`; 3: `a = random.random() * 6` |
| 3 | b = math.ceil(random.random() × 6 + 20) | 4: `b = math.ceil(random.random() * 6 + 20)` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
(nothing printed)
```

**Answer.** `a`: a float from 0.0 up to, not including, 6.0. `random() * 6 + 20` is a float from 20.0 up to, not including, 26.0, and its ceiling is a whole number from 21 to 26; 20 only in the rare case that `random()` gives exactly 0.0.

### Q13: a dice throw that stops with an error {#q13}

*Q13 [2].* The program below should print a dice throw, but stops with an error. Find it and correct it.

![Flowchart of Q13: a dice throw that stops with an error: its path in orange](../../assets/images/ch16/c16-web-q13-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 2: Python cannot carry out that line and stops with `NameError: name 'random' is not defined. Did you forget to import 'random'?`.*

```text
 1  from random import randint
 2  n = random.randint(1, 6)
 3  print(n)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | from random import randint n = random.randint(1, 6) | 1: `from random import randint`; 2: `n = random.randint(1, 6)` |
| 3 | Print n | 3: `print(n)` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
NameError: name 'random' is not defined. Did you forget to import 'random'?
```

**Answer.** `from random import randint` adds only the name `randint`, not `random`. Write `n = randint(1, 6)`, or change line 1 to `import random`.

### Q14: a name that was not imported {#q14}

*Q14 [2].* The program below stops with an error. Find it and correct it in two ways.

![Flowchart of Q14: a name that was not imported: its path in orange](../../assets/images/ch16/c16-web-q14-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'cos' is not defined`.*

```text
 1  from math import sqrt, ceil
 2  print(sqrt(16), cos(0))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | from math import sqrt, ceil | 1: `from math import sqrt, ceil` |
| 3 | Print sqrt(16), cos(0) | 2: `print(sqrt(16), cos(0))` |

*The screen:*

```text
NameError: name 'cos' is not defined
```

**Answer.** Line 1 adds only the names `sqrt` and `ceil`; `cos` is not one of them. Either add it, `from math import sqrt, ceil, cos`, or write `import math` and `math.sqrt(16), math.cos(0)`. Corrected, it prints `4.0 1.0`.

### Q15: the hypotenuse {#q15}

*Q15 [3].* Write a program that reads the two shorter sides of a right-angled triangle and prints the hypotenuse, using the `math` module.

![Flowchart of Q15: the hypotenuse: the path of "6", "8" in orange](../../assets/images/ch16/c16-web-q15-path.png){ width="480" }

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

### Q16: the area and circumference of a circle {#q16}

*Q16 [3].* Write a program that reads the radius of a circle and prints its area and circumference, rounded to 2 places, using the `math` module.

![Flowchart of Q16: the area and circumference of a circle: the path of "7" in orange](../../assets/images/ch16/c16-web-q16-path.png){ width="480" }

*The orange path is the run with the input "7".*

```text
 1  import math
 2  r = float(input("Radius: "))
 3  area = math.pi * r ** 2
 4  c = 2 * math.pi * r
 5  print("Area:", round(area, 2))
 6  print("Circumference:", round(c, 2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Input r | 2: `r = float(input("Radius: "))` |
| 4 | area = math.pi × r ** 2 c = 2 × math.pi × r | 3: `area = math.pi * r ** 2`; 4: `c = 2 * math.pi * r` |
| 5 | Print "Area:", round(area, 2) | 5: `print("Area:", round(area, 2))` |
| 6 | Print "Circumference:", round(c, 2) | 6: `print("Circumference:", round(c, 2))` |

*The screen for "7":*

```text
Radius: 7
Area: 153.94
Circumference: 43.98
```

**Answer.** The area is πr² and the circumference 2πr, with `math.pi` for π (a value: no brackets). For a radius of 7, πr² is 153.93804002589985, rounded 153.94.

*Other inputs:* "10.5" → `Area: 346.36` / `Circumference: 65.97`.

### Q17: the mean, median and mode of 7 numbers {#q17}

*Q17 [3].* Write a program that reads 7 numbers from the user into a list and prints their mean, median and mode, using the `statistics` module.

![Flowchart of Q17: the mean, median and mode of 7 numbers: the path of "5", "8", "8", "3", "9", "8", "4" in orange](../../assets/images/ch16/c16-web-q17-path.png){ width="480" }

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

*Other inputs:* "4", "4", "6", "6", "6", "1", "9" → `Mean: 5.142857142857143` / `Median: 6` / `Mode: 6`.

### Q18: three random 3-digit multiples of 5 {#q18}

*Q18 [2].* Write a program that prints three random 3-digit numbers that are multiples of 5.

![Flowchart of Q18: three random 3-digit multiples of 5: its path in orange](../../assets/images/ch16/c16-web-q18-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import random
 2  for i in range(3):
 3      print(random.randrange(100, 1000, 5))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import random | 1: `import random` |
| 3 | i = 0 | 2: `for i in range(3):` |
| 4 | i ≤ 2? | 2: `for i in range(3):` |
| 5 | Print random.randrange(100, 1000, 5) | 3: `print(random.randrange(100, 1000, 5))` |
| 6 | i = i + 1 | 2: `for i in range(3):` |

*The run shown:* this program uses `random`, so every run can differ. The orange path and the screen are one real run, made with a fixed seed (`random.seed(16)`, as the printed runs of the book) so that it can be checked; your own runs will give other numbers.

*The screen:*

```text
560
700
715
```

**Answer.** `randrange(100, 1000, 5)` gives one of 100, 105, …, 995: 180 numbers, every one a 3-digit multiple of 5 (1000 is the stop, not included). One run is shown; yours will differ.

### Q19: three different winning tokens {#q19}

*Q19 [4].* A school gives its parents tokens numbered 1 to 600 for a lucky draw at its Annual Day. Write a program that draws **three different** winning tokens and prints them.

![Flowchart of Q19: three different winning tokens: its path in orange](../../assets/images/ch16/c16-web-q19-path.png){ width="480" }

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

### Q20: a random discount {#q20}

*Q20 [4].* At the store's billing counter, a customer gets a random discount of 5, 10, 15 or 20 per cent. Write a program that reads the bill amount, chooses the discount with `randrange()`, and prints the discount and the amount to pay, rounded **up** to the next whole rupee.

![Flowchart of Q20: a random discount: the path of "1299" in orange](../../assets/images/ch16/c16-web-q20-path.png){ width="480" }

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

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
