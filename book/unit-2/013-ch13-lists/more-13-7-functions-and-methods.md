# Online for 13.7: functions and methods for lists

*Chapter 13 · section 13.7. Every function and method of the syllabus on more lists, with what each gives back; `insert()` at every kind of position; sorting strings; and two traps.*

## See it: List lab

The interactive [List lab](see-it-list-lab.md) applies any method to a list of your choice and shows the list before and after, what came back, and any error.

## Practice: The functions on more lists

None of them changes the list. `sum()` adds numbers only (and gives 0 for the empty list); `max()` and `min()` need at least one item.

| Expression | Python gives |
|---|---|
| `len(wish)` | `3` |
| `max(wish)` | `'Jeans'` |
| `min(wish)` | `'Belt'` |
| `sorted(wish)` | `['Belt', 'Cap', 'Jeans']` |
| `sorted(wish, reverse=True)` | `['Jeans', 'Cap', 'Belt']` |
| `len(nums)` | `4` |
| `max(nums)` | `8.5` |
| `min(nums)` | `-2` |
| `sum(nums)` | `9.5` |
| `sorted(nums)` | `[-2, 0, 3, 8.5]` |
| `sum(wish)` | error: `TypeError: unsupported operand type(s) for +: 'int' and 'str'` |
| `max([])` | error: `ValueError: max() iterable argument is empty` |
| `sum([])` | `0` |
| `max([7])` | `7` |

## Explained: Each method, step by step

Each table starts from the list in its first line and shows the list after every line, and what the line gave back. The two figures of section 13.7 come first, larger.

![pop(2), remove(2) and del L[2] on the list [5, 2, 9, 2]: by position or by value, and what each gives back](../../assets/images/ch13/c13-pop-remove-del-v5-2.png){ width="720" }

*By position or by value: `pop(2)` and `del L[2]` remove the item at position 2 (the 9); `remove(2)` removes the first item equal to 2. Only `pop()` gives the item back.*

![r = s.sort() and t = sorted(s): one list sorted in place and None given back, against a new sorted list with s unchanged](../../assets/images/ch13/c13-sort-sorted-v5-2.png){ width="720" }

*`s.sort()` sorts the one list in place and gives back `None`; `sorted(s)` leaves `s` as it was and gives back a new sorted list.*

| Line | `c` after it | `r` after it |
|---|---|---|
| `c = ["T-shirt", "Jeans"]` | `['T-shirt', 'Jeans']` | – |
| `r = c.append("Cap")` | `['T-shirt', 'Jeans', 'Cap']` | `None` |
| `r = c.append(["Belt", "Socks"])` | `['T-shirt', 'Jeans', 'Cap', ['Belt', 'Socks']]` | `None` |
| `r = c.extend(["Belt"])` | `['T-shirt', 'Jeans', 'Cap', ['Belt', 'Socks'], 'Belt']` | `None` |
| `r = c.extend("ab")` | `['T-shirt', 'Jeans', 'Cap', ['Belt', 'Socks'], 'Belt', 'a', 'b']` | `None` |

| Line | `c` after it | `r` after it |
|---|---|---|
| `c = ["T-shirt", "Jeans", "Cap", "Jeans"]` | `['T-shirt', 'Jeans', 'Cap', 'Jeans']` | – |
| `r = c.remove("Jeans")` | `['T-shirt', 'Cap', 'Jeans']` | `None` |
| `r = c.pop(0)` | `['Cap', 'Jeans']` | `'T-shirt'` |
| `r = c.pop()` | `['Cap']` | `'Jeans'` |
| `r = c.pop(5)` | stops: `IndexError: pop index out of range` | |

| Line | `s` after it | `r` after it |
|---|---|---|
| `s = [12, 7, 15, 9, 15]` | `[12, 7, 15, 9, 15]` | – |
| `r = s.count(15)` | `[12, 7, 15, 9, 15]` | `2` |
| `r = s.index(15)` | `[12, 7, 15, 9, 15]` | `2` |
| `r = s.index(15, 3)` | `[12, 7, 15, 9, 15]` | `4` |
| `r = s.reverse()` | `[15, 9, 15, 7, 12]` | `None` |
| `r = s.sort()` | `[7, 9, 12, 15, 15]` | `None` |
| `r = s.sort(reverse=True)` | `[15, 15, 12, 9, 7]` | `None` |
| `r = s.clear()` | `[]` | `None` |

