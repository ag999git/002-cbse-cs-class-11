# Chapter 13: Lists: Find the error (20)

*Chapter 13 · Questions (online). Two marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every value, output and error message on this page was made by running Python 3.12.0.*

Each program stops with an error. Name the error, say why, and correct the program.

**Q1.** *(E · 13.2)*

```python
days = ["Mon", "Tue", "Wed"]
print(days[3])
```

**Answer.** Python stops with `IndexError: list index out of range`. *Why:* Three items: the last position is 2 (or −1).

*Corrected:*

```python
days = ["Mon", "Tue", "Wed"]
print(days[2])
```

*It prints:*

```text
Wed
```

**Q2.** *(E · 13.2)*

```python
days = ["Mon", "Tue", "Wed"]
print(days[1.0])
```

**Answer.** Python stops with `TypeError: list indices must be integers or slices, not float`. *Why:* A position must be a whole number.

*Corrected:*

```python
days = ["Mon", "Tue", "Wed"]
print(days[1])
```

*It prints:*

```text
Tue
```

**Q3.** *(M · 13.2)*

```python
days = ["Mon", "Tue", "Wed"]
i = input("Position: ")
print(days[i])
```

**Answer.** Python stops with `TypeError: list indices must be integers or slices, not str` (typed: `1`). *Why:* `input()` gives a string; a position must be an `int`.

*Corrected:*

```python
days = ["Mon", "Tue", "Wed"]
i = int(input("Position: "))
print(days[i])
```

*It prints:*

```text
Position: 1
Tue
```

**Q4.** *(E · 13.3)*

```python
L = [1, 2, 3]
L[3] = 4
print(L)
```

**Answer.** Python stops with `IndexError: list assignment index out of range`. *Why:* A position that does not exist cannot be given a value: add the item with `append()`.

*Corrected:*

```python
L = [1, 2, 3]
L.append(4)
print(L)
```

*It prints:*

```text
[1, 2, 3, 4]
```

**Q5.** *(E · 13.5)*

```python
L = [1, 2]
L = L + 3
print(L)
```

**Answer.** Python stops with `TypeError: can only concatenate list (not "int") to list`. *Why:* Only a list can be joined to a list.

*Corrected:*

```python
L = [1, 2]
L = L + [3]
print(L)
```

*It prints:*

```text
[1, 2, 3]
```

**Q6.** *(M · 13.5)*

```python
L = [1, 2]
L += 3
print(L)
```

**Answer.** Python stops with `TypeError: 'int' object is not iterable`. *Why:* `+=` needs something it can go through item by item.

*Corrected:*

```python
L = [1, 2]
L += [3]
print(L)
```

*It prints:*

```text
[1, 2, 3]
```

**Q7.** *(E · 13.5)*

```python
L = [1, 2]
print(L * [2])
```

**Answer.** Python stops with `TypeError: can't multiply sequence by non-int of type 'list'`. *Why:* `*` repeats a list a whole number of times.

*Corrected:*

```python
L = [1, 2]
print(L * 2)
```

*It prints:*

```text
[1, 2, 1, 2]
```

**Q8.** *(M · 13.7)*

```python
L = [1, 2]
L.append(3, 4)
print(L)
```

**Answer.** Python stops with `TypeError: list.append() takes exactly one argument (2 given)`. *Why:* `append()` takes one argument; `extend()` adds several items.

*Corrected:*

```python
L = [1, 2]
L.extend([3, 4])
print(L)
```

*It prints:*

```text
[1, 2, 3, 4]
```

**Q9.** *(M · 13.7)*

```python
L = [5, 8]
L.remove(3)
print(L)
```

**Answer.** Python stops with `ValueError: list.remove(x): x not in list`. *Why:* `remove()` of a value that is not there is a `ValueError`: test with `in` first.

*Corrected:*

```python
L = [5, 8]
if 3 in L:
    L.remove(3)
print(L)
```

*It prints:*

```text
[5, 8]
```

**Q10.** *(M · 13.7)*

