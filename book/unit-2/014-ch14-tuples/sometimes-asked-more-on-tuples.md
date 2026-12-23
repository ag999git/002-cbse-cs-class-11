# More on tuples: sometimes asked

*Chapter 14 · sections 14.2, 14.4 and 14.9. Reading values typed on one line into a tuple, on more inputs; the three ways to "change" a tuple side by side; and NCERT's exercises: where the book answers them, and the two it does not print.*

## Reading values typed on one line

`split()` cuts at any run of spaces and drops spaces at the ends, so extra spaces do no harm; an empty line gives the empty tuple. A decimal number cannot be turned into an `int`: use `float()` for such values.

```text
 1  T = ()
 2  for w in input("Numbers: ").split():
 3      T = T + (int(w),)
 4  print(T, len(T))
```

| Typed | The screen shows |
|---|---|
| `"12 7 15"` | `(12, 7, 15) 3` |
| `"  4   9 "` | `(4, 9) 2` |
| `"5"` | `(5,) 1` |
| `""` | `() 0` |
| `"1.5 2"` | stops: `ValueError: invalid literal for int() with base 10: '1.5'` |

**The second way** reads into a list, which can grow, and makes one tuple at the end:

```text
 1  nums = []
 2  for w in input("Numbers: ").split():
 3      nums.append(int(w))
 4  T = tuple(nums)
 5  print(T, len(T))
```

*The screen for '12 7 15':*

```text
Numbers: 12 7 15
(12, 7, 15) 3
```

## "Changing" a tuple: the three ways side by side

*Problem:* `marks = (65, 70, 80)`. "Update" the last mark to 90. A tuple cannot change, so each way makes a **new** tuple and ties `marks` to it; the name `old` shows that the first tuple is untouched.

<div class="grid" markdown>

<div markdown>
**Through a list**

```text
 1  marks = (65, 70, 80)
 2  old = marks
 3  temp = list(marks)
 4  temp[-1] = 90
 5  marks = tuple(temp)
 6  print(marks, old)
```

*The screen:*

```text
(65, 70, 90) (65, 70, 80)
```


</div>

<div markdown>
**By slicing**

```text
 1  marks = (65, 70, 80)
 2  old = marks
 3  marks = marks[:-1] + (90,)
 4  print(marks, old)
```

*The screen:*

```text
(65, 70, 90) (65, 70, 80)
```


</div>

<div markdown>
**Unpack, change, pack**

```text
 1  marks = (65, 70, 80)
 2  old = marks
 3  a, b, c = marks
 4  c = 90
 5  marks = a, b, c
 6  print(marks, old)
```

*The screen:*

```text
(65, 70, 90) (65, 70, 80)
```


</div>

</div>

Through a list suits any change (several items, inserting, sorting); slicing suits a change at one end or one place; unpacking suits a short record whose fields have names.

## NCERT's exercises

The tuple questions of NCERT's chapter 10 exercise. Question 2 is on dictionaries (Chapter 15).

### Questions 1, 3, 5, 7 and 8: printed in the book

The book prints them, in its own words and values, each with its full answer: question 1 (predict the output) as **Q12**, question 3 (lists and tuples are ordered) as **Q13**, question 5 (the advantages of a tuple) as **Q14**, question 7 (a new tuple, shown with `is`) as **Q15**, traced line by line on the [14.4 page](more-14-4-a-tuple-cannot-change.md#in-ncert-the-name-is-tied-to-a-new-value), and question 8 (`tuple1 = (5)`) as **Q16**.

### Question 4: how can a function give back more than one value?

**Answer.** By giving back a tuple: `return area, circumference` packs the two values, and the caller unpacks them. Functions written with `def` are in the Class XII syllabus; NCERT's example, the circle program, is on the [14.6 page](more-14-6-tuple-assignment.md#in-ncert-a-function-that-gives-back-a-tuple), with its flowchart. A built-in function does it already: `q, r = divmod(29, 6)` gets two values from one call.

### Question 6: when would you use a tuple, and when a dictionary?

**Answer.** A **tuple** for a fixed record read by position: a date `(4, 12, 2026)`, a location `(28.61, 77.21)`, the two answers of `divmod()`. A **dictionary** (Chapter 15) when each value is looked up by a name or a code: the price of each item by its code, the phone number of each friend by name.

The programming problems are answered with flowcharts: problem 1 on the [14.8 page](more-14-8-partition.md#flowcharts-ncerts-programming-problem-1-user-names-and-domains-q24), problem 2 on the [14.9 page](more-14-9-programs.md#in-ncert-programming-problem-2).


---

*Every output and every error message on this page was made by running Python 3.12.0.*
