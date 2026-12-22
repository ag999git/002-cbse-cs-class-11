# Revise: Chapter 16 cheat sheet

*Chapter 16 · Revise. The whole chapter on one A4 page, to print and keep. Every value on it was made by running Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch16-cheat-sheet.pdf){ .md-button .md-button--primary }

## Modules (16.1) and importing (16.2)

A **module** = a file of Python code (functions, values) that a program **imports**. The syllabus: `math`, `random`, `statistics`.

| | |
|---|---|
| `import math` | adds `math`; call `math.sqrt(x)` |
| `import math as m` | adds the alias `m`; call `m.sqrt(x)` |
| `from math import sqrt` | adds `sqrt`; call `sqrt(x)` |
| `from math import *` | adds every public name (not a good habit) |

A name not imported: `NameError: name 'math' is not defined. Did you forget to import 'math'?`

## Your own module (16.3)

A file `store_info.py` beside the program: `import store_info`, then `store_info.name`. Python searches the program's **own folder first**: never name a file `random.py` or `math.py`.

## math (16.4)

| | |
|---|---|
| `math.sqrt(49)` | `7.0` |
| `math.pow(2, 5)` | `32.0` |
| `math.ceil(3.2)` | `4` |
| `math.floor(3.8)` | `3` |
| `math.ceil(-3.2)` | `-3` |
| `math.floor(-3.8)` | `-4` |
| `math.fabs(-4)` | `4.0` |
| `round(math.pi, 4)` | `3.1416` |
| `round(math.e, 4)` | `2.7183` |
| `round(math.sin(math.pi / 2), 1)` | `1.0` |

`sqrt()`, `pow()`, `fabs()` give a **float**; `ceil()`, `floor()` an **int**. Angles in **radians**. `math.sqrt(-1)`: `ValueError: math domain error`

*In NCERT:* `math.factorial(5)` 120, `math.gcd(10, 2)` 2, `math.fmod(4, 4.9)` 4.0, `math.trunc(625.7)` 625; a call inside another is **composition**.

## random (16.5)

| | |
|---|---|
| `random.random()` | a float, 0.0 up to (not incl.) 1.0 |
| `random.randint(1, 6)` | 1, 2, 3, 4, 5, 6 (both ends) |
| `random.randrange(1, 6)` | 1, 2, 3, 4, 5 (stop not incl.) |
| `random.randrange(0, 20, 5)` | 0, 5, 10, 15 |
| `random.seed(16)` | the same numbers in every run |

## What possible outputs? (16.6)

1. Find each random call's **smallest** and **largest** value. 2. Put them into the program (positions, loop limits). 3. An option is **possible** only if every part fits; one part out of range makes it **impossible**. Check loops and `end=`.

## statistics (16.7)

With `L = [7, 3, 9, 3, 8]`:

| | |
|---|---|
| `statistics.mean(L)` | `6` |
| `statistics.median(L)` | `7` |
| `statistics.mode(L)` | `3` |
| `statistics.median([4, 1, 6, 3])` | `3.5` |

**Mean** = total ÷ count; **median** = middle of the sorted list (even count: mean of the two middle values); **mode** = most frequent (a tie: the first met). Empty list: `statistics.StatisticsError: mean requires at least one data point`

## Common mistakes: Python's own messages

`import Math` → `ModuleNotFoundError: No module named 'Math'`<br>`math.pi()` → `TypeError: 'float' object is not callable`<br>`math.sqrt("16")` → `TypeError: must be real number, not str`<br>`random.randint(9, 1)` → `ValueError: empty range in randrange(9, 2)`<br>`import random as r; random.random()` → `NameError: name 'random' is not defined`

Convert typed numbers first: `math.sqrt(float(input()))`.

