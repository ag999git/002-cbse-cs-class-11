# Online for 13.9: from a string to a list and back

*Chapter 13 · section 13.9. The flowcharts of the section's programs, `split()` and `join()` on more strings, and why this book does not read lists with `eval()`.*

## Practice: `split()` on more strings

With nothing in the brackets, `split()` cuts at any white space (spaces, tabs, new lines) and never gives empty pieces. With a separator, it cuts at **each** separator, so two separators in a row, or one at an end, give an empty piece `''`. The spaces after the commas of `"12, 7, 15"` stay in the pieces; `int(" 7")` still works, because `int()` ignores spaces at the ends.

| Expression | Python gives |
|---|---|
| `"TSH BLU M".split()` | `['TSH', 'BLU', 'M']` |
| `"  TSH\tBLU\nM  ".split()` | `['TSH', 'BLU', 'M']` |
| `"TSH-BLU-M".split("-")` | `['TSH', 'BLU', 'M']` |
| `"a--b".split("-")` | `['a', '', 'b']` |
| `"-a-".split("-")` | `['', 'a', '']` |
| `"".split()` | `[]` |
| `"".split("-")` | `['']` |
| `"12,7,15".split(",")` | `['12', '7', '15']` |
| `"12, 7, 15".split(",")` | `['12', ' 7', ' 15']` |
| `"one".split()` | `['one']` |

## Practice: `join()` on more lists

The glue goes **between** the pieces: one piece gives no glue at all, and the empty list gives the empty string. A string can be joined too, character by character. Every piece must be a string.

| Expression | Python gives |
|---|---|
| `"-".join(parts)` | `'TSH-BLU-M'` |
| `"".join(parts)` | `'TSHBLUM'` |
| `", ".join(parts)` | `'TSH, BLU, M'` |
| `"-".join(["TSH"])` | `'TSH'` |
| `"-".join([])` | `''` |
| `"-".join("ABC")` | `'A-B-C'` |
| `"-".join([1, 2])` | error: `TypeError: sequence item 0: expected str instance, int found` |
| `"-".join(["1", "2"])` | `'1-2'` |

### Joining numbers

Turn each number into a string first, with `str()` in a loop:

```text
 1  nums = [2026, 12, 4]
 2  parts = []
 3  for n in nums:
 4      parts.append(str(n))
 5  print("-".join(parts))
```

*The screen:*

```text
2026-12-4
```

## Explained: Why this book never uses `eval(input())`

Some books read a whole list in one line with `eval(input())`: the user types `[12, 7, 15]` and gets a list. But `eval()` **runs whatever is typed** as Python, so a user could type a command instead of a list, and the program would carry it out. This book reads a list the safe way of section 13.9: `split()` the line, then `int()` of each word.

## Flowcharts: the two programs of this section

Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### Reading a list in one line (13.9, `sales_line.py`) {#sales-line}

*In the book: section 13.9.* Read a week's sales typed on one line; keep them in a list of numbers and print the total.

![Flowchart of Reading a list in one line (13.9, sales_line.py): the path of "12 7 15 9 15 4 11" in orange](../../assets/images/ch13/c13-web-sales-line-path.png){ width="480" }

*The orange path is the run with the input "12 7 15 9 15 4 11".*

```text
 1  line = input("Sales: ")
 2  sales = []
 3  for word in line.split():
 4      sales.append(int(word))
 5  print(sales)
 6  print("Total:", sum(sales))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("Sales: ")` |
| 3 | sales = [] | 2: `sales = []` |
| 4 | Take the items of line.split() | 3: `for word in line.split():` |
| 5 | An item left? | 3: `for word in line.split():` |
| 6 | word = the next item | 3: `for word in line.split():` |
| 7 | sales.append(int(word)) | 4: `sales.append(int(word))` |
| 8 | Print sales | 5: `print(sales)` |
| 9 | Print "Total:", sum(sales) | 6: `print("Total:", sum(sales))` |

*The screen for "12 7 15 9 15 4 11":*

```text
Sales: 12 7 15 9 15 4 11
[12, 7, 15, 9, 15, 4, 11]
Total: 73
```

**Answer.** `line.split()` gives the words of the line as strings; `int(word)` turns each into a number before it is added.

*Other inputs:* "499" → `[499]` / `Total: 499`.

### The longest word (13.9, `longest.py`) {#longest}

*In the book: section 13.9.* Read a sentence and print its longest word (the first of them, if two are equally long) and its length.

![Flowchart of The longest word (13.9, longest.py): the path of "Fresh stock arrives every Monday" in orange](../../assets/images/ch13/c13-web-longest-path.png){ width="480" }

*The orange path is the run with the input "Fresh stock arrives every Monday".*

```text
 1  s = input("Sentence: ")
 2  words = s.split()
 3  best = words[0]
 4  for w in words[1:]:
 5      if len(w) > len(best):
 6          best = w
 7  print("Longest:", best, len(best))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input s | 1: `s = input("Sentence: ")` |
| 3 | words = s.split() best = words[0] | 2: `words = s.split()`; 3: `best = words[0]` |
| 4 | Take the items of words[1:] | 4: `for w in words[1:]:` |
| 5 | An item left? | 4: `for w in words[1:]:` |
| 6 | w = the next item | 4: `for w in words[1:]:` |
| 7 | len(w) > len(best)? | 5: `if len(w) > len(best):` |
| 8 | best = w | 6: `best = w` |
| 9 | Print "Longest:", best, len(best) | 7: `print("Longest:", best, len(best))` |

*The screen for "Fresh stock arrives every Monday":*

```text
Sentence: Fresh stock arrives every Monday
Longest: arrives 7
```

**Answer.** "The largest so far" on word lengths: `best` starts at the first word; `>` keeps the first of two equally long words.

*Other inputs:* "Cap" → `Longest: Cap 3`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
