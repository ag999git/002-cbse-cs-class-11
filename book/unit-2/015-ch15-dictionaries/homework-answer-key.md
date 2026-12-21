# Answer key to the homework sheets: Chapter 15

*Chapter 15 · Practice. Every value and every screen was made by running Python 3.12.0; every model program was run.*

## Sheet A

1. One entry of a dictionary: a key with the value it maps to. The key is `"Gym"`, the value is `900`.
2. A key must be immutable (hashable): a list can change after it is stored, so Python refuses it (`TypeError: unhashable type: 'list'`); a tuple of numbers or strings cannot change.
3. `fees["Yoga"]` stops the program with `KeyError: 'Yoga'`; `fees.get("Yoga")` gives `None`: `get()` is the safe read for a key that may be missing.
4. `fees["Yoga"] = 700` and `fees["Art"] = 500`. Assignment to `d[key]` adds the pair when the key is new and replaces the value when the key is already there.
5. `d.keys()` is a view: a live look at the keys that shows later changes to `d` and has no positions. `list(d.keys())` is a new list of the keys as they are now: it has positions (`[0]`) and does not change when `d` changes.
6. The keys, in the order they were added. `for k, v in d.items():` gives each key with its value.
7. On its keys: `len(d)` counts the pairs, `max(d)` is the largest key, `sorted(d)` is a list of the keys in order.
8. `b` shows it: `b` is a second name for the same dictionary. `c` does not: `copy()` made a new dictionary.

## Sheet B

1. `600`
2. `0`
3. `4`
4. `'Yoga'`
5. `True`
6. `False`
7. `'Yoga'`
8. `450`
9. `903`
10. `{'1': 'a', 1: 'b'}`
11. `3`
12. `True`

13. The screen:

   ```text
   {'p': 1, 'q': 2, 'r': 3} 3
   ```

14. The screen:

   ```text
   Asha 77
   Neha 86
   ```

15. The screen:

   ```text
   {'l': 2, 'e': 2, 'v': 1}
   ```


## Sheet C

Each is one possible program; each was run.

1. A program:

   ```python
   marks = {}
   for i in range(5):
       s = input("Subject: ")
       marks[s] = int(input("Marks: "))
   best = ""
   for s in marks:
       if best == "" or marks[s] > marks[best]:
           best = s
   print(best, marks[best])
   ```

   *A run:*

   ```text
   Subject: Maths
   Marks: 78
   Subject: Physics
   Marks: 91
   Subject: English
   Marks: 84
   Subject: Chemistry
   Marks: 66
   Subject: CS
   Marks: 88
   Physics 91
   ```

2. A program:

   ```python
   count = {}
   for w in input("Sentence: ").split():
       count[w] = count.get(w, 0) + 1
   print(count)
   ```

   *A run:*

   ```text
   Sentence: to be or not to be
   {'to': 2, 'be': 2, 'or': 1, 'not': 1}
   ```

3. A program:

   ```python
   prices = {"Cap": 350, "Belt": 799, "Socks": 199, "Jeans": 1999}
   budget = int(input("Budget: "))
   n = 0
   for item, p in prices.items():
       if p <= budget:
           print(item, p)
           n = n + 1
   print(n, "items")
   ```

   *A run:*

   ```text
   Budget: 800
   Cap 350
   Belt 799
   Socks 199
   3 items
   ```

4. A program:

   ```python
   book = {}
   for i in range(3):
       name = input("Name: ")
       book[name] = input("Phone: ")
   who = input("Search: ")
   print(book.get(who, "Not found"))
   ```

   *A run:*

   ```text
   Name: Asha
   Phone: 98100 11111
   Name: Ravi
   Phone: 98100 22222
   Name: Neha
   Phone: 98100 33333
   Search: Ravi
   98100 22222
   ```

