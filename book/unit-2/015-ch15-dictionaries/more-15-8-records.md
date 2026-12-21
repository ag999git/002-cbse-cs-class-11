# Online for 15.8: records as values

*Chapter 15 · section 15.8. Records and lists as values on more examples, a dictionary as a value (beyond the syllabus) with the book's figure in colour, and the flowchart of the records program.*

## Explained: A record under an employee code

The code is the key (no two members of staff share it); the value is the record (name, salary). Reading a field takes two steps: the key, then the position.

```python
staff = {"E1": ("Alice", 32000), "E2": ("Bob", 28000), "E3": ("Carol", 30000)}
```

| Expression | Python gives |
|---|---|
| `staff["E2"]` | `('Bob', 28000)` |
| `staff["E2"][0]` | `'Bob'` |
| `staff["E3"][1] + 1000` | `31000` |
| `len(staff["E1"])` | `2` |
| `staff["E4"][0]` | error: `KeyError: 'E4'` |

A loop over `items()` can unpack the record too, with brackets around its two names:

```text
 1  staff = {"E1": ("Alice", 32000), "E2": ("Bob", 28000), "E3": ("Carol", 30000)}
 2  for code, (name, salary) in staff.items():
 3      if salary >= 30000:
 4          print(code, name)
```

*The screen:*

```text
E1 Alice
E3 Carol
```

## Sometimes asked: A list as a value

A record (a tuple) cannot change; a **list** as the value can grow. Each customer's cart is a list kept under the customer's name: line 2 appends to Aman's list in place.

```text
 1  carts = {"Riya": ["Cap", "Socks"], "Aman": ["Jeans"]}
 2  carts["Aman"].append("Belt")
 3  carts["Geet"] = []
 4  for name, cart in carts.items():
 5      print(name, len(cart), cart)
```

*The screen:*

```text
Riya 2 ['Cap', 'Socks']
Aman 2 ['Jeans', 'Belt']
Geet 0 []
```

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

## Beyond the syllabus: A dictionary as a value

The book's figure of section 15.8, in colour: `marks[103][1]` is read in two steps, the key first and then the position inside the record.

![The record dictionary marks: each roll number leads to a (name, marks) tuple; marks[103][1] is read in two steps, the key 103 gives the record and the position 1 gives 91](../../assets/images/ch15/c15-col-record.png){ width="990" }

The value may itself be a dictionary: each member of staff's details under names. It is read in the same two steps: `staff["Bob"]` gives Bob's dictionary, and `["sales"]` the value in it.

```python
staff = {"Alice": {"sales": 45, "city": "Noida"}, "Bob": {"sales": 38, "city": "Pune"}}
```

| Expression | Python gives |
|---|---|
| `staff["Bob"]` | `{'sales': 38, 'city': 'Pune'}` |
| `staff["Bob"]["sales"]` | `38` |
| `staff["Alice"]["city"]` | `'Noida'` |
| `len(staff["Alice"])` | `2` |
| `"city" in staff` | `False` |
| `"city" in staff["Bob"]` | `True` |
| `staff["Bob"]["age"]` | error: `KeyError: 'age'` |

`"city" in staff` is `False`: `in` asks about the keys of `staff`, the names. A value inside is changed in the same two steps:

```text
 1  staff = {"Alice": {"sales": 45, "city": "Noida"}, "Bob": {"sales": 38, "city": "Pune"}}
 2  staff["Bob"]["sales"] = staff["Bob"]["sales"] + 5
 3  for name in staff:
 4      print(name, staff[name]["sales"])
```

*The screen:*

```text
Alice 45
Bob 43
```

</div>

## Explained: The flowchart of the names above 75

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python.

### The names of the students above 75 (15.8) {#records}

*In the book: section 15.8.* The marks of a class are kept with the roll number as the key and (name, marks) as the value. Make a list of the names of the students with marks above 75.

![Flowchart of The names of the students above 75 (15.8): its path in orange](../../assets/images/ch15/c15-web-records-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  marks = {101: ("Aman", 82), 102: ("Geet", 74),
 2           103: ("Riya", 91), 104: ("Kabir", 75)}
 3  print(marks[103])
 4  print(marks[103][0])
 5  above = []
 6  for roll in marks:
 7      name, m = marks[roll]
 8      if m > 75:
 9          above.append(name)
10  print(above)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | marks = {101: ("Aman", 82), 102: ("Geet", 74), 103: ("Riya", 91), 104: ("Kabir", 75)} | 1–2: `marks = {101: ("Aman", 82), 102: ("Geet", 74), 103: ("Riya", 91), 104: ("Kabir", 75)}` |
| 3 | Print marks[103] | 3: `print(marks[103])` |
| 4 | Print marks[103][0] | 4: `print(marks[103][0])` |
| 5 | above = [] | 5: `above = []` |
| 6 | Take the keys of marks | 6: `for roll in marks:` |
| 7 | A key left? | 6: `for roll in marks:` |
| 8 | roll = the next key | 6: `for roll in marks:` |
| 9 | name, m = marks[roll] | 7: `name, m = marks[roll]` |
| 10 | m > 75? | 8: `if m > 75:` |
| 11 | above.append(name) | 9: `above.append(name)` |
| 12 | Print above | 10: `print(above)` |

*Box note:* a `for` loop over a dictionary is drawn as three boxes: *take the keys* (or *the pairs*, for `items()`), *a key left?*, and *the next key*. The flowchart's run takes a list of the keys first, because a dictionary has no positions; Python's own loop gives the same keys in the same order.

*The screen:*

```text
('Riya', 91)
Riya
['Aman', 'Riya']
```

**Answer.** Each record is unpacked into `name` and `m`; only marks above 75 are appended. Kabir's 75 is not above 75.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
