# More string methods: sometimes asked

*Chapter 12 · sections 12.8 and 12.9. More examples of `swapcase()` and `istitle()`, `rfind()` and `rindex()`, a price with two decimal places, and the parts of NCERT's exercise 2 that use methods of Chapters 13 and 14.*

## `swapcase()` and `istitle()`

Section 12.8 prints both, marked *In NCERT*: NCERT teaches them though the syllabus does not name them. More examples, all new: `swapcase()` swaps capitals and small letters, so doing it twice gives the string back; `istitle()` is `True` only when every word starts with a capital and has only small letters after it. In `"2XL Kurta"` the `L` comes after the capital `X`, so the string is not in title form.

| Expression | Python gives |
|---|---|
| `"Kurta 2XL".swapcase()` | `'kURTA 2xl'` |
| `"kURTA".swapcase().swapcase()` | `'kURTA'` |
| `"Blue Kurta".istitle()` | `True` |
| `"Blue kurta".istitle()` | `False` |
| `"2XL Kurta".istitle()` | `False` |
| `"KURTA".istitle()` | `False` |
| `"Blue Kurta".swapcase().istitle()` | `False` |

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

## NCERT's exercises 1 and 2

The book prints both, rewritten: exercise 1 as **Q22** (the lines of `s = "Online Order"`) and the string-method parts of exercise 2 as **Q15** (an address in Pune), each with its answer. Three parts of exercise 2 use methods taught later: `split()` in Chapter 13 and `partition()` in Chapter 14. Here they are, on NCERT's own string `myAddress = "WZ-1,New Ganga Nagar,New Delhi"`, so that you can see now what they give.

| Part | `print(…)` of | Prints |
|---|---|---|
| (vi) | `myAddress.split(',')` | `['WZ-1', 'New Ganga Nagar', 'New Delhi']` |
| (vii) | `myAddress.split(' ')` | `['WZ-1,New', 'Ganga', 'Nagar,New', 'Delhi']` |
| (ix) | `myAddress.partition(',')` | `('WZ-1', ',', 'New Ganga Nagar,New Delhi')` |

`split()` gives a **list** of the parts between the commas (or the spaces); `partition()` gives a **tuple** of three parts: before the first comma, the comma, and the rest.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
