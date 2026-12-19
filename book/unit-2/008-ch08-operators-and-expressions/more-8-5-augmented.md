# Online for 8.5: augmented assignment

*Chapter 8 · section 8.5. Three items for the section on assignment operators: what `x += 1` does, twelve drills, and why Python has no `++`.*

## Explained: What `x += 1` does

`x += 1` is done in three steps. (1) Python **reads** the value that `x` is tied to now. (2) It **works out** the new value, the old value plus 1. (3) It **ties** the name `x` to the new value. For an `int` and a `str` the new value is a new object, as the identity test of section 7.6 shows: `id()` gives the identity number of an object, and the program compares the number before and after (the numbers themselves are not printed: they differ from one run to another).

```python
x = 5
before = id(x)
x += 1
print(x, id(x) == before)
s = "ab"
before = id(s)
s += "c"
print(s, id(s) == before)
```

*Output:*

```text
6 False
abc False
```

Both lines end with `False`: after `+=` the name is tied to **another** object, 6 and `"abc"`. The old values 5 and `"ab"` were not changed: an `int` and a `str` cannot be changed (section 7.6). So `x += 1` gives the same result as `x = x + 1`. (A list behaves differently with `+=`: Chapter 13 shows it.)

The name must already have a value: `+=` reads it first, in step 1.

```python
count += 1
```

*Python says:* `NameError: name 'count' is not defined. Did you mean: 'round'?`

## Practice: Augmented assignment drills

Predict what each of the twelve programs prints; then open the answers, which come from running them in Python.

1. `x = 7`, then `x += 3`, then `print(x)`
2. `x = 7`, then `x -= 10`, then `print(x)`
3. `x = 4`, then `x *= 2.5`, then `print(x)`
4. `x = 9`, then `x /= 3`, then `print(x)`
5. `x = 17`, then `x //= 5`, then `print(x)`
6. `x = 17`, then `x %= 5`, then `print(x)`
7. `x = 2`, then `x **= 5`, then `print(x)`
8. `x = "ha"`, then `x *= 3`, then `print(x)`
9. `x = "Size"`, then `x += " M"`, then `print(x)`
10. `x = 10`, then `x += x`, then `print(x)`
11. `x = 5`, then `x *= 2 + 1`, then `print(x)`
12. `x = -7`, then `x //= 2`, then `print(x)`

??? note "Answers"

    1. `10`: 7 + 3.
    2. `-3`: 7 − 10.
    3. `10.0`: a float operand gives a float.
    4. `3.0`: `/` always gives a float.
    5. `3`: three full fives in 17.
    6. `2`: the remainder of 17 ÷ 5.
    7. `32`: 2 to the power 5.
    8. `hahaha`: `*` with a string repeats it.
    9. `Size M`: `+` joins two strings.
    10. `20`: the right side is the current value of `x`: 10 + 10.
    11. `15`: the whole right side is worked out first: `x = x * (2 + 1)`, not `x * 2 + 1`.
    12. `-4`: `//` goes down: −3.5 goes down to −4.

## Explained: Why there is no `++`

C, C++ and Java have `x++`, which adds 1 to `x`. Python has no such operator: it keeps one clear way, `x += 1`. What happens if you type the C form in Python?

```python
x = 5
x++
```

*Python says:* `SyntaxError: invalid syntax`

`x++` stops with a `SyntaxError`: Python reads `x++` as `x + +`, a binary plus followed by a unary plus, and finds no operand after them. But `++x` is not an error, and that is the trap:

```python
x = 5
print(++x)
print(x)
```

*Output:*

```text
5
5
```

`++x` is read as `+(+x)`: two **unary** pluses (section 8.1), each of which gives back the same number. So `++x` is 5, and `x` is still 5: nothing was added. In Python, write `x += 1`.

---

*Every output on this page was made by running Python 3.12.0.*
