# Chapter 15: Dictionaries: Predict the output or the error (35)

*Chapter 15 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Write exactly what the screen shows. If the program stops with an error, write the lines printed before it and the last line of the message.

**Q1.** *(E · 15.4)*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
apps["Clock"] = 5
apps["Maps"] = 90
print(apps)
```

**Answer.**

```text
{'Maps': 90, 'Camera': 40, 'Music': 120, 'Notes': 15, 'Clock': 5}
```

*Why:* A new key goes to the end; a changed value keeps its place.

**Q2.** *(M · 15.4)*

```python
apps = {"Maps": 85, "Camera": 40, "Music": 120, "Notes": 15}
print(apps.pop("Camera"), len(apps))
print(apps.popitem())
print(apps)
```

**Answer.**

```text
40 3
('Notes', 15)
{'Maps': 85, 'Music': 120}
```

*Why:* `pop()` gives the value; `popitem()` the pair added last, as a tuple.

**Q3.** *(M · 15.4)*

```python
d = {"x": 1}
d.update({"y": 2, "x": 3})
print(d)
print(d.get("x") + len(d))
```

**Answer.**

```text
{'x': 3, 'y': 2}
5
```

*Why:* `update()` changes the value of `"x"` and adds `"y"`.

**Q4.** *(M · 15.9)*

```python
d = {}
for w in ["red", "blue", "red", "red"]:
    d[w] = d.get(w, 0) + 1
print(d)
```

**Answer.**

```text
{'red': 3, 'blue': 1}
```


**Q5.** *(M · 15.5)*

```python
codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}
for code in codes:
    print(code, end=" ")
print()
for city in codes.values():
    print(city[0], end="")
```

**Answer.**

```text
DEL BOM MAA 
DMC
```

*Why:* `city[0]` is the first letter of each city.

**Q6.** *(E · 15.5)*

```python
codes = {"DEL": "Delhi", "BOM": "Mumbai", "MAA": "Chennai"}
for code, city in codes.items():
    print(code + ":" + city)
```

**Answer.**

```text
DEL:Delhi
BOM:Mumbai
MAA:Chennai
```


**Q7.** *(E · 15.3)*

```python
d = {1: "a", 2: "b"}
print(d.get(2, "-"), d.get("2", "-"))
```

**Answer.**

```text
b -
```

*Why:* The key `2` is a number; `"2"` is a string, another key.

**Q8.** *(H · 15.2)*

```python
d = {}
d[1] = "one"
d["1"] = "string"
d[1.0] = "float"
print(d)
print(len(d))
```

**Answer.**

```text
{1: 'float', '1': 'string'}
2
```

*Why:* `1.0 == 1`: the key 1 gets a new value; `"1"` is another key.

**Q9.** *(M · 15.10)*

```python
print({"a": 1, "b": 2} == {"b": 2, "a": 1})
print([1, 2] == [2, 1])
print({"a": 1} != {"a": 1.0})
```

**Answer.**

```text
True
False
False
```

*Why:* Dictionaries compare their pairs; lists compare in order; `1 == 1.0`.

**Q10.** *(H · 15.10)*

```python
d1 = {"x": 10, "y": 20}
d2 = d1
d2["z"] = 30
print(d1 == d2, len(d1))
print(d1 > d2)
```

**Answer.**

```text
True 3
TypeError: '>' not supported between instances of 'dict' and 'dict'
```

*Why:* `d2` is the same dictionary; dictionaries cannot be ordered.

**Q11.** *(H · 15.6)*

```python
print(sum({4: "a", 6: "b"}))
print(sum({"a": 4, "b": 6}.values()))
print(sum({"a": 4}))
```

**Answer.**

```text
10
10
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

*Why:* `sum()` of a dictionary adds the keys; string keys cannot be added.

**Q12.** *(M · 15.4)*

```python
d = {"p": 1, "q": 2, "r": 3}
while d:
    print(d.popitem())
print(d)
```

**Answer.**

```text
('r', 3)
('q', 2)
('p', 1)
{}
```

*Why:* The pairs come out newest first, until the dictionary is empty.

**Q13.** *(M · 15.5)*

```python
d = {"p": 1, "q": 2}
k = d.keys()
d["r"] = 3
print(k)
print(len(k))
```

**Answer.**

```text
dict_keys(['p', 'q', 'r'])
3
```

*Why:* A view is live.

**Q14.** *(M · 15.5)*

```python
d = {"p": 1, "q": 2}
L = list(d)
d["r"] = 3
print(L)
```

**Answer.**

```text
['p', 'q']
```

*Why:* A list made before the change does not change.

**Q15.** *(E · 15.6)*

```python
d = {"b": 3, "a": 7, "c": 5}
print(sorted(d))
print(sorted(d.values(), reverse=True))
print(d)
```

**Answer.**

```text
['a', 'b', 'c']
[7, 5, 3]
{'b': 3, 'a': 7, 'c': 5}
```

*Why:* `sorted()` gives lists and leaves `d` as it was.

**Q16.** *(E · 15.6)*

