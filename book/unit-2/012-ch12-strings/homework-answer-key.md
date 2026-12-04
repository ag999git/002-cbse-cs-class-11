# Answer key to the homework sheets: Chapter 12

*Chapter 12 · Practice. Every value and every screen was made by running Python 3.12.7; every model program was run.*

## Sheet A

1. Eight: six letters and two spaces; every space is a character.
2. Forward 4, backward −4 (4 − 8).
3. A string is immutable; build a new one and tie the name to it: `s = "Y" + s[1:]`.
4. A new line and a tab; 3 characters.
5. Strings are compared by codes, and every capital (Z is 90) comes before every small letter (a is 97).
6. A position must exist; a slice only marks where to cut, and Python cuts what is there: `"ilk"`.
7. Both give the first position of a substring; if it is not there, `find()` gives −1, `index()` stops with a `ValueError`.
8. The point is not a digit. `islower()` needs at least one letter and all letters small; the digits are ignored.

## Sheet B

1. `'GALUR'`
2. `'URU'`
3. `'BGU'`
4. `'ULAG'`
5. `2`
6. `3`
7. `'Bengaluru'`
8. `'SareeSaree!'`
9. `True`
10. `'Red Tie'`
11. `'10+20+30'`
12. `3`

13. The screen:

   ```text
   0 J
   3 h
   6 r
   ```

14. The screen:

   ```text
   ipmaH
   ```

15. The screen:

   ```text
   3 abcde
   ```


## Sheet C

Each is one possible program; each was run.

1. A program:

   ```python
   w = input("Word: ").lower()
   if len(w) == 1:
       print(w.upper())
   else:
       print(w[0].upper() + w[1:-1] + w[-1].upper())
   ```

   *A run:*

   ```text
   Word: kanpur
   KanpuR
   ```

2. A program:

   ```python
   s = input("Text: ").lower()
   c = input("Character: ").lower()
   n = 0
   for ch in s:
       if ch == c:
           n = n + 1
   print(n)
   ```

   *A run:*

   ```text
   Text: Narmada
   Character: A
   3
   ```

3. A program:

   ```python
   s = input("Sentence: ").title()
   print(s.replace(" ", ""))
   ```

   *A run:*

   ```text
   Sentence: blue silk saree
   BlueSilkSaree
   ```

4. A program:

   ```python
   s = input("Text: ").replace(" ", "").lower()
   if s == s[::-1]:
       print("Yes")
   else:
       print("No")
   ```

   *A run:*

   ```text
   Text: Never odd or even
   Yes
   ```

