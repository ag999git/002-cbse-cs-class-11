# More on tuples: sometimes asked

*Chapter 14 · sections 14.2, 14.4 and 14.9. Reading values typed on one line into a tuple, on more inputs; the three ways to "change" a tuple side by side; and NCERT's exercises answered.*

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

## NCERT's exercises answered

The tuple questions of NCERT's chapter 10 exercise, in our words, each answer run in Python 3.12. Question 2 is on dictionaries (Chapter 15).

### Question 1: predict the output

`tuple1 = (23, 1, 45, 67, 45, 9, 55, 45)` and `tuple2 = (100, 200)`.

| Part | Statement | Output |
|:-:|---|---|
| (i) | `print(tuple1.index(45))` | `2` |
| (ii) | `print(tuple1.count(45))` | `3` |
| (iii) | `print(tuple1 + tuple2)` | `(23, 1, 45, 67, 45, 9, 55, 45, 100, 200)` |
| (iv) | `print(len(tuple2))` | `2` |
| (v) | `print(max(tuple1))` | `67` |
| (vi) | `print(min(tuple1))` | `1` |
| (vii) | `print(sum(tuple2))` | `300` |
| (viii) | `print(sorted(tuple1)); print(tuple1)` | `[1, 9, 23, 45, 45, 45, 55, 67] / (23, 1, 45, 67, 45, 9, 55, 45)` |

(i) `index()` gives the **first** position of 45. (viii) `sorted()` gives a list and leaves `tuple1` as it was (the two outputs are separated by /).

### Question 3: "Lists and tuples are ordered." Explain.

**Answer.** The items of a list or a tuple keep the order in which they were written, and each has a fixed position, counted from 0: `(10, 20)[0]` is always 10. So two tuples with the same items in another order are different: `(1, 2) == (2, 1)` is `False`. (A dictionary's items are found by key, not by position: Chapter 15.)

### Question 4: how can a function give back more than one value?

**Answer.** By giving back a tuple: `return area, circumference` packs the two values, and the caller unpacks them. Functions written with `def` are in the Class XII syllabus; the example is on the [Further-study page](beyond-more-about-tuples.md#a-function-giving-back-a-tuple). A built-in function does it already: `q, r = divmod(29, 6)` gets two values from one call.

### Question 5: what advantages do tuples have over lists?

**Answer.** (1) A tuple cannot be changed by mistake: Python refuses every change, so a record stays as it was made. (2) A tuple can be a dictionary key; a list cannot (Chapter 15). (3) A tuple takes a little less memory and is made faster ([measured on the 14.10 page](more-14-10-list-or-tuple.md)). Going through the items takes the same time for both.

### Question 6: when would you use a tuple, and when a dictionary?

**Answer.** A **tuple** for a fixed record read by position: a date `(4, 12, 2026)`, a location `(28.61, 77.21)`, the two answers of `divmod()`. A **dictionary** (Chapter 15) when each value is looked up by a name or a code: the price of each item by its code, the phone number of each friend by name.

### Question 7: show that the name is tied to a new value for an immutable type

**Answer.** On the [14.4 page](more-14-4-a-tuple-cannot-change.md#ncerts-exercise-7-the-name-is-tied-to-a-new-value), with `is`.

### Question 8: why is there a `TypeError` in statement 2, and how is it corrected?

```text
 1  tuple1 = (5)
 2  print(len(tuple1))
```

*The screen:*

```text
TypeError: object of type 'int' has no len()
```

**Answer.** `(5)` is the number 5 in brackets, not a tuple, so `tuple1` is an `int`, and `len()` of a number is a `TypeError`. Correct statement 1 to `tuple1 = (5,)`: the comma makes a one-item tuple, and `len(tuple1)` is 1.

The programming problems are answered with flowcharts: problem 1 on the [14.8 page](more-14-8-partition.md#ncerts-programming-problem-1-user-names-and-domains), problem 2 on the [14.9 page](more-14-9-programs.md#ncerts-programming-problem-2).


---

*Every output and every error message on this page was made by running Python 3.12.7.*
