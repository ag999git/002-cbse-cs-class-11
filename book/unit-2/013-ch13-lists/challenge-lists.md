# Challenge: lists

*Chapter 13 · section 13.10. Two harder programs: the numbers equal to the sum of the cubes of their digits, and the longest rise of sales.*

## The sum of the cubes of the digits

153 = 1³ + 5³ + 3³ = 1 + 125 + 27. Among the numbers of three digits, only four have this property: 153, 370, 371 and 407. The program checks each number of a list with a loop inside the loop over the list.

### Numbers equal to the sum of the cubes of their digits {#cubes}

*Challenge.* Read numbers typed on one line and print those that are equal to the sum of the cubes of their digits.

![Flowchart of Numbers equal to the sum of the cubes of their digits: the path of "67 153 311 96 370 4050 371 955 407" in orange](../../assets/images/ch13/c13-web-cubes-path.png){ width="480" }

*The orange path is the run with the input "67 153 311 96 370 4050 371 955 407".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  found = []
 6  for x in nums:
 7      total = 0
 8      d = x
 9      while d > 0:
10          total = total + (d % 10) ** 3
11          d = d // 10
12      if total == x:
13          found.append(x)
14  print(found)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | found = [] | 5: `found = []` |
| 9 | Take the items of nums | 6: `for x in nums:` |
| 10 | An item left? | 6: `for x in nums:` |
| 11 | x = the next item | 6: `for x in nums:` |
| 12 | total = 0 d = x | 7: `total = 0`; 8: `d = x` |
| 13 | d > 0? | 9: `while d > 0:` |
| 14 | total = total + (d % 10) ** 3 d = d // 10 | 10: `total = total + (d % 10) ** 3`; 11: `d = d // 10` |
| 15 | total == x? | 12: `if total == x:` |
| 16 | found.append(x) | 13: `found.append(x)` |
| 17 | Print found | 14: `print(found)` |

*The screen for "67 153 311 96 370 4050 371 955 407":*

```text
Numbers: 67 153 311 96 370 4050 371 955 407
[153, 370, 371, 407]
```

**Answer.** The inner `while` takes the digits of `x` one by one: `d % 10` is the last digit, `d // 10` removes it (Chapter 10). 153 = 1 + 125 + 27.

*Other inputs:* "10 20" → `[]`.

## The longest rise of sales

### The longest run of rising sales {#rise}

*Challenge.* Read a week's sales typed on one line and print the length of the longest run of days on which the sales went up, day after day.

![Flowchart of The longest run of rising sales: the path of "12 7 9 15 4 11 13 14" in orange](../../assets/images/ch13/c13-web-rise-path.png){ width="480" }

*The orange path is the run with the input "12 7 9 15 4 11 13 14".*

```text
 1  line = input("Numbers: ")
 2  nums = []
 3  for w in line.split():
 4      nums.append(int(w))
 5  best = 1
 6  run = 1
 7  for i in range(1, len(nums)):
 8      if nums[i] > nums[i - 1]:
 9          run = run + 1
10          if run > best:
11              best = run
12      else:
13          run = 1
14  print("Longest rise:", best, "days")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Numbers: ")` |
| 3 | nums = [] | 2: `nums = []` |
| 4 | Take the items of line.split() | 3: `for w in line.split():` |
| 5 | An item left? | 3: `for w in line.split():` |
| 6 | w = the next item | 3: `for w in line.split():` |
| 7 | nums.append(int(w)) | 4: `nums.append(int(w))` |
| 8 | best = 1 run = 1 | 5: `best = 1`; 6: `run = 1` |
| 9 | i = 1 | 7: `for i in range(1, len(nums)):` |
| 10 | i < len(nums)? | 7: `for i in range(1, len(nums)):` |
| 11 | nums[i] > nums[i - 1]? | 8: `if nums[i] > nums[i - 1]:` |
| 12 | run = run + 1 | 9: `run = run + 1` |
| 13 | run > best? | 10: `if run > best:` |
| 14 | best = run | 11: `best = run` |
| 15 | run = 1 | 13: `run = 1` |
| 16 | i = i + 1 | 7: `for i in range(1, len(nums)):` |
| 17 | Print "Longest rise:", best, "days" | 14: `print("Longest rise:", best, "days")` |

*The screen for "12 7 9 15 4 11 13 14":*

```text
Numbers: 12 7 9 15 4 11 13 14
Longest rise: 4 days
```

**Answer.** `run` counts the days of the current rise and goes back to 1 when the sales do not go up; `best` keeps the longest run so far. In 12, 7, 9, 15, 4, 11, 13, 14, the rise 7, 9, 15 lasts 3 days and 4, 11, 13, 14 lasts 4.

*Other inputs:* "9 8 7" → `Longest rise: 1 days`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
