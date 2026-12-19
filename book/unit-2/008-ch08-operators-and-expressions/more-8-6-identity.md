# Online for 8.6: identity and membership

*Chapter 8 · section 8.6. Four items for the section on identity and membership: `is` and `==` together, equal values that are separate objects, when `is` is right, and `in` with each collection.*

## Explained: `is` and `==` together

`a is b` asks whether `a` and `b` are tied to **one** object; `a == b` asks whether their values are **equal**. One object always has one value, so **if `a is b` is True, then `a == b` is True**. The other way round is not always so: two separate objects can hold equal values.

```python
a = [499, 999]
b = a
c = [499, 999]
print(a is b, a == b)
print(a is c, a == c)
```

*Output:*

```text
True True
False True
```

## Explained: Equal values that are separate objects

When does Python make two separate objects for equal values? Often for values that arrive while the program runs: text typed at `input()`, and numbers made from it. Here the user types the same text twice, and the same number twice:

```python
s1 = input("First: ")
s2 = input("Second: ")
print(s1 == s2, s1 is s2)
n1 = int(input("Number: "))
n2 = int(input("Number again: "))
print(n1 == n2, n1 is n2)
```

*A run (the typed values are shown after the prompts):*

```text
First: hello world
Second: hello world
True False
Number: 100000
Number again: 100000
True False
```

The values are equal, so `==` says `True`; but each `input()` made a new object, so `is` says `False`. Whether two equal numbers or strings are one object depends on how Python stores them, and it can change from one program, or one version of Python, to another. That is why the book says: **compare values with `==`**.

## Explained: When `is` is right

- With `None`: there is only one `None`, so `x is None` is the clear question (Python's style guide asks for it).
- With types: `type(x) is int` asks whether `x` is an `int`.
- When you really mean "the same object", as with two names on one list (Chapter 13).

```pycon
>>> price = 499.0
>>> type(price) is float
True
>>> type(price) is int
False
>>> coupon = None
>>> coupon is None
True
```

## Practice: `in` with each collection

For a list or a tuple, `in` asks whether a value is equal to one of the items; for a string, whether a piece of text appears in it; for a dictionary, whether a **key** is there (Chapter 15).

```pycon
>>> "M" in ["S", "M", "L"]
True
>>> "ya" in "Riya"
True
>>> 2 in (1, 2, 3)
True
>>> d = {"name": "Alice", "sales": 45}
>>> "name" in d
True
>>> "Alice" in d
False
```

---

*Every output on this page was made by running Python 3.12.0.*
