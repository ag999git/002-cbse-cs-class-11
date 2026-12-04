# Chapter 13: Lists: Predict the output or the error (46)

*Chapter 13 · Questions (online). One or two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.7.*

Write exactly what the screen shows. If the program stops with an error, write the lines printed before it and the last line of the message.

**Q1.** *(E · 13.2)*

```python
L = [8, 3, 5, 1]
print(L[1], L[-2], len(L))
```

**Answer.**

```text
3 5 4
```


**Q2.** *(E · 13.2)*

```python
L = [8, 3, 5, 1]
print(L[1:3], L[:2], L[2:])
```

**Answer.**

```text
[3, 5] [8, 3] [5, 1]
```

*Why:* Each slice leaves out its stop.

**Q3.** *(E · 13.2)*

```python
L = [8, 3, 5, 1]
print(L[::-1])
print(L)
```

**Answer.**

```text
[1, 5, 3, 8]
[8, 3, 5, 1]
```

*Why:* A slice is a new list: `L` is unchanged.

**Q4.** *(E · 13.2)*

```python
L = [8, 3, 5, 1]
print(L[4])
```

**Answer.**

```text
IndexError: list index out of range
```

*Why:* Four items: positions 0 to 3.

**Q5.** *(M · 13.2)*

```python
L = [8, 3, 5, 1]
print(L[4:], L[-9:2])
```

**Answer.**

```text
[] [8, 3]
```

*Why:* Slices never give an error.

**Q6.** *(E · 13.3)*

```python
L = [10, 20, 30]
L[1] = L[0] + L[2]
print(L)
```

**Answer.**

```text
[10, 40, 30]
```


**Q7.** *(E · 13.3)*

```python
L = [10, 20, 30, 40]
del L[1]
print(L, L[1])
```

**Answer.**

```text
[10, 30, 40] 30
```

*Why:* After the delete, 30 moves to position 1.

**Q8.** *(M · 13.3)*

```python
L = [10, 20, 30, 40, 50]
del L[::2]
print(L)
```

**Answer.**

```text
[20, 40]
```

*Why:* Positions 0, 2, 4 are removed.

**Q9.** *(E · 13.4)*

```python
a = [1, 2]
b = a
b[0] = 7
print(a, b)
```

**Answer.**

```text
[7, 2] [7, 2]
```

*Why:* One list, two names.

**Q10.** *(E · 13.4)*

```python
a = [1, 2]
b = a.copy()
b[0] = 7
print(a, b)
```

**Answer.**

```text
[1, 2] [7, 2]
```

*Why:* `copy()` makes a new list.

**Q11.** *(M · 13.4)*

```python
a = [1, 2]
b = a
a = [5]
print(a, b)
```

**Answer.**

```text
[5] [1, 2]
```

*Why:* `a = [5]` moves the name `a`; `b` keeps the old list.

**Q12.** *(H · 13.4)*

```python
a = [1]
b = a
a += [2]
print(b)
a = a + [3]
print(b)
```

**Answer.**

```text
[1, 2]
[1, 2]
```

*Why:* `+=` changes the one list; `a + [3]` makes a new one.

**Q13.** *(H · 13.4, 13.5)*

```python
a = [1, 2]
b = a * 2
c = [a] * 2
a[0] = 0
print(b)
print(c)
```

**Answer.**

```text
[1, 2, 1, 2]
[[0, 2], [0, 2]]
```

*Why:* `a * 2` copied the numbers; `[a] * 2` holds the list `a` itself twice.

**Q14.** *(M · 13.4)*

```python
a = [1, 2, 3]
print(a == a[:], a is a[:])
```

**Answer.**

```text
True False
```

*Why:* Same items, different lists.

**Q15.** *(M · 13.5)*

```python
print([1, 2] + [3] * 2)
```

**Answer.**

```text
[1, 2, 3, 3]
```

*Why:* `*` is worked out before `+`.

**Q16.** *(E · 13.5)*

```python
print(["a"] * 3 + ["b"])
```

**Answer.**

```text
['a', 'a', 'a', 'b']
```


**Q17.** *(M · 13.5)*

```python
print(2 in [1, [2, 3]], [2, 3] in [1, [2, 3]])
```

**Answer.**

```text
False True
```

*Why:* `in` looks at whole items.

**Q18.** *(M · 13.5)*

```python
L = ["x"]
L += "yz"
print(L)
```

**Answer.**

```text
['x', 'y', 'z']
```

*Why:* `+=` adds each character of the string.

**Q19.** *(E · 13.5)*

```python
L = [1, 2]
print(L + 3)
```

**Answer.**

```text
TypeError: can only concatenate list (not "int") to list
```

*Why:* Only a list can be joined to a list.

**Q20.** *(E · 13.6)*

```python
for x in [3, 6, 9]:
    print(x * 2, end=" ")
```

**Answer.**

```text
6 12 18
```


**Q21.** *(E · 13.6)*

```python
L = [4, 7, 1]
for i in range(len(L)):
    L[i] = L[i] * 10
print(L)
```

**Answer.**

```text
[40, 70, 10]
```


**Q22.** *(M · 13.6)*

```python
L = [4, 7, 1]
for x in L:
    x = x * 10
print(L)
```

