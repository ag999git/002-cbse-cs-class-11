# Chapter 13: Lists: Multiple-choice questions (40)

*Chapter 13 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** `len(["Pune", "Goa", ""])` is: (a) `2` (b) `3` (c) `4` (d) `Error` *(E · 13.1)*

**Answer.** (b) `3`. *Why:* The empty string is an item too: three items.

**Q2.** Which of these is an empty list? (a) `{}` (b) `[]` (c) `()` (d) `""` *(E · 13.1)*

**Answer.** (b) `[]`. *Why:* Square brackets make a list; `{}` is an empty dictionary (Chapter 15), `()` an empty tuple (Chapter 14), `""` the empty string.

**Q3.** For `cities = ["Agra", "Pune", "Kochi", "Ooty"]`, `cities[1]` is: (a) `'Agra'` (b) `'Pune'` (c) `'Kochi'` (d) `Error` *(E · 13.2)*

**Answer.** (b) `'Pune'`. *Why:* Positions start at 0: Agra 0, Pune 1.

**Q4.** For `cities = ["Agra", "Pune", "Kochi", "Ooty"]`, `cities[-1]` is: (a) `'Agra'` (b) `'Kochi'` (c) `'Ooty'` (d) `Error` *(E · 13.2)*

**Answer.** (c) `'Ooty'`. *Why:* −1 is always the last item.

**Q5.** For `cities = ["Agra", "Pune", "Kochi", "Ooty"]`, which gives an error? (a) `cities[3]` (b) `cities[-4]` (c) `cities[4]` (d) `cities[1:9]` *(M · 13.2)*

**Answer.** (c) `cities[4]`. *Why:* Four items have the positions 0 to 3 and −4 to −1; a slice never gives an error.

**Q6.** For `cities = ["Agra", "Pune", "Kochi", "Ooty"]`, `cities[1:3]` is: (a) `['Pune', 'Kochi']` (b) `['Pune', 'Kochi', 'Ooty']` (c) `['Agra', 'Pune', 'Kochi']` (d) `'Pune'` *(E · 13.2)*

**Answer.** (a) `['Pune', 'Kochi']`. *Why:* Positions 1 and 2; the stop, 3, is left out.

**Q7.** For `cities = ["Agra", "Pune", "Kochi", "Ooty"]`, `cities[::-2]` is: (a) `['Ooty', 'Pune']` (b) `['Agra', 'Kochi']` (c) `['Ooty', 'Kochi']` (d) `['Pune', 'Agra']` *(M · 13.2)*

**Answer.** (a) `['Ooty', 'Pune']`. *Why:* From the end, every second item: positions 3 and 1.

**Q8.** For `cities = ["Agra", "Pune", "Kochi", "Ooty"]`, `type(cities[0:1])` is: (a) `<class 'str'>` (b) `<class 'list'>` (c) `<class 'int'>` (d) `Error` *(M · 13.2)*

**Answer.** (b) `<class 'list'>`. *Why:* A slice is a list, even of one item; `cities[0]` would be a string.

**Q9.** `list("Goa")` gives: (a) `['Goa']` (b) `['G', 'o', 'a']` (c) `'Goa'` (d) `Error` *(E · 13.1)*

**Answer.** (b) `['G', 'o', 'a']`. *Why:* `list()` makes each character of a string an item.

**Q10.** `list(range(3, 10, 3))` gives: (a) `[3, 6, 9]` (b) `[3, 6, 9, 10]` (c) `[3, 10, 3]` (d) `[6, 9]` *(E · 13.1)*

**Answer.** (a) `[3, 6, 9]`. *Why:* From 3, in steps of 3, while less than 10.

**Q11.** `[2, 4] + [6]` gives: (a) `[8, 10]` (b) `[2, 4, 6]` (c) `[2, 4, [6]]` (d) `Error` *(E · 13.5)*

**Answer.** (b) `[2, 4, 6]`. *Why:* `+` joins the two lists into a new list.

**Q12.** `[0] * 4` gives: (a) `[0]` (b) `[0, 0, 0, 0]` (c) `[4]` (d) `0` *(E · 13.5)*

