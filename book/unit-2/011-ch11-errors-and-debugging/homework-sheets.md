# Homework sheets: Chapter 11

*Chapter 11 · Practice. Three sheets without answers, to print or copy. The answers are on [their own page](homework-answer-key.md), so a teacher can keep them.*

## Sheet A: short answers (2 marks each)

1. Name the three kinds of error. For each, say whether any line runs. *(11.1)*
2. Why is a logical error harder to find than a run-time error? *(11.4)*
3. Give one line that causes a `ValueError` and one that causes a `TypeError`. *(11.3)*
4. A program prints nothing at all and shows `SyntaxError` naming line 12. Why did lines 1 to 11 not run? *(11.2)*
5. What is a test case? Why should a test include values at a limit? *(11.7)*
6. Give two ways of finding where a logical error enters a program. *(11.7)*
7. What is the difference between Step and Go in IDLE's debugger? *(11.7)*
8. Why may the mistake be on a line earlier than the one named in a traceback? *(11.6)*

## Sheet B: which kind of error? (2 marks each)

For each program, say whether it has a syntax error, a run-time error, a logical error or no error, and write what the screen shows.

1. Meant to print the price of 4 pens at ₹15.

   ```python
   print("Cost:" 4 * 15)
   ```

2. Meant to print each item's share of ₹90. Typed: 0.

   ```python
   items = int(input("Items: "))
   print(90 / items)
   ```

3. Meant to print the even numbers 2 to 8.

   ```python
   for n in range(2, 8, 2):
       print(n)
   ```

4. Meant to print the first letter of "SALE".

   ```python
   word = "SALE"
   print(word[0])
   ```

5. Meant to add the two numbers typed. Typed: 3, 4.

   ```python
   a = input("a: ")
   b = int(input("b: "))
   print(a + b)
   ```

6. Meant to print 20% of 450.

   ```python
   print(450 * 20 % 100)
   ```

7. Meant to print "Done" after the loop.

   ```python
   for i in range(2):
       print(i)
   print("Done"
   ```

8. Meant to print the stock of size M.

   ```python
   stock = {"S": 2, "M": 5}
   print(stock["M"])
   ```


## Sheet C: correct the code (3 marks each)

Rewrite each program after removing all its errors.

1. Print "Adult" for 18 or more, else "Minor".

   ```python
   age = input("Age: ")
   if age >= 18
       print("Adult")
   else:
       print("Minor")
   ```

2. Print the sum of 1 to 10.

   ```python
   total = 0
   for i in range(1, 10):
       total = total + i
   Print(total)
   ```

3. Print the bill for a quantity at ₹250 each.

   ```python
   qty = int(input("Qty: ")
   bill = qty * 250
   print("Bill:", Bill)
   ```

4. Count the vowels in a word.

   ```python
   word = input("Word: ")
   count = 0
   for ch in word:
       if ch in "aeiou"
           count = count + 1
   print(count)
   ```

5. Print the numbers typed until 0, then their count.

   ```python
   count = 0
   while True:
       n = int(input("n: "))
       if n == 0
           break
       count = count + 1
   print("Count:" count)
   ```

