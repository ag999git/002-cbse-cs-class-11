# Online for 10.2: the while loop

*Chapter 10 · section 10.2. A while loop from daily life, the flowchart of Squares with its trace table, and the flowchart of day.py.*

## Explained: A `while` loop from daily life: a phone charging

*Problem:* a phone's battery is at 70%. While it is below 100%, the charger adds 10% and the phone shows the new level; when it reaches 100%, the phone shows "Full".

```python
battery = 70
while battery < 100:
    battery = battery + 10
    print("Charging:", battery, "%")
print("Full")
```

*Output:*

```text
Charging: 80 %
Charging: 90 %
Charging: 100 %
Full
```

*The four parts of its loop* (section 10.2):

| Part | In the program | What it does |
|---|---|---|
| Initialise | `battery = 70` | gives the test something to look at before the loop |
| Test | `while battery < 100:` | asked before every iteration: True at 70, 80, 90; False at 100 |
| Body | `print("Charging:", battery, "%")` | the work of one iteration |
| Update | `battery = battery + 10` | changes what the test looks at, so the test becomes False |

![A battery at 70, 80, 90 and 100 percent; under each, the test battery < 100 and its answer](../../assets/images/ch10/c10-col-battery.png){ width="720" }

*The test `battery < 100` is asked before every step: True at 70, 80 and 90 (the body runs three times), False at 100, so the loop ends.*

Each flowchart below is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. To watch them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

## Flowchart: Squares, with its trace table {#squares}

*In the book: section 10.2.* Print the squares of 1 to 4, then "done".

![Flowchart of Squares (10.2): a while loop and its trace table: its path in orange](../../assets/images/ch10/c10-web-squares-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  n = 1
 2  while n <= 4:
 3      print(n * n)
 4      n = n + 1
 5  print("done")
 6  # Prints, one per line: 1, 4, 9, 16, done
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | n = 1 | 1: `n = 1` |
| 3 | n ≤ 4? | 2: `while n <= 4:` |
| 4 | Print n × n | 3: `print(n * n)` |
| 5 | n = n + 1 | 4: `n = n + 1` |
| 6 | Print "done" | 5: `print("done")` |

*The screen:*

```text
1
4
9
16
done
```

**Answer.** `n` starts at 1; the test `n <= 4` is asked five times and is true four times; each iteration prints `n * n` and adds 1 to `n`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "Squares (10.2): a while loop and its trace table".*

*The trace table of Squares, one row for each time the test is asked (made by running the loop):*

| Iteration | n | n <= 4? | Printed |
|:-:|:-:|:-:|---|
| 1 | 1 | Yes | 1 |
| 2 | 2 | Yes | 4 |
| 3 | 3 | Yes | 9 |
| 4 | 4 | Yes | 16 |
| – | 5 | No | (the loop ends; "done" is printed) |

## Flowchart: day.py {#day}

*In the book: section 10.2.* At closing time, read the bills one by one until 0 is typed; print the number of bills, the total and the average bill.

![Flowchart of day.py (10.2): the store's day: the path of 450, 1200, 799.5, 0 in orange](../../assets/images/ch10/c10-web-day-path.png){ width="480" }

*The orange path is the run with the input 450, 1200, 799.5, 0.*

```text
 1  total = 0  # box 2
 2  count = 0
 3  bill = float(input("Bill: "))
 4  while bill != 0:  # box 4
 5      total = total + bill  # box 5
 6      count = count + 1  # box 6
 7      bill = float(input("Bill: "))
 8  print("Bills:", count, "Total:", total)
 9  if count > 0:
10      print("Average:", total / count)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 0 count = 0 | 1: `total = 0  # box 2`; 2: `count = 0` |
| 3 | Input bill | 3: `bill = float(input("Bill: "))` |
| 4 | bill ≠ 0? | 4: `while bill != 0:  # box 4` |
| 5 | total = total + bill | 5: `total = total + bill  # box 5` |
| 6 | count = count + 1 | 6: `count = count + 1  # box 6` |
| 7 | Input bill | 7: `bill = float(input("Bill: "))` |
| 8 | Print "Bills:", count, "Total:", total | 8: `print("Bills:", count, "Total:", total)` |
| 9 | count > 0? | 9: `if count > 0:` |
| 10 | Print "Average:", total / count | 10: `print("Average:", total / count)` |

*The screen for 450, 1200, 799.5, 0:*

```text
Bill: 450
Bill: 1200
Bill: 799.5
Bill: 0
Bills: 3 Total: 2449.5
Average: 816.5
```

**Answer.** The first bill is read before the loop, so that the first test has something to look at; the last line of the body reads the next bill. The `if` after the loop stops a division by 0 when the first bill is 0.

*Other inputs:* 0 → `Bills: 0 Total: 0`; 100, 0 → `Bills: 1 Total: 100.0` / `Average: 100.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "day.py (10.2): the store's day".*


---

*Every output on this page was made by running Python 3.12.0.*
