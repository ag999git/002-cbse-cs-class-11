# Compare: errors in Python, Java and C

*Chapter 11 · Compare (further study). Which mistakes each language finds before the program runs, and which only when the line runs. Each program was really run.*

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

You do not need Java or C for the exam. This page answers a question that section 11.2 leaves open: *if Python checks the whole program before it runs, why does it not find a misspelt name?* Because Python checks only the **grammar** before it runs. Java and C also check every **name** and every **type** before they run, so more mistakes are compile-time errors there.

</div>

| Mistake | Python | Java | C |
|---|---|---|---|
| Grammar (a missing bracket, `:` or `;`) | before it runs | before it runs | before it runs |
| A name never given a value | when the line runs | before it runs | before it runs |
| A value of the wrong type | when the line runs | before it runs | before it runs (mostly) |
| Dividing by zero | when the line runs | when the line runs | not checked (see below) |
| A position that does not exist | when the line runs | when the line runs | not checked (see below) |
| A logical error | never | never | never |

## 1. A syntax error: found before anything runs, in both

A missing bracket in Python and a missing semicolon in Java are both found before the first line runs. Neither program prints "Start".

<div class="grid" markdown>

<div markdown>
**Python**

```python
print("Start")
print("End"
```

```text
SyntaxError: '(' was never closed
```

</div>

<div markdown>
**Java**

```java
System.out.println("Start");
System.out.println("End")
```

```text
compile error: ';' expected
```

</div>

</div>

Java's word for "before it runs" is **compile time**: the Java compiler (`javac`) reads the whole program and turns it into code the computer runs. Python also reads the whole program first (section 11.2), so its syntax errors are compile-time errors too.

## 2. A misspelt name in a branch that does not run

Here the two languages part ways. With marks 45, Python never reaches line 5, so it never notices that `prnt` is not a name: the program runs and prints "Pass". Java checks every name when it compiles, so the same mistake stops the program before it starts.

<div class="grid" markdown>

<div markdown>
**Python**

```python
marks = 45
if marks >= 33:
    print("Pass")
else:
    prnt("Fail")
```

```text
Pass
```

</div>

<div markdown>
**Java**

```java
int marks = 45;
if (marks >= 33) {
    System.out.println("Pass");
} else {
    System.out.printn("Fail");
}
```

```text
compile error: cannot find symbol
```

</div>

</div>

This is why section 11.5 says: test every branch. In Python a mistake in a branch that has not run is a hidden `NameError`, waiting for the input that reaches it.

## 3. A type mistake: a string where a number is needed

Python runs line 1 and line 2, then stops at line 3 with a `TypeError` (a run-time error). Java knows when it compiles that `age` is a `String`, so it refuses `age - 1` before anything is printed.

<div class="grid" markdown>

<div markdown>
**Python**

```python
age = "15"
print("Start")
print(age - 1)
```

```text
Start
TypeError: unsupported operand type(s) for -: 'str' and 'int'
```

</div>

<div markdown>
**Java**

```java
String age = "15";
System.out.println("Start");
System.out.println(age - 1);
```

```text
compile error: bad operand types for binary operator '-'
```

</div>

</div>

Java is **statically typed**: every variable has a type, written in the program (`String age`), and the compiler checks every use. Python is **dynamically typed** (section 6.7): the type belongs to the value, and is checked only when the line runs.

## 4. A name tied to a value of another type

In Python this is not an error at all: `x` is tied first to an `int`, then to a `str` (section 6.7). In Java a variable declared `int` can hold only whole numbers.

<div class="grid" markdown>

<div markdown>
**Python**

```python
x = 5
x = "five"
print(x)
```

```text
five
```

</div>

<div markdown>
**Java**

```java
int x = 5;
x = "five";
System.out.println(x);
```

```text
compile error: incompatible types:
  String cannot be converted to int
```

</div>

</div>

The freedom is useful, and it is also why some Python mistakes appear only when a line runs.

## 5. Division by zero: a run-time error in both

No compiler can know what a user will type, so both languages find this only when the line runs. Both print the first line and then stop.

<div class="grid" markdown>

<div markdown>
**Python**

```python
a = 10
b = 0
print("Start")
print(a // b)
```

```text
Start
ZeroDivisionError: integer division or modulo by zero
```

</div>

<div markdown>
**Java**

```java
int a = 10;
int b = 0;
System.out.println("Start");
System.out.println(a / b);
```

```text
Start
run-time error: ArithmeticException
```

</div>

</div>

Java calls a run-time error an **exception**; Python uses the same word (`ZeroDivisionError` is an exception, section 11.3).

## 6. A position that does not exist: a run-time error in both

A list (in Java, an array) of three items has no position 3. Both languages check every position when the line runs.

<div class="grid" markdown>

<div markdown>
**Python**

```python
sizes = ["S", "M", "L"]
print(sizes[3])
```

```text
IndexError: list index out of range
```

</div>

<div markdown>
**Java**

```java
String[] sizes = {"S", "M", "L"};
System.out.println(sizes[3]);
```

```text
run-time error: ArrayIndexOutOfBoundsException
```

</div>

</div>

## 7. A logical error: no language finds it

The average of 40 and 50 is 45. Both programs divide before they add (`/` before `+`, in both languages) and print 65 without a word of complaint. (Java prints `65`, not `65.0`: dividing two `int` values in Java gives an `int`, as Python's `//` does.)

<div class="grid" markdown>

<div markdown>
**Python**

```python
a = 40
b = 50
print(a + b / 2)
```

```text
65.0
```

</div>

<div markdown>
**Java**

```java
int a = 40;
int b = 50;
System.out.println(a + b / 2);
```

```text
65
```

</div>

</div>

A compiler checks that a program is *allowed*; only the person who wrote it knows what it is *meant* to do. Logical errors are found by testing with values whose answers you know (section 11.7), in every language.

## And C?

C is compiled, like Java: its compiler checks the grammar, every name and (mostly) every type before the program runs, so the mistakes of examples 1 to 4 stop a C program at compile time too.

At run time C checks much less. It does **not** check positions: reading position 3 of a three-item array may print whatever happens to be in the memory beyond it, or crash the program. Dividing a whole number by zero usually crashes it without a clear message. The C standard calls both **undefined behaviour**: anything may happen. This is one reason Python and Java check every position and every division, even though it costs a little time.

---

*Every program on this page was run: Python 3.12.7 and Java 21.0.13.1 (compiled with javac). C is described in words (no C compiler was used).*
