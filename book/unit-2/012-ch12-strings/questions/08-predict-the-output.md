# Chapter 12: Strings: Predict the output or the error (46)

*Chapter 12 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Write exactly what the screen shows. If the program stops with an error, write the lines printed before it and the last line of the message. Where something is typed, it is given.

**Q1.** *(E · 12.6)*

```python
s = "Kolkata"
print(s[2:5], s[-2], len(s))
```

**Answer.**

```text
lka t 7
```

*Why:* `s[2:5]` is positions 2–4; `s[-2]` the second last.

**Q2.** *(E · 12.6)*

```python
s = "Shimla"
print(s[::-1].upper())
```

**Answer.**

```text
ALMIHS
```

*Why:* Reversed first, then made capitals.

**Q3.** *(M · 12.6)*

```python
s = "Mysore"
print(s[1::2], s[::3])
```

**Answer.**

```text
yoe Mo
```

*Why:* Steps of 2 from position 1; steps of 3 from 0.

**Q4.** *(M · 12.5)*

```python
a = "Rs"
b = "250"
print(a + b, a + " " + b * 2)
```

**Answer.**

```text
Rs250 Rs 250250
```

*Why:* `*` before `+`: `"250250"`.

**Q5.** *(M · 12.5)*

```python
print("Goa" < "goa", "Goa" == "goa", "b" > "abc")
```

**Answer.**

```text
True False True
```

*Why:* By codes: capitals first; `"b"` beats `"a"` at the first character.

**Q6.** *(M · 12.5)*

```python
print(ord("a") - ord("A"), chr(ord("m") - 32))
```

**Answer.**

```text
32 M
```

*Why:* Each small letter is 32 after its capital.

**Q7.** *(M · 12.7)*

```python
s = "Pune"
for i in range(len(s)):
    print(s[:i + 1])
```

**Answer.**

```text
P
Pu
Pun
Pune
```

*Why:* Each line one character longer.

**Q8.** *(M · 12.7)*

```python
s = "Agra"
for i in range(len(s)):
    print(s[i:])
```

**Answer.**

```text
Agra
gra
ra
a
```

*Why:* Each line starts one position later.

**Q9.** *(M · 12.7)*

```python
s = "INDIA"
for i in range(len(s) - 1, -1, -1):
    print(s[i], end="")
print()
```

**Answer.**

```text
AIDNI
```

*Why:* Positions 4 down to 0. (`end=""` keeps the characters on one line: Chapter 10.)

**Q10.** *(E · 12.7)*

```python
s = "banana"
n = 0
for ch in s:
    if ch == "a":
        n = n + 1
print(n, s.count("a"))
```

**Answer.**

```text
3 3
```

*Why:* Both count the same `a`s.

**Q11.** *(E · 12.7)*

```python
s = "Hello World"
r = ""
for ch in s:
    if ch.isupper():
        r = r + ch
print(r)
```

**Answer.**

```text
HW
```

*Why:* Only the capitals are kept.

**Q12.** *(M · 12.7)*

```python
s = "a1b2c3"
t = 0
for ch in s:
    if ch.isdigit():
        t = t + int(ch)
print(t)
```

**Answer.**

```text
6
```

*Why:* 1 + 2 + 3.

**Q13.** *(M · 12.7)*

```python
s = "Python"
r = ""
for i in range(0, len(s), 2):
    r = r + s[i]
print(r)
```

**Answer.**

```text
Pto
```

*Why:* Positions 0, 2, 4.

**Q14.** *(H · 12.7)*

```python
s = "ABCD"
r = ""
for ch in s:
    r = ch + r + ch
print(r)
```

**Answer.**

```text
DCBAABCD
```

*Why:* Each character goes on both sides of what is built.

**Q15.** *(M · 12.7)*

```python
s = "Mango"
r = ""
for ch in s:
    if ch in "aeiou":
        r = r + ch.upper()
    else:
        r = r + ch.lower()
print(r)
```

**Answer.**

```text
mAngO
```