```python
d = {"b": 3, "a": 7, "c": 5}
print(max(d), min(d))
print(max(d.values()), min(d.values()))
```

**Answer.**

```text
c a
7 3
```


**Q17.** *(H · 15.7)*

```python
a = {"x": [1, 2]}
b = a.copy()
b["x"].append(3)
b["y"] = 0
print(a)
print(b)
```

**Answer.**

```text
{'x': [1, 2, 3]}
{'x': [1, 2, 3], 'y': 0}
```

*Why:* A shallow copy shares the list; the new key is only in `b`.

**Q18.** *(M · 15.7)*

```python
a = {"x": 1}
b = a
c = a.copy()
a["x"] = 2
print(b["x"], c["x"])
```

**Answer.**

```text
2 1
```


**Q19.** *(M · 15.8)*

```python
R = {1: ("Ira", 72), 2: ("Dev", 88), 3: ("Sana", 65)}
for roll in R:
    name, m = R[roll]
    if m >= 70:
        print(roll, name)
```

**Answer.**

```text
1 Ira
2 Dev
```


**Q20.** *(E · 15.8)*

```python
R = {1: ("Ira", 72), 2: ("Dev", 88), 3: ("Sana", 65)}
R[4] = ("Om", 91)
print(len(R), R[4][0])
print(list(R)[-1])
```

**Answer.**

```text
4 Om
4
```


**Q21.** *(E · 15.2)*

```python
d = dict.fromkeys(["a", "b", "c"], 0)
d["b"] = d["b"] + 5
print(d)
```

**Answer.**

```text
{'a': 0, 'b': 5, 'c': 0}
```


**Q22.** *(E · 15.2)*

```python
d = dict(zero=0, one=1)
print(d)
print(d["one"] + 1)
```

**Answer.**

```text
{'zero': 0, 'one': 1}
2
```


**Q23.** *(M · 15.4)*

```python
d = {"x": 1}
print(d.setdefault("x", 9), d.setdefault("y", 9))
print(d)
```

**Answer.**

```text
1 9
{'x': 1, 'y': 9}
```


**Q24.** *(E · 15.4)*

```python
d = {"a": 1, "b": 2}
del d["a"]
print(d)
d.clear()
print(d, len(d))
```

**Answer.**

```text
{'b': 2}
{} 0
```


**Q25.** *(M · 15.4)*

```python
d = {"a": 1, "b": 2}
print(d.pop("c", "none"))
print(d.pop("c"))
```

**Answer.**

```text
none
KeyError: 'c'
```


**Q26.** *(E · 15.3)*

```python
d = {"a": 1}
print(d["A"])
```

**Answer.**

```text
KeyError: 'A'
```

*Why:* Keys must match exactly.

**Q27.** *(M · 15.3)*

```python
d = {"a": 1, "b": 2}
print(d[0])
```

**Answer.**

```text
KeyError: 0
```

*Why:* A dictionary has no positions.

**Q28.** *(M · 15.5)*

```python
d = {"a": 1, "b": 2}
for k in d:
    d[k] = d[k] * 10
print(d)
```

**Answer.**

```text
{'a': 10, 'b': 20}
```

*Why:* Changing values in a loop is allowed.

**Q29.** *(H · 15.5)*

```python
d = {"a": 1, "b": 2}
for k in d:
    d[k + k] = 0
```

**Answer.**

```text
RuntimeError: dictionary changed size during iteration
```

*Why:* Adding keys in the loop changes its size.

**Q30.** *(M · 15.9)*

```python
word = "level"
d = {}
for ch in word:
    d[ch] = d.get(ch, 0) + 1
print(d)
print(len(d), d["l"])
```

**Answer.**

```text
{'l': 2, 'e': 2, 'v': 1}
3 2
```


**Q31.** *(E · 15.5)*

```python
d = {"x": 2, "y": 3}
total = 0
for k, v in d.items():
    total = total + v * v
print(total)
```

**Answer.**

```text
13
```


**Q32.** *(M · 15.5)*

```python
d = {1: 10, 2: 20, 3: 30}
print(1 in d, 10 in d, 10 in d.values())
print((1, 10) in d.items())
```

**Answer.**

```text
True False True
True
```


**Q33.** *(M · 15.2)*

```python
d = {}
print(bool(d), d == {})
d[0] = 0
print(bool(d))
```

**Answer.**

```text
False True
True
```

*Why:* A dictionary with a pair is true.

**Q34.** *(M · 15.5)*

```python
prices = {"Pen": 10, "Ink": 25}
new = {}
for k, v in prices.items():
    new[v] = k
print(new)
print(new[25])
```

**Answer.**

```text
{10: 'Pen', 25: 'Ink'}
Ink
```

*Why:* The keys and values swapped.

**Q35.** *(M · 15.8)*

```python
d = {"a": [1, 2], "b": [3]}
d["b"].append(4)
print(d)
print(len(d), len(d["b"]))
```

**Answer.**

```text
{'a': [1, 2], 'b': [3, 4]}
2 2
```


