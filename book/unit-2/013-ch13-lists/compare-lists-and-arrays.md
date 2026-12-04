# Compare: lists in Python, arrays in Java and C

*Chapter 13 · Compare (further study). How three languages keep a row of values: whether it can grow, whether its items may differ in type, and how positions work. Each program was really run.*

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

You do not need Java or C for the exam. Section 13.1 says in words that a Java or C array has a fixed size and one type; this page shows it running. The ideas of the chapter (positions from 0, a second name that is not a copy, sorting in place) are in Java too.

</div>

| Feature | Python list | Java array | Java `ArrayList` | C array |
|---|---|---|---|---|
| Size | grows and shrinks | fixed | grows and shrinks | fixed |
| Types of items | any, mixed | one | one | one |
| Positions | from 0; also from −1 backward | from 0 only | from 0 only | from 0 only |
| A position not there | `IndexError` | `ArrayIndexOutOfBoundsException` | `IndexOutOfBoundsException` | not checked |
| Length | `len(L)` | `a.length` | `a.size()` | not stored |
| Copy | `L[:]`, `list(L)`, `L.copy()` | `a.clone()` | `new ArrayList<>(a)` | copy each item |

## 1. Making a list and an array

Python writes a list in square brackets. A Java **array** names the type of its items (`String[]`, an array of strings) and is written in braces; its length is `length`, without brackets.

<div class="grid" markdown>

<div markdown>
**Python**

```python
cart = ["T-shirt", "Jeans", "Cap"]
print(cart, len(cart))
```

```text
['T-shirt', 'Jeans', 'Cap'] 3
```

</div>

<div markdown>
**Java**

```java
String[] cart = {"T-shirt", "Jeans", "Cap"};
System.out.println(java.util.Arrays.toString(cart) + " " + cart.length);
```

```text
[T-shirt, Jeans, Cap] 3
```

</div>

</div>

Java cannot print an array directly: `Arrays.toString()` makes a string of it.

## 2. One type for every item

A Python list may mix types. Every item of a Java array has the type the array was made with; anything else is refused by the compiler, before the program runs.

<div class="grid" markdown>

<div markdown>
**Python**

```python
row = ["Riya", 78, 91]
print(row)
```

```text
['Riya', 78, 91]
```

</div>

<div markdown>
**Java**

```java
int[] marks = {78, 91};
marks[0] = "Riya";
```

```text
compile error: incompatible types:
  String cannot be converted to int
```

</div>

</div>

Java keeps a mixed row in a **class** of its own (object-oriented programming, not in this course); Python keeps it in a list.

## 3. A fixed size

A Python list grows when an item is appended. A Java array has the size it was made with: there is no position 3 in an array of 3, and nothing can be added.

<div class="grid" markdown>

<div markdown>
**Python**

```python
cart = ["T-shirt", "Jeans", "Cap"]
cart.append("Belt")
print(cart, len(cart))
```

```text
['T-shirt', 'Jeans', 'Cap', 'Belt'] 4
```

</div>

<div markdown>
**Java**

```java
String[] cart = {"T-shirt", "Jeans", "Cap"};
cart[3] = "Belt";
```

```text
run-time error: ArrayIndexOutOfBoundsException
```

</div>

</div>

To "add" to a Java array, a new, longer array is made and every item copied into it.

## 4. Java's ArrayList: a list that grows

For a row that must grow and shrink, Java has the class `ArrayList`. Its methods do the work of Python's list methods under other names: `add()` for `append()`, `remove()` (by value too), `size()` for `len()`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
cart = ["T-shirt", "Jeans", "Cap"]
cart.append("Belt")
cart.remove("Jeans")
print(cart, len(cart))
```

```text
['T-shirt', 'Cap', 'Belt'] 3
```

</div>

<div markdown>
**Java**

```java
java.util.ArrayList<String> cart = new java.util.ArrayList<>(java.util.List.of("T-shirt", "Jeans", "Cap"));
cart.add("Belt");
cart.remove("Jeans");
System.out.println(cart + " " + cart.size());
```

```text
[T-shirt, Cap, Belt] 3
```

</div>

</div>

An `ArrayList` still holds one type, written in the angle brackets: `<String>`.

## 5. No negative positions in Java

Python's `cart[-1]` is the last item. Java has no backward positions: the last item is at `length - 1`, and −1 stops the program.

<div class="grid" markdown>

<div markdown>
**Python**

```python
cart = ["T-shirt", "Jeans", "Cap"]
print(cart[-1])
print(cart[len(cart) - 1])
```

```text
Cap
Cap
```

</div>

<div markdown>
**Java**

```java
String[] cart = {"T-shirt", "Jeans", "Cap"};
System.out.println(cart[cart.length - 1]);
System.out.println(cart[-1]);
```

```text
Cap
run-time error: ArrayIndexOutOfBoundsException
```

</div>

</div>

## 6. Two names for one array

As in Python (section 13.4), assigning an array to a second name makes no copy: both names refer to one array. Java copies an array with `clone()`, as Python copies a list with `[:]`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
a = [1, 2]
b = a
b[0] = 9
c = a[:]
c[1] = 5
print(a[0], a[1])
```

```text
9 2
```

</div>

<div markdown>
**Java**

```java
int[] a = {1, 2};
int[] b = a;
b[0] = 9;
int[] c = a.clone();
c[1] = 5;
System.out.println(a[0] + " " + a[1]);
```

```text
9 2
```

</div>

</div>

The idea of section 13.4 is not special to Python.

## 7. Sorting in place

Python's `sort()` sorts the list itself; Java's `Arrays.sort()` sorts the array itself.

<div class="grid" markdown>

<div markdown>
**Python**

```python
nums = [12, 7, 15, 9]
nums.sort()
print(nums)
```

```text
[7, 9, 12, 15]
```

</div>

<div markdown>
**Java**

```java
int[] nums = {12, 7, 15, 9};
java.util.Arrays.sort(nums);
System.out.println(java.util.Arrays.toString(nums));
```

```text
[7, 9, 12, 15]
```

</div>

</div>

## And C?

A C array is a row of places in memory, all of one type, its size fixed when it is made: `int sales[7];` keeps seven whole numbers side by side. C does not store the length with the array, so a program must keep it in a separate variable, and C does **not** check positions: `sales[7] = 5;` writes into the memory just after the array, which belongs to something else. Mistakes of this kind have caused many security problems in real programs. Python and Java check every position, which costs a little time and saves a great deal of trouble.

A Python list is built on the same idea as a C array of **references** (the "Sometimes asked" box of the [13.4 page](more-13-4-names-and-copies.md)): a row of arrows, each to a value of any type, which Python makes larger whenever the list grows.

---

*Every program on this page was run: Python 3.12.7 and Java 21.0.13.1 (compiled with javac). C is described in words (no C compiler was used).*
