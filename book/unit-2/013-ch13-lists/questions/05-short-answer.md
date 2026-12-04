# Chapter 13: Lists: Short-answer questions (25)

*Chapter 13 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** What is a list? How is it written? [2] *(E · 13.1)*

**Answer.** A row of values kept under one name. It is written in square brackets, with commas between the items: `["Agra", "Pune"]`.

**Q2.** What is the difference between `[]` and `[0]`? [2] *(E · 13.1)*

**Answer.** `[]` is the empty list, with no items (length 0, counts as `False`); `[0]` has one item, the number 0 (length 1, counts as `True`).

**Q3.** Why do positions start at 0? [2] *(E · 13.2)*

**Answer.** A position counts the steps from the start of the list: the first item is 0 steps from the start.

**Q4.** For `t = [31, 28, 35]`, what is the difference between `t[1]` and `t[1:2]`? [2] *(M · 13.2)*

**Answer.** `t[1]` is the item, the number 28; `t[1:2]` is a slice, a new list of one item, `[28]`.

**Q5.** Explain "mutable" with a list and a string. [2] *(E · 13.3)*

**Answer.** `L = [1, 2]`, then `L[0] = 5`, changes the list itself: a list is mutable. `s = "ab"`, then `s[0] = "x"`, is a `TypeError`: a string is immutable.

**Q6.** What happens to the later items when `del L[1]` runs? [2] *(E · 13.3)*

**Answer.** The item at position 1 is removed, and every later item moves one place left: its position goes down by 1.

**Q7.** What is an alias? Give an example. [2] *(E · 13.4)*

**Answer.** A second name for the same list. After `a = [1]` and `b = a`, `b` is an alias of `a`: `b.append(2)` is seen through `a`.

**Q8.** Name three ways to copy a list `L`. [2] *(E · 13.4)*

**Answer.** `L[:]`, `list(L)` and `L.copy()`; each makes a new list with the same items.

**Q9.** What do `==` and `is` ask about two lists? [2] *(M · 13.4)*

**Answer.** `==`: do they hold the same items in the same order? `is`: are they the same list? A copy is `==` but not `is`.

**Q10.** Why does `L + 5` fail for a list `L`? Correct it. [2] *(E · 13.5)*

**Answer.** `+` joins a list only to a list: `TypeError`. Write `L + [5]` (a new list) or `L.append(5)` (in place).

**Q11.** Why is `"Ag" in ["Agra"]` `False`? [2] *(M · 13.5)*

**Answer.** `in` compares whole items with `==`; `"Ag"` is part of the string `"Agra"`, but no item equals `"Ag"`.

**Q12.** When do you loop over the positions of a list instead of its items? [2] *(E · 13.6)*

**Answer.** When the position is needed (to print it, or to look at a neighbour), and when the items must be changed, because `L[i] = …` needs the position.

**Q13.** Why does `for t in temps: t = t + 1` not change `temps`? [2] *(M · 13.6)*

**Answer.** `t` is a name tied to each item in turn; `t = t + 1` ties `t` to a new number and leaves the list as it was.

**Q14.** What is the difference between a function and a method? Give one example of each for lists. [2] *(E · 13.7)*

**Answer.** A function takes the list in its brackets: `len(L)`. A method is written after the list with a dot: `L.append(4)`.

**Q15.** What is the difference between `insert()` and `append()`? [2] *(E · 13.7)*

**Answer.** `append(x)` adds `x` at the end; `insert(i, x)` puts `x` at position `i`, moving the items from `i` on one place right.

**Q16.** What do `count()` and `index()` give? Which can stop the program? [2] *(M · 13.7)*

**Answer.** `count(x)`: how many items equal `x` (0 if none). `index(x)`: the position of the first item equal to `x`; it stops with a `ValueError` if there is none.

**Q17.** What is the difference between `L.clear()` and `del L`? [2] *(M · 13.3, 13.7)*

**Answer.** `L.clear()` removes every item: `L` is then `[]`. `del L` removes the name: using `L` afterwards is a `NameError`.

**Q18.** What is the difference between `L.reverse()` and `L[::-1]`? [2] *(M · 13.7)*

**Answer.** `L.reverse()` reverses `L` in place and gives back `None`; `L[::-1]` gives a new, reversed list and leaves `L` unchanged.

**Q19.** Why does `t = t.append(5)` lose the list? [2] *(M · 13.7)*

**Answer.** `append()` changes `t` and gives back `None`; the assignment then ties `t` to `None`.

**Q20.** How many loops does it take to print every item of a nested list, and why? [2] *(E · 13.8)*

**Answer.** Two, one inside the other: the outer loop takes each row, and the inner loop takes each item of that row.

**Q21.** What does `"S,M,,L".split(",")` give, and why? [2] *(M · 13.9)*

**Answer.** `['S', 'M', '', 'L']`: between the two commas is an empty piece.

**Q22.** Why must every item be a string for `join()`? [2] *(M · 13.9)*

**Answer.** `join()` builds one string from the pieces; a number is not a string: `TypeError`. Use `str()` on each number first.

**Q23.** How do you read five numbers typed on one line into a list of numbers? [2] *(M · 13.9)*

**Answer.** `line = input()`, then `nums = []` and `for w in line.split(): nums.append(int(w))`: split into words, turn each into an `int`.

**Q24.** Why should you not remove items from a list while a `for` loop goes through it? Give a cure. [2] *(H · 13.6)*

**Answer.** The later items move left, so the loop jumps over one. Loop over a copy (`for x in L[:]:`), or build a new list of the items to keep.

**Q25.** Why is `max([3, "a"])` an error? [2] *(M · 13.7)*

**Answer.** A number and a string cannot be compared, so there is no largest item: `TypeError`.

