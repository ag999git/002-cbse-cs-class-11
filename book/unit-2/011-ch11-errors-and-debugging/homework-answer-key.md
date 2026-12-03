# Answer key to the homework sheets: Chapter 11

*Chapter 11 · Practice. Every screen and every message was made by running Python 3.12.7; every corrected program was run.*

## Sheet A

1. Syntax (no line runs), run-time (the lines before it run), logical (every line runs).
2. A run-time error stops the program and names the line; a logical error gives no message, so only a test with a known answer shows it.
3. `int("12kg")` (the right type, a string, but not a number); `"12" + 3` (a string and a number cannot be added).
4. Python checks the whole program before running any line; the error on line 12 stopped it at that check.
5. An input with the answer it should give. Mistakes such as `>` written for `>=` show only at the limit itself.
6. A trace table (code tracing) on paper; `print()` lines that show the values (and their types) at chosen places; IDLE's debugger, stepping line by line.
7. Step runs one line and pauses; Go runs on until a breakpoint or the end.
8. The named line is where Python noticed the problem; a wrong value may have been made earlier (a count left at 0, then a division by it).

## Sheet B

1. **A syntax error** (line 1). The screen:

   ```text
   SyntaxError: invalid syntax. Perhaps you forgot a comma?
   ```

2. **A run-time error** (line 2). The screen:

   ```text
   Items: 0
   ZeroDivisionError: division by zero
   ```

3. **A logical error**. The screen:

   ```text
   2
   4
   6
   ```

4. **No error**. The screen:

   ```text
   S
   ```

5. **A run-time error** (line 3). The screen:

   ```text
   a: 3
   b: 4
   TypeError: can only concatenate str (not "int") to str
   ```

6. **A logical error**. The screen:

   ```text
   0
   ```

7. **A syntax error** (line 3). The screen:

   ```text
   SyntaxError: '(' was never closed
   ```

8. **No error**. The screen:

   ```text
   5
   ```


## Sheet C

1. Corrections: line 1: `int()` round `input()`; line 2: a colon after the `if` header.

   ```python
   age = int(input("Age: "))
   if age >= 18:
       print("Adult")
   else:
       print("Minor")
   ```

   *Typed: 20.*

   ```text
   Age: 20
   Adult
   ```

2. Corrections: line 2: `range(1, 11)` (10 was left out); line 4: `Print` → `print`.

   ```python
   total = 0
   for i in range(1, 11):
       total = total + i
   print(total)
   ```

   ```text
   55
   ```

3. Corrections: line 1: the bracket of `int(` closed; line 3: `Bill` → `bill`.

   ```python
   qty = int(input("Qty: "))
   bill = qty * 250
   print("Bill:", bill)
   ```

   *Typed: 3.*

   ```text
   Qty: 3
   Bill: 750
   ```

4. Corrections: line 4: a colon after the `if` header.

   ```python
   word = input("Word: ")
   count = 0
   for ch in word:
       if ch in "aeiou":
           count = count + 1
   print(count)
   ```

   *Typed: education.*

   ```text
   Word: education
   5
   ```

5. Corrections: line 4: a colon after the `if` header; line 7: a comma between the two values.

   ```python
   count = 0
   while True:
       n = int(input("n: "))
       if n == 0:
           break
       count = count + 1
   print("Count:", count)
   ```

   *Typed: 4, 9, 0.*

   ```text
   n: 4
   n: 9
   n: 0
   Count: 2
   ```

