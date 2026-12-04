# Compare: strings in Python, Java and C

*Chapter 12 · Compare (further study). How three languages store a string, reach its characters, and whether they let it change. Each program was really run.*

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

You do not need Java or C for the exam. This page shows that the ideas of Chapter 12 (positions from 0, a string that cannot change, a part cut out by a start and a stop) are not special to Python: Java has them too, with other names. C is different, and shows why the rules exist.

</div>

| Feature | Python | Java | C |
|---|---|---|---|
| One character | a string of length 1 | a `char` | a `char` |
| Positions | from 0; also backward from −1 | from 0 only | from 0 only |
| A position not there | `IndexError` | `StringIndexOutOfBoundsException` | not checked |
| Can a character be changed? | no: immutable | no: immutable | yes |
| A part of a string | slice `s[a:b:c]` | `substring(a, b)` | no operator: copy the characters |
| Same characters? | `==` | `equals()` | `strcmp()` |

## 1. The length and one character

Both languages count positions from 0. Python writes the position in square brackets; Java calls a method, `charAt()`. Java's length is a method too, `length()`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
code = "TSH-BLU-M-0499"
print(len(code))
print(code[0], code[8])
```

```text
14
T M
```

</div>

<div markdown>
**Java**

```java
String code = "TSH-BLU-M-0499";
System.out.println(code.length());
System.out.println(code.charAt(0) + " " + code.charAt(8));
```

```text
14
T M
```

</div>

</div>

Java has a separate type for one character, `char`, written in single quotes: `'T'` is a `char`, `"T"` a `String`. Python has no such type: `code[0]` is a string of length 1 (section 12.2).

## 2. The last character: no negative positions in Java

Python's `code[-1]` counts back from the end. Java has no backward positions: the last character is at `length() - 1`, and a negative position stops the program.

<div class="grid" markdown>

<div markdown>
**Python**

```python
code = "TSH-BLU-M-0499"
print(code[-1])
print(code[len(code) - 1])
```

```text
9
9
```

</div>

<div markdown>
**Java**

```java
String code = "TSH-BLU-M-0499";
System.out.println(code.charAt(code.length() - 1));
System.out.println(code.charAt(-1));
```

```text
9
run-time error: StringIndexOutOfBoundsException
```

</div>

</div>

Both languages stop at a position that does not exist: Python with `IndexError`, Java with `StringIndexOutOfBoundsException`. In Java, −1 is simply one of those positions.

## 3. Immutable in both

A Java `String` cannot be changed either. Python refuses when the line runs (`TypeError`); Java refuses before anything runs, because `charAt(0)` gives a value, and a value cannot be given a new value.

<div class="grid" markdown>

<div markdown>
**Python**

```python
code = "TSH"
print("Start")
code[0] = "P"
```

```text
Start
TypeError: 'str' object does not support item assignment
```

</div>

<div markdown>
**Java**

```java
String code = "TSH";
System.out.println("Start");
code.charAt(0) = 'P';
```

```text
compile error: unexpected type
```

</div>

</div>

In both languages the cure is the same (section 12.3): build a new string and tie the name to it.

## 4. A slice: substring(), with the stop left out

Java's `substring(start, stop)` follows the same rule as Python's slice: from `start` up to `stop`, the stop left out, so it gives stop − start characters. Java has no step, and no slice past the end.

<div class="grid" markdown>

<div markdown>
**Python**

```python
code = "TSH-BLU-M-0499"
print(code[4:7])
print(code[10:])
print(code[10:100])
```

```text
BLU
0499
0499
```

</div>

<div markdown>
**Java**

```java
String code = "TSH-BLU-M-0499";
System.out.println(code.substring(4, 7));
System.out.println(code.substring(10));
System.out.println(code.substring(10, 100));
```

```text
BLU
0499
run-time error: StringIndexOutOfBoundsException
```

</div>

</div>

Python's slice cuts what is there (section 12.6); Java's `substring()` stops the program when a number lies beyond the string.

## 5. Joining a number to a string

Python's `+` will not join a string and a number: `str()` must turn the number into text first (section 12.5). Java's `+` turns the number into text by itself.

<div class="grid" markdown>

<div markdown>
**Python**

```python
print("Rs " + str(499))
print("Rs " + 499)
```

```text
Rs 499
TypeError: can only concatenate str (not "int") to str
```

</div>

<div markdown>
**Java**

```java
System.out.println("Rs " + 499);
```

```text
Rs 499
```

</div>

</div>

Python asks you to say what you mean; Java guesses. Neither is wrong, but in Python the mistake is a `TypeError`.

## 6. Are two strings equal? == in Python, equals() in Java

In Python, `==` compares the characters. In Java, `==` between two strings asks whether they are the **same object**, and two strings with the same characters made separately are not; Java compares the characters with `equals()`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
a = "TSH"
b = "".join(["T", "S", "H"])
print(a == b)
```

```text
True
```

</div>

<div markdown>
**Java**

```java
String a = "TSH";
String b = new String("TSH");
System.out.println(a == b);
System.out.println(a.equals(b));
```

```text
false
true
```

</div>

</div>

This is one of the commonest mistakes of students who learn Java after Python. (`join()` makes a new string from parts; it is taught in Chapter 13.)

## 7. The same methods, other names

Java's string methods do the same work under other names: `toUpperCase()` for `upper()`, `indexOf()` for `find()` (−1 when the text is not there), `trim()` for `strip()`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
coupon = " save10"
print(coupon.strip().upper())
print("TSH-BLU".find("BLU"), "TSH-BLU".find("RED"))
```

```text
SAVE10
4 -1
```

</div>

<div markdown>
**Java**

```java
String coupon = " save10";
System.out.println(coupon.trim().toUpperCase());
System.out.println("TSH-BLU".indexOf("BLU") + " " + "TSH-BLU".indexOf("RED"));
```

```text
SAVE10
4 -1
```

</div>

</div>

And as in Python, a Java string method never changes the string: it gives back a new one.

## And C?

C has no string type. A string in C is a **row of characters** in memory (an array of `char`), and its end is marked by a special character with the code 0, written `\0`. The word "TSH" takes four places: `T`, `S`, `H` and `\0`. To find the length, C counts the characters up to the `\0` (`strlen()`), so the length is not stored anywhere.

A C string **can be changed**: `code[0] = 'P';` simply writes a new character into the first place. And C does **not** check positions: writing to a place beyond the end overwrites whatever memory lies there, and a string that has lost its `\0` makes `strlen()` keep counting into memory that is not part of it. Such mistakes have caused many security problems in real programs. This is one reason Python and Java make strings immutable and check every position, even though it costs a little time.

---

*Every program on this page was run: Python 3.12.7 and Java 21.0.13.1 (compiled with javac). C is described in words (no C compiler was used).*
