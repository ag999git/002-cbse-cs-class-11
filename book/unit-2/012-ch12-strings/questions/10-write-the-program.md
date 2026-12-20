# Chapter 12: Strings: Write the program (12)

*Chapter 12 · Questions (online). Three marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Each answer is one possible program; each was run, and the run is shown.

**Q1.** Read a string and print it with its first character a capital and the rest unchanged (not `capitalize()`, which makes the rest small). [3] *(E · 12.6)*

**Answer.**

```python
s = input("Text: ")
if s != "":
    s = s[0].upper() + s[1:]
print(s)
```

*A run:*

```text
Text: iPhone case
IPhone case
```

**Q2.** Read a string and print how many characters are neither letters nor digits. [3] *(E · 12.8)*

**Answer.**

```python
s = input("Text: ")
n = 0
for ch in s:
    if not ch.isalnum():
        n = n + 1
print("Others:", n)
```

*A run:*

```text
Text: Hi! Order #42, OK?
Others: 7
```

**Q3.** Read a string and a character, and print every position at which the character appears. [3] *(M · 12.7)*

**Answer.**

```python
s = input("Text: ")
c = input("Character: ")
for i in range(len(s)):
    if s[i] == c:
        print(i)
```

*A run:*

```text
Text: Mississippi
Character: s
2
3
5
6
```

**Q4.** Read a word and print it with its letters in alternating case, starting with a capital: `"mumbai"` gives `"MuMbAi"`. [3] *(M · 12.7)*

**Answer.**

```python
w = input("Word: ")
r = ""
for i in range(len(w)):
    if i % 2 == 0:
        r = r + w[i].upper()
    else:
        r = r + w[i].lower()
print(r)
```

*A run:*

```text
Word: mumbai
MuMbAi
```

**Q5.** Read a sentence and print the first letter of each word, as capitals (an abbreviation), without `split()`. [3] *(M · 12.7)*

**Answer.**

```python
s = input("Sentence: ").strip()
r = ""
for i in range(len(s)):
    if s[i] != " " and (i == 0 or s[i - 1] == " "):
        r = r + s[i].upper()
print(r)
```

*A run:*

```text
Sentence: indian space research organisation
ISRO
```

**Q6.** Read a string and remove every vowel from it. [3] *(E · 12.7)*

**Answer.**

```python
s = input("Text: ")
r = ""
for ch in s:
    if ch.lower() not in "aeiou":
        r = r + ch
print(r)
```

*A run:*

```text
Text: Hyderabad Biryani
Hydrbd Bryn
```

**Q7.** Read an email address and print the user name (before `@`) and the domain (after it); if there is no `@`, print "Not an email". [3] *(M · 12.8)*

**Answer.**

```python
e = input("Email: ").strip()
at = e.find("@")
if at == -1:
    print("Not an email")
else:
    print("User:", e[:at])
    print("Domain:", e[at + 1:])
```

*A run:*

```text
Email: meera.k@school.in
User: meera.k
Domain: school.in
```

**Q8.** Read a string and print it with every digit hidden as `#`, the other characters as they are. [3] *(E · 12.7)*

**Answer.**

```python
s = input("Text: ")
r = ""
for ch in s:
    if ch.isdigit():
        r = r + "#"
    else:
        r = r + ch
print(r)
```

*A run:*

```text
Text: Card 4321 8765
Card #### ####
```

**Q9.** Read two words and say whether the second is the first written backwards. [3] *(E · 12.6)*

**Answer.**

```python
a = input("First: ")
b = input("Second: ")
if b == a[::-1]:
    print("Yes")
else:
    print("No")
```

*A run:*

```text
First: stressed
Second: desserts
Yes
```

**Q10.** Read a string and print the character that appears first twice (or "None" if every character is different). [3] *(H · 12.7)*

**Answer.**

```python
s = input("Text: ")
found = "None"
for i in range(len(s)):
    if s[i] in s[:i]:
        found = s[i]
        break
print(found)
```

*A run:*

```text
Text: kolkata
k
```

**Q11.** Read a string and print the largest digit in it, or "No digits" if it has none. [3] *(M · 12.8)*

**Answer.**

```python
s = input("Text: ")
big = ""
for ch in s:
    if ch.isdigit() and ch > big:
        big = ch
if big == "":
    print("No digits")
else:
    print("Largest digit:", big)
```

*A run:*

```text
Text: Flat 27, Pin 560034
Largest digit: 7
```

**Q12.** Read a product code such as `KUR-GRN-L-0899` (item, colour, size, price) and print each part, with the price as a number plus 18% GST. [3] *(M · 12.6)*

**Answer.**

```python
c = input("Code: ").strip()
price = int(c[-4:])
print("Item:", c[:3])
print("Colour:", c[4:7])
print("Size:", c[8])
print("Price with GST:", price * 118 / 100)
```

*A run:*

```text
Code: KUR-GRN-L-0899
Item: KUR
Colour: GRN
Size: L
Price with GST: 1060.82
```

