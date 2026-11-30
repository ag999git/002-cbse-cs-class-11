# Chapter 7: Data Types, Input and Output: Long-answer questions (8)

*Chapter 7 · Questions (online). Four or five marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** Explain the built-in data types of Python with an example of each, grouped as the syllabus groups them. *(4–5 marks · 7.1–7.10)*

**Answer.** Numbers: `int` (45), `float` (48250.75), `complex` (3 + 4j). Boolean: `bool` (True). None (`None`). Sequences: `str` ("Alice"), `list` ([85, 90, 78]), `tuple` ((28.61, 77.21)). Mapping: `dict` ({"Riya": 92}). For each, say what it holds and how it is written.

**Q2.** Explain mutable and immutable types. Show with `id()` that a list is mutable and an int is not. *(4–5 marks · 7.1–7.10)*

**Answer.** A mutable object can be changed in place and keeps its identity; an immutable one cannot, so a change makes a new object. `m = [1, 2]; a = id(m); m[0] = 9; id(m) == a` is True; `x = 5; b = id(x); x = x + 1; id(x) == b` is False.

**Q3.** Explain, step by step, how `age = int(input("Age: "))` works when the user types 16, and what happens if the user types sixteen. *(4–5 marks · 7.1–7.10)*

**Answer.** From the inside out: input() shows the prompt, waits, returns "16"; the line becomes `age = int("16")`; int() returns 16; age is tied to 16. With "sixteen", int() stops the program with ValueError.

**Q4.** Explain why floats are approximations. What should a program that works with money do? *(4–5 marks · 7.1–7.10)*

**Answer.** A float keeps about 15–17 significant digits in binary; most decimal fractions never end in binary, so the nearest value is stored (0.1 + 0.2). Round results before showing them, never test floats for exact equality, and keep money in whole paise (an int).

**Q5.** Write a program that reads a name, the number of items and the price of one item, and prints the total. Show a run with Bob, 3 and 349.5. *(4–5 marks · 7.1–7.10)*

**Answer.** ```python
name = input("Name: ")
qty = int(input("Items: "))
price = float(input("Price (Rs): "))
total = qty * price
print(name, "pays Rs", round(total, 2))
```

A run:

```text
Name: Bob
Items: 3
Price (Rs): 349.5
Bob pays Rs 1048.5
```

The name stays a string; the number of items is whole (`int()`); the price may have paise (`float()`).

**Q6.** Compare a list, a tuple and a dictionary: how each is written, how an item is reached, and whether it can be changed. *(4–5 marks · 7.1–7.10)*

**Answer.** List `[ ]`: by position, changeable. Tuple `( )`: by position, not changeable. Dictionary `{key: value}`: by key, changeable. A table with the same bases on each side earns full marks.

**Q7.** Explain the conversion functions `int()`, `float()`, `str()` and `bool()`, with what each accepts and refuses. *(4–5 marks · 7.1–7.10)*

**Answer.** `int()`: a float (cuts off) or a string of a whole number; refuses "12.5" (ValueError) and None (TypeError). `float()`: numbers and strings of numbers, with or without a point. `str()`: every value. `bool()`: every value; False only for zero, empty and None.

**Q8.** What is None? Give three places where it is met, and explain why it is not the same as 0. *(4–5 marks · 7.1–7.10)*

**Answer.** Python's value for "no value". A starting value whose real value comes later; the value a function gives back when it has nothing to give (print()); error messages (NoneType). 0 is a real number that counts in an average; None means no value exists.

