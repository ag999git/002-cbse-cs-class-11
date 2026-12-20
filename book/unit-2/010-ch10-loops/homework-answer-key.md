# Answer key to the homework sheets: Chapter 10

*Chapter 10 · Practice. Every output and count was made by running Python 3.12.0.*

## Sheet A

1. One run of the body of a loop. A loop that prints 1 to 5 makes five iterations.
2. A counter adds 1 each time something happens (`count = count + 1`); an accumulator adds a value (`total = total + bill`).
3. Floats such as 0.1 are not stored exactly, so the value may jump past the number tested and `!=` stays true for ever. Use `<` or count with whole numbers.
4. `range(1, 20, 2)`.
5. 8: the last value it was given (2, 5, 8).
6. `continue`: it skips the rest of the current iteration and the loop goes on. `break` leaves the whole loop at once.
7. 5 × 2 = 10 times; the inner loop makes both its iterations before the outer loop moves on.
8. `d = n % 10` gives the last digit, `n = n // 10` removes it; repeat while `n > 0`.

## Sheet B

1. `3` / `7` / `11` / `15` Line 3 runs 4 times.
2. `20` Line 3 runs 4 times.
3. `10 7 4 1 ` Line 2 runs 4 times.
4. `256` Line 3 runs 3 times.
5. `124578` Line 4 runs 6 times.
6. `0` / `1` / `2` / `out` Line 4 runs 3 times.
7. `1` / `22` / `333` Line 3 runs 6 times.
8. `4` Line 4 runs 4 times.

## Sheet C

1. One answer (other correct programs are just as good):

   ```python
   n = int(input("n: "))
   for i in range(1, n + 1):
       print(i * i)
   ```

   *Output (typed: 4):* `1` / `4` / `9` / `16`.

2. One answer (other correct programs are just as good):

   ```python
   x = int(input("Number: "))
   big = x
   while x != 0:
       if x > big:
           big = x
       x = int(input("Number: "))
   print("Largest:", big)
   ```

   *Output (typed: 7, -2, 19, 4, 0):* `Largest: 19`.

3. One answer (other correct programs are just as good):

   ```python
   w = input("Word: ")
   back = ""
   for ch in w:
       back = ch + back
   print(back)
   ```

   *Output (typed: LOOP):* `POOL`.

4. One answer (other correct programs are just as good):

   ```python
   n = int(input("Number: "))
   for i in range(10, 0, -1):
       print(n, "x", i, "=", n * i)
   ```

   *Output (typed: 9):* `9 x 10 = 90` / `9 x 9 = 81` / `9 x 8 = 72` / `9 x 7 = 63` / `9 x 6 = 54` / `9 x 5 = 45` / `9 x 4 = 36` / `9 x 3 = 27` / `9 x 2 = 18` / `9 x 1 = 9`.

5. One answer (other correct programs are just as good):

   ```python
   tries = 1
   pw = input("Password: ")
   while pw != "open":
       tries = tries + 1
       pw = input("Password: ")
   print("Tries:", tries)
   ```

   *Output (typed: abc, Open, open):* `Tries: 3`.

