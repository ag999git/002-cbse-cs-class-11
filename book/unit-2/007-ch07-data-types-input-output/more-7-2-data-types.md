# Online for 7.2: data types

*Chapter 7 · section 7.2. Two items for the section on data types: every value of the owner's table with its type, and how 42 and "42" are kept in memory.*

![One row of the owner's table, four types: what makes each value its type](../../assets/images/ch07/c07-v1-one-row-v16-3.png){ width="620" }

## Explained: Every value of the owner's table, with its type

The book shows one value from each column. Here is every value of the table, as Python would hold it, with what `type()` returns and why. Eve's sales, not recorded yet, are `None` (section 7.4).

| Person | Column | Written in Python | `type()` returns | Why |
|---|---|---|---|---|
| Alice | Name | `'Alice'` | `<class 'str'>` | It is written in quotes |
| Alice | Number of sales | `45` | `<class 'int'>` | It is a whole number with no point |
| Alice | Sales amount (₹) | `48250.75` | `<class 'float'>` | It has a point |
| Alice | Full-time? | `True` | `<class 'bool'>` | It is `True` or `False`, with a capital letter and no quotes |
| Bob | Name | `'Bob'` | `<class 'str'>` | It is written in quotes |
| Bob | Number of sales | `52` | `<class 'int'>` | It is a whole number with no point |
| Bob | Sales amount (₹) | `61340.5` | `<class 'float'>` | It has a point |
| Bob | Full-time? | `True` | `<class 'bool'>` | It is `True` or `False`, with a capital letter and no quotes |
| Carol | Name | `'Carol'` | `<class 'str'>` | It is written in quotes |
| Carol | Number of sales | `28` | `<class 'int'>` | It is a whole number with no point |
| Carol | Sales amount (₹) | `22999.0` | `<class 'float'>` | It has a point |
| Carol | Full-time? | `False` | `<class 'bool'>` | It is `True` or `False`, with a capital letter and no quotes |
| Dave | Name | `'Dave'` | `<class 'str'>` | It is written in quotes |
| Dave | Number of sales | `39` | `<class 'int'>` | It is a whole number with no point |
| Dave | Sales amount (₹) | `40175.25` | `<class 'float'>` | It has a point |
| Dave | Full-time? | `True` | `<class 'bool'>` | It is `True` or `False`, with a capital letter and no quotes |
| Eve | Name | `'Eve'` | `<class 'str'>` | It is written in quotes |
| Eve | Number of sales | `None` | `<class 'NoneType'>` | No value exists yet |
| Eve | Full-time? | `False` | `<class 'bool'>` | It is `True` or `False`, with a capital letter and no quotes |

Notice two things. Carol's amount, typed as `22999.00`, is held as `22999.0` (section 7.3): a float keeps the value, not the zeros you typed. And `True` and `False` stand for the owner's "Yes" and "No": the words in her sheet are for people, the Boolean values for Python.

### Ten values to identify

Write the type of each value before you open the answers.

1. `"Dave"`
2. `39`
3. `40175.25`
4. `False`
5. `None`
6. `"39"`
7. `39.0`
8. `1e3`
9. `3 + 4j`
10. `"True"`

??? note "Answers"

    1. `"Dave"`: `str`, because it is written in quotes.
    2. `39`: `int`, because it is a whole number with no point.
    3. `40175.25`: `float`, because it has a point.
    4. `False`: `bool`, because it is `True` or `False`, with a capital letter and no quotes.
    5. `None`: `NoneType`, because no value exists yet.
    6. `"39"`: `str`, because it is written in quotes.
    7. `39.0`: `float`, because it has a point.
    8. `1e3`: `float`, because it is written with an `e`.
    9. `3 + 4j`: `complex`, because it has a `j`.
    10. `"True"`: `str`, because it is written in quotes.

## Helps you understand: How 42 and "42" are kept in memory

Inside the computer everything is 0s and 1s (Chapter 4). The type tells Python how to read them. The `int` 42 is kept as the number itself, in binary. The string `"42"` is kept as the **codes of its two characters**: the character 4 has the code 52 and the character 2 has the code 50 (ASCII and UTF-8, section 4.5).

| Value | What is kept | The bits |
|---|---|---|
| `42` (an `int`) | the number forty-two | `00101010` |
| `"42"` (a `str`) | the code of 4, then the code of 2: 52 and 50 | `00110100 00110010` |

So the same two digits on the screen are two different patterns inside the machine. That is why `42 + 3` can be worked out at once, while `"42" + 3` is refused: to Python, `"42"` is not a number at all, only two character codes. To see the codes of any text, use the page [Letters to bytes](../../unit-1/004-ch04-number-systems-and-encoding/see-it-letters-to-bytes.md) of Chapter 4.
