# Chapter 15: Dictionaries: Fill in the blanks (30)

*Chapter 15 · Questions (online). One mark each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

**Q1.** `{"a": 1}` has ______ item. *(E · 15.1)*

**Answer.** `1`

**Q2.** The keys of a dictionary must be unique and ______. *(E · 15.2)*

**Answer.** immutable

**Q3.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps["Camera"]` gives ______. *(E · 15.3)*

**Answer.** `40`

**Q4.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.get("Clock", "none")` gives ______. *(E · 15.3)*

**Answer.** `'none'`

**Q5.** Reading a missing key with `d[k]` stops the program with a ______. *(E · 15.3)*

**Answer.** `KeyError`

**Q6.** `list({"p": 1, "q": 2}.values())` gives ______. *(E · 15.5)*

**Answer.** `[1, 2]`

**Q7.** `dict.fromkeys(("x", "y"), 5)` gives ______. *(E · 15.2)*

**Answer.** `{'x': 5, 'y': 5}`

**Q8.** `{"a": 1, "a": 2}["a"]` gives ______. *(M · 15.2)*

**Answer.** `2`

**Q9.** The method that removes the pair added last is ______. *(E · 15.4)*

**Answer.** `popitem()`

**Q10.** The method that gives the value of a key, or adds the key with a given value when it is missing, is ______. *(M · 15.4)*

**Answer.** `setdefault()`

**Q11.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `apps.pop("Maps")` gives ______. *(E · 15.4)*

**Answer.** `85`

**Q12.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `type(apps.items())` is ______. *(M · 15.5)*

**Answer.** `<class 'dict_items'>`

**Q13.** `sorted({"b": 1, "a": 2})` gives ______. *(E · 15.6)*

**Answer.** `['a', 'b']`

**Q14.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, `len(apps.keys())` gives ______. *(E · 15.5)*

**Answer.** `4`

**Q15.** A dictionary is ______ (mutable or immutable). *(E · 15.4)*

**Answer.** mutable

**Q16.** `{} == dict()` gives ______. *(E · 15.2)*

**Answer.** `True`

**Q17.** `bool({})` gives ______. *(M · 15.2)*

**Answer.** `False`

**Q18.** `max({3: "x", 10: "y"})` gives ______. *(M · 15.6)*

**Answer.** `10`

**Q19.** `"y" in {"x": "y"}` gives ______. *(M · 15.3)*

**Answer.** `False`

**Q20.** `list({"x": "y"}.items())` gives ______. *(E · 15.5)*

**Answer.** `[('x', 'y')]`

**Q21.** After `d = {"a": 1}` and `d.update(a=5)`, `d["a"]` is ______. *(M · 15.4)*

**Answer.** `5`

**Q22.** `dict([("k", 1), ("k", 2)])` gives ______. *(M · 15.2)*

**Answer.** `{'k': 2}`

**Q23.** `{1: "a", True: "b"}` gives ______. *(H · 15.2)*

**Answer.** `{1: 'b'}`

**Q24.** The function that gives a list of the keys in ascending order is ______. *(E · 15.6)*

**Answer.** `sorted()`

**Q25.** `del d` removes the ______ `d` itself, not only its pairs. *(E · 15.4)*

**Answer.** name

**Q26.** A copy made with `copy()` is called a ______ copy: a list kept as a value is shared. *(M · 15.7)*

**Answer.** shallow

**Q27.** `len({"a": [1, 2, 3]})` gives ______. *(M · 15.8)*

**Answer.** `1`

**Q28.** `{"a": [1, 2, 3]}["a"][-1]` gives ______. *(M · 15.8)*

**Answer.** `3`

**Q29.** For `codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}`, `codes["BOM"]` gives ______. *(E · 15.3)*

**Answer.** `'Mumbai'`

**Q30.** For `codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}`, `list(codes)[-1]` gives ______. *(M · 15.5)*

**Answer.** `'MAA'`

