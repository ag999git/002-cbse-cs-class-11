# Challenge: strings

*Chapter 12 · sections 12.1 and 12.9. Two harder programs: a secret code made with `ord()` and `chr()`, and the longest run of consonants.*

## The secret code

To hide a message, move every letter k places along the alphabet: with k = 3, A becomes D, B becomes E, and X, Y, Z go round to A, B, C. To read it, move back: k = −3.

**How the program moves a capital.** `ord(ch) - 65` is the letter's place in the alphabet (A is 0, Z is 25). Add k; `% 26` brings a place past 25 back to the start (and a negative one up from the end); `+ 65` and `chr()` turn the place back into a letter. Small letters do the same with 97, the code of `"a"`.

### The secret code: shift every letter {#secret}

*Challenge.* Read a message and a shift k; print the message with every letter moved k places along the alphabet (after Z comes A again); other characters stay as they are.

![Flowchart of The secret code: shift every letter: the path of "Meet at 5", "3" in orange](../../assets/images/ch12/c12-web-secret-path.png){ width="480" }

*The orange path is the run with the input "Meet at 5", "3".*

```text
 1  s = input("Message: ")
 2  k = int(input("Shift: "))
 3  r = ""
 4  for ch in s:
 5      if ch.isupper():
 6          r = r + chr((ord(ch) - 65 + k) % 26 + 65)
 7      elif ch.islower():
 8          r = r + chr((ord(ch) - 97 + k) % 26 + 97)
 9      else:
10          r = r + ch
11  print(r)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s, k | 1: `s = input("Message: ")`; 2: `k = int(input("Shift: "))` |
| 3 | r = "" | 3: `r = ""` |
| 4 | Take the items of s | 4: `for ch in s:` |
| 5 | An item left? | 4: `for ch in s:` |
| 6 | ch = the next item | 4: `for ch in s:` |
| 7 | ch.isupper()? | 5: `if ch.isupper():` |
| 8 | r = r + chr((ord(ch) - 65 + k) % 26 + 65) | 6: `r = r + chr((ord(ch) - 65 + k) % 26 + 65)` |
| 9 | ch.islower()? | 7: `elif ch.islower():` |
| 10 | r = r + chr((ord(ch) - 97 + k) % 26 + 97) | 8: `r = r + chr((ord(ch) - 97 + k) % 26 + 97)` |
| 11 | r = r + ch | 10: `r = r + ch` |
| 12 | Print r | 11: `print(r)` |

*The screen for "Meet at 5", "3":*

```text
Message: Meet at 5
Shift: 3
Phhw dw 5
```

**Answer.** The first run hides the message; the second, with −3, reads it again.

*Other inputs:* "Phhw dw 5", "-3" → `Meet at 5`; "xyz XYZ", "2" → `zab ZAB`.

## The longest run of consonants

### The longest run of consonants {#consonants}

*Challenge.* Read a word and print the length of its longest run of consonants (letters that are not vowels) one after another.

![Flowchart of The longest run of consonants: the path of "Strengths" in orange](../../assets/images/ch12/c12-web-consonants-path.png){ width="480" }

*The orange path is the run with the input "Strengths".*

```text
 1  s = input("Word: ").lower()
 2  best = 0
 3  run = 0
 4  for ch in s:
 5      if ch.isalpha() and ch not in "aeiou":
 6          run = run + 1
 7          if run > best:
 8              best = run
 9      else:
10          run = 0
11  print("Longest run of consonants:", best)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Word: ").lower()` |
| 3 | s = s.lower() best = 0 run = 0 | 1: `s = input("Word: ").lower()`; 2: `best = 0`; 3: `run = 0` |
| 4 | Take the items of s | 4: `for ch in s:` |
| 5 | An item left? | 4: `for ch in s:` |
| 6 | ch = the next item | 4: `for ch in s:` |
| 7 | ch.isalpha() and ch not in "aeiou"? | 5: `if ch.isalpha() and ch not in "aeiou":` |
| 8 | run = run + 1 | 6: `run = run + 1` |
| 9 | run > best? | 7: `if run > best:` |
| 10 | best = run | 8: `best = run` |
| 11 | run = 0 | 10: `run = 0` |
| 12 | Print "Longest run of consonants:", best | 11: `print("Longest run of consonants:", best)` |

*The screen for "Strengths":*

```text
Word: Strengths
Longest run of consonants: 5
```

**Answer.** `run` counts the consonants in the current run and goes back to 0 at a vowel or any other character; `best` keeps the largest `run` seen so far. In "strengths", "str" is a run of 3 and "ngths" of 5.

*Other inputs:* "aeiou" → `Longest run of consonants: 0`; "rhythm" → `Longest run of consonants: 6`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
