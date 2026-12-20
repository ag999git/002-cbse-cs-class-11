# Online for 12.4: escape sequences

*Chapter 12 · section 12.4. Each escape sequence run, a quote inside a string three ways, why a Windows path breaks, and raw strings.*

## Practice: Each escape sequence, run

A backslash `\` inside a string starts an **escape sequence**: the backslash and the character after it stand for **one** character. Each line below was run; the screen is shown under it.

```python
print("Size:\tM")
```
```text
Size:	M
```

```python
print("Line 1\nLine 2")
```
```text
Line 1
Line 2
```

```python
print("Riya\'s cap")
```
```text
Riya's cap
```

```python
print('Riya\'s cap')
```
```text
Riya's cap
```

```python
print("She said \"Yes\"")
```
```text
She said "Yes"
```

```python
print("C:\\Users")
```
```text
C:\Users
```

```python
print("A\tB\nC\tD")
```
```text
A	B
C	D
```

**Each escape is one character.** The lengths show it:

| Expression | Python gives |
|---|---|
| `len("\t")` | `1` |
| `len("\n")` | `1` |
| `len("\\")` | `1` |
| `len("Size:\tM")` | `7` |
| `len("C:\\Users")` | `8` |

## Explained: A quote inside a string, three ways

All three give the same string:

| Expression | Python gives |
|---|---|
| `"Riya's"` | `"Riya's"` |
| `'Riya\'s'` | `"Riya's"` |
| `"""Riya's"""` | `"Riya's"` |

## Explained: Why a Windows path breaks

In `"C:\new\table"` Python reads `\n` as a new line and `\t` as a tab, so the path is broken in two places:

```python
print("C:\new\table")
```
```text
C:
ew	able
```

Two cures in the syllabus: double every backslash, `"C:\\new\\table"`, or write forward slashes, `"C:/new/table"`, which Python accepts on Windows too.

## Beyond the syllabus: Raw strings

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

**Raw strings.** An `r` before the opening quote makes a **raw string**: its backslashes are kept as they are, and no escape sequence is made.

```python
print(r"C:\new\table")
```
```text
C:\new\table
```

More on the [Further study page](beyond-more-about-strings.md#raw-strings): raw strings next to escape sequences, and their length.

</div>


---

*Every output and every error message on this page was made by running Python 3.12.0.*
