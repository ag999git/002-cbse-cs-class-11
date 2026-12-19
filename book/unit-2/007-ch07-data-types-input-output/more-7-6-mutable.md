# Online for 7.6: mutable and immutable types

*Chapter 7 · section 7.6. Two items for the section on mutable and immutable types: two names on one list, and other languages.*

| Online page | What you will find |
|---|---|
| [Explained: Two names, one list](explained-two-names-one-list.md) | Two names on one list, step by step with id(), and five predict-the-output questions |

## Other languages

Is Python alone in making strings immutable? No: Java, JavaScript and C# make strings immutable too, for the same reason: text that many parts of a program share should not change under their feet. C++ chose the other way: its strings can be changed in place. So immutability is a design choice, and Python made it for numbers, strings and tuples.

## The book's program, once more

Section 7.6 begins with two names for one number. The page *Two names, one list* above does the same with a list, where the answer is different.

```python linenums="1"
sales = 45
last_week = sales
first_id = id(sales)
sales = 50
print(sales, last_week)
print(id(sales) == first_id, id(last_week) == first_id)
```

```text
50 45
False True
```

![Two names, one object: (a) one name; (b) a second name tied to the same 45; (c) a new value moves only the tag sales](../../assets/images/ch07/c07-v5-two-names-v16-3.png){ width="720" }
