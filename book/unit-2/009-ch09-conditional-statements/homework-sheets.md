# Homework sheets: Chapter 9

*Chapter 9 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. Name the three kinds of flow of control and give the Python statement for each. *(9.1)*
2. When is `pass` useful? Give an example. *(9.2)*
3. Why do we not write `if member == True:`? *(9.4)*
4. A table says "60 to 75: C, 75 to 90: B". What must you decide before writing the program? *(9.5)*
5. Rewrite without nesting: `if a > 0:` / `    if b > 0:` / `        print("both")`. *(9.6)*
6. Write a condition that is true when `n` is a two-digit positive number. *(9.7)*
7. Why must a divisibility program test `d == 0` first? *(9.8)*
8. Give one reason to store a long condition in a named variable. *(9.7)*

## Sheet B: predict the output (2 marks each)

For each program, write its output and the numbers of the lines that run.

1. 

   ```python
   p = 45
   if p >= 50:
       print("pass")
   else:
       print("try again")
   print("checked")
   ```

2. 

   ```python
   n = 18
   if n % 2 == 0 and n % 3 == 0:
       print("six")
   elif n % 2 == 0:
       print("two")
   else:
       print("other")
   ```

3. 

   ```python
   x = 0
   if x:
       print("set")
   else:
       print("empty")
   ```

4. 

   ```python
   a, b = 4, 9
   if a > b:
       big = a
   else:
       big = b
   print(big * 2)
   ```

5. 

   ```python
   t = 31
   if t > 25:
       print("warm")
   if t > 30:
       print("hot")
   ```

6. 

   ```python
   m = 70
   if m >= 90:
       print("A")
   elif m >= 60:
       if m >= 75:
           print("B+")
       else:
           print("B")
   else:
       print("C")
   ```

7. 

   ```python
   c = "K"
   if "a" <= c <= "z":
       print("small")
   elif "A" <= c <= "Z":
       print("capital")
   ```

8. 

   ```python
   y = 2100
   if y % 400 == 0:
       print("leap")
   elif y % 100 == 0:
       print("not leap")
   elif y % 4 == 0:
       print("leap")
   ```


## Sheet C: write the program (3 marks each)

1. Read the price and the quantity; print the total, with a ₹50 handling charge only if the total is below ₹500.
2. Read a temperature in °C and print "Freezing" (below 0), "Cold" (below 15), "Pleasant" (below 30) or "Hot".
3. Read three numbers and print the middle one (the one neither largest nor smallest).
4. Read a salary; tax is 0 up to ₹3 lakh, 5% of the part above ₹3 lakh up to ₹7 lakh, and ₹20000 plus 10% of the part above ₹7 lakh. Print the tax.
5. Read a number and print its absolute value without using `abs()`, using `if`–`else`.
