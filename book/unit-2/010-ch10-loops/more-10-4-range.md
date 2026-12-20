# Online for 10.4: range() in full

*Chapter 10 · section 10.4. Everything about range() for Class XI in one place: the three forms, the defaults, the formula, the negative step, empty ranges, the notation of the Python documentation, and drills.*

## Explained: The three forms and their defaults

`range()` can take up to three arguments, `range(start, stop, step)`; you may give one, two or all three. An argument you leave out is taken as a fixed value (a **default**): the start as 0 and the step as 1.

| Form | start | stop | step | Example | Values |
|---|:-:|:-:|:-:|---|---|
| `range(stop)` | 0 | 5 | 1 | `range(5)` | 0, 1, 2, 3, 4 |
| `range(start, stop)` | 2 | 6 | 1 | `range(2, 6)` | 2, 3, 4, 5 |
| `range(start, stop, step)` | 1 | 10 | 2 | `range(1, 10, 2)` | 1, 3, 5, 7, 9 |

So `range(5)`, `range(0, 5)` and `range(0, 5, 1)` are the same range:

```pycon
>>> range(5) == range(0, 5) == range(0, 5, 1)
True
>>> list(range(5))
[0, 1, 2, 3, 4]
```

### The notation of the Python documentation

The Python documentation, and some books, write the function as `range([start,] stop[, step])`. Here the **square brackets are not a list**: they mean "this part may be left out". So start and step are optional and stop is not. You never type these brackets in a program.

## See it: The three ranges in colour

Each range below is drawn on a number line: a filled dot for every value the range gives, an arc for each step, and a hollow dot for the stop, which is never one of the values.

![range(5), range(2, 9, 2) and range(10, 0, -3) on number lines: filled values, hops of one step, the stop hollow](../../assets/images/ch10/c10-col-range.png){ width="720" }

*`range(5)` gives 0, 1, 2, 3, 4; `range(2, 9, 2)` gives 2, 4, 6, 8; `range(10, 0, -3)` counts down and gives 10, 7, 4, 1. In all three the stop is left out.*

## Explained: How the values are made

The values are start, start + step, start + 2 × step, …, that is **start + step × i** for i = 0, 1, 2, …, for as long as they have not reached the stop:

- with a **positive** step the values go up and must stay **below** the stop, so the start must be smaller than the stop;
- with a **negative** step the values go down and must stay **above** the stop, so the start must be larger than the stop;
- when the start is on the wrong side of the stop (or equal to it), there is no value at all: the range is **empty**.

This is an **arithmetic progression** (Class XI Mathematics, sequences and series): every value differs from the one before it by the same amount, the step.

| Range | Values (run) | Note |
|---|---|---|
| `range(10)` | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | start 0, step 1 |
| `range(2, 7)` | 2, 3, 4, 5, 6 | step 1 |
| `range(1, 10, 2)` | 1, 3, 5, 7, 9 | odd numbers |
| `range(10, 0, -2)` | 10, 8, 6, 4, 2 | down, stays above 0 |
| `range(0, -9, -1)` | 0, -1, -2, -3, -4, -5, -6, -7, -8 | down past zero |
| `range(-1, -7, -2)` | -1, -3, -5 | negative numbers |
| `range(-2, -12, -2)` | -2, -4, -6, -8, -10 |  |
| `range(5, 1)` | (none) | empty: start above stop, step +1 |
| `range(1, 5, -1)` | (none) | empty: start below stop, step −1 |
| `range(-6, 5, -2)` | (none) | empty (asked in a recent paper) |
| `range(30, 20)` | (none) | empty (asked in a recent paper) |
| `range(-5)` | (none) | empty: from 0 up to −5 |
| `range(3, 3)` | (none) | empty: start equals stop |

## Explained: Three rules Python enforces

All the arguments must be whole numbers, and the step cannot be 0. Each mistake below stops the program (run here):

| What was written | What Python says |
|---|---|
| `print(list(range(1, 10, 0)))` | `ValueError: range() arg 3 must not be zero` |
| `print(list(range(2.5)))` | `TypeError: 'float' object cannot be interpreted as an integer` |
| `print(list(range(1, 10.0)))` | `TypeError: 'float' object cannot be interpreted as an integer` |
| `print(list(range("5")))` | `TypeError: 'str' object cannot be interpreted as an integer` |

## Explained: A range is not a list

A range keeps only three numbers, its start, stop and step, and makes each value when the loop asks for it. So even a range of a billion numbers takes almost no memory, while a list of the same numbers would need gigabytes:

```pycon
>>> r = range(1000000000)
>>> r
range(0, 1000000000)
>>> len(r)
1000000000
>>> r[999999999]
999999999
>>> type(r)
<class 'range'>
```

`list(r)` would try to build all billion values at once. Use `list()` only to look at small ranges, as on this page.

## Practice: Write the range

| Values wanted | Answer | Check (run) |
|---|---|---|
| 0, 1, 2, …, 9 | `range(10)` | n + 1 is left out, so n is the last value |
| 1, 2, …, 10 | `range(1, 11)` | n + 1 is left out, so n is the last value |
| 5, 10, 15, …, 50 | `range(5, 51, 5)` | n + 1 is left out, so n is the last value |
| 10, 9, …, 1 | `range(10, 0, -1)` | n + 1 is left out, so n is the last value |
| 100, 90, …, 0 | `range(100, -1, -10)` | n + 1 is left out, so n is the last value |
| −10, −8, …, −2 | `range(-10, -1, 2)` | n + 1 is left out, so n is the last value |
| the even numbers 2 to 20 | `range(2, 21, 2)` | n + 1 is left out, so n is the last value |
| 1 to n (for any n) | `range(1, n + 1)` | n + 1 is left out, so n is the last value |

---

*Every output on this page was made by running Python 3.12.0.*
