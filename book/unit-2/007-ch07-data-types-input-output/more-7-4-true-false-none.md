# Online for 7.4: True, False and None

*Chapter 7 · section 7.4. Two items for the section on `True`, `False` and `None`: the same values in Java and JavaScript, and twelve values to sort.*

| Online page | What you will find |
|---|---|
| [Compare: Types in Python, Java and JavaScript](compare-types-in-java-and-javascript.md) | The same small programs run in three languages; parts 4 and 5 show `true` and `false` in small letters and `null` where Python has `None` |

## Practice: True, False or None?

Sort the twelve values into three groups: `bool`, `NoneType`, and every other type. Decide first, then open the answers; each answer is what Python itself says.

1. `True`
2. `"True"`
3. `true`
4. `None`
5. `"None"`
6. `0`
7. `""`
8. `False`
9. `1`
10. `0.0`
11. `[]`
12. `"False"`

??? note "Answers"

    1. `True`: `bool`. It is the keyword: capital T, no quotes.
    2. `"True"`: `str`, another type. The quotes make it text, four letters.
    3. `true`: Python stops with `NameError: name 'true' is not defined. Did you mean: 'True'?`. `true` is not a keyword, only a name that was never given a value; the keyword is `True`.
    4. `None`: `NoneType`. It is the one value of its own type.
    5. `"None"`: `str`, another type. The quotes make it text.
    6. `0`: `int`, another type. It is a real number: zero.
    7. `""`: `str`, another type. It is the empty string: real text with no characters.
    8. `False`: `bool`. It is the keyword: a real answer, no.
    9. `1`: `int`, another type. It is a whole number (inside Python `True` counts as 1, but `1` itself is an `int`).
    10. `0.0`: `float`, another type. It is a number with a point.
    11. `[]`: `list`, another type. It is an empty list: a real list with no items.
    12. `"False"`: `str`, another type. The quotes make it text.

Only two values are `bool` and only one is `NoneType`. Everything in quotes is a `str`, and the "empty" values `0`, `""`, `0.0` and `[]` are real values of their own types, as the table of four "nothings" in section 7.4 says.
