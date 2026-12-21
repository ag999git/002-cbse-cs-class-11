# Chapter 15: Dictionaries: True or false (35)

*Chapter 15 · Questions (online). One mark each. Give the reason too. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** A dictionary can hold the same key twice. *(E · 15.2)*

**Answer.** False. *Why:* A repeated key keeps only its last value.

**Q2.** The same value may appear under two keys. *(E · 15.2)*

**Answer.** True. *Why:* Only keys must be unique.

**Q3.** A tuple of numbers can be a key. *(E · 15.2)*

**Answer.** True. *Why:* A tuple of numbers cannot change.

**Q4.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `85 in apps` is `True`. *(M · 15.3)*

**Answer.** False. *Why:* `in` tests the keys; 85 is a value.

**Q5.** `get()` adds a missing key to the dictionary. *(M · 15.3)*

**Answer.** False. *Why:* `get()` only reads.

**Q6.** `setdefault()` adds a missing key to the dictionary. *(M · 15.4)*

**Answer.** True. *Why:* It adds the pair with the value given.

**Q7.** `update()` gives back the changed dictionary. *(M · 15.4)*

**Answer.** False. *Why:* It changes the dictionary in place and gives back `None`.

**Q8.** `pop(k)` gives back the value of the key it removes. *(E · 15.4)*

**Answer.** True.

**Q9.** `popitem()` gives back the pair as a list. *(E · 15.4)*

**Answer.** False. *Why:* It gives a tuple: `('Notes', 15)`.

**Q10.** After `d.clear()`, `len(d)` is 0. *(E · 15.4)*

**Answer.** True. *Why:* The name `d` stays, tied to an empty dictionary.

**Q11.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `len(apps)` is 8, because it counts the keys and the values. *(E · 15.6)*

**Answer.** False. *Why:* `len()` counts the pairs: 4.

**Q12.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `max(apps)` is `"Music"`, the largest app. *(M · 15.6)*

**Answer.** False. *Why:* `max()` compares the keys: it gives `"Notes"`. `max(apps.values())` is 120.

**Q13.** `sorted()` of a dictionary gives a list. *(E · 15.6)*

**Answer.** True. *Why:* A list of the keys.

**Q14.** `d.keys()[0]` gives the first key. *(M · 15.5)*

**Answer.** False. *Why:* A view has no positions: `TypeError`.

**Q15.** A view made by `keys()` shows keys added later. *(M · 15.5)*

**Answer.** True. *Why:* A view is live.

**Q16.** `b = d` makes a copy of the dictionary `d`. *(E · 15.7)*

**Answer.** False. *Why:* It ties a second name to the same dictionary.

**Q17.** `d.copy()` makes a new dictionary. *(E · 15.7)*

**Answer.** True.

**Q18.** Two dictionaries with the same pairs, added in different orders, are equal. *(M · 15.10)*

**Answer.** True. *Why:* `==` compares the pairs, not the order.

**Q19.** `d1 < d2` tells which of two dictionaries is smaller. *(H · 15.10)*

**Answer.** False. *Why:* Dictionaries cannot be ordered: `TypeError`.

**Q20.** An empty dictionary counts as `False` in a condition. *(E · 15.2)*

**Answer.** True.

**Q21.** `{0: 0}` counts as `False` in a condition. *(H · 15.2)*

**Answer.** False. *Why:* It has a pair; only `{}` is false.

**Q22.** `dict()` with nothing inside the brackets gives an empty dictionary. *(E · 15.2)*

**Answer.** True.

**Q23.** A list can be a value of a dictionary. *(E · 15.8)*

**Answer.** True. *Why:* Only keys must be immutable.

**Q24.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `sum(apps.values())` is 260. *(M · 15.6)*

**Answer.** True. *Why:* 85 + 40 + 120 + 15.

**Q25.** `(1, 2)` and `(2, 1)` are two different keys. *(M · 15.2)*

**Answer.** True. *Why:* Tuples with the same items in another order are not equal.

**Q26.** `"1"` and `1` are two different keys. *(M · 15.2)*

**Answer.** True. *Why:* A string is not equal to a number.

**Q27.** A dictionary keeps its pairs in the order they were added. *(M · 15.10)*

**Answer.** True. *Why:* Since Python 3.7.

**Q28.** Giving a key a new value moves its pair to the end. *(M · 15.4)*

**Answer.** False. *Why:* The pair keeps its place.

**Q29.** `del d[k]` gives back the value it removes. *(M · 15.4)*

**Answer.** False. *Why:* `del` is a statement; it gives back nothing.

**Q30.** `d.pop(k, 0)` gives 0 for a missing key instead of a `KeyError`. *(M · 15.4)*

**Answer.** True.

**Q31.** The keys of one dictionary may be of different types. *(M · 15.2)*

**Answer.** True. *Why:* Any immutable values can be keys.

**Q32.** `sorted()` works on the keys of any dictionary. *(H · 15.6)*

**Answer.** False. *Why:* Keys of mixed types, such as 1 and "b", cannot be compared: `TypeError`.

**Q33.** `list(d)` gives the pairs of `d`. *(M · 15.5)*

**Answer.** False. *Why:* It gives the keys.

**Q34.** `d.items()` gives each pair as a tuple. *(E · 15.5)*

**Answer.** True.

**Q35.** `len()` of an empty dictionary is 0. *(E · 15.2)*

**Answer.** True.