**Answer.**

```text
[4, 7, 1]
```

*Why:* `x` is a name for each item; the list does not change.

**Q23.** *(M · 13.6)*

```python
L = ["a", "b", "c"]
i = len(L) - 1
while i >= 0:
    print(L[i], end="")
    i = i - 1
```

**Answer.**

```text
cba
```

*Why:* From the last position down to 0.

**Q24.** *(H · 13.6)*

```python
L = [2, 2, 3, 2]
for x in L:
    if x == 2:
        L.remove(x)
print(L)
```

**Answer.**

```text
[3, 2]
```

*Why:* Items are skipped as the list shrinks under the loop.

**Q25.** *(E · 13.7)*

```python
L = [5, 1, 4]
L.append(2)
L.insert(1, 9)
print(L)
```

**Answer.**

```text
[5, 9, 1, 4, 2]
```


**Q26.** *(M · 13.7)*

```python
L = [5, 1, 4]
print(L.append(2))
print(L)
```

**Answer.**

```text
None
[5, 1, 4, 2]
```

*Why:* `append()` gives back `None`.

**Q27.** *(M · 13.7)*

```python
L = [5, 1, 4, 1]
L.remove(1)
print(L, L.count(1))
```

**Answer.**

```text
[5, 4, 1] 1
```

*Why:* Only the first 1 is removed.

**Q28.** *(M · 13.7)*

```python
L = [5, 1, 4]
x = L.pop(0)
y = L.pop()
print(x, y, L)
```

**Answer.**

```text
5 4 [1]
```


**Q29.** *(M · 13.7)*

```python
L = [5, 1, 4]
print(sorted(L), L)
L.sort(reverse=True)
print(L)
```

**Answer.**

```text
[1, 4, 5] [5, 1, 4]
[5, 4, 1]
```


**Q30.** *(H · 13.7)*

```python
L1 = [2, 4, 6]
print(L1 == L1.reverse())
print(L1)
```

**Answer.**

```text
False
[6, 4, 2]
```

*Why:* `reverse()` gives back `None`, and it has reversed `L1`.

**Q31.** *(M · 13.7)*

```python
L = [3, 1, 2]
M = L.sort()
print(M)
```

**Answer.**

```text
None
```


**Q32.** *(M · 13.7)*

```python
L = [3, 1, 2]
print(L.index(2), L.index(4))
```

**Answer.**

```text
ValueError: 4 is not in list
```

*Why:* `index()` of a value that is not there stops the program.

**Q33.** *(M · 13.7)*

```python
L = ["pen", "Ink", "box"]
L.sort()
print(L)
```

**Answer.**

```text
['Ink', 'box', 'pen']
```

*Why:* Capitals come before small letters.

**Q34.** *(M · 13.7)*

```python
L = [1, 2, 3]
L.extend([4])
L.append([5])
print(L, len(L))
```

**Answer.**

```text
[1, 2, 3, 4, [5]] 5
```


**Q35.** *(E · 13.7)*

```python
L = [1, 2, 3]
L.clear()
print(L, len(L))
```

**Answer.**

```text
[] 0
```


**Q36.** *(E · 13.7)*

```python
print(max([4, 9, 2]) - min([4, 9, 2]), sum([]))
```

**Answer.**

```text
7 0
```


**Q37.** *(E · 13.8)*

```python
T = [[1, 2], [3, 4], [5, 6]]
print(T[2], T[0][1], T[-1][-1])
```

**Answer.**

```text
[5, 6] 2 6
```


**Q38.** *(E · 13.8)*

```python
T = [[1, 2], [3, 4]]
for row in T:
    print(sum(row))
```

**Answer.**

```text
3
7
```


**Q39.** *(M · 13.8)*

```python
T = [[1, 2], [3]]
print(len(T), len(T[0]), len(T[1]))
```

**Answer.**

```text
2 2 1
```


**Q40.** *(M · 13.8)*

```python
T = [[1, 2], [3]]
print(T[1][1])
```

**Answer.**

```text
IndexError: list index out of range
```

*Why:* Row 1 has only position 0.

**Q41.** *(M · 13.1, 13.9)*

```python
s = "12 7 30"
print(s.split())
print(list(s))
```

**Answer.**

```text
['12', '7', '30']
['1', '2', ' ', '7', ' ', '3', '0']
```

*Why:* `list()` gives every character, the spaces too.

**Q42.** *(E · 13.9)*

```python
parts = "2026-12-04".split("-")
print(parts[1], len(parts))
```

**Answer.**

```text
12 3
```


**Q43.** *(E · 13.9)*

```python
print("/".join(["10", "12", "2026"]))
```

**Answer.**

```text
10/12/2026
```


**Q44.** *(E · 13.9)*

```python
print("".join(["a", "b"]) + "c")
```

**Answer.**

```text
abc
```


**Q45.** *(M · 13.9)*

```python
print("-".join([1, 2]))
```

**Answer.**

```text
TypeError: sequence item 0: expected str instance, int found
```

*Why:* `join()` needs strings.

**Q46.** *(M · 13.1)*

```python
L = []
if L:
    print("Has items")
else:
    print("Empty")
```

**Answer.**

```text
Empty
```

*Why:* The empty list counts as `False`.