**Answer.** (b) `[0, 0, 0, 0]`. *Why:* `*` repeats the items: a quick row of four counters.

**Q13.** `"Goa" in ["Agra", "Goa"]` gives: (a) `True` (b) `False` (c) `1` (d) `Error` *(E · 13.5)*

**Answer.** (a) `True`. *Why:* `"Goa"` is one of the items.

**Q14.** `"Go" in ["Agra", "Goa"]` gives: (a) `True` (b) `False` (c) `1` (d) `Error` *(M · 13.5)*

**Answer.** (b) `False`. *Why:* `in` compares whole items; `"Go"` is part of an item, not an item.

**Q15.** After `t = [5, 8]` and `t.append([1, 2])`, `len(t)` is: (a) `2` (b) `3` (c) `4` (d) `Error` *(M · 13.7)*

**Answer.** (b) `3`. *Why:* `append()` adds the list as one item.

**Q16.** After `t = [5, 8]` and `t.extend([1, 2])`, `len(t)` is: (a) `2` (b) `3` (c) `4` (d) `Error` *(M · 13.7)*

**Answer.** (c) `4`. *Why:* `extend()` adds each item.

**Q17.** For `m = [4, 9, 4, 1]`, `m.index(4)` is: (a) `0` (b) `2` (c) `4` (d) `[0, 2]` *(E · 13.7)*

**Answer.** (a) `0`. *Why:* The position of the **first** 4.

**Q18.** For `m = [4, 9, 4, 1]`, `m.count(4)` is: (a) `1` (b) `2` (c) `4` (d) `0` *(E · 13.7)*

**Answer.** (b) `2`. *Why:* Two items are equal to 4.

**Q19.** For `m = [4, 9, 4, 1]`, after `m.remove(4)`, `m` is: (a) `[9, 1]` (b) `[9, 4, 1]` (c) `[4, 9, 4]` (d) `[4, 9, 1]` *(M · 13.7)*

**Answer.** (b) `[9, 4, 1]`. *Why:* `remove()` removes only the first 4.

**Q20.** For `m = [4, 9, 4, 1]`, `x = m.pop()` makes `x`: (a) `4` (b) `1` (c) `None` (d) `[4, 9, 4]` *(E · 13.7)*

**Answer.** (b) `1`. *Why:* `pop()` removes the last item and gives it back.

**Q21.** For `m = [4, 9, 4, 1]`, `m.pop(1)` gives: (a) `4` (b) `9` (c) `None` (d) `Error` *(E · 13.7)*

**Answer.** (b) `9`. *Why:* The item at position 1.

**Q22.** For `m = [4, 9, 4, 1]`, after `m.insert(2, 7)`, `m` is: (a) `[4, 9, 7, 4, 1]` (b) `[4, 7, 9, 4, 1]` (c) `[4, 9, 4, 7, 1]` (d) `[4, 9, 7, 1]` *(M · 13.7)*

**Answer.** (a) `[4, 9, 7, 4, 1]`. *Why:* 7 goes before the item at position 2; nothing is replaced.

**Q23.** `sorted([30, 5, 12])` gives: (a) `[5, 12, 30]` (b) `[30, 12, 5]` (c) `None` (d) `[30, 5, 12]` *(E · 13.7)*

**Answer.** (a) `[5, 12, 30]`. *Why:* A new list, smallest first.

**Q24.** `max(["Pune", "Agra", "Ooty"])` gives: (a) `'Agra'` (b) `'Ooty'` (c) `'Pune'` (d) `Error` *(M · 13.7)*

**Answer.** (c) `'Pune'`. *Why:* Strings compare by their first different character: P is after O and A.

**Q25.** `min([3, -7, 0])` gives: (a) `0` (b) `3` (c) `-7` (d) `7` *(E · 13.7)*

**Answer.** (c) `-7`. *Why:* The smallest number.

**Q26.** `sum([2.5, 1.5, 4])` gives: (a) `8` (b) `8.0` (c) `7.5` (d) `Error` *(M · 13.7)*

