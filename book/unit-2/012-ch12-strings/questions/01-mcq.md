# Chapter 12: Strings: Multiple-choice questions (40)

*Chapter 12 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** `len("New Delhi")` is: (a) 8 (b) 9 (c) 10 (d) `Error` *(E · 12.1)*

**Answer.** (b) 9. *Why:* Eight letters and one space: a space is a character.

**Q2.** Which of these is the empty string? (a) `" "` (b) `""` (c) `"0"` (d) `None` *(E · 12.1)*

**Answer.** (b) `""`. *Why:* `""` has no characters; `" "` has one, a space; `"0"` has one, a digit; `None` is not a string.

**Q3.** `"500" + "50"` gives: (a) `'550'` (b) `'50050'` (c) `550` (d) `TypeError` *(E · 12.5)*

**Answer.** (b) `'50050'`. *Why:* `+` joins two strings; it does not add the numbers they show.

**Q4.** For `city = "KOLKATA"`, `city[3]` is: (a) `'L'` (b) `'K'` (c) `'A'` (d) `'O'` *(E · 12.2)*

**Answer.** (b) `'K'`. *Why:* Positions start at 0: K 0, O 1, L 2, K 3.

**Q5.** For `city = "KOLKATA"`, `city[-3]` is: (a) `'K'` (b) `'A'` (c) `'T'` (d) `'L'` *(E · 12.2)*

**Answer.** (b) `'A'`. *Why:* −1 is the last A, −2 is T, −3 is the A before it (position 7 − 3 = 4).

**Q6.** For `city = "KOLKATA"`, which gives an error? (a) `city[6]` (b) `city[-7]` (c) `city[7]` (d) `city[0:7]` *(M · 12.2)*

**Answer.** (c) `city[7]`. *Why:* Seven characters have the positions 0 to 6 and −7 to −1; there is no position 7. A slice never gives an error.

**Q7.** `fest = "Diwali"`. What happens at `fest[0] = "d"`? (a) `fest` becomes `"diwali"` (b) `TypeError` (c) `IndexError` (d) `ValueError` *(E · 12.3)*

**Answer.** (b) `TypeError`. *Why:* A string is immutable: no character of it can be given a new value.

**Q8.** Which of these types is immutable, like a string? (a) list (b) dictionary (c) tuple (d) none of these *(M · 12.3)*

**Answer.** (c) tuple. *Why:* A tuple cannot be changed either (Chapter 14); lists and dictionaries can.

**Q9.** `len("Rs\t500\n")` is: (a) 7 (b) 9 (c) 6 (d) 8 *(M · 12.4)*

**Answer.** (a) 7. *Why:* `\t` and `\n` are one character each: R, s, tab, 5, 0, 0, new line.

**Q10.** Which prints a single backslash? (a) `print("\")` (b) `print("\\")` (c) `print("/")` (d) `print('\'')` *(M · 12.4)*

**Answer.** (b) `print("\\")`. *Why:* `\\` is the escape sequence for one backslash; `"\"` does not even end the string.

**Q11.** `"-" * 3 + ">"` gives: (a) `'--->'` (b) `'->->->'` (c) `'-3>'` (d) `TypeError` *(E · 12.5)*

**Answer.** (a) `'--->'`. *Why:* `*` is done before `+`: `"---"`, then `">"` is joined.

**Q12.** `"Hi" * 2.0` gives: (a) `'HiHi'` (b) `TypeError` (c) `'Hi2.0'` (d) `ValueError` *(M · 12.5)*

**Answer.** (b) `TypeError`. *Why:* A string can be repeated only a whole number of times.

**Q13.** `"pune" in "PUNE CITY"` gives: (a) `True` (b) `False` (c) `1` (d) `TypeError` *(E · 12.5)*

**Answer.** (b) `False`. *Why:* Capitals and small letters are different characters.

