# Online for 10.7: break and continue

*Chapter 10 · section 10.7. Drills with break and continue, dead code after break, where the test stands, the guess-the-number game, and the flowcharts of the section's programs.*

## Practice: Predict, then check

| Program | Output (run) |
|---|---|
| <pre>for i in range(1, 10):<br>    if i % 4 == 0:<br>        break<br>    print(i)</pre> | 1, 2, 3 |
| <pre>for i in range(1, 10):<br>    if i % 4 == 0:<br>        continue<br>    print(i)</pre> | 1, 2, 3, 5, 6, 7, 9 |
| <pre>n = 0<br>while n < 10:<br>    n = n + 1<br>    if n % 3 != 0:<br>        continue<br>    print(n)</pre> | 3, 6, 9 |
| <pre>for ch in "LOOPS":<br>    if ch == "P":<br>        break<br>    print(ch)</pre> | L, O, O |
| <pre>total = 0<br>for x in [5, -2, 8, -1, 4]:<br>    if x < 0:<br>        continue<br>    total = total + x<br>print(total)</pre> | 17 |

## Explained: Dead code after `break`

A line written straight after `break` (in the same block) can never run: `break` has already left the loop. Python does not complain, but the line is useless. Here "found" is never printed:

```python
for n in [3, 8, 12]:
    if n > 5:
        break
        print("found", n)
print("done")
```

```text
done
```

The cure: put the line **before** the `break`.

## Explained: Where the test stands

| Where | How it is written | Runs at least once? | Example |
|---|---|:-:|---|
| At the top (pre-test) | `while test:` | No | day.py |
| In the middle | `while True:` … `if test: break` … | The part before the test, yes | the middle-test program |
| At the end (post-test) | `while True:` … `if test: break` as the last line | Yes | the test-last program |

C, C++, Java and JavaScript have a `do … while` loop for the last kind; Python has none and writes it with `while True:` and `break` (see the [Compare page](compare-loops-in-c-java-javascript.md)).

## Program: Guess the number (it uses `random`, Chapter 16)

The computer picks a whole number from 1 to 50 and the player has five guesses, with a hint after each. It needs the `random` module, which Chapter 16 teaches; here it is run with a fixed **seed** so that the same number is picked every time and the run can be printed.

```python
import random
random.seed(10)
secret = random.randint(1, 50)
tries = 0
while tries < 5:
    guess = int(input("Guess (1-50): "))
    tries = tries + 1
    if guess == secret:
        print("Right, in", tries, "tries")
        break
    if guess < secret:
        print("Too low")
    else:
        print("Too high")
if guess != secret:
    print("The number was", secret)
```

*Output (typed: 25, 40, 37):*

```text
Guess (1-50): 25
Too low
Guess (1-50): 40
Too high
Guess (1-50): 37
Right, in 3 tries
```

## Flowcharts: the five programs of this section

*The book's Figures 10.5 and 10.6, larger:* the `break` and `continue` programs as flowcharts, in the shape of the `for` flowchart.

![break: the Yes arrow of box 5 leaves the loop](../../assets/images/ch10/c10-w1-break-v5-2.png){ width="420" }
![continue: the Yes arrow of box 5 goes back to box 3](../../assets/images/ch10/c10-w1-continue-v5-2.png){ width="400" }

Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section 10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

### break (10.7) {#break}

*In the book: section 10.7.* Print 1, 2, 3, … but leave the loop at once when the number is 4; then print "after".

