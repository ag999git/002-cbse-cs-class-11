# Chapter 15: Dictionaries: Multiple-choice questions (48)

*Chapter 15 · Questions (online). One mark each. Try each one first. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Which of these makes an empty dictionary? (a) `""` (b) `[]` (c) `()` (d) `{}` *(E · 15.2)*

**Answer.** (d) `{}`. *Why:* `{}` is the empty dictionary; `[]` is an empty list, `()` an empty tuple, `""` an empty string.

**Q2.** `type({})` is: (a) `<class 'list'>` (b) `<class 'tuple'>` (c) `<class 'set'>` (d) `<class 'dict'>` *(E · 15.2)*

**Answer.** (d) `<class 'dict'>`. *Why:* Empty curly brackets make a dictionary.

**Q3.** `len({"x": 1, "y": 2, "x": 3})` is: (a) `2` (b) `3` (c) `Error` (d) `1` *(E · 15.2)*

**Answer.** (a) `2`. *Why:* The key `"x"` is written twice; a dictionary keeps each key once.

**Q4.** `dict([("a", 1), ("b", 2)])` gives: (a) `[('a', 1), ('b', 2)]` (b) `{'a': 1, 'b': 2}` (c) `{'a': 'b'}` (d) `Error` *(E · 15.2)*

**Answer.** (b) `{'a': 1, 'b': 2}`. *Why:* Each tuple of the list becomes one pair.

**Q5.** `dict(p=1, q=2)` gives: (a) `Error` (b) `{p: 1, q: 2}` (c) `{'p': 1, 'q': 2}` (d) `[('p', 1), ('q', 2)]` *(E · 15.2)*

**Answer.** (c) `{'p': 1, 'q': 2}`. *Why:* The names written with `=` become string keys.

**Q6.** `dict.fromkeys("ab", 0)` gives: (a) `{'a': 'b'}` (b) `Error` (c) `{'ab': 0}` (d) `{'a': 0, 'b': 0}` *(M · 15.2)*

**Answer.** (d) `{'a': 0, 'b': 0}`. *Why:* A string gives one key per character, each with the value 0.

**Q7.** `dict.fromkeys([1, 2])` gives: (a) `{1: None, 2: None}` (b) `{1: 2}` (c) `Error` (d) `{1: 0, 2: 0}` *(E · 15.2)*

**Answer.** (a) `{1: None, 2: None}`. *Why:* With no value given, every key gets `None`.

**Q8.** Which of these can be a key? (a) `[1, 2]` (b) `{1: 2}` (c) `(1, 2)` (d) `[]` *(E · 15.2)*

**Answer.** (c) `(1, 2)`. *Why:* Keys must be immutable: a tuple of numbers is; lists and dictionaries are not.

**Q9.** `{(1, 2): "a"}[(1, 2)]` gives: (a) `TypeError` (b) `'a'` (c) `(1, 2)` (d) `KeyError` *(M · 15.2)*

**Answer.** (b) `'a'`. *Why:* The tuple `(1, 2)` is the key.

**Q10.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps["Music"]` is: (a) `2` (b) `KeyError` (c) `120` (d) `'Music'` *(E · 15.3)*

**Answer.** (c) `120`. *Why:* The key leads straight to its value.

**Q11.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps["music"]` stops with: (a) `NameError` (b) `120` (c) `None` (d) `KeyError` *(E · 15.3)*

**Answer.** (d) `KeyError`. *Why:* `"music"` and `"Music"` are different strings.

**Q12.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.get("Clock")` gives: (a) `None` (b) `0` (c) `KeyError` (d) `False` *(E · 15.3)*

**Answer.** (a) `None`. *Why:* `get()` gives `None` for a missing key, without an error.

**Q13.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.get("Clock", 0)` gives: (a) `'Clock'` (b) `None` (c) `0` (d) `KeyError` *(E · 15.3)*

**Answer.** (c) `0`. *Why:* The second argument is the default for a missing key.

**Q14.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `"Maps" in apps` gives: (a) `85` (b) `0` (c) `True` (d) `False` *(E · 15.3)*

**Answer.** (c) `True`. *Why:* `in` tests the keys, and `"Maps"` is a key.

**Q15.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `85 in apps` gives: (a) `False` (b) `'Maps'` (c) `Error` (d) `True` *(M · 15.3)*

**Answer.** (a) `False`. *Why:* `in` tests only the keys; 85 is a value.

**Q16.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `85 in apps.values()` gives: (a) `True` (b) `False` (c) `'Maps'` (d) `Error` *(M · 15.5)*

