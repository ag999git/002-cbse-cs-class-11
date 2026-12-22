# Online for 16.7: the `statistics` module

*Chapter 16 · section 16.7. `mean()`, `median()` and `mode()` on more lists; a tie in `mode()`, and how it changed in Python 3.8; an int or a float from `mean()`; an even count; strings; the errors; the flowcharts of `week.py` and of the same three values without the module.*

**See it:** the [Mean, median, mode](see-it-mean-median-mode.md) page works out the three values of any list of whole numbers you type.

## Explained: More lists

![The week's sales 12, 7, 15, 9, 15, 4, 11 as dots on a number line: mean 10.43, median 11. Below, the third day's 15 replaced by 200: the mean moves to 36.86, the median stays 11](../../assets/images/ch16/c16-col-mean-median.png){ width="720" }

*The book's figure in 16.7, in colour: one value far from the others pulls the mean (green) a long way; the median (orange), the middle of the sorted values, does not move.*

![The same figure as printed in the book, in its line style](../../assets/images/ch16/c16-mean-median.png){ width="600" }

Each line below was run after `import statistics`.

| Expression | Python gives |
|---|---|
| `statistics.mean([2, 4])` | `3` |
| `statistics.mean([1, 2])` | `1.5` |
| `statistics.mean([2.0, 4.0])` | `3.0` |
| `statistics.mean([1, 2, 3, 4])` | `2.5` |
| `statistics.median([5, 1, 3])` | `3` |
| `statistics.median([1, 2, 3, 4])` | `2.5` |
| `statistics.median([2, 4])` | `3.0` |
| `statistics.median([1, 3, 5, 7])` | `4.0` |
| `statistics.mode([3, 1, 3, 2])` | `3` |
| `statistics.mode([1, 1, 2, 2])` | `1` |
| `statistics.mode([2, 2, 1, 1])` | `2` |
| `statistics.mode([5, 6, 7])` | `5` |
| `statistics.mode("banana")` | `'a'` |
| `statistics.mode(["M", "L", "M", "S"])` | `'M'` |
| `statistics.median(["a", "c", "b"])` | `'b'` |

**What the table shows.**

- **`mean()` keeps whole numbers whole when it can.** The mean of 2 and 4 is the int 3; of 1 and 2, the float 1.5; of the floats 2.0 and 4.0, the float 3.0. (`sum([2, 4]) / 2` would give 3.0: `/` always gives a float.)
- **The median of an even count is the mean of the middle two**, and it is a float even when the middle two are whole: the median of 2 and 4 is 3.0.
- **A tie in `mode()` gives the value met first**: `[1, 1, 2, 2]` gives 1, but `[2, 2, 1, 1]` gives 2. With no repeat at all (`[5, 6, 7]`), every value is "most common" once, so the first, 5, is given.
- **`mode()` works on anything that can be counted**: the letters of `"banana"`, sizes. `median()` of strings works for an odd count (the middle string in alphabetical order).

## Explained: A tie in `mode()`: the Python version matters

