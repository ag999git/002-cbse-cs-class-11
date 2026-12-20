# Online for 9.5: if–elif–else

*Chapter 9 · section 9.5. The first true condition, boundaries, a ladder with shared boundaries fixed, more crossed-out branches, and the grade program with its range check.*

## Explained: Only the first true condition counts

The grade program of the book: read a percentage `per`; 90 and above is Grade A, 75 and above Grade B, 60 and above Grade C, anything lower Grade D. Its ladder asks `per >= 90`, then `per >= 75`, then `per >= 60`, and the `else` catches the rest. Python asks the questions from the top and **stops at the first one that is True**. The picture shows the four grades as bands on a bar from 0 to 100, and the questions Python asks for three percentages.

![The grade ladder as coloured bands from 0 to 100; for 40, 80 and 95 the questions Python asks, in order](../../assets/images/ch09/c09-col-grade-bands.png){ width="720" }

*For 95 Python asks one question; for 80 two; for 40 all three, and the `else` gives Grade D. 95 is also >= 75, but that question is never asked.*

## Explained: Who gets exactly 75?

A table that says "75 and above: B; 60 to 75: C" gives 75 to **B**. In a ladder from the top, `>=` gives each boundary to the higher grade, `>` to the lower one. Test each boundary and one value on each side of it.

| `per` | With `>=` (the book) | With `>` |
|:-:|:-:|:-:|
| 90 | A | B |
| 89.9 | B | B |
| 75 | B | C |
| 74.9 | C | C |
| 60 | C | D |
| 59.9 | D | D |

Only the boundaries change; every other mark gets the same grade.

## Practice: Shared boundaries

A question paper says: "80 to 100: A, 60 to 80: B, 40 to 60: C, below 40: D". Which grade does exactly 80 get? The table does not say: 80 is in two slabs. A student who copies the table into `and` conditions gets a program that gives 80 **two** answers, but Python prints only the first:

```python
m = 80
if m >= 80 and m <= 100:
    print("A")
elif m >= 60 and m <= 80:
    print("B")
elif m >= 40 and m <= 60:
    print("C")
else:
    print("D")
```

*Output:* `A`.

It works, but only because the A line comes first: swap lines 2–3 with lines 4–5 and 80 gets B. Decide the boundary first (here: "80 and above is A"), write it **once**, and let the ladder do the rest: each `elif` is asked only when the line above said No, so it needs no upper limit.

```python
m = 80
if m >= 80:
    print("A")
elif m >= 60:
    print("B")
elif m >= 40:
    print("C")
else:
    print("D")
```

*For 80:* `A`; for 79: `B`; for 60: `B`; for 40: `C`; for 39: `D` (all run).

## Practice: The crossed-out branch

In the book, "Print A" after `per > 50` can never be reached. Two more branches that no input can reach:

```python
n = 7
if n % 2 == 0:
    print("even")
elif n % 4 == 0:
    print("multiple of 4")
else:
    print("odd")
```

Line 5 is dead: a multiple of 4 is also even, so line 2 has already said Yes. (Checked here for every whole number from −200 to 200.) Put `n % 4 == 0` first.

```python
age = 30
if age >= 18:
    print("adult")
elif age >= 60:
    print("senior")
```

Line 5 is dead for the same reason: every senior is also 18 or older. The narrowest condition, `age >= 60`, goes first.

## Program: The grade with the range check

The book says: a careful program asks about the range first. Here it is. Its first condition catches every impossible percentage; the ladder after it is unchanged.

```python
per = float(input("Percentage: "))
if per < 0 or per > 100:
    print("Not a percentage")
elif per >= 90:
    print("Grade A")
elif per >= 75:
    print("Grade B")
elif per >= 60:
    print("Grade C")
else:
    print("Grade D")
```

*Output (typed: -5):*

```text
Percentage: -5
Not a percentage
```

*Other inputs:* 150 → `Not a percentage`; 80 → `Grade B`; 100 → `Grade A`; 0 → `Grade D`.

Exactly 100 and exactly 0 are percentages, so they get a grade (A and D): `per > 100` and `per < 0` leave both boundaries inside the range.

---

*Every output on this page was made by running Python 3.12.0.*
