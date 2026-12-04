# More about strings: further study

*Chapter 12 · sections 12.1, 12.4 and 12.8. Not in the syllabus: raw strings, f-strings, `isdecimal()`, lining text up, and why `len("नमस्ते")` is 6.*

## Raw strings

An `r` before the quote keeps every backslash as it is: `r"\n"` is two characters, a backslash and `n`, not a new line. Raw strings are used for Windows paths and for the search patterns of Class XII and beyond.

| Expression | Python gives |
|---|---|
| `r"C:\new\table"` | `'C:\\new\\table'` |
| `len(r"\n")` | `2` |
| `len("\n")` | `1` |
| `r"\t" == "\\t"` | `True` |

## f-strings

A string with `f` before its quote may hold expressions in braces `{}`; Python works each out and puts its value, as a string, in its place. After a colon, a **format** says how: `.2f` two decimal places, `>8` right-aligned in 8 places, `<8` left-aligned.

| Expression | Python gives |
|---|---|
| `f"{name} ordered {qty} shirts"` | `'Riya ordered 2 shirts'` |
| `f"Total: {qty * price}"` | `'Total: 998'` |
| `f"{price:.2f}"` | `'499.00'` |
| `f"{name:>8}\|"` | `'    Riya\|'` |
| `f"{name:<8}\|"` | `'Riya    \|'` |

## `isdecimal()`

`isdigit()` is `True` also for characters such as the small raised `²`, which `int()` cannot turn into a number. `isdecimal()` is `True` only for the digits of a number system (0–9 in any script, such as the Arabic-Indic `٣`, three), the ones `int()` accepts.

| Expression | Python gives |
|---|---|
| `"2026".isdigit()` | `True` |
| `"2026".isdecimal()` | `True` |
| `"²".isdigit()` | `True` |
| `"²".isdecimal()` | `False` |
| `"٣".isdecimal()` | `True` |
| `int("٣")` | `3` |

## Lining text up: `rjust()`, `ljust()`, `center()`, `zfill()`

Each gives a new string of the width asked, filled with spaces (or the character given); `zfill()` fills with zeros on the left, after a minus sign.

| Expression | Python gives |
|---|---|
| `s.rjust(7)` | `'    499'` |
| `s.ljust(7) + "\|"` | `'499    \|'` |
| `s.center(9, "*")` | `'***499***'` |
| `s.zfill(6)` | `'000499'` |
| `"-5".zfill(4)` | `'-005'` |

## Why `len("नमस्ते")` is 6

You see four letters, नमस्ते, but Python counts **code points**, the characters of Unicode. Some of what you see as one letter is made of two code points: a consonant and a vowel sign, or a consonant and the halant ् that joins it to the next.

| Position | Character | `ord()` | Unicode name |
|---|---|---|---|
| 0 | न | 2344 | DEVANAGARI LETTER NA |
| 1 | म | 2350 | DEVANAGARI LETTER MA |
| 2 | स | 2360 | DEVANAGARI LETTER SA |
| 3 | ् | 2381 | DEVANAGARI SIGN VIRAMA |
| 4 | त | 2340 | DEVANAGARI LETTER TA |
| 5 | े | 2375 | DEVANAGARI VOWEL SIGN E |

`len("नमस्ते")` is 6. (Chapter 4, Further study: joining characters.)


---

*Every output and every error message on this page was made by running Python 3.12.7.*
