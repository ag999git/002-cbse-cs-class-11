# Chapter 14: Tuples: Write the program (12)

*Chapter 14 · Questions (online). Three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Each answer is one possible program; each was run, and the run is shown.

**Q1.** Read numbers typed on one line into a tuple and print their total and average. [3] *(E · 14.9)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
print("Total:", sum(T), "Average:", sum(T) / len(T))
```

*A run:*

```text
Numbers: 10 20 30 45
Total: 105 Average: 26.25
```

**Q2.** Read words typed on one line into a tuple and print them sorted, as a tuple. [3] *(E · 14.5)*

**Answer.**

```python
words = tuple(input("Words: ").split())
print(tuple(sorted(words)))
```

*A run:*

```text
Words: pear apple mango
('apple', 'mango', 'pear')
```

**Q3.** Read numbers typed on one line into a tuple and print the items at even positions and at odd positions. [3] *(E · 14.3)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
print(T[::2], T[1::2])
```

*A run:*

```text
Numbers: 5 6 7 8 9
(5, 7, 9) (6, 8)
```

**Q4.** Read numbers typed on one line into a tuple and print a new tuple without the repeated items (the first copy kept). [3] *(M · 14.9)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
new = ()
for x in T:
    if x not in new:
        new = new + (x,)
print(new)
```

*A run:*

```text
Numbers: 4 7 4 1 7 9
(4, 7, 1, 9)
```

**Q5.** Read numbers typed on one line into a tuple, then a number; print every position where it appears. [3] *(M · 14.9)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
x = int(input("Find: "))
for i in range(len(T)):
    if T[i] == x:
        print(i)
```

*A run:*

```text
Numbers: 3 8 3 5 3
Find: 3
0
2
4
```

**Q6.** Read a date as day-month-year (for example 4-12-2026) and unpack it into three numbers. [3] *(M · 14.6)*

**Answer.**

```python
d, m, y = input("Date: ").split("-")
d, m, y = int(d), int(m), int(y)
print("Day", d, "Month", m, "Year", y)
```

*A run:*

```text
Date: 4-12-2026
Day 4 Month 12 Year 2026
```

**Q7.** A nested tuple holds (item, price) records. Print the total price and the dearest item. [3] *(M · 14.7)*

**Answer.**

```python
items = (("Cap", 299), ("Belt", 499), ("Socks", 149))
total = 0
best, top = items[0]
for name, p in items:
    total = total + p
    if p > top:
        best, top = name, p
print("Total:", total, "Dearest:", best)
```

*A run:*

```text
Total: 947 Dearest: Belt
```

**Q8.** Read a tuple of numbers typed on one line and rotate it one place to the right: the last item comes first. [3] *(M · 14.3)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
print(T[-1:] + T[:-1])
```

*A run:*

```text
Numbers: 1 2 3 4
(4, 1, 2, 3)
```

**Q9.** Read a sentence and print a tuple of the lengths of its words. [3] *(E · 14.9)*

**Answer.**

```python
lens = ()
for w in input("Sentence: ").split():
    lens = lens + (len(w),)
print(lens)
```

*A run:*

```text
Sentence: new stock every week
(3, 5, 5, 4)
```

**Q10.** Read two tuples of numbers (each typed on one line) and print a tuple of the sums of the items at the same positions (the shorter length decides). [3] *(H · 14.9)*

**Answer.**

```python
a = ()
for w in input("First: ").split():
    a = a + (int(w),)
b = ()
for w in input("Second: ").split():
    b = b + (int(w),)
s = ()
for i in range(min(len(a), len(b))):
    s = s + (a[i] + b[i],)
print(s)
```

*A run:*

```text
First: 1 2 3
Second: 10 20
(11, 22)
```

**Q11.** Read a key=value line (for example size=M) and print the key and the value, or a message if there is no `=`. [3] *(M · 14.8)*

**Answer.**

```python
k, sep, v = input("Setting: ").partition("=")
if sep:
    print("Key:", k, "Value:", v)
else:
    print("No = in it")
```

*A run:*

```text
Setting: size=M
Key: size Value: M
```

**Q12.** Turn a number of paise into rupees and paise with `divmod()`, for a number read from the user. [3] *(E · 14.6)*

**Answer.**

```python
p = int(input("Paise: "))
rs, ps = divmod(p, 100)
print("Rs", rs, "and", ps, "paise")
```

*A run:*

```text
Paise: 12345
Rs 123 and 45 paise
```

