# Chapter 15: Dictionaries: Case studies (15)

*Chapter 15 · Questions (online). One mark each part. Read the story, then answer each part. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

## Case 1: Data used on a phone

A phone's settings show the mobile data used each day of the week so far, in GB.

```python
usage = {"Mon": 1.5, "Tue": 0.75, "Wed": 2.5, "Thu": 1.25}
```

**1.1** On how many days was data used? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `len(usage)` gives `4`.

**1.2** What was the most data used on one day? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `max(usage.values())` gives `2.5`. *Why:* `max(usage)` would give the last day name in alphabetical order.

**1.3** How much data was used in all? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `sum(usage.values())` gives `6.0`.

**1.4** Is there a figure for Friday yet? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `"Fri" in usage` gives `False`.

**1.5** What is Friday's figure, or 0 if there is none? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `usage.get("Fri", 0)` gives `0`.

## Case 2: A library app

A school library app keeps, under each book code, the title and the number of copies on the shelf.

```python
books = {"B1": ("Wings of Fire", 3), "B2": ("Gitanjali", 0), "B3": ("Malgudi Days", 2)}
```

**2.1** What is the title of book B3? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `books["B3"][0]` gives `'Malgudi Days'`. *Why:* Key B3, then position 0 of the record.

**2.2** How many copies of B1 are on the shelf? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `books["B1"][1]` gives `3`.

**2.3** How many copies are on the shelf in all? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `books["B1"][1] + books["B2"][1] + books["B3"][1]` gives `5`.

**2.4** Is B4 a book code? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `"B4" in books` gives `False`.

**2.5** How many book codes are there? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `len(books)` gives `3`.

## Case 3: A quiz answer key

A quiz app keeps the right answer of each question and a student's answers, by question number.

```python
key = {1: "b", 2: "d", 3: "a"}
given = {1: "b", 2: "c", 3: "a"}
```

**3.1** Did the student answer every question exactly right? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `key == given` gives `False`. *Why:* `==` compares every pair.

**3.2** Is question 2 right? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `key[2] == given[2]` gives `False`.

**3.3** What did the student answer for question 3? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `given[3]` gives `'a'`.

**3.4** What are the student's answers, as a list? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `list(given.values())` gives `['b', 'c', 'a']`.

**3.5** What are the question numbers, as a list? Write the expression and its value. *(M · 15.3–15.8)*

**Answer.** `list(key)` gives `[1, 2, 3]`.