**Q14.** `5 in "2025"` gives: (a) `True` (b) `False` (c) `TypeError` (d) `ValueError` *(H · 12.5)*

**Answer.** (c) `TypeError`. *Why:* The left side of `in` with a string must be a string: `"5" in "2025"` is True.

**Q15.** Which is `True`? (a) `"Apple" > "apple"` (b) `"b" < "B"` (c) `"Mango" < "mango"` (d) `"9" < "10"` *(M · 12.5)*

**Answer.** (c) `"Mango" < "mango"`. *Why:* `"M"` (77) is smaller than `"m"` (109): every capital comes before every small letter.

**Q16.** `chr(ord("C") + 2)` gives: (a) `'E'` (b) `'C2'` (c) `'D'` (d) `69` *(M · 12.5)*

**Answer.** (a) `'E'`. *Why:* `ord("C")` is 67; 67 + 2 = 69; `chr(69)` is `"E"`.

**Q17.** `ord("z") - ord("a")` is: (a) 26 (b) 25 (c) `TypeError` (d) 1 *(M · 12.5)*

**Answer.** (b) 25. *Why:* 122 − 97 = 25: z is 25 places after a.

**Q18.** For `w = "MUMBAI"`, `w[1:4]` is: (a) `'UMB'` (b) `'UMBA'` (c) `'MUM'` (d) `'MBA'` *(E · 12.6)*

**Answer.** (a) `'UMB'`. *Why:* Positions 1, 2 and 3; the stop, 4, is left out.

**Q19.** For `w = "MUMBAI"`, `w[-2:]` is: (a) `'AI'` (b) `'BA'` (c) `'I'` (d) `'MUMBA'` *(E · 12.6)*

**Answer.** (a) `'AI'`. *Why:* From the second last character to the end.

**Q20.** For `w = "MUMBAI"`, `w[::2]` is: (a) `'MMA'` (b) `'UBI'` (c) `'MUM'` (d) `'MBI'` *(M · 12.6)*

**Answer.** (a) `'MMA'`. *Why:* Positions 0, 2 and 4: M, M, A.

**Q21.** For `w = "MUMBAI"`, `w[4:1:-1]` is: (a) `'ABM'` (b) `'AB'` (c) `'MBA'` (d) `''` *(H · 12.6)*

**Answer.** (a) `'ABM'`. *Why:* From position 4 walking left: 4, 3, 2; it stops before 1.

**Q22.** For `w = "MUMBAI"`, `w[2:20]` is: (a) `'MBAI'` (b) `IndexError` (c) `''` (d) `'MBA'` *(M · 12.6)*

**Answer.** (a) `'MBAI'`. *Why:* A stop beyond the end is no error: the slice ends at the end.

**Q23.** For `w = "MUMBAI"`, `w[4:2]` is: (a) `''` (b) `'AB'` (c) `IndexError` (d) `'BA'` *(M · 12.6)*

**Answer.** (a) `''`. *Why:* With step 1, a start after the stop takes nothing.

**Q24.** `s[:k] + s[k:]` is always: (a) `s` (b) `s` without position k (c) `s` reversed (d) an error for some k *(M · 12.6)*

**Answer.** (a) `s`. *Why:* The two slices meet at the same cut line k, so nothing is lost or taken twice.

**Q25.** How many times does the body of `for ch in "Goa 2025":` run? (a) 7 (b) 8 (c) 4 (d) 3 *(E · 12.7)*

**Answer.** (b) 8. *Why:* Once for each character: 3 letters, 1 space and 4 digits.

**Q26.** `range(len("ODISHA"))` gives the numbers: (a) 1 to 6 (b) 0 to 6 (c) 0 to 5 (d) 1 to 5 *(E · 12.7)*

**Answer.** (c) 0 to 5. *Why:* Six characters have the positions 0 to 5, and `range(6)` gives exactly these.

