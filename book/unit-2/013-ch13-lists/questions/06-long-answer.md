# Chapter 13: Lists: Long-answer questions (10)

*Chapter 13 · Questions (online). Three or four marks each. Each program was run. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** Explain indexing and slicing of lists, with examples for `temps = [31, 28, 35, 33, 29, 30]`. [4] *(M · 13.2)*

**Answer.** **Indexing** gives one item by its position: forward from 0, backward from −1. **Slicing** gives a new list, `L[start:stop:step]`, from the start up to the stop, the stop left out. With the week's temperatures:

| Expression | Gives |
|---|---|
| `temps[0]` | `31` |
| `temps[-1]` | `30` |
| `temps[2:5]` | `[35, 33, 29]` |
| `temps[:3]` | `[31, 28, 35]` |
| `temps[-2:]` | `[29, 30]` |
| `temps[::2]` | `[31, 35, 29]` |
| `temps[::-1]` | `[30, 29, 33, 35, 28, 31]` |

**Q2.** Explain concatenation, repetition and membership for lists, with examples. [3] *(E · 13.5)*

**Answer.** Concatenation joins two lists into a new list with `+`; repetition repeats a list with `*` and a whole number; membership tests whether a value is an item, with `in` and `not in`. With `a = ["S", "M"]` and `b = ["L"]`:

| Expression | Gives |
|---|---|
| `a + b` | `['S', 'M', 'L']` |
| `b + a` | `['L', 'S', 'M']` |
| `a * 2` | `['S', 'M', 'S', 'M']` |
| `"M" in a` | `True` |
| `"XL" in a` | `False` |
| `"XL" not in b` | `True` |

**Q3.** Explain six functions or methods that tell you something about a list without changing it. [4] *(E · 13.7)*

**Answer.** `len()`, `max()`, `min()`, `sum()` and `sorted()` are functions; `count()` and `index()` are methods. None of them changes the list. With `runs = [45, 12, 78, 0, 12]`:

| Expression | Gives |
|---|---|
| `len(runs)` | `5` |
| `max(runs)` | `78` |
| `min(runs)` | `0` |
| `sum(runs)` | `147` |
| `runs.count(12)` | `2` |
| `runs.index(78)` | `2` |
| `sorted(runs)` | `[0, 12, 12, 45, 78]` |

**Q4.** Read the marks of n students into a list. Print the highest, the lowest, and how many passed (33 or more). [4] *(M · 13.6, 13.10)*

**Answer.**

```python
n = int(input("How many? "))
marks = []
for i in range(n):
    marks.append(int(input("Marks: ")))
passed = 0
for m in marks:
    if m >= 33:
        passed = passed + 1
print("Highest:", max(marks), "Lowest:", min(marks))
print("Passed:", passed)
```

*A run:*

```text
How many? 4
Marks: 56
Marks: 28
Marks: 91
Marks: 33
Highest: 91 Lowest: 28
Passed: 3
```

*How it works:* Start empty, loop, append to read; then a counter in a second loop.

**Q5.** Read words typed on one line and print a list of the words longer than four letters. [3] *(E · 13.9, 13.10)*

**Answer.**

```python
words = input("Words: ").split()
long = []
for w in words:
    if len(w) > 4:
        long.append(w)
print(long)
```

*A run:*

```text
Words: the store opens every morning
['store', 'opens', 'every', 'morning']
```

*How it works:* Start empty, loop, append only what passes the test.

**Q6.** Read numbers typed on one line and print a new list of their squares. [3] *(E · 13.9)*

**Answer.**

```python
line = input("Numbers: ")
sq = []
for w in line.split():
    n = int(w)
    sq.append(n * n)
print(sq)
```

*A run:*

```text
Numbers: 3 -4 10
[9, 16, 100]
```

*How it works:* Each word is turned into a number, squared and appended.

**Q7.** Read numbers typed on one line and print how many are even and how many odd. [3] *(E · 13.10)*

**Answer.**

```python
line = input("Numbers: ")
even = odd = 0
for w in line.split():
    if int(w) % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
print("Even:", even, "Odd:", odd)
```

*A run:*

```text
Numbers: 12 7 9 20 31
Even: 2 Odd: 3
```

*How it works:* `% 2` is 0 for an even number.

**Q8.** Read items typed on one line and rotate the list one place to the left: the first item goes to the end. [3] *(M · 13.7)*

**Answer.**

```python
items = input("Items: ").split()
if items:
    first = items.pop(0)
    items.append(first)
print(items)
```

*A run:*

```text
Items: Mon Tue Wed Thu
['Tue', 'Wed', 'Thu', 'Mon']
```

*How it works:* `pop(0)` removes the first item and gives it back; `append()` puts it at the end. `if items:` skips an empty list.

**Q9.** Read numbers typed on one line (at least two) and print the list without one copy of the largest and one copy of the smallest. [3] *(M · 13.7)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
nums.remove(max(nums))
nums.remove(min(nums))
print(nums)
```

*A run:*

```text
Numbers: 7 3 9 5 3
[7, 5, 3]
```

*How it works:* `remove()` removes the first copy of the value `max()` (or `min()`) gives; the other 3 stays.

**Q10.** Read numbers typed on one line and say whether they are in ascending order (each at least as large as the one before). [4] *(H · 13.6)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
in_order = True
for i in range(1, len(nums)):
    if nums[i] < nums[i - 1]:
        in_order = False
        break
if in_order:
    print("In ascending order")
else:
    print("Not in order")
```

*A run:*

```text
Numbers: 2 5 5 9
In ascending order
```

*A run:*

```text
Numbers: 2 9 5
Not in order
```

*How it works:* Each number is compared with the one before it, so the loop starts at position 1; the first pair out of order ends the search.

