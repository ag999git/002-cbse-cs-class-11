# Chapter 16: Python Modules: Case studies (12)

*Chapter 16 · Questions (online). One mark each part. Read the story, then answer each part. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

## Case 1: The fitness app

A fitness app keeps the steps a user walked on six days. The developer imports two modules.

```python
import math, statistics
steps = [6400, 8200, 7100, 12500, 8200, 5900]
```

**1.1** What is the mean number of steps? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `statistics.mean(steps)` gives `8050`.

**1.2** What is the median? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `statistics.median(steps)` gives `7650.0`. *Why:* An even count: the mean of 7100 and 8200.

**1.3** Which number of steps came most often? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `statistics.mode(steps)` gives `8200`.

**1.4** What was the most steps walked in a day? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `max(steps)` gives `12500`. *Why:* `max()` is built in: no module needed.

**1.5** The app shows the mean in thousands, rounded **up**. Write the expression. Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `math.ceil(statistics.mean(steps) / 1000)` gives `9`.

## Case 2: The phone battery

A phone shows the battery left as a percentage. Each video uses 7.5% of the battery.

```python
import math
battery = 62
```

**2.1** How many whole videos can be watched before the battery runs out? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `math.floor(battery / 7.5)` gives `8`.

**2.2** How many videos does it take to empty the battery completely (a part of a video counts)? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `math.ceil(battery / 7.5)` gives `9`.

**2.3** What percentage is left after the whole videos? Write the expression and its value. *(M · 16.4–16.7)*

**Answer.** `battery - math.floor(battery / 7.5) * 7.5` gives `2.0`.

## Case 3: The class lottery

A teacher picks a student with roll number from 1 to 40 to read aloud each day, using `random`.

```python
import random
rolls = range(1, 41)
```

**3.1** Write the call that picks a roll number, and give its smallest value. *(M · 16.5)*

**Answer.** `1`. `random.randint(1, 40)` or `random.randrange(1, 41)`.

**3.2** Give the largest value it can pick. *(M · 16.5)*

**Answer.** `40`.

**3.3** How many different roll numbers can it pick? *(M · 16.5)*

**Answer.** `40`.

**3.4** The teacher wrongly writes `random.randrange(1, 40)`. Which roll number can never be picked? *(M · 16.5)*

**Answer.** `40`. The stop of `randrange()` is not included.

