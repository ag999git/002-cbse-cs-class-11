# Homework sheets: Chapter 10

*Chapter 10 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. What is an iteration? *(10.1)*
2. What is the difference between a counter and an accumulator? *(10.3)*
3. Why should a loop not test a float with `!=`? *(10.3)*
4. Write the range for the odd numbers from 1 to 19. *(10.4)*
5. What is the value of the loop variable after `for k in range(2, 11, 3):`? *(10.5)*
6. Which of `break` and `continue` lets the loop go on with its next iteration? What does the other one do? *(10.7)*
7. In `for r in range(5):` with `for c in range(2):` inside it, how many times does the inner body run? Which loop finishes first in each round? *(10.8)*
8. How do you take the digits of a number one by one? *(10.9)*

## Sheet B: predict the output (2 marks each)

For each program, write its output, and how many times the marked line runs.

1. 

   ```text
    1   k = 3
    2   while k <= 15:
    3 ◀     print(k)
    4       k = k + 4
   ```

2. 

   ```text
    1   s = 0
    2   for i in range(1, 5):
    3 ◀     s = s + i * 2
    4   print(s)
   ```

3. 

   ```text
    1   for c in range(10, 0, -3):
    2 ◀     print(c, end=" ")
    3   print()
   ```

4. 

   ```text
    1   n = 2
    2   while n < 50:
    3 ◀     n = n * n
    4   print(n)
   ```

5. 

   ```text
    1   for i in range(1, 10):
    2       if i % 3 == 0:
    3           continue
    4 ◀     print(i, end="")
    5   print()
   ```

6. 

   ```text
    1   for i in range(5):
    2       if i == 3:
    3           break
    4 ◀     print(i)
    5   print("out")
   ```

7. 

   ```text
    1   for r in range(1, 4):
    2       for c in range(r):
    3 ◀         print(r, end="")
    4       print()
   ```

8. 

   ```text
    1   m = 9071
    2   c = 0
    3   while m > 0:
    4 ◀     c = c + 1
    5       m = m // 10
    6   print(c)
   ```


## Sheet C: write the program (3 marks each)

1. Read n and print the squares of 1 to n.
2. Read numbers until 0 is typed and print the largest.
3. Read a word and print it backwards with a loop.
4. Read a number and print its multiplication table backwards, from × 10 to × 1.
5. Keep asking for a password until "open" is typed; then print how many tries it took.
