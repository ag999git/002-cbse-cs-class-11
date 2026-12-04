# Homework sheets: Chapter 13

*Chapter 13 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. How many items has `["Rice", ["Dal", "Roti"], ""]`? Explain. *(13.1)*
2. For `L = ["N", "E", "S", "W"]`, give the forward and the backward position of `"S"`. *(13.2)*
3. Why does `L[5] = 0` fail for a list of three items? How do you add a fourth item? *(13.3)*
4. After `p = [7, 8]`, `q = p` and `p = p + [9]`, what are `p` and `q`? Why? *(13.4)*
5. Why is `[3] * 2` not `[6]`? *(13.5)*
6. Give one task where you loop over the items and one where you loop over the positions. *(13.6)*
7. Differentiate between `L.remove(3)` and `L.pop(3)`. *(13.7)*
8. For `T = [["Jan", 31], ["Feb", 28]]`, write expressions for `"Feb"` and for 31. *(13.8)*

## Sheet B: what does Python give? (1 mark each, 2 for a program)

Write the value of each expression, then what each program prints.

With `w = [9, 4, 7, 1, 8, 2]`:

1. `w[2:5]`
2. `w[-2:]`
3. `w[::3]`
4. `w[4:1:-1]`
5. `sorted(w)[-2]`
6. `w.index(1)`
7. `sum(w) // len(w)`

8. `["Ha"] * 2 + ["!"]`
9. `"pi" in ["pin", "tip"]`
10. `"Tea,Coffee,Milk".split(",")[1]`
11. `" | ".join(["A", "B", "C"])`
12. `len([[1, 2], [3], [4, 5, 6]][2])`

13. What does this program print?

   ```python
   L = [3, 8, 2]
   L.append(L[0] + L[1])
   L.insert(1, 0)
   print(L)
   ```

14. What does this program print?

   ```python
   L = [5, 10, 15]
   M = L
   N = L[:]
   M[0] = 1
   N[1] = 2
   print(L, M, N)
   ```

15. What does this program print?

   ```python
   L = [6, 1, 4]
   for i in range(len(L)):
       L[i] = L[i] + i
   print(L)
   ```


## Sheet C: write the program (3 marks each)

1. Read numbers typed on one line and print the largest number and how many times it appears.
2. Read names typed on one line and print those that start with a given letter, ignoring capitals.
3. Read numbers typed on one line and print a new list with every negative number replaced by 0.
4. Read words typed on one line and print the shortest word (the first one, if two are equally short).
