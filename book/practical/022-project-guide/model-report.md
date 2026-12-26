# The model report: the store's billing and stock counter

*Chapter 22 · The report of the worked project, written out under the headings of section 22.4. Yours is about your own project, in your own words: use this to see what each heading holds, not as text to copy.*

## Title page

**The store's billing and stock counter.** A Class XI Computer Science (083) project. Made by: *your names, class, section and roll numbers*. School: *your school*. Session: *the session*.

## The problem

A clothing store needs a program at its counter. The person at the counter must see the items with their prices and stock, make a bill of the items a customer buys, add GST to it, and see which items are running low, so that the owner can order more. The program must refuse to sell more than the store has.

## The plan

**The data.** The items are found by their code, so they are kept in a dictionary with the code as the key. Each value is a list `[name, price, stock]`: a list, not a tuple, because the stock changes with every sale. The bill is a list of `(code, quantity)` tuples: a pair does not change once it is added, so a tuple is the right type for it. The GST rate and the "low stock" limit are two names at the top of the program, so the owner can change each in one place.

**The menu.** 1 Items, 2 Add, 3 Bill, 4 Low stock, 5 Exit. The menu repeats in a `while True:` loop; choice 5 ends it with `break`.

**The steps of choice 2, Add.** (1) Read the code and make it capitals. (2) If the code is not in the dictionary, say "No such item" and show the menu again. (3) Read the quantity. (4) If it is 0 or less, or more than the stock, refuse it and show the stock. (5) Otherwise take the quantity off the stock and add the pair to the bill.

**The flowchart of the main loop** is on the [worked project](worked-project.md) page.

## The program

The program in full, 42 lines, with comments, is on the [worked project](worked-project.md) page.

## Test runs

| Input | Expected | Got |
|---|---|---|
| Code `j02` | Found as `J02` | Found |
| Code `X99` | `No such item` | Yes |
| Quantity 5 of 2 caps | Refused | Refused |
| Quantity 0 | Refused | Refused |
| Choice `7` | `Choose 1 to 5` | Yes |
| Choice 3 with an empty bill | Total 0 | Total 0 |
| A word as the quantity (the limit the report names) | The program stops | Stops with `ValueError` |

The run from the book:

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

## Who did what

*In a group of two, for example:* Member 1 wrote the menu and choices 1 and 4, and drew the flowchart; Member 2 wrote choices 2 and 3, and made the test table. Both tested every choice and wrote the report together.

## What we would add next

- A word typed as the quantity stops the program with a `ValueError`. We would check the text with `isdigit()` before `int()`.
- A way to take an item off the bill, putting its quantity back in stock.
- Keeping the stock after the program ends: that needs a file, which comes in Class XII.

## Sources

The plan and the program follow the method of Chapters 5 and 22 of our textbook. No code was taken from a website or another student. *(Name here any book, website or person whose idea you used: section 18.4.)*
