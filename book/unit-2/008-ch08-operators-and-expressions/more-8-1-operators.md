# Online for 8.1: operators and operands

*Chapter 8 · section 8.1. Three items for the section on operators and operands: name the family, unary or binary, and expression or not.*

## Practice: Name the family

Each line below is part of the checkout program of the book. Name the family of its operator (Table 8.2 of the book: arithmetic, relational, logical, assignment, identity, membership). Decide all twenty first, then open the answers; each answer was decided from Python's own reading of the line.

1. `price * qty`: the operator `*`
2. `total - discount`: the operator `-`
3. `bill / 2`: the operator `/`
4. `items // 3`: the operator `//`
5. `qty % 3`: the operator `%`
6. `side ** 2`: the operator `**`
7. `total > 999`: the operator `>`
8. `qty <= 5`: the operator `<=`
9. `size == "M"`: the operator `==`
10. `stock != 0`: the operator `!=`
11. `member and paid`: the operator `and`
12. `cash or card`: the operator `or`
13. `not paid`: the operator `not`
14. `total += price`: the operator `+=`
15. `stock -= 1`: the operator `-=`
16. `bill = 0`: the operator `=`
17. `coupon is None`: the operator `is`
18. `coupon is not None`: the operator `is not`
19. `"M" in sizes`: the operator `in`
20. `"L" not in sizes`: the operator `not in`

??? note "Answers"

    1. `*`: Arithmetic (section 8.2)
    2. `-`: Arithmetic (section 8.2)
    3. `/`: Arithmetic (section 8.2)
    4. `//`: Arithmetic (section 8.2)
    5. `%`: Arithmetic (section 8.2)
    6. `**`: Arithmetic (section 8.2)
    7. `>`: Relational (section 8.3)
    8. `<=`: Relational (section 8.3)
    9. `==`: Relational (section 8.3)
    10. `!=`: Relational (section 8.3)
    11. `and`: Logical (section 8.4)
    12. `or`: Logical (section 8.4)
    13. `not`: Logical (section 8.4)
    14. `+=`: Assignment (section 8.5)
    15. `-=`: Assignment (section 8.5)
    16. `=`: Assignment (section 8.5)
    17. `is`: Identity (section 8.6)
    18. `is not`: Identity (section 8.6)
    19. `in`: Membership (section 8.6)
    20. `not in`: Membership (section 8.6)

In the twenty lines: 6 arithmetic, 4 relational, 3 logical, 3 assignment, 2 identity, 2 membership. `is not` and `not in` are each **one** operator of two words, so they are named once.

## Explained: Unary or binary?

A **binary** operator has two operands, one on each side; a **unary** operator has one, written before it. The minus is both: in `7 - 5` it is binary, in `-5` it is unary. Each row marks every operator of the expression, from the left; the marking was made from Python's own reading of it (a unary operator is a `UnaryOp` to Python, every other one has two sides). The values use `paid = False`, `x = 3` and `price = 499`.

| No. | Expression | Its operators, from the left | Value |
|:-:|---|---|:-:|
| 1 | `-5` | `-` unary | `-5` |
| 2 | `7 - 5` | `-` binary | `2` |
| 3 | `10 - -4` | `-` binary; `-` unary | `14` |
| 4 | `- -5` | `-` unary; `-` unary | `5` |
| 5 | `not paid` | `not` unary | `True` |
| 6 | `+5` | `+` unary | `5` |
| 7 | `price * -1` | `*` binary; `-` unary | `-499` |
| 8 | `-x ** 2` | `-` unary; `**` binary | `-9` |
| 9 | `not x > 2` | `not` unary; `>` binary | `False` |
| 10 | `-x + 10` | `-` unary; `+` binary | `7` |

Two rows to look at again: in `10 - -4` the first minus is binary and the second unary, so the value is 14; and in `-x ** 2` the unary minus is weaker than `**`, so it is `-(3 ** 2)`, which is −9 (section 8.7).

## Practice: Expression or not?

An expression is anything Python can work out to a value: a value alone, a name alone, or values and names joined by operators (section 8.1 of the book). Decide for each of the twelve lines; then open the answers, which Python itself decided by trying to read each line as an expression.

1. `100`
2. `price`
3. `price * 2`
4. `"M" in sizes`
5. `-5`
6. `(3 + 4)`
7. `print("Hi")`
8. `x = 5`
9. `total += 1`
10. `price *`
11. `not`
12. `+`

??? note "Answers"

    1. `100`: **an expression**: a value alone.
    2. `price`: **an expression**: a name alone.
    3. `price * 2`: **an expression**: a name, an operator and a value.
    4. `"M" in sizes`: **an expression**: a membership test.
    5. `-5`: **an expression**: a unary minus and a value.
    6. `(3 + 4)`: **an expression**: brackets around an expression.
    7. `print("Hi")`: **an expression**: a function call is an expression; its value is `None` (section 7.7).
    8. `x = 5`: **not an expression**: it is a statement (an assignment): it ties a name, it has no value. Python: `SyntaxError: invalid syntax`.
    9. `total += 1`: **not an expression**: it is a statement (an augmented assignment), not a value. Python: `SyntaxError: invalid syntax`.
    10. `price *`: **not an expression**: `*` needs an operand on its right. Python: `SyntaxError: invalid syntax`.
    11. `not`: **not an expression**: `not` needs an operand. Python: `SyntaxError: invalid syntax`.
    12. `+`: **not an expression**: an operator alone has nothing to work on. Python: `SyntaxError: invalid syntax`.


---

*Every output on this page was made by running Python 3.12.0.*
