# Sometimes asked: more conversion functions

*Chapter 7 · Sometimes asked. Section 7.9 teaches int(), float(), str() and bool(). Question papers sometimes ask about a few more: int() with a base, chr() and ord(), and eval().*

## int() with a base: read a number written in another system

`int()` can take a second argument, the **base** of the number system the text is written in (Chapter 4). Python then
reads the digits in that base and returns the value as an ordinary `int`:

```pycon
>>> int("1010", 2)
10
>>> int("17", 8)
15
>>> int("ff", 16)
255
>>> int("1010")
1010
```

Without a second argument, the base is 10. A digit that does not exist in the base is refused:

```pycon
>>> int("102", 2)
ValueError: invalid literal for int() with base 2: '102'
```

## ord() and chr(): characters and their codes

Every character has a number, its **code point** (Unicode, section 4.5; for English letters it is the same as the
ASCII code). `ord()` gives the code of one character; `chr()` gives the character of a code. They are each other's
opposite:

```pycon
>>> ord("A")
65
>>> ord("a")
97
>>> chr(65)
'A'
>>> chr(97)
'a'
>>> ord("अ")
2309
>>> chr(2309)
'अ'
```

Why is `ord("a")` 32 more than `ord("A")`? Because in ASCII the small letters come 32 places after the capitals
(section 4.5). `ord()` takes **exactly one** character:

```pycon
>>> ord("AB")
TypeError: ord() expected a character, but string of length 2 found
```

## eval(): Python reads the text as an expression

`eval()` takes a string and works it out **as if it were Python code**. Some older books use `eval(input())` to read a
number of any type in one step:

```pycon
>>> eval("2 + 3")
5
>>> eval("7.5")
7.5
>>> eval("[1, 2]")
[1, 2]
```

**Why the book does not use it.** `eval()` runs whatever the user types. A mistake in typing gives a confusing error,
and someone who means harm could type a command that does damage. `int(input())` and `float(input())` accept only a
number, so they are safe. Use `eval()` only when you have written the text yourself.

---

*Every output on this page was made by running Python 3.12.0.*
