# Online for 14.10: list or tuple?

*Chapter 14 · section 14.10. The book's table with every cell run by Python, memory and speed measured, and ten situations to choose for.*

## Practice: The table, run

Each line is run on its own after `c = [499, 1299]` and `t = (499, 1299)`; for a line that changes something, the table shows the list or the tuple after it. Python counts the methods too: a list has 11, a tuple 2.

| Operation | On the list `c` | Python gives | On the tuple `t` | Python gives |
|---|---|---|---|---|
| Read an item | `c[0]` | `499` | `t[0]` | `499` |
| A slice | `c[0:1]` | `[499]` | `t[0:1]` | `(499,)` |
| One item | `[5]` | `[5]` | `(5,)` | `(5,)` |
| Change an item | `c[0] = 450` | now `[450, 1299]` | `t[0] = 450` | stops: `TypeError: 'tuple' object does not support item assignment` |
| Add an item | `c.append(99)` | now `[499, 1299, 99]` | `t.append(99)` | stops: `AttributeError: 'tuple' object has no attribute 'append'` |
| Add, the other way | `c = c + [99]` | now `[499, 1299, 99]` | `t = t + (99,)` | now `(499, 1299, 99)` |
| Remove an item | `c.remove(499)` | now `[1299]` | `t.remove(499)` | stops: `AttributeError: 'tuple' object has no attribute 'remove'` |
| Remove, the other way | `del c[0]` | now `[1299]` | `t = t[1:]` | now `(1299,)` |
| `+=` | `c += [7]` | now `[499, 1299, 7]` | `t += (7,)` | now `(499, 1299, 7)` |
| As a dictionary key (Chapter 15) | `{c: "x"}` | stops: `TypeError: unhashable type: 'list'` | `{t: "x"}` | `{(499, 1299): 'x'}` |

"Unhashable" means that a list cannot be a dictionary key, because it can change (Chapter 15).

## Explained: Memory, measured

`sys.getsizeof()` gives the bytes Python uses for the tuple or list itself (not for the items it points to). Measured with Python 3.12.0 on a 64-bit computer:

| Items | Tuple (bytes) | List (bytes) |
|:-:|:-:|:-:|
| 0 | 40 | 56 |
| 1 | 48 | 64 |
| 2 | 56 | 72 |
| 3 | 64 | 88 |
| 5 | 80 | 104 |

A list keeps a little more, because it must be ready to grow. When items are appended one by one, it takes room for several at a time, so its size jumps: the sizes of a list after 0, 1, 2, … 9 appends are `[56, 88, 88, 88, 88, 120, 120, 120, 120, 184]`. A tuple never grows, so it takes exactly the room its items need.

## Explained: Speed, measured

Two jobs, each timed many times with Python's `timeit` on the computer that made this page (Python 3.12.0); the times differ from computer to computer, but the comparison does not change much.

| Job | Result |
|---|---|
| Make `(1, 2, 3, 4, 5)` against `[1, 2, 3, 4, 5]` | The tuple is made **several times** faster: between about 5 and 12 times in repeated runs |
| Go through 1,000 items with a `for` loop | About the **same** time for both |

The tuple is made faster because Python builds a tuple of fixed values once, when it reads the program, and only hands it over at each run; a list must be built new every time, as it may be changed. Going through the items is the same work for both. Some books say that "a tuple is faster to go through": the measurement does not bear this out. None of this matters for the programs of this book: choose by "will this group change?".

## Practice: Ten situations

| Situation | Choose | Why |
|---|---|---|
| The colours a T-shirt comes in this season | Tuple | Fixed for the season |
| The messages of a chat, new ones arriving | List | It grows |
| A point on a map: latitude and longitude | Tuple | A fixed pair, a record |
| The marks of a class, to be sorted in place | List | `sort()` changes it |
| The brand's logo colour as red, green and blue: `(197, 90, 17)` | Tuple | A fixed record of three numbers |
| The orders waiting to be packed | List | Orders are added and removed |
| A date of birth: day, month, year | Tuple | A fact that does not change |
| A playlist the user edits | List | Songs are added, removed and moved |
| The quotient and remainder of a division | Tuple | `divmod()` gives a tuple |
| The runs of an innings, ball by ball, while the match is on | List | A new ball adds an item |

## Compare: Tuples, Java's records and C's structs

The page [Tuples in Python, records in Java, structs in C](compare-tuples-records-and-structs.md) writes the same placed order in the three languages, in code, and shows what each lets you change.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
