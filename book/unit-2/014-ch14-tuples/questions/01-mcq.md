# Chapter 14: Tuples: Multiple-choice questions (45)

*Chapter 14 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Which of these makes an empty tuple? (a) `{}` (b) `[]` (c) `()` (d) `(,)` *(E · 14.2)*

**Answer.** (c) `()`. *Why:* `()` is the empty tuple; `[]` is an empty list, `{}` an empty dictionary, and `(,)` is a `SyntaxError`.

**Q2.** Which of these is a tuple of **one** item? (a) `(7,)` (b) `[7]` (c) `(7)` (d) `("7")` *(E · 14.2)*

**Answer.** (a) `(7,)`. *Why:* Only the comma makes a one-item tuple; `(7)` is an int and `("7")` a string.

**Q3.** `type(("Pune"))` is: (a) `<class 'str'>` (b) `<class 'list'>` (c) `Error` (d) `<class 'tuple'>` *(E · 14.2)*

**Answer.** (a) `<class 'str'>`. *Why:* Brackets without a comma only group: it is the string.

**Q4.** `x = 3, 4` makes `x`: (a) `7` (b) `(3, 4)` (c) `[3, 4]` (d) `3` *(E · 14.2)*

**Answer.** (b) `(3, 4)`. *Why:* Values with commas are packed into a tuple, with or without brackets.

**Q5.** `tuple("Goa")` gives: (a) `Error` (b) `('Goa',)` (c) `('G', 'o', 'a')` (d) `'Goa'` *(E · 14.2)*

**Answer.** (c) `('G', 'o', 'a')`. *Why:* `tuple()` makes each character of a string an item.

**Q6.** `tuple([5, 6])` gives: (a) `[5, 6]` (b) `Error` (c) `([5, 6],)` (d) `(5, 6)` *(E · 14.2)*

**Answer.** (d) `(5, 6)`. *Why:* Each item of the list becomes an item of the tuple.

**Q7.** `tuple(range(2, 9, 3))` gives: (a) `(2, 9, 3)` (b) `(2, 5, 8, 9)` (c) `(5, 8)` (d) `(2, 5, 8)` *(E · 14.2)*

**Answer.** (d) `(2, 5, 8)`. *Why:* From 2 in steps of 3 while less than 9.

**Q8.** `tuple(7)` gives: (a) `(7,)` (b) `(7)` (c) `()` (d) `TypeError` *(M · 14.2)*

**Answer.** (d) `TypeError`. *Why:* A number cannot be gone through item by item.

**Q9.** For `k = ("Red", "Blue", "Green", "Black")`, `k[2]` is: (a) `Error` (b) `'Blue'` (c) `'Green'` (d) `'Black'` *(E · 14.3)*

**Answer.** (c) `'Green'`. *Why:* Positions start at 0: Red 0, Blue 1, Green 2.

**Q10.** For `k = ("Red", "Blue", "Green", "Black")`, `k[-4]` is: (a) `'Blue'` (b) `IndexError` (c) `'Red'` (d) `'Black'` *(M · 14.3)*

**Answer.** (c) `'Red'`. *Why:* For four items, −4 is the first.

**Q11.** For `k = ("Red", "Blue", "Green", "Black")`, which gives an error? (a) `k[-1]` (b) `k[4]` (c) `k[2:9]` (d) `k[3]` *(E · 14.3)*

**Answer.** (b) `k[4]`. *Why:* The positions are 0 to 3; a slice never gives an error.

**Q12.** For `k = ("Red", "Blue", "Green", "Black")`, `k[1:3]` is: (a) `('Blue', 'Green')` (b) `['Blue', 'Green']` (c) `('Blue', 'Green', 'Black')` (d) `'Blue'` *(E · 14.3)*

**Answer.** (a) `('Blue', 'Green')`. *Why:* Positions 1 and 2, in a new tuple.

**Q13.** For `k = ("Red", "Blue", "Green", "Black")`, `k[::-2]` is: (a) `('Blue', 'Red')` (b) `('Black', 'Blue')` (c) `('Red', 'Green')` (d) `('Black', 'Green')` *(M · 14.3)*

**Answer.** (b) `('Black', 'Blue')`. *Why:* From the end, every second item: positions 3 and 1.

**Q14.** For `k = ("Red", "Blue", "Green", "Black")`, `k[3:3]` is: (a) `None` (b) `IndexError` (c) `()` (d) `('Black',)` *(M · 14.3)*