*Why:* Vowels become capitals, other letters small.

**Q16.** *(M · 12.7)*

```python
s = "WeLCome"
r = ""
for ch in s:
    if ch.islower():
        r = r + ch.upper()
    else:
        r = r + ch.lower()
print(r)
```

**Answer.**

```text
wElcOME
```

*Why:* Each letter changes case.

**Q17.** *(H · 12.7)*

```python
s = "Ab1@Cd"
r = ""
for i in range(len(s)):
    if i % 2 == 0:
        r = r + s[i].lower()
    else:
        r = r + "*"
print(r)
```

**Answer.**

```text
a*1*c*
```

*Why:* Even positions small, odd positions `*`.

**Q18.** Typed: `Nagpur`. *(M · 12.6)*

```python
w = input("Word: ")
print(w[0] + w[-1], w[1:-1])
```

**Answer.**

```text
Word: Nagpur
Nr agpu
```

*Why:* First and last joined; the middle.

**Q19.** Typed: `Ooty`. *(H · 12.7)*

```python
w = input("Word: ")
for i in range(1, len(w) + 1):
    print(w[-i:])
```

**Answer.**

```text
Word: Ooty
y
ty
oty
Ooty
```

*Why:* The last 1, 2, 3, 4 characters.

**Q20.** Typed: `MADAM`. *(H · 12.7)*

```python
w = input("Word: ")
while len(w) > 0:
    print(w)
    w = w[1:-1]
```

**Answer.**

```text
Word: MADAM
MADAM
ADA
D
```

*Why:* Each time the first and last characters are cut off, until nothing is left.

**Q21.** Typed: `UP32`. *(M · 12.6)*

```python
s = input("Code: ")
print(s[:2] * 2 + s[-2:])
```

**Answer.**

```text
Code: UP32
UPUP32
```

*Why:* `*` before `+`.

**Q22.** *(M · 12.8)*

```python
s = "PATNA"
print(s.find("A"), s.find("A", 2), s.count("A"))
```

**Answer.**

```text
1 4 2
```

*Why:* The second `find()` looks from position 2.

**Q23.** *(M · 12.8)*

```python
s = "  tea time  "
print("[" + s.strip() + "]", len(s.lstrip()))
```

**Answer.**

```text
[tea time] 10
```

*Why:* `lstrip()` keeps the two spaces at the end.

**Q24.** *(E · 12.8)*

```python
s = "kerala"
print(s.capitalize(), s.upper().isupper(), s.islower())
```

**Answer.**

```text
Kerala True True
```


**Q25.** *(E · 12.8)*

```python
s = "chai-time"
print(s.replace("-", " ").title())
```

**Answer.**

```text
Chai Time
```

*Why:* Two methods, one after the other.

**Q26.** *(M · 12.8)*

```python
s = "chai-time"
print(s.title(), s)
```

**Answer.**

```text
Chai-Time chai-time
```

*Why:* `s` itself is unchanged; `-` starts a new word for `title()`.

**Q27.** *(M · 12.8)*

```python
s = "Delhi"
s.upper()
print(s)
s = s.upper()
print(s)
```

**Answer.**

```text
Delhi
DELHI
```

*Why:* The first result is thrown away.

**Q28.** *(H · 12.6)*

```python
s = "Vizag"
print(s[10:], s[-10:2], s[5:1])
```

**Answer.**

```text
 Vi
```

*Why:* Slices beyond the ends are no error. `s[10:]` and `s[5:1]` are empty strings: `print()` shows nothing for them but still puts a space between its values, so the line starts with a space: ` Vi` and a space after it.

**Q29.** *(M · 12.6)*

```python
s = "Chandigarh"
print(s[3:7], s[-4:-1], s[7:3:-1])
```

**Answer.**

```text
ndig gar agid
```

*Why:* The third slice walks left from 7 to 4.

**Q30.** *(M · 12.6)*

```python
s = "Tirupati"
print(s[:4] + s[4:] == s, s[:4] + s[5:])
```

**Answer.**

