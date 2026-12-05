# Chapter 15: Dictionaries: Write the program (12)

*Chapter 15 · Questions (online). Three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Each answer is one possible program; each was run, and the run is shown.

**Q1.** Read a word and print each letter with the number of times it appears, using a dictionary. [3] *(E · 15.9)*

**Answer.**

```python
word = input("Word: ")
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
for ch, n in counts.items():
    print(ch, n)
```

*A run:*

```text
Word: banana
b 1
a 3
n 2
```

**Q2.** A dictionary holds the apps and their sizes. Print the names of the apps of 50 MB or less, in alphabetical order. [3] *(E · 15.6)*

**Answer.**

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
for name in sorted(apps):
    if apps[name] <= 50:
        print(name)
```

*A run:*

```text
Camera
Notes
```

**Q3.** Read a sentence and count how many words of each length it has (length as the key). [3] *(M · 15.9)*

**Answer.**

```python
sentence = input("Sentence: ")
by_len = {}
for w in sentence.split():
    n = len(w)
    by_len[n] = by_len.get(n, 0) + 1
print(by_len)
```

*A run:*

```text
Sentence: I like to code in Python
{1: 1, 4: 2, 2: 2, 6: 1}
```

**Q4.** Read a number and print the sum of its digits, using a dictionary that maps each digit character to its value (no `int()` of a digit). [3] *(H · 15.9)*

**Answer.**

```python
value = {"0": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9}
number = input("Number: ")
total = 0
for d in number:
    total = total + value[d]
print(total)
```

*A run:*

```text
Number: 2026
10
```

**Q5.** Given the scores of two quiz rounds as two dictionaries, make a dictionary of each student's total and print it. [3] *(M · 15.4)*

**Answer.**

```python
round1 = {"Ira": 7, "Dev": 9}
round2 = {"Dev": 6, "Sana": 8}
total = round1.copy()
for name, s in round2.items():
    total[name] = total.get(name, 0) + s
print(total)
```

*A run:*

```text
{'Ira': 7, 'Dev': 15, 'Sana': 8}
```

**Q6.** Read five temperatures with the names of the days, into a dictionary. Print the day that was the hottest. [3] *(M · 15.9)*

**Answer.**

```python
temp = {}
for i in range(5):
    day = input("Day: ")
    temp[day] = float(input("Temperature: "))
hot = list(temp)[0]
for day in temp:
    if temp[day] > temp[hot]:
        hot = day
print("Hottest:", hot)
```

*A run:*

```text
Day: Mon
Temperature: 31.5
Day: Tue
Temperature: 33
Day: Wed
Temperature: 32.4
Day: Thu
Temperature: 34.1
Day: Fri
Temperature: 30
Hottest: Thu
```

**Q7.** A dictionary holds airport codes and cities. Print the codes of the cities whose names start with a letter the user types. [3] *(E · 15.5)*

**Answer.**

```python
codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}
letter = input("Letter: ").upper()
for code, city in codes.items():
    if city[0] == letter:
        print(code)
```

*A run:*

```text
Letter: m
BOM
```

**Q8.** Remove from a dictionary of app sizes every app larger than 100 MB, and print what is left. [3] *(M · 15.5)*

**Answer.**

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
for name in list(apps):
    if apps[name] > 100:
        del apps[name]
print(apps)
```

*A run:*

```text
{'Maps': 85, 'Camera': 40, 'Notes': 15}
```

**Q9.** Read n names and phone numbers into a dictionary. Then read a name and print the number, or "not found". [3] *(E · 15.9)*

**Answer.**

```python
n = int(input("How many? "))
phone = {}
for i in range(n):
    name = input("Name: ")
    phone[name] = input("Number: ")
who = input("Find: ")
print(phone.get(who, "not found"))
```

*A run:*

```text
How many? 2
Name: Ira
Number: 98110 00001
Name: Dev
Number: 98110 00002
Find: Om
not found
```

**Q10.** Make a dictionary with the numbers 1 to 5 as keys and their squares as values, with a loop, and print it. [3] *(E · 15.4)*

**Answer.**

```python
squares = {}
for n in range(1, 6):
    squares[n] = n * n
print(squares)
```

*A run:*

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

**Q11.** Given a list of the subjects chosen by students, print each subject with how many chose it, the most chosen first (use a list of (count, subject) tuples). [3] *(H · 15.6)*

**Answer.**

```python
chosen = ["CS", "Bio", "CS", "Eco", "CS", "Bio"]
count = {}
for s in chosen:
    count[s] = count.get(s, 0) + 1
pairs = []
for s in count:
    pairs.append((count[s], s))
for n, s in sorted(pairs, reverse=True):
    print(s, n)
```

*A run:*

```text
CS 3
Bio 2
Eco 1
```

**Q12.** Read a sentence and make a dictionary with each first letter as the key and the list of the words starting with it as the value. [3] *(H · 15.8)*

**Answer.**

```python
sentence = input("Sentence: ")
groups = {}
for w in sentence.split():
    first = w[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(w)
print(groups)
```

*A run:*

```text
Sentence: big blue boats sail slowly
{'b': ['big', 'blue', 'boats'], 's': ['sail', 'slowly']}
```

