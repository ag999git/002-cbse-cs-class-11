# Sometimes asked: more on dictionaries

*Chapter 15 · sections 15.5 to 15.9. A list of dictionaries and a dictionary of lists, the items sorted by price, and NCERT's exercises on dictionaries, rewritten and answered.*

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

## NCERT's exercises, rewritten

**Exercise (predict the output).** The capitals of three states:

```text
 1  capital = {"Kerala": "Thiruvananthapuram", "Bihar": "Patna", "Assam": "Dispur"}
 2  print(capital.get("Bihar"))
 3  print(list(capital.keys()))
 4  print(len(capital))
 5  print("Goa" in capital)
 6  print(capital.get("Goa"))
 7  del capital["Assam"]
 8  print(capital)
```

??? success "The answer (try first)"

    ```text
    Patna
    ['Kerala', 'Bihar', 'Assam']
    3
    False
    None
    {'Kerala': 'Thiruvananthapuram', 'Bihar': 'Patna'}
    ```

    `get()` of a missing key gives `None` and adds nothing; `del` removes Assam's pair.

**Exercise (a phone book, six jobs).** Keep friends' phone numbers under their names: add a friend, show all, delete a friend, change a number, check whether a friend is there, and show the names in order.

```text
 1  book = {"Alice": "98100 11111", "Bob": "98100 22222"}
 2  book["Carol"] = "98100 33333"
 3  for name, number in book.items():
 4      print(name, number)
 5  del book["Bob"]
 6  book["Alice"] = "98100 44444"
 7  print("Dave" in book, "Carol" in book)
 8  print(sorted(book))
```

*The screen:*

```text
Alice 98100 11111
Bob 98100 22222
Carol 98100 33333
False True
['Alice', 'Carol']
```

**Exercise (the highest two values).** Answered with its flowchart on the [section 15.6 page](more-15-6-functions.md#highest-two).

**Case study (the marks of a class).** NCERT's student-management case study keeps a record per roll number and shows the students above a mark: the book's Program 3, with its flowchart on the [section 15.9 page](more-15-9-programs.md#above75).


---

*Every output and every error message on this page was made by running Python 3.12.7.*