```text
True Tiruati
```

*Why:* The second leaves out position 4.

**Q31.** *(M · 12.6)*

```python
s = "Kanpur"
print(s[len(s) // 2:], s[:len(s) // 2])
```

**Answer.**

```text
pur Kan
```

*Why:* `len(s) // 2` is 3: the two halves.

**Q32.** *(H · 12.6)*

```python
s = "Amritsar"
print(s[1:-1:2], s[-1:-4:-1])
```

**Answer.**

```text
mis ras
```


**Q33.** *(M · 12.3)*

```python
a = "Kerala"
b = a
a = a + "!"
print(a, b)
```

**Answer.**

```text
Kerala! Kerala
```

*Why:* `a` is tied to a new string; `b` still gives the old one.

**Q34.** *(E · 12.5)*

```python
s = "Leh"
print(s * 2, s + s[::-1], len(s * 3))
```

**Answer.**

```text
LehLeh LehheL 9
```


**Q35.** *(M · 12.5)*

```python
print("abc" < "abd", "abc" < "ab", "A1" < "a1")
```

**Answer.**

```text
True False True
```

*Why:* At the first difference: c < d; `"ab"` runs out first; A (65) < a (97).

**Q36.** *(E · 12.7)*

```python
s = "Bhopal"
c = 0
for ch in s:
    if ch in "aeiouAEIOU":
        c = c + 1
print(c, len(s) - c)
```

**Answer.**

```text
2 4
```

*Why:* Vowels, then the other letters.

**Q37.** *(H · 12.5)*

```python
s = "Silchar"
r = ""
for ch in s:
    r = r + chr(ord(ch) + 1)
print(r)
```

**Answer.**

```text
Tjmdibs
```

*Why:* Each character is replaced by the next code.

**Q38.** *(H · 12.7)*

```python
s = "Gaya"
i = len(s) - 1
while i >= 0:
    print(s[i] * (i + 1))
    i = i - 1
```

**Answer.**

```text
aaaa
yyy
aa
G
```

*Why:* The last character 4 times, then 3, 2, 1.

**Q39.** *(M · 12.7)*

```python
s = "Ajmer2025"
d = ""
l = ""
for ch in s:
    if ch.isdigit():
        d = d + ch
    else:
        l = l + ch
print(l, d, int(d) + 1)
```

**Answer.**

```text
Ajmer 2025 2026
```

*Why:* Letters and digits sorted into two strings; `int()` makes the digits a number.

**Q40.** *(E · 12.8)*

```python
s = "madam"
print(s == s[::-1], s.find("d"), s.count("ma"))
```

**Answer.**

```text
True 2 1
```


**Q41.** *(M · 12.8)*

```python
s = "Mangalore"
print(s.lower().find("g"), s.upper().count("A"), s.endswith("ore"))
```

**Answer.**

```text
3 2 True
```


**Q42.** Typed: `  goa beach `. *(M · 12.8)*

```python
t = input("Text: ")
print(t.strip().capitalize(), len(t))
```

**Answer.**

```text
Text:   goa beach 
Goa beach 12
```

*Why:* `len(t)` counts the spaces typed; `t` itself is unchanged.

**Q43.** *(E · 12.2)*

```python
s = "Surat"
print(s[5])
```

**Answer.**

```text
IndexError: string index out of range
```

*Why:* There is no position 5.

**Q44.** *(E · 12.3)*

```python
s = "Surat"
s[0] = "s"
print(s)
```

**Answer.**

```text
TypeError: 'str' object does not support item assignment
```

*Why:* A string cannot be changed.

**Q45.** *(E · 12.5)*

```python
n = 2026
print("Year " + n)
```

**Answer.**

```text
TypeError: can only concatenate str (not "int") to str
```

*Why:* `+` cannot join a string and a number.

**Q46.** *(E · 12.4)*

```python
print("Line\tA\nLine\tB")
```

**Answer.**

```text
Line	A
Line	B
```

*Why:* `\t` a tab, `\n` a new line.