![Flowchart of break (10.7): its path in orange](../../assets/images/ch10/c10-web-break-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for n in range(1, 11):
 2      if n == 4:
 3          break
 4      print(n)
 5  print("after")
 6  # Prints, one per line: 1, 2, 3, after
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 1 | 1: `for n in range(1, 11):` |
| 3 | n ≤ 10? | 1: `for n in range(1, 11):` |
| 4 | n == 4? | 2: `if n == 4:` |
| 5 | Print n | 4: `print(n)` |
| 6 | n = n + 1 | 1: `for n in range(1, 11):` |
| 7 | Print "after" | 5: `print("after")` |

*The screen:*

```text
1
2
3
after
```

**Answer.** At 4 the loop is left at once.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "break (10.7)".*

### continue (10.7) {#continue}

*In the book: section 10.7.* Print 1 to 5 except 3.

![Flowchart of continue (10.7): its path in orange](../../assets/images/ch10/c10-web-continue-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  for n in range(1, 8):
 2      if n % 3 == 0:
 3          continue
 4      print(n)
 5  # Prints, one per line: 1, 2, 4, 5, 7
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 1 | 1: `for n in range(1, 8):` |
| 3 | n ≤ 7? | 1: `for n in range(1, 8):` |
| 4 | n % 3 == 0? | 2: `if n % 3 == 0:` |
| 5 | Print n | 4: `print(n)` |
| 6 | n = n + 1 | 1: `for n in range(1, 8):` |

*The screen:*

```text
1
2
4
5
7
```

**Answer.** At 3 the rest of the body is skipped; the loop goes on with the next value.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "continue (10.7)".*

### The test in the middle (10.7) {#middle}

*In the book: section 10.7.* Read bills until 0 is typed and print the total, with the test in the middle of the loop.

![Flowchart of The test in the middle (10.7): the path of 450, 1200, 0 in orange](../../assets/images/ch10/c10-web-middle-path.png){ width="480" }

*The orange path is the run with the input 450, 1200, 0.*

```text
 1  total = 0
 2  while True:
 3      bill = float(input("Bill: "))
 4      if bill == 0:
 5          break
 6      total = total + bill
 7  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 0 | 1: `total = 0` |
| 3 | Input bill | 3: `bill = float(input("Bill: "))` |
| 4 | bill == 0? | 4: `if bill == 0:` |
| 5 | total = total + bill | 6: `total = total + bill` |
| 6 | Print "Total:", total | 7: `print("Total:", total)` |
| – | The arrow back to box 3 (no box: there is no test) | 2: `while True:` |

*The screen for 450, 1200, 0:*

```text
Bill: 450
Bill: 1200
Bill: 0
Total: 1650.0
```

**Answer.** `while True:` has no test at the top: the arrow back goes to the input box, and the `break` in the middle is the only way out.

*Other inputs:* 0 → `Total: 0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "The test in the middle (10.7)".*

### The test last (10.7) {#last}

*In the book: section 10.7.* Keep asking for a quantity until it is between 1 and 10, asking at least once (the test at the end).

![Flowchart of The test last (10.7): the path of 0, 14, 3 in orange](../../assets/images/ch10/c10-web-last-path.png){ width="480" }

*The orange path is the run with the input 0, 14, 3.*

```text
 1  while True:
 2      qty = int(input("Qty (1-10): "))
 3      if 1 <= qty <= 10:
 4          break
 5      print("Type 1 to 10")
 6  print("Quantity:", qty)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input qty | 2: `qty = int(input("Qty (1-10): "))` |
| 3 | 1 ≤ qty ≤ 10? | 3: `if 1 <= qty <= 10:` |
| 4 | Print "Type 1 to 10" | 5: `print("Type 1 to 10")` |
| 5 | Print "Quantity:", qty | 6: `print("Quantity:", qty)` |
| – | The arrow back to box 2 (no box: there is no test) | 1: `while True:` |

*The screen for 0, 14, 3:*

```text
Qty (1-10): 0
Type 1 to 10
Qty (1-10): 14
Type 1 to 10
Qty (1-10): 3
Quantity: 3
```

**Answer.** The body runs at least once and the test comes at its end: Python's way of writing a "do … while" loop.

*Other inputs:* 5 → `Quantity: 5`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "The test last (10.7)".*

### calculator.py (10.7): the menu comes back {#calculator}

*In the book: section 10.7.* Show the menu 1 Add 2 Sub 3 Mul 4 Div 5 Exit again and again; for 1 to 4 read two numbers and print the answer (refusing division by 0); for any other number say it is not on the menu; stop at 5.

![Flowchart of calculator.py (10.7): the menu comes back: the path of 1, 12, 5, 7, 5 in orange](../../assets/images/ch10/c10-web-calculator-path.png){ width="480" }

*The orange path is the run with the input 1, 12, 5, 7, 5.*

```text
 1  while True:
 2      print("1 Add 2 Sub 3 Mul 4 Div 5 Exit")
 3      choice = int(input("Choice: "))
 4      if choice == 5:
 5          print("Bye")
 6          break
 7      if choice < 1 or choice > 5:
 8          print("Not on the menu")
 9          continue
10      a = int(input("a: "))
11      b = int(input("b: "))
12      if choice == 1:
13          print("Sum:", a + b)
14      elif choice == 2:
15          print("Difference:", a - b)
16      elif choice == 3:
17          print("Product:", a * b)
18      elif b == 0:
19          print("Cannot divide by 0")
20      else:
21          print("Quotient:", a / b)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print "1 Add 2 Sub 3 Mul 4 Div 5 Exit" | 2: `print("1 Add 2 Sub 3 Mul 4 Div 5 Exit")` |
| 3 | Input choice | 3: `choice = int(input("Choice: "))` |
| 4 | choice == 5? | 4: `if choice == 5:` |
| 5 | Print "Bye" | 5: `print("Bye")` |
| 6 | choice < 1 or choice > 5? | 7: `if choice < 1 or choice > 5:` |
| 7 | Print "Not on the menu" | 8: `print("Not on the menu")` |
| 8 | Input a, b | 10: `a = int(input("a: "))`; 11: `b = int(input("b: "))` |
| 9 | choice == 1? | 12: `if choice == 1:` |
| 10 | Print "Sum:", a + b | 13: `print("Sum:", a + b)` |
| 11 | choice == 2? | 14: `elif choice == 2:` |
| 12 | Print "Difference:", a - b | 15: `print("Difference:", a - b)` |
| 13 | choice == 3? | 16: `elif choice == 3:` |
| 14 | Print "Product:", a × b | 17: `print("Product:", a * b)` |
| 15 | b == 0? | 18: `elif b == 0:` |
| 16 | Print "Cannot divide by 0" | 19: `print("Cannot divide by 0")` |
| 17 | Print "Quotient:", a / b | 21: `print("Quotient:", a / b)` |
| – | The arrow back to box 2 (no box: there is no test) | 1: `while True:` |

*The screen for 1, 12, 5, 7, 5:*

```text
1 Add 2 Sub 3 Mul 4 Div 5 Exit
Choice: 1
a: 12
b: 5
Sum: 17
1 Add 2 Sub 3 Mul 4 Div 5 Exit
Choice: 7
Not on the menu
1 Add 2 Sub 3 Mul 4 Div 5 Exit
Choice: 5
Bye
```

**Answer.** The menu is inside `while True:`, so it comes back after every choice. 5 leaves with `break`; a number not on the menu goes back to the menu with `continue`.

*Other inputs:* 3, 4, 6, 4, 9, 0, 5 → `1 Add 2 Sub 3 Mul 4 Div 5 Exit` / `Product: 24` / `1 Add 2 Sub 3 Mul 4 Div 5 Exit` / `Cannot divide by 0` / `1 Add 2 Sub 3 Mul 4 Div 5 Exit` / `Bye`; 5 → `1 Add 2 Sub 3 Mul 4 Div 5 Exit` / `Bye`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "calculator.py (10.7): the menu comes back".*


---

*Every output on this page was made by running Python 3.12.0.*
