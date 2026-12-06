# Sometimes asked: more on modules

*Chapter 16 · sections 16.2, 16.4, 16.5, 16.7. Not named in the syllabus, but asked in some papers or found in the books: `help()`, `dir()`, docstrings, `__name__`, the Lib folder; other `math` functions; `choice()`, `shuffle()`, `sample()`, `uniform()`; `seed()` in full; `multimode()`; composition.*

## `help()`: what a function does, from Python itself

`help()` prints the description that comes with a function or module. In the shell, `help(math.sqrt)` (after `import math`) gives:

```text
Help on built-in function sqrt in module math:

sqrt(x, /)
    Return the square root of x.
```

`sqrt(x, /)` means: one argument; the `/` says it must be given by position. `help("math")` prints the whole module's description, every function with its line (press Q to leave a long one in a terminal).

## `dir()`: every name inside a module

`dir(math)` gives the list of the names in the module, in alphabetical order (names starting with `_` first); the last eight are:

```text
 1  import math
 2  names = dir(math)
 3  print(names[-8:])
```

*The screen:*

```text
['sinh', 'sqrt', 'sumprod', 'tan', 'tanh', 'tau', 'trunc', 'ulp']
```

`dir()` with nothing inside the brackets gives the names the program itself knows: the namespace of section 16.2.

## A docstring and `__doc__`

The description `help()` prints is the function's **docstring**, kept in `__doc__`:

| Expression | Python gives |
|---|---|
| `math.floor.__doc__` | `'Return the floor of x as an Integral.\n\nThis is the largest integer <= x.'` |

A module of your own can have one too: a string in triple quotes as its first line (Chapter 6) becomes the module's `__doc__`.

## A module's `__name__`

Every module knows its own name, in `__name__`. The program you run is given the name `"__main__"`:

```text
 1  import math, random
 2  print(math.__name__, random.__name__)
 3  print(__name__)
```

*The screen:*

```text
math random
__main__
```

Class XII uses this to write `if __name__ == "__main__":` in a module, for lines that should run only when the file itself is run, not when it is imported.

## The Lib folder

The modules of the standard library written in Python are ordinary `.py` files, in the folder **Lib** of the folder where Python is installed. `random.__file__` gives the file's full path; its last two parts are `['Lib', 'random.py']`. You may open `random.py` in IDLE (File → Open) and read how `randint()` is written; do not change it. Some modules, such as `math`, are built into Python in the language C, and have no `.py` file.

## Other functions of `math`

Some books and papers use these. Each was run after `import math`.

| Expression | Python gives |
|---|---|
| `math.factorial(5)` | `120` |
| `math.gcd(12, 18)` | `6` |
| `math.trunc(-7.9)` | `-7` |
| `math.fmod(17, 5)` | `2.0` |
| `math.log(math.e)` | `1.0` |
| `math.log10(1000)` | `3.0` |
| `math.log(8, 2)` | `3.0` |
| `math.exp(1)` | `2.718281828459045` |
| `math.degrees(math.pi)` | `180.0` |
| `math.radians(180)` | `3.141592653589793` |
| `math.hypot(3, 4)` | `5.0` |
| `math.isqrt(20)` | `4` |

`factorial(5)` is 5 × 4 × 3 × 2 × 1; `gcd()` is the greatest common divisor (Chapter 5's Euclid); `trunc()` cuts off the fraction, like `int()`; `fmod()` is the remainder as a float; `log()` is the natural logarithm (base e) unless a base is given; `hypot(3, 4)` is √(3² + 4²); `isqrt()` is the whole part of a square root.

## `choice()`, `shuffle()`, `sample()` and `uniform()`

```text
 1  import random
 2  random.seed(16)
 3  sizes = ["S", "M", "L", "XL"]
 4  print(random.choice(sizes))
 5  cards = [1, 2, 3, 4, 5]
 6  random.shuffle(cards)
 7  print(cards)
 8  print(random.sample(range(1, 50), 6))
 9  print(random.uniform(1.5, 2.5))
```

*The screen:*

```text
L
[1, 3, 2, 5, 4]
[15, 29, 1, 27, 43, 17]
1.7378586652502115
```

| Function | What it does |
|---|---|
| `choice(seq)` | One item of a list, string or tuple, chosen at random |
| `shuffle(lst)` | Puts the items of a **list** in a random order; changes the list, gives back `None` |
| `sample(seq, k)` | k **different** items, without replacement: no item twice |
| `uniform(a, b)` | A float from a to b |

**With and without replacement.** `sample()` never repeats an item, as a draw from a bag where a ball taken out is not put back (**without replacement**). `choices(seq, k=n)` may repeat, as if each ball were put back (**with replacement**):

```text
 1  import random
 2  random.seed(16)
 3  print(random.sample([1, 2, 3], 3))
 4  print(random.choices([1, 2, 3], k=3))
```

*The screen:*

```text
[2, 3, 1]
[1, 1, 1]
```

Book Q12 drew three **different** tokens with a loop; `random.sample(range(1, 601), 3)` does it in one line.

## `seed()` in full

`random.seed(x)` starts the formula from x: the same x gives the same numbers in every run and on every computer with the same Python. x may be a whole number or a string. `random.seed()` with nothing takes a new start from the computer, as at the start of every program.

```text
 1  import random
 2  random.seed("Annual Day")
 3  print(random.randint(1, 600))
 4  random.seed("Annual Day")
 5  print(random.randint(1, 600))
```

*The screen:*

```text
201
201
```

A seed is used to **test** a program that uses random numbers (as this book does) and to repeat a simulation; never for anything that must be secret, such as a real OTP.

## `multimode()`

`multimode()` gives a **list** of every most-common value; `mode()` gives only the first one:

| Expression | Python gives |
|---|---|
| `statistics.multimode([1, 1, 2, 2, 3])` | `[1, 2]` |
| `statistics.multimode([4, 5, 4])` | `[4]` |
| `statistics.mode([1, 1, 2, 2, 3])` | `1` |

## Composition

**Composition** is using the result of one function call as the argument of another, so that calls are written inside calls. Python works out the innermost calls first:

`math.sqrt(math.pow(3, 2) + math.pow(4, 2))`: `math.pow(3, 2)` is 9.0 and `math.pow(4, 2)` is 16.0; their sum is 25.0; `math.sqrt(25.0)` is `5.0`.

Book Q6 has two such lines: `math.sqrt(math.ceil(63.01))` and `math.pow(9, math.sqrt(4))`.


---

*Every output and every error message on this page was made by running Python 3.12.7; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
