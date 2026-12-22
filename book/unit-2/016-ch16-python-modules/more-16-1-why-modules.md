# Online for 16.1: why modules?

*Chapter 16 · section 16.1. Built in or kept in a module, on more functions; how many modules and names Python 3.12 really has, counted by Python; module, package and library on real examples; and two functions with the same name kept apart.*

## Explained: Built in, or kept in a module?

A **built-in** function can be called in any program at any time. A function kept in a **module** can be called only after the program imports its module. Each line below was run in a fresh program **with no `import` at all**:

| Line (no `import`) | Python gives |
|---|---|
| `len("Cap")` | `3` |
| `round(4.6)` | `5` |
| `abs(-3)` | `3` |
| `max(3, 7, 5)` | `7` |
| `sum([12, 7, 15])` | `34` |
| `sqrt(16)` | error: `NameError: name 'sqrt' is not defined` |
| `randint(1, 6)` | error: `NameError: name 'randint' is not defined` |
| `mean([2, 4])` | error: `NameError: name 'mean' is not defined` |
| `math.sqrt(16)` | error: `NameError: name 'math' is not defined` |

The first five are built in. `sqrt()`, `randint()` and `mean()` exist, but in the modules `math`, `random` and `statistics`, so a program that has not imported them does not know their names; and before `import math`, not even the name `math` is known.

![Which module? import math: pi, e, sqrt(), ceil(), floor(), pow(), fabs(), sin(), cos(), tan(); import random: random(), randint(), randrange(); import statistics: mean(), median(), mode(); no import, built in: abs(), pow(), round(), len(), max(), min(), sum(); also in math: math.pow()](../../assets/images/ch16/c16-which-module.png){ width="720" }

*The book's Figure 16.1, larger: the names of the syllabus in their three modules, and the functions that need no `import`. `pow()` is in both: built in, `pow(3, 2)` is 9; `math.pow(3, 2)` is 9.0.*

## Explained: How many? Counted by Python 3.12.0

The book says the standard library has "over 200" modules. Python can count them itself (the program that counted is not shown: it uses things beyond this chapter):

| What was counted | Python 3.12 has |
|---|:-:|
| Modules in the standard library (names not starting with `_`) | 212 |
| Built-in functions you can call with no `import` (such as `len`, `print`, `round`) | 75 |
| Public names in `math` (the syllabus uses 10 of them) | 61 |
| Public names in `random` (the syllabus uses 3) | 32 |
| Public names in `statistics` (the syllabus uses 3) | 46 |

So the syllabus uses 16 of more than a hundred names in three modules, out of about three hundred modules. Keeping them all in modules is what lets a program start fast and keep its own names apart.

## Explained: Module, package, library: on real examples

| Word | What it is | Examples from Python 3.12 |
|---|---|---|
| **Module** | One file of Python code (or a part of Python built in C that behaves the same) | `math`, `random`, `statistics`, `copy`, and your own `store_info.py` |
| **Package** | A folder of modules that belong together, imported with the folder's name | `json` (reading and writing JSON text), `email`, `os` with its module `os.path` |
| **Library** | A collection of modules and packages for one kind of work | The **standard library** (everything that comes with Python); data libraries installed later (Class XII) |

A module and a package are both of the type `module` once imported. A package also has a `__path__`, the folder its modules come from; a plain module has none:

| Expression (after `import math, random, json`) | Python gives |
|---|---|
| `type(math)` | `<class 'module'>` |
| `hasattr(json, "__path__")` | `True` |
| `hasattr(random, "__path__")` | `False` |

## Explained: Two functions called `sqrt()`, kept apart

The book says that a module keeps its names apart from other modules'. The module `cmath` works with complex numbers (Chapter 7), and it has its own `sqrt()`, which can find the square root of a negative number:

| Expression (after `import math, cmath`) | Python gives |
|---|---|
| `math.sqrt(16)` | `4.0` |
| `cmath.sqrt(16)` | `(4+0j)` |
| `math.sqrt(-1)` | error: `ValueError: math domain error` |
| `cmath.sqrt(-1)` | `1j` |

Each `sqrt()` is reached through its module's name, so the two never clash. (`1j` is the complex number *i*; complex numbers are not in the syllabus.)

## Explained: The three kinds of module

| Kind | Where it comes from | Install? | In this book |
|---|---|:-:|---|
| Standard library | Comes with Python | No | `math`, `random`, `statistics` (16.4 to 16.7), `copy` (16.2) |
| Installed by you | Written by others, installed with `pip` | Yes | Class XII: modules for data and graphs |
| Your own | Any `.py` file of yours in the program's folder | No | `store_info.py` (16.3) |


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
