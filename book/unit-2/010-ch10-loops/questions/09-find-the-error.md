# Chapter 10: Loops: Find the error (18)

*Chapter 10 · Questions (online). Two marks each. Each program was run: Python's message is given. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output, count and error message on this page was made by running Python 3.12.7.*

**Q1.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
i = 1
while i <= 5
    print(i)
    i = i + 1
```

**Answer.** The colon after the condition is missing: `while i <= 5:`. *Python says:* `SyntaxError: expected ':'`

**Q2.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
for i in range(5)
    print(i)
```

**Answer.** The colon is missing: `for i in range(5):`. *Python says:* `SyntaxError: expected ':'`

**Q3.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
i = 1
while i <= 5:
print(i)
i = i + 1
```

**Answer.** The body is not indented (and so the update would be outside the loop). *Python says:* `IndentationError: expected an indented block after 'while' statement on line 2`

**Q4.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
For i in range(3):
    print(i)
```

**Answer.** Keywords are in small letters: `for`. *Python says:* `SyntaxError: invalid syntax`

**Q5.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
for i in range(1, 10, 0):
    print(i)
```

**Answer.** The step cannot be 0 (`ValueError`). *Python says:* `ValueError: range() arg 3 must not be zero`

**Q6.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
for i in range(2.5):
    print(i)
```

**Answer.** The arguments of `range()` must be whole numbers (`TypeError`). *Python says:* `TypeError: 'float' object cannot be interpreted as an integer`

**Q7.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
for i in 10:
    print(i)
```

**Answer.** A number is not iterable: write `range(10)`. *Python says:* `TypeError: 'int' object is not iterable`

**Q8.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
for i in range(5):
print(i)
```

**Answer.** The body must be indented. *Python says:* `IndentationError: expected an indented block after 'for' statement on line 1`

**Q9.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
while i < 5:
    print(i)
    i = i + 1
```

**Answer.** `i` has no value before the loop (`NameError`): initialise `i = 0` first. *Python says:* `NameError: name 'i' is not defined. Did you mean: 'id'?`

**Q10.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
i = 0
while i < 3:
    print(i)
    i++
```

**Answer.** Python has no `++`: write `i = i + 1` (or `i += 1`). *Python says:* `SyntaxError: invalid syntax`

**Q11.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
print("a", end="")
print(end="", "b")
```

**Answer.** A keyword argument must come after the values: `print("b", end="")`. *Python says:* `SyntaxError: positional argument follows keyword argument`

**Q12.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
for i in range(3):
    if i == 1:
        break
    else
        print(i)
```

**Answer.** The colon after `else` is missing. *Python says:* `SyntaxError: expected ':'`

**Q13.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
x = 5
if x > 0:
    break
```

**Answer.** `break` is allowed only inside a loop. *Python says:* `SyntaxError: 'break' outside loop`

**Q14.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
for i in range(3):
    continue
        print(i)
```

**Answer.** Line 3 is indented more than the line above, with no header: an unexpected indent. *Python says:* `IndentationError: unexpected indent`

**Q15.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
n = int(input("n: "))
for i in range(1, n + 1)
    total = total + i
```

**Answer.** The colon is missing, and `total` needs `total = 0` before the loop. *Python says:* `SyntaxError: expected ':'`

**Q16.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
while True
    print("again")
```

**Answer.** The colon after `True` is missing. *Python says:* `SyntaxError: expected ':'`

**Q17.** Find the error(s) and correct them. *(M · 10.2–10.8)*

```python
for i in range(1, 5):
    print(i)
  print("in the loop")
```

**Answer.** Line 3 is two spaces in: a level that was never used. *Python says:* `IndentationError: unindent does not match any outer indentation level`

**Q18.** Find the error(s) and correct them. *(E · 10.2–10.8)*

```python
count = 0
for ch in "hello":
    count = count + 1
print(Count)
```

**Answer.** Names are case-sensitive: `Count` is not `count` (`NameError`). *Python says:* `NameError: name 'Count' is not defined. Did you mean: 'count'?`

