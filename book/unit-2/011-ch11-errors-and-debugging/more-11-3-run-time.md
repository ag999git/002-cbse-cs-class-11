# Online for 11.3: run-time errors

*Chapter 11 · section 11.3. Every run-time error of Class XI with several examples; what "crash" means; error and exception; a first look at catching an exception; the flowcharts of the section's programs.*

## Explained: The run-time errors of Class XI

Each example was run in Python; the message is the last line of what Python printed. `⏎` marks a new line.

| Error | Its cause | Examples, and what Python says | The cure |
|---|---|---|---|
| `ZeroDivisionError` | Dividing by 0, with `/`, `//` or `%` | `print(7 / 0)` → `ZeroDivisionError: division by zero`<br>`print(7 // 0)` → `ZeroDivisionError: integer division or modulo by zero`<br>`print(7 % 0)` → `ZeroDivisionError: integer modulo by zero`<br>`print(7.5 / 0)` → `ZeroDivisionError: float division by zero` | Check the divisor first: `if count != 0:` |
| `ValueError` | The right type, but a value it cannot use | `print(int("12a"))` → `ValueError: invalid literal for int() with base 10: '12a'`<br>`print(int("17.5"))` → `ValueError: invalid literal for int() with base 10: '17.5'`<br>`print(float("abc"))` → `ValueError: could not convert string to float: 'abc'`<br>`print(int(""))` → `ValueError: invalid literal for int() with base 10: ''` | Check the input, or ask again |
| `TypeError` | An operation on the wrong type | `print("Total: " + 50)` → `TypeError: can only concatenate str (not "int") to str`<br>`print("5" * "2")` → `TypeError: can't multiply sequence by non-int of type 'str'`<br>`print(len(5))` → `TypeError: object of type 'int' has no len()`<br>`print(abs("7"))` → `TypeError: bad operand type for abs(): 'str'`<br>`print(5 + None)` → `TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'` | Convert first: `str(50)`, `int("5")`; or use a comma in `print()` |
| `NameError` | A name with no value yet, or misspelt | `total = 5 ⏎ print(totl)` → `NameError: name 'totl' is not defined. Did you mean: 'total'?`<br>`Print("Hi")` → `NameError: name 'Print' is not defined. Did you mean: 'print'?`<br>`x = true` → `NameError: name 'true' is not defined. Did you mean: 'True'?`<br>`print(score) ⏎ score = 10` → `NameError: name 'score' is not defined` | Spell it as it was first given a value; give it a value before using it |
| `IndexError` | A position that does not exist | `print([5, 8][2])` → `IndexError: list index out of range`<br>`print("abc"[3])` → `IndexError: string index out of range`<br>`print([][0])` → `IndexError: list index out of range` | Positions run from 0 to length − 1 |
| `KeyError` | A dictionary key that does not exist | `print({"S": 499}["M"])` → `KeyError: 'M'`<br>`print({"S": 499}["s"])` → `KeyError: 's'` | Use a key that is there (keys are case-sensitive) |
| `EOFError` | `input()` with nothing left to read | `x = input()` → `EOFError: EOF when reading a line` | Give the input |
| `OverflowError` | A float too large | `print(10.0 ** 400)` → `OverflowError: (34, 'Result too large')`<br>`print(2.0 ** 10000)` → `OverflowError: (34, 'Result too large')` | Use an `int` if you can: `10 ** 400` works, an `int` never overflows |

**Which run-time error is it?** The figure of section 11.3 (Figure 11.3), larger: six questions in the order in which Python itself meets the problems. Ask them in this order when a paper asks you to name the error of a line.

![Which run-time error is it? Six questions, in the order in which Python meets the problems](../../assets/images/ch11/c11-w4-which-runtime-v5-2.png){ width="760" }

## Explained: What "crash" and "abnormal end" mean

When a run-time error stops a program, people say the program **crashed**, or **ended abnormally**: it did not reach its last line, and it stopped without doing all its work. A program that ends normally reaches its last line. Python shows a crash with a traceback (section 11.6); the output printed before the bad line stays on the screen:

```text
 1  print("Bill for 3 items")
 2  price = 499
 3  qty = int("3 pieces")
 4  print("Total:", price * qty)
```

```text
Bill for 3 items
ValueError: invalid literal for int() with base 10: '3 pieces'
```

Line 1 ran; line 3 crashed the program; line 4 never ran.

## Explained: Error or exception: more examples

