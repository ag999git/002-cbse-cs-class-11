# Compare: tuples in Python, records in Java, structs in C

*Chapter 14 · Compare (further study). How three languages keep a fixed group of values about one thing: by position or by name, with any types or fixed ones, and what happens when a program tries to change it. Each program was really run.*

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

You do not need Java or C for the exam. Section 14.10 says in words that Java has the record and C the struct; this page shows them. The ideas of the chapter (a record that cannot change, a new record instead of a changed one, two answers at once) are in Java too.

</div>

| Feature | Python tuple | Java record | C struct |
|---|---|---|---|
| Declared first | no | yes: the name and type of each field | yes: the name and type of each field |
| A field is read by | its position: `order[4]` | its name: `o.price()` | its name: `o.price` |
| Types of the fields | any, decided by the values | fixed in the declaration | fixed in the declaration |
| Can a field change? | no | no | yes |
| A wrong change is found | when the line runs | when the program is compiled | not a mistake: allowed |

## 1. Making a record

Python keeps a placed order as a tuple: five values in brackets. Java first **declares** a `record`: its name, and the name and type of every field. Then it makes one record with `new`, giving the values in the same order.

<div class="grid" markdown>

<div markdown>
**Python**

```python
order = ("ORD-1027", "T-shirt", "M", 2, 499)
print(order)
```

```text
('ORD-1027', 'T-shirt', 'M', 2, 499)
```

</div>

<div markdown>
**Java**

```java
record Order(String code, String item, String size, int qty, int price) {}
Order o = new Order("ORD-1027", "T-shirt", "M", 2, 499);
System.out.println(o);
```

```text
Order[code=ORD-1027, item=T-shirt, size=M, qty=2, price=499]
```

</div>

</div>

Java prints each field with its name; Python prints only the values, in order.

## 2. Reading a field

A tuple's field is read by its **position**; a record's by its **name**, written as a call with brackets.

<div class="grid" markdown>

<div markdown>
**Python**

```python
order = ("ORD-1027", "T-shirt", "M", 2, 499)
print(order[4])
print(order[3] * order[4])
```

```text
499
998
```

</div>

<div markdown>
**Java**

```java
record Order(String code, String item, String size, int qty, int price) {}
Order o = new Order("ORD-1027", "T-shirt", "M", 2, 499);
System.out.println(o.price());
System.out.println(o.qty() * o.price());
```

```text
499
998
```

</div>

</div>

`o.price()` says what it reads; `order[4]` needs the reader to remember that position 4 is the price.

## 3. No change, in both

Neither can be changed after it is made. Python stops the program when the line runs; Java refuses the line before the program can run at all, when it is compiled.

<div class="grid" markdown>

<div markdown>
**Python**

```python
order = ("ORD-1027", "T-shirt", "M", 2, 499)
order[4] = 399
```

```text
TypeError: 'tuple' object does not support item assignment
```

</div>

<div markdown>
**Java**

```java
record Order(String code, String item, String size, int qty, int price) {}
Order o = new Order("ORD-1027", "T-shirt", "M", 2, 499);
o.price = 399;
```

```text
compile error: cannot assign a value to final variable price
```

</div>

</div>

Java's fields are `final`: given a value once, when the record is made.

## 4. A "changed" record is a new one

To "change" the price, both make a **new** record with the new value, as section 14.4 does for a tuple.

<div class="grid" markdown>

<div markdown>
**Python**

```python
order = ("ORD-1027", "T-shirt", "M", 2, 499)
order = order[:4] + (399,)
print(order)
```

```text
('ORD-1027', 'T-shirt', 'M', 2, 399)
```

</div>

<div markdown>
**Java**

```java
record Order(String code, String item, String size, int qty, int price) {}
Order o = new Order("ORD-1027", "T-shirt", "M", 2, 499);
o = new Order(o.code(), o.item(), o.size(), o.qty(), 399);
System.out.println(o);
```

```text
Order[code=ORD-1027, item=T-shirt, size=M, qty=2, price=399]
```

</div>

</div>

## 5. Types fixed in advance

A tuple's items may be of any type, so a quantity typed as the word "two" is accepted, and the mistake shows only later. A record's fields have types declared in advance, and the compiler refuses the wrong one.

<div class="grid" markdown>

<div markdown>
**Python**

```python
order = ("ORD-1027", "T-shirt", "M", "two", 499)
print(order[3] * order[4])
```

```text
twotwotwotwotwotwotwotwo … (499 times)
```

</div>

<div markdown>
**Java**

```java
record Order(String code, String item, String size, int qty, int price) {}
Order o = new Order("ORD-1027", "T-shirt", "M", "two", 499);
```

```text
compile error: incompatible types:
  String cannot be converted to int
```

</div>

</div>

Python did not stop: `"two" * 499` repeats the string 499 times (only its start is shown here). A wrong bill, and no error.

## 6. Equal records

Two tuples with the same items are equal; so are two Java records with the same fields (`equals()` is Java's `==` for values like these).

<div class="grid" markdown>

<div markdown>
**Python**

```python
order = ("ORD-1027", "T-shirt", "M", 2, 499)
other = ("ORD-1027", "T-shirt", "M", 2, 499)
print(order == other)
```

```text
True
```

</div>

<div markdown>
**Java**

```java
record Order(String code, String item, String size, int qty, int price) {}
Order o = new Order("ORD-1027", "T-shirt", "M", 2, 499);
Order other = new Order("ORD-1027", "T-shirt", "M", 2, 499);
System.out.println(o.equals(other));
```

```text
true
```

</div>

</div>

## 7. Two answers at once

Python's `divmod()` gives back a tuple, unpacked into two names in one line (section 14.6). Java has no tuple assignment: each answer is worked out on its own line.

<div class="grid" markdown>

<div markdown>
**Python**

```python
boxes, left = divmod(29, 6)
print(boxes, left)
```

```text
4 5
```

</div>

<div markdown>
**Java**

```java
int boxes = 29 / 6;
int left = 29 % 6;
System.out.println(boxes + " " + left);
```

```text
4 5
```

</div>

</div>

Java's `/` between two whole numbers gives a whole number, like Python's `//`.

## And C?

C keeps such a group in a **struct**: `struct order { char code[9]; int qty; int price; };` declares the fields, each with its type, and `struct order o = {"ORD-1027", 2, 499};` makes one. A field is read by its name, `o.price`, as in Java. But a C struct **can** change: `o.price = 399;` is allowed. To protect a struct, a C programmer marks it `const`, and then the compiler refuses the change, as Java does.

So the three languages answer "can this group change?" in three ways: a Python tuple never, a Java record never, a C struct unless it is marked `const`. Python's choice between a list and a tuple (section 14.10) is the same choice, made by picking the type.

---

*Every program on this page was run: Python 3.12.7 and Java 21.0.13.1 (compiled with javac). C is described in words (no C compiler was used).*
