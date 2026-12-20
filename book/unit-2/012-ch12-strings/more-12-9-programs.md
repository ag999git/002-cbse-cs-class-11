# Online for 12.9: programs with strings

*Chapter 12 · section 12.9. The flowchart of every program of the section, nine more programs, and NCERT's five programming problems answered.*

| Program | Where |
|---|---|
| [Transform each character (12.9, `transform.py`)](#transform) | book |
| [Count each kind of character (12.9, `stats.py`)](#stats) | book |
| [Vowels and consonants (12.9, `vowels.py`)](#vowels) | book |
| [Count the words (12.9, `words.py`)](#words) | book |
| [Reverse a string with a loop (12.9, `reverse.py`)](#reverse) | book |
| [Reverse by negative positions, Way 2 (12.9, `reverse2.py`)](#reverse2) | book |
| [Palindrome by a slice (12.9, `palindrome1.py`)](#palindrome1) | book |
| [Palindrome by two positions (12.9, `palindrome2.py`)](#palindrome2) | book |
| [The order form (12.9, `order.py`)](#order) | book |
| [Count the vowels in each word](#word-vowels) | online |
| [Every position where a character occurs](#positions-of) | online |
| [Double each character](#double) | online |
| [Capitals at every other position](#alternate) | online |
| [Does the number contain a 0?](#has-zero) | online |
| [Hide a phone number but its last four digits](#mask) | online |
| [Pick out a 6-digit PIN code](#pin) | online |
| [Count a substring with a `find()` loop](#find-count) | online |
| [NCERT problem 1: count the characters of lines of text](#ncert-1) | NCERT problem 1 |

## Flowcharts: every program of this section

The first input of each is the one printed in the book. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Transform each character (12.9, `transform.py`) {#transform}

*In the book: section 12.9.* Read a string. Make a new string in which every capital becomes small, every small letter becomes a capital, every digit is replaced by that digit plus 1, and every other character by `#`.

![Flowchart of Transform each character (12.9, transform.py): the path of "Py3@Ok" in orange](../../assets/images/ch12/c12-web-transform-path.png){ width="480" }

*The orange path is the run with the input "Py3@Ok".*

```text
 1  t = input("Text: ")
 2  r = ""  # the new string, built up here
 3  for ch in t:
 4      if ch.isupper():
 5          r = r + ch.lower()
 6      elif ch.isalpha():
 7          r = r + ch.upper()
 8      elif ch.isdigit():
 9          r = r + str(int(ch) + 1)
10      else:
11          r = r + "#"
12  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input t | 1: `t = input("Text: ")` |
| 3 | r = "" | 2: `r = ""  # the new string, built up here` |
| 4 | Take the items of t | 3: `for ch in t:` |
| 5 | An item left? | 3: `for ch in t:` |
| 6 | ch = the next item | 3: `for ch in t:` |
| 7 | ch.isupper()? | 4: `if ch.isupper():` |
| 8 | r = r + ch.lower() | 5: `r = r + ch.lower()` |
| 9 | ch.isalpha()? | 6: `elif ch.isalpha():` |
| 10 | r = r + ch.upper() | 7: `r = r + ch.upper()` |
| 11 | ch.isdigit()? | 8: `elif ch.isdigit():` |
| 12 | r = r + str(int(ch) + 1) | 9: `r = r + str(int(ch) + 1)` |
| 13 | r = r + "#" | 11: `r = r + "#"` |
| 14 | Print r | 12: `print(r)` |

*The screen for "Py3@Ok":*

```text
Text: Py3@Ok
pY4#oK
```

**Answer.** The trace table of the book follows the same five runs round the loop. The digit 9 becomes `10`, two characters: `str(int(ch) + 1)`.

*Other inputs:* "a9 Z!" → `A10#z#`.

### Count each kind of character (12.9, `stats.py`) {#stats}

*In the book: section 12.9.* Read a line and count its capitals, small letters, digits, spaces and other characters.

![Flowchart of Count each kind of character (12.9, stats.py): the path of "Riya ordered 2 shirts, size M." in orange](../../assets/images/ch12/c12-web-stats-path.png){ width="480" }

*The orange path is the run with the input "Riya ordered 2 shirts, size M.".*

```text
 1  line = input("Line: ")
 2  caps = smalls = digits = spaces = others = 0
 3  for ch in line:
 4      if ch.isupper():
 5          caps = caps + 1
 6      elif ch.islower():
 7          smalls = smalls + 1
 8      elif ch.isdigit():
 9          digits = digits + 1
10      elif ch.isspace():
11          spaces = spaces + 1
12      else:
13          others = others + 1
14  print("Capitals:", caps, "Small:", smalls)
15  print("Digits:", digits, "Spaces:", spaces)
16  print("Others:", others)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Line: ")` |
| 3 | caps = smalls = digits = spaces = others = 0 | 2: `caps = smalls = digits = spaces = others = 0` |
| 4 | Take the items of line | 3: `for ch in line:` |
| 5 | An item left? | 3: `for ch in line:` |
| 6 | ch = the next item | 3: `for ch in line:` |
| 7 | ch.isupper()? | 4: `if ch.isupper():` |
| 8 | caps = caps + 1 | 5: `caps = caps + 1` |
| 9 | ch.islower()? | 6: `elif ch.islower():` |
| 10 | smalls = smalls + 1 | 7: `smalls = smalls + 1` |
| 11 | ch.isdigit()? | 8: `elif ch.isdigit():` |
| 12 | digits = digits + 1 | 9: `digits = digits + 1` |
| 13 | ch.isspace()? | 10: `elif ch.isspace():` |
| 14 | spaces = spaces + 1 | 11: `spaces = spaces + 1` |
| 15 | others = others + 1 | 13: `others = others + 1` |
| 16 | Print "Capitals:", caps, "Small:", smalls | 14: `print("Capitals:", caps, "Small:", smalls)` |
| 17 | Print "Digits:", digits, "Spaces:", spaces | 15: `print("Digits:", digits, "Spaces:", spaces)` |
| 18 | Print "Others:", others | 16: `print("Others:", others)` |

*The screen for "Riya ordered 2 shirts, size M.":*

```text
Line: Riya ordered 2 shirts, size M.
Capitals: 2 Small: 20
Digits: 1 Spaces: 5
Others: 2
```

**Answer.** Every character takes exactly one branch, so the five counts add up to the length of the line.

*Other inputs:* "Size 42, 2 shirts!" → `Capitals: 1 Small: 9` / `Digits: 3 Spaces: 3` / `Others: 2`.

### Vowels and consonants (12.9, `vowels.py`) {#vowels}

*In the book: section 12.9.* Read a string and count its vowels and consonants (capital or small).

![Flowchart of Vowels and consonants (12.9, vowels.py): the path of "Riya Sharma" in orange](../../assets/images/ch12/c12-web-vowels-path.png){ width="480" }

*The orange path is the run with the input "Riya Sharma".*

```text
 1  s = input("Text: ")
 2  vowels = consonants = 0
 3  for ch in s.lower():
 4      if ch in "aeiou":
 5          vowels = vowels + 1
 6      elif ch.isalpha():
 7          consonants = consonants + 1
 8  print("Vowels:", vowels)
 9  print("Consonants:", consonants)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | vowels = consonants = 0 | 2: `vowels = consonants = 0` |
| 4 | Take the items of s.lower() | 3: `for ch in s.lower():` |
| 5 | An item left? | 3: `for ch in s.lower():` |
| 6 | ch = the next item | 3: `for ch in s.lower():` |
| 7 | ch in "aeiou"? | 4: `if ch in "aeiou":` |
| 8 | vowels = vowels + 1 | 5: `vowels = vowels + 1` |
| 9 | ch.isalpha()? | 6: `elif ch.isalpha():` |
| 10 | consonants = consonants + 1 | 7: `consonants = consonants + 1` |
| 11 | Print "Vowels:", vowels | 8: `print("Vowels:", vowels)` |
| 12 | Print "Consonants:", consonants | 9: `print("Consonants:", consonants)` |

*The screen for "Riya Sharma":*

```text
Text: Riya Sharma
Vowels: 4
Consonants: 6
```

**Answer.** The loop runs over `s.lower()`, a new string in small letters, so one test `ch in "aeiou"` catches both kinds; a digit or a space is neither vowel nor consonant (the `elif` asks `isalpha()`).

*Other inputs:* "AEIOU 123" → `Vowels: 5` / `Consonants: 0`.

### Count the words (12.9, `words.py`) {#words}

*In the book: section 12.9.* Read a sentence and count its words (single spaces between words).

![Flowchart of Count the words (12.9, words.py): the path of "Two blue shirts and one cap" in orange](../../assets/images/ch12/c12-web-words-path.png){ width="480" }

*The orange path is the run with the input "Two blue shirts and one cap".*

```text
 1  s = input("Sentence: ").strip()
 2  words = 0
 3  if s != "":
 4      words = s.count(" ") + 1
 5  print("Words:", words)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ").strip()` |
| 3 | s = s.strip() words = 0 | 1: `s = input("Sentence: ").strip()`; 2: `words = 0` |
| 4 | s ≠ ""? | 3: `if s != "":` |
| 5 | words = s.count(" ") + 1 | 4: `words = s.count(" ") + 1` |
| 6 | Print "Words:", words | 5: `print("Words:", words)` |

*The screen for "Two blue shirts and one cap":*

```text
Sentence: Two blue shirts and one cap
Words: 6
```

**Answer.** With only spaces, `strip()` leaves the empty string, the decision says No, and the count stays 0.

*Other inputs:* "   " → `Words: 0`; "Cap" → `Words: 1`.

### Reverse a string with a loop (12.9, `reverse.py`) {#reverse}

*In the book: section 12.9.* Read a string and make its reverse with a loop.

![Flowchart of Reverse a string with a loop (12.9, reverse.py): the path of "BLUE" in orange](../../assets/images/ch12/c12-web-reverse-path.png){ width="480" }

*The orange path is the run with the input "BLUE".*

```text
 1  s = input("Text: ")
 2  rev = ""
 3  for ch in s:
 4      rev = ch + rev
 5  print(rev)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | rev = "" | 2: `rev = ""` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | rev = ch + rev | 4: `rev = ch + rev` |
| 8 | Print rev | 5: `print(rev)` |

*The screen for "BLUE":*

```text
Text: BLUE
EULB
```

**Answer.** `rev = ch + rev` puts each new character **in front**: B, LB, ULB, EULB.

*Other inputs:* "Riya" → `ayiR`.

### Reverse by negative positions, Way 2 (12.9, `reverse2.py`) {#reverse2}

*In the book: section 12.9.* Read a string and print it backwards with a loop over its negative positions, without making a new string.

![Flowchart of Reverse by negative positions, Way 2 (12.9, reverse2.py): the path of "BLUE" in orange](../../assets/images/ch12/c12-web-reverse2-path.png){ width="480" }

*The orange path is the run with the input "BLUE".*

```text
 1  s = input("Text: ")
 2  for i in range(-1, -len(s) - 1, -1):
 3      print(s[i], end="")
 4  print()
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | i = -1 | 2: `for i in range(-1, -len(s) - 1, -1):` |
| 4 | i > -len(s) - 1? | 2: `for i in range(-1, -len(s) - 1, -1):` |
| 5 | Print s[i], no new line | 3: `print(s[i], end="")` |
| 6 | i = i − 1 | 2: `for i in range(-1, -len(s) - 1, -1):` |
| 7 | Print: end the line | 4: `print()` |

*The screen for "BLUE":*

```text
Text: BLUE
EULB
```

**Answer.** NCERT's way: `i` runs −1, −2, … down to `-len(s)`, and each character is printed as it is reached, with `end=""`; the last `print()` ends the line. Nothing new is built.

*Other inputs:* "Riya" → `ayiR`.

### Palindrome by a slice (12.9, `palindrome1.py`) {#palindrome1}

*In the book: section 12.9.* Read a word and say whether it is a palindrome (the same backwards), using a slice.

![Flowchart of Palindrome by a slice (12.9, palindrome1.py): the path of "Level" in orange](../../assets/images/ch12/c12-web-palindrome1-path.png){ width="480" }

*The orange path is the run with the input "Level".*

```text
 1  w = input("Word: ").lower()
 2  if w == w[::-1]:
 3      print(w, "is a palindrome")
 4  else:
 5      print(w, "is not a palindrome")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input w | 1: `w = input("Word: ").lower()` |
| 3 | w = w.lower() | 1: `w = input("Word: ").lower()` |
| 4 | w == w[::-1]? | 2: `if w == w[::-1]:` |
| 5 | Print w, "is a palindrome" | 3: `print(w, "is a palindrome")` |
| 6 | Print w, "is not a palindrome" | 5: `print(w, "is not a palindrome")` |

*The screen for "Level":*

```text
Word: Level
level is a palindrome
```

**Answer.** `w[::-1]` is the reverse; `lower()` first, so that "Level" counts.

*Other inputs:* "Shirt" → `shirt is not a palindrome`.

### Palindrome by two positions (12.9, `palindrome2.py`) {#palindrome2}

*In the book: section 12.9.* The same, comparing the first and last characters, then the next pair inwards, with two positions.

![Flowchart of Palindrome by two positions (12.9, palindrome2.py): the path of "madam" in orange](../../assets/images/ch12/c12-web-palindrome2-path.png){ width="480" }

*The orange path is the run with the input "madam".*

```text
 1  w = input("Word: ").lower()
 2  i = 0
 3  j = len(w) - 1
 4  same = True
 5  while i < j:
 6      if w[i] != w[j]:
 7          same = False
 8          break
 9      i = i + 1
10      j = j - 1
11  if same:
12      print(w, "is a palindrome")
13  else:
14      print(w, "is not a palindrome")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input w | 1: `w = input("Word: ").lower()` |
| 3 | w = w.lower() i = 0 j = len(w) - 1 | 1: `w = input("Word: ").lower()`; 2: `i = 0`; 3: `j = len(w) - 1` |
| 4 | same = True | 4: `same = True` |
| 5 | i < j? | 5: `while i < j:` |
| 6 | w[i] ≠ w[j]? | 6: `if w[i] != w[j]:` |
| 7 | same = False | 7: `same = False` |
| 8 | i = i + 1 j = j - 1 | 9: `i = i + 1`; 10: `j = j - 1` |
| 9 | same? | 11: `if same:` |
| 10 | Print w, "is a palindrome" | 12: `print(w, "is a palindrome")` |
| 11 | Print w, "is not a palindrome" | 14: `print(w, "is not a palindrome")` |

*The screen for "madam":*

```text
Word: madam
madam is a palindrome
```

**Answer.** The loop stops at the first pair that differs (`break`), or when `i` and `j` meet in the middle.

*Other inputs:* "shirt" → `shirt is not a palindrome`; "noon" → `noon is a palindrome`.

### The order form (12.9, `order.py`) {#order}

*In the book: section 12.9.* The order form: read a name, a phone number (until it has exactly 10 digits), a coupon and a product code; tidy and check each, and print the order.

![Flowchart of The order form (12.9, order.py): the path of "  riya sharma ", "98765 4321", "98765 43210", " save10", "TSH-BLU-M-0499" in orange](../../assets/images/ch12/c12-web-order-path.png){ width="480" }

*The orange path is the run with the input "  riya sharma ", "98765 4321", "98765 43210", " save10", "TSH-BLU-M-0499".*

```text
 1  name = input("Name: ").strip().title()
 2  while True:
 3      phone = input("Phone: ").replace(" ", "")
 4      if phone.isdigit() and len(phone) == 10:
 5          break
 6      print("Please type 10 digits")
 7  coupon = input("Coupon: ").strip().upper()
 8  code = input("Product code: ").strip()
 9  print("Name:", name)
10  print("Phone:", phone)
11  if coupon.startswith("SAVE"):
12      print("Coupon accepted:", coupon)
13  else:
14      print("Coupon not valid")
15  print("Item:", code[:3], "Colour:", code[4:7])
16  print("Size:", code[8], "Price:", int(code[-4:]))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input name | 1: `name = input("Name: ").strip().title()` |
| 3 | name = name.strip().title() | 1: `name = input("Name: ").strip().title()` |
| 4 | Input phone | 3: `phone = input("Phone: ").replace(" ", "")` |
| 5 | phone = phone.replace(" ", "") | 3: `phone = input("Phone: ").replace(" ", "")` |
| 6 | phone.isdigit() and len(phone) == 10? | 4: `if phone.isdigit() and len(phone) == 10:` |
| 7 | Print "Please type 10 digits" | 6: `print("Please type 10 digits")` |
| 8 | Input coupon | 7: `coupon = input("Coupon: ").strip().upper()` |
| 9 | coupon = coupon.strip().upper() | 7: `coupon = input("Coupon: ").strip().upper()` |
| 10 | Input code | 8: `code = input("Product code: ").strip()` |
| 11 | code = code.strip() | 8: `code = input("Product code: ").strip()` |
| 12 | Print "Name:", name | 9: `print("Name:", name)` |
| 13 | Print "Phone:", phone | 10: `print("Phone:", phone)` |
| 14 | coupon.startswith("SAVE")? | 11: `if coupon.startswith("SAVE"):` |
| 15 | Print "Coupon accepted:", coupon | 12: `print("Coupon accepted:", coupon)` |
| 16 | Print "Coupon not valid" | 14: `print("Coupon not valid")` |
| 17 | Print "Item:", code[:3], "Colour:", code[4:7] | 15: `print("Item:", code[:3], "Colour:", code[4:7])` |
| 18 | Print "Size:", code[8], "Price:", int(code[-4:]) | 16: `print("Size:", code[8], "Price:", int(code[-4:]))` |
| – | The arrow back to box 4 (no box: there is no test) | 2: `while True:` |

*The screen for "  riya sharma ", "98765 4321", "98765 43210", " save10", "TSH-BLU-M-0499":*

```text
Name:   riya sharma 
Phone: 98765 4321
Please type 10 digits
Phone: 98765 43210
Coupon:  save10
Product code: TSH-BLU-M-0499
Name: Riya Sharma
Phone: 9876543210
Coupon accepted: SAVE10
Item: TSH Colour: BLU
Size: M Price: 499
```

**Answer.** The arrow back (`while True`) has no box: the only way out is the `break` when the phone has 10 digits.

*Other inputs:* "Aman", "12345 67890", "FLAT20", "JNS-BLK-L-1299" → `Name: Aman` / `Phone: 1234567890` / `Coupon not valid` / `Item: JNS Colour: BLK` / `Size: L Price: 1299`.

#### The trace of `palindrome2.py`: `"madam"` and `"model"`

The tables of section 12.9: each row is one test of the loop, made by running it.

For `"madam"`:

| `i` | `j` | `w[i]` | `w[j]` | Equal? | What happens |
|:-:|:-:|:-:|:-:|:-:|---|
| 0 | 4 | `"m"` | `"m"` | Yes | Move: `i` to 1, `j` to 3 |
| 1 | 3 | `"a"` | `"a"` | Yes | Move: `i` to 2, `j` to 2 |
| 2 | 2 |  |  |  | `2 < 2` is `False`: the loop ends |

For `"model"`:

| `i` | `j` | `w[i]` | `w[j]` | Equal? | What happens |
|:-:|:-:|:-:|:-:|:-:|---|
| 0 | 4 | `"m"` | `"l"` | No | `same = False`; `break` |

For `"madam"` the loop ends when `i` and `j` meet at 2, the middle letter, with `same` still `True`; for `"model"` the first pair already differs, and `break` ends the loop at once.

## Practice: Nine more programs

Eight are here; the ninth, the longest run of consonants, is on the [Challenge page](challenge-strings.md). Each uses only what Chapters 6 to 12 teach.

### Count the vowels in each word {#word-vowels}

*Online.* Read a sentence and print each word with the number of vowels in it, without `split()`.

![Flowchart of Count the vowels in each word: the path of "Two blue shirts" in orange](../../assets/images/ch12/c12-web-word-vowels-path.png){ width="480" }

*The orange path is the run with the input "Two blue shirts".*

```text
 1  s = input("Sentence: ")
 2  s = s + " "
 3  word = ""
 4  n = 0
 5  for ch in s:
 6      if ch == " ":
 7          if word != "":
 8              print(word, n)
 9          word = ""
10          n = 0
11      else:
12          word = word + ch
13          if ch.lower() in "aeiou":
14              n = n + 1
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ")` |
| 3 | s = s + " " word = "" n = 0 | 2: `s = s + " "`; 3: `word = ""`; 4: `n = 0` |
| 4 | Take the items of s | 5: `for ch in s:` |
| 5 | An item left? | 5: `for ch in s:` |
| 6 | ch = the next item | 5: `for ch in s:` |
| 7 | ch == " "? | 6: `if ch == " ":` |
| 8 | word ≠ ""? | 7: `if word != "":` |
| 9 | Print word, n | 8: `print(word, n)` |
| 10 | word = "" n = 0 | 9: `word = ""`; 10: `n = 0` |
| 11 | word = word + ch | 12: `word = word + ch` |
| 12 | ch.lower() in "aeiou"? | 13: `if ch.lower() in "aeiou":` |
| 13 | n = n + 1 | 14: `n = n + 1` |

*The screen for "Two blue shirts":*

```text
Sentence: Two blue shirts
Two 1
blue 2
shirts 1
```

**Answer.** A space is added at the end, so the last word also meets a space. `word` collects the letters of the word and `n` counts its vowels; at each space the word is printed (if it is not empty, as after two spaces in a row) and both start again.

*Other inputs:* "Sky  is  blue" → `Sky 0` / `is 1` / `blue 2`.

### Every position where a character occurs {#positions-of}

*Online.* Read a string and a character; print every position where the character occurs, or say that it is not there.

![Flowchart of Every position where a character occurs: the path of "banana", "a" in orange](../../assets/images/ch12/c12-web-positions-of-path.png){ width="480" }

*The orange path is the run with the input "banana", "a".*

```text
 1  s = input("Text: ")
 2  c = input("Character: ")
 3  found = False
 4  for i in range(len(s)):
 5      if s[i] == c:
 6          print(c, "at position", i)
 7          found = True
 8  if not found:
 9      print(c, "is not in the text")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s, c | 1: `s = input("Text: ")`; 2: `c = input("Character: ")` |
| 3 | found = False | 3: `found = False` |
| 4 | i = 0 | 4: `for i in range(len(s)):` |
| 5 | i < len(s)? | 4: `for i in range(len(s)):` |
| 6 | s[i] == c? | 5: `if s[i] == c:` |
| 7 | Print c, "at position", i | 6: `print(c, "at position", i)` |
| 8 | found = True | 7: `found = True` |
| 9 | i = i + 1 | 4: `for i in range(len(s)):` |
| 10 | not found? | 8: `if not found:` |
| 11 | Print c, "is not in the text" | 9: `print(c, "is not in the text")` |

*The screen for "banana", "a":*

```text
Text: banana
Character: a
a at position 1
a at position 3
a at position 5
```

**Answer.** `found` remembers whether the character was met at least once; the last decision uses it after the loop.

*Other inputs:* "banana", "z" → `z is not in the text`.

### Double each character {#double}

*Online.* Read a string and print it with every character doubled (`"Hi"` becomes `"HHii"`).

![Flowchart of Double each character: the path of "Hi5!" in orange](../../assets/images/ch12/c12-web-double-path.png){ width="480" }

*The orange path is the run with the input "Hi5!".*

```text
 1  s = input("Text: ")
 2  r = ""
 3  for ch in s:
 4      r = r + ch * 2
 5  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Text: ")` |
| 3 | r = "" | 2: `r = ""` |
| 4 | Take the items of s | 3: `for ch in s:` |
| 5 | An item left? | 3: `for ch in s:` |
| 6 | ch = the next item | 3: `for ch in s:` |
| 7 | r = r + ch × 2 | 4: `r = r + ch * 2` |
| 8 | Print r | 5: `print(r)` |

*The screen for "Hi5!":*

```text
Text: Hi5!
HHii55!!
```

**Answer.** `ch * 2` repeats one character. With the empty string the loop body never runs and an empty line is printed.

*Other inputs:* "" → nothing printed.

### Capitals at every other position {#alternate}

*Online.* Read a word and print it with the characters at odd positions (1, 3, 5 …) made capitals.

![Flowchart of Capitals at every other position: the path of "fashion" in orange](../../assets/images/ch12/c12-web-alternate-path.png){ width="480" }

*The orange path is the run with the input "fashion".*

```text
 1  s = input("Word: ")
 2  r = ""
 3  for i in range(len(s)):
 4      if i % 2 == 1:
 5          r = r + s[i].upper()
 6      else:
 7          r = r + s[i]
 8  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Word: ")` |
| 3 | r = "" | 2: `r = ""` |
| 4 | i = 0 | 3: `for i in range(len(s)):` |
| 5 | i < len(s)? | 3: `for i in range(len(s)):` |
| 6 | i % 2 == 1? | 4: `if i % 2 == 1:` |
| 7 | r = r + s[i].upper() | 5: `r = r + s[i].upper()` |
| 8 | r = r + s[i] | 7: `r = r + s[i]` |
| 9 | i = i + 1 | 3: `for i in range(len(s)):` |
| 10 | Print r | 8: `print(r)` |

*The screen for "fashion":*

```text
Word: fashion
fAsHiOn
```

**Answer.** `i % 2 == 1` is True at the odd positions 1, 3, 5 …

*Other inputs:* "ab" → `aB`.

### Does the number contain a 0? {#has-zero}

*Online.* Read a whole number and say whether it contains the digit 0.

![Flowchart of Does the number contain a 0?: the path of "2026" in orange](../../assets/images/ch12/c12-web-has-zero-path.png){ width="480" }

*The orange path is the run with the input "2026".*

```text
 1  n = int(input("Number: "))
 2  if "0" in str(n):
 3      print(n, "contains a 0")
 4  else:
 5      print(n, "has no 0")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Number: "))` |
| 3 | "0" in str(n)? | 2: `if "0" in str(n):` |
| 4 | Print n, "contains a 0" | 3: `print(n, "contains a 0")` |
| 5 | Print n, "has no 0" | 5: `print(n, "has no 0")` |

*The screen for "2026":*

```text
Number: 2026
2026 contains a 0
```

**Answer.** `str(n)` turns the number into a string, so that `in` can look for the character `"0"`. (`0 in n` would be an error: `in` needs strings.)

*Other inputs:* "1999" → `1999 has no 0`.

### Hide a phone number but its last four digits {#mask}

*Online.* Read a phone number; if it has exactly 10 digits, print it with all but the last four digits hidden as `*`.

![Flowchart of Hide a phone number but its last four digits: the path of "9876543210" in orange](../../assets/images/ch12/c12-web-mask-path.png){ width="480" }

*The orange path is the run with the input "9876543210".*

```text
 1  p = input("Phone: ")
 2  if len(p) == 10 and p.isdigit():
 3      print("*" * 6 + p[-4:])
 4  else:
 5      print("Not a 10-digit number")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input p | 1: `p = input("Phone: ")` |
| 3 | len(p) == 10 and p.isdigit()? | 2: `if len(p) == 10 and p.isdigit():` |
| 4 | Print "*" × 6 + p[-4:] | 3: `print("*" * 6 + p[-4:])` |
| 5 | Print "Not a 10-digit number" | 5: `print("Not a 10-digit number")` |

*The screen for "9876543210":*

```text
Phone: 9876543210
******3210
```

**Answer.** No loop: `p[-4:]` is the last four digits and `"*" * 6` the six stars before them. A number with a space or of the wrong length takes the No arrow.

*Other inputs:* "98765" → `Not a 10-digit number`; "98765 43210" → `Not a 10-digit number`.

### Pick out a 6-digit PIN code {#pin}

*Online.* Read an address and pick out its 6-digit PIN code (the first six digits in a row).

![Flowchart of Pick out a 6-digit PIN code: the path of "Flat 12, Sector 62, Noida 201301" in orange](../../assets/images/ch12/c12-web-pin-path.png){ width="480" }

*The orange path is the run with the input "Flat 12, Sector 62, Noida 201301".*

```text
 1  s = input("Address: ")
 2  pin = ""
 3  for i in range(len(s) - 5):
 4      part = s[i:i + 6]
 5      if part.isdigit():
 6          pin = part
 7          break
 8  if pin == "":
 9      print("No PIN code found")
10  else:
11      print("PIN code:", pin)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Address: ")` |
| 3 | pin = "" | 2: `pin = ""` |
| 4 | i = 0 | 3: `for i in range(len(s) - 5):` |
| 5 | i < len(s) - 5? | 3: `for i in range(len(s) - 5):` |
| 6 | part = s[i:i + 6] | 4: `part = s[i:i + 6]` |
| 7 | part.isdigit()? | 5: `if part.isdigit():` |
| 8 | pin = part | 6: `pin = part` |
| 9 | i = i + 1 | 3: `for i in range(len(s) - 5):` |
| 10 | pin == ""? | 8: `if pin == "":` |
| 11 | Print "No PIN code found" | 9: `print("No PIN code found")` |
| 12 | Print "PIN code:", pin | 11: `print("PIN code:", pin)` |

*The screen for "Flat 12, Sector 62, Noida 201301":*

```text
Address: Flat 12, Sector 62, Noida 201301
PIN code: 201301
```

**Answer.** The slice `s[i:i + 6]` is six characters long; the loop stops at the first slice of six digits (`break`). It goes only up to `len(s) - 6`, so the slice never runs past the end.

*Other inputs:* "Flat 12, Noida" → `No PIN code found`.

### Count a substring with a `find()` loop {#find-count}

*Online.* Read a text and a part to look for; count how often the part appears, using `find()` in a loop (not `count()`).

![Flowchart of Count a substring with a find() loop: the path of "banana", "an" in orange](../../assets/images/ch12/c12-web-find-count-path.png){ width="480" }

*The orange path is the run with the input "banana", "an".*

```text
 1  s = input("Text: ")
 2  sub = input("Look for: ")
 3  count = 0
 4  pos = s.find(sub)
 5  while pos != -1:
 6      count = count + 1
 7      pos = s.find(sub, pos + len(sub))
 8  print(sub, "appears", count, "times")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s, sub | 1: `s = input("Text: ")`; 2: `sub = input("Look for: ")` |
| 3 | count = 0 pos = s.find(sub) | 3: `count = 0`; 4: `pos = s.find(sub)` |
| 4 | pos ≠ -1? | 5: `while pos != -1:` |
| 5 | count = count + 1 pos = s.find(sub, pos + len(sub)) | 6: `count = count + 1`; 7: `pos = s.find(sub, pos + len(sub))` |
| 6 | Print sub, "appears", count, "times" | 8: `print(sub, "appears", count, "times")` |

*The screen for "banana", "an":*

```text
Text: banana
Look for: an
an appears 2 times
```

**Answer.** Each search starts **after** the last match (`pos + len(sub)`), so a match is never counted twice. For `"ana"` in `"banana"` this gives 1, as `count()` does: the second `"ana"` shares a letter with the first.

*Other inputs:* "banana", "ana" → `ana appears 1 times`; "banana", "x" → `x appears 0 times`.

## Practice: NCERT's five programming problems

NCERT asks for problems 2 to 5 to be written as **functions** of your own (`def`), which the CBSE syllabus leaves to Class XII. This book answers each as a program that reads its input; the working is the same. Four of them are printed in the book as questions, with their answers; their flowcharts are on the page of the flowcharts of the programs.

- **Problem 1** (count the characters of lines of text): below.
- **Problem 2** (title case: the first letter of each word a capital): the book's **Q16** ([flowchart](practice-flowcharts-of-the-programs.md#q16)); `s.title()` does it in one step.
- **Problem 3** (delete every copy of a character): the book's **Q17** ([flowchart](practice-flowcharts-of-the-programs.md#q17)); `s.replace(c, "")` does it in one step.
- **Problem 4** (the sum of the digits in a string): the book's **Q18** ([flowchart](practice-flowcharts-of-the-programs.md#q18)).
- **Problem 5** (a hyphen for every blank): the book's **Q19**, in two ways ([flowchart](practice-flowcharts-of-the-programs.md#q19)); `s.replace(" ", "-")` does it in one step.

### NCERT problem 1: count the characters of lines of text {#ncert-1}

*Ncert problem 1, our words.* Read lines of text until Enter is pressed on an empty line. Count all the characters (spaces included), the letters, the digits, the special symbols and the words (one space between words).

![Flowchart of NCERT problem 1: count the characters of lines of text: the path of "Riya ordered 2 shirts.", "Size M, price 499!", "" in orange](../../assets/images/ch12/c12-web-ncert-1-path.png){ width="480" }

*The orange path is the run with the input "Riya ordered 2 shirts.", "Size M, price 499!", "".*

```text
 1  chars = letters = digits = symbols = words = 0
 2  while True:
 3      line = input("Line (Enter to stop): ")
 4      if line == "":
 5          break
 6      chars = chars + len(line)
 7      words = words + line.count(" ") + 1
 8      for ch in line:
 9          if ch.isalpha():
10              letters = letters + 1
11          elif ch.isdigit():
12              digits = digits + 1
13          elif ch != " ":
14              symbols = symbols + 1
15  print("Characters:", chars, "Words:", words)
16  print("Letters:", letters, "Digits:", digits)
17  print("Special symbols:", symbols)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | chars = letters = digits = symbols = words = 0 | 1: `chars = letters = digits = symbols = words = 0` |
| 3 | Input line | 3: `line = input("Line (Enter to stop): ")` |
| 4 | line == ""? | 4: `if line == "":` |
| 5 | chars = chars + len(line) words = words + line.count(" ") + 1 | 6: `chars = chars + len(line)`; 7: `words = words + line.count(" ") + 1` |
| 6 | Take the items of line | 8: `for ch in line:` |
| 7 | An item left? | 8: `for ch in line:` |
| 8 | ch = the next item | 8: `for ch in line:` |
| 9 | ch.isalpha()? | 9: `if ch.isalpha():` |
| 10 | letters = letters + 1 | 10: `letters = letters + 1` |
| 11 | ch.isdigit()? | 11: `elif ch.isdigit():` |
| 12 | digits = digits + 1 | 12: `digits = digits + 1` |
| 13 | ch ≠ " "? | 13: `elif ch != " ":` |
| 14 | symbols = symbols + 1 | 14: `symbols = symbols + 1` |
| 15 | Print "Characters:", chars, "Words:", words | 15: `print("Characters:", chars, "Words:", words)` |
| 16 | Print "Letters:", letters, "Digits:", digits | 16: `print("Letters:", letters, "Digits:", digits)` |
| 17 | Print "Special symbols:", symbols | 17: `print("Special symbols:", symbols)` |
| – | The arrow back to box 3 (no box: there is no test) | 2: `while True:` |

*The screen for "Riya ordered 2 shirts.", "Size M, price 499!", "":*

```text
Line (Enter to stop): Riya ordered 2 shirts.
Line (Enter to stop): Size M, price 499!
Line (Enter to stop): 
Characters: 40 Words: 8
Letters: 27 Digits: 4
Special symbols: 3
```

**Answer.** The program asks again and again (`while True`) and stops when the line typed is empty. Each line adds its characters, and its spaces plus 1 to the words; the `for` loop inside sorts its characters. A special symbol is any character that is not a letter, a digit or a space.

*Other inputs:* "" → `Characters: 0 Words: 0` / `Letters: 0 Digits: 0` / `Special symbols: 0`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
