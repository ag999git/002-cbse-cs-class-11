# Online for 16.2: importing a module

*Chapter 16 · section 16.2. Every form of `import` run on more examples; the names a program knows after each line, traced; `from … import *` both ways round; the errors that come with modules; and namespaces in assertion and reason.*

**See it:** the [Import visualiser](see-it-import-visualiser.md) lets you choose an `import` line and try names after it.

## Explained: Every form, on more examples

### `import random as r`

```text
 1  import random as r
 2  r.seed(16)
 3  print(r.randint(1, 6))
 4  print(r.randrange(10, 20))
```

*The screen:*

```text
3
17
```

The alias `r` stands for the module everywhere (line 2 sets the seed so that this run can be checked).

### `import statistics as st`

```text
 1  import statistics as st
 2  sales = [12, 7, 15, 9, 15, 4, 11]
 3  print(st.mean(sales))
 4  print(st.median(sales))
```

*The screen:*

```text
10.428571428571429
11
```

`st` is the alias many programmers use for `statistics`: a long name, used often.

### `from statistics import mean, median`

```text
 1  from statistics import mean, median
 2  print(mean([2, 4, 9]))
 3  print(median([2, 4, 9, 11]))
```

*The screen:*

```text
5
6.5
```

Two names are taken out of the module and written without the dot.

### `import math, random`

```text
 1  import math, random
 2  random.seed(16)
 3  side = random.randint(1, 10)
 4  print(side, math.sqrt(side * side))
```

*The screen:*

```text
6 6.0
```

Two modules in one statement: two names, `math` and `random`, are added.

### `from math import pi as PI`

```text
 1  from math import pi as PI
 2  print(round(PI, 4))
```

*The screen:*

```text
3.1416
```

A name taken out of a module can be given an alias too.

## Explained: The names a program knows, traced

After each line, the table lists the names the program knows (its **namespace**): each `import` line adds only the names it says. The lines were run one after another in one program.

| Line | The names the program now knows |
|---|---|
| `x = 5` | `x` |
| `import math` | `math`, `x` |
| `import random as r` | `math`, `r`, `x` |
| `from statistics import mean, median` | `math`, `mean`, `median`, `r`, `x` |
| `from math import pi` | `math`, `mean`, `median`, `pi`, `r`, `x` |

After `import random as r`, the program knows `r` and **not** `random`; after `from statistics import mean, median`, it knows `mean` and `median` and **not** `statistics`. Line 5 adds `pi`, although `math` is already known: from then on both `pi` and `math.pi` work.

## Explained: Importing everything, both ways round: `from math import *`

The book shows our `e` replaced by the module's. The other way round, the module's `e` is replaced by ours. **The later line wins**: a name is tied to whatever the last line that set it gave it.

**Our name first:**

```text
 1  e = 5
 2  from math import *
 3  print(e)
```

*The screen:*

```text
2.718281828459045
```

**The module first:**

```text
 1  from math import *
 2  e = 5
 3  print(e)
```

*The screen:*

```text
5
```

Either way, one of the two values of `e` is lost without a word: that is the risk of `*`. With `import math`, our `e` and `math.e` live side by side.

## Sometimes asked: More errors that come with modules

Each line was run as a short program on its own (after the `import` line given, if any). Every message is Python's own.

| Program | The last line of Python's message | The cure |
|---|---|---|
| `import maths` | `ModuleNotFoundError: No module named 'maths'` | The module is `math` |
| `import Math` | `ModuleNotFoundError: No module named 'Math'` | Module names are in small letters |
| `from math import Sqrt` | `ImportError: cannot import name 'Sqrt' from 'math' (unknown location). Did you mean: 'sqrt'?` | Names in a module are in small letters too: `sqrt` |
| `import math.sqrt` | `ModuleNotFoundError: No module named 'math.sqrt'; 'math' is not a package` | `import` takes a module: `from math import sqrt` |
| `print(math.pi)` | `NameError: name 'math' is not defined. Did you forget to import 'math'?` | Import the module first: `import math` |
| `import math / print(math.PI)` | `AttributeError: module 'math' has no attribute 'PI'. Did you mean: 'pi'?` | The name is `pi`, in small letters |
| `import math / print(math.pi())` | `TypeError: 'float' object is not callable` | `pi` is a value: no brackets |
| `from math import sqrt / print(math.sqrt(9))` | `NameError: name 'math' is not defined. Did you forget to import 'math'?` | Write `sqrt(9)`, or `import math` |
| `import random as r / print(random.randint(1, 6))` | `NameError: name 'random' is not defined. Did you forget to import 'random'?` | After `as`, only the alias is known: `r.randint(1, 6)` |
| `from random import randint / print(randint(6))` | `TypeError: Random.randint() missing 1 required positional argument: 'b'` | `randint()` needs both ends: `randint(1, 6)` |
| `import statistics / print(statistics.mean())` | `TypeError: mean() missing 1 required positional argument: 'data'` | `mean()` needs a list: `statistics.mean([2, 4])` |

Three kinds appear. **`ModuleNotFoundError`** and **`ImportError`**: the `import` line itself fails (no such module; no such name in it). **`NameError`**: the program uses a name it does not know (it was never imported, or a different name was). **`AttributeError`**: the module is known, but has no such name inside it. All are run-time errors (Chapter 11): each line is correct Python, and fails only when it runs.

## Practice: Namespaces in assertion and reason

Choose: (a) both true, and the reason explains the assertion; (b) both true, but the reason does not explain it; (c) the assertion true, the reason false; (d) the assertion false, the reason true.

**1.** *Assertion:* After `import math`, `sqrt(16)` gives `NameError`. *Reason:* `import math` adds only the name `math` to the program's names.

??? success "Answer"

    (a) Both are true, and the reason explains the assertion.

**2.** *Assertion:* `from math import sqrt` loads only `sqrt()` and so saves memory. *Reason:* With every form of `import`, Python runs the whole module once.

??? success "Answer"

    (d) The assertion is false, the reason is true: every form loads the whole module; the forms differ only in which names the program gets.

**3.** *Assertion:* After `import random as r`, `random.randint(1, 6)` gives `NameError`. *Reason:* An alias replaces the module's name in the program's names.

??? success "Answer"

    (a) Both are true, and the reason explains the assertion: the program knows `r`, not `random`.

**4.** *Assertion:* `from math import *` is the best form for a long program. *Reason:* After `*`, a name of the module silently replaces a name of the program that is the same.

??? success "Answer"

    (d) The assertion is false, the reason is true: the reason is exactly why `*` is kept for quick tries.


---

*Every output and every error message on this page was made by running Python 3.12.0; every run of a program that uses `random` was made with a seed, so that it can be checked: your own runs will differ.*
