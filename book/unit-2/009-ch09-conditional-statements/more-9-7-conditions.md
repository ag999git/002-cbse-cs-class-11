# Online for 9.7: conditions in practice

*Chapter 9 · section 9.7. The truth-value table and its two traps, named conditions, conditions that are never true, De Morgan drills and the five habits in full.*

*The book's picture for this section, larger:*

![Which values count as false in a condition, and which count as true](../../assets/images/ch09/c09-w3-falsy-v8-2.png){ width="900" }

## Explained: Which values count as true?

Any value can stand after `if`. Python asks `bool()` of it: the table was made by running `bool()` on each value.

| Value | Type | `bool(value)` | So `if value:` |
|---|---|:-:|---|
| `-5` | `int` | `True` | runs its block |
| `12` | `int` | `True` | runs its block |
| `0` | `int` | `False` | skips its block |
| `0.0` | `float` | `False` | skips its block |
| `None` | `NoneType` | `False` | skips its block |
| `[]` | `list` | `False` | skips its block |
| `[0]` | `list` | `True` | runs its block |
| `""` | `str` | `False` | skips its block |
| `" "` | `str` | `True` | runs its block |
| `"0"` | `str` | `True` | runs its block |
| `"False"` | `str` | `True` | runs its block |

The rule: **0 (of any number type), `None` and empty values count as false; everything else counts as true**, even −5, a string of one space, the string `"0"` and the string `"False"`.

**Trap 1: a real score of 0.** A quiz app stores `None` until the student has answered, then the score.

```python
score = 0      # the student answered, and scored 0
if score:
    print("Score:", score)
else:
    print("Not answered yet")
```

*Output:* `Not answered yet`. Wrong: the student did answer. `if score:` cannot tell 0 from `None`. Ask the real question:

```python
score = 0
if score is None:
    print("Not answered yet")
else:
    print("Score:", score)
```

*Output:* `Score: 0`. (`is None`: section 8.6.)

**Trap 2: a name of one space.** A form must refuse an empty name.

```python
name = " "      # the user pressed the space bar
if name:
    print("Welcome,", name)
else:
    print("Please type your name")
```

*Output:* `Welcome, ` (with nothing after it). `" "` is not empty, so it counts as true. Chapter 12 shows `name.strip()`, which removes the spaces before the test.

## Explained: Give a long condition a name

A condition is an expression whose value is `True` or `False`, so it can be stored in a variable with a name that says what it means. The `if` then reads like the rule.

```python
age = 19
has_id = True
is_member = False
bill = 2600
can_vote = age >= 18 and has_id
gets_points = is_member and bill > 2000
if can_vote:
    print("May vote")
if not gets_points:
    print("No points")
```

*Output:*

```text
May vote
No points
```

The names `can_vote` and `gets_points` are `bool` values; by habit, such names start with `is_`, `has_` or `can_`.

## Practice: Conditions never true, or always true

Each condition below is a slip: checked here for every whole number from −1000 to 1000.

| Condition | Always | Why | Meant |
|---|:-:|---|---|
| `x < 5 and x > 15` | `False` | no number is both below 5 and above 15 | `x < 5 or x > 15` |
| `x > 5 or x < 15` | `True` | every number is above 5 or below 15 | `5 < x < 15` |
| `x == 3 and x == 4` | `False` | x cannot be two values at once | `x == 3 or x == 4` |
| `x != 3 or x != 4` | `True` | any x differs from 3 or from 4 | `x != 3 and x != 4` |

The last two come from turning "x is 3 or 4" round wrongly. "x is **not** 3 or 4" is `not (x == 3 or x == 4)`, which De Morgan's law turns into `x != 3 and x != 4` (below).

## Practice: De Morgan drills

De Morgan's laws (section 3.6): `not (A or B)` is `not A and not B`; `not (A and B)` is `not A or not B`. With comparisons, `not` turns each comparison round: `not x < 5` is `x >= 5`. Write each condition without `not`, then read the answer. Every pair was checked for every whole number from −1000 to 1000 (and every pair of values from −20 to 20 where there are two names).

1. `not (x < 0 or x > 100)`

    ??? note "Answer"
        `x >= 0 and x <= 100`, that is, `0 <= x <= 100`.

2. `not (x >= 18 and x < 60)`

    ??? note "Answer"
        `x < 18 or x >= 60`.

3. `not (x % 2 == 0 or x % 3 == 0)`

    ??? note "Answer"
        `x % 2 != 0 and x % 3 != 0`.

4. `not (a > 0 and b > 0)`

    ??? note "Answer"
        `a <= 0 or b <= 0`.

5. `not a > b and not b > a`

    ??? note "Answer"
        `a <= b and b <= a`, that is, `a == b`.

## Explained: The five habits, each with an example

The book lists five habits for good `if` statements. Here each one is shown with a program that breaks it and one that keeps it.

**1. End a chain with an `else` that catches the unexpected.** Without it, a wrong choice prints nothing and the user does not know why.

```python
choice = 7
if choice == 1:
    print("Add")
elif choice == 2:
    print("Subtract")
else:
    print("Not a choice on the menu")
```

*Output:* `Not a choice on the menu` (without lines 6–7: nothing at all).

**2. Nest at most two deep.** The staircase of the [page for 9.6](more-9-6-nested.md) goes three deep; its flat ladder says the same in fewer, straighter lines.

**3. Give a long condition a name.** See "Give a long condition a name" above: `if can_vote:` instead of `if age >= 18 and has_id:`.

**4. Let the chain decide a value; print it once, after the chain.** Both programs print `Pay 2160.0`. The first repeats the formula three times, and a change (a new rounding, say) must be made three times; the second decides only `d`, and the formula is written once.

```python
bill = 2400
if bill >= 2000:
    print("Pay", bill - bill * 10 / 100)
elif bill >= 1000:
    print("Pay", bill - bill * 5 / 100)
else:
    print("Pay", bill)
```

```python
bill = 2400
if bill >= 2000:
    d = 10
elif bill >= 1000:
    d = 5
else:
    d = 0
print("Pay", bill - bill * d / 100)
```

**5. Test every branch, and the boundaries.** One input for each way through the flowchart, plus each boundary and a value just below it. For grade.py: 95, 80, 65, 40 (one per branch), and 90, 89.9, 75, 74.9, 60, 59.9. [Which branch runs?](see-it-which-branch-runs.md) shades the boxes that ran: when every box has been shaded by some input, every branch has been tested.

---

*Every output on this page was made by running Python 3.12.0.*
