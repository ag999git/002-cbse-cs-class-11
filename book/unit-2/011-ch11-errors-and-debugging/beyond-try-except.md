# try and except

*Chapter 11 · Beyond the syllabus (Class XII). How a program can be made ready for a run-time error and go on, instead of crashing.*

**This page is not in the Class XI syllabus.** Exception handling is taught in Class XII. It is here because section 11.3 promises a first look, and because it answers the question every student asks after Chapter 11: can a program stop itself from crashing?

## Ask again until the input is a number

```python
while True:
    try:
        marks = int(input("Marks: "))
        break
    except ValueError:
        print("Please type the marks in digits.")
print("Percentage:", marks * 2)
```

*Typed: 4o, forty, 40:*

```text
Marks: 4o
Please type the marks in digits.
Marks: forty
Please type the marks in digits.
Marks: 40
Percentage: 80
```

- The lines under `try:` are carried out as usual.
- If one of them raises a `ValueError`, Python does not crash: it jumps to the lines under `except ValueError:` and carries on after them.
- Here the `try` is inside a `while True:` loop (Chapter 10): a good number reaches `break`, a bad one prints the message and the loop asks again.

## The class with no students, caught

The program of section 11.3 that crashed for 0 students:

```python
students = int(input("Students: "))
total = float(input("Total marks: "))
try:
    print("Average:", total / students)
except ZeroDivisionError:
    print("No students: no average.")
```

*Typed: 0, 0:*

```text
Students: 0
Total marks: 0
No students: no average.
```

In Class XI the simpler cure is an `if`: `if students > 0:` before dividing. `try` is for errors you cannot check for in advance, such as text that may not be a number.

## else and finally

```python
try:
    a = int(input("a: "))
    b = int(input("b: "))
    result = a / b
except ValueError:
    print("Not a whole number")
except ZeroDivisionError:
    print("b cannot be 0")
else:
    print("a / b =", result)
finally:
    print("Done")
```

| Typed | What it prints |
|---|---|
| 9, 3 | `a / b = 3.0` / `Done` |
| 9, x | `Not a whole number` / `Done` |
| 9, 0 | `b cannot be 0` / `Done` |

- **`except` with a name** catches only that error; a program can have several.
- **`else`** runs only when no error happened in the `try` part.
- **`finally`** runs in every case, error or not.

## The flow, as a flowchart

![The flow of try, except, else and finally](../../assets/images/ch11/c11-col-try-flow.png){ width="420" }

*If an error is raised and no `except` names it, the `finally` block still runs before the crash (not drawn, to keep the chart simple).*

## Why it is not in Class XI

In Class XI the aim is to **find and correct** errors: the syllabus names the three kinds and debugging. Catching an exception hides a crash; used too early it also hides mistakes that should be corrected (a misspelt name caught by a broad `except` is never seen). Class XII teaches it with files, where errors from outside the program (a missing file) are common.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
