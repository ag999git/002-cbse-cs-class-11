# Chapter 14: Tuples: Case studies (21)

*Chapter 14 · Questions (online). One mark each part. Read the story, then answer each part. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

## Case 1: The score card

A school cricket app keeps the runs of six batters of a finished match, in batting order, as a tuple: the match is over, so the scores must not change.

```python
runs = (45, 12, 78, 0, 33, 101)
```

**1.1** How many runs did the batters make in all? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `sum(runs)` gives `269`.

**1.2** What was the highest score? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `max(runs)` gives `101`.

**1.3** How many batters were out for 0? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `runs.count(0)` gives `1`. *Why:* `count()` is one of the two tuple methods.

**1.4** At which position did the top scorer bat (from 0)? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `runs.index(max(runs))` gives `5`.

**1.5** What were the three highest scores, highest first, as a tuple? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `tuple(sorted(runs, reverse=True)[:3])` gives `(101, 78, 45)`. *Why:* `sorted()` gives a list; slice it, then `tuple()`.

**1.6** What did the last two batters score? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `runs[-2:]` gives `(33, 101)`. *Why:* A slice of a tuple is a tuple.

## Case 2: A point on a map

A delivery app keeps each shop's location as a (latitude, longitude) pair, and the shops as a tuple of records.

```python
shops = (("Sector 18", (28.57, 77.32)), ("Sector 62", (28.62, 77.36)), ("Sector 50", (28.57, 77.37)))
```

**2.1** How many shops are there? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `len(shops)` gives `3`.

**2.2** What is the name of shop 1? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `shops[1][0]` gives `'Sector 62'`. *Why:* Record 1, field 0.

**2.3** What is the latitude of shop 1? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `shops[1][1][0]` gives `28.62`. *Why:* Record 1, field 1 (the pair), item 0.

**2.4** Which shop's record comes last? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `shops[-1][0]` gives `'Sector 50'`.

**2.5** Is `(28.57, 77.32)` the location of shop 0? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `shops[0][1] == (28.57, 77.32)` gives `True`. *Why:* Tuples compare item by item.

## Case 3: The months

A calendar app keeps the month names and the number of days in each (in a year that is not a leap year) as two tuples.

```python
names = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
```

**3.1** How many days are there in the year? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `sum(days)` gives `365`.

**3.2** How many months have 31 days? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `days.count(31)` gives `7`.

**3.3** Which is the first month with 30 days? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `names[days.index(30)]` gives `'Apr'`. *Why:* `index()` of 30, then that position in `names`.

**3.4** What are the months of the second quarter (April to June)? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `names[3:6]` gives `('Apr', 'May', 'Jun')`.

**3.5** How many days are there in the first half of the year? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `sum(days[:6])` gives `181`.

## Case 4: The class table

A teacher keeps each student's record as (roll number, name, marks) in a nested tuple.

```python
cls = ((11, "Asha", 67), (12, "Ravi", 91), (13, "Neha", 85))
```

**4.1** What is the name in the last record? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `cls[-1][1]` gives `'Neha'`.

**4.2** What are Ravi's marks? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `cls[1][2]` gives `91`. *Why:* Record 1, field 2.

**4.3** How many fields does each record have? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `len(cls[0])` gives `3`.

**4.4** What is the total of the three students' marks? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `cls[0][2] + cls[1][2] + cls[2][2]` gives `243`.

**4.5** What does `cls[0][1][0]` give? Write the expression and its value. *(M · 14.3–14.7)*

**Answer.** `cls[0][1][0]` gives `'A'`. *Why:* The first letter of the name in record 0.

