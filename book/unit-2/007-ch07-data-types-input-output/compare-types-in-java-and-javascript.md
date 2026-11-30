# Compare: types in Python, Java and JavaScript

*Chapter 7 · Compare. Chapter 7 compares Python with other languages in words: Java's fixed types and its 32-bit int, `true` in small letters, `null`. Here the same small programs are run in all three languages, so you can see the difference for yourself. You do not need to learn Java or JavaScript for the exam.*

## 1. Can a name change its type?

In Java you **declare** the type of a name before you use it, and it can hold only that type for ever (static typing, section 6.7). Python and JavaScript tie a name to any value.

<div class="grid" markdown>

<div markdown>
**Python**

```python
sales = 45
sales = "Alice"
print(sales)
```

```text
Alice
```
</div>

<div markdown>
**Java**

```java
int sales = 45;
sales = "Alice";
```

```text
compile error: incompatible types:
  String cannot be converted to int
```
</div>

<div markdown>
**JavaScript**

```javascript
let sales = 45;
sales = "Alice";
console.log(sales);
```

```text
Alice
```
</div>

</div>

Java refuses the program before it runs: the compiler checks the types. Python and JavaScript accept it.

## 2. How big can a whole number be?

A Java `int` is kept in 32 bits. Add 1 to the largest one, and it **overflows**: it rolls over to the most negative number (section 7.3). Python's `int` simply grows. JavaScript keeps every number as a float (64 bits), so above 2⁵³ = 9 007 199 254 740 992 it can no longer tell neighbouring whole numbers apart: adding 1 changes nothing.

<div class="grid" markdown>

<div markdown>
**Python**

```python
big = 2147483647
print(big + 1)
```

```text
2147483648
```
</div>

<div markdown>
**Java**

```java
int big = 2147483647;
System.out.println(big + 1);
```

```text
-2147483648
```
</div>

<div markdown>
**JavaScript**

```javascript
let big = 9007199254740992;
console.log(big + 1);
```

```text
9007199254740992
```
</div>

</div>

C behaves like Java here: an ordinary `int` has a fixed size, and going past its largest value goes wrong.

## 3. Is 0.1 + 0.2 a Python problem?

No. All three languages store a float in the same 64-bit binary form (a world standard, IEEE 754), so all three give the same answer (section 7.3):

<div class="grid" markdown>

<div markdown>
**Python**

```python
print(0.1 + 0.2)
```

```text
0.30000000000000004
```
</div>

<div markdown>
**Java**

```java
System.out.println(0.1 + 0.2);
```

```text
0.30000000000000004
```
</div>

<div markdown>
**JavaScript**

```javascript
console.log(0.1 + 0.2);
```

```text
0.30000000000000004
```
</div>

</div>

## 4. True or true?

Python writes its two Boolean values with capital letters; Java and JavaScript write `true` and `false` in small letters. So `True` in Java or JavaScript is just an unknown name, as `true` is in Python (section 7.4):

<div class="grid" markdown>

<div markdown>
**Python**

```python
ok = True
print(ok)
```

```text
True
```
</div>

<div markdown>
**Java**

```java
boolean ok = True;
```

```text
compile error: cannot find symbol
```
</div>

<div markdown>
**JavaScript**

```javascript
let ok = True;
```

```text
run-time error: ReferenceError: True is not defined
```
</div>

</div>

## 5. A value that is not there

Python has `None`; Java and JavaScript have `null` (and SQL has NULL, Class XII). What happens when you calculate with "no value"?

<div class="grid" markdown>

<div markdown>
**Python**

```python
eve_sales = None
print(eve_sales)
print(eve_sales + 1)
```

```text
None
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```
</div>

<div markdown>
**Java**

```java
Integer eveSales = null;
System.out.println(eveSales);
System.out.println(eveSales + 1);
```

```text
null
run-time error: NullPointerException
```
</div>

<div markdown>
**JavaScript**

```javascript
let eveSales = null;
console.log(eveSales);
console.log(eveSales + 1);
```

```text
null
1
```
</div>

</div>

Python and Java both stop, with an error. JavaScript quietly treats `null` as 0 and prints 1: the kind of silent mistake that made the owner's average wrong in section 7.4.

## 6. Can one letter of a string be changed?

In all three languages a string is **immutable** (section 7.6). The difference is how each one tells you:

<div class="grid" markdown>

<div markdown>
**Python**

```python
name = "Alice"
name[0] = "a"
print(name)
```

```text
TypeError: 'str' object does not support item assignment
```
</div>

<div markdown>
**Java**

```java
String name = "Alice";
name[0] = 'a';
```

```text
compile error: array required, but String found
```
</div>

<div markdown>
**JavaScript**

```javascript
let name = "Alice";
name[0] = "a";
console.log(name);
```

```text
Alice
```
</div>

</div>

Python stops with a clear `TypeError`; Java refuses the program before it runs; JavaScript says nothing and leaves the string unchanged, so the mistake may go unnoticed.

## The six differences in one table

| Question | Python | Java | JavaScript |
|---|---|---|---|
| Can a name change its type? | Yes (dynamic typing) | No: the type is declared | Yes |
| Largest whole number | None: an int grows | 2 147 483 647 for an `int` (then it overflows) | Exact only up to 2⁵³ |
| 0.1 + 0.2 | 0.30000000000000004 | The same | The same |
| The Boolean values | `True`, `False` | `true`, `false` | `true`, `false` |
| "No value" | `None` | `null` | `null` (and `undefined`) |
| Changing a letter of a string | Refused: `TypeError` | Refused before the program runs | Silently ignored |

---

*Every program on this page was run: Python 3.12.0, Java 17.0.15 (compiled with javac), and
Node.js 26.4.0.*