Up to Python 3.7, `mode()` stopped with `StatisticsError: no unique mode` when two values were equally common. **From Python 3.8, it gives the first one met** (Python's own documentation, "Changed in version 3.8"). This page was made with Python 3.12.0. An older book or an old answer key may still say "error": in the exam, write the Python 3.8 answer and, if you like, add one line saying that older versions stopped with an error. `multimode()`, on the [Sometimes asked page](sometimes-asked-more-on-modules.md), gives every value of a tie.

## Explained: The errors

| Expression | Python gives |
|---|---|
| `statistics.mean([])` | error: `StatisticsError: mean requires at least one data point` |
| `statistics.median([])` | error: `StatisticsError: no median for empty data` |
| `statistics.mode([])` | error: `StatisticsError: no mode for empty data` |
| `statistics.mean(["a", "b"])` | error: `TypeError: can't convert type 'str' to numerator/denominator` |
| `statistics.median(["a", "b"])` | error: `TypeError: unsupported operand type(s) for /: 'str' and 'int'` |

An empty list has no mean, median or mode: `StatisticsError` is the module's own error. The mean of strings is a `TypeError`: they cannot be added. The median of an **even** count of strings is a `TypeError` too, because the two middle strings would have to be averaged.

## Explained: The flowcharts of `week.py` and of the same three without the module

The section's program, and the same three values found without the module, as the table of section 16.7 describes.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python, with the same seed.

### The mean, median and mode of the week (16.7, `week.py`) {#week}

*In the book: section 16.7.* The items sold on the seven days of last week were 12, 7, 15, 9, 15, 4 and 11. Print their mean, median and mode.

![Flowchart of The mean, median and mode of the week (16.7, week.py): its path in orange](../../assets/images/ch16/c16-web-week-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import statistics
 2  sales = [12, 7, 15, 9, 15, 4, 11]
 3  print(statistics.mean(sales))
 4  print(statistics.median(sales))
 5  print(statistics.mode(sales))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import statistics sales = [12, 7, 15, 9, 15, 4, 11] | 1: `import statistics`; 2: `sales = [12, 7, 15, 9, 15, 4, 11]` |
| 3 | Print statistics.mean(sales) | 3: `print(statistics.mean(sales))` |
| 4 | Print statistics.median(sales) | 4: `print(statistics.median(sales))` |
| 5 | Print statistics.mode(sales) | 5: `print(statistics.mode(sales))` |

*The screen:*

```text
10.428571428571429
11
15
```

**Answer.** One call each; the mean is 73 / 7. Sorted, the week is 4, 7, 9, 11, 12, 15, 15: the fourth value, 11, is the median.

### The same three without the module (16.7's table) {#no-module}

*In the book: section 16.7.* The same three values for the same week, without the module `statistics`: the mean with `sum()` and `len()`, the median from the sorted list, the mode with a counting dictionary (Chapter 15).

![Flowchart of The same three without the module (16.7's table): its path in orange](../../assets/images/ch16/c16-web-no-module-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  sales = [12, 7, 15, 9, 15, 4, 11]
 2  mean = sum(sales) / len(sales)
 3  s = sorted(sales)
 4  median = s[len(s) // 2]
 5  counts = {}
 6  for x in sales:
 7      counts[x] = counts.get(x, 0) + 1
 8  mode = sales[0]
 9  for x in counts:
10      if counts[x] > counts[mode]:
11          mode = x
12  print(mean, median, mode)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | sales = [12, 7, 15, 9, 15, 4, 11] mean = sum(sales) / len(sales) s = sorted(sales) | 1: `sales = [12, 7, 15, 9, 15, 4, 11]`; 2: `mean = sum(sales) / len(sales)`; 3: `s = sorted(sales)` |
| 3 | median = s[len(s) // 2] counts = {} | 4: `median = s[len(s) // 2]`; 5: `counts = {}` |
| 4 | Take the items of sales | 6: `for x in sales:` |
| 5 | An item left? | 6: `for x in sales:` |
| 6 | x = the next item | 6: `for x in sales:` |
| 7 | counts[x] = counts.get(x, 0) + 1 | 7: `counts[x] = counts.get(x, 0) + 1` |
| 8 | mode = sales[0] | 8: `mode = sales[0]` |
| 9 | Take the keys of counts | 9: `for x in counts:` |
| 10 | A key left? | 9: `for x in counts:` |
| 11 | x = the next key | 9: `for x in counts:` |
| 12 | counts[x] > counts[mode]? | 10: `if counts[x] > counts[mode]:` |
| 13 | mode = x | 11: `mode = x` |
| 14 | Print mean, median, mode | 12: `print(mean, median, mode)` |

*The screen:*

```text
10.428571428571429 11 15
```

**Answer.** For an odd count, the middle position of the sorted list is `len(s) // 2`. The second loop keeps the key with the largest count; starting from `sales[0]`, a tie keeps the value met first, as `mode()` does.


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
