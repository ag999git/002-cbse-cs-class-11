# Chapter 15: Dictionaries: Find the error (20)

*Chapter 15 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Each program stops with an error. Name the error, say why, and correct the program.

**Q1.** *(E · 15.3)*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps[Maps])
```

**Answer.** Python stops with `NameError: name 'Maps' is not defined. Did you mean: 'map'?`. *Why:* Without quotes, `Maps` is a name, and there is no such name.

*Corrected:*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps["Maps"])
```

*It prints:*

```text
85
```

**Q2.** *(E · 15.3)*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps["maps"])
```

**Answer.** Python stops with `KeyError: 'maps'`. *Why:* Keys must match exactly: `"maps"` is not `"Maps"`.

*Corrected:*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps["Maps"])
```

*It prints:*

```text
85
```

**Q3.** *(M · 15.3)*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps[0])
```

**Answer.** Python stops with `KeyError: 0`. *Why:* A dictionary has no positions; make a list of the keys first.

*Corrected:*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(list(apps)[0])
```

*It prints:*

```text
Maps
```

**Q4.** *(E · 15.2)*

```python
d = {["S", "M"]: 2}
print(d)
```

**Answer.** Python stops with `TypeError: unhashable type: 'list'`. *Why:* A list cannot be a key; a tuple can.

*Corrected:*

```python
d = {("S", "M"): 2}
print(d)
```

*It prints:*

```text
{('S', 'M'): 2}
```

**Q5.** *(M · 15.4)*

```python
d = {"a": 1}
d["b"] = d["b"] + 1
print(d)
```

**Answer.** Python stops with `KeyError: 'b'`. *Why:* The right side reads a key that is not there yet.

*Corrected:*

```python
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)
```

*It prints:*

```text
{'a': 1, 'b': 1}
```

**Q6.** *(M · 15.4)*

```python
d = {"a": 1}
del d["z"]
print(d)
```

**Answer.** Python stops with `KeyError: 'z'`. *Why:* `del` of a missing key is a `KeyError`; `pop()` with a default is not.

*Corrected:*

```python
d = {"a": 1}
d.pop("z", None)
print(d)
```

*It prints:*

```text
{'a': 1}
```

**Q7.** *(M · 15.4)*

```python
d = {}
print(d.popitem())
```

**Answer.** Python stops with `KeyError: 'popitem(): dictionary is empty'`. *Why:* An empty dictionary has nothing to remove; test it first.

*Corrected:*

```python
d = {}
if d:
    print(d.popitem())
else:
    print("empty")
```

*It prints:*

```text
empty
```

**Q8.** *(M · 15.5)*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps.keys()[0])
```

**Answer.** Python stops with `TypeError: 'dict_keys' object is not subscriptable`. *Why:* A view has no positions; make a list of it.

*Corrected:*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(list(apps.keys())[0])
```

*It prints:*

```text
Maps
```

**Q9.** *(M · 15.4)*

```python
d = {"a": 1, "b": 2}
print(d.pop())
```

**Answer.** Python stops with `TypeError: pop expected at least 1 argument, got 0`. *Why:* `pop()` needs a key; `popitem()` removes the pair added last without one.

*Corrected:*

```python
d = {"a": 1, "b": 2}
print(d.popitem())
```

*It prints:*

```text
('b', 2)
```

**Q10.** *(H · 15.4)*

```python
d = {"x": 1}
d = d.update({"y": 2})
print(d["y"])
```

**Answer.** Python stops with `TypeError: 'NoneType' object is not subscriptable`. *Why:* `update()` gives back `None`, so `d` was tied to `None`.

*Corrected:*

```python
d = {"x": 1}
d.update({"y": 2})
print(d["y"])
```

*It prints:*

```text
2
```

**Q11.** *(M · 15.4)*

```python
d = {"a": 1}
d.update("b", 2)
print(d)
```

**Answer.** Python stops with `TypeError: update expected at most 1 argument, got 2`. *Why:* `update()` takes one dictionary of pairs, not a key and a value.

