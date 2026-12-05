# Practice: the flowcharts of the questions

*Chapter 15 · Practice, all sections. Every printed question of Chapter 15 that has a program, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. Several lines that run one after another without a decision may share one process box.

**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a value or an explanation (such as `len(d)` or "what is a key-value pair?"); they have no program to draw.

| Question | Where in the book |
|---|---|
| [Q5: add, pop() and in](#q5) | Q5 [2] |
| [Q6: update() and a loop over items()](#q6) | Q6 [2] |
| [Q7: == and in](#q7) | Q7 [2] |
| [Q10: a key without quotes, with the error](#q10) | Q10 [2] |
| [Q11: the students below 33](#q11) | Q11 [3] |
| [Q12: the frequency of each word](#q12) | Q12 [3] |
| [Q13: a staff login check](#q13) | Q13 [4] |
| [Q14: the total of two weeks](#q14) | Q14 [4] |

## Q5: add, pop() and in {#q5}

*Q5 [2].* Predict the output: `kit = {"pen": 20, "pencil": 5, "eraser": 3}` / `kit["ruler"] = 15` / `print(kit.pop("pencil"))` / `print(kit)` / `print(len(kit), "pen" in kit)`.

![Flowchart of Q5: add, pop() and in: its path in orange](../../assets/images/ch15/c15-web-q5-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  kit = {"pen": 20, "pencil": 5,
 2         "eraser": 3}
 3  kit["ruler"] = 15
 4  print(kit.pop("pencil"))
 5  print(kit)
 6  print(len(kit), "pen" in kit)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | kit = {"pen": 20, "pencil": 5,        "eraser": 3} kit["ruler"] = 15 | 1: `kit = {"pen": 20, "pencil": 5,`; 3: `kit["ruler"] = 15` |
| 3 | Print kit.pop("pencil") | 4: `print(kit.pop("pencil"))` |
| 4 | Print kit | 5: `print(kit)` |
| 5 | Print len(kit), "pen" in kit | 6: `print(len(kit), "pen" in kit)` |

*The screen:*

```text
5
{'pen': 20, 'eraser': 3, 'ruler': 15}
3 True
```

**Answer.** A program without a loop or a decision is one straight column. Box 2 adds `"ruler"` at the end; `pop("pencil")` removes that pair and gives back its value, 5. Three pairs remain, and `"pen"` is a key.

## Q6: update() and a loop over items() {#q6}

*Q6 [2].* Predict the output: `d1 = {"a": 1, "b": 2}` / `d2 = {"b": 5, "c": 7}` / `d1.update(d2)` / `print(d1)` / `for k, v in d1.items(): print(k, v * 2)`.

![Flowchart of Q6: update() and a loop over items(): its path in orange](../../assets/images/ch15/c15-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  d1 = {"a": 1, "b": 2}
 2  d2 = {"b": 5, "c": 7}
 3  d1.update(d2)
 4  print(d1)
 5  for k, v in d1.items():
 6      print(k, v * 2)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | d1 = {"a": 1, "b": 2} d2 = {"b": 5, "c": 7} d1.update(d2) | 1: `d1 = {"a": 1, "b": 2}`; 2: `d2 = {"b": 5, "c": 7}`; 3: `d1.update(d2)` |
| 3 | Print d1 | 4: `print(d1)` |
| 4 | Take the pairs of d1.items() | 5: `for k, v in d1.items():` |
| 5 | A pair left? | 5: `for k, v in d1.items():` |
| 6 | k, v = the next pair | 5: `for k, v in d1.items():` |
| 7 | Print k, v × 2 | 6: `print(k, v * 2)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'a': 1, 'b': 5, 'c': 7}
a 2
b 10
c 14
```

**Answer.** `update()` changes `"b"` to 5 and adds `"c"`. The loop takes the pairs of `d1.items()`; box 6 unpacks each pair into `k` and `v`, and box 7 prints the key with its value doubled.

## Q7: == and in {#q7}

*Q7 [2].* Predict the output: `d1 = {"Cap": 299, "Socks": 149}` / `d2 = {"Socks": 149, "Cap": 299}` / `d3 = {"Cap": 249, "Socks": 149}` / `print(d1 == d2, d1 == d3)` / `print("Cap" in d3, 249 in d3)`.

![Flowchart of Q7: == and in: its path in orange](../../assets/images/ch15/c15-web-q7-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  d1 = {"Cap": 299, "Socks": 149}
 2  d2 = {"Socks": 149, "Cap": 299}
 3  d3 = {"Cap": 249, "Socks": 149}
 4  print(d1 == d2, d1 == d3)
 5  print("Cap" in d3, 249 in d3)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | d1 = {"Cap": 299, "Socks": 149} d2 = {"Socks": 149, "Cap": 299} d3 = {"Cap": 249, "Socks": 149} | 1: `d1 = {"Cap": 299, "Socks": 149}`; 2: `d2 = {"Socks": 149, "Cap": 299}`; 3: `d3 = {"Cap": 249, "Socks": 149}` |
| 3 | Print d1 == d2, d1 == d3 | 4: `print(d1 == d2, d1 == d3)` |
| 4 | Print "Cap" in d3, 249 in d3 | 5: `print("Cap" in d3, 249 in d3)` |

*The screen:*

```text
True False
True False
```

**Answer.** `d1` and `d2` hold the same pairs, so they are equal, though the order differs; `d3` has another price for `"Cap"`. `in` tests the keys, so `249 in d3` is `False`.

## Q10: a key without quotes, with the error {#q10}

*Q10 [2].* The program `prices = {"Cap": 299, "Socks": 149}` / `print(prices[Socks])` should print the price of the socks, but stops with an error. Find it and correct it.

![Flowchart of Q10: a key without quotes, with the error: its path in orange](../../assets/images/ch15/c15-web-q10-path.png){ width="480" }

*The orange path is the run of the program. It ends at box 3: Python cannot carry out that line and stops with `NameError: name 'Socks' is not defined`.*

```text
 1  prices = {"Cap": 299, "Socks": 149}
 2  print(prices[Socks])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | prices = {"Cap": 299, "Socks": 149} | 1: `prices = {"Cap": 299, "Socks": 149}` |
| 3 | Print prices[Socks] | 2: `print(prices[Socks])` |

*The screen:*

```text
NameError: name 'Socks' is not defined
```

**Answer.** The orange path ends at box 3: without quotes, `Socks` is a name, and no name `Socks` exists. A string key needs its quotes: `print(prices["Socks"])` prints 149.

## Q11: the students below 33 {#q11}

*Q11 [3].* The dictionary `result = {"Aman": 45, "Geet": 28, "Riya": 67, "Kabir": 31}` holds marks out of 100. Write a program that prints the names of the students with marks less than 33.

![Flowchart of Q11: the students below 33: its path in orange](../../assets/images/ch15/c15-web-q11-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  result = {"Aman": 45, "Geet": 28,
 2            "Riya": 67, "Kabir": 31}
 3  for name in result:
 4      if result[name] < 33:
 5          print(name)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | result = {"Aman": 45, "Geet": 28,           "Riya": 67, "Kabir": 31} | 1: `result = {"Aman": 45, "Geet": 28,` |
| 3 | Take the keys of result | 3: `for name in result:` |
| 4 | A key left? | 3: `for name in result:` |
| 5 | name = the next key | 3: `for name in result:` |
| 6 | result[name] < 33? | 4: `if result[name] < 33:` |
| 7 | Print name | 5: `print(name)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
Geet
Kabir
```

**Answer.** The loop gives each key, a name; the test reads its marks. Geet (28) and Kabir (31) are below 33.

## Q12: the frequency of each word {#q12}

*Q12 [3].* Write a program that counts the frequency of each word in the sentence `"Python is fun and Python is easy"` using a dictionary, and prints the dictionary.

![Flowchart of Q12: the frequency of each word: its path in orange](../../assets/images/ch15/c15-web-q12-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sentence = "Python is fun and Python is easy"
 2  freq = {}
 3  for word in sentence.split():
 4      freq[word] = freq.get(word, 0) + 1
 5  print(freq)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sentence = "Python is fun and Python is easy" freq = {} | 1: `sentence = "Python is fun and Python is easy"`; 2: `freq = {}` |
| 3 | Take the items of sentence.split() | 3: `for word in sentence.split():` |
| 4 | An item left? | 3: `for word in sentence.split():` |
| 5 | word = the next item | 3: `for word in sentence.split():` |
| 6 | freq[word] = freq.get(word, 0) + 1 | 4: `freq[word] = freq.get(word, 0) + 1` |
| 7 | Print freq | 5: `print(freq)` |

*The screen:*

```text
{'Python': 2, 'is': 2, 'fun': 1, 'and': 1, 'easy': 1}
```

**Answer.** `split()` (Chapter 13) gives the list of words; each word is counted as Program 1 counts characters: `freq.get(word, 0)` is the count so far, or 0 for a new word.

## Q13: a staff login check {#q13}

*Q13 [4].* The store's app keeps each member of staff's user name and PIN in the dictionary `users = {"alice": "4821", "bob": "7365", "carol": "1094"}`. Write a program that reads a user name and a PIN and prints "Not a valid user" if the user name is not in `users`, "Wrong PIN" if the PIN does not match, and "Logged in" otherwise.

![Flowchart of Q13: a staff login check: the path of "bob", "1234" in orange](../../assets/images/ch15/c15-web-q13-path.png){ width="480" }

*The orange path is the run with the input "bob", "1234".*

```text
 1  users = {"alice": "4821", "bob": "7365",
 2           "carol": "1094"}
 3  user = input("User name: ")
 4  pin = input("PIN: ")
 5  if user not in users:
 6      print("Not a valid user")
 7  elif users[user] != pin:
 8      print("Wrong PIN")
 9  else:
10      print("Logged in")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | users = {"alice": "4821", "bob": "7365",          "carol": "1094"} | 1: `users = {"alice": "4821", "bob": "7365",` |
| 3 | Input user, pin | 3: `user = input("User name: ")`; 4: `pin = input("PIN: ")` |
| 4 | user not in users? | 5: `if user not in users:` |
| 5 | Print "Not a valid user" | 6: `print("Not a valid user")` |
| 6 | users[user] ≠ pin? | 7: `elif users[user] != pin:` |
| 7 | Print "Wrong PIN" | 8: `print("Wrong PIN")` |
| 8 | Print "Logged in" | 10: `print("Logged in")` |

*The screen for "bob", "1234":*

```text
User name: bob
PIN: 1234
Wrong PIN
```

**Answer.** The PIN is kept as a string, as `input()` gives one. The first decision tests the key, so the second never reads a missing key.

*Other inputs:* "carol", "1094" → `Logged in`; "dave", "1111" → `Not a valid user`.

## Q14: the total of two weeks {#q14}

*Q14 [4].* The items sold in two weeks are `week1 = {"Cap": 12, "Socks": 30, "Jeans": 5}` and `week2 = {"Socks": 25, "Jeans": 8, "Scarf": 6}`. Write a program that makes a third dictionary `total` with the items sold in the two weeks together, and prints it.

![Flowchart of Q14: the total of two weeks: its path in orange](../../assets/images/ch15/c15-web-q14-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  week1 = {"Cap": 12, "Socks": 30,
 2           "Jeans": 5}
 3  week2 = {"Socks": 25, "Jeans": 8,
 4           "Scarf": 6}
 5  total = week1.copy()
 6  for item, n in week2.items():
 7      total[item] = total.get(item, 0) + n
 8  print(total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | week1 = {"Cap": 12, "Socks": 30,          "Jeans": 5} week2 = {"Socks": 25, "Jeans": 8,          "Scarf": 6} total = week1.copy() | 1: `week1 = {"Cap": 12, "Socks": 30,`; 3: `week2 = {"Socks": 25, "Jeans": 8,`; 5: `total = week1.copy()` |
| 3 | Take the pairs of week2.items() | 6: `for item, n in week2.items():` |
| 4 | A pair left? | 6: `for item, n in week2.items():` |
| 5 | item, n = the next pair | 6: `for item, n in week2.items():` |
| 6 | total[item] = total.get(item, 0) + n | 7: `total[item] = total.get(item, 0) + n` |
| 7 | Print total | 8: `print(total)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
{'Cap': 12, 'Socks': 55, 'Jeans': 13, 'Scarf': 6}
```

**Answer.** `total` starts as a copy of `week1`, so `week1` is not changed. Each pair of `week2` is added: an item already in `total` gets the sum (Socks 30 + 25 = 55), a new item (Scarf) its own count.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
