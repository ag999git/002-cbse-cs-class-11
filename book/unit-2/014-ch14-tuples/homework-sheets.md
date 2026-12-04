# Homework sheets: Chapter 14

*Chapter 14 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. How many items has `("Tea", ("Milk", "Sugar"), ())`? Explain. *(14.1)*
2. What is the type of `("Tea")`, and of `("Tea",)`? Why are they different? *(14.2)*
3. For `t = ("N", "E", "S", "W")`, give the forward and the backward position of `"E"`. *(14.3)*
4. Why does `t[0] = "X"` fail for a tuple `t`? Write one line that gives `t` a new first item. *(14.4)*
5. Why does a tuple have `count()` and `index()` but no `sort()`? *(14.5)*
6. Write the swap of `a` and `b` in one line and say why no third name is needed. *(14.6)*
7. For `R = (("Mon", 6), ("Tue", 8))`, write expressions for `"Tue"` and for 6. *(14.7)*
8. Differentiate between `"a=b=c".partition("=")` and `"a=b=c".split("=")`. *(14.8)*

## Sheet B: what does Python give? (1 mark each, 2 for a program)

Write the value of each expression, then what each program prints.

With `w = (6, 2, 9, 4, 7, 1)`:

1. `w[1:4]`
2. `w[-3:]`
3. `w[::2]`
4. `w[5:2:-1]`
5. `w[7:]`
6. `w.index(9) + w.count(7)`
7. `tuple(sorted(w))[-2]`

8. `("Hi",) * 2 + ("!",)`
9. `"pa" in ("pan", "map")`
10. `"10:45".partition(":")[2]`
11. `divmod(100, 7)`
12. `len(((1, 2), (3,), ()))`

13. What does this program print?

   ```python
   t = (4, 5)
   u = t
   t = t + (6,)
   print(t, u, t is u)
   ```

14. What does this program print?

   ```python
   a, b, c = 2, 5, 9
   a, b, c = c, a, b
   print(a, b, c)
   ```

15. What does this program print?

   ```python
   T = (("Asha", 7), ("Ravi", 9))
   total = 0
   for name, n in T:
       total = total + n
       print(name[0], total)
   ```


## Sheet C: write the program (3 marks each)

1. Read numbers typed on one line into a tuple and print the smallest number and its first position.
2. Read a time as hours:minutes (for example 7:45) and print how many minutes have passed since midnight.
3. Read numbers typed on one line into a tuple and print a new tuple of the numbers greater than their average.
4. A nested tuple holds (name, age) records. Read an age and print the names of everyone older.
