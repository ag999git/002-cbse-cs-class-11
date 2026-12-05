# Chapter 15: Dictionaries: Long-answer questions (7)

*Chapter 15 · Questions (online). Three or four marks each. Each program was run. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}` (the apps on a phone, with their sizes in MB), write an expression for each and its value: (i) the number of apps (ii) the size of the camera app (iii) whether a clock app is installed (iv) the size of the clock app, or 0 (v) the names in alphabetical order (vi) the total size (vii) the largest size. *(M · 15.3–15.6)*

**Answer.** Each expression, with what Python gives:

| Expression | Gives |
|---|---|
| `len(apps)` | `4` |
| `apps["Camera"]` | `40` |
| `"Clock" in apps` | `False` |
| `apps.get("Clock", 0)` | `0` |
| `sorted(apps)` | `['Camera', 'Maps', 'Music', 'Notes']` |
| `sum(apps.values())` | `260` |
| `max(apps.values())` | `120` |

**Q2.** Explain, with an example each, the ways of removing from a dictionary and what each gives back. *(M · 15.4)*

**Answer.** `del d[k]` removes one pair and gives back nothing (it is a statement); `del d` removes the name. The methods, each on a new dictionary `{"a": 1, "b": 2}`:

| Expression | Gives |
|---|---|
| `{"a": 1, "b": 2}.pop("a")` | `1` |
| `{"a": 1, "b": 2}.pop("z", 0)` | `0` |
| `{"a": 1, "b": 2}.popitem()` | `('b', 2)` |
| `{"a": 1, "b": 2}.clear()` | `None` |

**Q3.** Read the number of apps, then the name and size (in MB) of each, into a dictionary. Print the apps larger than 50 MB and the total size. *(M · 15.9)*

**Answer.**

```python
n = int(input("How many apps? "))
apps = {}
for i in range(n):
    name = input("App: ")
    apps[name] = int(input("Size in MB: "))
total = 0
for name in apps:
    total = total + apps[name]
    if apps[name] > 50:
        print(name, apps[name])
print("Total:", total, "MB")
```

*A run:*

```text
How many apps? 3
App: Maps
Size in MB: 85
App: Notes
Size in MB: 15
App: Music
Size in MB: 120
Maps 85
Music 120
Total: 220 MB
```

*How it works:* The first loop adds one pair per app; the second reads each value by its key, adds it up and tests it.

**Q4.** Read a sentence and count each vowel in it with a dictionary that starts with every vowel at 0. Print the dictionary. *(M · 15.9)*

**Answer.**

```python
sentence = input("Sentence: ").lower()
vowels = dict.fromkeys("aeiou", 0)
for ch in sentence:
    if ch in vowels:
        vowels[ch] = vowels[ch] + 1
print(vowels)
```

*A run:*

```text
Sentence: An apple a day
{'a': 4, 'e': 1, 'i': 0, 'o': 0, 'u': 0}
```

*How it works:* `fromkeys()` makes every vowel a key with 0, so `vowels[ch] + 1` never meets a missing key; `ch in vowels` skips the other characters.

**Q5.** Read the names and quiz scores of n students into a dictionary. Print the student with the highest score and the average score. *(M · 15.9)*

**Answer.**

```python
n = int(input("How many students? "))
score = {}
for i in range(n):
    name = input("Name: ")
    score[name] = int(input("Score: "))
top = list(score)[0]
for name in score:
    if score[name] > score[top]:
        top = name
print("Top:", top, score[top])
print("Average:", sum(score.values()) / len(score))
```

*A run:*

```text
How many students? 3
Name: Ira
Score: 72
Name: Dev
Score: 88
Name: Sana
Score: 65
Top: Dev 88
Average: 75.0
```

*How it works:* `top` starts at the first key; the loop keeps a name with a higher score. The average is the sum of the values divided by the number of pairs.

**Q6.** A shopping cart keeps the quantity of each item. Read item names until the user types `done`; each name adds 1 to its quantity. Print the cart and the number of different items. *(M · 15.9)*

**Answer.**

```python
cart = {}
item = input("Item: ")
while item != "done":
    cart[item] = cart.get(item, 0) + 1
    item = input("Item: ")
print(cart)
print(len(cart), "different items")
```

*A run:*

```text
Item: Cap
Item: Socks
Item: Cap
Item: done
{'Cap': 2, 'Socks': 1}
2 different items
```

*How it works:* The `while` loop reads until `done`; `get(item, 0)` gives 0 for a new item, so one line adds the item or puts its quantity up.

**Q7.** An app keeps the city of each airport code. Read a code: print its city, or, for a new code, read the city and add it. Print all the codes in alphabetical order. *(M · 15.9)*

**Answer.**

```python
codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}
code = input("Code: ").upper()
if code in codes:
    print(codes[code])
else:
    codes[code] = input("City: ")
    print("Added", code)
print(sorted(codes))
```

*A run:*

```text
Code: bom
Mumbai
['BOM', 'DEL', 'MAA']
```

*A run:*

```text
Code: ccu
City: Kolkata
Added CCU
['BOM', 'CCU', 'DEL', 'MAA']
```

*How it works:* `upper()` makes the code match the keys; `in` decides between reading and adding; `sorted()` gives the keys as a list.

