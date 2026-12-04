# Chapter 14: Tuples: Long-answer questions (10)

*Chapter 14 · Questions (online). Three or four marks each. Each program was run. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** Explain indexing and slicing of tuples with examples for `m = ("Jan", "Feb", "Mar", "Apr", "May", "Jun")`. [4] *(M · 14.3)*

**Answer.** **Indexing** gives one item by its position, forward from 0 or backward from −1. **Slicing** gives a new tuple, `t[start:stop:step]`, the stop left out. With the first six months:

| Expression | Gives |
|---|---|
| `m[0]` | `'Jan'` |
| `m[-1]` | `'Jun'` |
| `m[2:5]` | `('Mar', 'Apr', 'May')` |
| `m[:3]` | `('Jan', 'Feb', 'Mar')` |
| `m[-2:]` | `('May', 'Jun')` |
| `m[::2]` | `('Jan', 'Mar', 'May')` |
| `m[::-1]` | `('Jun', 'May', 'Apr', 'Mar', 'Feb', 'Jan')` |

**Q2.** Explain concatenation, repetition and membership for tuples, with examples. [3] *(E · 14.3)*

**Answer.** Concatenation joins two tuples into a new tuple with `+`; repetition repeats with `*` and a whole number; membership tests whether a value is an item, with `in` and `not in`. With `a = ("S", "M")` and `b = ("L",)`:

| Expression | Gives |
|---|---|
| `a + b` | `('S', 'M', 'L')` |
| `b + a` | `('L', 'S', 'M')` |
| `a * 2` | `('S', 'M', 'S', 'M')` |
| `"M" in a` | `True` |
| `"XL" in a` | `False` |
| `"XL" not in b` | `True` |

**Q3.** Explain the functions and methods that work on a tuple, with examples. [4] *(E · 14.5)*

**Answer.** `len()`, `max()`, `min()`, `sum()` and `sorted()` are functions; `count()` and `index()` are the two methods. None changes the tuple; `sorted()` gives a list. With `runs = (45, 12, 78, 0, 12)`:

| Expression | Gives |
|---|---|
| `len(runs)` | `5` |
| `max(runs)` | `78` |
| `min(runs)` | `0` |
| `sum(runs)` | `147` |
| `runs.count(12)` | `2` |
| `runs.index(78)` | `2` |
| `sorted(runs)` | `[0, 12, 12, 45, 78]` |

**Q4.** Read n numbers into a tuple and print the largest, the smallest and how many are even. [4] *(M · 14.9)*

**Answer.**

```python
n = int(input("How many? "))
T = ()
for i in range(n):
    T = T + (int(input("Number: ")),)
even = 0
for x in T:
    if x % 2 == 0:
        even = even + 1
print(T)
print("Largest:", max(T), "Smallest:", min(T), "Even:", even)
```

*A run:*

```text
How many? 4
Number: 15
Number: 8
Number: -3
Number: 22
(15, 8, -3, 22)
Largest: 22 Smallest: -3 Even: 2
```

*How it works:* Read one by one, joining a one-item tuple; then a counter in a loop.

**Q5.** Read numbers typed on one line into a tuple and print a new tuple of their squares. [3] *(E · 14.9)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
sq = ()
for x in T:
    sq = sq + (x * x,)
print(sq)
```

*A run:*

```text
Numbers: 3 -4 10
(9, 16, 100)
```

*How it works:* Two tuples built one item at a time.

**Q6.** A tuple holds (name, marks) records. Print the name of the student with the highest marks. [4] *(M · 14.7)*

**Answer.**

```python
marks = (("Asha", 67), ("Ravi", 91), ("Neha", 85))
best_name, best = marks[0]
for name, m in marks:
    if m > best:
        best_name, best = name, m
print(best_name, best)
```

*A run:*

```text
Ravi 91
```

*How it works:* Each record is unpacked in the `for` line; "the best so far" starts at the first record.

**Q7.** Read e-mail IDs typed on one line and print a tuple of the domains, each once. [3] *(M · 14.8)*

**Answer.**

```python
ids = tuple(input("IDs: ").split())
domains = ()
for e in ids:
    user, at, dom = e.partition("@")
    if dom not in domains:
        domains = domains + (dom,)
print(domains)
```

*A run:*

```text
IDs: a@x.in b@y.com c@x.in
('x.in', 'y.com')
```

*How it works:* `partition("@")` gives the domain as its third part; `not in` keeps each once.

**Q8.** Read a time in seconds and print it as hours, minutes and seconds, using `divmod()` twice. [3] *(M · 14.6)*

**Answer.**

```python
s = int(input("Seconds: "))
m, sec = divmod(s, 60)
h, mins = divmod(m, 60)
print(h, "h", mins, "min", sec, "s")
```

*A run:*

```text
Seconds: 3725
1 h 2 min 5 s
```

*How it works:* First the seconds left over after whole minutes; then the minutes left over after whole hours.

**Q9.** Read numbers typed on one line into a tuple and say whether it reads the same backwards (a palindrome). [3] *(M · 14.3)*

**Answer.**

```python
T = ()
for w in input("Numbers: ").split():
    T = T + (int(w),)
if T == T[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")
```

*A run:*

```text
Numbers: 1 2 3 2 1
Palindrome
```

*A run:*

```text
Numbers: 1 2 3
Not a palindrome
```

*How it works:* `T[::-1]` is a reversed copy; `==` compares item by item.

**Q10.** A tuple holds the marks of a class. Print how many marks are above the average. [3] *(E · 14.9)*

**Answer.**

```python
marks = (56, 78, 91, 45, 67, 82)
avg = sum(marks) / len(marks)
count = 0
for m in marks:
    if m > avg:
        count = count + 1
print("Average:", round(avg, 2), "Above:", count)
```

*A run:*

```text
Average: 69.83 Above: 3
```

*How it works:* The average first, then a count in a loop.

