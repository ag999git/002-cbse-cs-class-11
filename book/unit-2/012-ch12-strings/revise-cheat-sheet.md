# Revise: Chapter 12 cheat sheet

*Chapter 12 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch12-cheat-sheet.pdf){ .md-button .md-button--primary }

## Strings (12.1)

A **string** = a row of characters between quotes: `"Riya"` = `'Riya'`. `len()` counts them, spaces too; `""` is the **empty string** (length 0).

```python
print(len("Riya"))
print(len(" "), len(""))
```

*Output:*

```text
4
1 0
```

Codes: `"A"` 65, `"a"` 97, `"0"` 48, space 32.

## Positions (12.2)

```python
s = "COTTON"
print(s[0], s[5])
print(s[-1], s[-6])
```

*Output:*

```text
C N
N C
```

Forward 0 to len − 1; backward −1 to −len. Any other position: `IndexError`. Last: `s[-1]` = `s[len(s) - 1]`.

## Immutable (12.3)

```python
s = "TSH"
s[0] = "P"
```

*Python says:*

```text
TypeError: 'str' object does not support item assignment
```

Make a new string: `s = "P" + s[1:]`. The name moves; the old string is unchanged.

## Escape sequences (12.4)

| | |
|---|---|
| `\n` new line | `\t` tab |
| `\\` backslash | `\'` `\"` quotes |

Two characters in the program, **one** in the string: `len("A\nB")` is 3.

## Operations (12.5)

```python
print("Ab" + "cd")
print("Ab" * 3)
print("U" in "BLU")
print("u" in "BLU")
print("Z" < "a")
print("10" < "9")
print(ord("a"))
print(chr(66))
```

*Output:*

```text
Abcd
AbAbAb
True
False
True
True
97
B
```

`"Rs " + 499` is a `TypeError`: use `str(499)`. Compared by codes, from the left; capitals first.

## Slicing (12.6)

With `s = "TSH-BLU-M-0499"`:

| | |
|---|---|
| `s[4:7]` | `&#x27;BLU&#x27;` |
| `s[:3]` | `&#x27;TSH&#x27;` |
| `s[-4:]` | `&#x27;0499&#x27;` |
| `s[0:7:2]` | `&#x27;THBU&#x27;` |
| `s[::-1]` | `&#x27;9940-M-ULB-HST&#x27;` |
| `s[10:100]` | `&#x27;0499&#x27;` |

`s[start:stop:step]`: the **stop is left out** (stop − start characters). A slice **never** gives `IndexError`.

## Traversing (12.7)

| | |
|---|---|
| `for ch in s:` | each character |
| `for i in range(len(s)):` | each position, `s[i]` |
| `while i < len(s):` | a counter you move |

Count while you go (counter = 0 **before** the loop); stop at the first found (`break`). Build a string: `r = r + ch`; reverse: `r = ch + r`.

## Methods (12.8): what each gives back

| | |
|---|---|
| A new string | `capitalize()` `title()` `lower()` `upper()` `swapcase()`† `strip()` `lstrip()` `rstrip()` `replace(a, b)` |
| A number | `count()` `find()` (−1) `rfind()` `index()` (ValueError) |
| True or False | `startswith()` `endswith()` `isdigit()` `isalpha()` `isalnum()` `islower()` `isupper()` `isspace()` `istitle()`† |

† In NCERT, not named in the syllabus. Also named: `len()` (a function); `split()`, `join()` (Chapter 13), `partition()` (Chapter 14).

With `n = "riya SHARMA"` and `c = "TSH-BLU"`:

| | |
|---|---|
| `n.capitalize()` | `&#x27;Riya sharma&#x27;` |
| `n.title()` | `&#x27;Riya Sharma&#x27;` |
| `c.find(&quot;BLU&quot;)` | `4` |
| `c.find(&quot;RED&quot;)` | `-1` |
| `c.isalpha()` | `False` |
| `&quot;-5&quot;.isdigit()` | `False` |
| `&quot;123&quot;.islower()` | `False` |

`s.upper()` alone changes nothing: `s = s.upper()`.

