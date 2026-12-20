# Practice: NCERT's loop exercises, answered

*Chapter 10 · Practice, for teachers and students. The loop questions at the end of NCERT Class XI chapter 6 ("Flow of Control"), in our own words, each answered and every answer run in Python. The numbers are NCERT's.*

## Questions

**2. What is `range()` for? Give one example.** It gives the whole numbers a `for` loop takes, from a start, by a step, up to but not including a stop: `for i in range(1, 6):` takes 1 to 5 (section 10.4).

**3. Show the difference between `break` and `continue` with examples.** `break` leaves the whole loop; `continue` ends only the current iteration (section 10.7):

<div class="grid" markdown>

```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)
```

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

</div>

The first prints 1, 2; the second 1, 2, 4, 5.

**4. What is an infinite loop? Give one example.** A loop whose test never becomes false, so it never stops by itself: `while True: print("again")`, or a `while` whose update is missing (section 10.3).

## 5. The output of six program segments (each run)

**(i)**

<div class="grid" markdown>

```python
a = 110
while a > 100:
    print(a)
    a -= 2
```

```text
110
108
106
104
102
```

</div>

**(ii)**

<div class="grid" markdown>

```python
for i in range(20, 30, 2):
    print(i)
```

```text
20
22
24
26
28
```

</div>

**(iii)**

<div class="grid" markdown>

```python
country = 'INDIA'
for i in country:
    print(i)
```

```text
I
N
D
I
A
```

</div>

**(iv)**

<div class="grid" markdown>

```python
i = 0; sum = 0
while i < 9:
    if i % 4 == 0:
        sum = sum + i
    i = i + 2
print(sum)
```

```text
12
```

</div>

**(v)**

<div class="grid" markdown>

```python
for x in range(1, 4):
    for y in range(2, 5):
        if x * y > 10:
            break
        print(x * y)
```

```text
2
3
4
4
6
8
6
9
```

</div>

**(vi)**

<div class="grid" markdown>

```python
var = 7
while var > 0:
    print('Current variable value: ', var)
    var = var - 1
    if var == 3:
        break
    else:
        if var == 6:
            var = var - 1
            continue
    print("Good bye!")
```

```text
Current variable value:  7
Current variable value:  5
Good bye!
Current variable value:  4
```

</div>

In (iv), `sum` is used as a variable name; it works, but it hides Python's built-in function `sum()`: better a name such as `total`. In (vi), trace the value of `var` carefully: the `continue` after 6 skips "Good bye!".

## Programming exercises (the loop ones)

**2. Print the multiplication table of a number typed by the user.**

```python
n = int(input("Number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)
```

*Output (typed: 6):*

```text
Number: 6
6 x 1 = 6
6 x 2 = 12
6 x 3 = 18
6 x 4 = 24
6 x 5 = 30
6 x 6 = 36
6 x 7 = 42
6 x 8 = 48
6 x 9 = 54
6 x 10 = 60
```

**3. Print the smallest and the largest of five numbers typed by the user.**

```python
big = small = float(input("Number: "))
for i in range(4):
    x = float(input("Number: "))
    if x > big:
        big = x
    if x < small:
        small = x
print("Smallest:", small, "Largest:", big)
```

*Output (typed: 7, -2, 15, 3, 8):*

```text
Number: 7
Number: -2
Number: 15
Number: 3
Number: 8
Smallest: -2.0 Largest: 15.0
```

**5. Print the sequence −5, 10, −15, 20, −25, … up to n terms (n typed by the user).**

```python
n = int(input("Terms: "))
sign = -1
for i in range(1, n + 1):
    print(sign * 5 * i, end=" ")
    sign = -sign
print()
```

*Output (typed: 6):*

```text
Terms: 6
-5 10 -15 20 -25 30
```

**6. Print the sum 1 + 1/8 + 1/27 + … + 1/n³ (n typed by the user).**

```python
n = int(input("n: "))
total = 0
for i in range(1, n + 1):
    total = total + 1 / i ** 3
print("Sum:", total)
```

*Output (typed: 4):*

```text
n: 4
Sum: 1.177662037037037
```

**7. Print the sum of the digits of a whole number typed by the user.**

```python
n = int(input("Number: "))
total = 0
while n > 0:
    total = total + n % 10
    n = n // 10
print("Sum of digits:", total)
```

*Output (typed: 4721):*

```text
Number: 4721
Sum of digits: 14
```

**8. Check whether a number typed by the user is a palindrome.**

```python
n = int(input("Number: "))
rev = 0
m = n
while m > 0:
    rev = rev * 10 + m % 10
    m = m // 10
if rev == n:
    print(n, "is a palindrome")
else:
    print(n, "is not a palindrome")
```

*Output (typed: 12321):*

```text
Number: 12321
12321 is a palindrome
```

**9. The four patterns.** Two are NCERT's own shapes, the number pyramid 1 / 2 1 2 / 3 2 1 2 3 and the hollow diamond: both are printed in the book, with their answers (Chapter 10, Q26 and Q29), and their flowcharts are on [the flowcharts page](practice-flowcharts-of-the-programs.md#q26). The star and number triangles are on [the patterns page](more-10-8-patterns.md).

Exercises 1, 4 and 10 of the same list (driving licence, leap year, grades) use `if`, not loops: they are on Chapter 9's pages.

---

*Every output on this page was made by running Python 3.12.0.*
