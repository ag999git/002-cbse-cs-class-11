# Chapter 9: Conditional Statements: Find the error (25)

*Chapter 9 · Questions (online). Two marks each. Every message was made by running the program. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and error message on this page was made by running Python 3.12.7.*

**Q1.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
if x > 5
    print("big")
```

**Answer.** The colon after the condition is missing: `if x > 5:`. *Python says:* `SyntaxError: expected ':'`

**Q2.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
if x = 10:
    print("ten")
```

**Answer.** `=` assigns; compare with `==`: `if x == 10:`. *Python says:* `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`

**Q3.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
if x > 5:
print("big")
```

**Answer.** The block is not indented: indent line 3 by four spaces. *Python says:* `IndentationError: expected an indented block after 'if' statement on line 2`

**Q4.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
    print(x)
```

**Answer.** Line 2 is indented with no header above it: move it to the left edge. *Python says:* `IndentationError: unexpected indent`

**Q5.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
  print("really")
```

**Answer.** Line 4 is two spaces in, a level that was never used: four spaces, like line 3. *Python says:* `IndentationError: unindent does not match any outer indentation level`

**Q6.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
else x <= 5:
    print("small")
```

**Answer.** `else` takes no condition: `else:`. *Python says:* `SyntaxError: expected ':'`

**Q7.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
else:
    print("small")
elif x == 5:
    print("five")
```

**Answer.** An `elif` after the `else`: move it above the `else`. *Python says:* `SyntaxError: invalid syntax`

**Q8.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
else if x == 5:
    print("five")
```

**Answer.** Python writes `elif`, not `else if` on one line. *Python says:* `SyntaxError: expected ':'`

**Q9.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
If x > 5:
    print("big")
```

**Answer.** Keywords are in small letters: `if`, not `If`. *Python says:* `SyntaxError: invalid syntax`

**Q10.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
Else:
    print("small")
```

**Answer.** `else` is in small letters. *Python says:* `SyntaxError: invalid syntax`

**Q11.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
elif:
    print("small")
```

**Answer.** `elif` needs a condition; with no condition, write `else:`. *Python says:* `SyntaxError: invalid syntax`

**Q12.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if (x > 5):
    print("big")
else
    print("small")
```

**Answer.** The colon after `else` is missing. (The brackets round the condition are allowed.) *Python says:* `SyntaxError: expected ':'`

**Q13.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    # to do
print("end")
```

**Answer.** A block of only a comment is empty: write `pass` under the comment. *Python says:* `IndentationError: expected an indented block after 'if' statement on line 2`

**Q14.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
else:
    print("small")
```

**Answer.** The `if` block is empty: put a statement (or `pass`) in it. *Python says:* `IndentationError: expected an indented block after 'if' statement on line 2`

**Q15.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5 and < 20:
    print("middle")
```

**Answer.** Each side of `and` must be a whole comparison: `x > 5 and x < 20`, or `5 < x < 20`. *Python says:* `SyntaxError: invalid syntax`

**Q16.** Find the error and correct it. *(E · 9.2–9.8)*

```python
x = 10
if x => 5:
    print("big")
```

**Answer.** The operator is `>=`, with the `=` second. *Python says:* `SyntaxError: invalid syntax`

**Q17.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
    else:
        print("small")
```

**Answer.** The `else` must line up with its `if`, at the left edge. *Python says:* `SyntaxError: invalid syntax`

**Q18.** Find the error and correct it. *(E · 9.2–9.8)*

```python
name = "Alice"
if name == Alice:
    print("hi")
```

**Answer.** `Alice` without quotes is a name that does not exist: `"Alice"`. *Python says:* `NameError: name 'Alice' is not defined. Did you mean: 'slice'?`

**Q19.** Find the error and correct it. *(M · 9.2–9.8)*

```python
age = input("Age: ")
if age >= 18:
    print("adult")
```

**Answer.** `input()` gives a string: `int(input("Age: "))`. *Python says:* `EOFError: EOF when reading a line`

**Q20.** Find the error and correct it. *(E · 9.2–9.8)*

```python
n = 7
if n % 2 == 0:
    print("even")
else:
print("odd")
```

**Answer.** The `else` block is not indented. *Python says:* `IndentationError: expected an indented block after 'else' statement on line 4`

**Q21.** Find the error and correct it. *(M · 9.2–9.8)*

```python
a, b = 5, 0
if a % b == 0:
    print("divisible")
```

**Answer.** Dividing by 0: test `b == 0` (or `b != 0 and …`) before the `%`. *Python says:* `ZeroDivisionError: integer modulo by zero`

**Q22.** Find the error and correct it (→ is a tab). *(H · 9.2–9.8)*

```python
x = 10
if x > 5:
→   print("big")
    print("really")
```

**Answer.** A tab in line 3 and spaces in line 4: use four spaces in both. *Python says:* `IndentationError: unindent does not match any outer indentation level`

**Q23.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5 print("big")
```

**Answer.** The colon is missing: `if x > 5: print("big")` (one line is allowed for a one-statement block). *Python says:* `SyntaxError: invalid syntax`

**Q24.** Find the error and correct it. *(M · 9.2–9.8)*

```python
x = 10
if x > 5:
    print("big")
else:
    print("small")
else:
    print("other")
```

**Answer.** Two `else`s: an `if` statement has at most one. *Python says:* `SyntaxError: invalid syntax`

**Q25.** Find the error and correct it. *(H · 9.2–9.8)*

```python
score = 50
if score > 90:
    grade = "A"
elif score > 60:
    grade = "B"
print(grade)
```

**Answer.** For 50, no branch sets `grade`, and line 6 stops with `NameError`; add `else: grade = "C"` (habit 1). *Python says:* `NameError: name 'grade' is not defined`

