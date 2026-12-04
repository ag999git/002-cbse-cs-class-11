# Online for 14.8: `partition()`

*Chapter 14 · section 14.8. `partition()` and `split()` on more strings, unpacking the three parts safely, and NCERT's programming problem 1 with its flowchart.*

## `partition()` and `split()` on more strings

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

## Unpacking the three parts safely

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

## NCERT's programming problem 1: user names and domains

NCERT's hint is `split()`; `partition("@")` does the job in one line for each ID and never fails. Each program is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### NCERT's problem 1: user names and domains of e-mail IDs {#email}

*NCERT's programming problem 1, our words.* Read the e-mail IDs of some students, typed on one line, into a tuple. Make two more tuples: one of the user names (the part before `@`) and one of the domains (the part after it). Print all three tuples.

![Flowchart of NCERT's problem 1: user names and domains of e-mail IDs: the path of "riya@shop.in aman@mail.com geet@school.org" in orange](../../assets/images/ch14/c14-web-email-path.png){ width="480" }

*The orange path is the run with the input "riya@shop.in aman@mail.com geet@school.org".*

```text
 1  line = input("E-mail IDs: ")
 2  ids = tuple(line.split())
 3  users = ()
 4  domains = ()
 5  for e in ids:
 6      user, at, domain = e.partition("@")
 7      users = users + (user,)
 8      domains = domains + (domain,)
 9  print(ids)
10  print(users)
11  print(domains)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input line | 1: `line = input("E-mail IDs: ")` |
| 3 | ids = tuple(line.split()) users = () domains = () | 2: `ids = tuple(line.split())`; 3: `users = ()`; 4: `domains = ()` |
| 4 | Take the items of ids | 5: `for e in ids:` |
| 5 | An item left? | 5: `for e in ids:` |
| 6 | e = the next item | 5: `for e in ids:` |
| 7 | user, at, domain = e.partition("@") users = users + (user,) domains = domains + (domain,) | 6: `user, at, domain = e.partition("@")`; 7: `users = users + (user,)`; 8: `domains = domains + (domain,)` |
| 8 | Print ids | 9: `print(ids)` |
| 9 | Print users | 10: `print(users)` |
| 10 | Print domains | 11: `print(domains)` |

*The screen for "riya@shop.in aman@mail.com geet@school.org":*

```text
E-mail IDs: riya@shop.in aman@mail.com geet@school.org
('riya@shop.in', 'aman@mail.com', 'geet@school.org')
('riya', 'aman', 'geet')
('shop.in', 'mail.com', 'school.org')
```

**Answer.** `partition("@")` always gives three strings, so it can be unpacked into `user, at, domain` safely; an ID without `@` gives the whole ID as the user and an empty domain. NCERT's hint is `split()`, which works too for IDs with exactly one `@`.

*Other inputs:* "admin" → `('admin',)` / `('admin',)` / `('',)`.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
