# Online for 8.7: precedence and evaluation

*Chapter 8 · section 8.7. Five items for the section on precedence: the full table, kinds of expression, type promotion, `divmod()`, and the Expression stepper.*

## Explained: The full precedence table

The book's Table 8.7 has the operators of the syllabus. Here they are with the bitwise operators (section 8.2 online) in their places, from Python's own reference, highest first.

| Level | Operators | Groups |
|:-:|---|---|
| 1 | `( )` brackets | |
| 2 | `**` | from the **right** |
| 3 | unary `+x`, `-x`, `~x` | |
| 4 | `*`  `/`  `//`  `%` | from the left |
| 5 | `+`  `-` | from the left |
| 6 | `<<`  `>>` | from the left |
| 7 | `&` | from the left |
| 8 | `^` | from the left |
| 9 | `\|` | from the left |
| 10 | `<` `>` `<=` `>=` `==` `!=` `is` `is not` `in` `not in` | a **chain**: `a < b < c` means `a < b and b < c` |
| 11 | `not` | |
| 12 | `and` | from the left |
| 13 | `or` | from the left |

Some books list `is` and `in` on separate levels below the comparisons, and `=` as a level of its own. In Python they share one level, and `=` is not an operator inside an expression: it makes a statement.

```pycon
>>> -2 ** 2
-4
>>> 2 ** -1
0.5
>>> 1 + 2 << 1
6
>>> 5 & 3 == 1
True
```

Read them with the table: `-2 ** 2` is `-(2 ** 2)`, because `**` is stronger than the unary minus; `1 + 2 << 1` is `(1 + 2) << 1`; and `&` is stronger than `==`, so `5 & 3 == 1` means `(5 & 3) == 1`. When in doubt, write brackets.

## Explained: Kinds of expression

An expression is named after its operators. The smallest parts are **atoms**: names, literals, and values in brackets.

| Kind | Example | Its value |
|---|---|---|
| Arithmetic | `price * qty` | `998.0` |
| Relational | `total > 999` | `True` |
| Logical | `total > 999 and member` | `False` |
| String | `"Size " + "M"` | `'Size M'` |
| Compound | `price * qty > 999 or member` | `False` |
| An atom alone | `total` | `1500` |

(with `price = 499.0`, `qty = 2`, `total = 1500`, `member = False`)

## Explained: Type promotion

When two numbers of different types meet, the narrower one is converted to the wider: `bool` → `int` → `float` → `complex`. Nothing is lost.

```pycon
>>> True + 2
3
>>> 2 + 0.5
2.5
>>> 0.5 + 2j
(0.5+2j)
>>> type(True + 2.5)
<class 'float'>
```

## Sometimes asked: `divmod()`, both answers at once

`divmod(a, b)` gives the quotient and the remainder together, as a pair in round brackets (a tuple, Chapter 14): `(a // b, a % b)`.

```pycon
>>> divmod(29, 6)
(4, 5)
>>> divmod(-7, 2)
(-4, 1)
>>> overs, balls = divmod(125, 6)
>>> overs
20
>>> balls
5
```

## See it: Try any expression

The [Expression stepper](see-it-expression-stepper.md) works out any expression of this chapter one step at a time.

---

*Every output on this page was made by running Python 3.12.0.*
