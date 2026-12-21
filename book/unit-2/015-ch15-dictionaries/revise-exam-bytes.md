# Revise: Exam Bytes of Chapter 15

*Chapter 15 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 22 of them, with their sections.*

## Section 15.2: 1, 1.0 and True are one key

They are equal (`1 == 1.0 == True`), so `{1: "a", 1.0: "b", True: "c"}` is `{1: 'c'}`: one pair, the first form of the key and the last value.

## Section 15.4: A missing key on the left is fine; on the right it is not

`d["Hat"] = 199` adds the pair. `x = d["Hat"] + 1` must read `d["Hat"]` first: a `KeyError` if the hat is not there.

## Section 15.4: `setdefault()` with no value

`d.setdefault("Hat")` on a dictionary without a hat adds the pair `"Hat": None` and gives back `None`: the default value of the second argument is `None`.

## Section 15.4: A changed value keeps its place

After `prices["Cap"] = 249` and `prices["Wallet"] = 399`, `list(prices)` still has `"Cap"` where it was and `"Wallet"` last: only a new key goes to the end.

## Section 15.4: Unpack what `popitem()` gives

It gives a tuple, so `k, v = prices.popitem()` puts the key in `k` and the value in `v` (Chapter 14): for `{"Cap": 299, "Socks": 149}`, `Socks` and 149.

## Section 15.5: `in` on a view

`"Cap" in prices.keys()` is the same test as `"Cap" in prices`. To ask about a value, ask the values view: `149 in prices.values()` is `True`, while `149 in prices` is `False`.

## Section 15.5: The first pair

A view cannot be indexed, but a list of it can: `list(d.items())[0]` is `('Cap', 299)` for `d = {"Cap": 299, "Socks": 149}`.

## Section 15.8: 103 is not "103"

In `marks = {103: ("Riya", 91)}` the key is the number 103: `marks["103"]` looks for a string and stops with `KeyError: '103'`. Keys read with `input()` are strings: convert them with `int()` first.

## Section 15.9: Two different counts

After Program 1, `len(counts)` is 11, the number of **different** characters; `sum(counts.values())` is 19, the number of **all** the characters, the same as `len(review)`.

## Section 15.9: A space is a character too

In Program 1, `counts[" "]` is 3: the review has three spaces. To leave them out, test `if ch != " ":` before counting.

## Section 15.9: Start every count at 0

`counts = dict.fromkeys(review, 0)` makes a key for each different character, each with 0; then `counts[ch] = counts[ch] + 1` needs no test.

## Section 15.9: Words, not characters

To count each **word**, loop over `review.split()` instead of `review`: the counting line stays the same, and `"good fit good price"` gives `{'good': 2, 'fit': 1, 'price': 1}`.

## Questions: Two empty dictionaries

`{}` and `dict()` are equal, and `len({})` is 0.

## Questions: Names become string keys

`dict(a=1, b=2)` is `{'a': 1, 'b': 2}`: each name before `=` is turned into a string key.

## Questions: `sorted()` never gives a dictionary

`sorted({"b": 2, "a": 1})` is the list `['a', 'b']`. For the pairs in key order, `sorted(d.items())` gives a list of tuples.

## Questions: Values in the order of their keys

`list(d.values())` lists the values in the order in which their keys were added: `[299, 349]` for `{"Cap": 299, "Belt": 349}`.

## Questions: `d[0]` is not "the first pair"

A dictionary has no positions: on `{"Cap": 299}`, `d[0]` looks for the key 0 and stops with `KeyError: 0`. The first key is `list(d)[0]`.

## Questions: `get()` only reads; `setdefault()` may add

After `d.get("Hat", 0)`, `d` is unchanged; after `d.setdefault("Hat", 0)`, `d` has a new pair `"Hat": 0`. Both give back 0.

## Questions: Two ways to copy

`d.copy()` and `dict(d)` both make a new dictionary with the same pairs; `e = d` makes none, only a second name.

## Questions: Two loops, one output

`for k in d: print(k, d[k])` and `for k, v in d.items(): print(k, v)` print the same lines: NCERT shows both ways of going through a dictionary.

## Questions: Delete without testing first

`contacts.pop(name, None)` removes the name if it is there and gives `None` if it is not: no `KeyError`, no `if` needed.

## Questions: Sorted, but not changed

`for name in sorted(contacts):` goes through the names from A to Z; the dictionary itself keeps the order of adding.

Each Exam Byte is also a card on the [flashcards page](flashcards.md). Every value on this page was checked by running Python.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
