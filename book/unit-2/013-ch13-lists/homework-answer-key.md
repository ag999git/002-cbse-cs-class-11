# Answer key to the homework sheets: Chapter 13

*Chapter 13 · Practice. Every value and every screen was made by running Python 3.12.7; every model program was run.*

## Sheet A

1. Three: the string `"Rice"`, the inner list (one item) and the empty string.
2. Forward 2, backward −2 (2 − 4).
3. Only an existing position can be given a value (`IndexError: list assignment index out of range`); use `L.append(0)`.
4. `p` is `[7, 8, 9]` and `q` is `[7, 8]`: `p + [9]` made a new list and moved the name `p`; `q` kept the old list.
5. `*` with a list repeats its items: `[3, 3]`. It does not multiply the numbers.
6. Items: adding up all the numbers. Positions: adding 5 to every number in the list itself (`L[i] = L[i] + 5`).
7. `remove(3)` removes the first item equal to 3 and gives back `None`; `pop(3)` removes the item at position 3 and gives it back.
8. `T[1][0]` and `T[0][1]`.

## Sheet B

1. `[7, 1, 8]`
2. `[8, 2]`
3. `[9, 1]`
4. `[8, 1, 7]`
5. `8`
6. `3`
7. `5`
8. `['Ha', 'Ha', '!']`
9. `False`
10. `'Coffee'`
11. `'A | B | C'`
12. `3`

13. The screen:

   ```text
   [3, 0, 8, 2, 11]
   ```

14. The screen:

   ```text
   [1, 10, 15] [1, 10, 15] [5, 2, 15]
   ```

15. The screen:

   ```text
   [6, 2, 6]
   ```


## Sheet C

Each is one possible program; each was run.

1. A program:

   ```python
   line = input("Numbers: ")
   nums = []
   for w in line.split():
       nums.append(int(w))
   big = max(nums)
   print(big, nums.count(big))
   ```

   *A run:*

   ```text
   Numbers: 4 9 2 9 7
   9 2
   ```

2. A program:

   ```python
   names = input("Names: ").split()
   c = input("Letter: ").lower()
   for n in names:
       if n[0].lower() == c:
           print(n)
   ```

   *A run:*

   ```text
   Names: Asha Ravi arun Neha Anil
   Letter: a
   Asha
   arun
   Anil
   ```

3. A program:

   ```python
   line = input("Numbers: ")
   new = []
   for w in line.split():
       n = int(w)
       if n < 0:
           new.append(0)
       else:
           new.append(n)
   print(new)
   ```

   *A run:*

   ```text
   Numbers: 5 -3 8 -1 0
   [5, 0, 8, 0, 0]
   ```

4. A program:

   ```python
   words = input("Words: ").split()
   best = words[0]
   for w in words[1:]:
       if len(w) < len(best):
           best = w
   print(best)
   ```

   *A run:*

   ```text
   Words: mango fig apple kiwi
   fig
   ```

