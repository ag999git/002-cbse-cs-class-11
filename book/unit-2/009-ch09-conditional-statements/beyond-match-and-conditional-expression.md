# Beyond the syllabus: the conditional expression and match

*Chapter 9 · Beyond syllabus, sections 9.4 and 9.5. Two more ways to choose in Python, and when to use which.*

## The conditional expression: `a if condition else b`

An `if`–`else` that only chooses a **value** can be written as one expression. Python works out the condition first; if it is true, the value is the part before `if`, otherwise the part after `else`.

```pycon
>>> n = 7
>>> "even" if n % 2 == 0 else "odd"
'odd'
>>> bill = 650
>>> delivery = 0 if bill >= 1000 else 49
>>> delivery
49
>>> max_of_two = 12 if 12 > 7 else 7
>>> max_of_two
12
```

It is called the **conditional expression** (other books: the ternary operator, because it has three parts). Use it for a short choice between two values. For anything longer, or for statements such as `print()` in both branches, write `if`–`else`: it is easier to read. C, Java and JavaScript write the same thing as `condition ? a : b`.

## `match`: one value against many cases (Python 3.10 and later)

When a chain asks about **one** value again and again (`choice == 1`, `choice == 2`, …), Python 3.10 added the `match` statement, which names the value once and lists the cases. `case _:` (an underscore) catches everything else, like `else`.

**With an `if`–`elif` chain:**

```python
choice = int(input("Choice (1-3): "))
if choice == 1:
    print("Add")
elif choice == 2:
    print("Subtract")
elif choice == 3:
    print("Multiply")
else:
    print("Not a choice on the menu")
```

**With `match`:**

```python
choice = int(input("Choice (1-3): "))
match choice:
    case 1:
        print("Add")
    case 2:
        print("Subtract")
    case 3:
        print("Multiply")
    case _:
        print("Not a choice on the menu")
```

Both print the same for every choice (run here for 1, 2, 3 and 7): 2 → `Subtract`; 7 → `Not a choice on the menu`.

`match` can do much more (it can take a list or a dictionary apart), but that is beyond Class XI. **For the exam, write `if`–`elif`–`else`**: it is in the syllabus, it works in every Python 3, and it can test ranges (`per >= 90`), which `match` cannot do directly. In C, Java and JavaScript the nearest statement is `switch`; see the [Compare page](compare-decisions-in-c-java-javascript.md).

| Choose | When |
|---|---|
| `if`–`else` | Two ways; any condition |
| `if`–`elif`–`else` | Many ways; ranges and any conditions (the exam's choice) |
| `a if c else b` | A short choice between two values, inside an expression |
| `match` | One value compared with many fixed values (Python 3.10+) |

---

*Every output on this page was made by running Python 3.12.7.*
