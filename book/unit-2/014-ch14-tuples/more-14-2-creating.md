# Online for 14.2: creating a tuple

*Chapter 14 · section 14.2. Every way to make a tuple, the one-item traps on more values, `tuple()` of everything it accepts and what it refuses, and what a typed string gives.*

## Practice: Every way to make a tuple

Round brackets with commas, commas alone, or `tuple()` of something that can be gone through item by item.

| Expression | Python gives |
|---|---|
| `()` | `()` |
| `tuple()` | `()` |
| `(5,)` | `(5,)` |
| `5,` | `(5,)` |
| `"M",` | `('M',)` |
| `(1, 2, 3)` | `(1, 2, 3)` |
| `1, 2, 3` | `(1, 2, 3)` |
| `tuple([1, 2])` | `(1, 2)` |
| `tuple((4, 5))` | `(4, 5)` |
| `tuple(range(3))` | `(0, 1, 2)` |

## Common mistakes: The one-item traps

Only the comma makes a one-item tuple. Two traps are not in the book:

- `type(5,)` is `int`: inside the brackets of a call, a comma separates the values given to the function, so the comma after 5 is not a tuple's comma. `type((5,))` is `tuple`.
- `len(("Cap"))` is 3: `("Cap")` is the string, and `len()` counts its characters; `len(("Cap",))` is 1.

| Expression | Python gives |
|---|---|
| `type((5))` | `<class 'int'>` |
| `type((5,))` | `<class 'tuple'>` |
| `type(5,)` | `<class 'int'>` |
| `("M") * 3` | `'MMM'` |
| `("M",) * 3` | `('M', 'M', 'M')` |
| `(5) + 1` | `6` |
| `(5,) + (1,)` | `(5, 1)` |
| `len(("Cap",))` | `1` |
| `len(("Cap"))` | `3` |
| `(5) == 5` | `True` |

## Explained: `tuple()` of everything

`tuple()` takes **one** thing that can be gone through item by item (a string, a list, a tuple, a `range()`) and makes each piece one item. A number or `None` cannot be gone through; two values are one too many.

| Expression | Python gives |
|---|---|
| `tuple("12 5")` | `('1', '2', ' ', '5')` |
| `tuple("")` | `()` |
| `tuple([])` | `()` |
| `tuple(range(5, 0, -1))` | `(5, 4, 3, 2, 1)` |
| `tuple([[1, 2], [3]])` | `([1, 2], [3])` |
| `tuple(5)` | error: `TypeError: 'int' object is not iterable` |
| `tuple(5.0)` | error: `TypeError: 'float' object is not iterable` |
| `tuple(None)` | error: `TypeError: 'NoneType' object is not iterable` |
| `tuple(1, 2)` | error: `TypeError: tuple expected at most 1 argument, got 2` |

To make a tuple of the number 5, write `(5,)`; to make one of 1 and 2, write `(1, 2)`: `tuple(1, 2)` is `TypeError: tuple expected at most 1 argument, got 2`.

## Explained: A typed string gives characters, not numbers

`input()` always gives a string. `tuple()` of it gives **every character**, spaces included; `split()` gives the words, still strings.

```text
 1  line = input("Numbers: ")
 2  print(tuple(line))
 3  print(tuple(line.split()))
```

*The screen for '12 5 7':*

```text
Numbers: 12 5 7
('1', '2', ' ', '5', ' ', '7')
('12', '5', '7')
```

To get numbers, turn each word into an `int` as it is read, and join it to the tuple (as Program 4 of section 14.9 does with one price at a time):

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  print(T)
 5  print(sum(T))
```

*The screen for '12 5 7':*

```text
Numbers: 12 5 7
(12, 5, 7)
24
```

## Explained: Why this book never uses `eval(input())`

Some books read a whole tuple in one line with `eval(input())`: the user types `(12, 5, 7)` and gets a tuple. But `eval()` **runs whatever is typed** as Python, so a user could type a command instead of a tuple, and the program would carry it out. This book reads values the safe way above: `split()` the line, then `int()` of each word.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