**Answer.** (c) `()`. *Why:* It starts and stops at the same place: nothing is taken.

**Q15.** For `k = ("Red", "Blue", "Green", "Black")`, `k[2:3]` is: (a) `('Green',)` (b) `['Green']` (c) `('Green')` (d) `'Green'` *(M · 14.3)*

**Answer.** (a) `('Green',)`. *Why:* A slice of one item is a tuple, written with its comma.

**Q16.** `(1, 2) + (3, 4)` gives: (a) `(4, 6)` (b) `(1, 2, 3, 4)` (c) `((1, 2), (3, 4))` (d) `Error` *(E · 14.3)*

**Answer.** (b) `(1, 2, 3, 4)`. *Why:* `+` joins the items into a new tuple.

**Q17.** `(0,) * 3` gives: (a) `(3,)` (b) `(0,)` (c) `(0, 0, 0)` (d) `0` *(E · 14.3)*

**Answer.** (c) `(0, 0, 0)`. *Why:* Repetition of the items.

**Q18.** `("a", "b") + "c"` gives: (a) `TypeError` (b) `'abc'` (c) `('a', 'b', 'c')` (d) `('abc',)` *(M · 14.3)*

**Answer.** (a) `TypeError`. *Why:* A tuple joins only a tuple.

**Q19.** `"Go" in ("Goa", "Agra")` gives: (a) `False` (b) `1` (c) `Error` (d) `True` *(M · 14.3)*

**Answer.** (a) `False`. *Why:* `in` compares whole items; `"Go"` is only part of `"Goa"`.

**Q20.** `len((1, 2) * 3)` is: (a) `2` (b) `3` (c) `6` (d) `9` *(M · 14.3)*

**Answer.** (c) `6`. *Why:* Three copies of two items.

**Q21.** `len(((1, 2),) * 3)` is: (a) `1` (b) `2` (c) `3` (d) `6` *(H · 14.3)*

**Answer.** (c) `3`. *Why:* The one item, the tuple `(1, 2)`, is repeated three times.

**Q22.** Which of these is refused for `t = (1, 2, 3)`? (a) `t[0] = 9` (b) `t * 2` (c) `t[0]` (d) `t + (4,)` *(E · 14.4)*

**Answer.** (a) `t[0] = 9`. *Why:* A tuple's items cannot be replaced.

**Q23.** `(5, 6).append(7)` stops with: (a) `AttributeError` (b) `IndexError` (c) `ValueError` (d) `TypeError` *(M · 14.4)*

**Answer.** (a) `AttributeError`. *Why:* A tuple has no method `append()`.

**Q24.** After `p = (4, 5)`, `q = p` and `p = p * 2`, `q` is: (a) `(8, 10)` (b) `(4, 5, 4, 5)` (c) `(4, 5)` (d) `Error` *(M · 14.4)*

**Answer.** (c) `(4, 5)`. *Why:* `*` made a new tuple; `q` still names the first.

**Q25.** After `t = ("a", "b")` and `t = t + ("c",)`, `len(t)` is: (a) `3` (b) `2` (c) `1` (d) `Error` *(E · 14.4)*

**Answer.** (a) `3`. *Why:* `+` made a new tuple of three items, and `t` now names it.

**Q26.** After `t = (1, [2])` and `t[1].append(3)`, `t` is: (a) `(1, [2], 3)` (b) `Error` (c) `(1, [2])` (d) `(1, [2, 3])` *(H · 14.4)*

**Answer.** (d) `(1, [2, 3])`. *Why:* The list inside the tuple can change.

**Q27.** For `n = (4, 9, 4, 1)`, `n.count(4)` is: (a) `2` (b) `4` (c) `0` (d) `1` *(E · 14.5)*

**Answer.** (a) `2`. *Why:* Two items equal 4.

**Q28.** For `n = (4, 9, 4, 1)`, `n.index(4)` is: (a) `0` (b) `2` (c) `(0, 2)` (d) `4` *(E · 14.5)*

**Answer.** (a) `0`. *Why:* The position of the **first** 4.

**Q29.** For `n = (4, 9, 4, 1)`, `sorted(n)` gives: (a) `None` (b) `(1, 4, 4, 9)` (c) `[1, 4, 4, 9]` (d) `[9, 4, 4, 1]` *(M · 14.5)*

**Answer.** (c) `[1, 4, 4, 9]`. *Why:* `sorted()` always gives a list.

