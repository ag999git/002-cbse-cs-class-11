# Chapter 13: Lists: Write the program (12)

*Chapter 13 · Questions (online). Three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Each answer is one possible program; each was run, and the run is shown.

**Q1.** Read numbers typed on one line and print their total and their average. [3] *(E · 13.9)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
print("Total:", sum(nums), "Average:", sum(nums) / len(nums))
```

*A run:*

```text
Numbers: 10 20 30 45
Total: 105 Average: 26.25
```

**Q2.** Read words typed on one line and print them sorted, one per line. [3] *(E · 13.7)*

**Answer.**

```python
words = input("Words: ").split()
words.sort()
for w in words:
    print(w)
```

*A run:*

```text
Words: pear apple mango
apple
mango
pear
```

**Q3.** Read numbers typed on one line and print the list reversed, without `reverse()` or a slice. [3] *(M · 13.6)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
rev = []
for i in range(len(nums) - 1, -1, -1):
    rev.append(nums[i])
print(rev)
```

*A run:*

```text
Numbers: 1 2 3 4
[4, 3, 2, 1]
```

**Q4.** Read numbers typed on one line and print the numbers greater than their average. [3] *(M · 13.10)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
avg = sum(nums) / len(nums)
above = []
for n in nums:
    if n > avg:
        above.append(n)
print(above)
```

*A run:*

```text
Numbers: 4 8 15 16 23 42
[23, 42]
```

**Q5.** Read a sentence and print how many words start with a capital letter. [3] *(E · 13.9)*

**Answer.**

```python
s = input("Sentence: ")
n = 0
for w in s.split():
    if w[0].isupper():
        n = n + 1
print(n)
```

*A run:*

```text
Sentence: We met Riya in Pune
3
```

**Q6.** Read items typed on one line and a position; print the item at that position, or a message if there is none (forward and backward positions both allowed). [3] *(M · 13.2)*

**Answer.**

```python
items = input("Items: ").split()
p = int(input("Position: "))
if -len(items) <= p < len(items):
    print(items[p])
else:
    print("No item at", p)
```

*A run:*

```text
Items: red blue green
Position: -1
green
```

**Q7.** Read numbers typed on one line and make two lists: the numbers at even positions and those at odd positions. [3] *(M · 13.6)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
print("Even positions:", nums[::2])
print("Odd positions:", nums[1::2])
```

*A run:*

```text
Numbers: 5 6 7 8 9
Even positions: [5, 7, 9]
Odd positions: [6, 8]
```

**Q8.** Read a list of marks typed on one line and replace every mark below 33 by 33, in the list itself. [3] *(M · 13.6)*

**Answer.**

```python
line = input("Marks: ")
marks = []
for w in line.split():
    marks.append(int(w))
for i in range(len(marks)):
    if marks[i] < 33:
        marks[i] = 33
print(marks)
```

*A run:*

```text
Marks: 45 20 88 31
[45, 33, 88, 33]
```

**Q9.** Read words typed on one line and print the word that appears most often (the first such word if there is a tie). [3] *(H · 13.10)*

**Answer.**

```python
words = input("Words: ").split()
best = words[0]
for w in words:
    if words.count(w) > words.count(best):
        best = w
print(best, words.count(best))
```

*A run:*

```text
Words: M L M S L M
M 3
```

**Q10.** Read numbers typed on one line and print the sum of each pair of neighbours: items 0 and 1, 1 and 2, and so on. [3] *(M · 13.6)*

**Answer.**

```python
line = input("Numbers: ")
nums = []
for w in line.split():
    nums.append(int(w))
pairs = []
for i in range(len(nums) - 1):
    pairs.append(nums[i] + nums[i + 1])
print(pairs)
```

*A run:*

```text
Numbers: 1 4 2 8
[5, 6, 10]
```

**Q11.** Keep a table of three rows of three numbers (a nested list) and print the total of each column. [3] *(H · 13.8)*

**Answer.**

```python
T = [[1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]]
for j in range(3):
    total = 0
    for row in T:
        total = total + row[j]
    print("Column", j, total)
```

*A run:*

```text
Column 0 12
Column 1 15
Column 2 18
```

**Q12.** Read a sentence and print its words joined by hyphens, all in small letters. [3] *(E · 13.9)*

**Answer.**

```python
s = input("Sentence: ")
print("-".join(s.lower().split()))
```

*A run:*

```text
Sentence: New Arrivals This Week
new-arrivals-this-week
```