**Answer.** (b) `8.0`. *Why:* A float in the sum makes the total a float.

**Q27.** Which of these is a method, not a function? (a) `len()` (b) `sorted()` (c) `append()` (d) `max()` *(E · 13.7)*

**Answer.** (c) `append()`. *Why:* A method is written after the list with a dot: `L.append(x)`.

**Q28.** Which of these does **not** change the list `L`? (a) `L.sort()` (b) `sorted(L)` (c) `L.reverse()` (d) `L.clear()` *(E · 13.7)*

**Answer.** (b) `sorted(L)`. *Why:* `sorted()` is a function: it gives a new list.

**Q29.** After `a = [5, 6]`, `b = a` and `b.insert(0, 4)`, `a` is: (a) `[5, 6]` (b) `[4, 5, 6]` (c) `[4]` (d) `Error` *(M · 13.4)*

**Answer.** (b) `[4, 5, 6]`. *Why:* `b` is a second name for the same list.

**Q30.** After `a = [1, 2]`, `b = a[:]` and `b.append(3)`, `a` is: (a) `[1, 2]` (b) `[1, 2, 3]` (c) `[3]` (d) `Error` *(M · 13.4)*

**Answer.** (a) `[1, 2]`. *Why:* `a[:]` is a copy: only the copy changes.

**Q31.** After `a = [1, 2]` and `b = list(a)`, `a is b` is: (a) `True` (b) `False` (c) `None` (d) `Error` *(M · 13.4)*

**Answer.** (b) `False`. *Why:* `list(a)` makes a new list.

**Q32.** After `a = [1, 2]` and `b = list(a)`, `a == b` is: (a) `True` (b) `False` (c) `None` (d) `Error` *(M · 13.4)*

**Answer.** (a) `True`. *Why:* The two lists hold the same items.

**Q33.** `[[1, 2], [3, 4]][1][0]` is: (a) `1` (b) `2` (c) `3` (d) `4` *(E · 13.8)*

**Answer.** (c) `3`. *Why:* Row 1 is `[3, 4]`; its item 0 is 3.

**Q34.** `len([[1, 2], [3, 4], []])` is: (a) `2` (b) `3` (c) `4` (d) `5` *(M · 13.8)*

**Answer.** (b) `3`. *Why:* Three rows; the empty row is an item too.

**Q35.** `"10-12-2026".split("-")` gives: (a) `['10', '12', '2026']` (b) `[10, 12, 2026]` (c) `['10-12-2026']` (d) `'10 12 2026'` *(E · 13.9)*

**Answer.** (a) `['10', '12', '2026']`. *Why:* The pieces are strings, cut at each hyphen.

**Q36.** `"+".join(["a", "b", "c"])` gives: (a) `'a+b+c'` (b) `'+a+b+c+'` (c) `['a+b+c']` (d) `Error` *(E · 13.9)*

**Answer.** (a) `'a+b+c'`. *Why:* The glue goes only between the pieces.

**Q37.** `[1, 2] * 0` gives: (a) `[1, 2]` (b) `[]` (c) `0` (d) `Error` *(M · 13.5)*

**Answer.** (b) `[]`. *Why:* Zero copies: the empty list.

**Q38.** `[1, 2, 3][5:]` gives: (a) `[]` (b) `[3]` (c) `IndexError` (d) `None` *(M · 13.2)*

**Answer.** (a) `[]`. *Why:* A slice past the end is the empty list, not an error.

**Q39.** `bool([0])` is: (a) `True` (b) `False` (c) `0` (d) `Error` *(M · 13.1)*

**Answer.** (a) `True`. *Why:* Only the empty list counts as `False`; `[0]` has an item.

**Q40.** After `g = [3, 1, 2]` and `g.reverse()`, `g` is: (a) `[1, 2, 3]` (b) `[2, 1, 3]` (c) `[3, 2, 1]` (d) `None` *(M · 13.7)*

**Answer.** (b) `[2, 1, 3]`. *Why:* `reverse()` turns the order round; it does not sort.

