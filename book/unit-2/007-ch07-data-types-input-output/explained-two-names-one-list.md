# Explained: two names, one list

*Chapter 7 · Explained. Section 7.6 promised this page: what happens when two names are tied to the same list, and why a change made through one name is seen through the other.*

## The store problem

The developer keeps Alice's row as a list. A new program needs the same row under a shorter name, so it writes
`target = alice_list`, and then corrects her sales to 60 through `target`. What does `alice_list` show now?

```python
alice_list = ["Alice", 45, 48250.75, True]
target = alice_list            # a second name for the same list
target[1] = 60                 # change through the second name
print(alice_list[1])
print(id(target) == id(alice_list))
```

*Output:*

```text
60
True
```

`alice_list` shows 60 although the program never changed `alice_list` by that name. Why? Line 2 does **not** copy the
list. It ties a **second tag** to the **same** list object (Chapter 6, section 6.7). Line 3 changes one item of that one
object, so both tags see the change. Line 5 proves it: the two identity numbers are equal.

## Step by step

| After line | Names and the objects they are tied to | The list object |
|:-:|---|---|
| 1 | alice_list → list A | list A: ["Alice", 45, 48250.75, True] |
| 2 | alice_list → list A; target → list A | list A (one object, two tags) |
| 3 | alice_list → list A; target → list A | list A: ["Alice", 60, 48250.75, True] |

You can watch the same steps drawn as arrows in the free website **Python Tutor** (pythontutor.com): paste the program,
press "Visualize", and step through it.

## The same steps with an int

Now do the same with a number. Is it the same story?

```python
sales = 45
y = sales                      # a second name for the same int
sales = sales + 15             # the name sales moves to a new int
print(sales, y)
print(id(sales) == id(y))
```

*Output:*

```text
60 45
False
```

No. `y = sales` ties a second tag to the int 45, as before. But an int cannot be changed, so `sales = sales + 15` makes
a **new** object, 60, and moves only the tag `sales`. The tag `y` stays on 45. Line 5 shows it: two different objects.

## A comparison: a shared document and a downloaded file

Think of a document that you share with friends **by a link**: a document edited in place. The link stays the same, and
everyone who has it sees your change at once. That is a **mutable** object with two names: one object, two tags. Now
think of a file you **download and send** as a copy, such as a PDF: to "change" it you make a new file, and a friend who
has the old one still sees the old version. That is an **immutable** object: a "change" is a new object.

| In the comparison | In Python |
|---|---|
| A document | An object |
| Its link | Its identity, `id()` |
| Editing a shared document: the same link | Changing a mutable object: the same `id` |
| A "changed" file is a new file | `sales = sales + 15` ties the name to a new object |
| A friend with the old file still sees the old one | Another name tied to the old object still sees the old value |
| Two friends with one link both see an edit | Two names tied to one list both see a change |

Where does the comparison stop? A file can be edited with special software; a Python `int`, `str` or `tuple` can never
be changed in place, by any means.

## A fine point: an identity number can be used again

An identity number belongs to an object **only while the object exists**. When no name is tied to an object any more,
Python throws it away, and its number may be given to a new object later. It is like a token at a cloakroom: while
your bag is there, token 17 is yours alone; after you collect the bag, the same token may be given to the next person.
So compare identity numbers only of objects that both still exist, as the programs above do.

## How to make a real copy

To get a **second list** with the same items, so that a change to one does not show in the other, make a copy.
Chapter 13 (Lists) shows how; for now, remember that `b = a` never copies.

## Predict the output

**1.** Predict the output.

```python
a = [1, 2, 3]
b = a
b[0] = 9
print(a)
```

**Answer.** `[9, 2, 3]`. *Why:* b is a second name for the same list, so the change is seen through a.

**2.** Predict the output.

```python
a = [1, 2, 3]
b = [1, 2, 3]
b[0] = 9
print(a)
```

**Answer.** `[1, 2, 3]`. *Why:* b is tied to a NEW list made by the second line, so a is not changed.

**3.** Predict the output.

```python
d = {"sales": 45}
e = d
e["sales"] = 50
print(d["sales"])
```

**Answer.** `50`. *Why:* A dictionary is mutable too: d and e are one object.

**4.** Predict the output.

```python
s = "Alice"
t = s
t = "Bob"
print(s)
```

**Answer.** `Alice`. *Why:* t = "Bob" moves the tag t to a new string; s still shows Alice.

**5.** Predict the output.

```python
x = 10
y = x
x = x + 1
print(x, y)
```

**Answer.** `11 10`. *Why:* An int cannot change: x moves to a new object 11; y stays on 10.


---

*Every output on this page was made by running Python 3.12.0.*
