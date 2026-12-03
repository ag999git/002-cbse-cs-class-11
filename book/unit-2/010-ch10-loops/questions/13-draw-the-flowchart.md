# Chapter 10: Loops: Draw the flowchart (6)

*Chapter 10 · Questions (online). Two to three marks each. The answers are made from the programs and checked against them. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** Draw a flowchart to print the even numbers from 2 to 10. *(M · 10.2–10.8)*

**Answer.** The program below is drawn box by box (a `for` over a range in its `while` form); the path of one run is in orange.

![Flowchart answer to Q1](../../../assets/images/ch10/c10-web-qdraw-1-path.png){ width="420" }

```python
n = 2
while n <= 10:
    print(n)
    n = n + 2
```

*Output:* `2` / `4` / `6` / `8` / `10`

**Q2.** Draw a flowchart to read n and print the sum of 1 to n. *(M · 10.2–10.8)*

**Answer.** The program below is drawn box by box (a `for` over a range in its `while` form); the path of one run is in orange.

![Flowchart answer to Q2](../../../assets/images/ch10/c10-web-qdraw-2-path.png){ width="420" }

```python
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print(total)
```

*Output (typed: 5):* `15`

**Q3.** Draw a flowchart to read numbers until a negative number is typed, and print how many were read (not counting it). *(M · 10.2–10.8)*

**Answer.** The program below is drawn box by box (a `for` over a range in its `while` form); the path of one run is in orange.

![Flowchart answer to Q3](../../../assets/images/ch10/c10-web-qdraw-3-path.png){ width="420" }

```python
count = 0
x = int(input("Number: "))
while x >= 0:
    count = count + 1
    x = int(input("Number: "))
print(count)
```

*Output (typed: 4, 0, 7, -1):* `3`

**Q4.** Draw a flowchart to read a number and print its factorial. *(M · 10.2–10.8)*

**Answer.** The program below is drawn box by box (a `for` over a range in its `while` form); the path of one run is in orange.

![Flowchart answer to Q4](../../../assets/images/ch10/c10-web-qdraw-4-path.png){ width="420" }

```python
n = int(input("n: "))
f = 1
while n > 1:
    f = f * n
    n = n - 1
print(f)
```

*Output (typed: 5):* `120`

**Q5.** Draw a flowchart to print the numbers 1 to 20 that are multiples of 3 or 5. *(M · 10.2–10.8)*

**Answer.** The program below is drawn box by box (a `for` over a range in its `while` form); the path of one run is in orange.

![Flowchart answer to Q5](../../../assets/images/ch10/c10-web-qdraw-5-path.png){ width="420" }

```python
for i in range(1, 21):
    if i % 3 == 0 or i % 5 == 0:
        print(i)
```

*Output:* `3` / `5` / `6` / `9` / `10` / `12` / `15` / `18` / `20`

**Q6.** Draw a flowchart to read 5 numbers and print how many are positive. *(M · 10.2–10.8)*

**Answer.** The program below is drawn box by box (a `for` over a range in its `while` form); the path of one run is in orange.

![Flowchart answer to Q6](../../../assets/images/ch10/c10-web-qdraw-6-path.png){ width="420" }

```python
pos = 0
for i in range(5):
    x = int(input("Number: "))
    if x > 0:
        pos = pos + 1
print(pos)
```

*Output (typed: 3, -1, 0, 8, 2):* `3`

