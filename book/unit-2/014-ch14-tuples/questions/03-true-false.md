# Chapter 14: Tuples: True or false (30)

*Chapter 14 · Questions (online). One mark each. Give the reason too. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** `(1, 2)` and `(2, 1)` are equal tuples. *(E · 14.1)*

**Answer.** False. *Why:* The order of the items matters.

**Q2.** A tuple may hold items of different types. *(E · 14.1)*

**Answer.** True. *Why:* `("Pune", 411001, True)` holds a string, an int and a bool.

**Q3.** `(9)` is a tuple of one item. *(E · 14.2)*

**Answer.** False. *Why:* Without a comma it is the number 9.

**Q4.** `9,` is a tuple of one item. *(M · 14.2)*

**Answer.** True. *Why:* The comma makes the tuple, even without brackets.

**Q5.** `tuple("")` is the empty tuple. *(M · 14.2)*

**Answer.** True. *Why:* The empty string has no characters.

**Q6.** The brackets make a tuple, not the commas. *(E · 14.2)*

**Answer.** False. *Why:* The commas make it: `t = 1, 2` is a tuple.

**Q7.** A slice of a tuple is a tuple. *(E · 14.3)*

**Answer.** True. *Why:* Even a slice of one item.

**Q8.** `(1, 2, 3)[5:]` gives an `IndexError`. *(M · 14.3)*

**Answer.** False. *Why:* A slice past the end is the empty tuple.

**Q9.** `("a",) * 3` gives `("aaa",)`. *(E · 14.3)*

**Answer.** False. *Why:* It repeats the item: `('a', 'a', 'a')`.

**Q10.** A `for` loop can go through the items of a tuple. *(E · 14.3)*

**Answer.** True. *Why:* A tuple is a sequence, traversed like a list.

**Q11.** `t[0] = 5` changes the first item of a tuple `t`. *(E · 14.4)*

**Answer.** False. *Why:* It is a `TypeError`: a tuple is immutable.

**Q12.** `del t` removes the name `t`, not the tuple it named. *(M · 14.4)*

**Answer.** True. *Why:* A second name tied to the same tuple still shows it.

**Q13.** `t = t + (5,)` changes the tuple that `t` named. *(M · 14.4)*

**Answer.** False. *Why:* It makes a new tuple and moves `t`; a second name still shows the old one.

**Q14.** A list inside a tuple can be changed. *(H · 14.4)*

**Answer.** True. *Why:* The tuple still holds the same list; the list changed.

**Q15.** A tuple has a `sort()` method. *(E · 14.5)*

**Answer.** False. *Why:* Use `sorted()`, which gives a list.

**Q16.** `sorted()` of a tuple gives a tuple. *(E · 14.5)*

**Answer.** False. *Why:* It gives a list.

**Q17.** `max((3, "a"))` is `"a"`. *(M · 14.5)*

**Answer.** False. *Why:* A number and a string cannot be compared: `TypeError`.

**Q18.** `(5, 6, 5).count(7)` is 0. *(E · 14.5)*

**Answer.** True. *Why:* `count()` of a value that is not there is 0.

**Q19.** `(5, 6).index(7)` is −1. *(M · 14.5)*

**Answer.** False. *Why:* It stops with a `ValueError`.

**Q20.** In `a, b = b, a`, the right side is worked out before either name changes. *(M · 14.6)*

**Answer.** True. *Why:* That is why the swap needs no third name.

**Q21.** `a, b = (1, 2, 3)` gives `a` 1 and `b` 2. *(M · 14.6)*

**Answer.** False. *Why:* Three items, two names: `ValueError`.

**Q22.** A list can be unpacked into names. *(M · 14.6)*

**Answer.** True. *Why:* Any sequence can be unpacked.

**Q23.** `divmod(20, 6)` gives `(3, 2)`. *(E · 14.6)*

**Answer.** True. *Why:* 20 // 6 is 3; 20 % 6 is 2.

**Q24.** In `T[1][0]`, the first index picks a row and the second an item in it. *(E · 14.7)*

**Answer.** True. *Why:* Read from the left.

**Q25.** `len((1, (2, 3)))` is 3. *(M · 14.7)*

**Answer.** False. *Why:* The inner tuple is one item: 2.

**Q26.** `partition()` cuts at every separator. *(E · 14.8)*

**Answer.** False. *Why:* Only at the first; `split()` cuts at every one.

**Q27.** `"a,b".partition(",")` gives a list. *(E · 14.8)*

**Answer.** False. *Why:* A tuple of three strings.

**Q28.** A tuple can be a dictionary key and a list cannot. *(M · 14.10)*

**Answer.** True. *Why:* A key must never change (Chapter 15).

**Q29.** The empty tuple counts as `False` in an `if`. *(M · 14.1)*

**Answer.** True. *Why:* Like the empty list and string.

**Q30.** `type(("x"))` is `str`. *(M · 14.2)*

**Answer.** True. *Why:* Without a comma the brackets only group: it is the string.