**Answer.** (a) `True`. *Why:* `values()` gives the values, so `in` now looks at them.

**Q17.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, after `apps["Clock"] = 5`, `len(apps)` is: (a) `9` (b) `4` (c) `5` (d) `6` *(E · 15.4)*

**Answer.** (c) `5`. *Why:* A new key adds a fifth pair.

**Q18.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, after `apps["Maps"] = 90`, `list(apps)[0]` is: (a) `'Camera'` (b) `90` (c) `'Maps'` (d) `'Notes'` *(M · 15.4)*

**Answer.** (c) `'Maps'`. *Why:* Changing the value of a key keeps the pair in its place.

**Q19.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.pop("Notes")` gives: (a) `'Notes'` (b) `('Notes', 15)` (c) `None` (d) `15` *(E · 15.4)*

**Answer.** (d) `15`. *Why:* `pop()` gives back the value of the pair it removes.

**Q20.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.pop("Clock", -1)` gives: (a) `-1` (b) `None` (c) `KeyError` (d) `0` *(M · 15.4)*

**Answer.** (a) `-1`. *Why:* With a default, a missing key gives the default.

**Q21.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.popitem()` gives: (a) `'Notes'` (b) `('Notes', 15)` (c) `('Maps', 85)` (d) `15` *(M · 15.4)*

**Answer.** (b) `('Notes', 15)`. *Why:* It removes the pair added last and gives it back as a tuple.

**Q22.** `dict.fromkeys(["S", "M"])` gives: (a) `['S', 'M']` (b) `TypeError` (c) `{'S': None, 'M': None}` (d) `{'S': 0, 'M': 0}` *(M · 15.2)*

**Answer.** (c) `{'S': None, 'M': None}`. *Why:* Without a value, every key gets `None`.

**Q23.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, what does `apps.clear()` give back? (a) `{}` (b) `0` (c) `4` (d) `None` *(M · 15.4)*

**Answer.** (d) `None`. *Why:* `clear()` empties the dictionary in place and gives back `None`.

**Q24.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, after `apps.update({"Maps": 0, "Pay": 30})`, `len(apps)` is: (a) `4` (b) `5` (c) `6` (d) `2` *(M · 15.4)*

**Answer.** (b) `5`. *Why:* `"Maps"` gets a new value; `"Pay"` is a new key.

**Q25.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.setdefault("Maps", 1)` gives: (a) `86` (b) `85` (c) `1` (d) `None` *(M · 15.4)*

**Answer.** (b) `85`. *Why:* The key is there: its value comes back, and nothing changes.

