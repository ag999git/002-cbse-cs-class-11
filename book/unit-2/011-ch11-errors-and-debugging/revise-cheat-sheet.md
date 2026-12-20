# Revise: Chapter 11 cheat sheet

*Chapter 11 · Revise. The whole chapter on one A4 page, to print and keep. Every example on it was run in Python.*

[Download the printable A4 sheet (PDF)](../../assets/cheatsheets/ch11-cheat-sheet.pdf){ .md-button .md-button--primary }

## Three kinds (11.1)

| | |
|---|---|
| **Syntax** | breaks a writing rule; found **before any line runs**; nothing runs |
| **Run-time** | a correct line cannot be carried out; the lines before it run, then it **crashes** |
| **Logical** | runs to the end, **wrong answer, no message**; found only by testing |

**Bug** = a mistake; **debugging** = finding where and why, and correcting it. **Testing** shows *that* something is wrong.

## Syntax errors (11.2)

```python
print("Total"
```

*Python says:*

```text
SyntaxError: '(' was never closed
```

```python
if x > 5
    print(x)
```

*Python says:*

```text
SyntaxError: expected ':'
```

Also `IndentationError`. Some books: **compile-time error**. A misspelt **keyword** (`whlie`) is a syntax error.

## Run-time errors (11.3)

| | |
|---|---|
| `NameError` | `Print("x")`, a name never given a value |
| `TypeError` | `"Bill: " + 50`, `len(25)` |
| `ZeroDivisionError` | `5 / 0`, `5 // 0`, `5 % 0` |
| `ValueError` | `int("12a")`, `int("4.5")` |
| `IndexError` | `[4, 8][2]` |
| `KeyError` | `{"S": 4}["M"]` |

Which one? Ask in this order (names, then types, then values). Python calls them **exceptions**. A misspelt **name** is a `NameError`, found only when its line runs.

## Logical errors (11.4)

```python
print(4 + 6 / 2)
```

*Output:*

```text
7.0
```

```python
print(list(range(1, 4)))
```

*Output:*

```text
[1, 2, 3]
```

Meant the average, `(4 + 6) / 2`, and 1 to 4. A division the wrong way round, `5 / 500` for `500 / 5`, is one too. Also called **semantic** errors. Test with **answers worked out by hand** (**test cases**).

## Reading a message (11.5, 11.6)

Nothing ran → **syntax**. Stopped with a message → **run-time**. Ended, wrong → **logical**.

**Traceback**: read the **last line** first (what), then the **line number** (where). The mistake may be **earlier**: look where the values came from. One error at a time.

## Debugging (11.7)

Reproduce → locate → understand → correct → **test again**.

| | |
|---|---|
| Trace table | **code tracing**: every value, line by line |
| `print(type(x), x)` | see values and types |
| Halve the search | one print near the middle |
| Explain aloud | "rubber duck" |
| IDLE debugger | Debug → Debugger; **Step**, **Over**, **Go**, **Quit**; **breakpoint**; Locals |
| Never stops? | Ctrl+C |

Test inputs: a normal value, **at the limit**, just below and above it, 0, the ends.

## Correcting code in the exam (11.8)

Check: small-letter keywords and `print`; colons on headers; brackets and quotes in pairs; `==` to compare; indentation; names spelt alike; `int()` round `input()`; the stop of `range()`. "Syntax errors" in a paper: correct **every** error. Underline only what you change.

