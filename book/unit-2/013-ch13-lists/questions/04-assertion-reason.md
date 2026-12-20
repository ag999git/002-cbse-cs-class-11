# Chapter 13: Lists: Assertion and reason (15)

*Chapter 13 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct explanation. (c) A is true, R is false. (d) A is false, R is true.*

**Q1.** **A:** `[499, "Cap", [1, 2]]` is a list of three items. **R:** A list may hold items of different types, a list among them. *(E · 13.1)*

**Answer.** (a).

**Q2.** **A:** `L[-len(L) - 1]` is an `IndexError` for any list `L`. **R:** Counted from the end, the first item is at `-len(L)`. *(M · 13.2)*

**Answer.** (a).

**Q3.** **A:** `[7, 8, 9][-4]` is 7. **R:** For a list of n items, −n is the position of the first item. *(M · 13.2)*

**Answer.** (d). *Why:* For three items −3 is the first; −4 is an `IndexError`. R is true.

**Q4.** **A:** `L.sort()` and `sorted(L)` both give back a sorted list. **R:** `sort()` changes the list in place. *(M · 13.7)*

**Answer.** (d). *Why:* `L.sort()` gives back `None`. R is true.

**Q5.** **A:** After `b = a`, `b.append(1)` changes `a` too. **R:** An assignment ties a second name to the same list. *(M · 13.4)*

**Answer.** (a).

**Q6.** **A:** `[1, 2] + [[3]]` gives `[1, 2, [3]]`. **R:** `+` joins the items of two lists into a new list. *(M · 13.5)*

**Answer.** (a).

**Q7.** **A:** `len([1, [2, 3]])` is 3. **R:** A list inside a list counts as one item. *(M · 13.1)*

**Answer.** (d). *Why:* The length is 2. R is true.

**Q8.** **A:** `[].pop()` gives `None`. **R:** `pop()` gives back the item it removed. *(M · 13.7)*

**Answer.** (d). *Why:* `[].pop()` is an `IndexError`. R is true.

**Q9.** **A:** `"1 2 3".split()` gives `['1', '2', '3']`. **R:** `split()` gives a list of strings. *(E · 13.9)*

**Answer.** (a).

**Q10.** **A:** `sum("1 2".split())` gives 3. **R:** The items that `split()` gives are strings. *(M · 13.9)*

**Answer.** (d). *Why:* Strings cannot be summed: `TypeError`. R is true, and is why.

**Q11.** **A:** `L.insert(0, x)` puts `x` first. **R:** The items from position 0 on move one place right. *(E · 13.7)*

**Answer.** (a).

**Q12.** **A:** `del L[1:3]` removes two items of a list of five. **R:** The stop of a slice is left out. *(M · 13.3)*

**Answer.** (a).

**Q13.** **A:** `[2, 4, 6].index(4)` is 1. **R:** `index()` gives the position of the first item equal to its argument. *(E · 13.7)*

**Answer.** (a).

**Q14.** **A:** `max(["Belt", "cap"])` is `"cap"`. **R:** Small letters have larger codes than capitals. *(M · 13.7)*

**Answer.** (a).

**Q15.** **A:** Lists, strings and tuples can all be sliced. **R:** All three are sequences. *(E · 13.2)*

**Answer.** (a).

