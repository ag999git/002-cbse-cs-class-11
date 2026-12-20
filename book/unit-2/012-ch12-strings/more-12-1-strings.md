# Online for 12.1: strings

*Chapter 12 · section 12.1. Every way to write a string, strings over several lines, the empty string and the space, `str()`, the mistake of naming a variable `str`, and the codes of common characters.*

## Explained: Four ways to write a string

A string can be written between single quotes, double quotes, three single quotes or three double quotes. All four make **the same** string: the quotes only mark where it starts and ends, and are not part of it. The shell always shows a string between single quotes, however it was written.

| Expression | Python gives |
|---|---|
| `'Riya'` | `'Riya'` |
| `"Riya"` | `'Riya'` |
| `'''Riya'''` | `'Riya'` |
| `"""Riya"""` | `'Riya'` |
| `len('Riya')` | `4` |
| `'Riya' == "Riya" == '''Riya''' == """Riya"""` | `True` |

## Explained: A quote inside a string

Use the **other** kind of quote around the string: double quotes round a string that has an apostrophe, single quotes round one that has double quotes. Three quotes allow both kinds inside. (Section 12.4 shows the fourth way: a backslash before the quote.)

| Expression | Python gives |
|---|---|
| `"Riya's cap"` | `"Riya's cap"` |
| `'She said "Yes"'` | `'She said "Yes"'` |
| `"""She said "Riya's" """` | `'She said "Riya\'s" '` |
| `len("Riya's")` | `6` |

## Explained: Strings over several lines

Only a string in **three** quotes may run over several lines. The line break you type inside it becomes part of the string: it is one character, the **newline**, written `\n` (section 12.4). So the string below has 6 + 1 + 11 = 18 characters:

```text
 1  note = """Size M
 2  Colour blue"""
 3  print(note)
 4  print(len(note))
```

*The screen:*

```text
Size M
Colour blue
18
```

The shell shows the same string on one line, with the newline written as `\n`: `'Size M\nColour blue'`.

A string in single or double quotes must end on the line where it starts:

```text
 1  note = "Size M
 2  Colour blue"
```

*What Python says:* `SyntaxError: unterminated string literal (detected at line 1)`. It stops before running anything (a syntax error, Chapter 11).

Chapter 6 used three quotes for notes in a program: a string on a line of its own, used for nothing, is ignored when the program runs, so it serves as a note of several lines.

## Explained: The empty string and the space

`""` is the **empty string**: no character at all, length 0. `" "` is a string of one character, the space, length 1. They are different strings, and adding the empty string to another string changes nothing.

| Expression | Python gives |
|---|---|
| `len("")` | `0` |
| `len(" ")` | `1` |
| `"" == " "` | `False` |
| `"" + "Riya"` | `'Riya'` |
| `" " + "Riya"` | `' Riya'` |
| `"Riya" * 0` | `''` |

## Explained: Turning a value into a string: `str()`

`str()` makes a string of the way a value is written. It is needed whenever a number must be joined to a string with `+` (section 12.5).

| Expression | Python gives |
|---|---|
| `str(499)` | `'499'` |
| `str(4.5)` | `'4.5'` |
| `str(True)` | `'True'` |
| `str(None)` | `'None'` |
| `len(str(2026))` | `4` |
| `str(499) + "!"` | `'499!'` |
| `"Rs " + str(499)` | `'Rs 499'` |

!!! warning "Common mistake: thinking that `str` is a good name for a string"

    **The wrong idea:** a variable that holds a string may be called `str`.

    **Why it is wrong:** `str` is not a keyword, so Python allows the name, but the name then refers to your string instead of the function `str()`. The next `str(price)` tries to call a string as if it were a function:

    **The right form:** choose a name that says what the string holds, such as `code`, `name` or `text`. The same holds for `len`, `input`, `print`, `int` and `list`.

```text
 1  str = "TSH-BLU"
 2  price = 499
 3  print("Price: " + str(price))
```

*What Python says:* `TypeError: 'str' object is not callable` (on line 3).

Four recent school papers name a variable `str` (or `Str`) in their questions. That is legal, and their programs work as long as they never call `str()` after it. Read such a question as it is written; in your own programs, choose another name.

## Explained: The codes of common characters

`ord()` gives the code of one character; `chr()` gives the character of a code. The code is the character's number in **Unicode**, the code of every character of every language (Chapter 4). For the first 128 characters it is the same as the ASCII code.

| Character | `ord()` gives |
|---|---|
| `"A"` | `65` |
| `"Z"` | `90` |
| `"a"` | `97` |
| `"z"` | `122` |
| `"0"` | `48` |
| `"9"` | `57` |
| `" "` | `32` |
| `"₹"` | `8377` |
| `"अ"` | `2309` |

| Expression | Python gives |
|---|---|
| `chr(65)` | `'A'` |
| `chr(97)` | `'a'` |
| `chr(48)` | `'0'` |
| `chr(8377)` | `'₹'` |
| `chr(ord("A") + 2)` | `'C'` |
| `ord("ab")` | error: `TypeError: ord() expected a character, but string of length 2 found` |

The last line: `ord()` takes **one** character only. `ord()` and `chr()` are borderline for the exam (sometimes asked); the [Challenge page](challenge-strings.md) uses them for a secret code.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
