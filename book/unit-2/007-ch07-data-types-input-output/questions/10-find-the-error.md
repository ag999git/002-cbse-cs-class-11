# Chapter 7: Data Types, Input and Output: Find the error (25)

*Chapter 7 · Questions (online). Two marks each: name the error, say why, correct it. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0 (`tools/ch07_typed_questions.py`).*

**Q1.** Find the error (the user types 15) and correct it. *(M · 7.2–7.9)*

```python
age = input("Age: ")
print(age + 1)
```

**Answer.** Python stops with `TypeError: can only concatenate str (not "int") to str`. *Why:* input() gives a string; + cannot join a string and an int. *Correct:*

```python
age = int(input("Age: "))
print(age + 1)
```

**Q2.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print("Total: " + 75)
```

**Answer.** Python stops with `TypeError: can only concatenate str (not "int") to str`. *Why:* + cannot join a str and an int; convert, or use a comma. *Correct:*

```python
print("Total: " + str(75))
```

**Q3.** Find the error and correct it. *(M · 7.2–7.9)*

```python
x = int("3.5")
```

**Answer.** Python stops with `ValueError: invalid literal for int() with base 10: '3.5'`. *Why:* int() of a string needs a whole number. *Correct:*

```python
x = float("3.5")
```

**Q4.** Find the error and correct it. *(M · 7.2–7.9)*

```python
ok = true
print(ok)
```

**Answer.** Python stops with `NameError: name 'true' is not defined. Did you mean: 'True'?`. *Why:* true is an unknown name; the value is True. *Correct:*

```python
ok = True
print(ok)
```

**Q5.** Find the error and correct it. *(M · 7.2–7.9)*

```python
price = "499"
print(price * 2 + 1)
```

**Answer.** Python stops with `TypeError: can only concatenate str (not "int") to str`. *Why:* price is a string: * repeats it, and + cannot join a string and an int. *Correct:*

```python
price = int("499")
print(price * 2 + 1)
```

**Q6.** Find the error and correct it. *(M · 7.2–7.9)*

```python
t = (1, 2, 3)
t[0] = 5
```

**Answer.** Python stops with `TypeError: 'tuple' object does not support item assignment`. *Why:* a tuple cannot be changed; make a new tuple. *Correct:*

```python
t = (5, 2, 3)
```

**Q7.** Find the error and correct it. *(M · 7.2–7.9)*

```python
d = {"a": 1}
print(d[0])
```

**Answer.** Python stops with `KeyError: 0`. *Why:* a dictionary is read by key, not position. *Correct:*

```python
d = {"a": 1}
print(d["a"])
```

**Q8.** Find the error and correct it. *(M · 7.2–7.9)*

```python
L = [1, 2, 3]
print(L[3])
```

**Answer.** Python stops with `IndexError: list index out of range`. *Why:* positions are 0, 1, 2: position 3 does not exist. *Correct:*

```python
L = [1, 2, 3]
print(L[2])
```

**Q9.** Find the error and correct it. *(M · 7.2–7.9)*

```python
x = None
print(x + 5)
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. *Why:* None is no number; give a real value first. *Correct:*

```python
x = 0
print(x + 5)
```

**Q10.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(int(None))
```

**Answer.** Python stops with `TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'`. *Why:* None cannot be converted at all (TypeError). *Correct:*

```python
print(int("0"))
```

**Q11.** Find the error (the user types 72) and correct it. *(M · 7.2–7.9)*

```python
marks = float(input("Marks: "))
print(Marks)
```

**Answer.** Python stops with `NameError: name 'Marks' is not defined. Did you mean: 'marks'?`. *Why:* names are case-sensitive: Marks is not marks. *Correct:*

```python
marks = float(input("Marks: "))
print(marks)
```

**Q12.** Find the error (the user types 5) and correct it. *(M · 7.2–7.9)*

```python
p = Input("Price: ")
```

**Answer.** Python stops with `NameError: name 'Input' is not defined. Did you mean: 'input'?`. *Why:* the function is input, in small letters. *Correct:*

```python
p = input("Price: ")
```

**Q13.** Find the error (the user types 5) and correct it. *(M · 7.2–7.9)*

```python
n = int(input("n: ")
print(n)
```

**Answer.** Python stops with `SyntaxError: '(' was never closed`. *Why:* a bracket is not closed. *Correct:*

```python
n = int(input("n: "))
print(n)
```

**Q14.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(float("12.5.0"))
```

**Answer.** Python stops with `ValueError: could not convert string to float: '12.5.0'`. *Why:* a number has only one point. *Correct:*

```python
print(float("12.5"))
```

**Q15.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(int("seven"))
```

**Answer.** Python stops with `ValueError: invalid literal for int() with base 10: 'seven'`. *Why:* int() needs digits. *Correct:*

```python
print(int("7"))
```

**Q16.** Find the error and correct it. *(M · 7.2–7.9)*

```python
z = 3 + 4i
```

**Answer.** Python stops with `SyntaxError: invalid decimal literal`. *Why:* Python writes j, not i. *Correct:*

```python
z = 3 + 4j
```

**Q17.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(len(123))
```

**Answer.** Python stops with `TypeError: object of type 'int' has no len()`. *Why:* a number has no length; a string does. *Correct:*

```python
print(len("123"))
```

**Q18.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(abs("-5"))
```

**Answer.** Python stops with `TypeError: bad operand type for abs(): 'str'`. *Why:* abs() needs a number, not text. *Correct:*

```python
print(abs(-5))
```

**Q19.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(round("3.7"))
```

**Answer.** Python stops with `TypeError: type str doesn't define __round__ method`. *Why:* round() needs a number. *Correct:*

```python
print(round(3.7))
```

**Q20.** Find the error and correct it. *(M · 7.2–7.9)*

```python
x = 5
print(x[0])
```

**Answer.** Python stops with `TypeError: 'int' object is not subscriptable`. *Why:* an int has no positions. *Correct:*

```python
x = "5"
print(x[0])
```

**Q21.** Find the error and correct it. *(M · 7.2–7.9)*

```python
s = {"a", "b"}
print(s[0])
```

**Answer.** Python stops with `TypeError: 'set' object is not subscriptable`. *Why:* a set has no positions; use a list. *Correct:*

```python
s = ["a", "b"]
print(s[0])
```

**Q22.** Find the error and correct it. *(M · 7.2–7.9)*

```python
print(1_000_)
```

**Answer.** Python stops with `SyntaxError: invalid decimal literal`. *Why:* an underscore must stand between digits. *Correct:*

```python
print(1_000)
```

**Q23.** Find the error and correct it. *(M · 7.2–7.9)*

```python
n = 007
```

**Answer.** Python stops with `SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers`. *Why:* leading zeros are not allowed in a whole number written in a program. *Correct:*

```python
n = 7
```

**Q24.** Find the error and correct it. *(M · 7.2–7.9)*

```python
price = 499,50
print(price + 1)
```

**Answer.** Python stops with `TypeError: can only concatenate tuple (not "int") to tuple`. *Why:* a comma makes a tuple; a decimal point needs a full stop. *Correct:*

```python
price = 499.50
print(price + 1)
```

**Q25.** Find the error (the user types 2) and correct it. *(M · 7.2–7.9)*

```python
x = int(input("x: "))
y = x + "5"
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. *Why:* an int and a str cannot be added. *Correct:*

```python
x = int(input("x: "))
y = x + 5
```

