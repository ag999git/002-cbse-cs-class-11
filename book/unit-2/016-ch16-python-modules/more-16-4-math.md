# Online for 16.4: the `math` module

*Chapter 16 · section 16.4. The ten syllabus names on more values, with the type of each result; the domain errors; formulas written as Python expressions, a practice set; the flowcharts of `roots.py` and `bags.py`, and three more programs; the ramp at other angles.*

## The ten names on more values

Each expression was run after `import math`.

| Expression | Python gives |
|---|---|
| `math.sqrt(2)` | `1.4142135623730951` |
| `math.sqrt(0)` | `0.0` |
| `math.sqrt(10 ** 2)` | `10.0` |
| `math.ceil(-0.5)` | `0` |
| `math.floor(-0.5)` | `-1` |
| `math.ceil(7)` | `7` |
| `math.ceil(7.0)` | `7` |
| `math.floor(-7)` | `-7` |
| `math.pow(2, 0.5)` | `1.4142135623730951` |
| `math.pow(2, -1)` | `0.5` |
| `math.pow(0, 0)` | `1.0` |
| `math.fabs(-0.25)` | `0.25` |
| `math.fabs(5)` | `5.0` |
| `math.sin(math.pi)` | `1.2246467991473532e-16` |
| `math.cos(math.pi)` | `-1.0` |
| `math.tan(math.pi / 4)` | `0.9999999999999999` |
| `math.sin(math.radians(30))` | `0.49999999999999994` |
| `round(math.e, 3)` | `2.718` |
| `type(math.floor(2.5))` | `<class 'int'>` |
| `type(math.sqrt(4))` | `<class 'float'>` |

**Read these with care.** `math.ceil(-0.5)` is `0` (up from −0.5); `floor(-0.5)` is `-1`. `math.ceil(7)` of a whole number is the number itself. `math.sin(math.pi)` should be 0, but `math.pi` is only π to the precision of a float, so the sine is a tiny number, about 1.2 × 10⁻¹⁶, printed with `e-16` (Chapter 7). For the same reason `tan(π/4)` prints 0.9999999999999999: round such results before you print them.

## The domain errors

A function given a value outside its **domain** (the values it accepts) stops the program:

| Expression | Python gives |
|---|---|
| `math.sqrt(-4)` | error: `ValueError: math domain error` |
| `math.pow(0, -1)` | error: `ValueError: math domain error` |
| `math.pow(-8, 1 / 3)` | error: `ValueError: math domain error` |
| `math.sqrt("16")` | error: `TypeError: must be real number, not str` |
| `math.ceil("4.3")` | error: `TypeError: must be real number, not str` |

A **`ValueError`** means the type is right but the value is not allowed: a negative number has no real square root, 0 to a negative power would divide by 0, and a negative number to a fractional power has no real value. A **`TypeError`** means the type itself is wrong: `math` works on numbers, not strings, so a value read with `input()` must be converted first.

## Formulas as Python expressions: practice

Write each formula as a Python expression using only the ten names of the syllabus (and `radians()` for angles). Try it first; then open the answer, which was run.

**1.** The area of a circle of radius r = 7: πr²

??? success "Answer"

    ```python
    import math
    r = 7
    print(round(math.pi * r ** 2, 2))
    ```

    Python prints `153.94`.

**2.** The hypotenuse of a right triangle with sides a = 5 and b = 12: √(a² + b²)

??? success "Answer"

    ```python
    import math
    a, b = 5, 12
    print(math.sqrt(a ** 2 + b ** 2))
    ```

    Python prints `13.0`.

**3.** The distance between the points (1, 2) and (4, 6): √((x₂ − x₁)² + (y₂ − y₁)²)

??? success "Answer"

    ```python
    import math
    x1, y1, x2, y2 = 1, 2, 4, 6
    print(math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2)))
    ```

    Python prints `5.0`.

**4.** The amount after n = 3 years at r = 8% compound interest on p = 10000: p(1 + r/100)ⁿ

??? success "Answer"

    ```python
    import math
    p, r, n = 10000, 8, 3
    print(round(p * math.pow(1 + r / 100, n), 2))
    ```

    Python prints `12597.12`.

**5.** The volume of a sphere of radius r = 3: 4⁄3 πr³

??? success "Answer"

    ```python
    import math
    r = 3
    print(round(4 / 3 * math.pi * math.pow(r, 3), 2))
    ```

    Python prints `113.1`.

**6.** The difference between two marks a = 42 and b = 57, without a sign: |a − b|

??? success "Answer"

    ```python
    import math
    a, b = 42, 57
    print(math.fabs(a - b))
    ```

    Python prints `15.0`.

