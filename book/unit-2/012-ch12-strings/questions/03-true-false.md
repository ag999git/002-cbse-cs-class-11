# Chapter 12: Strings: True or false (30)

*Chapter 12 · Questions (online). One mark each. Give the reason too. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** `"Python"` and `'Python'` are the same string. *(E · 12.1)*

**Answer.** True. *Why:* The quotes only mark the ends.

**Q2.** `len("")` is 1. *(E · 12.1)*

**Answer.** False. *Why:* The empty string has no characters: its length is 0.

**Q3.** The quotes are part of the string. *(E · 12.1)*

**Answer.** False. *Why:* They only show where the string starts and ends: `len("ab")` is 2.

**Q4.** For `s = "GOA"`, `s[3]` is `"A"`. *(E · 12.2)*

**Answer.** False. *Why:* The positions are 0, 1, 2: `s[3]` is an `IndexError`.

**Q5.** For any non-empty string `s`, `s[0]` and `s[-len(s)]` are the same character. *(M · 12.2)*

**Answer.** True. *Why:* Both name the first position: counted backward, the first character is at `-len(s)`.

**Q6.** `s[2.0]` gives the character at position 2. *(M · 12.2)*

**Answer.** False. *Why:* A position must be a whole number (`int`): `TypeError`.

**Q7.** Every character of a string has a forward and a backward position. *(E · 12.2)*

**Answer.** True. *Why:* They differ by the length.

**Q8.** `s = s + "!"` changes the string `s` was tied to. *(M · 12.3)*

**Answer.** False. *Why:* It makes a new string and ties `s` to it; the old string is unchanged.

**Q9.** `len("a\nb")` is 4. *(M · 12.4)*

**Answer.** False. *Why:* `\n` is one character: the length is 3.

**Q10.** `print("It's")` works without a backslash. *(E · 12.4)*

**Answer.** True. *Why:* The outside quotes are double, so the single quote is a character.

**Q11.** `"ab" + "cd" == "abcd"` is `True`. *(E · 12.5)*

**Answer.** True. *Why:* `+` joins with nothing between.

**Q12.** `"ab" * -1` gives an error. *(H · 12.5)*

**Answer.** False. *Why:* A negative number gives the empty string, not an error.

**Q13.** `"ab" - "b"` gives `"a"`. *(E · 12.5)*

**Answer.** False. *Why:* `-` does not work on strings: `TypeError`.

**Q14.** `"" in "abc"` is `True`. *(H · 12.5)*

**Answer.** True. *Why:* The empty string is a part of every string.

**Q15.** `"apple" < "apples"` is `True`. *(M · 12.5)*

**Answer.** True. *Why:* Everything is equal until `"apple"` runs out, so it is smaller.

**Q16.** `"100" > "99"` is `True`. *(M · 12.5)*

**Answer.** False. *Why:* Compared as strings, `"1"` (49) is smaller than `"9"` (57).

**Q17.** A slice can give an `IndexError`. *(E · 12.6)*

**Answer.** False. *Why:* A slice cuts what is there; a stop beyond the end is no error.

**Q18.** `s[::-1]` gives `s` reversed. *(E · 12.6)*

**Answer.** True. *Why:* Step −1 walks from the right to the left.

**Q19.** `s[1:4]` has 4 characters. *(E · 12.6)*

**Answer.** False. *Why:* It has 4 − 1 = 3: positions 1, 2 and 3.

**Q20.** `s[:]` gives the whole string. *(E · 12.6)*

**Answer.** True. *Why:* No start and no stop: from the beginning to the end.

**Q21.** `for ch in s:` gives the positions of `s`. *(E · 12.7)*

**Answer.** False. *Why:* It gives the characters; `range(len(s))` gives the positions.

**Q22.** A `while` loop can traverse a string. *(E · 12.7)*

**Answer.** True. *Why:* With a counter from 0 while it is less than `len(s)`.

**Q23.** `"ab".upper()` changes the string `"ab"`. *(E · 12.8)*

**Answer.** False. *Why:* It gives a new string, `"AB"`.

**Q24.** `find()` and `index()` give the same result when the text is found. *(E · 12.8)*

**Answer.** True. *Why:* They differ only when it is not there.

**Q25.** `"2026".isdigit()` is `True` and `"20 26".isdigit()` is `False`. *(E · 12.8)*

**Answer.** True. *Why:* The space is not a digit.

**Q26.** `"NEW DELHI".capitalize()` gives `"New delhi"`. *(E · 12.8)*

**Answer.** True. *Why:* `capitalize()` makes the first character a capital and every other letter small, in every word.

**Q27.** `"".isalpha()` is `True`. *(M · 12.8)*

**Answer.** False. *Why:* Every test is `False` for the empty string.

**Q28.** `strip()` removes all the spaces of a string. *(E · 12.8)*

**Answer.** False. *Why:* Only at the two ends; `" a b ".strip()` is `"a b"`.

**Q29.** `"Jaipur".count("j")` is 1. *(M · 12.8)*

**Answer.** False. *Why:* Capital `J` is not small `j`: the count is 0.

**Q30.** `"Abc".islower()` is `False`. *(E · 12.8)*

**Answer.** True. *Why:* `A` is a capital.

