# Chapter 12: Strings: Short-answer questions (25)

*Chapter 12 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** What is a string? Give two ways to write the same string. [2] *(E · 12.1)*

**Answer.** A row of characters between quotes. `'Agra'` and `"Agra"` are the same string: single or double quotes, as long as both ends match.

**Q2.** Is `"2026"` a number? How do you calculate with it? [2] *(E · 12.1)*

**Answer.** No: it is a string of four digit characters. `int("2026")` turns it into the number 2026.

**Q3.** What is the difference between `""` and `" "`? [2] *(E · 12.1)*

**Answer.** `""` is the empty string, with no characters (length 0); `" "` holds one character, a space (length 1).

**Q4.** Explain forward and backward positions with `s = "AGRA"`. [2] *(E · 12.2)*

**Answer.** Forward positions count from 0: A 0, G 1, R 2, A 3. Backward positions count from −1 at the end: A −1, R −2, G −3, A −4. Each character's two positions differ by the length, 4.

**Q5.** Why do positions start at 0? [2] *(M · 12.2)*

**Answer.** A position says how far a character is from the start of the string; the first character is at distance 0.

**Q6.** What does "string index out of range" mean? Give an example. [2] *(E · 12.2)*

**Answer.** It is the message of an `IndexError`: the program asked for a position that does not exist. `"AGRA"[4]` gives it: the positions are 0 to 3.

**Q7.** What does "immutable" mean? Is a string immutable? [2] *(E · 12.3)*

**Answer.** Immutable means it cannot be changed after it is made. A string is immutable: `name[0] = "R"` gives a `TypeError`.

**Q8.** `name = "ravi"`. Write one statement so that `name` gives `"Ravi"`, without using a method. [2] *(M · 12.3)*

**Answer.** `name = "R" + name[1:]`: a new string is built from `"R"` and the rest of the old one, and `name` is tied to it.

**Q9.** Name the escape sequences for a new line, a tab and a backslash. [2] *(E · 12.4)*

**Answer.** `\n`, `\t` and `\\`.

**Q10.** Write the string *Don't stop* in two ways. [2] *(E · 12.4)*

**Answer.** `"Don't stop"` (double quotes outside) or `'Don\'t stop'` (a backslash before the inner quote).

**Q11.** What do `+` and `*` do with strings? Give an example of each. [2] *(E · 12.5)*

**Answer.** `+` joins two strings (concatenation): `"Sale" + "!"` is `"Sale!"`. `*` repeats a string a whole number of times (repetition): `"=" * 5` is `"====="`.

**Q12.** What is a substring? How do you test for one? [2] *(E · 12.5)*

**Answer.** A part of a string, its characters next to each other in the same order. `x in s` is `True` when `x` is a substring of `s`.

**Q13.** How are two strings compared with `<`? [2] *(M · 12.5)*

**Answer.** Character by character from the left, by their codes; at the first position where they differ, the one with the smaller code is smaller. If one runs out first, it is smaller.

**Q14.** What do `ord()` and `chr()` do? [2] *(E · 12.5)*

**Answer.** `ord()` gives the code of one character: `ord("B")` is 66. `chr()` gives the character of a code: `chr(66)` is `"B"`.

**Q15.** What is a slice? What does `s[2:6]` give for `s = "BHOPAL CITY"`? [2] *(E · 12.6)*

**Answer.** A part of a string cut out by a start and a stop, the stop left out. `s[2:6]` is `"OPAL"`.

**Q16.** Why is `s[a:b]` exactly `b − a` characters long (for a ≤ b within the string)? [2] *(M · 12.6)*

**Answer.** The start and stop are cut lines between characters; from line a to line b there are b − a characters.

**Q17.** Why does a slice never give an `IndexError`? [2] *(M · 12.6)*

**Answer.** A slice only marks where to cut; Python cuts what is there. A stop beyond the end simply ends at the end.

**Q18.** Give two ways to reverse a string `s`. [2] *(E · 12.6)*

**Answer.** `s[::-1]`, or a loop: `r = ""` then `for ch in s: r = ch + r`.

**Q19.** When would you use `for i in range(len(s))` instead of `for ch in s`? [2] *(E · 12.7)*

**Answer.** When the position matters too: even positions, or comparing a character with the next one.

**Q20.** What is the difference between a function and a method? Give one example of each. [2] *(E · 12.8)*

**Answer.** A function takes the value in its brackets: `len(s)`. A method belongs to a type and is written after the value with a dot: `s.upper()`.

**Q21.** Differentiate between `capitalize()` and `title()` with an example. [2] *(E · 12.8)*

**Answer.** `capitalize()` makes only the first character of the whole string a capital and the rest small; `title()` makes the first letter of each word a capital. For `"new delhi"`: `"New delhi"` and `"New Delhi"`.

**Q22.** Differentiate between `strip()`, `lstrip()` and `rstrip()`. [2] *(E · 12.8)*

**Answer.** All remove white space: `strip()` at both ends, `lstrip()` at the left (start) only, `rstrip()` at the right (end) only. None touches a space in the middle.

**Q23.** Why is `"4.99".isdigit()` `False`? How else could you test it? [2] *(M · 12.8)*

**Answer.** The point is not a digit. For a number with a point, `float()` can try it (Chapter 11: it gives a `ValueError` if the text is not a number).

**Q24.** Why does `coupon.upper()` alone not change `coupon`? [2] *(E · 12.8)*

**Answer.** A string is immutable; `upper()` gives back a new string. To keep it: `coupon = coupon.upper()`.

**Q25.** Name the four groups of string methods of section 12.8, with one method of each. [2] *(E · 12.8)*

**Answer.** Changing case (`upper()`), searching (`find()`), testing (`isdigit()`), trimming and replacing (`strip()`).

