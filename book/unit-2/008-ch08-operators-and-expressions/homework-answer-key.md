# Answer key to the homework sheets: Chapter 8

*Chapter 8 · Practice. Every value, step and output was made by running Python.*

## Sheet A

1. `/` gives the exact quotient, always a float: `7 / 2` is 3.5. `//` gives the floor of it: `7 // 2` is 3, and `-7 // 2` is −4.
2. True: the first difference is c (99) and d (100), and 99 < 100.
3. Python works out the right side of `and`/`or` only if the left side has not decided the answer. It avoids errors (`n != 0 and 10 / n > 1`) and saves time.
4. Python keeps one clear way: `x += 1`. `x++` is a SyntaxError.
5. Is a value one of a list's items (`"M" in sizes`); does a piece of text appear in a string (`"@" in email`).
6. A conversion Python makes by itself, to the wider type: in `3 + 2.5` the int 3 becomes 3.0, and the result is 5.5.
7. `x % 2 == 0 and 10 <= x <= 20`
8. None in the result: both double x. The second is the short form.

## Sheet B

1. `2 ** 4 // 3` → `16 // 3` → `5`
2. `7 - 2 * 3 + 1` → `7 - 6 + 1` → `1 + 1` → `2`
3. `(2 * 3) ** 2` → `6 ** 2` → `36`
4. `3 + 4 * 5 - 6 / 2` → `3 + 20 - 6 / 2` → `3 + 20 - 3.0` → `23 - 3.0` → `20.0`
5. `10 - 3 - 2` → `7 - 2` → `5`
6. `5 % 2 == 1` → `1 == 1` → `True`
7. `1 < 3 > 2` → `True`
8. `"" and "b"` → `''`
9. `14`
10. `True True`
11. `True False True`
12. `True 750`
13. `7.0 6 5`
14. `True False`
15. `True False`
16. `2 h 15 min`

## Sheet C

1. One answer (other correct programs are just as good):

   ```python
   price = float(input("Price: "))
   rate = float(input("GST %: "))
   gst = price * rate / 100
   print("GST:", round(gst, 2))
   print("Total:", round(price + gst, 2))
   ```

2. One answer (other correct programs are just as good):

   ```python
   m = float(input("Marks: "))
   print(round(m / 80 * 100, 1))
   ```

3. One answer (other correct programs are just as good):

   ```python
   p = float(input("P: "))
   r = float(input("R: "))
   t = float(input("T: "))
   print(p * r * t / 100)
   ```

4. One answer (other correct programs are just as good):

   ```python
   r = float(input("Radius: "))
   print(round(3.14 * r ** 2, 2))
   ```

5. One answer (other correct programs are just as good):

   ```python
   m = int(input("Metres: "))
   print(m // 1000, "km", m % 1000, "m")
   ```

