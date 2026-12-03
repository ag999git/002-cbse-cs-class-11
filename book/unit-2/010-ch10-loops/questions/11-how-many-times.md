# Chapter 10: Loops: How many times? (26)

*Chapter 10 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

For each loop: **how many times does the marked line run?** The answers were counted by Python's line tracer while the program ran.

**Q1.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(0, 10, 1):
 2 ◀     print(i)
```

**Answer.** 10.

**Q2.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(1, 10, 2):
 2 ◀     print(i)
```

**Answer.** 5.

**Q3.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(5, 50, 5):
 2 ◀     print(i)
```

**Answer.** 9.

**Q4.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(10, 0, -1):
 2 ◀     print(i)
```

**Answer.** 10.

**Q5.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(3, 3, 1):
 2 ◀     print(i)
```

**Answer.** 0.

**Q6.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(2, 30, 7):
 2 ◀     print(i)
```

**Answer.** 4.

**Q7.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(20, 1, -4):
 2 ◀     print(i)
```

**Answer.** 5.

**Q8.** How many times does line 2 run? *(M · 10.2–10.8)*

```text
 1   for i in range(0, 1, 1):
 2 ◀     print(i)
```

**Answer.** 1.

**Q9.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   k = 1
 2   while k < 100:
 3 ◀     k = k * 2
```

**Answer.** 7.

**Q10.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   k = 1
 2   while k < 50:
 3 ◀     k = k * 3
```

**Answer.** 4.

**Q11.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   k = 2
 2   while k < 1000:
 3 ◀     k = k * 10
```

**Answer.** 3.

**Q12.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   k = 64
 2   while k > 1:
 3 ◀     k = k // 2
```

**Answer.** 6.

**Q13.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   n = 9045
 2   while n > 0:
 3 ◀     n = n // 10
```

**Answer.** 4.

**Q14.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   n = 7
 2   while n > 0:
 3 ◀     n = n // 10
```

**Answer.** 1.

**Q15.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   n = 100000
 2   while n > 0:
 3 ◀     n = n // 10
```

**Answer.** 6.

**Q16.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(5):
 2       for j in range(6):
 3 ◀         x = i + j
```

**Answer.** 30.

**Q17.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(5):
 2       for j in range(5):
 3 ◀         x = i + j
```

**Answer.** 25.

**Q18.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(3):
 2       for j in range(3):
 3 ◀         x = i + j
```

**Answer.** 9.

**Q19.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(5):
 2       for j in range(6):
 3 ◀         x = i + j
```

**Answer.** 30.

**Q20.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(3):
 2       for j in range(2):
 3 ◀         x = i + j
```

**Answer.** 6.

**Q21.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(1, 5):
 2       for j in range(i):
 3 ◀         x = i * j
```

**Answer.** 10.

**Q22.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   for i in range(1, 6):
 2       for j in range(i):
 3 ◀         x = i * j
```

**Answer.** 15.

**Q23.** How many times does line 4 run? *(M · 10.2–10.8)*

```text
 1   for i in range(1, 20):
 2       if i % 5 == 0:
 3           break
 4 ◀     x = i
```

**Answer.** 4.

**Q24.** How many times does line 4 run? *(M · 10.2–10.8)*

```text
 1   for i in range(1, 20):
 2       if i % 5 == 0:
 3           continue
 4 ◀     x = i
```

**Answer.** 16.

**Q25.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   n = 10
 2   while n != 0:
 3 ◀     n = n - 2
```

**Answer.** 5.

**Q26.** How many times does line 3 run? *(M · 10.2–10.8)*

```text
 1   x = 3
 2   while x > 10:
 3 ◀     x = x + 1
```

**Answer.** 0.

