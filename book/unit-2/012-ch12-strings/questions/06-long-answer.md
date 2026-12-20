# Chapter 12: Strings: Long-answer questions (10)

*Chapter 12 · Questions (online). Three or four marks each. Each program was run. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Explain indexing and slicing of strings, with examples for `s = "SUNFLOWER"`. [4] *(M · 12.2, 12.6)*

**Answer.** **Indexing** gives one character by its position: forward from 0, backward from −1. **Slicing** gives a part, `s[start:stop:step]`, from the start up to the stop, the stop left out. With `s = "SUNFLOWER"`:

| Expression | Gives |
|---|---|
| `s[0]` | `'S'` |
| `s[-1]` | `'R'` |
| `s[3:7]` | `'FLOW'` |
| `s[:3]` | `'SUN'` |
| `s[-5:]` | `'LOWER'` |
| `s[::2]` | `'SNLWR'` |
| `s[::-1]` | `'REWOLFNUS'` |

**Q2.** Explain, with an example of each, the four string operations of the syllabus: concatenation, repetition, membership and slicing. [4] *(E · 12.5, 12.6)*

**Answer.** Concatenation joins strings with `+`; repetition repeats a string with `*` and a whole number; membership tests for a substring with `in` and `not in`; slicing cuts out a part. With `a = "Ice"` and `b = "cream"`:

| Expression | Gives |
|---|---|
| `a + b` | `'Icecream'` |
| `a + " " + b` | `'Ice cream'` |
| `a * 2` | `'IceIce'` |
| `"cream" in b` | `True` |
| `"Cream" in b` | `False` |
| `b[1:4]` | `'rea'` |

**Q3.** Explain with examples six string methods: two that change case, two that search, two that test. [4] *(E · 12.8)*

**Answer.** Case: `upper()`, `title()`. Search: `find()` (the first position, or −1), `count()`. Test (`True`/`False`): `isalpha()`, `islower()`. With `s = "pani puri"`:

| Expression | Gives |
|---|---|
| `s.upper()` | `'PANI PURI'` |
| `s.title()` | `'Pani Puri'` |
| `s.find("p")` | `0` |
| `s.count("p")` | `2` |
| `s.isalpha()` | `False` |
| `s.islower()` | `True` |

**Q4.** Write a program that reads a word and prints whether it begins and ends with the same letter, ignoring capitals. Show two runs. [3] *(M · 12.2, 12.8)*

**Answer.**

```python
w = input("Word: ").lower()
if w[0] == w[-1]:
    print("Same first and last letter")
else:
    print("Different")
```

*A run:*

```text
Word: Kanak
Same first and last letter
```

*A run:*

```text
Word: Delhi
Different
```

*How it works:* `lower()` makes `"K"` and `"k"` equal; `w[0]` is the first letter and `w[-1]` the last.

**Q5.** Write a program that reads a string and prints it with the first and last characters swapped. [3] *(M · 12.6)*

**Answer.**

```python
s = input("Text: ")
if len(s) < 2:
    print(s)
else:
    print(s[-1] + s[1:-1] + s[0])
```

*A run:*

```text
Text: python
nythop
```

*How it works:* A string cannot be changed, so a new one is built: the last character, the middle `s[1:-1]`, the first. A string of fewer than two characters is printed as it is.

**Q6.** Write a program that reads a sentence and prints the longest word in it (words separated by single spaces), without `split()`. [4] *(H · 12.7)*

**Answer.**

```python
s = input("Sentence: ") + " "
word = ""
longest = ""
for ch in s:
    if ch == " ":
        if len(word) > len(longest):
            longest = word
        word = ""
    else:
        word = word + ch
print("Longest:", longest)
```

*A run:*

```text
Sentence: We sell cotton shirts
Longest: cotton
```

*How it works:* A space is added at the end so the last word is also checked. `word` collects letters; at each space it is compared with the longest so far and then emptied.

**Q7.** Write a program that reads a string and prints each character with its position, but only for the vowels. [3] *(E · 12.7)*

**Answer.**

```python
s = input("Text: ")
for i in range(len(s)):
    if s[i].lower() in "aeiou":
        print(i, s[i])
```

*A run:*

```text
Text: Ooty hills
0 O
1 o
6 i
```

*How it works:* The position is needed, so the loop runs over `range(len(s))`.

**Q8.** Write a program that reads a product code and checks it: 14 characters, the first three capital letters, a hyphen at position 3, and the last four digits. Print each rule that is broken, or "Valid". [4] *(H · 12.6, 12.8)*

**Answer.**

```python
c = input("Code: ").strip()
ok = True
if len(c) != 14:
    print("Not 14 characters")
    ok = False
if not (c[:3].isalpha() and c[:3].isupper()):
    print("The first three are not capitals")
    ok = False
if c[3:4] != "-":
    print("No hyphen at position 3")
    ok = False
if not c[-4:].isdigit():
    print("The last four are not digits")
    ok = False
if ok:
    print("Valid")
```

*A run:*

```text
Code: KUR-GRN-L-0899
Valid
```

*A run:*

```text
Code: kur-grn-0899
Not 14 characters
The first three are not capitals
```

*How it works:* Every rule is checked, so a code that breaks two rules shows both; `ok` remembers whether any rule was broken. `c[3:4]`, a slice, is used instead of `c[3]`, so a code shorter than four characters gives no `IndexError`.

**Q9.** Write a program that reads a string and prints a new string in which every character appears twice: `"ab"` gives `"aabb"`. [2] *(E · 12.7)*

**Answer.**

```python
s = input("Text: ")
r = ""
for ch in s:
    r = r + ch * 2
print(r)
```

*A run:*

```text
Text: Goa
GGooaa
```

*How it works:* `ch * 2` repeats each character; the new string is built up in `r`.

**Q10.** Write a program that reads a string and counts how many times each of the letters a, e, i, o, u appears (capital or small), printing only those that appear. [4] *(M · 12.8)*

**Answer.**

```python
s = input("Text: ").lower()
for v in "aeiou":
    n = s.count(v)
    if n > 0:
        print(v, n)
```

*A run:*

```text
Text: Amritsar Golden Temple
a 2
e 3
i 1
o 1
```

*How it works:* The loop runs over the five vowels, not over the text; `count()` counts each one in the small-letter copy.

