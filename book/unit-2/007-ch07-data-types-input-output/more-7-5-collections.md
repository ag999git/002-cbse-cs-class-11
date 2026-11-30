# Online for 7.5: collections

*Chapter 7 · section 7.5. More on the four collections, the mapping and the families of types.*

| Online page | What you will find |
|---|---|
| [Sets](beyond-sets.md) | The fifth collection, not in the syllabus: no order, no repeats |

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

A family is a group of types that allow the same operations: every number can do arithmetic; every sequence has positions and `len()`; a mapping finds a value by its key. A family is like a **set** in Mathematics. The family *Numbers* is the set {`int`, `float`, `complex`}: every `int` is a number, but not every number is an `int`. The syllabus lists Boolean as a family of its own, but inside Python `bool` is a kind of `int` (section 7.4), so in the picture beside it `bool` sits inside `int`. *Where Python differs from Mathematics:* in Mathematics every whole number is also a real number, but in Python `5` is an `int`, not a `float`, because the two are stored differently.

![The family Numbers as a set: bool inside int](../../assets/images/ch07/c07-fig-venn-numbers.png){ width="360" }

## Why the names are in small letters

!!! note "Why the names are in small letters"

    Python's style guide (PEP 8) writes variable names in small letters, with an underscore between words: `alice_list`, `alice_dict`, and the key `"full_time"`. The **value** keeps its capital: `"Alice"` is written as the store's records show it. Python tells small and capital letters apart, so `alice_list` and `Alice_list` would be two different names.

## Three sequences side by side

![Three sequences: each item in a numbered place, from 0](../../assets/images/ch07/c07-fig-three-sequences.png){ width="640" }

**Reading the figure.** Each row is one of the three programs of section 7.5. The orange numbers under the boxes are the positions. All three are sequences; only the list can have an item replaced.
