# Online for 12.2: positions

*Chapter 12 · section 12.2. Positions in both directions on more strings, a position written as an expression, the positions that do not exist, how a string is kept in memory, and what other books mean by "position".*

## Practice: Positions in both directions

Each character has two positions: counted from the start (0, 1, 2 …) and from the end (−1 is the last). For any character, the position from the end is the position from the start minus the length. Every cell below was checked by Python.

`s = 'PYTHON'`, `len(s)` is 6:

| Character | `P` | `Y` | `T` | `H` | `O` | `N` |
|---|---|---|---|---|---|---|
| From the start | 0 | 1 | 2 | 3 | 4 | 5 |
| From the end | -6 | -5 | -4 | -3 | -2 | -1 |

`s = 'Riya S'`, `len(s)` is 6:

| Character | `R` | `i` | `y` | `a` | ` ` | `S` |
|---|---|---|---|---|---|---|
| From the start | 0 | 1 | 2 | 3 | 4 | 5 |
| From the end | -6 | -5 | -4 | -3 | -2 | -1 |

`s = '₹499'`, `len(s)` is 4:

| Character | `₹` | `4` | `9` | `9` |
|---|---|---|---|---|
| From the start | 0 | 1 | 2 | 3 |
| From the end | -4 | -3 | -2 | -1 |

A space is a character with its own position, and so is `₹`.

## Explained: A position can be an expression

Between the square brackets any expression that gives a whole number may stand: Python works it out first, then takes the character. For `s = "SHIRTS"`:

| Expression | Python gives |
|---|---|
| `s[len(s) - 1]` | `'S'` |
| `s[len(s) // 2]` | `'R'` |
| `s[-len(s)]` | `'S'` |
| `s[2 * 2]` | `'T'` |
| `s[0] + s[-1]` | `'SS'` |
| `s[1] * 3` | `'HHH'` |

## Explained: Positions that do not exist

`s = "SHIRTS"` has the positions 0 to 5, and −1 to −6. Any other whole number gives an `IndexError`; a position that is not a whole number gives a `TypeError`, even a float such as 1.5 or a digit in quotes.

| Expression | Python gives |
|---|---|
| `s[6]` | error: `IndexError: string index out of range` |
| `s[len(s)]` | error: `IndexError: string index out of range` |
| `s[-7]` | error: `IndexError: string index out of range` |
| `s[1.5]` | error: `TypeError: string indices must be integers, not 'float'` |
| `s["1"]` | error: `TypeError: string indices must be integers, not 'str'` |
| `s[5 // 2]` | `'I'` |
| `s[int("1")]` | `'H'` |

## Explained: One character is a string too

Python has no separate type for one character: `s[0]` is a string of length 1, so the position of its own first character is again itself.

| Expression | Python gives |
|---|---|
| `type(s[0])` | `<class 'str'>` |
| `len(s[0])` | `1` |
| `s[0][0]` | `'S'` |
| `s[0] == "S"` | `True` |

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

**How is a string stored?** Python keeps the characters of a string **side by side** in the computer's memory, one after the other, in the order of their positions. The index of a character says how far it is from the first one: `s[0]` is the first place, `s[3]` the place three steps further on.

| Memory place | 1st | 2nd | 3rd | 4th | 5th | 6th |
|---|---|---|---|---|---|---|
| Character of `"SHIRTS"` | `S` | `H` | `I` | `R` | `T` | `S` |
| Index | 0 | 1 | 2 | 3 | 4 | 5 |

This is why the first index is 0 (the first character is 0 steps from the start), and why `s[i]` is found at once, for any `i`, without walking through the characters before it. One paper asks: "How are strings stored internally?" Answer: *as a sequence of characters in consecutive memory places, each with an index, starting from 0 (and from −1 at the end).*

</div>

## Explained: "Position" in other books

This book uses **position** and **index** for the same number, counted from 0, as section 12.2 says. Some books count positions the way people do, from 1 ("the first character is in position 1"), and use the word index for the number from 0. In those books the character in position 1 has index 0. If a question says **index**, it always means the number from 0.

*Assertion–reason, in this kind:* **A:** The character at index 2 of `"SHIRTS"` is `"I"`. **R:** Indexes of a string start from 0. *Answer:* A and R are both true, and R explains A: index 0 is `"S"`, 1 is `"H"`, 2 is `"I"`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