**7.** The pages needed for n = 130 photos, 12 to a page: ⌈n / 12⌉

??? success "Answer"

    ```python
    import math
    n = 130
    print(math.ceil(n / 12))
    ```

    Python prints `11`.

**8.** sin²θ + cos²θ for θ = 30°

??? success "Answer"

    ```python
    import math
    t = math.radians(30)
    print(math.pow(math.sin(t), 2) + math.pow(math.cos(t), 2))
    ```

    Python prints `1.0`.

**9.** e² (the number e squared)

??? success "Answer"

    ```python
    import math
    print(math.pow(math.e, 2))
    ```

    Python prints `7.3890560989306495`.

**10.** The larger root of x² − 5x + 6 = 0: (−b + √(b² − 4ac)) / 2a

??? success "Answer"

    ```python
    import math
    a, b, c = 1, -5, 6
    print((-b + math.sqrt(b * b - 4 * a * c)) / (2 * a))
    ```

    Python prints `3.0`.

## The flowcharts of this section's programs

The section's two programs.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python, with the same seed.

### The roots of a quadratic equation (16.4, `roots.py`) {#roots}

*In the book: section 16.4.* Read a, b and c of the quadratic equation ax² + bx + c = 0 (a is not 0) and print its real roots, (−b + √d) / (2a) and (−b − √d) / (2a), where d = b² − 4ac; if d is negative, print that there are no real roots.

![Flowchart of The roots of a quadratic equation (16.4, roots.py): the path of "1", "-3", "2" in orange](../../assets/images/ch16/c16-web-roots-path.png){ width="480" }

*The orange path is the run with the input "1", "-3", "2".*

```text
 1  import math
 2  a = float(input("a: "))
 3  b = float(input("b: "))
 4  c = float(input("c: "))
 5  d = b * b - 4 * a * c
 6  if d >= 0:
 7      r1 = (-b + math.sqrt(d)) / (2 * a)
 8      r2 = (-b - math.sqrt(d)) / (2 * a)
 9      print("Roots:", r1, r2)
10  else:
11      print("No real roots")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Input a, b, c | 2: `a = float(input("a: "))`; 3: `b = float(input("b: "))`; 4: `c = float(input("c: "))` |
| 4 | d = b × b - 4 × a × c | 5: `d = b * b - 4 * a * c` |
| 5 | d ≥ 0? | 6: `if d >= 0:` |
| 6 | r1 = (-b + math.sqrt(d)) / (2 × a) r2 = (-b - math.sqrt(d)) / (2 × a) | 7: `r1 = (-b + math.sqrt(d)) / (2 * a)`; 8: `r2 = (-b - math.sqrt(d)) / (2 * a)` |
| 7 | Print "Roots:", r1, r2 | 9: `print("Roots:", r1, r2)` |
| 8 | Print "No real roots" | 11: `print("No real roots")` |

*The screen for "1", "-3", "2":*

```text
a: 1
b: -3
c: 2
Roots: 2.0 1.0
```

**Answer.** The decision in box 5 comes before any square root, because `math.sqrt()` of a negative d would stop the program with `ValueError: math domain error`.

*Other inputs:* "1", "2", "5" → `No real roots`; "1", "-4", "4" → `Roots: 2.0 2.0`.

### Bags for 23 items (16.4, `bags.py`) {#bags}

*In the book: section 16.4.* 23 items are packed in bags that hold 5 each. Print the number of bags needed, the number of full bags, and the same number of full bags with `//`.

