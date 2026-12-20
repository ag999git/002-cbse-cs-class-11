# Online for 10.5: the for loop

*Chapter 10 · section 10.5. for over a range, a string and a list; what an iterable is; the loop variable after the loop; counting the iterations; the flowcharts of the section's programs.*

## Explained: Three things a `for` loop can take its values from

Anything a `for` can take values from, one by one, is called an **iterable**. In Class XI you meet three: a range, a string (its characters) and a list (its items).

```python
for i in range(3):
    print(i)
```

```text
0
1
2
```

```python
for ch in "SALE":
    print(ch)
```

```text
S
A
L
E
```

```python
for size in ["S", "M", "L"]:
    print("Size", size)
```

```text
Size S
Size M
Size L
```

```python
for price in [499, 1299.5, 250]:
    print(price * 2)
```

```text
998
2599.0
500
```

A number is **not** iterable: `for i in 5:` stops with an error. Write `range(5)`:

```text
TypeError: 'int' object is not iterable
```

**Exam question:** "Function `range(3)` will yield an iterable sequence like ___ ." The answer is `[0, 1, 2]`: three values, from 0, leaving 3 out.

## Explained: The loop variable after the loop

After the loop ends, the loop variable keeps the **last value it was given**. But if the range is empty, the variable is never given a value at all:

```python
for i in range(5):
    pass
print("i is", i)
```

```text
i is 4
```

```python
for j in range(0):
    pass
print(j)
```

```text
NameError: name 'j' is not defined
```

## Practice: Count the iterations without running the loop

For `range(start, stop, step)` with a positive step, the number of values is the number of steps that fit before the stop. `len()` counts them:

```pycon
>>> len(range(10))
10
>>> len(range(3, 18, 4))
4
>>> len(range(20, 30, 2))
5
>>> len(range(10, 0, -3))
4
>>> len(range(5, 1))
0
```

## Flowcharts: count.py and receipt.py

Each program of the book is drawn here box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs print. A `for` loop over a range is drawn in its `while` form (section 10.6). To watch any of them run with your own inputs, open [Watch the loop](see-it-watch-the-loop.md).

### count.py (10.5): a for loop {#count}

*In the book: section 10.5.* Read n and print the numbers 1 to n, one per line.

![Flowchart of count.py (10.5): a for loop: the path of 3 in orange](../../assets/images/ch10/c10-web-count-path.png){ width="480" }

*The orange path is the run with the input 3.*

```text
 1  n = int(input("n: "))
 2  for i in range(1, n + 1):
 3      print(i)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("n: "))` |
| 3 | i = 1 | 2: `for i in range(1, n + 1):` |
| 4 | i ≤ n? | 2: `for i in range(1, n + 1):` |
| 5 | Print i | 3: `print(i)` |
| 6 | i = i + 1 | 2: `for i in range(1, n + 1):` |

*The screen for 3:*

```text
n: 3
1
2
3
```

**Answer.** Drawn in its while form: i = 1, the test i ≤ n, the update i = i + 1 (section 10.6).

*Other inputs:* 0 → nothing printed; 1 → `1`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "count.py (10.5): a for loop".*

### receipt.py (10.5): a receipt {#receipt}

*In the book: section 10.5.* Read the number of items, then each item's price, and print the total.

![Flowchart of receipt.py (10.5): a receipt: the path of 3, 499, 1299.5, 250 in orange](../../assets/images/ch10/c10-web-receipt-path.png){ width="480" }

*The orange path is the run with the input 3, 499, 1299.5, 250.*

```text
 1  n = int(input("Items: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      price = float(input("Price: "))
 5      total = total + price
 6  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Items: "))` |
| 3 | total = 0 | 2: `total = 0` |
| 4 | i = 1 | 3: `for i in range(1, n + 1):` |
| 5 | i ≤ n? | 3: `for i in range(1, n + 1):` |
| 6 | Input price | 4: `price = float(input("Price: "))` |
| 7 | total = total + price | 5: `total = total + price` |
| 8 | i = i + 1 | 3: `for i in range(1, n + 1):` |
| 9 | Print "Total:", total | 6: `print("Total:", total)` |

*The screen for 3, 499, 1299.5, 250:*

```text
Items: 3
Price: 499
Price: 1299.5
Price: 250
Total: 2048.5
```

**Answer.** The number of items is read first, so the number of iterations is known: a for loop.

*Other inputs:* 0 → `Total: 0`; 1, 99 → `Total: 99.0`.

*Watch it run box by box: [Watch the loop](see-it-watch-the-loop.md), "receipt.py (10.5): a receipt".*


---

*Every output on this page was made by running Python 3.12.0.*
