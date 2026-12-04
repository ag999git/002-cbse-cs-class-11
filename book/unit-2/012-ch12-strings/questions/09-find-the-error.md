# Chapter 12: Strings: Find the error (20)

*Chapter 12 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Each program stops with an error. Name the error, say why, and correct the program.

**Q1.** *(E · 12.3)*

```python
s = "Indore"
s[0] = "i"
print(s)
```

**Answer.** Python stops with `TypeError: 'str' object does not support item assignment`. *Why:* A string is immutable: build a new string and tie the name to it.

*Corrected:*

```python
s = "Indore"
s = "i" + s[1:]
print(s)
```

*It prints:*

```text
indore
```

**Q2.** *(E · 12.2)*

```python
s = "Indore"
print(s[6])
```

**Answer.** Python stops with `IndexError: string index out of range`. *Why:* Six characters: the last position is 5 (or −1).

*Corrected:*

```python
s = "Indore"
print(s[5])
```

*It prints:*

```text
e
```

**Q3.** *(E · 12.2)*

```python
s = "Indore"
print(s[1.0])
```

**Answer.** Python stops with `TypeError: string indices must be integers, not 'float'`. *Why:* A position must be a whole number.

*Corrected:*

```python
s = "Indore"
print(s[1])
```

*It prints:*

```text
n
```

**Q4.** *(E · 12.5)*

```python
price = 450
print("Price: " + price)
```

**Answer.** Python stops with `TypeError: can only concatenate str (not "int") to str`. *Why:* `+` cannot join a string and a number: make the number a string.

*Corrected:*

```python
price = 450
print("Price: " + str(price))
```

*It prints:*

```text
Price: 450
```

**Q5.** *(E · 12.5)*

```python
print("ab" * "3")
```

**Answer.** Python stops with `TypeError: can't multiply sequence by non-int of type 'str'`. *Why:* `*` needs a string and a whole number, not two strings (BM4).

*Corrected:*

```python
print("ab" * 3)
```

*It prints:*

```text
ababab
```

**Q6.** *(M · 12.5)*

```python
print(4 in "1947")
```

**Answer.** Python stops with `TypeError: 'in <string>' requires string as left operand, not int`. *Why:* The left side of `in` must be a string when the right side is (BM14).

*Corrected:*

```python
print("4" in "1947")
```

*It prints:*

```text
True
```

**Q7.** *(M · 12.1)*

```python
str = "Nashik"
print(str(2026))
```

**Answer.** Python stops with `TypeError: 'str' object is not callable`. *Why:* Line 1 ties the name `str` to a string, so `str()` is no longer the function (BM8). Never use `str` as a name.

*Corrected:*

```python
city = "Nashik"
print(str(2026))
```

*It prints:*

```text
2026
```

**Q8.** *(E · 12.8)*

```python
s = "Ranchi"
print(s.Upper())
```

**Answer.** Python stops with `AttributeError: 'str' object has no attribute 'Upper'. Did you mean: 'upper'?`. *Why:* Method names are in small letters: there is no `Upper`.

*Corrected:*

```python
s = "Ranchi"
print(s.upper())
```

*It prints:*

```text
RANCHI
```

**Q9.** *(M · 12.8)*

```python
s = "Ranchi"
print(s.find("x"), s.index("x"))
```

**Answer.** Python stops with `ValueError: substring not found`. *Why:* `index()` stops the program when there is no match; use `find()` or `in`.

*Corrected:*

```python
s = "Ranchi"
print(s.find("x"), "x" in s)
```

*It prints:*

```text
-1 False
```

**Q10.** *(E · 12.8)*

```python
s = "Ranchi"
print(len.s)
```

**Answer.** Python stops with `AttributeError: 'builtin_function_or_method' object has no attribute 's'`. *Why:* `len()` is a function: the string goes inside its brackets.

*Corrected:*

```python
s = "Ranchi"
print(len(s))
```

