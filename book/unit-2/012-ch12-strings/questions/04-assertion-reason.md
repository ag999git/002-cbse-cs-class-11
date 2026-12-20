# Chapter 12: Strings: Assertion and reason (15)

*Chapter 12 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct explanation. (c) A is true, R is false. (d) A is false, R is true.*

**Q1.** **A:** `s[-len(s) - 1]` gives an `IndexError` for any string `s`. **R:** Counted backward, the first position of a string is `-len(s)`. *(M · 12.2)*

**Answer.** (a).

**Q2.** **A:** `"Kochi"[-1]` is `"i"`. **R:** Negative positions count from the end, −1 being the last. *(E · 12.2)*

**Answer.** (a).

**Q3.** **A:** `"Kochi"[1:3]` is `"och"`. **R:** A slice leaves out the character at the stop. *(E · 12.6)*

**Answer.** (d). *Why:* The slice is `"oc"`; R is true.

**Q4.** **A:** A string's methods never change the string. **R:** A string is immutable. *(E · 12.8)*

**Answer.** (a).

**Q5.** **A:** `"Rs " + 100` gives an error. **R:** `+` cannot join a string and a number. *(E · 12.5)*

**Answer.** (a).

**Q6.** **A:** `"B" < "a"` is `True`. **R:** Every capital letter has a smaller code than every small letter. *(M · 12.5)*

**Answer.** (a).

**Q7.** **A:** `len("a\nb\n")` is 4. **R:** An escape sequence is two characters in the program but one in the string. *(M · 12.4)*

**Answer.** (a).

**Q8.** **A:** `"save".find("x")` stops the program. **R:** `find()` gives −1 when the text is not there. *(E · 12.8)*

**Answer.** (d). *Why:* `find()` gives −1; it is `index()` that stops.

**Q9.** **A:** `"abc"[1:100]` is `"bc"`. **R:** A slice whose stop is beyond the end ends at the end of the string. *(M · 12.6)*

**Answer.** (a).

**Q10.** **A:** `for i in range(len(s)):` never gives an `IndexError` for `s[i]`. **R:** `range(len(s))` gives 0 to `len(s) - 1`. *(M · 12.7)*

**Answer.** (a).

**Q11.** **A:** `"2026".isnumeric()` is in the syllabus. **R:** `isdigit()` is in the syllabus. *(M · 12.8)*

**Answer.** (d). *Why:* `isnumeric()` is not in the syllabus list; `isdigit()` is.

**Q12.** **A:** Position and index mean the same thing for a string. **R:** Both name the place of a character, counted from 0. *(E · 12.2)*

**Answer.** (a).

**Q13.** **A:** `"ab" * 3` gives `"ababab"`. **R:** `*` with a string and a whole number joins that many copies. *(E · 12.5)*

**Answer.** (a).

**Q14.** **A:** `"Level"` is a palindrome by `w == w[::-1]`. **R:** Capital and small letters are different characters. *(H · 12.9)*

**Answer.** (d). *Why:* `"Level"[::-1]` is `"leveL"`: the test says no until the word is made small; R is true and is why.

**Q15.** **A:** `capitalize()` and `title()` give the same result for a one-word string. **R:** Both give a capital to the first letter and make the other letters small. *(M · 12.8)*

**Answer.** (a).

