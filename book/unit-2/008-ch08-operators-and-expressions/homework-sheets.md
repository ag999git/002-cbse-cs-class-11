# Homework sheets: Chapter 8

*Chapter 8 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. Differentiate between `/` and `//` with an example. *(8.2)*
2. What does `"abc" < "abd"` give, and why? *(8.3)*
3. What is short-circuit evaluation? Why is it useful? *(8.4)*
4. Why does Python have no `++` operator? *(8.5)*
5. Give two uses of the `in` operator. *(8.6)*
6. What is implicit conversion? Give an example. *(8.7)*
7. Write the Python expression for: x is even and between 10 and 20. *(8.7)*
8. What is the difference between `x = x * 2` and `x *= 2` for a number? *(8.5)*

## Sheet B: evaluate, or predict the output (2 marks each)

1. Evaluate as Python would, showing each step: `2 ** 4 // 3`
2. Evaluate as Python would, showing each step: `7 - 2 * 3 + 1`
3. Evaluate as Python would, showing each step: `(2 * 3) ** 2`
4. Evaluate as Python would, showing each step: `3 + 4 * 5 - 6 / 2`
5. Evaluate as Python would, showing each step: `10 - 3 - 2`
6. Evaluate as Python would, showing each step: `5 % 2 == 1`
7. Evaluate as Python would, showing each step: `1 < 3 > 2`
8. Evaluate as Python would, showing each step: `"" and "b"`
9. Predict the output.

   ```python
   x = 10
   x -= 3
   x *= 2
   print(x)
   ```

10. Predict the output.

   ```python
   x = 7
   print(x > 5 and x < 10, x > 5 or x > 100)
   ```

11. Predict the output.

   ```python
   a = [1, 2]
   b = [1, 2]
   c = a
   print(a == b, a is b, a is c)
   ```

12. Predict the output.

   ```python
   price = 250
   qty = 3
   print(price * qty > 700, price * qty)
   ```

13. Predict the output.

   ```python
   print(3 + 4.0, 3 * 2, True + 4)
   ```

14. Predict the output.

   ```python
   print(5 > 3 > 1, 5 > 3 < 1)
   ```

15. Predict the output.

   ```python
   print("abc" < "abd", "B" > "a")
   ```

16. Predict the output.

   ```python
   m = 135
   print(m // 60, "h", m % 60, "min")
   ```


## Sheet C: write the program (3 marks each)

1. Read the price of an item and the GST rate (%); print the GST amount and the total.
2. Read marks out of 80; print the percentage, rounded to 1 place.
3. Read a principal, rate and years; print the simple interest.
4. Read the radius of a circle; print its area (π as 3.14), rounded to 2 places.
5. Read a distance in metres; print it in km and metres.
