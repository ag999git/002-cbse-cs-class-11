# Chapter 12: Strings: Case studies (22)

*Chapter 12 · Questions (online). One mark each part. Read the story, then answer each part. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

## Case 1: The festival sale banner

A clothing store's website shows `banner = "DIWALI SALE: FLAT 40% OFF"`.

**1.1** How many characters does the banner have? *(M · 12.1–12.8)*

**Answer.** `25`. *Why:* Spaces, the colon and `%` all count.

**1.2** What is `banner[:6]`? *(M · 12.1–12.8)*

**Answer.** `'DIWALI'`. *Why:* Positions 0 to 5.

**1.3** Where does `"40"` start? *(M · 12.1–12.8)*

**Answer.** `18`. *Why:* `find()` gives the first position.

**1.4** What is `banner.title()`? *(M · 12.1–12.8)*

**Answer.** `'Diwali Sale: Flat 40% Off'`. *Why:* A capital for each word, the rest small; `40%` has no letters.

**1.5** Is `"sale" in banner`? *(M · 12.1–12.8)*

**Answer.** `False`. *Why:* Small letters: not found.

## Case 2: The train ticket code

A ticket has the code `t = "NDLS-BCT-12952-3A"`: from New Delhi (NDLS) to Mumbai Central (BCT), train 12952, class 3A.

**2.1** Write a slice that gives the train number. *(M · 12.1–12.8)*

**Answer.** `'12952'`. *Why:* Positions 9 to 13.

**2.2** What is `t[-2:]`? *(M · 12.1–12.8)*

**Answer.** `'3A'`. *Why:* The class: the last two characters.

**2.3** How many hyphens are there? *(M · 12.1–12.8)*

**Answer.** `3`. *Why:* `count()` counts every match.

**2.4** What is `t[:4] + " to " + t[5:8]`? *(M · 12.1–12.8)*

**Answer.** `'NDLS to BCT'`. *Why:* Two slices joined with a string between.

**2.5** Is `t[9:14].isdigit()` True? *(M · 12.1–12.8)*

**Answer.** `True`. *Why:* Five digits.

## Case 3: The name on a certificate

A school prints names on certificates. A student typed her name as `n = "  aNANYA   iyer "`.

**3.1** What is `n.strip()`? *(M · 12.1–12.8)*

**Answer.** `'aNANYA   iyer'`. *Why:* The spaces at the ends go; the three in the middle stay.

**3.2** What is `n.strip().title()`? *(M · 12.1–12.8)*

**Answer.** `'Ananya   Iyer'`. *Why:* Each word: capital first, the rest small.

**3.3** What is `n.strip().capitalize()`? *(M · 12.1–12.8)*

**Answer.** `'Ananya   iyer'`. *Why:* Only the very first letter is a capital.

**3.4** What is `len(n) - len(n.strip())`? *(M · 12.1–12.8)*

**Answer.** `3`. *Why:* The number of spaces removed at the ends.

## Case 4: The mobile number check

A form accepts `m = "+91 98100 12345"`.

**4.1** What is `m.replace(" ", "")`? *(M · 12.1–12.8)*

**Answer.** `'+919810012345'`. *Why:* Every space removed.

**4.2** Is `m.replace(" ", "").isdigit()` True? *(M · 12.1–12.8)*

**Answer.** `False`. *Why:* The `+` is not a digit.

**4.3** What is `m.replace(" ", "")[-10:]`? *(M · 12.1–12.8)*

**Answer.** `'9810012345'`. *Why:* The last ten characters: the number itself.

**4.4** Does `m.startswith("+91")`? *(M · 12.1–12.8)*

**Answer.** `True`. *Why:* The text starts with `+91`.

## Case 5: The secret word game

In a game, the hidden word is `w = "BANGALORE"` and the player sees it with the vowels as dashes.

```python
w = "BANGALORE"
shown = ""
for ch in w:
    if ch in "AEIOU":
        shown = shown + "-"
    else:
        shown = shown + ch
```

**5.1** What does `shown` hold after the loop? *(M · 12.1–12.8)*

**Answer.** `'B-NG-L-R-'`. *Why:* Each vowel became `-`.

**5.2** How many vowels were hidden? *(M · 12.1–12.8)*

**Answer.** `4`. *Why:* One dash per vowel.

**5.3** What is `w[::-1]`? *(M · 12.1–12.8)*

**Answer.** `'EROLAGNAB'`. *Why:* The word reversed.

**5.4** Is `w` changed by the loop? *(M · 12.1–12.8)*

**Answer.** `'BANGALORE'`. *Why:* No: a new string `shown` was built.