![Flowchart of Bags for 23 items (16.4, bags.py): its path in orange](../../assets/images/ch16/c16-web-bags-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  import math
 2  items = 23
 3  print(math.ceil(items / 5))
 4  print(math.floor(items / 5))
 5  print(items // 5)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math items = 23 | 1: `import math`; 2: `items = 23` |
| 3 | Print math.ceil(items / 5) | 3: `print(math.ceil(items / 5))` |
| 4 | Print math.floor(items / 5) | 4: `print(math.floor(items / 5))` |
| 5 | Print items // 5 | 5: `print(items // 5)` |

*The screen:*

```text
5
4
4
```

**Answer.** A program without a loop or a decision is one straight column. `ceil(4.6)` is 5 bags needed; `floor(4.6)` and `23 // 5` are both 4 full bags.

## More programs with `math`, with their flowcharts

Three more programs, each a formula worked out with `math`.

Each program is drawn box by box, with the path of one run in orange, a table of which box is which line, the screen, and what other inputs give. Every run of a flowchart was compared with the real program run by Python, with the same seed.

### The area and circumference of a circle {#circle}

*A program for this page.* Read the radius of a circle and print its area (πr²) and circumference (2πr), each rounded to 2 places.

![Flowchart of The area and circumference of a circle: the path of "7" in orange](../../assets/images/ch16/c16-web-circle-path.png){ width="480" }

*The orange path is the run with the input "7".*

```text
 1  import math
 2  r = float(input("Radius: "))
 3  area = math.pi * r * r
 4  circum = 2 * math.pi * r
 5  print("Area:", round(area, 2))
 6  print("Circumference:", round(circum, 2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Input r | 2: `r = float(input("Radius: "))` |
| 4 | area = math.pi × r × r circum = 2 × math.pi × r | 3: `area = math.pi * r * r`; 4: `circum = 2 * math.pi * r` |
| 5 | Print "Area:", round(area, 2) | 5: `print("Area:", round(area, 2))` |
| 6 | Print "Circumference:", round(circum, 2) | 6: `print("Circumference:", round(circum, 2))` |

*The screen for "7":*

```text
Radius: 7
Area: 153.94
Circumference: 43.98
```

**Answer.** `math.pi` is a value (no brackets). `round(…, 2)` only changes what is printed; the area itself keeps all its digits.

*Other inputs:* "10.5" → `Area: 346.36` / `Circumference: 65.97`.

### The surface area and volume of a sphere {#sphere}

*A program for this page.* Read the radius of a sphere and print its surface area (4πr²) and volume (4⁄3 πr³), each rounded to 2 places.

![Flowchart of The surface area and volume of a sphere: the path of "7.5" in orange](../../assets/images/ch16/c16-web-sphere-path.png){ width="480" }

*The orange path is the run with the input "7.5".*

```text
 1  import math
 2  r = float(input("Radius: "))
 3  area = 4 * math.pi * r * r
 4  volume = 4 / 3 * math.pi * math.pow(r, 3)
 5  print("Surface area:", round(area, 2))
 6  print("Volume:", round(volume, 2))
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Input r | 2: `r = float(input("Radius: "))` |
| 4 | area = 4 × math.pi × r × r volume = 4 / 3 × math.pi × math.pow(r, 3) | 3: `area = 4 * math.pi * r * r`; 4: `volume = 4 / 3 * math.pi * math.pow(r, 3)` |
| 5 | Print "Surface area:", round(area, 2) | 5: `print("Surface area:", round(area, 2))` |
| 6 | Print "Volume:", round(volume, 2) | 6: `print("Volume:", round(volume, 2))` |

*The screen for "7.5":*

```text
Radius: 7.5
Surface area: 706.86
Volume: 1767.15
```

**Answer.** `4 / 3` is 1.333…, a float (Chapter 8), and `math.pow(r, 3)` is r³ as a float; `r ** 3` gives the same value here.

*Other inputs:* "3" → `Surface area: 113.1` / `Volume: 113.1`.

### Energy from mass: E = mc² {#energy}

*A program for this page.* Read a mass in kilograms and print the energy it is equal to by Einstein's E = mc², where c, the speed of light, is 3 × 10⁸ metres per second.

![Flowchart of Energy from mass: E = mc²: the path of "0.5" in orange](../../assets/images/ch16/c16-web-energy-path.png){ width="480" }

*The orange path is the run with the input "0.5".*

```text
 1  import math
 2  m = float(input("Mass in kg: "))
 3  c = 3 * math.pow(10, 8)
 4  e = m * c * c
 5  print("Energy in joules:", e)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | import math | 1: `import math` |
| 3 | Input m | 2: `m = float(input("Mass in kg: "))` |
| 4 | c = 3 × math.pow(10, 8) e = m × c × c | 3: `c = 3 * math.pow(10, 8)`; 4: `e = m * c * c` |
| 5 | Print "Energy in joules:", e | 5: `print("Energy in joules:", e)` |

*The screen for "0.5":*

```text
Mass in kg: 0.5
Energy in joules: 4.5e+16
```

**Answer.** `math.pow(10, 8)` is the float 100000000.0, so c and e are floats, and Python prints a very large float with `e+16`: 4.5e+16 means 4.5 × 10¹⁶.

*Other inputs:* "2" → `Energy in joules: 1.8e+17`.

## The ramp at other angles

The book's ramp is 3.6 m long at 5°. Its rise is `3.6 * math.sin(math.radians(angle))`; for other angles:

| Angle | `round(3.6 * math.sin(math.radians(angle)), 3)` |
|:-:|:-:|
| 3° | 0.188 m |
| 5° | 0.314 m |
| 8° | 0.501 m |
| 10° | 0.625 m |
| 15° | 0.932 m |

Without `radians()`, `math.sin(5)` would take 5 **radians** (about 286°) and give a negative number.


---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
