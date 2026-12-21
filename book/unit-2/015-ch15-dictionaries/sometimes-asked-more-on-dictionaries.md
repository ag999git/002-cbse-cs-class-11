# Sometimes asked: more on dictionaries

*Chapter 15 · sections 15.5 to 15.9. A list of dictionaries and a dictionary of lists, the items sorted by price, and where the book answers NCERT's exercises on dictionaries.*

## A list of dictionaries, or a dictionary of lists

A table of rows can be kept two ways. A **list of dictionaries** keeps one dictionary per row: `rows[1]["item"]` reads row 1, then its field. A **dictionary of lists** keeps one list per column: `cols["item"][1]` reads the column, then position 1. Both give the same answers; the first suits adding a row, the second adding up a column.

```text
 1  rows = [{"item": "Cap", "price": 299}, {"item": "Jeans", "price": 1299}, {"item": "Socks", "price": 149}]
 2  total = 0
 3  for row in rows:
 4      total = total + row["price"]
 5  print(rows[1]["item"], total)
 6  cols = {"item": ["Cap", "Jeans", "Socks"], "price": [299, 1299, 149]}
 7  print(cols["item"][1], sum(cols["price"]))
```

*The screen:*

```text
Jeans 1747
Jeans 1747
```

## The items from the cheapest

A list of (price, item) tuples, sorted, puts the items in the order of their prices (see also the section 15.6 page).

```text
 1  prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 299, "Socks": 149}
 2  pairs = []
 3  for item in prices:
 4      pairs.append((prices[item], item))
 5  for price, item in sorted(pairs):
 6      print(item, price)
```

*The screen:*

```text
Socks 149
Cap 299
T-shirt 499
Jeans 1299
```

## NCERT's exercises, where they are

The book now prints NCERT's exercises on dictionaries as questions of its own, each with its answer:

- **The odd positions** (`ODD`, which keys and values): **Q11**, the items on the shelves 1, 3, 5, 7 and 9.
- **The capitals of the states** (`stateCapital`, predict the output): **Q12**, the store's main branch in each state.
- **The highest two values**: **Q20** with `sorted()`, and in one loop with its flowchart on the [section 15.6 page](more-15-6-functions.md#highest-two).
- **A phone book with a menu** (friends' numbers: add, show, delete, change, search, sort): **Q25**, the customers' phone numbers, with its flowchart on the [Flowcharts of the programs page](practice-flowcharts-of-the-programs.md#q25).
- **The number in words** (Program 10-8): the book's **Program 5**, with its flowchart on the [section 15.9 page](more-15-9-programs.md#words).
- **The case study SMIS** (the records of the students): written without functions, with its flowchart, on the [section 15.9 page](more-15-9-programs.md#smis).


---

*Every output and every error message on this page was made by running Python 3.12.0.*
