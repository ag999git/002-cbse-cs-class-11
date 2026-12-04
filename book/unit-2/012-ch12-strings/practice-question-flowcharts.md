# Practice: the flowcharts of the questions

*Chapter 12 · Practice, all sections. Every printed question of Chapter 12 that has a program, with its flowchart, the program matched to the boxes, the answer and other inputs.*

**How to read each flowchart.** The boxes are numbered. The path of one input is drawn in thick orange; the pale boxes and arrows are the ones that input did not use. The table under each program says which box is which line. A `for` loop over a string is drawn as three boxes: *take the items*, *an item left?*, and *ch = the next item*; a `for` over `range()` is drawn in its `while` form (Chapter 10). A line such as `s = input("Sentence: ").strip()` is drawn as **two** boxes: the input, then the method that makes the tidied new string.

**Questions without a program.** The other Check yourself and Exam Corner questions of this chapter ask for a value or an explanation (such as `code[-4]` or "what is slicing?"); they have no program to draw.

| Question | Where in the book |
|---|---|
| [Check yourself 12.7 (1): the characters at even positions](#cy-even) | Check yourself 12.7 (1) |
| [Q5: slices and methods of "Cbse2026"](#q5) | Q5 [2] |
| [Q6: a new string built in three ways](#q6) | Q6 [3] |
| [Q7: every vowel replaced by *](#q7) | Q7 [3] |
| [Q8: how many times a character appears](#q8) | Q8 [3] |
| [Q9: capitals, small letters, digits and words](#q9) | Q9 [4] |

## Check yourself 12.7 (1): the characters at even positions {#cy-even}

*Check yourself 12.7 (1).* Write a program to print only the characters at even positions (0, 2, 4 …) of `s = "SHIRTS"`, one per line.

![Flowchart of Check yourself 12.7 (1): the characters at even positions: its path in orange](../../assets/images/ch12/c12-web-cy-even-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "SHIRTS"
 2  for i in range(len(s)):
 3      if i % 2 == 0:
 4          print(s[i])
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "SHIRTS" | 1: `s = "SHIRTS"` |
| 3 | i = 0 | 2: `for i in range(len(s)):` |
| 4 | i < len(s)? | 2: `for i in range(len(s)):` |
| 5 | i % 2 == 0? | 3: `if i % 2 == 0:` |
| 6 | Print s[i] | 4: `print(s[i])` |
| 7 | i = i + 1 | 2: `for i in range(len(s)):` |

*The screen:*

```text
S
I
T
```

**Answer.** The `for` over `range(len(s))` is drawn in its `while` form: `i` starts at 0, the test `i < len(s)`, the update `i = i + 1`. The decision `i % 2 == 0` lets only positions 0, 2 and 4 reach the output box: `S`, `I`, `T`.

## Q5: slices and methods of "Cbse2026" {#q5}

*Q5 [2].* Predict the output: `s = "Cbse2026"` / `print(s[:4].upper(), s[4:])` / `print(s[::-1], len(s))` / `print(s[-3:], s.isalnum())`.

![Flowchart of Q5: slices and methods of "Cbse2026": its path in orange](../../assets/images/ch12/c12-web-q5-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "Cbse2026"
 2  print(s[:4].upper(), s[4:])
 3  print(s[::-1], len(s))
 4  print(s[-3:], s.isalnum())
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "Cbse2026" | 1: `s = "Cbse2026"` |
| 3 | Print s[:4].upper(), s[4:] | 2: `print(s[:4].upper(), s[4:])` |
| 4 | Print s[::-1], len(s) | 3: `print(s[::-1], len(s))` |
| 5 | Print s[-3:], s.isalnum() | 4: `print(s[-3:], s.isalnum())` |

*The screen:*

```text
CBSE 2026
6202esbC 8
026 True
```

**Answer.** A program without a loop or a decision is one straight column: each box runs once, in order. `s[:4]` is `"Cbse"`, made capitals; `s[4:]` is `"2026"`; the reverse of the whole string and its length 8; the last three characters, and `True`, because every character is a letter or a digit.

## Q6: a new string built in three ways {#q6}

*Q6 [3].* Predict the output: `s = "Ab2#c"` / `r = ""` / `for ch in s:` / `if ch.isupper():` `r = r + "*"` / `elif ch.isdigit():` `r = r + ch * 2` / `elif ch.isalpha():` `r = ch + r` / `else:` `r = r + "-"` / `print(r)`.

![Flowchart of Q6: a new string built in three ways: its path in orange](../../assets/images/ch12/c12-web-q6-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  s = "Ab2#c"
 2  r = ""
 3  for ch in s:
 4      if ch.isupper():
 5          r = r + "*"
 6      elif ch.isdigit():
 7          r = r + ch * 2
 8      elif ch.isalpha():
 9          r = ch + r
10      else:
11          r = r + "-"
12  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | s = "Ab2#c" r = "" | 1: `s = "Ab2#c"`; 2: `r = ""` |
| 3 | Take the items of s | 3: `for ch in s:` |
| 4 | An item left? | 3: `for ch in s:` |
| 5 | ch = the next item | 3: `for ch in s:` |
| 6 | ch.isupper()? | 4: `if ch.isupper():` |
| 7 | r = r + "*" | 5: `r = r + "*"` |
| 8 | ch.isdigit()? | 6: `elif ch.isdigit():` |
| 9 | r = r + ch × 2 | 7: `r = r + ch * 2` |
| 10 | ch.isalpha()? | 8: `elif ch.isalpha():` |
| 11 | r = ch + r | 9: `r = ch + r` |
| 12 | r = r + "-" | 11: `r = r + "-"` |
| 13 | Print r | 12: `print(r)` |

*The screen:*

```text
cb*22-
```

**Answer.** `cb*22-`. Follow the orange path five times round the loop: `A` takes the first branch (`*`), `b` the third, which puts it **in front** (`b*`), `2` the second (`b*22`), `#` the `else` (`b*22-`), `c` the third again (`cb*22-`).

## Q7: every vowel replaced by * {#q7}

*Q7 [3].* Write a program that reads a string and prints it with every vowel replaced by `*`.

![Flowchart of Q7: every vowel replaced by *: the path of "Strings are fun" in orange](../../assets/images/ch12/c12-web-q7-path.png){ width="480" }

*The orange path is the run with the input "Strings are fun".*

```text
 1  s = input("Text: ")
 2  r = ""
 3  for ch in s:
 4      if ch.lower() in "aeiou":
 5          r = r + "*"
 6      else:
 7          r = r + ch
 8  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | r = "" | 2: `r = ""` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | ch.lower() in "aeiou"? | 4: `if ch.lower() in "aeiou":` |
| 8 | r = r + "*" | 5: `r = r + "*"` |
| 9 | r = r + ch | 7: `r = r + ch` |
| 10 | Print r | 8: `print(r)` |

*The screen for "Strings are fun":*

```text
Text: Strings are fun
Str*ngs *r* f*n
```

**Answer.** The decision tests the small-letter form of each character, so capital vowels are caught too; the new string `r` is built up one character at a time, because the old one cannot be changed.

*Other inputs:* "AEIOU xyz" → `***** xyz`.

## Q8: how many times a character appears {#q8}

*Q8 [3].* Write a program that reads a string and a character, and prints how many times the character appears in the string, without using `count()`.

![Flowchart of Q8: how many times a character appears: the path of "banana", "a" in orange](../../assets/images/ch12/c12-web-q8-path.png){ width="480" }

*The orange path is the run with the input "banana", "a".*

```text
 1  s = input("Text: ")
 2  c = input("Character: ")
 3  n = 0
 4  for ch in s:
 5      if ch == c:
 6          n = n + 1
 7  print(c, "appears", n, "times")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s, c | 1: `s = input("Text: ")`; 2: `c = input("Character: ")` |
| 3 | n = 0 | 3: `n = 0` |
| 4 | Take the items of s | 4: `for ch in s:` |
| 5 | An item left? | 4: `for ch in s:` |
| 6 | ch = the next item | 4: `for ch in s:` |
| 7 | ch == c? | 5: `if ch == c:` |
| 8 | n = n + 1 | 6: `n = n + 1` |
| 9 | Print c, "appears", n, "times" | 7: `print(c, "appears", n, "times")` |

*The screen for "banana", "a":*

```text
Text: banana
Character: a
a appears 3 times
```

**Answer.** Pattern 1, count while you go: `n` starts at 0 before the loop and goes up by 1 each time the decision says Yes. `s.count(c)` gives the same number.

*Other inputs:* "shirts", "z" → `z appears 0 times`.

## Q9: capitals, small letters, digits and words {#q9}

*Q9 [4].* Write a program that reads a sentence and prints the number of capital letters, small letters, digits and words in it (words are separated by single spaces). Show the output for the sentence `My 2 Cats Sleep`.

![Flowchart of Q9: capitals, small letters, digits and words: the path of "My 2 Cats Sleep" in orange](../../assets/images/ch12/c12-web-q9-path.png){ width="480" }

*The orange path is the run with the input "My 2 Cats Sleep".*

```text
 1  s = input("Sentence: ").strip()
 2  caps = smalls = digits = 0
 3  for ch in s:
 4      if ch.isupper():
 5          caps = caps + 1
 6      elif ch.islower():
 7          smalls = smalls + 1
 8      elif ch.isdigit():
 9          digits = digits + 1
10  words = s.count(" ") + 1
11  print("Capitals:", caps)
12  print("Small letters:", smalls)
13  print("Digits:", digits)
14  print("Words:", words)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ").strip()` |
| 3 | s = s.strip() caps = smalls = digits = 0 | 1: `s = input("Sentence: ").strip()`; 2: `caps = smalls = digits = 0` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | ch.isupper()? | 4: `if ch.isupper():` |
| 8 | caps = caps + 1 | 5: `caps = caps + 1` |
| 9 | ch.islower()? | 6: `elif ch.islower():` |
| 10 | smalls = smalls + 1 | 7: `smalls = smalls + 1` |
| 11 | ch.isdigit()? | 8: `elif ch.isdigit():` |
| 12 | digits = digits + 1 | 9: `digits = digits + 1` |
| 13 | words = s.count(" ") + 1 | 10: `words = s.count(" ") + 1` |
| 14 | Print "Capitals:", caps | 11: `print("Capitals:", caps)` |
| 15 | Print "Small letters:", smalls | 12: `print("Small letters:", smalls)` |
| 16 | Print "Digits:", digits | 13: `print("Digits:", digits)` |
| 17 | Print "Words:", words | 14: `print("Words:", words)` |

*The screen for "My 2 Cats Sleep":*

```text
Sentence: My 2 Cats Sleep
Capitals: 3
Small letters: 8
Digits: 1
Words: 4
```

**Answer.** Line 1 is drawn as two boxes: the input box, then `s = s.strip()`, which makes the new string without spaces at the ends. A space takes the No arrow of all three decisions: it is not counted. The words are the spaces plus 1, counted once after the loop.

*Other inputs:* "ABC def 12" → `Capitals: 3` / `Small letters: 3` / `Digits: 2` / `Words: 3`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
