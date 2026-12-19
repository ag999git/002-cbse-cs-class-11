# Online for 8.4: logical operators

*Chapter 8 · section 8.4. Four items for the section on logical operators: `and` and `or` with any values, `not` and comparisons, short-circuit drills, and evaluating in steps.*

*The book's picture for this section, larger:*

![1 or 0 and 1: and first; at each step the operand that decides is given back](../../assets/images/ch08/c08-w2-or-and-v10-2.png){ width="720" }

## Practice: `and` and `or` with any values

`and` gives back the first operand that counts as false, or the last one; `or` gives back the first operand that counts as true, or the last one. Only `not` always gives a `bool`.

| Expression | Value | Why |
|---|:-:|---|
| `0 and 5` | `0` | 0 counts as false: `and` stops and gives it back |
| `5 and 0` | `0` | 5 counts as true: `and` gives its right side |
| `5 and 7` | `7` | both count as true: the last one |
| `0 or 5` | `5` | 0 counts as false: `or` gives its right side |
| `5 or 0` | `5` | 5 counts as true: `or` stops and gives it back |
| `"" or "Guest"` | `'Guest'` | the empty string counts as false |
| `[] or [0]` | `[0]` | `[]` is empty, so false; `[0]` has one item, so true |
| `None or 0` | `0` | both count as false: the last one |
| `not 5` | `False` | `not` always gives a bool |
| `not ""` | `True` | the empty string counts as false, so `not` gives True |

## Explained: `not` and comparisons

`not` is weaker than every comparison, so `not a == b` means `not (a == b)`. But `not` cannot stand on the right of `==` without brackets: `a == not b` is a `SyntaxError`; write `a == (not b)`.

```pycon
>>> a, b = 3, 4
>>> not a == b
True
>>> a == not b
SyntaxError: invalid syntax
>>> a == (not b)
False
```

## Practice: Short-circuit drills

Which lines stop with an error? The right side of `and` is worked out only when the left side is true; the right side of `or` only when the left side is false.

| Expression | Result |
|---|---|
| `0 and 1 / 0` | `0` (the division is never done) |
| `1 or 1 / 0` | `1` (the division is never done) |
| `1 and 1 / 0` | `ZeroDivisionError` (the division is worked out) |
| `0 or 1 / 0` | `ZeroDivisionError` (the division is worked out) |
| `1 / 0 or 1` | `ZeroDivisionError` (the division is worked out) |

## Practice: Evaluating in steps

Each of the four long expressions below is worked out one operator at a time, in Python's own order, as in section 8.7 of the book. Try it first, then compare.

`(5 < 10) and (10 < 5) or (3 < 18) and not 8 < 18`

1. `True and 10 < 5 or (3 < 18 and (not 8 < 18))`
2. `10 < 5 or (3 < 18 and (not 8 < 18))`
3. `False or (3 < 18 and (not 8 < 18))`
4. `3 < 18 and (not 8 < 18)`
5. `True and (not 8 < 18)`
6. `not 8 < 18`
7. `not True`
8. `False`

`7 and not 7 or 0`

1. `not 7 or 0`
2. `False or 0`
3. `0`

`not (3 > 1) or 2 == 2`

1. `not True or 2 == 2`
2. `False or 2 == 2`
3. `2 == 2`
4. `True`

`5 > 3 and 2 ** 3 == 8`

1. `True and 2 ** 3 == 8`
2. `2 ** 3 == 8`
3. `8 == 8`
4. `True`


---

*Every output on this page was made by running Python 3.12.0.*