*Corrected:*

```python
d = {"a": 1}
d.update({"b": 2})
print(d)
```

*It prints:*

```text
{'a': 1, 'b': 2}
```

**Q12.** *(M · 15.6)*

```python
d = {"b": 2, "a": 1}
d.sort()
print(d)
```

**Answer.** Python stops with `AttributeError: 'dict' object has no attribute 'sort'`. *Why:* A dictionary has no method `sort()`.

*Corrected:*

```python
d = {"b": 2, "a": 1}
print(sorted(d))
```

*It prints:*

```text
['a', 'b']
```

**Q13.** *(E · 15.4)*

```python
d = {"a": 1}
d.append("b", 2)
print(d)
```

**Answer.** Python stops with `AttributeError: 'dict' object has no attribute 'append'`. *Why:* A dictionary has no `append()`; assign to the new key.

*Corrected:*

```python
d = {"a": 1}
d["b"] = 2
print(d)
```

*It prints:*

```text
{'a': 1, 'b': 2}
```

**Q14.** *(E · 15.3)*

```python
d = {"a": 1}
x = d.get["a"]
print(x)
```

**Answer.** Python stops with `TypeError: 'builtin_function_or_method' object is not subscriptable`. *Why:* `get` is a method: it is called with round brackets.

*Corrected:*

```python
d = {"a": 1}
x = d.get("a")
print(x)
```

*It prints:*

```text
1
```

**Q15.** *(M · 15.10)*

```python
d = {"a": 1, "b": 2}
print(d + {"c": 3})
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'dict' and 'dict'`. *Why:* Two dictionaries cannot be joined with `+`; `update()` adds the pairs of one to the other.

*Corrected:*

```python
d = {"a": 1, "b": 2}
d.update({"c": 3})
print(d)
```

*It prints:*

```text
{'a': 1, 'b': 2, 'c': 3}
```

**Q16.** *(H · 15.2)*

```python
d = dict([("a", 1), ("b")])
print(d)
```

**Answer.** Python stops with `ValueError: dictionary update sequence element #1 has length 1; 2 is required`. *Why:* Every item given to `dict()` must be a pair; `("b")` is only a string.

*Corrected:*

```python
d = dict([("a", 1), ("b", 2)])
print(d)
```

*It prints:*

```text
{'a': 1, 'b': 2}
```

**Q17.** *(E · 15.3)*

```python
d = {"a": 1}
print(d.get())
```

**Answer.** Python stops with `TypeError: get expected at least 1 argument, got 0`. *Why:* `get()` needs a key.

*Corrected:*

```python
d = {"a": 1}
print(d.get("a"))
```

*It prints:*

```text
1
```

**Q18.** *(H · 15.6)*

```python
d = {1: "x", "2": "y"}
print(sorted(d))
```

**Answer.** Python stops with `TypeError: '<' not supported between instances of 'str' and 'int'`. *Why:* Keys of different types (a number and a string) cannot be compared.

*Corrected:*

```python
d = {1: "x", 2: "y"}
print(sorted(d))
```

*It prints:*

```text
[1, 2]
```

**Q19.** *(M · 15.5)*

```python
d = {"a": 1}
for k, v in d:
    print(k, v)
```

**Answer.** Python stops with `ValueError: not enough values to unpack (expected 2, got 1)`. *Why:* A loop over `d` gives keys; to unpack pairs, loop over `d.items()`.

*Corrected:*

```python
d = {"a": 1}
for k, v in d.items():
    print(k, v)
```

*It prints:*

```text
a 1
```

**Q20.** *(H · 15.10)*

```python
d1 = {"a": 3}
d2 = {"a": 5}
print(max(d1, d2))
```

**Answer.** Python stops with `TypeError: '>' not supported between instances of 'dict' and 'dict'`. *Why:* Two dictionaries cannot be compared with `>`, which `max()` needs.

*Corrected:*

```python
d1 = {"a": 3}
d2 = {"a": 5}
print(max(d1["a"], d2["a"]))
```

*It prints:*

```text
5
```

