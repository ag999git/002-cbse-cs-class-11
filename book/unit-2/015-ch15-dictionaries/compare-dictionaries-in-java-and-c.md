# Compare: dictionaries in Python, maps in Java, and C

*Chapter 15 · Compare (further study). How three languages keep pairs of a key and a value: how they are made, read, changed and gone through, and what each does with a missing key. Each program was really run.*

<div class="syl-box" markdown="1">
<p class="syl-box__label">Not in syllabus: further study</p>

You do not need Java or C for the exam. This page shows that the idea of the chapter (reach a value by a key, not a position) is in other languages too, under other names: a **map** in Java, a **hash table** that a C programmer writes.

</div>

| Feature | Python dictionary | Java `HashMap` | C |
|---|---|---|---|
| Built in | yes: `{}` | yes, in the library: `java.util.HashMap` | no: the programmer writes it |
| Types of keys and values | any (keys immutable), mixed | declared: `<String, Integer>` | declared by the programmer |
| Reading a missing key | `d[k]`: `KeyError`; `d.get(k)`: `None` | `get(k)`: `null` | what the programmer wrote |
| Order of the pairs | the order they were added | no order promised (`LinkedHashMap` keeps it) | what the programmer wrote |
| Add or change | `d[k] = v` | `put(k, v)` | a function the programmer wrote |

Java programs normally write `import java.util.HashMap;` at the top and then `HashMap` alone; the programs below are only the body of `main()`, so they write the full name `java.util.HashMap`.

## 1. Making a dictionary

Python writes the pairs between curly brackets. Java makes an empty **map** with `new`, says the type of the keys and of the values in angle brackets (`<String, Integer>`), and adds the pairs one by one with `put()`.

<div class="grid" markdown>

<div markdown>
**Python**

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}
print(prices)
```

```text
{'T-shirt': 499, 'Jeans': 1299, 'Cap': 349}
```

</div>

<div markdown>
**Java**

```java
java.util.HashMap<String, Integer> prices = new java.util.HashMap<>();
prices.put("T-shirt", 499);
prices.put("Jeans", 1299);
prices.put("Cap", 349);
System.out.println(prices);
```

```text
{Cap=349, T-shirt=499, Jeans=1299}
```

</div>

</div>

Look at the order. Python keeps the pairs in the order they were added (section 15.5). A Java `HashMap` does not promise any order: here it printed `Cap` first, as the table inside it happens to hold the pairs.

## 2. Keeping the order

Java has a second kind of map, `LinkedHashMap`, which keeps the order in which the pairs were added, as a Python dictionary does.

<div class="grid" markdown>

<div markdown>
**Python**

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}
print(list(prices))
```

```text
['T-shirt', 'Jeans', 'Cap']
```

</div>

<div markdown>
**Java**

```java
java.util.LinkedHashMap<String, Integer> prices = new java.util.LinkedHashMap<>();
prices.put("T-shirt", 499);
prices.put("Jeans", 1299);
prices.put("Cap", 349);
System.out.println(prices.keySet());
```

```text
[T-shirt, Jeans, Cap]
```

</div>

</div>

Python chose one kind of dictionary for everything; Java offers several and the programmer picks one.

## 3. Reading a value, and a missing key

Both read a value by its key. For a key that is not there, Python's square brackets stop the program with `KeyError`; Java's `get()` gives back `null` (Java's "nothing", like Python's `None`), as Python's own `get()` does.

<div class="grid" markdown>

<div markdown>
**Python**

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}
print(prices["Cap"])
print(prices.get("Hat"))
print(prices["Hat"])
```

```text
349
None
KeyError: 'Hat'
```

</div>

<div markdown>
**Java**

```java
java.util.HashMap<String, Integer> prices = new java.util.HashMap<>();
prices.put("T-shirt", 499);
prices.put("Jeans", 1299);
prices.put("Cap", 349);
System.out.println(prices.get("Cap"));
System.out.println(prices.get("Hat"));
```

```text
349
null
```

</div>

</div>

Java's `getOrDefault("Hat", 0)` is Python's `get("Hat", 0)`.

## 4. Adding, changing and removing

One method adds a new key or replaces the value of a key that is there: Python's `d[k] = v`, Java's `put()`. Python's `pop()` and Java's `remove()` both give back the value they removed.

<div class="grid" markdown>

<div markdown>
**Python**

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}
prices["Hat"] = 299
prices["Cap"] = 450
x = prices.pop("Jeans")
print(x, len(prices))
```

