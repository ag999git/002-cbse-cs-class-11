# The worked project in full: the store's billing and stock counter

*Chapter 22 · Section 22.2 in full: the program, the flowchart of its main loop, its run from the book, and every run of its test table. Each run below was made by running counter.py in Python 3.12; what you type is shown after each prompt, as the screen shows it.*

## The program

The program as the book prints it (section 22.2), 42 lines. Type it into IDLE yourself and run it: the runs below tell you what to expect.

```python
# The store's billing and stock counter (a Class XI project)
items = {"T01": ["T-shirt", 499, 12],      # code: [name, price, stock]
         "J02": ["Jeans", 1299, 4],
         "C03": ["Cap", 299, 2]}
GST = 5                 # GST in per cent: one place to change it
LOW = 3                 # fewer than this in stock is "low"
bill = []               # (code, quantity) pairs of this bill
while True:
    print("1 Items  2 Add  3 Bill  4 Low stock  5 Exit")
    choice = input("Choice: ")
    if choice == "1":
        for code in items:
            name, price, stock = items[code]
            print(code, name, price, "in stock:", stock)
    elif choice == "2":
        code = input("Item code: ").upper()
        if code not in items:
            print("No such item")
            continue
        qty = int(input("Quantity: "))
        if qty <= 0 or qty > items[code][2]:
            print("Not possible: in stock", items[code][2])
        else:
            items[code][2] = items[code][2] - qty
            bill.append((code, qty))
    elif choice == "3":
        total = 0
        for code, qty in bill:
            name, price = items[code][0], items[code][1]
            print(name, qty, "x", price, "=", qty * price)
            total = total + qty * price
        tax = total * GST / 100
        print("Total:", total, "GST:", tax, "To pay:", total + tax)
    elif choice == "4":
        for code in items:
            if items[code][2] < LOW:
                print("Low:", items[code][0], items[code][2], "left")
    elif choice == "5":
        print("Thank you")
        break
    else:
        print("Choose 1 to 5")
```

## The flowchart of the main loop

The menu repeats until choice 5: each other choice does its work and goes back to box 3. The work of each choice (boxes 6, 8, 10 and 12) is a small program of its own; draw its flowchart the same way when you plan your own project (Chapter 5).

![The main loop of counter.py](../../assets/images/ch22/ch22-main-loop.png){ width="460" }

## The run printed in the book

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: j02
Quantity: 2
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: T01
Quantity: 3
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: C03
Quantity: 5
Not possible: in stock 2
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 3
Jeans 2 x 1299 = 2598
T-shirt 3 x 499 = 1497
Total: 4095 GST: 204.75 To pay: 4299.75
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 4
Low: Jeans 2 left
Low: Cap 2 left
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

## The test table, run by run

Table 22.1 of the book, with one more row: the limit that the report names under "What we would add next".

| Input | Expected | Got |
|---|---|---|
| Code `j02` | Found as `J02` | Found |
| Code `X99` | `No such item` | Yes |
| Quantity 5 of 2 caps | Refused | Refused |
| Quantity 0 | Refused | Refused |
| Choice `7` | `Choose 1 to 5` | Yes |
| Choice 3 with an empty bill | Total 0 | Total 0 |
| A word as the quantity (the limit the report names) | The program stops | Stops with `ValueError` |

**1. Code `j02`.** Typed: `2`, `j02`, `1`, `3`, `5`. Expected: Found as `J02`.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: j02
Quantity: 1
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 3
Jeans 1 x 1299 = 1299
Total: 1299 GST: 64.95 To pay: 1363.95
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

**2. Code `X99`.** Typed: `2`, `X99`, `5`. Expected: `No such item`.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: X99
No such item
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

**3. Quantity 5 of 2 caps.** Typed: `2`, `C03`, `5`, `5`. Expected: Refused.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: C03
Quantity: 5
Not possible: in stock 2
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

**4. Quantity 0.** Typed: `2`, `T01`, `0`, `5`. Expected: Refused.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: T01
Quantity: 0
Not possible: in stock 12
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

**5. Choice `7`.** Typed: `7`, `5`. Expected: `Choose 1 to 5`.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 7
Choose 1 to 5
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

**6. Choice 3 with an empty bill.** Typed: `3`, `5`. Expected: Total 0.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 3
Total: 0 GST: 0.0 To pay: 0.0
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 5
Thank you
```

**7. A word as the quantity (the limit the report names).** Typed: `2`, `T01`, `two`. Expected: The program stops.

```
1 Items  2 Add  3 Bill  4 Low stock  5 Exit
Choice: 2
Item code: T01
Quantity: two
ValueError: invalid literal for int() with base 10: 'two'
```

**Why the last run stops.** `int("two")` cannot make a whole number, so Python stops with a `ValueError` (section 11.3). Choosing `try`–`except` to catch it is beyond the Class XI syllabus; the project's report says so honestly instead, and a viva question may ask how you would stop the user typing a word.