Books use the two words in this way. An **error** is a mistake in the program: the programmer corrects it by changing the code. An **exception** is something unusual that happens while a correct program runs, often caused from outside: the program cannot prevent it, but it can be made ready for it. In Python every run-time error is raised as an exception, whatever its cause.

| What happened | Error or exception? | Why |
|---|---|---|
| `whlie n > 0:` typed in the program | Error (syntax) | The code is wrong; correct the code |
| `average = a + b / 2` meant as an average | Error (logical) | The code is wrong; correct the code |
| The user types `4o` where a number is asked | Exception (`ValueError`) | The code is right; the input is unusual |
| The user types 0 students | Exception (`ZeroDivisionError`) | The code is right for every other input |
| The file the program opens is missing | Exception (`FileNotFoundError`) | Nothing in the code is wrong; the disk is |
| `print(totl)` when the name is `total` | Error (a misspelt name, shown as a `NameError` exception) | The code is wrong |

**Files (Class XII).** Reading a file is taught in Class XII. When the file does not exist, Python stops with `FileNotFoundError: [Errno 2] No such file or directory: 'marks-2026.txt'`: a run-time error caused by something outside the program.

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

**A first look at catching an exception (Class XII).** A program can be made ready for an exception with `try` and `except`: the lines that may fail go under `try:`, and what to do instead goes under `except`:

```python
try:
    marks = int(input("Marks: "))
    print("Percentage:", marks * 2)
except ValueError:
    print("Please type the marks in digits.")
```

*With `4o`:*

```text
Marks: 4o
Please type the marks in digits.
```

*With `40`:*

```text
Marks: 40
Percentage: 80
```

The program no longer crashes. This is not in the Class XI syllabus; the whole story is on the page [try and except](beyond-try-except.md).

</div>

## Flowcharts: the percentage calculator and the class with no students

Each program of the book is drawn box by box, with the path of one input in orange, a table of which box is which line, the screen, and what other inputs give. When the program stops with a run-time error, the path ends at the box where Python stops.

### The percentage calculator (11.3): a letter typed for a digit {#percent}

*In the book: section 11.3.* Read the marks out of 50 and print the percentage.

![Flowchart of The percentage calculator (11.3): a letter typed for a digit: the path of 4o in orange](../../assets/images/ch11/c11-web-percent-path.png){ width="480" }

*The orange path is the run with the input 4o. It ends at box 3: Python cannot carry out that line and stops with `ValueError: invalid literal for int() with base 10: '4o'`. The pale boxes were never reached.*

```text
 1  print("Percentage calculator")
 2  marks = int(input("Marks out of 50: "))
 3  print("Percentage:", marks * 2)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Print "Percentage calculator" | 1: `print("Percentage calculator")` |
| 3 | Input marks | 2: `marks = int(input("Marks out of 50: "))` |
| 4 | Print "Percentage:", marks × 2 | 3: `print("Percentage:", marks * 2)` |

*The screen for 4o:*

```text
Percentage calculator
Marks out of 50: 4o
ValueError: invalid literal for int() with base 10: '4o'
```

**Answer.** With 4o the path ends at box 3: int() cannot make a number of "4o", so Python stops there; with 40 it reaches Stop.

*Other inputs:* 40 → `Percentage calculator` / `Percentage: 80`.

### A class with no students (11.3): the error in the untested branch {#noclass}

*In the book: section 11.3.* Read the number of students and the total marks; print "A large class" when the total is more than 1000, otherwise the average.

![Flowchart of A class with no students (11.3): the error in the untested branch: the path of 0, 0 in orange](../../assets/images/ch11/c11-web-noclass-path.png){ width="480" }

*The orange path is the run with the input 0, 0. It ends at box 5: Python cannot carry out that line and stops with `ZeroDivisionError: float division by zero`. The pale boxes were never reached.*

```text
 1  students = int(input("Students: "))
 2  total = float(input("Total marks: "))
 3  if total > 1000:
 4      print("A large class")
 5  else:
 6      print("Average:", total / students)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input students, total | 1: `students = int(input("Students: "))`; 2: `total = float(input("Total marks: "))` |
| 3 | total > 1000? | 3: `if total > 1000:` |
| 4 | Print "A large class" | 4: `print("A large class")` |
| 5 | Print "Average:", total / students | 6: `print("Average:", total / students)` |

*The screen for 0, 0:*

```text
Students: 0
Total marks: 0
ZeroDivisionError: float division by zero
```

**Answer.** Only the No branch of the decision divides; it fails only when students is 0.

*Other inputs:* 40, 2400 → `A large class`; 20, 900 → `Average: 45.0`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
