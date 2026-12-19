# Online for 7.7: output with print()

*Chapter 7 · section 7.7. Two items for the section on `print()`: `sep` and `end` for an early test, and ten `print()` lines to predict.*

| Online page | What you will find |
|---|---|
| [Sometimes asked: `print()` with `sep` and `end`](before-chapter-10-sep-and-end.md) | How to change what goes between the values and at the end of the line, for school tests that ask it before Chapter 10 |

## Practice: the comma or `+`?

A comma gives `print()` separate values, and it puts a space between them. A `+` works **before** `print()` sees anything: it adds two numbers or joins two strings, and it cannot mix the two. Predict what each line shows; then open the answers, made by running each line in Python.

1. `print("Total:", 97)`
2. `print("Total:" + "97")`
3. `print("Total: " + str(97))`
4. `print("Alice", 45)`
5. `print("Alice" + 45)`
6. `print("I", "love", "Python")`
7. `print("I" + "love" + "Python")`
8. `print(45 + 52)`
9. `print("45" + "52")`
10. `print(97 + " sales")`

??? note "Answers"

    1. `Total: 97`: the comma puts a space between the values.
    2. `Total:97`: the strings are joined with no space, because `+` adds nothing between them.
    3. `Total: 97`: `str()` turns 97 into text, and the space inside the quotes is part of the string.
    4. `Alice 45`: the comma puts a space between the values.
    5. Python stops: `TypeError: can only concatenate str (not "int") to str`. `+` cannot join a string and a number; use a comma, or `str()` on the number.
    6. `I love Python`: the comma puts a space between the values.
    7. `IlovePython`: the strings are joined with no space, because `+` adds nothing between them.
    8. `97`: the two numbers are added first.
    9. `4552`: the strings are joined with no space, because `+` adds nothing between them.
    10. Python stops: `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. `+` cannot add a number and a string; use a comma, or `str()` on the number.