**Q30.** For `n = (4, 9, 4, 1)`, `sum(n) / len(n)` is: (a) `18` (b) `4.0` (c) `4` (d) `4.5` *(E · 14.5)*

**Answer.** (d) `4.5`. *Why:* 18 ÷ 4 = 4.5.

**Q31.** `max(("Pune", "Agra", "ooty"))` gives: (a) `'Agra'` (b) `'ooty'` (c) `Error` (d) `'Pune'` *(H · 14.5)*

**Answer.** (b) `'ooty'`. *Why:* Small letters come after every capital.

**Q32.** How many methods does a tuple have? (a) `0` (b) `2` (c) `11` (d) `5` *(E · 14.5)*

**Answer.** (b) `2`. *Why:* Only `count()` and `index()`.

**Q33.** `min(())` stops with: (a) `0` (b) `TypeError` (c) `ValueError` (d) `IndexError` *(M · 14.5)*

**Answer.** (c) `ValueError`. *Why:* An empty tuple has no smallest item.

**Q34.** After `a, b = (8, 3)`, `a - b` is: (a) `(5,)` (b) `Error` (c) `5` (d) `-5` *(E · 14.6)*

**Answer.** (c) `5`. *Why:* Unpacking: `a` is 8, `b` is 3.

**Q35.** `a, b, c = (1, 2)` stops with: (a) `ValueError` (b) `IndexError` (c) `NameError` (d) `TypeError` *(M · 14.6)*

**Answer.** (a) `ValueError`. *Why:* Not enough values to unpack: three names, two items.

**Q36.** After `x, y = "OK"`, `y` is: (a) `'O'` (b) `'K'` (c) `'OK'` (d) `Error` *(M · 14.6)*

**Answer.** (b) `'K'`. *Why:* A string is a sequence: one character each.

**Q37.** After `p = 4`, `q = 7` and `p, q = q, p`, `p` is: (a) `(7, 4)` (b) `4` (c) `7` (d) `11` *(E · 14.6)*

**Answer.** (c) `7`. *Why:* The swap.

**Q38.** `divmod(17, 5)` gives: (a) `3.4` (b) `[3, 2]` (c) `(3, 2)` (d) `(2, 3)` *(E · 14.6)*

**Answer.** (c) `(3, 2)`. *Why:* 17 // 5 is 3 and 17 % 5 is 2.

**Q39.** For `T = ((1, 2), (3, 4, 5))`, `T[1][2]` is: (a) `4` (b) `5` (c) `Error` (d) `2` *(E · 14.7)*

**Answer.** (b) `5`. *Why:* Row 1, item 2.

**Q40.** `len(((1, 2), (3, 4), 5, ()))` is: (a) `4` (b) `5` (c) `6` (d) `7` *(M · 14.7)*

**Answer.** (a) `4`. *Why:* Four items; an inner tuple, even an empty one, is one item.

**Q41.** `"a-b-c".partition("-")` gives: (a) `('a-b', '-', 'c')` (b) `('a', '-', 'b-c')` (c) `['a', 'b', 'c']` (d) `('a', 'b', 'c')` *(E · 14.8)*

**Answer.** (b) `('a', '-', 'b-c')`. *Why:* Only the first `-` cuts; three strings.

**Q42.** `"abc".partition("x")` gives: (a) `('abc',)` (b) `Error` (c) `('abc', '', '')` (d) `('', '', 'abc')` *(M · 14.8)*

**Answer.** (c) `('abc', '', '')`. *Why:* No separator: the whole string, then two empty strings.

**Q43.** `type("a:b".partition(":"))` is: (a) `<class 'tuple'>` (b) `<class 'str'>` (c) `<class 'dict'>` (d) `<class 'list'>` *(E · 14.8)*

**Answer.** (a) `<class 'tuple'>`. *Why:* `partition()` gives a tuple.

**Q44.** Which suits a tuple better than a list? (a) The songs of a playlist being edited (b) The latitude and longitude of a city (c) The items in a cart (d) Orders waiting to be packed *(E · 14.10)*

**Answer.** (b) The latitude and longitude of a city. *Why:* A fixed pair that must not change; the others grow and shrink.

**Q45.** Which of these can be a dictionary key? (a) `{1: 2}` (b) `[1, 2]` (c) `[(1, 2)]` (d) `(1, 2)` *(M · 14.10)*

**Answer.** (d) `(1, 2)`. *Why:* A key must never change: a tuple of numbers cannot; lists and dictionaries can (Chapter 15).

