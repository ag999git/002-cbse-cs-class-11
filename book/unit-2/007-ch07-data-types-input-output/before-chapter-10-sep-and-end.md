# Online for 7.7: `print()` with `sep` and `end`

*Chapter 7 · before Chapter 10. The book teaches `sep` and `end` in Chapter 10, where you print patterns with loops. Some school tests ask them earlier, so here is what you need for such a test. Every output below was made by running Python.*

## Two settings of `print()`

In section 7.7 you saw that `print()` puts a **space between** its values and a **new line at the end**. Both can be changed. You give `print()` the new setting as an argument written **with its name**: `sep="..."` for what goes between the values, `end="..."` for what goes at the end. An argument given by its name is called a **keyword argument**; it comes after the values.

| Setting | What it decides | If you do not give it |
|---|---|---|
| `sep` | What is written **between** the values | `" "`, one space |
| `end` | What is written **after** the last value | `"\n"`, a new line |

## `sep`: what goes between the values

```python
print("Alice", 45, 48250.75, sep=" | ")
```

```text
Alice | 45 | 48250.75
```

```python
print("01", "12", "2026", sep="-")
```

```text
01-12-2026
```

```python
print("A", "B", "C", sep="")
```

```text
ABC
```

## `end`: what goes at the end

```python
print("Loading", end="...")
print("done")
```

```text
Loading...done
```

Line 1 ends with `...` instead of a new line, so line 2 continues on the **same line**.

```python
print("Total:", 97, end="\n\n")
print("Next")
```

```text
Total: 97

Next
```

Line 1 ends with two new lines, so an empty line comes before `Next`.

```python
print("a", "b", sep=",", end="!\n")
```

```text
a,b!
```

## Common mistakes

**Thinking that a third value sets the separator.** **The wrong idea:** `print("a", "b", "-")` shows `a-b`. **Why it is wrong:** without the name `sep=`, `"-"` is just a third value to print. **The right form:** `print("a", "b", sep="-")`.

```python
print("a", "b", "-")
```

```text
a b -
```

**Thinking that the name can be spelt in any way.** **Why it is wrong:** Python knows only `sep` and `end`, in small letters. **The right form:** `sep="-"`.

```python
print("a", "b", Sep="-")
```

```text
TypeError: 'Sep' is an invalid keyword argument for print()
```

## Check yourself (cover the answers)

**1.** What does this show?

```python
print(1, 2, 3, sep="+")
```

**Answer.**

```text
1+2+3
```

**2.** What does this show?

```python
print("x", end="")
print("y")
```

**Answer.**

```text
xy
```

**3.** What does this show?

```python
print("Hi", "there", sep="")
```

**Answer.**

```text
Hithere
```

**4.** What does this show?

```python
print(10, 20, sep="\n")
```

**Answer.**

```text
10
20
```

**5.** What does this show?

```python
print("A", end=" ")
print("B", end=" ")
print("C")
```

**Answer.**

```text
A B C
```

