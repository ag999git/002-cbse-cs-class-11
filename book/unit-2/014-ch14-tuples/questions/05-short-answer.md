# Chapter 14: Tuples: Short-answer questions (25)

*Chapter 14 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** What is a tuple? How is it written? [2] *(E · 14.1)*

**Answer.** A sequence of items under one name that cannot be changed once made. It is written in round brackets with commas between the items: `("Red", "Blue")`.

**Q2.** Give two differences between a list and a tuple. [2] *(E · 14.10)*

**Answer.** A list is written in square brackets and can be changed (mutable); a tuple is written in round brackets and cannot be changed (immutable). A list has 11 methods; a tuple has only `count()` and `index()`.

**Q3.** What is the difference between `(6)` and `(6,)`? [2] *(E · 14.2)*

**Answer.** `(6)` is the number 6 in grouping brackets, an `int`; `(6,)` is a tuple of one item, made by the comma.

**Q4.** What is the type of `t` after `t = 7,`, and after `t = (7)`? Explain. [2] *(E · 14.2)*

**Answer.** `t = 7,` makes a tuple of one item, `(7,)`: the comma makes it. `t = (7)` makes the int 7: brackets alone only group.

**Q5.** What does `tuple("12 3")` give, and why is it not `(12, 3)`? [2] *(M · 14.2)*

**Answer.** `('1', '2', ' ', '3')`: `tuple()` of a string gives every character, the space too. Use `split()` and `int()` for numbers.

**Q6.** For `w = ("Mon", "Tue", "Wed")`, what is the difference between `w[1]` and `w[1:2]`? [2] *(M · 14.3)*

**Answer.** `w[1]` is the item, the string `'Tue'`; `w[1:2]` is a slice, the tuple `('Tue',)`.

**Q7.** What does "immutable" mean for a tuple? Give an example. [2] *(E · 14.4)*

**Answer.** Its items cannot be replaced, deleted or added after it is made: after `t = (1, 2)`, `t[0] = 5` is a `TypeError`.

**Q8.** Why is `t * 2` allowed for a tuple `t`, while `t[0] = 2` is not? [2] *(M · 14.4)*

**Answer.** `t * 2` makes a **new** tuple and changes nothing; `t[0] = 2` would change the tuple itself, which a tuple does not allow.

**Q9.** Write two ways to "change" the last item of `t = (2, 4, 6)` to 8. [2] *(M · 14.4)*

**Answer.** `L = list(t)`, `L[-1] = 8`, `t = tuple(L)`; or `t = t[:-1] + (8,)`. Both make a new tuple `(2, 4, 8)`.

**Q10.** Why does `t = (1, [2]); t[1].append(3)` work although `t` is a tuple? [2] *(H · 14.4)*

**Answer.** Item 1 is a list, which can change; the tuple still holds the same list, so the tuple itself is not changed.

**Q11.** Why does a tuple have only two methods? [2] *(E · 14.5)*

**Answer.** `count()` and `index()` only read; every other list method would change the tuple, which is not allowed.

**Q12.** What is the difference between `count()` and `index()` when the value is not there? [2] *(M · 14.5)*

**Answer.** `count()` gives 0; `index()` stops the program with a `ValueError`. Test with `in` before `index()`.

**Q13.** How do you get a sorted tuple from a tuple `t`? [2] *(E · 14.5)*

**Answer.** `tuple(sorted(t))`: `sorted()` gives a list, and `tuple()` makes a tuple of it.

**Q14.** What is packing and unpacking? Give one example of each. [2] *(E · 14.6)*

**Answer.** Packing puts several values into one tuple: `p = 28.6, 77.2`. Unpacking gives the items to as many names: `lat, lon = p`.

**Q15.** Swap the values of `x` and `y` in one line. Why does it work? [2] *(E · 14.6)*

**Answer.** `x, y = y, x`. The right side is packed into a tuple of the two old values first, then unpacked into the names.

**Q16.** What does the message "not enough values to unpack (expected 3, got 2)" tell you? [2] *(M · 14.6)*

**Answer.** The left side has 3 names, but the right side has only 2 items.

**Q17.** What does `divmod()` give? Use it to turn 250 minutes into hours and minutes. [2] *(M · 14.6)*

**Answer.** A tuple of the quotient and the remainder: `h, m = divmod(250, 60)` gives 4 and 10: 4 hours 10 minutes.

**Q18.** What is a nested tuple? How is one item read? [2] *(E · 14.7)*

**Answer.** A tuple whose items are tuples: `T = ((1, 2), (3, 4))`. `T[1][0]` picks row 1, then its item 0: 3.

**Q19.** How does `for name, mark in T:` work for `T = (("Asha", 67), ("Ravi", 91))`? [2] *(M · 14.7)*

**Answer.** Each record is unpacked into the two names at every iteration: first `name` is `"Asha"` and `mark` 67.

**Q20.** Give two differences between `partition()` and `split()`. [2] *(E · 14.8)*

**Answer.** `partition()` gives a tuple of exactly three strings and cuts at the first separator only; `split()` gives a list and cuts at every separator.

**Q21.** What does `"ab".partition("-")` give, and why is it safe to unpack? [2] *(M · 14.8)*

**Answer.** `('ab', '', '')`: always three strings, so `x, s, y = ...` never fails.

**Q22.** Why does a program that reads values into a tuple join a one-item tuple at each step? [2] *(M · 14.9)*

**Answer.** A tuple cannot grow; `t = t + (v,)` makes a new tuple with the new value at the end.

**Q23.** Why does "the largest so far" start at the first item, not at 0? [2] *(M · 14.9)*

**Answer.** If every number were negative, a start of 0 would stay the largest, though 0 is not an item.

**Q24.** When would you choose a list and when a tuple? Give one example of each. [2] *(E · 14.10)*

**Answer.** A list for a group that will change (a playlist being edited); a tuple for a fixed record (a date of birth).

**Q25.** Why can a tuple be a dictionary key, but a list cannot? [2] *(M · 14.10)*

**Answer.** A key must never change, and a tuple cannot change; a list can.

