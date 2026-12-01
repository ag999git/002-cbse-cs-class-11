# Compare: operators in Python, Java and JavaScript

*Chapter 8 · Compare. The book says in words where Python's operators differ from other languages; here is the code, each program really run.*

Why compare? Many of you will meet Java or JavaScript later, and the differences below are exactly the places where a habit from one language gives a wrong answer in another.

## Dividing two whole numbers

In Python, `/` always gives the exact answer and `//` the floor. In Java, `/` between two `int`s **drops the fraction**: `7 / 2` is 3, and you write `7.0 / 2` for 3.5. JavaScript has only one kind of number, so `7 / 2` is 3.5.

<div class="grid" markdown>

<div markdown>
**Python**

```python
print(7 / 2)
print(7 // 2)
```

```text
3.5
3
```
</div>

<div markdown>
**Java**

```java
System.out.println(7 / 2);
System.out.println(7.0 / 2);
```

```text
3
3.5
```
</div>

<div markdown>
**JavaScript**

```javascript
console.log(7 / 2);
console.log(Math.floor(7 / 2));
```

```text
3.5
3
```
</div>

</div>

## Negative numbers: down, or towards 0?

Python's `//` always goes **down**, and its `%` follows: `-7 // 2` is −4 and `-7 % 2` is 1. Java and JavaScript cut **towards 0**: −3, and the remainder −1. Python's `int(-7 / 2)` cuts towards 0 too (section 8.2).

<div class="grid" markdown>

<div markdown>
**Python**

```python
print(-7 // 2, -7 % 2)
print(int(-7 / 2))
```

```text
-4 1
-3
```
</div>

<div markdown>
**Java**

```java
System.out.println(-7 / 2);
System.out.println(-7 % 2);
```

```text
-3
-1
```
</div>

<div markdown>
**JavaScript**

```javascript
console.log(Math.trunc(-7 / 2));
console.log(-7 % 2);
```

```text
-3
-1
```
</div>

</div>

## Power, and the ^ trap

Python and JavaScript write a power as `**`; Java has no power operator and uses `Math.pow()`, which gives a double. In **all three**, `^` is XOR, not power: `2 ^ 3` is 1.

<div class="grid" markdown>

<div markdown>
**Python**

```python
print(2 ** 10)
print(2 ^ 3)
```

```text
1024
1
```
</div>

<div markdown>
**Java**

```java
System.out.println(Math.pow(2, 10));
System.out.println(2 ^ 3);
```

```text
1024.0
1
```
</div>

<div markdown>
**JavaScript**

```javascript
console.log(2 ** 10);
console.log(2 ^ 3);
```

```text
1024
1
```
</div>

</div>

## Adding 1: x++ or x += 1

Java and JavaScript have `++`, which adds 1. Python has no `++`: `x++` is a `SyntaxError`; write `x += 1`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
x = 5
x += 1
print(x)
```

```text
6
```
</div>

<div markdown>
**Java**

```java
int x = 5;
x++;
System.out.println(x);
```

```text
6
```
</div>

<div markdown>
**JavaScript**

```javascript
let x = 5;
x++;
console.log(x);
```

```text
6
```
</div>

</div>

## and, or, not, and what they give back

Java and JavaScript write `&&`, `||` and `!`. Java allows them only on `true` and `false`, so `0 || 5` does not even compile. JavaScript, like Python, gives back the operand that decided the answer: `0 || 5` is 5, as `0 or 5` is 5 in Python.

<div class="grid" markdown>

<div markdown>
**Python**

```python
print(0 or 5)
print(not 0)
```

```text
5
True
```
</div>

<div markdown>
**Java**

```java
boolean member = false;
System.out.println(1500 > 999 && member);
```

```text
false
```
</div>

<div markdown>
**JavaScript**

```javascript
console.log(0 || 5);
console.log(!0);
```

```text
5
true
```
</div>

</div>

## Equal values: == and ===

Python's `==` compares values and never converts text to a number: `"5" == 5` is `False`. JavaScript's `==` converts first, so `"5" == 5` is `true`; its `===` does not convert. In Java, `==` between two strings asks whether they are one object, like Python's `is`; values are compared with `.equals()`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
print("5" == 5)
print("5" == "5")
```

```text
False
True
```
</div>

<div markdown>
**Java**

```java
String a = "Alice";
String b = new String("Alice");
System.out.println(a == b);
System.out.println(a.equals(b));
```

```text
false
true
```
</div>

<div markdown>
**JavaScript**

```javascript
console.log("5" == 5);
console.log("5" === 5);
```

```text
true
false
```
</div>

</div>

---

*Every program on this page was run: Python 3.12.0, Java 17.0.15 (compiled with javac), and Node.js 26.4.0.*
