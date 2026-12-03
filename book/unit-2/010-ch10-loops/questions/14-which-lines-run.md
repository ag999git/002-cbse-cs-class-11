# Chapter 10: Loops: Which lines run? (6)

*Chapter 10 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

For each program, list the **line numbers** that run, in order. Line 1 always runs. *Why this helps:* it is exactly what [Watch the loop](../see-it-watch-the-loop.md) shows.

**Q1.** *(M · 10.2–10.7)*

```text
 1  i = 1
 2  while i < 3:
 3      i = i + 1
 4  print(i)
```

**Answer.** Lines 1, 2, 3, 2, 3, 2, 4. *Output:* `3`

**Q2.** *(M · 10.2–10.7)*

```text
 1  for k in range(2):
 2      print(k)
 3  print("end")
```

**Answer.** Lines 1, 2, 1, 2, 1, 3. *Output:* `0` / `1` / `end`

**Q3.** *(M · 10.2–10.7)*

```text
 1  n = 5
 2  while n > 10:
 3      n = n - 1
 4  print(n)
```

**Answer.** Lines 1, 2, 4. *Output:* `5`

**Q4.** *(M · 10.2–10.7)*

```text
 1  for i in range(3):
 2      if i == 1:
 3          continue
 4      print(i)
```

**Answer.** Lines 1, 2, 4, 1, 2, 3, 1, 2, 4, 1. *Output:* `0` / `2`

**Q5.** *(M · 10.2–10.7)*

```text
 1  for i in range(3):
 2      if i == 1:
 3          break
 4      print(i)
 5  print("end")
```

**Answer.** Lines 1, 2, 4, 1, 2, 3, 5. *Output:* `0` / `end`

**Q6.** *(M · 10.2–10.7)*

```text
 1  x = 0
 2  while True:
 3      x = x + 1
 4      if x == 2:
 5          break
 6  print(x)
```

**Answer.** Lines 1, 2, 3, 4, 2, 3, 4, 5, 6. *Output:* `2`

*How the answers were made:* each program was run with Python's line tracer, which reports every line as it runs. A loop's header line is reported each time its test is asked (or its next value is taken), including the last time, when the loop ends.
