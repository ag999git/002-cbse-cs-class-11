# Chapter 8: Operators and Expressions: Find the error (25)

*Chapter 8 · Questions (online). Two marks each. Read the program, find the error, correct it. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

**Q1.** Find the error and correct it. *(M · 8)*

```python
x = 5
x++
print(x)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `x += 1`. *Why:* Python has no `++` operator.

**Q2.** Find the error and correct it. *(M · 8)*

```python
if_total = 500
print(if_total => 300)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `>=`. *Why:* the `=` comes second: `>=`.

**Q3.** Find the error and correct it. *(M · 8)*

```python
a = "5"
b = 3
print(a + b)
```

**Answer.** Python says: `TypeError: can only concatenate str (not "int") to str`. Correct: `int(a) + b` (or `a + str(b)`). *Why:* Python never joins a str and an int by itself.

**Q4.** Find the error and correct it. *(M · 8)*

```python
n = 10
print(n / 0)
```

**Answer.** Python says: `ZeroDivisionError: division by zero`. Correct: divide by a number that is not 0, or test `n != 0` first. *Why:* there is no answer to n ÷ 0.

**Q5.** Find the error and correct it. *(M · 8)*

```python
total += 100
print(total)
```

**Answer.** Python says: `NameError: name 'total' is not defined`. Correct: `total = 0` before the line. *Why:* `+=` reads the current value, so the name must have one.

**Q6.** Find the error and correct it. *(M · 8)*

```python
x = 4
print(x =+ 2)
```

**Answer.** Python says: `TypeError: 'x' is an invalid keyword argument for print()`. Correct: `x += 2` on its own line, then `print(x)`. *Why:* inside the brackets of print(), `x =+ 2` is read as an argument named x (with the value +2), and print() has no such argument; an assignment is a statement of its own.

**Q7.** Find the error and correct it. *(M · 8)*

```python
marks = 45
print(marks > 33 && marks < 100)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `and`. *Why:* Python writes `and`, not `&&`.

**Q8.** Find the error and correct it. *(M · 8)*

```python
a = 7
print(a ! = 7)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `!=`. *Why:* no space inside the operator.

**Q9.** Find the error and correct it. *(M · 8)*

```python
x = 3
print(x == 3 and or x == 4)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `x == 3 or x == 4`. *Why:* two operators cannot stand side by side.

**Q10.** Find the error and correct it. *(M · 8)*

```python
n = 9
print(n % 2 = 1)
```

**Answer.** Python says: `SyntaxError: expression cannot contain assignment, perhaps you meant "=="?`. Correct: `==`. *Why:* `=` assigns; `==` compares.

**Q11.** Find the error and correct it. *(M · 8)*

```python
print(10 // 0)
```

**Answer.** Python says: `ZeroDivisionError: integer division or modulo by zero`. Correct: a divisor other than 0. *Why:* floor division by 0 has no answer.

**Q12.** Find the error and correct it. *(M · 8)*

```python
x = "7"
print(x * "2")
```

**Answer.** Python says: `TypeError: can't multiply sequence by non-int of type 'str'`. Correct: `x * 2` (or `int(x) * int("2")`). *Why:* a string can be repeated by an int, not by a string.

**Q13.** Find the error and correct it. *(M · 8)*

```python
print("Total: " + 500)
```

**Answer.** Python says: `TypeError: can only concatenate str (not "int") to str`. Correct: `"Total: " + str(500)` or `print("Total:", 500)`. *Why:* + cannot join str and int.

**Q14.** Find the error and correct it. *(M · 8)*

```python
val = 5
print(val ** )
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `val ** 2`. *Why:* `**` needs a right operand.

**Q15.** Find the error and correct it. *(M · 8)*

```python
a = 10
print(a not = 5)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `a != 5`. *Why:* "not equal" is written `!=`.

**Q16.** Find the error and correct it. *(M · 8)*

```python
print(5 % "2")
```

**Answer.** Python says: `TypeError: unsupported operand type(s) for %: 'int' and 'str'`. Correct: `5 % 2`. *Why:* `%` needs two numbers here.

**Q17.** Find the error and correct it. *(M · 8)*

```python
x = [1, 2]
print(3 is in x)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `3 in x`. *Why:* the operator is `in` (or `not in`), not `is in`.

**Q18.** Find the error and correct it. *(M · 8)*

```python
p = 499
q = 2
print(p x q)
```

**Answer.** Python says: `SyntaxError: invalid syntax. Perhaps you forgot a comma?`. Correct: `p * q`. *Why:* multiplication is `*`, not x.

**Q19.** Find the error and correct it. *(M · 8)*

```python
a = 2
b = 3
print(a ^ b == 8)
```

**Answer.** Python says: `(no error message: the line runs, but the answer is wrong)`. Correct: `a ** b == 8`. *Why:* `^` is XOR; the line runs but gives False: a logical error.

**Q20.** Find the error and correct it. *(M · 8)*

```python
total = 1000
print(total > 999 and)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `total > 999 and member` (some right side). *Why:* `and` needs a right operand.

**Q21.** Find the error and correct it. *(M · 8)*

```python
x = None
print(x + 1)
```

**Answer.** Python says: `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. Correct: give x a number first, or test `x is None`. *Why:* None is not a number.

**Q22.** Find the error and correct it. *(M · 8)*

```python
print(int("12.5") + 1)
```

**Answer.** Python says: `ValueError: invalid literal for int() with base 10: '12.5'`. Correct: `float("12.5") + 1`. *Why:* int() cannot read a point.

**Q23.** Find the error and correct it. *(M · 8)*

```python
a = 5
print(a < > 3)
```

**Answer.** Python says: `SyntaxError: invalid syntax`. Correct: `a != 3`. *Why:* `<>` is not an operator in Python 3.

**Q24.** Find the error and correct it. *(M · 8)*

```python
s = "Riya"
print(s - "a")
```

**Answer.** Python says: `TypeError: unsupported operand type(s) for -: 'str' and 'str'`. Correct: there is no `-` for strings; use `s.replace("a", "")` (Chapter 12). *Why:* `-` works only on numbers.

**Q25.** Find the error and correct it. *(M · 8)*

```python
x = 2
print(-x ** 2 == 4)
```

**Answer.** Python says: `(no error message: the line runs, but the answer is wrong)`. Correct: `(-x) ** 2 == 4`. *Why:* `-x ** 2` is −4: the line runs but gives False.

