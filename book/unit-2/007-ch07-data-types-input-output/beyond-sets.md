# Beyond syllabus: sets

*Chapter 7 · Beyond syllabus. Section 7.5 meets the set in one paragraph. Sets are not in the Class XI syllabus, but you will see them in programs and in some question papers. Here is what a set is and what it can do.*

## A set keeps each item once

A **set** holds items with no order and no positions, and never the same item twice. Write it in curly brackets, with
single items (a dictionary has key: value pairs). If you write an item twice, the set keeps it once:

```pycon
>>> langs = {"Hindi", "English", "Tamil", "Hindi"}
>>> len(langs)
3
>>> type(langs)
<class 'set'>
```

The set has 3 items, not 4. Python may show the items in any order: a set keeps no order.

## No positions

A set has no positions, so it cannot give you "the item in place 0":

```pycon
>>> langs = {"Hindi", "English", "Tamil"}
>>> langs[0]
TypeError: 'set' object is not subscriptable
>>> "Tamil" in langs
True
```

What a set **can** tell you, quickly, is whether an item is in it: `"Tamil" in langs` is `True` (the word `in` is
taught in Chapter 8).

## A set can change, but its items cannot

A set is **mutable**: items can be added and removed (with methods, which come in Chapter 12). But every item in a set
must be **immutable**: numbers, strings and tuples may be items; a list may not, because a list could change after it
was put in:

```pycon
>>> {1, 2, (3, 4)}
{1, 2, (3, 4)}
>>> {1, 2, [3, 4]}
TypeError: unhashable type: 'list'
```

## An empty set

`{}` is **not** an empty set. Curly brackets came to dictionaries first, so `{}` is an empty dictionary. An empty set
is written `set()`:

```pycon
>>> type({})
<class 'dict'>
>>> type(set())
<class 'set'>
```

## Removing repeats from a list

The commonest use of a set: turn a list into a set, and the repeats disappear.

```pycon
>>> marks = [85, 90, 85, 78, 90]
>>> set(marks)
{90, 85, 78}
>>> len(set(marks))
3
```

**Beyond this page:** a **frozenset** is a set that cannot be changed, as a tuple is a list that cannot be changed.

---

*Every output on this page was made by running Python 3.12.0.*
