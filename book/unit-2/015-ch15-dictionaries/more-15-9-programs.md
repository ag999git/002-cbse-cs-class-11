# Online for 15.9: programs with dictionaries

*Chapter 15 · section 15.9. The flowcharts of the five programs of the section, and four more programs, NCERT's case study SMIS among them, each with its flowchart and its runs.*

**The counting pattern.** The book's figure of section 15.9: is the character already a key? Yes: add 1 to its count. No: start its count at 1. The one line with `get()` does both. To watch the dictionary grow character by character, open [Count as you go](see-it-count-as-you-go.md).

![The counting pattern: for each character, is it a key of counts? Yes: add 1; No: start at 1; boxes 2 to 4 in one line with get()](../../assets/images/ch15/c15-count-flow-v5-2.png){ width="990" }

## Explained: The flowcharts of this section's programs

The printed input is drawn in orange; other inputs are given under each program.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Count each character (15.9, `count.py`) {#count}

*In the book: section 15.9.* Count how many times each character appears in the review `"good fit good price"`, the space included.

![Flowchart of Count each character (15.9, count.py): its path in orange](../../assets/images/ch15/c15-web-count-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  review = "good fit good price"
 2  counts = {}
 3  for ch in review:
 4      if ch in counts:
 5          counts[ch] = counts[ch] + 1
 6      else:
 7          counts[ch] = 1
 8  print(counts)
 9  print(len(counts), "different characters")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | review = "good fit good price" counts = {} | 1: `review = "good fit good price"`; 2: `counts = {}` |
| 3 | Take the items of review | 3: `for ch in review:` |
| 4 | An item left? | 3: `for ch in review:` |
| 5 | ch = the next item | 3: `for ch in review:` |
| 6 | ch in counts? | 4: `if ch in counts:` |
| 7 | counts[ch] = counts[ch] + 1 | 5: `counts[ch] = counts[ch] + 1` |
| 8 | counts[ch] = 1 | 7: `counts[ch] = 1` |
| 9 | Print counts | 8: `print(counts)` |
| 10 | Print len(counts), "different characters" | 9: `print(len(counts), "different characters")` |

*The screen:*

```text
{'g': 2, 'o': 4, 'd': 2, ' ': 3, 'f': 1, 'i': 2, 't': 1, 'p': 1, 'r': 1, 'c': 1, 'e': 1}
11 different characters
```

**Answer.** The decision asks whether the character is already a key: Yes adds 1 to its count, No adds the key with the count 1.

### Count each character with `get()` (15.9, `count2.py`) {#count2}

*In the book: section 15.9.* The same count, with `get()` instead of a decision.

![Flowchart of Count each character with get() (15.9, count2.py): its path in orange](../../assets/images/ch15/c15-web-count2-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  review = "good fit good price"
 2  counts = {}
 3  for ch in review:
 4      counts[ch] = counts.get(ch, 0) + 1
 5  print(counts["o"], counts[" "])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | review = "good fit good price" counts = {} | 1: `review = "good fit good price"`; 2: `counts = {}` |
| 3 | Take the items of review | 3: `for ch in review:` |
| 4 | An item left? | 3: `for ch in review:` |
| 5 | ch = the next item | 3: `for ch in review:` |
| 6 | counts[ch] = counts.get(ch, 0) + 1 | 4: `counts[ch] = counts.get(ch, 0) + 1` |
| 7 | Print counts["o"], counts[" "] | 5: `print(counts["o"], counts[" "])` |

*The screen:*

```text
4 3
```

**Answer.** No decision: `counts.get(ch, 0)` is 0 for a new character, so one box does both jobs.

### Employees and their salaries (15.9, `salaries.py`) {#salaries}

*In the book: section 15.9.* Read the number of staff, then the name and salary of each, into a dictionary. Show every name with its salary, then read a name and show that person's salary, or say that the name is not on the list.

![Flowchart of Employees and their salaries (15.9, salaries.py): the path of "4", "Alice", "32000", "Bob", "28000", "Carol", "30000", "Dave", "26000", "Eve" in orange](../../assets/images/ch15/c15-web-salaries-path.png){ width="480" }

*The orange path is the run with the input "4", "Alice", "32000", "Bob", "28000", "Carol", "30000", "Dave", "26000", "Eve".*

```text
 1  n = int(input("How many staff? "))
 2  pay = {}
 3  for i in range(n):
 4      name = input("Name: ")
 5      pay[name] = int(input("Salary: "))
 6  for name, salary in pay.items():
 7      print(name, salary)
 8  who = input("Whose salary? ")
 9  print(pay.get(who, "not on the list"))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many staff? "))` |
| 3 | pay = {} | 2: `pay = {}` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input name, typed | 4: `name = input("Name: ")`; 5: `pay[name] = int(input("Salary: "))` |
| 7 | pay[name] = typed | 5: `pay[name] = int(input("Salary: "))` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Take the pairs of pay.items() | 6: `for name, salary in pay.items():` |
| 10 | A pair left? | 6: `for name, salary in pay.items():` |
| 11 | name, salary = the next pair | 6: `for name, salary in pay.items():` |
| 12 | Print name, salary | 7: `print(name, salary)` |
| 13 | Input who | 8: `who = input("Whose salary? ")` |
| 14 | Print pay.get(who, "not on the list") | 9: `print(pay.get(who, "not on the list"))` |

*Box note:* a line such as `pay[name] = int(input("Salary: "))` is drawn as two boxes: the input, which the flowchart calls `salary`, then `pay[name] = salary`.

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen for "4", "Alice", "32000", "Bob", "28000", "Carol", "30000", "Dave", "26000", "Eve":*

```text
How many staff? 4
Name: Alice
Salary: 32000
Name: Bob
Salary: 28000
Name: Carol
Salary: 30000
Name: Dave
Salary: 26000
Alice 32000
Bob 28000
Carol 30000
Dave 26000
Whose salary? Eve
not on the list
```

**Answer.** The first loop adds one pair for each member of staff; `get()` with a default answers a name that is not a key without a `KeyError`.

*Other inputs:* "2", "Alice", "32000", "Bob", "28000", "Bob" → `Alice 32000` / `Bob 28000` / `28000`.

### Students with marks above 75 (15.9, `above75.py`) {#above75}

*In the book: section 15.9.* Read the roll number, name and marks of n students into a dictionary (roll number as the key, the record (name, marks) as the value). Display the names of the students with marks above 75.

![Flowchart of Students with marks above 75 (15.9, above75.py): the path of "3", "101", "Aman", "82", "102", "Geet", "74", "103", "Riya", "91" in orange](../../assets/images/ch15/c15-web-above75-path.png){ width="480" }

*The orange path is the run with the input "3", "101", "Aman", "82", "102", "Geet", "74", "103", "Riya", "91".*

```text
 1  n = int(input("How many students? "))
 2  marks = {}
 3  for i in range(n):
 4      roll = int(input("Roll: "))
 5      name = input("Name: ")
 6      m = int(input("Marks: "))
 7      marks[roll] = (name, m)
 8  print("Above 75:")
 9  for roll in marks:
10      name, m = marks[roll]
11      if m > 75:
12          print(name)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many students? "))` |
| 3 | marks = {} | 2: `marks = {}` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input roll, name, m | 4: `roll = int(input("Roll: "))`; 5: `name = input("Name: ")`; 6: `m = int(input("Marks: "))` |
| 7 | marks[roll] = (name, m) | 7: `marks[roll] = (name, m)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Print "Above 75:" | 8: `print("Above 75:")` |
| 10 | Take the keys of marks | 9: `for roll in marks:` |
| 11 | A key left? | 9: `for roll in marks:` |
| 12 | roll = the next key | 9: `for roll in marks:` |
| 13 | name, m = marks[roll] | 10: `name, m = marks[roll]` |
| 14 | m > 75? | 11: `if m > 75:` |
| 15 | Print name | 12: `print(name)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen for "3", "101", "Aman", "82", "102", "Geet", "74", "103", "Riya", "91":*

```text
How many students? 3
Roll: 101
Name: Aman
Marks: 82
Roll: 102
Name: Geet
Marks: 74
Roll: 103
Name: Riya
Marks: 91
Above 75:
Aman
Riya
```

**Answer.** The record (name, marks) is stored under the roll number; the second loop unpacks each record and tests the marks.

### The size sold most (15.9, `mode.py`) {#mode}

*In the book: section 15.9.* The sizes of the T-shirts sold today are `["M", "L", "M", "S", "M", "XL", "L", "M"]`. Find the size sold most often.

![Flowchart of The size sold most (15.9, mode.py): its path in orange](../../assets/images/ch15/c15-web-mode-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sold = ["M", "L", "M", "S",
 2          "M", "XL", "L", "M"]
 3  tally = {}
 4  for size in sold:
 5      tally[size] = tally.get(size, 0) + 1
 6  print(tally)
 7  best = sold[0]
 8  for size in tally:
 9      if tally[size] > tally[best]:
10          best = size
11  print("Sold most:", best, tally[best])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sold = ["M", "L", "M", "S", "M", "XL", "L", "M"] tally = {} | 1–2: `sold = ["M", "L", "M", "S", "M", "XL", "L", "M"]`; 3: `tally = {}` |
| 3 | Take the items of sold | 4: `for size in sold:` |
| 4 | An item left? | 4: `for size in sold:` |
| 5 | size = the next item | 4: `for size in sold:` |
| 6 | tally[size] = tally.get(size, 0) + 1 | 5: `tally[size] = tally.get(size, 0) + 1` |
| 7 | Print tally | 6: `print(tally)` |
| 8 | best = sold[0] | 7: `best = sold[0]` |
| 9 | Take the keys of tally | 8: `for size in tally:` |
| 10 | A key left? | 8: `for size in tally:` |
| 11 | size = the next key | 8: `for size in tally:` |
| 12 | tally[size] > tally[best]? | 9: `if tally[size] > tally[best]:` |
| 13 | best = size | 10: `best = size` |
| 14 | Print "Sold most:", best, tally[best] | 11: `print("Sold most:", best, tally[best])` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'M': 4, 'L': 2, 'S': 1, 'XL': 1}
Sold most: M 4
```

**Answer.** The first loop counts each size, as Program 1 counts characters; the second keeps the key with the largest count so far.

### A number in words (15.9, `words.py`) {#words}

*In the book: section 15.9.* Read a number and print it in words, digit by digit: 876 is "Eight Seven Six" (Program 4).

![Flowchart of A number in words (15.9, words.py): the path of "876" in orange](../../assets/images/ch15/c15-web-words-path.png){ width="480" }

*The orange path is the run with the input "876".*

```text
 1  names = {0: "Zero", 1: "One", 2: "Two",
 2           3: "Three", 4: "Four", 5: "Five",
 3           6: "Six", 7: "Seven", 8: "Eight",
 4           9: "Nine"}
 5  num = input("Enter a number: ")
 6  words = ""
 7  for ch in num:
 8      words = words + names[int(ch)] + " "
 9  print(words)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | names = {0: "Zero", 1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine"} | 1–4: `names = {0: "Zero", 1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine"}` |
| 3 | Input num | 5: `num = input("Enter a number: ")` |
| 4 | words = "" | 6: `words = ""` |
| 5 | Take the items of num | 7: `for ch in num:` |
| 6 | An item left? | 7: `for ch in num:` |
| 7 | ch = the next item | 7: `for ch in num:` |
| 8 | words = words + names[int(ch)] + " " | 8: `words = words + names[int(ch)] + " "` |
| 9 | Print words | 9: `print(words)` |

*The screen for "876":*

```text
Enter a number: 876
Eight Seven Six
```

**Answer.** Each digit of the typed string is a key of `names`: the key is the string `"8"`, not the number 8, which is why `input()` is not turned into an `int`. *In NCERT:* the same program (Program 10-8) is written as a function of its own, `convert(num)` (Class XII).

*Other inputs:* "2025" → `Two Zero Two Five `.

## Practice: More programs

Four more problems that school papers and NCERT ask, rewritten for the store and the class. The menu of customers' phone numbers is printed in the book as **Q25**: its flowchart is on the [Flowcharts of the programs page](practice-flowcharts-of-the-programs.md#q25).

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Votes for the class representative {#votes}

*A program for this page.* The votes for the class representative are typed on one line, one name (here a letter) for each vote. Count the votes of each candidate, and print the counts and the name of the candidate elected.

![Flowchart of Votes for the class representative: the path of "a b a c b a" in orange](../../assets/images/ch15/c15-web-votes-path.png){ width="480" }

*The orange path is the run with the input "a b a c b a".*

```text
 1  votes = input("Votes: ").split()
 2  count = {}
 3  for v in votes:
 4      count[v] = count.get(v, 0) + 1
 5  winner = votes[0]
 6  for v in count:
 7      if count[v] > count[winner]:
 8          winner = v
 9  print(count)
10  print("Elected:", winner)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input votes | 1: `votes = input("Votes: ").split()` |
| 3 | votes = votes.split() count = {} | 1: `votes = input("Votes: ").split()`; 2: `count = {}` |
| 4 | Take the items of votes | 3: `for v in votes:` |
| 5 | An item left? | 3: `for v in votes:` |
| 6 | v = the next item | 3: `for v in votes:` |
| 7 | count[v] = count.get(v, 0) + 1 | 4: `count[v] = count.get(v, 0) + 1` |
| 8 | winner = votes[0] | 5: `winner = votes[0]` |
| 9 | Take the keys of count | 6: `for v in count:` |
| 10 | A key left? | 6: `for v in count:` |
| 11 | v = the next key | 6: `for v in count:` |
| 12 | count[v] > count[winner]? | 7: `if count[v] > count[winner]:` |
| 13 | winner = v | 8: `winner = v` |
| 14 | Print count | 9: `print(count)` |
| 15 | Print "Elected:", winner | 10: `print("Elected:", winner)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen for "a b a c b a":*

```text
Votes: a b a c b a
{'a': 3, 'b': 2, 'c': 1}
Elected: a
```

**Answer.** The counting is Program 1's; the second loop finds the key with the largest count, starting from the first vote. With a tie, the candidate who comes first in `count` is elected.

*Other inputs:* "c b b" → `{'c': 1, 'b': 2}` / `Elected: b`.

### The items of each size (grouping) {#group}

*A program for this page.* The items sold are the list of (item, size) pairs `[("Cap", "M"), ("Jeans", "L"), ("Cap", "S"), ("T-shirt", "M")]`. Make a dictionary with each size as a key and the list of the items sold in that size as its value.

![Flowchart of The items of each size (grouping): its path in orange](../../assets/images/ch15/c15-web-group-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sold = [("Cap", "M"), ("Jeans", "L"), ("Cap", "S"), ("T-shirt", "M")]
 2  by_size = {}
 3  for item, size in sold:
 4      if size not in by_size:
 5          by_size[size] = []
 6      by_size[size].append(item)
 7  print(by_size)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sold = [("Cap", "M"), ("Jeans", "L"), ("Cap", "S"), ("T-shirt", "M")] by_size = {} | 1: `sold = [("Cap", "M"), ("Jeans", "L"), ("Cap", "S"), ("T-shirt", "M")]`; 2: `by_size = {}` |
| 3 | Take the items of sold | 3: `for item, size in sold:` |
| 4 | An item left? | 3: `for item, size in sold:` |
| 5 | item, size = the next item | 3: `for item, size in sold:` |
| 6 | size not in by_size? | 4: `if size not in by_size:` |
| 7 | by_size[size] = [] | 5: `by_size[size] = []` |
| 8 | by_size[size].append(item) | 6: `by_size[size].append(item)` |
| 9 | Print by_size | 7: `print(by_size)` |

*The screen:*

```text
{'M': ['Cap', 'T-shirt'], 'L': ['Jeans'], 'S': ['Cap']}
```

**Answer.** A size seen for the first time gets an empty list; then the item is appended to the list of its size. Each value is a list that grows.

### A dictionary from two lists {#two-lists}

*A program for this page.* The items are the list `["T-shirt", "Jeans", "Cap"]` and their prices the list `[499, 1299, 299]`, in the same order. Make a dictionary of the prices from the two lists.

![Flowchart of A dictionary from two lists: its path in orange](../../assets/images/ch15/c15-web-two-lists-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  items = ["T-shirt", "Jeans", "Cap"]
 2  prices = [499, 1299, 299]
 3  list_dict = {}
 4  for i in range(len(items)):
 5      list_dict[items[i]] = prices[i]
 6  print(list_dict)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | items = ["T-shirt", "Jeans", "Cap"] prices = [499, 1299, 299] list_dict = {} | 1: `items = ["T-shirt", "Jeans", "Cap"]`; 2: `prices = [499, 1299, 299]`; 3: `list_dict = {}` |
| 3 | i = 0 | 4: `for i in range(len(items)):` |
| 4 | i < len(items)? | 4: `for i in range(len(items)):` |
| 5 | list_dict[items[i]] = prices[i] | 5: `list_dict[items[i]] = prices[i]` |
| 6 | i = i + 1 | 4: `for i in range(len(items)):` |
| 7 | Print list_dict | 6: `print(list_dict)` |

*The screen:*

```text
{'T-shirt': 499, 'Jeans': 1299, 'Cap': 299}
```

**Answer.** Position `i` of one list gives the key, and the same position of the other list gives the value.

### NCERT's case study SMIS, without functions {#smis}

*NCERT's case study, our words.* NCERT's student-management case study, without functions: read the roll number, name and percentage of n students into a dictionary (the roll number as the key, the record (name, percentage) as the value); then read a roll number and show that student's record, or say there is none; then show the topper.

![Flowchart of NCERT's case study SMIS, without functions: the path of "3", "101", "Aman", "82.5", "102", "Geet", "74", "103", "Riya", "91.2", "102" in orange](../../assets/images/ch15/c15-web-smis-path.png){ width="480" }

*The orange path is the run with the input "3", "101", "Aman", "82.5", "102", "Geet", "74", "103", "Riya", "91.2", "102".*

```text
 1  n = int(input("How many students? "))
 2  smis = {}
 3  for i in range(n):
 4      roll = int(input("Roll number: "))
 5      name = input("Name: ")
 6      pct = float(input("Percentage: "))
 7      smis[roll] = (name, pct)
 8  r = int(input("Search roll number: "))
 9  if r in smis:
10      print("Found:", smis[r][0], smis[r][1])
11  else:
12      print("No student with roll number", r)
13  top = None
14  for roll in smis:
15      if top is None or smis[roll][1] > smis[top][1]:
16          top = roll
17  print("Topper:", smis[top][0], smis[top][1])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many students? "))` |
| 3 | smis = {} | 2: `smis = {}` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input roll, name, pct | 4: `roll = int(input("Roll number: "))`; 5: `name = input("Name: ")`; 6: `pct = float(input("Percentage: "))` |
| 7 | smis[roll] = (name, pct) | 7: `smis[roll] = (name, pct)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | Input r | 8: `r = int(input("Search roll number: "))` |
| 10 | r in smis? | 9: `if r in smis:` |
| 11 | Print "Found:", smis[r][0], smis[r][1] | 10: `print("Found:", smis[r][0], smis[r][1])` |
| 12 | Print "No student with roll number", r | 12: `print("No student with roll number", r)` |
| 13 | top = None | 13: `top = None` |
| 14 | Take the keys of smis | 14: `for roll in smis:` |
| 15 | A key left? | 14: `for roll in smis:` |
| 16 | roll = the next key | 14: `for roll in smis:` |
| 17 | top is None or smis[roll][1] > smis[top][1]? | 15: `if top is None or smis[roll][1] > smis[top][1]:` |
| 18 | top = roll | 16: `top = roll` |
| 19 | Print "Topper:", smis[top][0], smis[top][1] | 17: `print("Topper:", smis[top][0], smis[top][1])` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen for "3", "101", "Aman", "82.5", "102", "Geet", "74", "103", "Riya", "91.2", "102":*

```text
How many students? 3
Roll number: 101
Name: Aman
Percentage: 82.5
Roll number: 102
Name: Geet
Percentage: 74
Roll number: 103
Name: Riya
Percentage: 91.2
Search roll number: 102
Found: Geet 74.0
Topper: Riya 91.2
```

**Answer.** Each record is a tuple (name, percentage) under its roll number, as in section 15.8. `in` decides whether the roll number is a key before it is read. `top` starts as `None`, meaning "none yet"; the loop keeps the roll number whose percentage is the highest so far. NCERT writes the same steps as functions of its own (Class XII).

*Other inputs:* "2", "7", "Dev", "66", "8", "Isha", "88", "9" → `No student with roll number 9` / `Topper: Isha 88.0`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