```python
L = []
print(L.pop())
```

**Answer.** Python stops with `IndexError: pop from empty list`. *Why:* An empty list has nothing to pop.

*Corrected:*

```python
L = []
if L:
    print(L.pop())
else:
    print("Empty")
```

*It prints:*

```text
Empty
```

**Q11.** *(M · 13.7)*

```python
L = [5, 8]
print(L.index(6))
```

**Answer.** Python stops with `ValueError: 6 is not in list`. *Why:* `index()` of a value that is not there is a `ValueError`.

*Corrected:*

```python
L = [5, 8]
if 6 in L:
    print(L.index(6))
else:
    print("Not found")
```

*It prints:*

```text
Not found
```

**Q12.** *(M · 13.7)*

```python
L = [3, 1, 2]
L = L.sort()
print(L[0])
```

**Answer.** Python stops with `TypeError: 'NoneType' object is not subscriptable`. *Why:* `sort()` gives back `None`; `L` was tied to `None`.

*Corrected:*

```python
L = [3, 1, 2]
L.sort()
print(L[0])
```

*It prints:*

```text
1
```

**Q13.** *(H · 13.7)*

```python
L = [3, 1, 2]
M = L.sort() + [9]
print(M)
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'NoneType' and 'list'`. *Why:* `L.sort()` is `None`; `sorted()` gives a list.

*Corrected:*

```python
L = [3, 1, 2]
M = sorted(L) + [9]
print(M)
```

*It prints:*

```text
[1, 2, 3, 9]
```

**Q14.** *(M · 13.7)*

```python
L = [4, "a"]
L.sort()
print(L)
```

**Answer.** Python stops with `TypeError: '<' not supported between instances of 'str' and 'int'`. *Why:* A number and a string cannot be compared, so they cannot be sorted.

*Corrected:*

```python
L = [4, 1]
L.sort()
print(L)
```

*It prints:*

```text
[1, 4]
```

**Q15.** *(E · 13.7)*

```python
print(sum(["4", "5"]))
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. *Why:* `sum()` adds numbers only.

*Corrected:*

```python
print(sum([4, 5]))
```

*It prints:*

```text
9
```

**Q16.** *(E · 13.7)*

```python
print(max([]))
```

**Answer.** Python stops with `ValueError: max() iterable argument is empty`. *Why:* An empty list has no largest item.

*Corrected:*

```python
print(max([0]))
```

*It prints:*

```text
0
```

**Q17.** *(E · 13.8)*

```python
T = [[1, 2], [3, 4]]
print(T[2][0])
```

**Answer.** Python stops with `IndexError: list index out of range`. *Why:* Two rows: positions 0 and 1.

*Corrected:*

```python
T = [[1, 2], [3, 4]]
print(T[1][0])
```

*It prints:*

```text
3
```

**Q18.** *(M · 13.9)*

```python
nums = "4 5 6".split()
print(sum(nums))
```

**Answer.** Python stops with `TypeError: unsupported operand type(s) for +: 'int' and 'str'`. *Why:* The pieces of `split()` are strings: turn each into an `int`.

*Corrected:*

```python
nums = []
for w in "4 5 6".split():
    nums.append(int(w))
print(sum(nums))
```

*It prints:*

```text
15
```

**Q19.** *(M · 13.9)*

```python
print("-".join("2026", "12"))
```

**Answer.** Python stops with `TypeError: str.join() takes exactly one argument (2 given)`. *Why:* `join()` takes one list of strings, not two strings.

*Corrected:*

```python
print("-".join(["2026", "12"]))
```

*It prints:*

```text
2026-12
```

**Q20.** *(M · 13.3)*

```python
L = [1, 2]
del L
print(L)
```

**Answer.** Python stops with `NameError: name 'L' is not defined`. *Why:* `del L` removes the name; `clear()` empties the list and keeps it.

*Corrected:*

```python
L = [1, 2]
L.clear()
print(L)
```

*It prints:*

```text
[]
```

