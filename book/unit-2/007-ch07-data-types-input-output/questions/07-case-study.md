# Chapter 7: Data Types, Input and Output: Case studies (6)

*Chapter 7 · Questions (online). Four marks each; based on modern settings, as the chapter. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Case 1.** A shopping app keeps an order: the customer's name (Meera), the number of items (3), the total (2499.75), "paid?" (no), the delivery slot (not chosen yet).

(a) Give the type of each value.
(b) Write the order as one dictionary.
(c) Which value would you change when she pays, and is the dictionary the same object afterwards?

**Answer.** str, int, float, bool (False), None. `order = {"name": "Meera", "items": 3, "total": 2499.75, "paid": False, "slot": None}`. `order["paid"] = True`: the same object, changed in place (a dictionary is mutable).

**Case 2.** A fitness app reads your weight and height from the keyboard and shows your BMI (weight ÷ height²), to one place.

(a) Which function reads the values, and of which type are they at first?
(b) Which conversion do you need, and why?
(c) Write the program.

**Answer.** input(), which returns strings. float(), because weight and height may have a point. `w = float(input("Weight (kg): "))`, `h = float(input("Height (m): "))`, `print("BMI:", round(w / h ** 2, 1))`.

**Case 3.** A school results portal shows "result awaited" for a student whose marks are not in yet, and 0 for a student who scored zero.

(a) Which Python value would you use for each?
(b) Why must "awaited" not be stored as 0?

**Answer.** None and 0. A 0 would be counted in the class average and pull it down; None means no value exists yet.

**Case 4.** A program keeps the latitude and longitude of the school as `(28.61, 77.21)`.

(a) What type is it?
(b) Why is this type a good choice?
(c) What happens if a program tries `location[0] = 28.7`?

**Answer.** A tuple. The two values belong together and must not change. TypeError: a tuple cannot be changed.

**Case 5.** Two variables are made: `team = ["Riya", "Arjun"]` and `squad = team`. Then `squad[1] = "Meera"`.

(a) What does `team` hold now?
(b) Why?

**Answer.** ["Riya", "Meera"]: squad is a second name for the same list, so the change is seen through team.

**Case 6.** A program reads a price with `price = input("Price: ")` and then prints `price * 2` to show the price of two.

(a) What is printed if the user types 250?
(b) What is wrong, and how is it fixed?

**Answer.** 250250: price is the string "250", and * repeats it. Convert first: `price = float(input("Price: "))`, then `price * 2` is 500.0.

