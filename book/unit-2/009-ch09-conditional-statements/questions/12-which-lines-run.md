# Chapter 9: Conditional Statements: Which lines run? (20)

*Chapter 9 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

For each program, list the **line numbers** that run, in order. Line 1 always runs. *Why this helps:* it is exactly what [Which branch runs?](../see-it-which-branch-runs.md) shows.

**Q1.** *(M · 9.3–9.6)*

```text
 1  n = 5
 2  if n > 10:
 3      print("big")
 4  elif n > 0:
 5      print("small")
 6  else:
 7      print("not positive")
 8  print("end")
```

**Answer.** Lines 1, 2, 4, 5, 8. *Output:* `small` / `end`.

**Q2.** *(M · 9.3–9.6)*

```text
 1  n = -3
 2  if n > 10:
 3      print("big")
 4  elif n > 0:
 5      print("small")
 6  else:
 7      print("not positive")
 8  print("end")
```

**Answer.** Lines 1, 2, 4, 7, 8. *Output:* `not positive` / `end`.

**Q3.** *(M · 9.3–9.6)*

```text
 1  n = 0
 2  if n > 10:
 3      print("big")
 4  elif n > 0:
 5      print("small")
 6  else:
 7      print("not positive")
 8  print("end")
```

**Answer.** Lines 1, 2, 4, 7, 8. *Output:* `not positive` / `end`.

**Q4.** *(M · 9.3–9.6)*

```text
 1  n = 12
 2  if n > 10:
 3      print("big")
 4  elif n > 0:
 5      print("small")
 6  else:
 7      print("not positive")
 8  print("end")
```

**Answer.** Lines 1, 2, 3, 8. *Output:* `big` / `end`.

**Q5.** *(M · 9.3–9.6)*

```text
 1  n = 30
 2  if n > 10:
 3      print("big")
 4  elif n > 0:
 5      print("small")
 6  else:
 7      print("not positive")
 8  print("end")
```

**Answer.** Lines 1, 2, 3, 8. *Output:* `big` / `end`.

**Q6.** *(M · 9.3–9.6)*

```text
 1  a, b = 2, 3
 2  if a > 0:
 3      if b > 0:
 4          print("both")
 5      else:
 6          print("a only")
 7  else:
 8      print("not a")
 9  print("end")
```

**Answer.** Lines 1, 2, 3, 4, 9. *Output:* `both` / `end`.

**Q7.** *(M · 9.3–9.6)*

```text
 1  a, b = 2, -3
 2  if a > 0:
 3      if b > 0:
 4          print("both")
 5      else:
 6          print("a only")
 7  else:
 8      print("not a")
 9  print("end")
```

**Answer.** Lines 1, 2, 3, 6, 9. *Output:* `a only` / `end`.

**Q8.** *(M · 9.3–9.6)*

```text
 1  a, b = -2, 3
 2  if a > 0:
 3      if b > 0:
 4          print("both")
 5      else:
 6          print("a only")
 7  else:
 8      print("not a")
 9  print("end")
```

**Answer.** Lines 1, 2, 8, 9. *Output:* `not a` / `end`.

**Q9.** *(M · 9.3–9.6)*

```text
 1  a, b = -2, -3
 2  if a > 0:
 3      if b > 0:
 4          print("both")
 5      else:
 6          print("a only")
 7  else:
 8      print("not a")
 9  print("end")
```

**Answer.** Lines 1, 2, 8, 9. *Output:* `not a` / `end`.

**Q10.** *(M · 9.3–9.6)*

```text
 1  x = 4
 2  y = 0
 3  if x % 2 == 0:
 4      y = y + 1
 5  if x > 10:
 6      y = y + 10
 7  print(y)
```

**Answer.** Lines 1, 2, 3, 4, 5, 7. *Output:* `1`.

**Q11.** *(M · 9.3–9.6)*

```text
 1  x = 7
 2  y = 0
 3  if x % 2 == 0:
 4      y = y + 1
 5  if x > 10:
 6      y = y + 10
 7  print(y)
```

**Answer.** Lines 1, 2, 3, 5, 7. *Output:* `0`.

**Q12.** *(M · 9.3–9.6)*

```text
 1  x = 20
 2  y = 0
 3  if x % 2 == 0:
 4      y = y + 1
 5  if x > 10:
 6      y = y + 10
 7  print(y)
```

**Answer.** Lines 1, 2, 3, 4, 5, 6, 7. *Output:* `11`.

**Q13.** *(M · 9.3–9.6)*

```text
 1  x = 15
 2  y = 0
 3  if x % 2 == 0:
 4      y = y + 1
 5  if x > 10:
 6      y = y + 10
 7  print(y)
```

**Answer.** Lines 1, 2, 3, 5, 6, 7. *Output:* `10`.

**Q14.** *(M · 9.3–9.6)*

```text
 1  x = 9
 2  y = 0
 3  if x % 2 == 0:
 4      y = y + 1
 5  if x > 10:
 6      y = y + 10
 7  print(y)
```

**Answer.** Lines 1, 2, 3, 5, 7. *Output:* `0`.

**Q15.** *(M · 9.3–9.6)*

```text
 1  m = 71
 2  if m >= 80:
 3      g = "A"
 4  elif m >= 60:
 5      g = "B"
 6  elif m >= 40:
 7      g = "C"
 8  else:
 9      g = "D"
10  print(g)
```

**Answer.** Lines 1, 2, 4, 5, 10. *Output:* `B`.

**Q16.** *(M · 9.3–9.6)*

```text
 1  m = 68
 2  if m >= 80:
 3      g = "A"
 4  elif m >= 60:
 5      g = "B"
 6  elif m >= 40:
 7      g = "C"
 8  else:
 9      g = "D"
10  print(g)
```

**Answer.** Lines 1, 2, 4, 5, 10. *Output:* `B`.

**Q17.** *(M · 9.3–9.6)*

```text
 1  m = 45
 2  if m >= 80:
 3      g = "A"
 4  elif m >= 60:
 5      g = "B"
 6  elif m >= 40:
 7      g = "C"
 8  else:
 9      g = "D"
10  print(g)
```

**Answer.** Lines 1, 2, 4, 6, 7, 10. *Output:* `C`.

**Q18.** *(M · 9.3–9.6)*

```text
 1  m = 96
 2  if m >= 80:
 3      g = "A"
 4  elif m >= 60:
 5      g = "B"
 6  elif m >= 40:
 7      g = "C"
 8  else:
 9      g = "D"
10  print(g)
```

**Answer.** Lines 1, 2, 3, 10. *Output:* `A`.

**Q19.** *(M · 9.3–9.6)*

```text
 1  m = 42
 2  if m >= 80:
 3      g = "A"
 4  elif m >= 60:
 5      g = "B"
 6  elif m >= 40:
 7      g = "C"
 8  else:
 9      g = "D"
10  print(g)
```

**Answer.** Lines 1, 2, 4, 6, 7, 10. *Output:* `C`.

**Q20.** *(M · 9.3–9.6)*

```text
 1  m = 49
 2  if m >= 80:
 3      g = "A"
 4  elif m >= 60:
 5      g = "B"
 6  elif m >= 40:
 7      g = "C"
 8  else:
 9      g = "D"
10  print(g)
```

**Answer.** Lines 1, 2, 4, 6, 7, 10. *Output:* `C`.

*How the answers were made:* each program was run with Python's line tracer, which reports every line as it runs. A line such as `else:` or `elif …:` whose condition is not reached is never reported, and an `else:` line itself is not a step: Python jumps straight into its block.
