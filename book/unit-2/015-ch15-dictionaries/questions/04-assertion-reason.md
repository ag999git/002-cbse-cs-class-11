# Chapter 15: Dictionaries: Assertion and reason (20)

*Chapter 15 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

*(a) Both A and R are true, and R is the correct explanation of A. (b) Both are true, but R is not the correct explanation. (c) A is true, R is false. (d) A is false, R is true.*

**Q1.** **A:** `{"a": 1, "a": 2}` has one item. **R:** The keys of a dictionary are unique; a repeated key keeps its last value. *(E · 15.2)*

**Answer.** (a).

**Q2.** **A:** `{[1]: "x"}` stops with a `TypeError`. **R:** A list is mutable, and keys must be immutable. *(E · 15.2)*

**Answer.** (a).

**Q3.** **A:** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `85 in apps` is `False`. **R:** `in` on a dictionary tests the keys. *(M · 15.3)*

**Answer.** (a).

**Q4.** **A:** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.get("Clock")` stops with a `KeyError`. **R:** `"Clock"` is not a key of `apps`. *(M · 15.3)*

**Answer.** (d). *Why:* `get()` gives `None` for a missing key; R is true.

**Q5.** **A:** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps[0]` gives 85. **R:** A dictionary has no positions. *(M · 15.3)*

**Answer.** (d). *Why:* `apps[0]` is a `KeyError`.

**Q6.** **A:** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `max(apps)` is `"Notes"`. **R:** `max()` compares the keys of a dictionary. *(M · 15.6)*

**Answer.** (a).

**Q7.** **A:** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.update({"Pay": 30})` gives back `None`. **R:** `update()` changes the dictionary in place. *(M · 15.4)*

**Answer.** (a).

**Q8.** **A:** `x = del d["a"]` is a `SyntaxError`. **R:** `del` is a statement, not a function that gives back a value. *(M · 15.4)*

**Answer.** (a).

**Q9.** **A:** `d.popitem()` gives back a tuple. **R:** `popitem()` removes the pair added last. *(H · 15.4)*

**Answer.** (b). *Why:* Both are true, but the tuple comes from giving back the whole pair, key and value, not from which pair is chosen.

**Q10.** **A:** `b = d` makes a copy of `d`. **R:** `=` ties a second name to the same dictionary. *(E · 15.7)*

**Answer.** (d).

**Q11.** **A:** `d.copy()` is a shallow copy. **R:** A list kept as a value is shared by the copy and the original. *(H · 15.7)*

**Answer.** (a).

**Q12.** **A:** Dictionaries are mutable. **R:** The keys of a dictionary must be immutable. *(M · 15.4)*

**Answer.** (b). *Why:* Both are true; a dictionary is mutable because pairs can be added, changed and removed.

**Q13.** **A:** `{"x": 1, "y": 2} == {"y": 2, "x": 1}` is `True`. **R:** `==` compares the pairs of two dictionaries, not their order. *(M · 15.10)*

**Answer.** (a).

**Q14.** **A:** `sorted({"b": 1, "a": 2})` gives `{'a': 2, 'b': 1}`. **R:** `sorted()` always gives a list. *(M · 15.6)*

**Answer.** (d). *Why:* It gives `['a', 'b']`.

**Q15.** **A:** `sum({1: 5, 2: 5})` is 3. **R:** Going through a dictionary gives its keys. *(H · 15.6)*

**Answer.** (a).

**Q16.** **A:** Deleting keys inside `for k in d:` stops the program. **R:** The dictionary changes size during the loop. *(M · 15.5)*

**Answer.** (a).

**Q17.** **A:** `len({"a": (1, 2, 3)})` is 3. **R:** A tuple kept as a value counts as one value. *(M · 15.8)*

**Answer.** (d). *Why:* `len()` counts the pairs: 1.

**Q18.** **A:** A roll number is a better key than a name. **R:** Two students may have the same name. *(E · 15.8)*

**Answer.** (a).

**Q19.** **A:** `{1: "a", 1.0: "b"}` has two keys. **R:** `1 == 1.0` is `True`. *(H · 15.2)*

**Answer.** (d). *Why:* Equal keys are one key: `{1: 'b'}`.

**Q20.** **A:** `d.keys()[0]` stops with a `TypeError`. **R:** A view has no positions. *(M · 15.5)*

**Answer.** (a).

