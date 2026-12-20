# Online for 14.6: tuple assignment

*Chapter 14 · section 14.6. Packing and unpacking on more records, why the right side is worked out first, the swap traced line by line, unpacking other sequences, and `divmod()` on more numbers.*

## Try it: Pack and unpack

The interactive page [Pack and unpack](see-it-pack-and-unpack.md) lets you choose a left side and a right side and shows what each name gets, or Python's error.

## Practice: Packing and unpacking on more records

Line 1 **packs** three values into one tuple; lines 2 to 4 **unpack** a tuple into as many names. The table shows six of the names after each line.

| Line | `student` after it | `name` after it | `roll` after it | `subject` after it | `day` after it | `w` after it |
|---|---|---|---|---|---|---|
| `student = "Meera", 41, "CS"` | `('Meera', 41, 'CS')` | – | – | – | – | – |
| `name, roll, subject = student` | `('Meera', 41, 'CS')` | `'Meera'` | `41` | `'CS'` | – | – |
| `day, month, year = (4, 12, 2026)` | `('Meera', 41, 'CS')` | `'Meera'` | `41` | `'CS'` | `4` | – |
| `w, h = (1080, 2400)` | `('Meera', 41, 'CS')` | `'Meera'` | `41` | `'CS'` | `4` | `1080` |

## Explained: The right side is worked out first

Python first works out **every** expression on the right of `=` and packs the results into a tuple; only then does it give the items to the names. NCERT's example:

| Line | `num3` after it | `num4` after it |
|---|---|---|
| `num3, num4 = 10 + 5, 20 + 5` | `15` | `25` |

This decides the answer when a name appears on both sides. In one line, `x + 20` uses the **old** `x`, 1:

| Line | `x` after it | `y` after it |
|---|---|---|
| `x = 1` | `1` | – |
| `x, y = x + 10, x + 20` | `11` | `21` |

In two lines, the second line already sees the new `x`, 11:

| Line | `x` after it | `y` after it |
|---|---|---|
| `x = 1` | `1` | – |
| `x = x + 10` | `11` | – |
| `y = x + 20` | `11` | `31` |

## Explained: The swap, line by line

The figure of section 14.6, in colour: in step 1 the right side is packed into a tuple from the **old** values; in step 2 the tuple is unpacked into `a` and `b`, so neither old value is lost.

![The swap a, b = b, a in two steps, in colour: step 1 packs (1299, 499) from the old values of b and a, with orange arrows; step 2 unpacks it into a and b, with blue arrows, the new values in yellow](../../assets/images/ch14/c14-col-swap.png){ width="720" }

Then the three ways of swapping, each traced line by line by Python.

With a tuple assignment:

| Line | `a` after it | `b` after it |
|---|---|---|
| `a = 499` | `499` | – |
| `b = 1299` | `499` | `1299` |
| `a, b = b, a` | `1299` | `499` |

Two plain assignments **lose** a value: after `a = b`, the old 499 is gone, so `b = a` gives `b` 1299 again.

| Line | `a` after it | `b` after it |
|---|---|---|
| `a = 499` | `499` | – |
| `b = 1299` | `499` | `1299` |
| `a = b` | `1299` | `1299` |
| `b = a` | `1299` | `1299` |

Chapter 6's way keeps the old value in a third name, `temp`:

| Line | `a` after it | `b` after it | `temp` after it |
|---|---|---|---|
| `a = 499` | `499` | – | – |
| `b = 1299` | `499` | `1299` | – |
| `temp = a` | `499` | `1299` | `499` |
| `a = b` | `1299` | `1299` | `499` |
| `b = temp` | `1299` | `499` | `499` |

Three names can be moved round in one line in the same way:

| Line | `a` after it | `b` after it | `c` after it |
|---|---|---|---|
| `a, b, c = "S", "M", "L"` | `'S'` | `'M'` | `'L'` |
| `a, b, c = b, c, a` | `'M'` | `'L'` | `'S'` |

## Explained: Unpacking other sequences

The right side may be any sequence, or a `range()`. It may even hold a tuple as one of its items. A single number is not a sequence. The brackets on the left, round or square, change nothing (NCERT writes `(num1, num2) = (10, 20)`). The names on the left and the items on the right must be as many, as the figure of section 14.6 shows:

![Names and items counted: X, Y, Z = (10, 20, 30, 40) leaves the 40 without a name; a, b, c = (1, 2) leaves c without an item](../../assets/images/ch14/c14-unpack-count-v5-2.png){ width="720" }