```text
1299 3
```

</div>

<div markdown>
**Java**

```java
java.util.HashMap<String, Integer> prices = new java.util.HashMap<>();
prices.put("T-shirt", 499);
prices.put("Jeans", 1299);
prices.put("Cap", 349);
prices.put("Hat", 299);
prices.put("Cap", 450);
int x = prices.remove("Jeans");
System.out.println(x + " " + prices.size());
```

```text
1299 3
```

</div>

</div>

## 5. Going through the pairs

Python's `for k, v in d.items():` unpacks each pair into two names. Java goes through the map's **entries** and asks each one for its key and its value.

<div class="grid" markdown>

<div markdown>
**Python**

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}
for item, p in prices.items():
    print(item, p)
```

```text
T-shirt 499
Jeans 1299
Cap 349
```

</div>

<div markdown>
**Java**

```java
java.util.LinkedHashMap<String, Integer> prices = new java.util.LinkedHashMap<>();
prices.put("T-shirt", 499);
prices.put("Jeans", 1299);
prices.put("Cap", 349);
for (var e : prices.entrySet()) {
    System.out.println(e.getKey() + " " + e.getValue());
}
```

```text
T-shirt 499
Jeans 1299
Cap 349
```

</div>

</div>

## 6. Counting

The counting pattern of section 15.9 is the same in both: read the count so far, 0 for a new key, and add one.

<div class="grid" markdown>

<div markdown>
**Python**

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
```

```text
{'b': 1, 'a': 3, 'n': 2}
```

</div>

<div markdown>
**Java**

```java
java.util.LinkedHashMap<Character, Integer> counts = new java.util.LinkedHashMap<>();
for (char ch : "banana".toCharArray()) {
    counts.put(ch, counts.getOrDefault(ch, 0) + 1);
}
System.out.println(counts);
```

```text
{b=1, a=3, n=2}
```

</div>

</div>

## 7. Types fixed in advance

A Python dictionary takes keys and values of any immutable type, mixed. A Java map was declared with one type for the keys and one for the values, and the compiler refuses anything else before the program runs.

<div class="grid" markdown>

<div markdown>
**Python**

```python
prices = {"T-shirt": 499, "Jeans": 1299, "Cap": 349}
prices[1] = "free"
print(prices)
```

```text
{'T-shirt': 499, 'Jeans': 1299, 'Cap': 349, 1: 'free'}
```

</div>

<div markdown>
**Java**

```java
java.util.HashMap<String, Integer> prices = new java.util.HashMap<>();
prices.put("T-shirt", 499);
prices.put("Jeans", 1299);
prices.put("Cap", 349);
prices.put(1, "free");
```

```text
compile error: incompatible types:
  int cannot be converted to String
```

</div>

</div>

Python accepted a key of another type and a value of another type: allowed, but rarely what a program wants.

## And C?

C has no dictionary. The simplest way is two arrays side by side, one of keys and one of values, and a loop that compares the key looked for with each key in turn: the slow search of section 15.1, which grows with the number of pairs. A fast C program writes its own **hash table**: an array of slots, and a function that turns each key into a slot number, so that a key is found in one step. That is what Python's dictionary and Java's `HashMap` do inside, already written and tested.

So the three languages give the same idea three ways: Python as a type of the language, Java as a class in its library, and C as something the programmer builds.

---

*Every program on this page was run: Python 3.12.7 and Java 21.0.13.1 (compiled with javac). C is described in words (no C compiler was used).*
