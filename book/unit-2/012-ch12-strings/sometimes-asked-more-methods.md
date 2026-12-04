# More string methods: sometimes asked

*Chapter 12 · sections 12.8 and 12.9. `swapcase()`, `istitle()`, `rfind()` and `rindex()`, a price with two decimal places, and NCERT's two exercises answered.*

## `swapcase()` and `istitle()`

`swapcase()` gives a new string in which every capital is small and every small letter a capital. `istitle()` gives `True` when every word starts with a capital and has only small letters after it, as `title()` would write it.

| Expression | Python gives |
|---|---|
| `"Riya Sharma".swapcase()` | `'rIYA sHARMA'` |
| `"SAVE10 now".swapcase()` | `'save10 NOW'` |
| `"Riya Sharma".istitle()` | `True` |
| `"Riya sharma".istitle()` | `False` |
| `"TSH Blue".istitle()` | `False` |
| `"2026".istitle()` | `False` |

## `rfind()` and `rindex()`

They search from the **right** and give the position of the last match. Like `find()` and `index()`, they differ only when there is no match: `rfind()` gives −1, `rindex()` stops the program with a `ValueError`.

| Expression | Python gives |
|---|---|
| `s.find("a")` | `1` |
| `s.rfind("a")` | `5` |
| `s.index("a")` | `1` |
| `s.rindex("a")` | `5` |
| `s.rfind("x")` | `-1` |
| `s.rindex("x")` | error: `ValueError: substring not found` |

## A price with two decimal places

A bill shows `499.00`, not `499`. `format(value, ".2f")` gives a **string** with exactly two digits after the point: `.2` means two places, `f` means a fixed-point (decimal) number. An **f-string**, a string with `f` before its quote, does the same inside the braces `{}`: `f"{price:.2f}"`. Both are shown in papers; neither is in the syllabus.

| Expression | Python gives |
|---|---|
| `str(price)` | `'499'` |
| `format(price, ".2f")` | `'499.00'` |
| `f"{price:.2f}"` | `'499.00'` |
| `format(22999, ".2f")` | `'22999.00'` |
| `format(499.5, ".2f")` | `'499.50'` |
| `format(2.345, ".2f")` | `'2.35'` |
| `str(round(499.0, 2))` | `'499.0'` |
| `"Rs " + format(price, ".2f")` | `'Rs 499.00'` |

`round(499.0, 2)` does not help: it gives the number `499.0`, and a number shows no zeros it does not need. Only `format()` or an f-string gives the string `"499.00"`.

## NCERT's exercise 1

`mySubject = "Computer Science"`. What does each line print?

| Part | `print(…)` of | Prints |
|---|---|---|
| (i) | `mySubject[0:len(mySubject)]` | `Computer Science` |
| (ii) | `mySubject[-7:-1]` | `Scienc` |
| (iii) | `mySubject[::2]` | `Cmue cec` |
| (iv) | `mySubject[len(mySubject)-1]` | `e` |
| (v) | `2*mySubject` | `Computer ScienceComputer Science` |
| (vi) | `mySubject[::-2]` | `eniSrtpo` |
| (vii) | `mySubject[:3] + mySubject[3:]` | `Computer Science` |
| (viii) | `mySubject.swapcase()` | `cOMPUTER sCIENCE` |
| (ix) | `mySubject.startswith('Comp')` | `True` |
| (x) | `mySubject.isalpha()` | `False` |

(x) is `False` because of the space: `isalpha()` needs every character to be a letter.

## NCERT's exercise 2

`myAddress = "WZ-1,New Ganga Nagar,New Delhi"`. NCERT prints its parts in two columns that are easy to misread; here they are in order. `split()` is taught in Chapter 13 and `partition()` in Chapter 14.

| Part | `print(…)` of | Prints |
|---|---|---|
| (i) | `myAddress.lower()` | `wz-1,new ganga nagar,new delhi` |
| (ii) | `myAddress.upper()` | `WZ-1,NEW GANGA NAGAR,NEW DELHI` |
| (iii) | `myAddress.count('New')` | `2` |
| (iv) | `myAddress.find('New')` | `5` |
| (v) | `myAddress.rfind('New')` | `21` |
| (vi) | `myAddress.split(',')` | `['WZ-1', 'New Ganga Nagar', 'New Delhi']` |
| (vii) | `myAddress.split(' ')` | `['WZ-1,New', 'Ganga', 'Nagar,New', 'Delhi']` |
| (viii) | `myAddress.replace('New','Old')` | `WZ-1,Old Ganga Nagar,Old Delhi` |
| (ix) | `myAddress.partition(',')` | `('WZ-1', ',', 'New Ganga Nagar,New Delhi')` |
| (x) | `myAddress.index('Agra')` | error: `ValueError: substring not found` |

(x) stops the program: `"Agra"` is not in the address, and `index()` gives a `ValueError` where `find()` would give −1.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
