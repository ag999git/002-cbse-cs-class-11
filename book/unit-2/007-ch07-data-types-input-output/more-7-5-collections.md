# Online for 7.5: collections

*Chapter 7 · section 7.5. One linked page and six short notes for the section on collections.*

| Online page | What you will find |
|---|---|
| [Beyond syllabus: Sets](beyond-sets.md) | The fifth collection, not in the syllabus: no order, no repeats |

## Why a dictionary is called a mapping

Why does the syllabus call a dictionary a **mapping**? Hold a paper map of your town. Each place on the ground, the school, the metro station, the hospital, has **one point** on the map, and each point on the map stands for one place on the ground. The map **links** the things in one world to the things in another. That linking is what the word **mapping** means.

![A map links each place on the ground to one point on paper, and each point back to its place](../../assets/images/ch07/c07-fig-map-two-way.png){ width="640" }

A **dictionary**, like `alice_dict`, is Python's mapping. It links each **key** to one **value**, like a printed dictionary that links each word to its meaning, or your phone's contacts, which link each name to a number. Here is a dictionary of three students' marks:

```python
report = {"Riya": 92, "Arjun": 88, "Meera": 92}
print(report["Arjun"])   # the value of the key "Arjun"
print(len(report))       # how many key: value pairs
print(report)
```

```text
88
3
{'Riya': 92, 'Arjun': 88, 'Meera': 92}
```

Does a dictionary work both ways, like the paper map? A paper map does: from a place you find its point, and from a point you find its place. A dictionary works **one way only: from the key to the value.** `report["Arjun"]` gives 88 at once, but there is no `report[88]` that gives back "Arjun". The reason is in the figure: **each key leads to exactly one value, but a value may belong to several keys.** Riya and Meera both scored 92, so "whose mark is 92?" has two answers. A printed dictionary is the same: from a word you find its meaning at once, but from a meaning it is hard to find the word.

![Each key leads to one value; two keys may share a value](../../assets/images/ch07/c07-fig-dict-arrows.png){ width="360" }

!!! note "If you study Mathematics: a dictionary is a function"

    In Class XI Mathematics, a function links each element of one set to exactly one element of another, drawn as arrows, as in the figure above. A dictionary is such a function, written as pairs: it works one way, and one key cannot have two values (a key written twice keeps its last value).

## The families of types as sets

![The built-in data types, with the chapter that teaches each; the mutable types in orange](../../assets/images/ch07/c07-v2-types-tree-v16-3.png){ width="720" }

A family is a group of types that allow the same operations: every number can do arithmetic; every sequence has positions and `len()`; a mapping finds a value by its key. A family is like a **set** in Mathematics. The family *Numbers* is the set {`int`, `float`, `complex`}: every `int` is a number, but not every number is an `int`. The syllabus lists Boolean as a family of its own, but inside Python `bool` is a kind of `int` (section 7.4), so in the picture beside it `bool` sits inside `int`. *Where Python differs from Mathematics:* in Mathematics every whole number is also a real number, but in Python `5` is an `int`, not a `float`, because the two are stored differently.

![The family Numbers as a set: bool inside int](../../assets/images/ch07/c07-fig-venn-numbers.png){ width="360" }

## Why the names are in small letters

!!! note "Why the names are in small letters"

    Python's style guide (PEP 8) writes variable names in small letters, with an underscore between words: `alice_list`, `alice_dict`, and the key `"full_time"`. The **value** keeps its capital: `"Alice"` is written as the store's records show it. Python tells small and capital letters apart, so `alice_list` and `Alice_list` would be two different names.

## Three sequences side by side

![Three sequences: each item in a numbered place, from 0](../../assets/images/ch07/c07-fig-three-sequences.png){ width="640" }

**Reading the figure.** Each row is one of the three programs of section 7.5. The orange numbers under the boxes are the positions. All three are sequences; only the list can have an item replaced.

## Dictionary keys: they cannot repeat

The book says that each key leads to exactly one value, and that keys cannot repeat. What happens if you write a key twice?

```python
d = {"sales": 45, "sales": 50}
print(d)
print(len(d))
```

```text
{'sales': 50}
1
```

Python keeps **one** key `"sales"`, with the **last** value written for it, 50; the dictionary has one pair, not two. Giving a value to a key that exists replaces its value in the same way (section 7.6).

Can anything be a key? Numbers, strings and tuples can; a list cannot:

```python
d = {(28.61, 77.21): "New Delhi"}
print(d[(28.61, 77.21)])
d2 = {[1, 2]: "list key"}
```

```text
New Delhi
TypeError: unhashable type: 'list'
```

A key must be a value that cannot change, such as a number, a string or a tuple; a list can change, so Python refuses it ("unhashable" is Python's word for this). Chapter 15 explains why.

## Forward and backward positions

Every sequence can be counted from the front, from 0, or from the back, from −1:

![The string "Alice": forward positions 0 to 4, backward positions −5 to −1](../../assets/images/ch07/c07-fig-two-way-index.png){ width="560" }

```python
name = "Alice"
print(name[0], name[-1])
print(name[4], name[-5])
print(name[5])
```

```text
A e
e A
IndexError: string index out of range
```

Position −1 is always the **last** item, whatever the length. Position 5 does not exist in a string of five characters (they are 0 to 4), so Python stops with an `IndexError`. Lists and tuples count the same way. Chapter 12 shows more.
