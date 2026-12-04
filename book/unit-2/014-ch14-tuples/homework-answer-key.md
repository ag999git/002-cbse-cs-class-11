# Answer key to the homework sheets: Chapter 14

*Chapter 14 · Practice. Every value and every screen was made by running Python 3.12.7; every model program was run.*

## Sheet A

1. Three: the string `"Tea"`, the inner tuple (one item) and the empty tuple.
2. `str` and `tuple`: brackets alone only group; the comma makes the tuple.
3. Forward 1, backward −3 (1 − 4).
4. A tuple is immutable (`TypeError: 'tuple' object does not support item assignment`); `t = ("X",) + t[1:]` makes a new tuple.
5. The two methods only read the tuple; `sort()` would change it, which a tuple does not allow. Use `sorted()`, which gives a list.
6. `a, b = b, a`: the right side is packed into a tuple of the two old values first, then unpacked into the names.
7. `R[1][0]` and `R[0][1]`.
8. `partition()` gives the tuple `('a', '=', 'b=c')` (cut at the first `=` only); `split()` gives the list `['a', 'b', 'c']`.

## Sheet B

1. `(2, 9, 4)`
2. `(4, 7, 1)`
3. `(6, 9, 7)`
4. `(1, 7, 4)`
5. `()`
6. `3`
7. `7`
8. `('Hi', 'Hi', '!')`
9. `False`
10. `'45'`
11. `(14, 2)`
12. `3`

13. The screen:

   ```text
   (4, 5, 6) (4, 5) False
   ```

14. The screen:

   ```text
   9 2 5
   ```

15. The screen:

   ```text
   A 7
   R 16
   ```


## Sheet C

Each is one possible program; each was run.

1. A program:

   ```python
   T = ()
   for w in input("Numbers: ").split():
       T = T + (int(w),)
   small = min(T)
   print(small, T.index(small))
   ```

   *A run:*

   ```text
   Numbers: 8 3 6 3 9
   3 1
   ```

2. A program:

   ```python
   h, sep, m = input("Time: ").partition(":")
   print(int(h) * 60 + int(m))
   ```

   *A run:*

   ```text
   Time: 7:45
   465
   ```

3. A program:

   ```python
   T = ()
   for w in input("Numbers: ").split():
       T = T + (int(w),)
   avg = sum(T) / len(T)
   big = ()
   for x in T:
       if x > avg:
           big = big + (x,)
   print(big)
   ```

   *A run:*

   ```text
   Numbers: 4 10 6 12 3
   (10, 12)
   ```

4. A program:

   ```python
   people = (("Asha", 15), ("Ravi", 17), ("Neha", 16))
   age = int(input("Age: "))
   for name, a in people:
       if a > age:
           print(name)
   ```

   *A run:*

   ```text
   Age: 15
   Ravi
   Neha
   ```

