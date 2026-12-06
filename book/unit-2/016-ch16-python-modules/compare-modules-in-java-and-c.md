# Compare: modules in Python, Java and C

*Chapter 16 · Compare (further study). Where three languages keep their ready-made functions, how a program asks for them, and what they give. Each program was really run.*

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

You do not need Java or C for the exam. This page shows that the idea of the chapter (ready-made functions kept in a module, asked for by name) is in other languages too: Java's **packages and classes**, C's **header files and libraries**.

</div>

| Feature | Python | Java | C |
|---|---|---|---|
| Where `sqrt()` is kept | module `math` | class `Math` (package `java.lang`) | library `math`, header `math.h` |
| How a program asks for it | `import math` | nothing for `java.lang`; `import java.util.Random;` for others | `#include <math.h>` |
| A call | `math.sqrt(16)` | `Math.sqrt(16)` | `sqrt(16)` |
| `ceil()` gives | an int | a double | a double |
| A random whole number | `random.randint(1, 6)` | `new java.util.Random().nextInt(6) + 1` | `rand() % 6 + 1` |
| Mean, median, mode | module `statistics` | written by the programmer | written by the programmer |

Java programs normally write `import java.util.Random;` at the top and then `Random` alone; the programs below are only the body of `main()`, so they write the full name `java.util.Random`.

## 1. A square root, a power, a ceiling and a floor

Python keeps these functions in the module `math`, which a program must import. Java keeps them in the class `Math`, which every Java program can use without an `import` (it is in the package `java.lang`, which Java imports by itself).

<div class="grid" markdown>

<div markdown>
**Python**

```python
import math
print(math.sqrt(16))
print(math.pow(2, 10))
print(math.ceil(4.3), math.floor(4.7))
```

```text
4.0
1024.0
5 4
```

</div>

<div markdown>
**Java**

```java
System.out.println(Math.sqrt(16));
System.out.println(Math.pow(2, 10));
System.out.println(Math.ceil(4.3) + " " + Math.floor(4.7));
```

```text
4.0
1024.0
5.0 4.0
```

</div>

</div>

Look at the last line. Python's `ceil()` and `floor()` give an **int** (5 and 4); Java's give a **double** (5.0 and 4.0), Java's float type. Both `pow()` functions give a float, as section 16.4 says of `math.pow()`.

## 2. Forgetting the import

The same first line without `import math`: Python does not know the name `math`. Java needs nothing.

<div class="grid" markdown>

<div markdown>
**Python**

```python
print(math.sqrt(16))
```

```text
NameError: name 'math' is not defined. Did you forget to import 'math'?
```

</div>

<div markdown>
**Java**

```java
System.out.println(Math.sqrt(16));
```

```text
4.0
```

</div>

</div>

For anything outside `java.lang`, such as the random numbers below, Java too needs an `import` line, or the full name.

## 3. The two constants

Python's `math.pi` and `math.e` are Java's `Math.PI` and `Math.E`: the same float values, written in capitals in Java because they never change (the convention of Chapter 6).

<div class="grid" markdown>

<div markdown>
**Python**

```python
import math
print(math.pi)
print(math.e)
```

```text
3.141592653589793
2.718281828459045
```

</div>

<div markdown>
**Java**

```java
System.out.println(Math.PI);
System.out.println(Math.E);
```

```text
3.141592653589793
2.718281828459045
```

</div>

</div>

## 4. Ten dice throws with a seed

Python's `random.randint(1, 6)` includes both ends. Java makes a **random-number object** with `new java.util.Random(16)` (16 is the seed) and asks it for `nextInt(6)`, a whole number from 0 up to, not including, 6, like `randrange(6)`; adding 1 gives 1 to 6.

<div class="grid" markdown>

<div markdown>
**Python**

```python
import random
random.seed(16)
for i in range(10):
    print(random.randint(1, 6), end=" ")
```

```text
3 4 4 3 4 2 4 1 4 6
```

</div>

<div markdown>
**Java**

```java
java.util.Random r = new java.util.Random(16);
for (int i = 0; i < 10; i++) {
    System.out.print((r.nextInt(6) + 1) + " ");
}
```

```text
4 5 4 5 2 5 6 3 5 6 
```

</div>

</div>

Both give ten throws from 1 to 6, and both repeat them in every run because of the seed; but the two lists differ, because each language has its own pseudo-random formula. A seed repeats numbers only in the same language (and the same version).

## 5. The mean of the week

Python has the module `statistics`. Java's library has no such module for a list of numbers: the programmer adds them in a loop and divides, as Chapter 13 did without the module.

<div class="grid" markdown>

<div markdown>
**Python**

```python
import statistics
sales = [12, 7, 15, 9, 15, 4, 11]
print(statistics.mean(sales))
```

```text
10.428571428571429
```

</div>

<div markdown>
**Java**

```java
int[] sales = {12, 7, 15, 9, 15, 4, 11};
int total = 0;
for (int s : sales) {
    total = total + s;
}
System.out.println((double) total / sales.length);
```

```text
10.428571428571429
```

</div>

</div>

`(double) total` turns the int total into a double first; without it, Java would divide two ints and drop the fraction, giving 10, like Python's `//`.

## And C?

A C program asks for ready-made functions with a line at the top, `#include <math.h>`, which tells the compiler the names and types of the functions of the maths library: `sqrt()`, `pow()`, `ceil()`, `floor()`, `fabs()`, `sin()`, `cos()` and `tan()` have the same names as in Python's `math`, and all give a `double`. C has no `pi` in its standard; many compilers give `M_PI`. Random numbers come from `rand()` in `stdlib.h`, a whole number from 0 to a large maximum; `rand() % 6 + 1` makes a dice throw, and `srand(16)` sets the seed. C has no module for the mean, median or mode: the programmer writes them.

So the three languages give the same idea three ways: Python's modules, imported by name; Java's classes in packages; C's libraries, described to the compiler by header files.

---

*Every program on this page was run: Python 3.12.7 and Java 21.0.13.1 (compiled with javac). C is described in words (no C compiler was used).*
