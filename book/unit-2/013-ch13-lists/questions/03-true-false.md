# Chapter 13: Lists: True or false (30)

*Chapter 13 · Questions (online). One mark each. Give the reason too. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** `[1, 2]` and `[2, 1]` are equal lists. *(E · 13.1)*

**Answer.** False. *Why:* The order of the items matters.

**Q2.** A list may hold another list as an item. *(E · 13.1)*

**Answer.** True. *Why:* `["Cap", ["S", "M"]]` is a list of two items.

**Q3.** `len([])` is 0. *(E · 13.1)*

**Answer.** True. *Why:* The empty list has no items.

**Q4.** `[10, 20, 30][3]` is 30. *(E · 13.2)*

**Answer.** False. *Why:* The positions are 0, 1, 2: position 3 is an `IndexError`; 30 is at 2.

**Q5.** A slice of a list is always a list. *(E · 13.2)*

**Answer.** True. *Why:* Even a slice of one item, or of none, is a list.

**Q6.** `L[-1]` and `L[len(L) - 1]` name the same item of a non-empty list. *(M · 13.2)*

**Answer.** True. *Why:* Both name the last position.

**Q7.** `L[1.0]` gives the item at position 1. *(M · 13.2)*

**Answer.** False. *Why:* A position must be a whole number: `TypeError`.

**Q8.** `L.append(x)` gives back the new list. *(M · 13.7)*

**Answer.** False. *Why:* It changes `L` in place and gives back `None`.

**Q9.** `extend()` with a string adds each character as an item. *(M · 13.7)*

**Answer.** True. *Why:* `extend()` goes through the string character by character.

**Q10.** `insert()` with a position past the end gives an `IndexError`. *(M · 13.7)*

**Answer.** False. *Why:* It adds the item at the end.

**Q11.** `pop()` with no position removes the first item. *(E · 13.7)*

**Answer.** False. *Why:* It removes the **last** item.

**Q12.** `remove(x)` removes every item equal to `x`. *(M · 13.7)*

**Answer.** False. *Why:* Only the first; one 1 is left.

**Q13.** `sorted(L)` changes the list `L`. *(E · 13.7)*

**Answer.** False. *Why:* It gives a new sorted list; `L` is unchanged.

**Q14.** `[2, 1].sort()` gives back `None`. *(E · 13.7)*

**Answer.** True. *Why:* It sorts in place and gives back nothing.

**Q15.** `max([])` is 0. *(M · 13.7)*

**Answer.** False. *Why:* An empty list has no largest item: `ValueError`.

**Q16.** `sum(["a", "b"])` gives `"ab"`. *(M · 13.7)*

**Answer.** False. *Why:* `sum()` adds numbers only: `TypeError`.

**Q17.** After `a = [1]` and `b = a`, `b is a` is `True`. *(E · 13.4)*

**Answer.** True. *Why:* One list with two names.

**Q18.** After `a = [1]` and `b = a[:]`, `b == a` is `True` and `b is a` is `False`. *(M · 13.4)*

**Answer.** True. *Why:* The same items in a new list.

**Q19.** `a = a + [1]` changes the list `a` named before, in place. *(M · 13.4)*

**Answer.** False. *Why:* It makes a new list and moves the name `a` to it.

**Q20.** `a += [1]` changes the list in place. *(M · 13.4)*

**Answer.** True. *Why:* A second name sees the change.

**Q21.** `[0] * 3` gives `[0, 0, 0]`. *(E · 13.5)*

**Answer.** True. *Why:* Repetition.

**Q22.** `3 in [[1, 2, 3]]` is `True`. *(M · 13.5)*

**Answer.** False. *Why:* The only item is the list `[1, 2, 3]`.

**Q23.** The rows of a nested list must all have the same length. *(E · 13.8)*

**Answer.** False. *Why:* `[[1], [2, 3]]` is a list too.

**Q24.** `"a,b".split(",")` gives `["a", "b"]`. *(E · 13.9)*

**Answer.** True. *Why:* Cut at the comma.

**Q25.** `" ".join([1, 2])` gives `"1 2"`. *(M · 13.9)*

**Answer.** False. *Why:* `join()` needs strings: `TypeError`.

**Q26.** `del L` removes all the items but keeps the list named `L`. *(M · 13.3)*

**Answer.** False. *Why:* It removes the name: `L` is then a `NameError`. `L.clear()` keeps an empty list.

**Q27.** An empty list counts as `False` in an `if`. *(M · 13.1)*

**Answer.** True. *Why:* Only the empty list does.

**Q28.** `list(5)` gives `[5]`. *(M · 13.1)*

**Answer.** False. *Why:* A number cannot be gone through: `TypeError`. `[5]` is written directly.

**Q29.** `L.index(x)` gives −1 when `x` is not in `L`. *(M · 13.7)*

**Answer.** False. *Why:* It stops with a `ValueError`; −1 is what a string's `find()` gives.

**Q30.** Removing items from a list while a `for` loop goes through that list can skip items. *(M · 13.6)*

**Answer.** True. *Why:* The later items move one place left, and the loop moves on.

