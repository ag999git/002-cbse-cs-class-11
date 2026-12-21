# Chapter 15: Dictionaries: Short-answer questions (25)

*Chapter 15 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Write two ways to make an empty dictionary, and one way to test whether a dictionary `d` is empty. [2] *(E · 15.2)*

**Answer.** `d = {}` or `d = dict()`. To test: `if not d:` (an empty dictionary is false), or `len(d) == 0`, or `d == {}`.

**Q2.** Why can a tuple be a key of a dictionary, but a list cannot? [2] *(E · 15.2)*

**Answer.** A dictionary works out where to keep a pair from its key, so a key must never change. A tuple (of strings or numbers) cannot change; a list can, so `{["a"]: 1}` stops with `TypeError: unhashable type: 'list'`.

**Q3.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, what do `apps["Clock"]` and `apps.get("Clock")` give, and why do they differ? [2] *(E · 15.3)*

**Answer.** `apps["Clock"]` stops with `KeyError: 'Clock'`; `apps.get("Clock")` gives `None`. Square brackets require the key to be there; `get()` is made for keys that may be missing.

**Q4.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, what does each statement do: `apps["Pay"] = 30` and `apps["Maps"] = 30`? [2] *(E · 15.4)*

**Answer.** `"Pay"` is a new key, so the first adds the pair `"Pay": 30` at the end. `"Maps"` is already a key, so the second changes its value from 85 to 30, in its place.

**Q5.** For `codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}`, what do `list(codes.keys())`, `list(codes.values())` and `list(codes.items())[0]` give? [2] *(E · 15.5)*

**Answer.** `['DEL', 'BOM', 'MAA']`, `['Delhi', 'Mumbai', 'Chennai']` and `('DEL', 'Delhi')`.

**Q6.** What is the difference between `d.pop(k)` and `d.pop(k, x)`? [2] *(M · 15.4)*

**Answer.** Both remove the pair of `k` and give back its value. For a missing `k`, `pop(k)` stops with a `KeyError`, while `pop(k, x)` gives back `x` and changes nothing.

**Q7.** When would you use `d.update(e)` instead of `d[k] = v`? [2] *(E · 15.4)*

**Answer.** When several pairs are to be added or changed at once: `update()` puts every pair of the dictionary `e` into `d`. `d[k] = v` does it for one key.

**Q8.** For `apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}`, why does `max(apps)` not give the largest app? How do you get the size of the largest app? [2] *(M · 15.6)*

**Answer.** `max()` compares the keys, the names, and gives `'Notes'`, the last in alphabetical order. `max(apps.values())` gives the largest size, 120.

**Q9.** Write the lines that find the **name** of the largest app in `apps`. [2] *(M · 15.6)*

**Answer.** `big = list(apps)[0]`, then `for a in apps:` and `if apps[a] > apps[big]: big = a`. For `apps`, `big` is `'Music'`.

**Q10.** What is a view? Give two of its properties. [2] *(M · 15.5)*

**Answer.** What `keys()`, `values()` and `items()` give: a live look at the dictionary, not a copy. (1) It shows changes made to the dictionary later. (2) It has no positions: `d.keys()[0]` is a `TypeError`; `list()` makes a list of it.

**Q11.** Write the lines that remove every pair with the value 0 from `stock = {"S": 0, "M": 4, "L": 0}`. [2] *(M · 15.5)*

**Answer.** `for k in list(stock):`, then `if stock[k] == 0: del stock[k]`. The loop goes through a list of the keys made first, so deleting from `stock` is safe. `stock` becomes `{'M': 4}`.

**Q12.** What is the difference between `b = apps` and `c = apps.copy()`? [2] *(E · 15.7)*

**Answer.** `b = apps` ties a second name to the same dictionary: a change through `b` shows in `apps`. `c = apps.copy()` makes a new dictionary with the same pairs: a change to `c` does not change `apps`.

**Q13.** What does `setdefault()` do? Give an example. [2] *(M · 15.4)*

**Answer.** It gives the value of a key that is there and changes nothing; for a missing key it adds the pair and gives back the value given. `d = {"a": 1}`: `d.setdefault("a", 5)` gives 1; `d.setdefault("b", 5)` gives 5 and `d` becomes `{'a': 1, 'b': 5}`.

**Q14.** What does `fromkeys()` do? Make a dictionary of the sizes S, M and L, each with 0 pieces. [2] *(E · 15.2)*

**Answer.** It makes a new dictionary with the given keys, all with one value (`None` if none is given). `dict.fromkeys("SML", 0)` or `dict.fromkeys(("S", "M", "L"), 0)` gives `{'S': 0, 'M': 0, 'L': 0}`.

**Q15.** Write `d` after each line: `d = {}`, `d["x"] = 1`, `d["y"] = 2`, `d["x"] = d["x"] + 5`. [2] *(E · 15.4)*

**Answer.** `{}`, `{'x': 1}`, `{'x': 1, 'y': 2}`, `{'x': 6, 'y': 2}`.

**Q16.** Give two differences between `d.pop(k)` and `d.get(k)`. [2] *(E · 15.4)*

**Answer.** (1) `pop()` removes the pair and gives its value; `get()` only reads the value. (2) For a missing key, `pop(k)` stops with a `KeyError`; `get(k)` gives `None`.

**Q17.** Why do books call a dictionary "unordered", when Python keeps the pairs in the order they were added? [2] *(M · 15.10)*

**Answer.** A dictionary has no positions: no first or second item can be read by number, and it is not a sequence. Since Python 3.7 it does keep the order of adding, which loops and `print()` show; `==` ignores it.

**Q18.** Show how to keep a record (name, marks) for each roll number, and how to read the marks of roll number 2. [2] *(E · 15.8)*

**Answer.** `R = {1: ("Ira", 72), 2: ("Dev", 88), 3: ("Sana", 65)}`; `R[2][1]` gives 88: the key 2 gives the tuple, position 1 the marks.

**Q19.** What dictionary does counting each vowel of `"education"` with `get()` give, if only vowels are counted? [2] *(M · 15.9)*

**Answer.** `{'e': 1, 'u': 1, 'a': 1, 'i': 1, 'o': 1}`: each vowel once, in the order first met.

**Q20.** What does `d.pop("z", 0)` give when `"z"` is not a key of `d`, and what happens to `d`? [2] *(E · 15.4)*

**Answer.** It gives 0, the default, and `d` does not change: there was no pair to remove.

**Q21.** Name two things a list can do that a dictionary cannot, and one thing a dictionary can do that a list cannot. [2] *(M · 15.10)*

**Answer.** A list can be read by position and sliced (`L[0]`, `L[1:3]`). A dictionary can go straight to a value by a name (its key), without a search.

**Q22.** What is `len({"a": [1, 2], "b": (3, 4, 5)})`, and why? [2] *(E · 15.8)*

**Answer.** 2: `len()` counts the pairs; each list or tuple is one value.

**Q23.** How many keys does `{"S": 1, "M": 2, "S": 3}` have, and what is the value of `"S"`? [2] *(M · 15.2)*

**Answer.** Two: a key written twice is one key, and the last value stays: `{'S': 3, 'M': 2}`.

**Q24.** Write one statement that gives every key of a dictionary `stock` the value 0. [2] *(H · 15.5)*

**Answer.** `stock = dict.fromkeys(stock, 0)` (going through `stock` gives its keys). Or a loop: `for k in stock: stock[k] = 0`.

**Q25.** For `codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}`, write a statement that prints `"Delhi"` without the key `"DEL"` appearing in it. [2] *(H · 15.5)*

**Answer.** `print(list(codes.values())[0])`: the values as a list, read at position 0.

