# Online for 14.8: `partition()`

*Chapter 14 · section 14.8. `partition()` and `split()` on more strings, unpacking the three parts safely, and NCERT's programming problem 1 with its flowchart.*

## Practice: `partition()` and `split()` on more strings

`partition()` always gives **three** strings and cuts only at the first separator; `split()` gives a list with one more piece than there are separators. A separator at the start or end of the string gives an empty string `''` in its place; the empty separator `""` is refused by both.

| String | `.partition(sep)` | `.split(sep)` |
|---|---|---|
| `"TSH-BLU-M"` with `"-"` | `('TSH', '-', 'BLU-M')` | `['TSH', 'BLU', 'M']` |
| `"TSH"` with `"-"` | `('TSH', '', '')` | `['TSH']` |
| `"-TSH"` with `"-"` | `('', '-', 'TSH')` | `['', 'TSH']` |
| `"TSH-"` with `"-"` | `('TSH', '-', '')` | `['TSH', '']` |
| `"a--b"` with `"-"` | `('a', '-', '-b')` | `['a', '', 'b']` |
| `"a--b"` with `"--"` | `('a', '--', 'b')` | `['a', 'b']` |
| `"9:30:15"` with `":"` | `('9', ':', '30:15')` | `['9', '30', '15']` |
| `"riya@shop.in"` with `"@"` | `('riya', '@', 'shop.in')` | `['riya', 'shop.in']` |
| `""` with `"-"` | `('', '', '')` | `['']` |
| `"Cap"` with `""` | error: `ValueError: empty separator` | error: `ValueError: empty separator` |

More: the answer is always a tuple of three, so its positions 0 and 2 are the parts before and after.

| Expression | Python gives |
|---|---|
| `"report.final.pdf".partition(".")` | `('report', '.', 'final.pdf')` |
| `len("x".partition("y"))` | `3` |
| `type("a-b".partition("-"))` | `<class 'tuple'>` |
| `"TSH-BLU-M".partition("-")[0]` | `'TSH'` |
| `"TSH-BLU-M".partition("-")[2]` | `'BLU-M'` |

## Explained: Unpacking the three parts safely

The middle part is the separator, or the empty string when there is none; the empty string counts as `False` (Chapter 9), so `if sep:` asks "was the separator found?".

```text
 1  code = input("Code: ")
 2  kind, sep, rest = code.partition("-")
 3  if sep:
 4      print("Kind:", kind, "Rest:", rest)
 5  else:
 6      print("No - in", code)
```

*The screen for 'TSH-BLU-M':*

```text
Code: TSH-BLU-M
Kind: TSH Rest: BLU-M
```

```text
 1  code = input("Code: ")
 2  kind, sep, rest = code.partition("-")
 3  if sep:
 4      print("Kind:", kind, "Rest:", rest)
 5  else:
 6      print("No - in", code)
```

*The screen for 'TSH':*

```text
Code: TSH
No - in TSH
```

With `split()` the number of pieces depends on the string, so unpacking it can fail:

```text
 1  kind, rest = "TSH".split("-")
```

*The screen:*

```text
ValueError: not enough values to unpack (expected 2, got 1)
```

## Flowcharts: NCERT's programming problem 1, user names and domains (Q24)

The book prints this problem as **Q24**: the program reads the count, then each ID. NCERT's hint is `split()`; `partition("@")` does the job in one line for each ID and never fails. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### NCERT's problem 1: user names and domains of e-mail IDs (Q24) {#email}

*NCERT's programming problem 1, printed as Q24.* Read how many e-mail IDs there are, then the IDs one by one, into a tuple. Make two more tuples: one of the user names (the part before `@`) and one of the domains (the part after it). Print all three tuples.

![Flowchart of NCERT's problem 1: user names and domains of e-mail IDs (Q24): the path of "3", "riya@shop.in", "aman@mail.com", "geet@school.org" in orange](../../assets/images/ch14/c14-web-email-path.png){ width="480" }

*The orange path is the run with the input "3", "riya@shop.in", "aman@mail.com", "geet@school.org".*

```text
 1  n = int(input("How many IDs? "))
 2  ids = ()
 3  for i in range(n):
 4      ids = ids + (input("E-mail ID: "),)
 5  names, domains = (), ()
 6  for e in ids:
 7      user, at, dom = e.partition("@")
 8      names = names + (user,)
 9      domains = domains + (dom,)
10  print(ids)
11  print(names)
12  print(domains)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("How many IDs? "))` |
| 3 | ids = () | 2: `ids = ()` |
| 4 | i = 0 | 3: `for i in range(n):` |
| 5 | i < n? | 3: `for i in range(n):` |
| 6 | Input e_id | 4: `ids = ids + (input("E-mail ID: "),)` |
| 7 | ids = ids + (e_id,) | 4: `ids = ids + (input("E-mail ID: "),)` |
| 8 | i = i + 1 | 3: `for i in range(n):` |
| 9 | names, domains = (), () | 5: `names, domains = (), ()` |
| 10 | Take the items of ids | 6: `for e in ids:` |
| 11 | An item left? | 6: `for e in ids:` |
| 12 | e = the next item | 6: `for e in ids:` |
| 13 | user, at, dom = e.partition("@") names = names + (user,) domains = domains + (dom,) | 7: `user, at, dom = e.partition("@")`; 8: `names = names + (user,)`; 9: `domains = domains + (dom,)` |
| 14 | Print ids | 10: `print(ids)` |
| 15 | Print names | 11: `print(names)` |
| 16 | Print domains | 12: `print(domains)` |

*The screen for "3", "riya@shop.in", "aman@mail.com", "geet@school.org":*

```text
How many IDs? 3
E-mail ID: riya@shop.in
E-mail ID: aman@mail.com
E-mail ID: geet@school.org
('riya@shop.in', 'aman@mail.com', 'geet@school.org')
('riya', 'aman', 'geet')
('shop.in', 'mail.com', 'school.org')
```

**Answer.** `partition("@")` always gives three strings, so it can be unpacked into `user, at, dom` safely; an ID without `@` gives the whole ID as the user and an empty domain (the second run). NCERT's hint is `split()`, which works too for IDs with exactly one `@`.

*Other inputs:* "2", "admin", "meera@cs.org" → `('admin', 'meera@cs.org')` / `('admin', 'meera')` / `('', 'cs.org')`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
