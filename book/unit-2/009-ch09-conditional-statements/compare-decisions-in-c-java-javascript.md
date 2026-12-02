# Compare: decisions in Python, C, Java and JavaScript

*Chapter 9 · Compare. The book says in words where Python's `if` differs from other languages; here is the code, each program really run.*

You do not need Java or JavaScript for the exam. The differences below are the places where a habit from one language gives a wrong answer in another. C writes decisions exactly as Java does in sections 1 to 6.

## 1. Blocks: indentation or curly brackets

Python marks a block by its indentation, after a colon. C, Java and JavaScript put the condition in round brackets `( )` and the block in curly brackets `{ }`; their spaces are only for people. A semicolon ends each statement.

<div class="grid" markdown>

<div markdown>
**Python**

```python
bill = 1250
delivery = 49
if bill > 999:
    delivery = 0
print(bill + delivery)
```

```text
1250
```
</div>

<div markdown>
**Java**

```java
int bill = 1250;
int delivery = 49;
if (bill > 999) {
    delivery = 0;
}
System.out.println(bill + delivery);
```

```text
1250
```
</div>

<div markdown>
**JavaScript**

```javascript
let bill = 1250;
let delivery = 49;
if (bill > 999) {
    delivery = 0;
}
console.log(bill + delivery);
```

```text
1250
```
</div>

</div>

## 2. elif and else if

Python joins `else` and `if` into one word, `elif`. The other three languages write `else if`, which is an `if` inside the `else`: the same chain.

<div class="grid" markdown>

<div markdown>
**Python**

```python
per = 80
if per >= 90:
    print("A")
elif per >= 75:
    print("B")
else:
    print("C")
```

```text
B
```
</div>

<div markdown>
**Java**

```java
int per = 80;
if (per >= 90) {
    System.out.println("A");
} else if (per >= 75) {
    System.out.println("B");
} else {
    System.out.println("C");
}
```

```text
B
```
</div>

<div markdown>
**JavaScript**

```javascript
let per = 80;
if (per >= 90) {
    console.log("A");
} else if (per >= 75) {
    console.log("B");
} else {
    console.log("C");
}
```

```text
B
```
</div>

</div>

## 3. The conditional expression

Python writes `a if condition else b`; C, Java and JavaScript write `condition ? a : b` (the "ternary operator").

<div class="grid" markdown>

<div markdown>
**Python**

```python
n = 7
print("even" if n % 2 == 0 else "odd")
```

```text
odd
```
</div>

<div markdown>
**Java**

```java
int n = 7;
System.out.println(n % 2 == 0 ? "even" : "odd");
```

```text
odd
```
</div>

<div markdown>
**JavaScript**

```javascript
let n = 7;
console.log(n % 2 == 0 ? "even" : "odd");
```

```text
odd
```
</div>

</div>

## 4. One value, many cases: match and switch

Java and JavaScript have `switch`; Python 3.10 added `match` (see the [Beyond page](beyond-match-and-conditional-expression.md)). In C, Java and JavaScript every case needs a `break`, or the program **falls through** into the next case; Python's `match` never falls through.

<div class="grid" markdown>

<div markdown>
**Python**

```python
choice = 2
match choice:
    case 1:
        print("Add")
    case 2:
        print("Subtract")
    case _:
        print("Not on the menu")
```

```text
Subtract
```
</div>

<div markdown>
**Java**

```java
int choice = 2;
switch (choice) {
    case 1: System.out.println("Add"); break;
    case 2: System.out.println("Subtract"); break;
    default: System.out.println("Not on the menu");
}
```

```text
Subtract
```
</div>

<div markdown>
**JavaScript**

```javascript
let choice = 2;
switch (choice) {
    case 1: console.log("Add"); break;
    case 2: console.log("Subtract"); break;
    default: console.log("Not on the menu");
}
```

```text
Subtract
```
</div>

</div>

## 5. A forgotten break

The same `switch` with the `break` of case 2 left out: Java and JavaScript go on into the next case and print two lines. Python's `match` has nothing to forget.

<div class="grid" markdown>

<div markdown>
**Python**

```python
choice = 2
match choice:
    case 2:
        print("Subtract")
    case _:
        print("Not on the menu")
```

```text
Subtract
```
</div>

<div markdown>
**Java**

```java
int choice = 2;
switch (choice) {
    case 2: System.out.println("Subtract");
    default: System.out.println("Not on the menu");
}
```

```text
Subtract
Not on the menu
```
</div>

<div markdown>
**JavaScript**

```javascript
let choice = 2;
switch (choice) {
    case 2: console.log("Subtract");
    default: console.log("Not on the menu");
}
```

```text
Subtract
Not on the menu
```
</div>

</div>

## 6. The dangling else

Without curly brackets, C, Java and JavaScript give an `else` to the **nearest** `if`, whatever the spaces say. The Java and JavaScript programs below are spaced as if the `else` answered "is a positive?", but it answers "is b positive?". In Python the spaces decide, so the program means what it shows.

<div class="grid" markdown>

<div markdown>
**Python**

```python
a, b = 5, -1
if a > 0:
    if b > 0:
        print("both")
else:
    print("a is not positive")
```

```text
(nothing is printed)
```
</div>

<div markdown>
**Java**

```java
int a = 5, b = -1;
if (a > 0)
    if (b > 0)
        System.out.println("both");
else
    System.out.println("a is not positive");
```

```text
a is not positive
```
</div>

<div markdown>
**JavaScript**

```javascript
let a = 5, b = -1;
if (a > 0)
    if (b > 0)
        console.log("both");
else
    console.log("a is not positive");
```

```text
a is not positive
```
</div>

</div>

## 7. Which values count as true?

Java allows only `true` or `false` after `if`: `if (0)` does not compile. JavaScript, like Python, accepts any value, but its rules differ: an **empty list** `[]` counts as **true** in JavaScript and as false in Python.

<div class="grid" markdown>

<div markdown>
**Python**

```python
if []:
    print("true")
else:
    print("false")
```

```text
false
```
</div>

<div markdown>
**Java**

```java
if (0) {
    System.out.println("true");
}
```

```text
compile error: incompatible types:
  int cannot be converted to boolean
```
</div>

<div markdown>
**JavaScript**

```javascript
if ([]) {
    console.log("true");
} else {
    console.log("false");
}
```

```text
true
```
</div>

</div>

## 8. if (x = 5): an assignment as the condition

In C and JavaScript, `if (x = 5)` is legal: it **puts** 5 into `x`, and 5 counts as true, so the block always runs. It is one of the most famous bugs in C. Java refuses it when `x` is an `int`, and Python refuses it before the program starts (section 9.7).

<div class="grid" markdown>

<div markdown>
**Python**

```python
x = 3
if x = 5:
    print("five")
```

```text
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```
</div>

<div markdown>
**JavaScript (and C)**

```javascript
let x = 3;
if (x = 5) {
    console.log("five, and x is now " + x);
}
```

```text
five, and x is now 5
```
</div>

</div>

---

*Every program on this page was run: Python 3.12.7, Java 21.0.13.1 (compiled with javac), and Node.js 26.13.1. C is described in words: its decisions are written as in Java.*
