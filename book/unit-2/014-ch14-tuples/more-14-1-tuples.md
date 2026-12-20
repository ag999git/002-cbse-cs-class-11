# Online for 14.1: tuples

*Chapter 14 · section 14.1. Records on three more examples, why each is a tuple, items of every type, and how a tuple differs from a list that holds the same items.*

## Practice: Records on more examples

The book's record was a placed order. Here are three more records of the store's app. Each is a group of values about **one** thing, each field at a fixed position, and none of them should change once it is made.

### A delivery address

`address = ("Flat 12B", "Sector 62", "Noida", 201309)`

| Expression | Python gives |
|---|---|
| `address[2]` | `'Noida'` |
| `address[-1]` | `201309` |
| `len(address)` | `4` |

**Why a tuple:** Once the order is packed, the address on the parcel must not change by a slip in the program.

### A date

`placed = (4, 12, 2026)`

| Expression | Python gives |
|---|---|
| `placed[0]` | `4` |
| `placed[1]` | `12` |
| `placed[2] - 2000` | `26` |

**Why a tuple:** The day, month and year an order was placed are a fact; position 0 is always the day.

### A phone's screen size

`screen = (1080, 2400)`

| Expression | Python gives |
|---|---|
| `screen[0]` | `1080` |
| `screen[1]` | `2400` |
| `screen[0] * screen[1]` | `2592000` |

**Why a tuple:** The width and height of a screen in dots (pixels) are fixed for that phone; their product is the number of dots.

## Explained: Items of any type

The items of one tuple may be of different types, even lists, tuples and `None`. An item that is itself a tuple or a list counts as **one** item. **The order matters**: two tuples with the same items in another order are not equal. And `((),)` is not empty: it holds one item, the empty tuple.

| Expression | Python gives |
|---|---|
| `("Riya", 17, 91.5, True)[3]` | `True` |
| `len(("Riya", 17, 91.5, True))` | `4` |
| `(None, None)` | `(None, None)` |
| `("Cap", ["S", "M"], 499)[1]` | `['S', 'M']` |
| `type(("Cap", ["S", "M"], 499)[1])` | `<class 'list'>` |
| `(1, 2, 3) == (3, 2, 1)` | `False` |
| `len(((),))` | `1` |
| `() == tuple()` | `True` |

## Explained: A tuple is not a list with the same items

A list and a tuple with the same items are **not equal**: `==` compares the type as well. Turn one into the other with `list()` or `tuple()` to compare the items.

| Expression | Python gives |
|---|---|
| `type(L)` | `<class 'list'>` |
| `type(t)` | `<class 'tuple'>` |
| `L == t` | `False` |
| `list(t) == L` | `True` |
| `tuple(L) == t` | `True` |
| `L[0] == t[0]` | `True` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
