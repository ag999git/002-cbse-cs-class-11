# Online for 16.6: "What possible outputs?"

*Chapter 16 · section 16.6. The method again, on `sizes.py` with its flowchart and the position strip in colour; every shape the papers use, each with its flowchart and the output for every value; and what each shape teaches. Every output was made by running the program for every value the random calls can give, and checked against 400 real runs.*

**See it:** the [Possible outputs explorer](see-it-possible-outputs-explorer.md) lets you tick the options you think possible, then shows every output.

## Explained: The method, in four steps

1. Write each random variable's **smallest and largest** value (`randint(a, b)`: a to b; `randrange()`: as `range()`).
2. Work out what the program prints for the smallest values and for the largest, and, if needed, for every combination.
3. For each option, find the values it **needs**, and check that they are within the ranges of step 1 (and that the items printed can come in that order).
4. Answer the maximum and minimum from step 1.

![sizes.py: six sizes with positions 0 to 5; low can be 1, 2 or 3; high can be 2, 3 or 4; XS and XXL can never be printed; one run with low 1 and high 3 prints S#M#L#](../../assets/images/ch16/c16-col-position-strip.png){ width="720" }

*The book's `sizes.py` as a strip. `low` (blue) can start the output only at positions 1 to 3; `high` (green) can end it only at positions 2 to 4; so `"XS"` and `"XXL"` are never printed. Every output is a run of neighbours from `sizes[low]` to `sizes[high]`.*

### The flowchart of `sizes.py` {#sizes}

Step 2 of the method follows the flowchart: boxes 2 and 3 choose `low` and `high` once; the loop then prints the sizes from position `low` to position `high`. The orange path is one real run (seed 16).

![Flowchart of sizes.py, one run in orange](../../assets/images/ch16/c16-web-sizes-path.png){ width="420" }

## How the outputs below were made

A program that uses `random` cannot be run once to find every output. So each program here was run once **for every value** each random call can give (a call to `randint(1, 3)` was made to give 1, then 2, then 3, and so on for every combination), and every output was kept. Then the program was run 400 times with the real `random` module (seeds 0 to 399): every output seen was in the list, and for every program with 30 outputs or fewer, every output in the list was seen.

## Practice: Every shape the papers use

### A range of sizes (the book's `sizes.py`)

*Its flowchart is [above](#sizes), with the method.* *The shape:* as YTF. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `low`, `high`. (a) `S#M#L#` (b) `XS#S#M#` (c) `M#L#XL#` (d) `L#XL#XXL#`

```text
 1  import random
 2  sizes = ["XS", "S", "M", "L", "XL", "XXL"]
 3  low = random.randint(1, 3)
 4  high = random.randint(2, 4)
 5  for i in range(low, high + 1):
 6      print(sizes[i], end="#")
```

| `low` | `high` | Output |
|:-:|:-:|---|
| 1 | 2 | `S#M#` |
| 1 | 3 | `S#M#L#` |
| 1 | 4 | `S#M#L#XL#` |
| 2 | 2 | `M#` |
| 2 | 3 | `M#L#` |
| 2 | 4 | `M#L#XL#` |
| 3 | 2 | (nothing printed) |
| 3 | 3 | `L#` |
| 3 | 4 | `L#XL#` |

**Answer.** (a) and (c) are possible. (b) is impossible: `"XS"` is at position 0, so it needs `low` = 0; but `low` is at least 1. (d) is impossible: `"XXL"` is at position 5, so it needs `high` = 5; but `high` is at most 4. Minimum and maximum: `low`: 1 and 3; `high`: 2 and 4.

### Three sizes picked separately (the book's Q10) {#q10}

*In the book: Q10, with the table of its options, given here before the table of every output.* *The shape:* as SE471. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `a`, `b`, `c`. (a) `L#S#XS` (b) `S#XL#M` (c) `M#M#M` (d) `XS#S#M`

![Flowchart of Three sizes picked separately (the book's Q10)](../../assets/images/ch16/c16-web-q10-path.png){ width="420" }

```text
 1  import random
 2  sizes = ["XS", "S", "M", "L", "XL", "XXL"]
 3  a = random.randint(2, 4) - 1
 4  b = random.randint(3, 5) - 2
 5  c = random.randint(0, 2)
 6  print(sizes[a], sizes[b], sizes[c], sep="#")
```

| `a` | `b` | `c` | Output |
|:-:|:-:|:-:|---|
| 1 | 1 | 0 | `S#S#XS` |
| 1 | 1 | 1 | `S#S#S` |
| 1 | 1 | 2 | `S#S#M` |
| 1 | 2 | 0 | `S#M#XS` |
| 1 | 2 | 1 | `S#M#S` |
| 1 | 2 | 2 | `S#M#M` |
| 1 | 3 | 0 | `S#L#XS` |
| 1 | 3 | 1 | `S#L#S` |
| 1 | 3 | 2 | `S#L#M` |
| 2 | 1 | 0 | `M#S#XS` |
| 2 | 1 | 1 | `M#S#S` |
| 2 | 1 | 2 | `M#S#M` |
| 2 | 2 | 0 | `M#M#XS` |
| 2 | 2 | 1 | `M#M#S` |
| 2 | 2 | 2 | `M#M#M` |
| 2 | 3 | 0 | `M#L#XS` |
| 2 | 3 | 1 | `M#L#S` |
| 2 | 3 | 2 | `M#L#M` |
| 3 | 1 | 0 | `L#S#XS` |
| 3 | 1 | 1 | `L#S#S` |
| 3 | 1 | 2 | `L#S#M` |
| 3 | 2 | 0 | `L#M#XS` |
| 3 | 2 | 1 | `L#M#S` |
| 3 | 2 | 2 | `L#M#M` |
| 3 | 3 | 0 | `L#L#XS` |
| 3 | 3 | 1 | `L#L#S` |
| 3 | 3 | 2 | `L#L#M` |

**The question above, position by position: what each position may print, and each option checked against it.**

| | `sizes[a]`: `"S"`, `"M"`, `"L"` | `sizes[b]`: `"S"`, `"M"`, `"L"` | `sizes[c]`: `"XS"`, `"S"`, `"M"` | The option |
|:-:|:-:|:-:|:-:|---|
| (a) | `"L"` ✓ | `"S"` ✓ | `"XS"` ✓ | **Possible** |
| (b) | `"S"` ✓ | `"XL"` ✗ | `"M"` ✓ | Impossible |
| (c) | `"M"` ✓ | `"M"` ✓ | `"M"` ✓ | **Possible** |
| (d) | `"XS"` ✗ | `"S"` ✓ | `"M"` ✓ | Impossible |

Each column is checked on its own, because each position is picked on its own: one cross makes the option impossible.

**Answer.** (a) and (c) are possible. (b) is impossible: `"XL"` is at position 4, so it needs `b` = 4; but `b` is `randint(3, 5) - 2`, at most 3. (d) is impossible: `"XS"` is at position 0, so it needs `a` = 0; but `a` is `randint(2, 4) - 1`, at least 1. Minimum and maximum: `a`: 1 and 3; `b`: 1 and 3; `c`: 0 and 2.

### A loop over a range of positions {#shape-loop}

*The shape:* as YTF. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `x`, `y`. (a) `Red#Blue#` (b) `Green#Black#` (c) `Blue#Green#Black#White#` (d) `Black#White#`

![Flowchart of A loop over a range of positions](../../assets/images/ch16/c16-web-shape-loop-path.png){ width="420" }

```text
 1  import random
 2  colours = ["Red", "Blue", "Green", "Black", "White"]
 3  x = random.randint(1, 2)
 4  y = random.randint(2, 4)
 5  for i in range(x, y + 1):
 6      print(colours[i], end="#")
 7  print()
```

| `x` | `y` | Output |
|:-:|:-:|---|
| 1 | 2 | `Blue#Green#` |
| 1 | 3 | `Blue#Green#Black#` |
| 1 | 4 | `Blue#Green#Black#White#` |
| 2 | 2 | `Green#` |
| 2 | 3 | `Green#Black#` |
| 2 | 4 | `Green#Black#White#` |

**Answer.** (b) and (c) are possible. (a) is impossible: `"Red"` is at position 0, so it needs `x` = 0; but `x` is at least 1. (d) is impossible: starting at `"Black"`, position 3, needs `x` = 3; but `x` is at most 2. Minimum and maximum: `x`: 1 and 2; `y`: 2 and 4.

### A random count of turns {#shape-count}

*The shape:* as SE381. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `pick`. (a) `Cap / Belt / Socks` (b) `Cap Cap / Belt Belt / Socks Socks` (c) `Cap Cap Cap / Belt Belt Belt / Socks Socks Socks` (d) `Cap / Belt Belt / Socks Socks Socks`

![Flowchart of A random count of turns](../../assets/images/ch16/c16-web-shape-count-path.png){ width="420" }

```text
 1  import random
 2  items = ["Cap", "Belt", "Socks"]
 3  pick = random.randint(0, 3)
 4  for item in items:
 5      for j in range(1, pick):
 6          print(item, end=" ")
 7      print()
```

| `pick` | Output |
|:-:|---|
| 0 | (only empty lines) |
| 1 | (only empty lines) |
| 2 | `Cap / Belt / Socks` |
| 3 | `Cap Cap / Belt Belt / Socks Socks` |

**Answer.** (a) and (b) are possible. (c) is impossible: three of each needs `range(1, pick)` to have 3 numbers, so `pick` = 4; but `pick` is at most 3. (d) is impossible: `pick` is chosen once, before the loops, so every item is printed the same number of times. Minimum and maximum: `pick`: 0 and 3 (0 and 1 print only empty lines).

### A while loop over a string {#shape-while}

*The shape:* as the KV papers. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `k`. (a) `ES#LU#AM#` (b) `EU#LU#AU#` (c) `EM#LE#AR#` (d) `ES#LU#AM#SM#`

![Flowchart of A while loop over a string](../../assets/images/ch16/c16-web-shape-while-path.png){ width="420" }

```text
 1  import random
 2  text = "SUMMERSALE"
 3  k = random.randint(0, 3)
 4  n = 9
 5  while text[n] != "S":
 6      print(text[n] + text[k] + "#", end="")
 7      k = k + 1
 8      n = n - 1
 9  print()
```

| `k` | Output |
|:-:|---|
| 0 | `ES#LU#AM#` |
| 1 | `EU#LM#AM#` |
| 2 | `EM#LM#AE#` |
| 3 | `EM#LE#AR#` |

**Answer.** (a) and (c) are possible. (b) is impossible: `k` goes up by 1 on every pass, so the second letters are neighbours in the text; `U`, `U`, `U` would need `k` to stay the same. (d) is impossible: the loop stops when `text[n]` is `"S"`: `n` goes 9, 8, 7 and stops at 6, so there are always exactly three parts. Minimum and maximum: `k`: 0 and 3.

### Three `print()` lines with `randint()` {#shape-prints}

*The shape:* as the DoE papers. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `first`, `second`, `third`. (a) `203 208 205` (b) `202 204 206` (c) `208 208 208` (d) `204 209 203`

![Flowchart of Three print() lines with randint()](../../assets/images/ch16/c16-web-shape-prints-path.png){ width="420" }

```text
 1  import random
 2  print(200 + random.randint(3, 8), end=" ")
 3  print(200 + random.randint(3, 8), end=" ")
 4  print(200 + random.randint(3, 8))
```

This program has **216 different outputs**, too many for one table. Each number is chosen on its own, so any value of its range can stand in any place: the three numbers may be equal, and may come in any order.

**Answer.** (a) and (c) are possible. (b) is impossible: 202 needs `randint(3, 8)` to give 2; the smallest it gives is 3. (d) is impossible: 209 needs `randint(3, 8)` to give 9; the largest it gives is 8. Minimum and maximum: each number: 203 and 208.

### Three `print()` lines with `randrange()` and a step {#shape-step}

*The shape:* as the KVS papers. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `first`, `second`, `third`. (a) `10 26 42` (b) `18 34 50` (c) `12 20 28` (d) `42 42 10`

![Flowchart of Three print() lines with randrange() and a step](../../assets/images/ch16/c16-web-shape-step-path.png){ width="420" }

```text
 1  import random
 2  print(random.randrange(10, 50, 8), end=" ")
 3  print(random.randrange(10, 50, 8), end=" ")
 4  print(random.randrange(10, 50, 8))
```

This program has **125 different outputs**, too many for one table. Each number is chosen on its own, so any value of its range can stand in any place: the three numbers may be equal, and may come in any order.

**Answer.** (a) and (d) are possible. (b) is impossible: 50 is the stop of `range(10, 50, 8)`, which is never included. (c) is impossible: `range(10, 50, 8)` holds only 10, 18, 26, 34 and 42: 12, 20 and 28 are not among them. Minimum and maximum: each number: 10 and 42.

### Three `print()` lines with `int()` of a scaled `random()` {#shape-scaled}

*The shape:* as the KV papers. *Question:* what possible outputs are expected from the program below? Also give the minimum and maximum values of `first`, `second`, `third`. (a) `20 24 22` (b) `21 25 23` (c) `24 24 24` (d) `19 20 21`

![Flowchart of Three print() lines with int() of a scaled random()](../../assets/images/ch16/c16-web-shape-scaled-path.png){ width="420" }

```text
 1  import random
 2  print(int(20 + random.random() * 5), end=" ")
 3  print(int(20 + random.random() * 5), end=" ")
 4  print(int(20 + random.random() * 5))
```

This program has **125 different outputs**, too many for one table. Each number is chosen on its own, so any value of its range can stand in any place: the three numbers may be equal, and may come in any order.

**Answer.** (a) and (c) are possible. (b) is impossible: `random() * 5` is less than 5, so `20 + random() * 5` is less than 25, and `int()` gives at most 24. (d) is impossible: `random()` is at least 0.0, so `20 + random() * 5` is at least 20: 19 is impossible. Minimum and maximum: each number: 20 and 24.

## Explained: What the shapes teach

| Shape | What to look for |
|---|---|
| A loop over a range of positions | The output is a run of neighbours; its first and last items give the two variables |
| Positions picked separately | Each item may be any of its range: the items may repeat or go backwards |
| A random count of turns | The count is chosen once: every item is printed the same number of times |
| A while loop over a string | Find when the loop stops: that gives the number of parts |
| Several `print()` lines | Each number is chosen on its own: check each against its range |
| `randrange()` with a step | Only the numbers of the `range()`; the stop is never one of them |
| `int()` of a scaled `random()` | From the start up to one less than start + scale |


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
