# Online for 9.1: flow of control

*Chapter 9 · section 9.1. Simple and compound statements, ten programs to sort into the three kinds of flow, and blocks in other languages.*

*The book's picture for this section, larger:*

![The three kinds of flow of control: sequential, conditional and iterative](../../assets/images/ch09/c09-w1-three-flows-v8-2.png){ width="900" }

## Explained: Simple and compound statements

A **simple statement** is complete on one line: it does one thing and the program goes on to the next line. A **compound statement** contains other statements: its first line, the **header**, starts with a keyword and ends with a colon, and the statements of its block are indented under it. Python decides which is which; the table below was made by asking Python's own parser (`ast`) about each line.

**Five simple statements:**

| Statement | What it does |
|---|---|
| `total = price * 2` | gives a value to a name |
| `print("Thank you")` | calls a function (here `print()`) |
| `count += 1` | changes the value of a name |
| `name = input("Name: ")` | reads what is typed and gives it to a name |
| `pass` | does nothing (a place-holder) |

**Five compound statements** (the header line in bold):

**Header `if bill > 999:`**: a compound `if` statement, its block indented under it.

```python
if bill > 999:
    delivery = 0
```

**Header `if n % 2 == 0:`**: a compound `if` statement, its block indented under it.

```python
if n % 2 == 0:
    print("even")
else:
    print("odd")
```

**Header `if per >= 90:`**: a compound `if` statement, its block indented under it.

```python
if per >= 90:
    print("A")
elif per >= 75:
    print("B")
```

**Header `while n > 0:`**: a compound `while` statement, its block indented under it.

```python
while n > 0:
    n = n - 1
```

**Header `for i in range(3):`**: a compound `for` statement, its block indented under it.

```python
for i in range(3):
    print(i)
```

Every header ends with a colon, and the block under it is indented: that is how Python knows where a compound statement ends (section 9.2). `else:` and `elif …:` are headers too, but they are parts of the `if` statement above them, not statements of their own.

## Practice: Sequence, selection or repetition?

For each program, say which kind of flow it shows (Table 9.1 of the book). A program with a loop is repetition, even if it also has an `if`; but none of these ten mixes them. The answers were decided by Python's parser, not by hand.

**1.**

```python
price = 450
qty = 3
print(price * qty)
```

**2.**

```python
age = int(input("Age: "))
if age >= 18:
    print("Adult")
```

**3.**

```python
for i in range(5):
    print(i)
```

**4.**

```python
a = 5
b = 7
a, b = b, a
print(a, b)
```

**5.**

```python
n = int(input("n: "))
if n % 2 == 0:
    print("even")
else:
    print("odd")
```

**6.**

```python
n = 10
while n > 0:
    n = n - 3
print(n)
```

**7.**

```python
c = float(input("Celsius: "))
print(c * 9 / 5 + 32)
```

**8.**

```python
bill = 1500
if bill > 999:
    print("Free delivery")
print("Bill:", bill)
```

**9.**

```python
total = 0
for price in [450, 1200, 799]:
    total = total + price
print(total)
```

**10.**

```python
name = input("Name: ")
print("Hello,", name)
```

??? note "Answers"

    | Program | Kind of flow | Why |
    |:-:|---|---|
    | 1 | Sequence | every line runs once, top to bottom |
    | 2 | Selection | an `if` decides which lines run |
    | 3 | Repetition | a loop runs its block again and again (Chapter 10) |
    | 4 | Sequence | every line runs once, top to bottom |
    | 5 | Selection | an `if` decides which lines run |
    | 6 | Repetition | a loop runs its block again and again (Chapter 10) |
    | 7 | Sequence | every line runs once, top to bottom |
    | 8 | Selection | an `if` decides which lines run |
    | 9 | Repetition | a loop runs its block again and again (Chapter 10) |
    | 10 | Sequence | every line runs once, top to bottom |

## Compare: Blocks in other languages

The same `if` in Python and in three other languages. C, Java and JavaScript put the condition in round brackets `( )` and the block in curly brackets `{ }`; their spaces are only for people, and a semicolon ends each statement. Python needs the colon and the indentation, and nothing else.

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

**C** writes the `if` exactly as Java does; only the lines around it differ (a C program starts in `main`, and prints with `printf`). The C program below is shown, not run: the computer that made this page has no C compiler. Its `if` lines are the Java lines, word for word.

```c
#include <stdio.h>

int main(void) {
    int bill = 1250;
    int delivery = 49;
    if (bill > 999) {
        delivery = 0;
    }
    printf("%d\n", bill + delivery);
    return 0;
}
```

More differences (`elif` and `else if`, the dangling `else`, `switch`) are on the [Compare page](compare-decisions-in-c-java-javascript.md).

---

*Every output on this page was made by running Python 3.12.0.*
