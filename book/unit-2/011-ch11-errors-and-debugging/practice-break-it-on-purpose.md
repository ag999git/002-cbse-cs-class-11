# Practice: break it on purpose

*Chapter 11 · Practice, sections 11.1 to 11.6. Four working programs, each broken one way at a time. Predict what happens, then open the answer: every message was made by running the broken program.*

**How to use this page.** For each change: say which kind of error it makes (syntax, run-time, logical, or none at all), and what you expect Python to show. Then open the answer. The same programs are in the [notebook](practice-colab-notebook.md), where you can break them yourself.

## The average of three marks

*The working program (typed: 45, 38, 50):*

```text
 1  a = int(input("Mark 1: "))
 2  b = int(input("Mark 2: "))
 3  c = int(input("Mark 3: "))
 4  average = (a + b + c) / 3
 5  print("Average:", average)
```

```text
Mark 1: 45
Mark 2: 38
Mark 3: 50
Average: 44.333333333333336
```

**1. Leave out a bracket.**

??? note "What happens"

    A **syntax error**: nothing runs. Python points to `average = (a + b + c / 3` and says `SyntaxError: '(' was never closed`.

**2. Write `Print` with a capital.**

??? note "What happens"

    A **run-time error** at the line `Print("Average:", average)`: `NameError: name 'Print' is not defined. Did you mean: 'print'?`. The screen up to that moment:
    
    ```text
    Mark 1: 45
    Mark 2: 38
    Mark 3: 50
    ```
    

**3. Leave out `int()`.**

??? note "What happens"

    A **run-time error** at the line `average = (a + b + c) / 3`: `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. The screen up to that moment:
    
    ```text
    Mark 1: 45
    Mark 2: 38
    Mark 3: 50
    ```
    

**4. Leave out the brackets round the sum.**

??? note "What happens"

    A **logical error**: no message, but the screen shows:
    
    ```text
    Mark 1: 45
    Mark 2: 38
    Mark 3: 50
    Average: 99.66666666666667
    ```
    

**5. Type 4o for the first mark.** (typed: 4o, 38, 50)

??? note "What happens"

    A **run-time error** at the line `a = int(input("Mark 1: "))`: `ValueError: invalid literal for int() with base 10: '4o'`. The screen up to that moment:
    
    ```text
    Mark 1: 4o
    ```
    

## Pass or fail

*The working program (typed: 33):*

```text
 1  marks = int(input("Marks: "))
 2  if marks >= 33:
 3      print("Pass")
 4  else:
 5      print("Fail")
```

```text
Marks: 33
Pass
```

**1. Leave out the colon.**

??? note "What happens"

    A **syntax error**: nothing runs. Python points to `if marks >= 33` and says `SyntaxError: expected ':'`.

**2. Use `=` to compare.**

??? note "What happens"

    A **syntax error**: nothing runs. Python points to `if marks = 33:` and says `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`.

**3. Use `>` for `>=`.**

??? note "What happens"

    A **logical error**: no message, but the screen shows:
    
    ```text
    Marks: 33
    Fail
    ```
    

**4. Remove the indent of `print("Fail")`.**

??? note "What happens"

    A **syntax error**: nothing runs. Python points to `print("Fail")` and says `IndentationError: expected an indented block after 'else' statement on line 4`.

**5. Write `Else`.**

??? note "What happens"

    A **syntax error**: nothing runs. Python points to `Else:` and says `SyntaxError: invalid syntax`.

## The sum of 1 to n

*The working program (typed: 4):*

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n + 1):
 4      total = total + i
 5  print("Sum:", total)
```

```text
n: 4
Sum: 10
```

**1. Stop the range one short.**

??? note "What happens"

    A **logical error**: no message, but the screen shows:
    
    ```text
    n: 4
    Sum: 6
    ```
    

**2. Set the total to 0 inside the loop.**

??? note "What happens"

    A **logical error**: no message, but the screen shows:
    
    ```text
    n: 4
    Sum: 4
    ```
    

**3. Indent the `print()` into the loop.**

??? note "What happens"

    A **logical error**: no message, but the screen shows:
    
    ```text
    n: 4
    Sum: 1
    Sum: 3
    Sum: 6
    Sum: 10
    ```
    

**4. Misspell `total` once.**

??? note "What happens"

    A **run-time error** at the line `total = totl + i`: `NameError: name 'totl' is not defined. Did you mean: 'total'?`. The screen up to that moment:
    
    ```text
    n: 4
    ```
    

**5. Leave out the colon of `for`.**

??? note "What happens"

    A **syntax error**: nothing runs. Python points to `for i in range(1, n + 1)` and says `SyntaxError: expected ':'`.

## The bills until 0

*The working program (typed: 450, 1200, 0):*

```text
 1  total = 0
 2  count = 0
 3  while True:
 4      bill = float(input("Bill: "))
 5      if bill == 0:
 6          break
 7      total = total + bill
 8      count = count + 1
 9  print("Average bill:", total / count)
```

```text
Bill: 450
Bill: 1200
Bill: 0
Average bill: 825.0
```

**1. Type 0 as the first bill.** (typed: 0)

??? note "What happens"

    A **run-time error** at the line `print("Average bill:", total / count)`: `ZeroDivisionError: division by zero`. The screen up to that moment:
    
    ```text
    Bill: 0
    ```
    

**2. Write `while true:`.**

??? note "What happens"

    A **run-time error** at the line `while true:`: `NameError: name 'true' is not defined. Did you mean: 'True'?`.

**3. Forget to count.**

??? note "What happens"

    A **run-time error** at the line `print("Average bill:", total / count)`: `ZeroDivisionError: float division by zero`. The screen up to that moment:
    
    ```text
    Bill: 450
    Bill: 1200
    Bill: 0
    ```
    

**4. Leave out `break`.**

??? note "What happens"

    A **run-time error** at the line `bill = float(input("Bill: "))`: `EOFError: EOF when reading a line`. The screen up to that moment:
    
    ```text
    Bill: 450
    Bill: 1200
    Bill: 0
    Bill:
    ```
    
    Without `break` the loop never ends. Here the typed values ran out, so `input()` had nothing to read; at a keyboard the program would ask for bills for ever (stop it with Ctrl+C).
    


---

*Every output and every error message on this page was made by running Python 3.12.7.*
