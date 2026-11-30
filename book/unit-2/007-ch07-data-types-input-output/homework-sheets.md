# Homework sheets: Chapter 7

*Chapter 7 · for homework and class tests. The questions are new, written for this page; the answers are on a separate page, so the sheet can be printed for a test.*

## Sheet A: short answers (1 or 2 marks each)

1. Name the built-in function that gives the type of a value.
2. What does `input()` always return?
3. Define a mutable type. Give two examples.
4. Define an immutable type. Give three examples.
5. What is the difference between `None` and `0`?
6. What is meant by explicit conversion? Give an example.
7. What is meant by implicit conversion?
8. Name the three sequence types of the syllabus.
9. Why is a dictionary called a mapping?
10. What does a function call return in place of the call? Answer for `print("Hi")`.

## Sheet B: predict the output, or find the error (2 marks each)

**B1.**

```python
x = "5"
print(x * 3)
```

**B2.**

```python
print(int(7.9), round(7.9))
```

**B3.**

```python
print(type(10 / 2))
```

**B4.**

```python
print(bool(""), bool("0"), bool(0))
```

**B5.**

```python
d = {"a": 1, "a": 2}
print(d)
```

**B6.**

```python
name = "Alice"
print(name[0], name[-1])
```

**B7.**

```python
marks = [85, 90, 78]
marks[1] = 95
print(marks)
```

**B8.**

```python
age = input("Age: ")
print(age + 1)
```

In B8 the user types 16.

## Sheet C: write a program (3 marks each)

1. Read the length and breadth of a room in metres (they may have a point) and print its area.
2. Read a temperature in °F and print it in °C, rounded to one place. (C = (F − 32) × 5 ÷ 9)
3. Read a name and an age; print the name and the age the person will be next year.
4. Read the price of a phone and a discount in per cent; print the price after the discount, to the paisa.
5. Read a number of minutes; print it as hours and minutes.

Answers: [answer key](homework-answer-key.md) (for teachers and for checking your own work).