**Q26.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.setdefault("Pay", 30)` gives: (a) `KeyError` (b) `0` (c) `30` (d) `None` *(M · 15.4)*

**Answer.** (c) `30`. *Why:* The key is missing: the pair is added, and 30 comes back.

**Q27.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `list(apps.keys())[1]` is: (a) `'Maps'` (b) `40` (c) `Error` (d) `'Camera'` *(E · 15.5)*

**Answer.** (d) `'Camera'`. *Why:* The keys in the order they were added; position 1 is the second.

**Q28.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `type(apps.values())` is: (a) `<class 'list'>` (b) `<class 'dict_values'>` (c) `<class 'tuple'>` (d) `<class 'dict'>` *(M · 15.5)*

**Answer.** (b) `<class 'dict_values'>`. *Why:* `values()` gives a view, not a list.

**Q29.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `list(apps.items())[0]` is: (a) `85` (b) `('Maps', 85)` (c) `['Maps', 85]` (d) `'Maps'` *(E · 15.5)*

**Answer.** (b) `('Maps', 85)`. *Why:* Each pair is a tuple.

**Q30.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `max(apps)` is: (a) `120` (b) `Error` (c) `'Notes'` (d) `'Music'` *(M · 15.6)*

**Answer.** (c) `'Notes'`. *Why:* `max()` compares the keys: "Notes" comes last in alphabetical order.

**Q31.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `min(apps.values())` is: (a) `'Camera'` (b) `'Notes'` (c) `40` (d) `15` *(E · 15.6)*

**Answer.** (d) `15`. *Why:* The smallest value.

**Q32.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `sorted(apps)` is: (a) `['Camera', 'Maps', 'Music', 'Notes']` (b) `[15, 40, 85, 120]` (c) `{'Camera': 40, 'Maps': 85, 'Music': 120, 'Notes': 15}` (d) `('Camera', 'Maps', 'Music', 'Notes')` *(M · 15.6)*

**Answer.** (a) `['Camera', 'Maps', 'Music', 'Notes']`. *Why:* `sorted()` gives a list of the keys.

**Q33.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `sum(apps.values())` is: (a) `120` (b) `260` (c) `4` (d) `Error` *(E · 15.6)*

**Answer.** (b) `260`. *Why:* 85 + 40 + 120 + 15.

**Q34.** `sum({2: "x", 5: "y"})` is: (a) `TypeError` (b) `2` (c) `7` (d) `'xy'` *(H · 15.6)*

**Answer.** (c) `7`. *Why:* `sum()` goes through the keys, as a loop does: 2 + 5.

**Q35.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, after `b = apps` and `b["Maps"] = 0`, `apps["Maps"]` is: (a) `85` (b) `None` (c) `KeyError` (d) `0` *(M · 15.7)*

**Answer.** (d) `0`. *Why:* `b` is a second name for the same dictionary.

**Q36.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, after `c = apps.copy()` and `c["Maps"] = 0`, `apps["Maps"]` is: (a) `0` (b) `85` (c) `None` (d) `KeyError` *(M · 15.7)*

**Answer.** (b) `85`. *Why:* `copy()` made a new dictionary; only the copy changed.

**Q37.** Which empties a dictionary `d` and keeps the name? (a) `d.popitem()` (b) `del d` (c) `d.clear()` (d) `d.pop()` *(E · 15.4)*

**Answer.** (c) `d.clear()`. *Why:* `del d` removes the name; `pop()` needs a key; `popitem()` removes one pair.

**Q38.** `{1: "a"} == {1.0: "a"}` gives: (a) `TypeError` (b) `None` (c) `True` (d) `False` *(H · 15.10)*

**Answer.** (c) `True`. *Why:* 1 and 1.0 are equal, so the two dictionaries hold the same pair.

**Q39.** `{"a": 1, "b": 2} == {"b": 2, "a": 1}` gives: (a) `False` (b) `TypeError` (c) `None` (d) `True` *(M · 15.10)*

**Answer.** (d) `True`. *Why:* `==` compares the pairs, not their order.

**Q40.** `{"a": 1} > {"a": 0}` gives: (a) `True` (b) `False` (c) `TypeError` (d) `KeyError` *(H · 15.10)*

**Answer.** (c) `TypeError`. *Why:* Dictionaries cannot be put in order.

**Q41.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `del apps["Clock"]` stops with: (a) `ValueError` (b) `TypeError` (c) `KeyError` (d) `NameError` *(E · 15.4)*

**Answer.** (c) `KeyError`. *Why:* `"Clock"` is not a key.

**Q42.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps[0]` stops with: (a) `TypeError` (b) `85` (c) `IndexError` (d) `KeyError` *(M · 15.3)*

**Answer.** (d) `KeyError`. *Why:* A dictionary has no positions: 0 is looked for as a key.

**Q43.** `{["a"]: 1}` stops with: (a) `KeyError` (b) `SyntaxError` (c) `ValueError` (d) `TypeError` *(M · 15.2)*

**Answer.** (d) `TypeError`. *Why:* A list cannot be a key: unhashable.

**Q44.** Which of these is a dictionary method? (a) `append()` (b) `items()` (c) `sort()` (d) `index()` *(E · 15.5)*

**Answer.** (b) `items()`. *Why:* The others are list methods.

**Q45.** `len(dict())` is: (a) `Error` (b) `0` (c) `1` (d) `None` *(E · 15.2)*

**Answer.** (b) `0`. *Why:* `dict()` is the empty dictionary.

**Q46.** For `R = {1: ("Ira", 72), 2: ("Dev", 88), 3: ("Sana", 65)}`, `R[2][1]` is: (a) `72` (b) `KeyError` (c) `88` (d) `'Dev'` *(M · 15.8)*

**Answer.** (c) `88`. *Why:* Key 2 gives Dev's record; position 1 of it is the marks.

**Q47.** For `R = {1: ("Ira", 72), 2: ("Dev", 88), 3: ("Sana", 65)}`, `R[0]` stops with: (a) `KeyError` (b) `TypeError` (c) `('Ira', 72)` (d) `IndexError` *(M · 15.8)*

**Answer.** (a) `KeyError`. *Why:* The keys are 1, 2 and 3: there is no key 0.

**Q48.** For `codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}`, `codes.get("CCU", "unknown")` gives: (a) `'unknown'` (b) `None` (c) `KeyError` (d) `'CCU'` *(E · 15.3)*

**Answer.** (a) `'unknown'`. *Why:* The default is given for a missing key.