| Line | What the names get |
|---|---|
| `a, b = "XL"` | `a` is `'X'`, `b` is `'L'` |
| `a, b = [499, 1299]` | `a` is `499`, `b` is `1299` |
| `a, b = range(2)` | `a` is `0`, `b` is `1` |
| `a, b = (1, 2), 3` | `a` is `(1, 2)`, `b` is `3` |
| `a, b = 5` | stops: `TypeError: cannot unpack non-iterable int object` |
| `a, b = "XXL"` | stops: `ValueError: too many values to unpack (expected 2)` |
| `(a, b) = (10, 20)` | `a` is `10`, `b` is `20` |
| `[a, b] = (10, 20)` | `a` is `10`, `b` is `20` |

## Practice: `divmod()` on more numbers

`divmod(a, b)` is `(a // b, a % b)`: the whole number of times `b` goes into `a`, and what is left over. With a float it gives floats; dividing by 0 is an error, as for `//` and `%`.

| Expression | Python gives |
|---|---|
| `divmod(135, 60)` | `(2, 15)` |
| `divmod(4599, 100)` | `(45, 99)` |
| `divmod(29, 6)` | `(4, 5)` |
| `divmod(6, 29)` | `(0, 6)` |
| `divmod(30, 6)` | `(5, 0)` |
| `divmod(7.5, 2)` | `(3.0, 1.5)` |
| `divmod(5, 0)` | error: `ZeroDivisionError: integer division or modulo by zero` |

**Minutes into hours and minutes:** 135 minutes are 2 whole hours (120 minutes) and 15 minutes.

```text
 1  total = int(input("Minutes: "))
 2  h, m = divmod(total, 60)
 3  print(h, "hours", m, "minutes")
```

*The screen for '135':*

```text
Minutes: 135
2 hours 15 minutes
```

**Paise into rupees and paise:** 100 paise make a rupee.

```text
 1  paise = int(input("Paise: "))
 2  rs, p = divmod(paise, 100)
 3  print("Rs", rs, "and", p, "paise")
```

*The screen for '4599':*

```text
Paise: 4599
Rs 45 and 99 paise
```

## In NCERT: A function that gives back a tuple

NCERT's Program 10-3, in our words. Functions of your own, written with `def`, are taught in Class XII; this program shows only what a tuple has to do with them. `return area, circumference` **packs** the two values into one tuple and gives it back; the line that calls the function **unpacks** it into two names, exactly as `q, r = divmod(29, 6)` does with a built-in function.

- Lines 1 to 4 **define** the function `circle()`: they say what it will do with a radius `r`, but they do not run yet.
- Line 6 reads the radius as a `float`.
- Line 7 **calls** the function: lines 2 to 4 now run with that radius, and line 4 gives back the tuple `(area, circumference)`; `a, c = …` unpacks it.
- Lines 8 and 9 print the two values, rounded to 2 places (3.14 is not kept exactly in binary, so the products are a little off: Chapter 7).

In the flowchart the whole definition is one box, "Define the function", because defining a function does nothing but remember it; its lines run at box 4, the call.

### NCERT's circle program: a function that gives back a tuple {#circle}

*NCERT's Program 10-3, our words.* Read the radius of a circle; a function gives back its area and its circumference together, as a tuple; print both.

![Flowchart of NCERT's circle program: a function that gives back a tuple: the path of "5" in orange](../../assets/images/ch14/c14-web-circle-path.png){ width="480" }

*The orange path is the run with the input "5".*

```text
 1  def circle(r):
 2      area = 3.14 * r * r
 3      circumference = 2 * 3.14 * r
 4      return area, circumference
 5  
 6  r = float(input("Radius: "))
 7  a, c = circle(r)
 8  print("Area:", round(a, 2))
 9  print("Circumference:", round(c, 2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Define the function circle(r) | 1: `def circle(r):`; 2: `area = 3.14 * r * r`; 3: `circumference = 2 * 3.14 * r`; 4: `return area, circumference` |
| 3 | Input r | 6: `r = float(input("Radius: "))` |
| 4 | a, c = circle(r) | 7: `a, c = circle(r)` |
| 5 | Print "Area:", round(a, 2) | 8: `print("Area:", round(a, 2))` |
| 6 | Print "Circumference:", round(c, 2) | 9: `print("Circumference:", round(c, 2))` |

*The screen for "5":*

```text
Radius: 5
Area: 78.5
Circumference: 31.4
```

**Answer.** `circle(5)` gives back `(78.5, 31.400000000000002)`; rounded, the screen shows 78.5 and 31.4.

*Other inputs:* "2.5" → `Area: 19.62` / `Circumference: 15.7`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