**Q27.** `"chennai express".title()` gives: (a) `'Chennai express'` (b) `'Chennai Express'` (c) `'CHENNAI EXPRESS'` (d) `'chennai Express'` *(E · 12.8)*

**Answer.** (b) `'Chennai Express'`. *Why:* `title()` gives a capital to the first letter of each word.

**Q28.** `"KERALA".capitalize()` gives: (a) `'KERALA'` (b) `'Kerala'` (c) `'kERALA'` (d) `'kerala'` *(M · 12.8)*

**Answer.** (b) `'Kerala'`. *Why:* `capitalize()` keeps the first letter a capital and makes all the rest small.

**Q29.** `"assam".find("s")` gives: (a) 1 (b) 2 (c) 1 and 2 (d) −1 *(E · 12.8)*

**Answer.** (a) 1. *Why:* The position of the first match only.

**Q30.** `"assam".index("z")` gives: (a) −1 (b) `ValueError` (c) `IndexError` (d) 0 *(E · 12.8)*

**Answer.** (b) `ValueError`. *Why:* `index()` stops the program when there is no match; `find()` would give −1.

**Q31.** `"ass am".count("a")` gives: (a) 1 (b) 2 (c) 3 (d) 0 *(E · 12.8)*

**Answer.** (b) 2. *Why:* Two `a`s; the space does not matter.

**Q32.** `"2026".isdigit()` and `"20.26".isdigit()` give: (a) `True`, `True` (b) `True`, `False` (c) `False`, `True` (d) `False`, `False` *(E · 12.8)*

**Answer.** (b) `True`, `False`. *Why:* The point is not a digit.

**Q33.** Which gives `True`? (a) `"Goa2025".isalpha()` (b) `"Goa 2025".isalnum()` (c) `"Goa2025".isalnum()` (d) `"".isalnum()` *(M · 12.8)*

**Answer.** (c) `"Goa2025".isalnum()`. *Why:* Letters and digits only, and at least one character.

**Q34.** `"ABC123".isupper()` gives: (a) `True` (b) `False` (c) `TypeError` (d) `None` *(M · 12.8)*

**Answer.** (a) `True`. *Why:* It has letters and all of them are capitals; the digits are ignored.

**Q35.** `"--Sale--".strip("-")` gives: (a) `'Sale'` (b) `'--Sale'` (c) `'Sale--'` (d) `'--Sale--'` *(M · 12.8)*

**Answer.** (a) `'Sale'`. *Why:* Given an argument, `strip()` removes those characters from both ends.

**Q36.** `"  Jaipur  ".rstrip()` gives: (a) `'Jaipur'` (b) `'  Jaipur'` (c) `'Jaipur  '` (d) `'  Jaipur  '` *(E · 12.8)*

**Answer.** (b) `'  Jaipur'`. *Why:* `rstrip()` removes white space at the right (the end) only.

**Q37.** `"banana".replace("an", "")` gives: (a) `'ba'` (b) `'bana'` (c) `'banan'` (d) `'b'` *(M · 12.8)*

**Answer.** (a) `'ba'`. *Why:* Both `an`s are removed: b + an + an + a → b + a.

**Q38.** After `t = "goa"` and `t.upper()`, `t` is: (a) `'GOA'` (b) `'goa'` (c) `'Goa'` (d) `None` *(M · 12.8)*

**Answer.** (b) `'goa'`. *Why:* The new string `"GOA"` is not assigned to any name; `t` itself cannot change.

**Q39.** A method that gives back `True` or `False` is: (a) `find()` (b) `endswith()` (c) `count()` (d) `title()` *(E · 12.8)*

**Answer.** (b) `endswith()`. *Why:* `find()` and `count()` give numbers; `title()` gives a string.

**Q40.** Which of these is a function, not a method? (a) `upper()` (b) `len()` (c) `strip()` (d) `find()` *(E · 12.8)*

**Answer.** (b) `len()`. *Why:* `len()` takes the string inside its brackets; methods are written after a string with a dot.

