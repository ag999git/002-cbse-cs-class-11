# Revise: Chapter 9 cheat sheet

*Chapter 9 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch09-cheat-sheet.pdf){ .md-button .md-button--primary }

## Flow of control (9.1)

| | |
|---|---|
| Sequential | top to bottom, each line once |
| Conditional | `if`: a condition chooses (selection) |
| Iterative | `while`, `for`: a loop (Chapter 10) |

**Simple statement**: one line (`total = 2 * p`, `print(total)`). **Compound statement**: a header ending in a **colon** + its block.

## Blocks (9.2)

A **block** (suite, body): the lines under a header, **4 spaces** in; it ends at the first line back at the header's level. No brackets: indentation **is** the rule. Checked before line 1 runs.

```python
b = 1200
if b > 999:
    pass  # later
print("Bill:", b)
```

*Output:*

```text
Bill: 1200
```

| Program | Python says |
|---|---|
| `if 1: ⏎ print(1)` | `IndentationError: expected an indented block after 'if' statement on line 1` |
| `x = 1 ⏎     print(x)` | `IndentationError: unexpected indent` |

Tabs and spaces mixed in one block: **TabError**. Use 4 spaces everywhere.

## if (9.3)

```python
n = -7
if n < 0:
    n = -n
print(n)
```

*Output:*

```text
7
```

The block runs only when the condition is true; the next line at the header's level always runs.

## if–else (9.4)

```python
n = 7
if n % 2 == 0:
    print("even")
else:
    print("odd")
```

*Output:*

```text
odd
```

**Exactly one** block runs. `else` has **no condition**. `if member:`, not `if member == True:`.

## if–elif–else (9.5)

```python
per = 80
if per >= 90:
    print("A")
elif per >= 75:
    print("B")
elif per >= 60:
    print("C")
else:
    print("D")
```

*Output:*

```text
B
```

Only the **first true** condition's block runs; the rest are not asked. **Narrowest condition first**. Many `elif`s, at most one `else`, last. Two `if`s: both can run. `else if` on one line: SyntaxError; write `elif`.

## Nested if (9.6)

```python
a, b = 5, -1
if a > 0:
    if b > 0:
        print(1)
    else:
        print(2)
```

*Output:*

```text
2
```

An `else` belongs to the `if` it **lines up with**. Flat form: `if a > 0 and b > 0:` … `elif a > 0:`

## Conditions (9.7)

| | |
|---|---|
| `0`, `None`, `""`, `[]` | count as **False** |
| `-5`, `" "`, `"0"` | count as **True** |

```python
x = 7
print(x == 1 or 2)
print(x in (1, 2))
print(0 < x < 9)
```

*Output:*

```text
2
False
True
```

`x == 1 or 2` is **always true**: write `x == 1 or x == 2`. `if x = 5:` is a SyntaxError. De Morgan: `not (a or b)` = `not a and not b`.

## Programs (9.8)

| | |
|---|---|
| Largest of 3 | `big = a`, then `if b > big`, `if c > big` |
| Divisible | test `d == 0` **first**, then `n % d == 0` |
| Leap year | `y % 400`, then `% 100`, then `% 4` |
| Sort 3 | swap if `a > b`; `b > c`; `a > b` again |
| Menu | one chain on the choice; `else`: "Not a choice" |
| Typed decimals | `float(input())`: `int("4.5")` is a ValueError |

**Five habits**: an `else` for the unexpected; nest ≤ 2 deep; name long conditions; decide a value, print once; test every branch and boundary.

