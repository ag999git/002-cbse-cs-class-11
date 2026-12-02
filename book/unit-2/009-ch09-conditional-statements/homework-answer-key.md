# Answer key to the homework sheets: Chapter 9

*Chapter 9 · Practice. Every output was made by running Python 3.12.7.*

## Sheet A

1. Sequential: lines one after another; conditional: `if`; iterative: `while` and `for`.
2. When a block is needed but has nothing to do yet: `if bill > 5000:` with `pass` in its block, to be written later.
3. `member` is already `True` or `False`, so it is itself the condition: `if member:` says the same, more simply.
4. Which grade gets exactly 75 (it is in both slabs). Then choose `>=` or `>` for that boundary.
5. `if a > 0 and b > 0:` with `print("both")` in its block.
6. `10 <= n <= 99`.
7. `n % 0` stops the program with `ZeroDivisionError`; testing 0 first means the `%` is never reached for 0.
8. The `if` then reads like the rule: `if can_vote:` says what `age >= 18 and has_id` means.

## Sheet B

1. `try again` / `checked` Lines that run: 1, 2, 5, 6.
2. `six` Lines that run: 1, 2, 3.
3. `empty` Lines that run: 1, 2, 5.
4. `18` Lines that run: 1, 2, 5, 6.
5. `warm` / `hot` Lines that run: 1, 2, 3, 4, 5.
6. `B` Lines that run: 1, 2, 4, 5, 8.
7. `capital` Lines that run: 1, 2, 4, 5.
8. `not leap` Lines that run: 1, 2, 4, 5.

## Sheet C

1. One answer (other correct programs are just as good):

   ```python
   price = float(input("Price: "))
   qty = int(input("Quantity: "))
   total = price * qty
   if total < 500:
       total = total + 50
   print("Total:", total)
   ```

   *Runs:* 120, 3 → `Total: 410.0`; 200, 3 → `Total: 600.0`.

2. One answer (other correct programs are just as good):

   ```python
   t = float(input("Temperature: "))
   if t < 0:
       print("Freezing")
   elif t < 15:
       print("Cold")
   elif t < 30:
       print("Pleasant")
   else:
       print("Hot")
   ```

   *Runs:* -2 → `Freezing`; 10 → `Cold`; 25 → `Pleasant`; 38 → `Hot`.

3. One answer (other correct programs are just as good):

   ```python
   a = float(input("a: "))
   b = float(input("b: "))
   c = float(input("c: "))
   if a <= b <= c or c <= b <= a:
       print("Middle:", b)
   elif b <= a <= c or c <= a <= b:
       print("Middle:", a)
   else:
       print("Middle:", c)
   ```

   *Runs:* 9, 4, 7 → `Middle: 7.0`; 1, 2, 3 → `Middle: 2.0`; 5, 9, 1 → `Middle: 5.0`.

4. One answer (other correct programs are just as good):

   ```python
   s = float(input("Salary: "))
   if s <= 300000:
       tax = 0
   elif s <= 700000:
       tax = (s - 300000) * 5 / 100
   else:
       tax = 20000 + (s - 700000) * 10 / 100
   print("Tax:", tax)
   ```

   *Runs:* 250000 → `Tax: 0`; 500000 → `Tax: 10000.0`; 900000 → `Tax: 40000.0`.

5. One answer (other correct programs are just as good):

   ```python
   n = float(input("n: "))
   if n < 0:
       print(-n)
   else:
       print(n)
   ```

   *Runs:* -6.5 → `6.5`; 3 → `3.0`.

