# Homework sheets: Chapter 15

*Chapter 15 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. What is a key-value pair? Name the key and the value in `{"Gym": 900}`. *(15.1)*
2. Why can a list not be a key of a dictionary, while a tuple can? *(15.2)*
3. For `fees = {"Gym": 900, "Art": 450}`, what do `fees["Yoga"]` and `fees.get("Yoga")` give? Why are they different? *(15.3)*
4. Write one statement that adds the key `"Yoga"` with the value 700 to `fees`, and one that changes the fee for `"Art"` to 500. Why do both use the same form? *(15.4)*
5. Differentiate between `d.keys()` and `list(d.keys())`. *(15.5)*
6. What does `for x in d:` give in `x`, one turn at a time? How do you get the keys and the values together? *(15.5)*
7. What do `len()`, `max()` and `sorted()` work on when given a dictionary? *(15.6)*
8. After `b = a` and `c = a.copy()`, `a["x"] = 1` is run. Which of `b` and `c` show the new pair? Why? *(15.7)*

## Sheet B: what does Python give? (1 mark each, 2 for a program)

Write the value of each expression (or the error), then what each program prints. Each expression starts again from the dictionary as written.


With `f = {"Gym": 900, "Music": 600, "Art": 450, "Yoga": 700}`:

1. `f["Music"]`
2. `f.get("Dance", 0)`
3. `len(f)`
4. `list(f)[-1]`
5. `"Art" in f`
6. `600 in f`
7. `max(f)`
8. `sorted(f.values())[0]`
9. `f.pop("Gym") + len(f)`

With no setup:

10. `{"1": "a", 1: "b"}`
11. `dict([("x", 2), ("y", 3)])["y"]`
12. `{"a": 1} == {"a": 1.0}`

13. What does this program print?

   ```python
   d = {"p": 1, "q": 2}
   e = d
   d["r"] = 3
   print(e, len(e))
   ```

14. What does this program print?

   ```python
   marks = {"Asha": 72, "Ravi": 58, "Neha": 81}
   for name in marks:
       if marks[name] > 60:
           print(name, marks[name] + 5)
   ```

15. What does this program print?

   ```python
   count = {}
   for ch in "level":
       count[ch] = count.get(ch, 0) + 1
   print(count)
   ```


## Sheet C: write the program (3 marks each)

1. Read the names of five subjects and their marks, store them in a dictionary, then print the subject with the highest marks.
2. Read a sentence and print a dictionary of how many times each word appears.
3. A dictionary maps item names to prices. Read a budget and print every item that costs no more than the budget, and how many there are.
4. Read the names and phone numbers of three friends into a dictionary. Then read a name and print the number, or "Not found".