*It prints:*

```text
6
```

**Q11.** *(M · 12.8)*

```python
s = "Ranchi"
print(s.upper(1))
```

**Answer.** Python stops with `TypeError: str.upper() takes no arguments (1 given)`. *Why:* `upper()` takes no argument: its brackets stay empty.

*Corrected:*

```python
s = "Ranchi"
print(s.upper())
```

*It prints:*

```text
RANCHI
```

**Q12.** *(M · 12.7)*

```python
s = "Ranchi"
for i in range(len(s) + 1):
    print(s[i])
```

**Answer.** Python stops with `IndexError: string index out of range`. *Why:* `range(len(s) + 1)` reaches position 6, one past the end.

*Corrected:*

```python
s = "Ranchi"
for i in range(len(s)):
    print(s[i])
```

*It prints:*

```text
R
a
n
c
h
i
```

**Q13.** *(M · 12.7)*

```python
s = "Ranchi"
i = 0
while i <= len(s):
    print(s[i])
    i = i + 1
```

**Answer.** Python stops with `IndexError: string index out of range`. *Why:* `<=` lets `i` reach `len(s)`, a position that does not exist.

*Corrected:*

```python
s = "Ranchi"
i = 0
while i < len(s):
    print(s[i])
    i = i + 1
```

*It prints:*

```text
R
a
n
c
h
i
```

**Q14.** *(E · 12.4)*

```python
print('It's late')
```

**Answer.** Python stops with `SyntaxError: unterminated string literal (detected at line 1)`. *Why:* The inner quote ends the string: use double quotes outside, or `\'`.

*Corrected:*

```python
print("It's late")
```

*It prints:*

```text
It's late
```

**Q15.** *(E · 12.4)*

```python
print("Say "Hi"")
```

**Answer.** Python stops with `SyntaxError: invalid syntax. Perhaps you forgot a comma?`. *Why:* The inner double quotes end the string: escape them with a backslash.

*Corrected:*

```python
print("Say \"Hi\"")
```

*It prints:*

```text
Say "Hi"
```

**Q16.** *(H · 12.6)*

```python
s = "Ranchi"
print(s[1:3:0])
```

**Answer.** Python stops with `ValueError: slice step cannot be zero`. *Why:* A step of 0 would never move: `ValueError: slice step cannot be zero`.

*Corrected:*

```python
s = "Ranchi"
print(s[1:3:1])
```

*It prints:*

```text
an
```

**Q17.** *(M · 12.8)*

```python
s = "Ranchi"
print(s - "chi")
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for -: 'str' and 'str'`. *Why:* `-` does not work on strings; `replace()` with the empty string removes text.

*Corrected:*

```python
s = "Ranchi"
print(s.replace("chi", ""))
```

*It prints:*

```text
Ran
```

**Q18.** *(E · 12.9)*

```python
w = "level"
if w = w[::-1]:
    print("Palindrome")
```

**Answer.** Python stops with `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`. *Why:* `=` gives a value; `==` compares.

*Corrected:*

```python
w = "level"
if w == w[::-1]:
    print("Palindrome")
```

*It prints:*

```text
Palindrome
```

**Q19.** *(M · 12.5)*

```python
s = "Ranchi"
print(chr("R"))
```

**Answer.** Python stops with `TypeError: 'str' object cannot be interpreted as an integer`. *Why:* `chr()` takes a number; `ord()` takes a character.

*Corrected:*

```python
s = "Ranchi"
print(ord("R"))
```

*It prints:*

```text
82
```

**Q20.** *(M · 12.8)*

```python
s = "Ranchi"
print(s.count())
```

**Answer.** Python stops with `TypeError: count() takes at least 1 argument (0 given)`. *Why:* `count()` needs the text to count as its argument.

*Corrected:*

```python
s = "Ranchi"
print(s.count("a"))
```

*It prints:*

```text
1
```