`s.index(15, 3)` starts looking at position 3, so it finds the second 15, at position 4 (a second argument is sometimes asked). `pop(5)` on a two-item list is an `IndexError`.

## Explained: `insert()` at every kind of position

Each row starts from `L = ["a", "b", "c"]`. The new item goes **before** the item now at that position; a position past the end adds it at the end, and one before the start puts it first. `insert()` never gives an error for its position.

| Call | `L` after it |
|---|---|
| `L.insert(0, "x")` | `['x', 'a', 'b', 'c']` |
| `L.insert(2, "x")` | `['a', 'b', 'x', 'c']` |
| `L.insert(3, "x")` | `['a', 'b', 'c', 'x']` |
| `L.insert(99, "x")` | `['a', 'b', 'c', 'x']` |
| `L.insert(-1, "x")` | `['a', 'b', 'x', 'c']` |
| `L.insert(-3, "x")` | `['x', 'a', 'b', 'c']` |
| `L.insert(-99, "x")` | `['x', 'a', 'b', 'c']` |

## Explained: Sorting strings

Strings are sorted character by character by their codes (section 12.5): capitals before small letters, and digits before both. So the strings `"10"`, `"100"` and `"9"` sort as words, not as numbers: `"1"` comes before `"9"`. Turn them into numbers first to sort them as numbers.

| Expression | Python gives |
|---|---|
| `sorted(["cap", "Belt", "jeans", "Apron"])` | `['Apron', 'Belt', 'cap', 'jeans']` |
| `sorted(["10", "9", "100"])` | `['10', '100', '9']` |
| `sorted([10, 9, 100])` | `[9, 10, 100]` |
| `sorted(["b", "a"], reverse=True)` | `['b', 'a']` |
| `sorted("Lists")` | `['L', 'i', 's', 's', 't']` |
| `sorted([True, False, 1, 0])` | `[False, 0, True, 1]` |

## Common mistakes: two traps of methods that give back `None`

A method that changes the list in place (`append()`, `sort()`, `reverse()` and the others of section 13.7) gives back `None`. Using what it gives back as if it were the list is the trap in both programs below.

!!! warning "Common mistake: thinking that `L1 == L1.reverse()` compares a list with its reverse"

    **The wrong idea:** `print(L1 == L1.reverse())` prints whether `L1` reads the same backwards.

    **Why it is wrong:** `L1.reverse()` reverses `L1` in place and gives back `None`, so the comparison is `L1 == None`: always `False`. And `L1` has been reversed on the way.

    **The right form:** `L1 == L1[::-1]` compares the list with a reversed **copy** and leaves `L1` as it was.

*Based on a question of an older school paper.*

```text
 1  L1 = [1, 3, 5]
 2  print(L1 == L1.reverse())
 3  print(L1)
```

*The screen:*

```text
False
[5, 3, 1]
```

With the right form: `[1, 3, 1] == [1, 3, 1][::-1]` is `True`.

!!! warning "Common mistake: thinking that a method that changes the list can be used in an expression"

    **The wrong idea:** `a.sort() + [10]` gives the sorted list with 10 at the end.

    **Why it is wrong:** `a.sort()` gives back `None`, and `None + [10]` cannot be worked out:

    **The right form:** sort first, then use the list: `a.sort()` on its own line, then `b = a + [10]`; or in one line `b = sorted(a) + [10]`, because `sorted()` gives back a list.

```text
 1  a = [3, 1, 2]
 2  b = a.sort() + [10]
```

*What Python says:* `TypeError: unsupported operand type(s) for +: 'NoneType' and 'list'` (on line 2).


---

*Every output and every error message on this page was made by running Python 3.12.0.*
