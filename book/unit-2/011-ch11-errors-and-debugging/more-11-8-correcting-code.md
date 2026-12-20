# Online for 11.8: correcting code in the exam

*Chapter 11 · section 11.8. Thirty more "rewrite the code after removing the errors" questions, each answer with the corrections underlined and the kind of each error; the papers' "syntax errors" that are not syntax errors; the flowcharts of the worked examples.*

**How these were checked.** Each corrected program was run with the input shown and gives the right answer. The kind of each error was found by running the program with **only that mistake** left in: if Python refuses to start, it is a syntax error; if it stops with a message, a run-time error; if it ends with a wrong answer, a logical error.

## Explained: The papers' "syntax errors"

The question often says "remove the **syntax** errors", but the code usually hides run-time errors too. These lines come from school papers (rewritten); each was run:

| Line in the question | What Python 3.12 really does | The correction |
|---|---|---|
| `x = input("x: ") ⏎ print(abs(x))` | Run-time error: `TypeError: bad operand type for abs(): 'str'` | `x = int(input("x: "))` |
| `Num = int(rawinput("Num: "))` | Run-time error: `NameError: name 'rawinput' is not defined` | `input` |
| `Print("Done")` | Run-time error: `NameError: name 'Print' is not defined. Did you mean: 'print'?` | `print` |
| `30 = num` | Syntax error: `SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?` | `num = 30` |
| `IF k % 4 == 0:` | Syntax error: `SyntaxError: invalid syntax` | `if` |
| `for i in range[0, 11]:` | Run-time error: `TypeError: type 'range' is not subscriptable` | `range(0, 11)` |
| `x = int("Enter x: ")` | Run-time error: `ValueError: invalid literal for int() with base 10: 'Enter x: '` | `x = int(input("Enter x: "))` |

Correct every error you find, whatever its kind; that is what the marking scheme rewards.

<style>.c11-fix{text-decoration:underline;text-decoration-color:#C55A11;text-decoration-thickness:2px;color:#C55A11;font-weight:700}</style>

**Eight questions to ask of every line.** The figure of section 11.8 (Figure 11.7), larger: the checklist for a "rewrite the code" question.

![Eight questions to ask of every line of a "rewrite the code" question](../../assets/images/ch11/c11-w3-eight-questions-v5-2.png){ width="760" }

## Practice: Thirty more "rewrite the code" questions

Try each before you open its answer.

### Question 1

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a number and print its square.

```text
 1  n = int(input("Number: ")
 2  Print("Square:", n * n)
```

??? note "Answer 1"

    <pre class="c11-fixed"><code>n = int(input(&quot;Number: &quot;)<u class="c11-fix">)</u>
    <u class="c11-fix">p</u>rint(&quot;Square:&quot;, n * n)</code></pre>
    
    *Output (typed: 7):*
    
    ```text
    Number: 7
    Square: 49
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `n = int(input("Number: ")` | `n = int(input("Number: "))` | syntax: `SyntaxError: '(' was never closed` |
    | 2 | `Print(` | `print(` | run-time: `NameError: name 'Print' is not defined. Did you mean: 'print'?` |
    

### Question 2

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read two numbers and print the larger.

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  if a > b
 4      print("Larger:", a)
 5  Else:
 6      print("Larger:", b)
```

??? note "Answer 2"

    <pre class="c11-fixed"><code>a = int(input(&quot;a: &quot;))
    b = int(input(&quot;b: &quot;))
    if a &gt; b<u class="c11-fix">:</u>
        print(&quot;Larger:&quot;, a)
    <u class="c11-fix">e</u>lse:
        print(&quot;Larger:&quot;, b)</code></pre>
    
    *Output (typed: 8, 13):*
    
    ```text
    a: 8
    b: 13
    Larger: 13
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `if a > b` | `if a > b:` | syntax: `SyntaxError: expected ':'` |
    | 5 | `Else:` | `else:` | syntax: `SyntaxError: invalid syntax` |
    

### Question 3

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print the numbers 1 to 5.

```text
 1  for i in range(1, 6)
 2      print(j)
```

??? note "Answer 3"

    <pre class="c11-fixed"><code>for i in range(1, 6)<u class="c11-fix">:</u>
        print(<u class="c11-fix">i</u>)</code></pre>
    
    *Output:*
    
    ```text
    1
    2
    3
    4
    5
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `for i in range(1, 6)` | `for i in range(1, 6):` | syntax: `SyntaxError: expected ':'` |
    | 2 | `print(j)` | `print(i)` | run-time: `NameError: name 'j' is not defined` |
    

### Question 4

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read the marks and print Pass from 33, else Fail.

```text
 1  marks = int(input("Marks: "))
 2  if marks => 33:
 3      print("Pass)
 4  else:
 5      print("Fail")
```

??? note "Answer 4"

    <pre class="c11-fixed"><code>marks = int(input(&quot;Marks: &quot;))
    <u class="c11-fix">if marks &gt;= 33:</u>
        print(&quot;Pass<u class="c11-fix">&quot;</u>)
    else:
        print(&quot;Fail&quot;)</code></pre>
    
    *Output (typed: 33):*
    
    ```text
    Marks: 33
    Pass
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `if marks => 33:` | `if marks >= 33:` | syntax: `SyntaxError: invalid syntax` |
    | 3 | `print("Pass)` | `print("Pass")` | syntax: `SyntaxError: unterminated string literal (detected at line 3)` |
    

### Question 5

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a price and print the price with 18% GST.

```text
 1  price = input("Price: ")
 2  gst = price * 18 / 100
 3  print("With GST:" price + gst)
```

??? note "Answer 5"

    <pre class="c11-fixed"><code>price = <u class="c11-fix">float(</u>input(&quot;Price: &quot;)<u class="c11-fix">)</u>
    gst = price * 18 / 100
    print(&quot;With GST:&quot;<u class="c11-fix">,</u> price + gst)</code></pre>
    
    *Output (typed: 500):*
    
    ```text
    Price: 500
    With GST: 590.0
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `price = input("Price: ")` | `price = float(input("Price: "))` | run-time: `TypeError: unsupported operand type(s) for /: 'str' and 'int'` |
    | 3 | `print("With GST:" price + gst)` | `print("With GST:", price + gst)` | syntax: `SyntaxError: invalid syntax. Perhaps you forgot a comma?` |
    

### Question 6

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print the sum of the even numbers from 2 to 10.

```text
 1  total = 0
 2  for i in range(2, 10, 2):
 3      total = total + i
 4  print("Sum:", Total)
```

??? note "Answer 6"

    <pre class="c11-fixed"><code>total = 0
    for i in range(2, 1<u class="c11-fix">1</u>, 2):
        total = total + i
    print(&quot;Sum:&quot;, <u class="c11-fix">t</u>otal)</code></pre>
    
    *Output:*
    
    ```text
    Sum: 30
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `for i in range(2, 10, 2):` | `for i in range(2, 11, 2):` | logical: a wrong answer, no message |
    | 4 | `print("Sum:", Total)` | `print("Sum:", total)` | run-time: `NameError: name 'Total' is not defined. Did you mean: 'total'?` |
    

### Question 7

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a number and say whether it is positive, negative or zero.

```text
 1  n = int(input("n: "))
 2  if n > 0:
 3      print("Positive")
 4  else if n < 0:
 5      print("Negative")
 6  else
 7      print("Zero")
```

??? note "Answer 7"

    <pre class="c11-fixed"><code>n = int(input(&quot;n: &quot;))
    if n &gt; 0:
        print(&quot;Positive&quot;)
    <u class="c11-fix">elif n &lt; 0:</u>
        print(&quot;Negative&quot;)
    else<u class="c11-fix">:</u>
        print(&quot;Zero&quot;)</code></pre>
    
    *Output (typed: -4):*
    
    ```text
    n: -4
    Negative
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 4 | `else if n < 0:` | `elif n < 0:` | syntax: `SyntaxError: expected ':'` |
    | 6 | `else` | `else:` | syntax: `SyntaxError: expected ':'` |
    

### Question 8

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print 10, 8, 6, 4, 2.

```text
 1  n = 10
 2  while n > 0
 3      print(n)
 4      n = n - 2
```

??? note "Answer 8"

    <pre class="c11-fixed"><code>n = 10
    while n &gt; 0<u class="c11-fix">:</u>
        print(n)
        n = n - 2</code></pre>
    
    *Output:*
    
    ```text
    10
    8
    6
    4
    2
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `while n > 0` | `while n > 0:` | syntax: `SyntaxError: expected ':'` |
    

### Question 9

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read the length and breadth of a rectangle; print its area.

```text
 1  length = float(input("Length: "))
 2  breadth = float(input("Breadth: "))
 3  area = 2 * (length + breadth)
 4  print("Area:", Area)
```

??? note "Answer 9"

    <pre class="c11-fixed"><code>length = float(input(&quot;Length: &quot;))
    breadth = float(input(&quot;Breadth: &quot;))
    <u class="c11-fix">area = length * breadth</u>
    print(&quot;Area:&quot;, <u class="c11-fix">a</u>rea)</code></pre>
    
    *Output (typed: 10, 5):*
    
    ```text
    Length: 10
    Breadth: 5
    Area: 50.0
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `area = 2 * (length + breadth)` | `area = length * breadth` | logical: a wrong answer, no message |
    | 4 | `print("Area:", Area)` | `print("Area:", area)` | run-time: `NameError: name 'Area' is not defined. Did you mean: 'area'?` |
    

### Question 10

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print the multiplication table of 7, from 7 × 1 to 7 × 10.

```text
 1  for i in range(1, 10):
 2      print(7, "x", i, "=" 7 * i)
```

??? note "Answer 10"

    <pre class="c11-fixed"><code>for i in range(1, 1<u class="c11-fix">1</u>):
        print(7, &quot;x&quot;, i, &quot;=&quot;<u class="c11-fix">,</u> 7 * i)</code></pre>
    
    *Output:*
    
    ```text
    7 x 1 = 7
    7 x 2 = 14
    7 x 3 = 21
    7 x 4 = 28
    7 x 5 = 35
    7 x 6 = 42
    7 x 7 = 49
    7 x 8 = 56
    7 x 9 = 63
    7 x 10 = 70
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `for i in range(1, 10):` | `for i in range(1, 11):` | logical: a wrong answer, no message |
    | 2 | `print(7, "x", i, "=" 7 * i)` | `print(7, "x", i, "=", 7 * i)` | syntax: `SyntaxError: invalid syntax. Perhaps you forgot a comma?` |
    

### Question 11

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read three marks and print their average.

```text
 1  a = int(input("a: "))
 2  b = int(input("b: "))
 3  c = input("c: ")
 4  print("Average:", a + b + c / 3)
```

??? note "Answer 11"

    <pre class="c11-fixed"><code>a = int(input(&quot;a: &quot;))
    b = int(input(&quot;b: &quot;))
    c = <u class="c11-fix">int(</u>input(&quot;c: &quot;)<u class="c11-fix">)</u>
    print(&quot;Average:&quot;, <u class="c11-fix">(</u>a + b + c<u class="c11-fix">)</u> / 3)</code></pre>
    
    *Output (typed: 45, 38, 50):*
    
    ```text
    a: 45
    b: 38
    c: 50
    Average: 44.333333333333336
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `c = input("c: ")` | `c = int(input("c: "))` | run-time: `TypeError: unsupported operand type(s) for +: 'int' and 'str'` |
    | 4 | `print("Average:", a + b + c / 3)` | `print("Average:", (a + b + c) / 3)` | logical: a wrong answer, no message |
    

### Question 12

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Count the vowels in a word typed by the user.

```text
 1  word = input("Word: ")
 2  count = 0
 3  for ch in word
 4      if ch in "aeiou":
 5          count == count + 1
 6  print("Vowels:", count)
```

??? note "Answer 12"

    <pre class="c11-fixed"><code>word = input(&quot;Word: &quot;)
    count = 0
    for ch in word<u class="c11-fix">:</u>
        if ch in &quot;aeiou&quot;:
            <u class="c11-fix">count = count + 1</u>
    print(&quot;Vowels:&quot;, count)</code></pre>
    
    *Output (typed: education):*
    
    ```text
    Word: education
    Vowels: 5
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `for ch in word` | `for ch in word:` | syntax: `SyntaxError: expected ':'` |
    | 5 | `count == count + 1` | `count = count + 1` | logical: a wrong answer, no message |
    

### Question 13

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read n and print n! (1 × 2 × … × n).

```text
 1  n = int(input("n: "))
 2  fact = 0
 3  for i in range(1, n + 1)
 4      fact = fact * i
 5  print("Factorial:", fact)
```

??? note "Answer 13"

    <pre class="c11-fixed"><code>n = int(input(&quot;n: &quot;))
    fact = <u class="c11-fix">1</u>
    for i in range(1, n + 1)<u class="c11-fix">:</u>
        fact = fact * i
    print(&quot;Factorial:&quot;, fact)</code></pre>
    
    *Output (typed: 5):*
    
    ```text
    n: 5
    Factorial: 120
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `fact = 0` | `fact = 1` | logical: a wrong answer, no message |
    | 3 | `for i in range(1, n + 1)` | `for i in range(1, n + 1):` | syntax: `SyntaxError: expected ':'` |
    

### Question 14

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a year and say whether it is a leap year.

```text
 1  y = int(input("Year: "))
 2  if y % 4 == 0:
 3      print("Leap year")
 4  Else:
 5      print("Not a leap year")
```

??? note "Answer 14"

    <pre class="c11-fixed"><code>y = int(input(&quot;Year: &quot;))
    if <u class="c11-fix">(</u>y % 4 == 0<u class="c11-fix"> and y % 100 != 0) or y % 400 == 0</u>:
        print(&quot;Leap year&quot;)
    <u class="c11-fix">e</u>lse:
        print(&quot;Not a leap year&quot;)</code></pre>
    
    *Output (typed: 1900):*
    
    ```text
    Year: 1900
    Not a leap year
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `if y % 4 == 0:` | `if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0:` | logical: a wrong answer, no message |
    | 4 | `Else:` | `else:` | syntax: `SyntaxError: invalid syntax` |
    

### Question 15

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print the digits of 4721 from the last one.

```text
 1  n = 4721
 2  while n > 0:
 3      print(n % 10
 4      n = n / 10
```

??? note "Answer 15"

    <pre class="c11-fixed"><code>n = 4721
    while n &gt; 0:
        print(n % 10<u class="c11-fix">)</u>
        n = n /<u class="c11-fix">/</u> 10</code></pre>
    
    *Output:*
    
    ```text
    1
    2
    7
    4
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `print(n % 10` | `print(n % 10)` | syntax: `SyntaxError: '(' was never closed` |
    | 4 | `n = n / 10` | `n = n // 10` | logical: a wrong answer, no message |
    

### Question 16

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a word and print it with its length.

```text
 1  word = input("Word: ")
 2  Print(word, "has", len(word) "letters")
```

??? note "Answer 16"

    <pre class="c11-fixed"><code>word = input(&quot;Word: &quot;)
    <u class="c11-fix">p</u>rint(word, &quot;has&quot;, len(word)<u class="c11-fix">,</u> &quot;letters&quot;)</code></pre>
    
    *Output (typed: Python):*
    
    ```text
    Word: Python
    Python has 6 letters
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `print(word, "has", len(word) "letters")` | `print(word, "has", len(word), "letters")` | syntax: `SyntaxError: invalid syntax. Perhaps you forgot a comma?` |
    | 2 | `Print` | `print` | run-time: `NameError: name 'Print' is not defined. Did you mean: 'print'?` |
    

### Question 17

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read the price of 4 items and print the total.

```text
 1  total = 0
 2  for i in range(4):
 3      price = float(input("Price: ")
 4      total = total + price
 5      print("Total:", total)
```

??? note "Answer 17"

    <pre class="c11-fixed"><code>total = 0
    for i in range(4):
        price = float(input(&quot;Price: &quot;)<u class="c11-fix">)</u>
        total = total + price
    <u class="c11-fix">print(&quot;Total:&quot;, total)</u></code></pre>
    
    *Output (typed: 100, 200, 300, 400):*
    
    ```text
    Price: 100
    Price: 200
    Price: 300
    Price: 400
    Total: 1000.0
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 5 | `print("Total:", total)` | `print("Total:", total)` | logical: a wrong answer, no message |
    | 3 | `price = float(input("Price: ")` | `price = float(input("Price: "))` | syntax: `SyntaxError: '(' was never closed` |
    

### Question 18

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a number and print whether it is divisible by 7.

```text
 1  n = int(input("n: "))
 2  If n % 7 = 0:
 3      print("Divisible by 7")
 4  else:
 5      print("Not divisible by 7")
```

??? note "Answer 18"

    <pre class="c11-fixed"><code>n = int(input(&quot;n: &quot;))
    <u class="c11-fix">i</u>f n % 7 =<u class="c11-fix">=</u> 0:
        print(&quot;Divisible by 7&quot;)
    else:
        print(&quot;Not divisible by 7&quot;)</code></pre>
    
    *Output (typed: 49):*
    
    ```text
    n: 49
    Divisible by 7
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `if n % 7 = 0:` | `if n % 7 == 0:` | syntax: `SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?` |
    | 2 | `If` | `if` | syntax: `SyntaxError: invalid syntax` |
    

### Question 19

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print the squares of 1 to 5 on one line.

```text
 1  for i in range(1, 6)
 2      print(i ** i, end=" ")
 3  print()
```

??? note "Answer 19"

    <pre class="c11-fixed"><code>for i in range(1, 6)<u class="c11-fix">:</u>
        <u class="c11-fix">print(i * i,</u> end=&quot; &quot;)
    print()</code></pre>
    
    *Output:*
    
    ```text
    1 4 9 16 25
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `for i in range(1, 6)` | `for i in range(1, 6):` | syntax: `SyntaxError: expected ':'` |
    | 2 | `print(i ** i,` | `print(i * i,` | logical: a wrong answer, no message |
    

### Question 20

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read the temperature in °C and print it in °F.

```text
 1  c = float(input("Celsius: "))
 2  f = c * 9 / (5 + 32)
 3  print("Fahrenheit:", F)
```

??? note "Answer 20"

    <pre class="c11-fixed"><code>c = float(input(&quot;Celsius: &quot;))
    <u class="c11-fix">f = c * 9 / 5 + 32</u>
    print(&quot;Fahrenheit:&quot;, <u class="c11-fix">f</u>)</code></pre>
    
    *Output (typed: 100):*
    
    ```text
    Celsius: 100
    Fahrenheit: 212.0
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `f = c * 9 / (5 + 32)` | `f = c * 9 / 5 + 32` | logical: a wrong answer, no message |
    | 3 | `print("Fahrenheit:", F)` | `print("Fahrenheit:", f)` | run-time: `NameError: name 'F' is not defined. Did you mean: 'f'?` |
    

### Question 21

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read 5 numbers and print how many are even.

```text
 1  count = 0
 2  for i in range(5):
 3      n = int(input("n: "))
 4      if n % 2 == 0
 5          count = count + 1
 6  print("Even:", count
```

??? note "Answer 21"

    <pre class="c11-fixed"><code>count = 0
    for i in range(5):
        n = int(input(&quot;n: &quot;))
        if n % 2 == 0<u class="c11-fix">:</u>
            count = count + 1
    print(&quot;Even:&quot;, count<u class="c11-fix">)</u></code></pre>
    
    *Output (typed: 4, 7, 10, 3, 8):*
    
    ```text
    n: 4
    n: 7
    n: 10
    n: 3
    n: 8
    Even: 3
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 4 | `if n % 2 == 0` | `if n % 2 == 0:` | syntax: `SyntaxError: expected ':'` |
    | 6 | `print("Even:", count` | `print("Even:", count)` | syntax: `SyntaxError: '(' was never closed` |
    

### Question 22

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read the marks and print the grade: A from 75, B from 40, C below.

```text
 1  m = int(input("Marks: "))
 2  if m >= 75:
 3      print("A")
 4  if m >= 40:
 5      print("B")
 6  else
 7      print("C")
```

??? note "Answer 22"

    <pre class="c11-fixed"><code>m = int(input(&quot;Marks: &quot;))
    if m &gt;= 75:
        print(&quot;A&quot;)
    <u class="c11-fix">el</u>if m &gt;= 40:
        print(&quot;B&quot;)
    else<u class="c11-fix">:</u>
        print(&quot;C&quot;)</code></pre>
    
    *Output (typed: 80):*
    
    ```text
    Marks: 80
    A
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 4 | `if m >= 40:` | `elif m >= 40:` | logical: a wrong answer, no message |
    | 6 | `else` | `else:` | syntax: `SyntaxError: expected ':'` |
    

### Question 23

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print the first 6 terms of 1, 2, 4, 8, …

```text
 1  term = 1
 2  for i in range[6]:
 3      print(term)
 4      term = term + 2
```

??? note "Answer 23"

    <pre class="c11-fixed"><code>term = 1
    for i in range<u class="c11-fix">(</u>6<u class="c11-fix">)</u>:
        print(term)
        term = term <u class="c11-fix">*</u> 2</code></pre>
    
    *Output:*
    
    ```text
    1
    2
    4
    8
    16
    32
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 4 | `term = term + 2` | `term = term * 2` | logical: a wrong answer, no message |
    | 2 | `for i in range[6]:` | `for i in range(6):` | run-time: `TypeError: type 'range' is not subscriptable` |
    

### Question 24

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a number and print its absolute value without abs().

```text
 1  n = int(input("n: "))
 2  if n < 0:
 3      n = *-1
 4  print("Absolute value:" n)
```

??? note "Answer 24"

    <pre class="c11-fixed"><code>n = int(input(&quot;n: &quot;))
    if n &lt; 0:
        <u class="c11-fix">n = -n</u>
    print(&quot;Absolute value:&quot;<u class="c11-fix">,</u> n)</code></pre>
    
    *Output (typed: -12):*
    
    ```text
    n: -12
    Absolute value: 12
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `n = *-1` | `n = -n` | syntax: `SyntaxError: can't use starred expression here` |
    | 4 | `print("Absolute value:" n)` | `print("Absolute value:", n)` | syntax: `SyntaxError: invalid syntax. Perhaps you forgot a comma?` |
    

### Question 25

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a number and print the sum of its digits.

```text
 1  n = input("n: ")
 2  s = 0
 3  while n > 0
 4      s = s + n % 10
 5      n = n // 10
 6  print("Sum of digits:", s)
```

??? note "Answer 25"

    <pre class="c11-fixed"><code>n = <u class="c11-fix">int(</u>input(&quot;n: &quot;)<u class="c11-fix">)</u>
    s = 0
    while n &gt; 0<u class="c11-fix">:</u>
        s = s + n % 10
        n = n // 10
    print(&quot;Sum of digits:&quot;, s)</code></pre>
    
    *Output (typed: 4721):*
    
    ```text
    n: 4721
    Sum of digits: 14
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `n = input("n: ")` | `n = int(input("n: "))` | run-time: `TypeError: '>' not supported between instances of 'str' and 'int'` |
    | 3 | `while n > 0` | `while n > 0:` | syntax: `SyntaxError: expected ':'` |
    

### Question 26

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Print each letter of "CBSE" on its own line.

```text
 1  word = "CBSE
 2  for letter in word:
 3      print(Letter)
```

??? note "Answer 26"

    <pre class="c11-fixed"><code>word = &quot;CBSE<u class="c11-fix">&quot;</u>
    for letter in word:
        print(<u class="c11-fix">l</u>etter)</code></pre>
    
    *Output:*
    
    ```text
    C
    B
    S
    E
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `word = "CBSE` | `word = "CBSE"` | syntax: `SyntaxError: unterminated string literal (detected at line 1)` |
    | 3 | `print(Letter)` | `print(letter)` | run-time: `NameError: name 'Letter' is not defined. Did you mean: 'letter'?` |
    

### Question 27

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read the bill amount and give 10% off when it is ₹1000 or more.

```text
 1  bill = float(input("Bill: "))
 2  if bill > 1000:
 3      bill - bill * 10 / 100
 4  print("To pay:", bill)
```

??? note "Answer 27"

    <pre class="c11-fixed"><code>bill = float(input(&quot;Bill: &quot;))
    if bill &gt;<u class="c11-fix">=</u> 1000:
       <u class="c11-fix"> bill =</u> bill - bill * 10 / 100
    print(&quot;To pay:&quot;, bill)</code></pre>
    
    *Output (typed: 1000):*
    
    ```text
    Bill: 1000
    To pay: 900.0
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 2 | `if bill > 1000:` | `if bill >= 1000:` | logical: a wrong answer, no message |
    | 3 | `bill - bill * 10 / 100` | `bill = bill - bill * 10 / 100` | logical: a wrong answer, no message |
    

### Question 28

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read a number n and print the sum 1 + 1/2 + … + 1/n.

```text
 1  n = int(input("n: "))
 2  total = 0
 3  for i in range(1, n + 1)
 4      total = total + 1 // i
 5  print("Sum:", total)
```

??? note "Answer 28"

    <pre class="c11-fixed"><code>n = int(input(&quot;n: &quot;))
    total = 0
    for i in range(1, n + 1)<u class="c11-fix">:</u>
        <u class="c11-fix">total = total + 1 / i</u>
    print(&quot;Sum:&quot;, total)</code></pre>
    
    *Output (typed: 4):*
    
    ```text
    n: 4
    Sum: 2.083333333333333
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 4 | `total = total + 1 // i` | `total = total + 1 / i` | logical: a wrong answer, no message |
    | 3 | `for i in range(1, n + 1)` | `for i in range(1, n + 1):` | syntax: `SyntaxError: expected ':'` |
    

### Question 29

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read two numbers and print their quotient, but not when the second is 0.

```text
 1  a = float(input("a: "))
 2  b = float(input("b: "))
 3  if b != 0
 4      print("Quotient:", a / b)
 5  else:
 6      print("Cannot divide by 0)
```

??? note "Answer 29"

    <pre class="c11-fixed"><code>a = float(input(&quot;a: &quot;))
    b = float(input(&quot;b: &quot;))
    if b != 0<u class="c11-fix">:</u>
        print(&quot;Quotient:&quot;, a / b)
    else:
        print(&quot;Cannot divide by 0<u class="c11-fix">&quot;</u>)</code></pre>
    
    *Output (typed: 9, 0):*
    
    ```text
    a: 9
    b: 0
    Cannot divide by 0
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 3 | `if b != 0` | `if b != 0:` | syntax: `SyntaxError: expected ':'` |
    | 6 | `print("Cannot divide by 0)` | `print("Cannot divide by 0")` | syntax: `SyntaxError: unterminated string literal (detected at line 6)` |
    

### Question 30

Rewrite the following code after removing the errors. Underline each correction. *The program should:* Read 3 numbers and print the largest.

```text
 1  big = 0
 2  for i in range(2)
 3      n = int(input("n: "))
 4      if n > big:
 5          big = n
 6  print("Largest:", big)
```

??? note "Answer 30"

    <pre class="c11-fixed"><code>big = <u class="c11-fix">int(input(&quot;n: &quot;))</u>
    for i in range(2)<u class="c11-fix">:</u>
        n = int(input(&quot;n: &quot;))
        if n &gt; big:
            big = n
    print(&quot;Largest:&quot;, big)</code></pre>
    
    *Output (typed: -5, -2, -9):*
    
    ```text
    n: -5
    n: -2
    n: -9
    Largest: -2
    ```
    
    | Line | Was | Corrected to | Kind of error |
    |:-:|---|---|---|
    | 1 | `big = 0` | `big = int(input("n: "))` | logical: a wrong answer, no message |
    | 2 | `for i in range(2)` | `for i in range(2):` | syntax: `SyntaxError: expected ':'` |
    

## Flowcharts: the three worked examples, as given and corrected

Each worked example is printed in the book as given and corrected. The given programs never run (each has a syntax error), so they have no path: each flowchart is of the corrected program, and its table matches the boxes to the lines.

### Worked example 1 (11.8): even or odd, corrected {#we1}

*In the book: section 11.8, Worked example 1.* Read a number and print whether it is even or odd.

![Flowchart of Worked example 1 (11.8): even or odd, corrected: the path of 7 in orange](../../assets/images/ch11/c11-web-we1-path.png){ width="480" }

*The orange path is the run with the input 7.*

```text
 1  n = int(input("Enter a number: "))
 2  if n % 2 == 0:
 3      print("even")
 4  else:
 5      print("odd")
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input n | 1: `n = int(input("Enter a number: "))` |
| 3 | n % 2 == 0? | 2: `if n % 2 == 0:` |
| 4 | Print "even" | 3: `print("even")` |
| 5 | Print "odd" | 5: `print("odd")` |

*The screen for 7:*

```text
Enter a number: 7
odd
```

**Answer.** The corrected program, as printed in the book.

*Other inputs:* 10 → `even`.

### Worked example 2 (11.8): the sum of 1 to 5, corrected {#we2}

*In the book: section 11.8, Worked example 2.* Print the sum of 1 to 5.

![Flowchart of Worked example 2 (11.8): the sum of 1 to 5, corrected: its path in orange](../../assets/images/ch11/c11-web-we2-path.png){ width="480" }

*The orange path is the run of the program (it reads nothing).*

```text
 1  total = 0
 2  for i in range(1, 6):
 3      total = total + i
 4  print("Sum:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | total = 0 | 1: `total = 0` |
| 3 | i = 1 | 2: `for i in range(1, 6):` |
| 4 | i ≤ 5? | 2: `for i in range(1, 6):` |
| 5 | total = total + i | 3: `total = total + i` |
| 6 | i = i + 1 | 2: `for i in range(1, 6):` |
| 7 | Print "Sum:", total | 4: `print("Sum:", total)` |

*The screen:*

```text
Sum: 15
```

**Answer.** The corrected program, as printed in the book.

### Worked example 3 (11.8): the cost of 3 shirts, corrected {#we3}

*In the book: section 11.8, Worked example 3.* Read the price of a shirt and print the cost of 3.

![Flowchart of Worked example 3 (11.8): the cost of 3 shirts, corrected: the path of 499 in orange](../../assets/images/ch11/c11-web-we3-path.png){ width="480" }

*The orange path is the run with the input 499.*

```text
 1  price = float(input("Price: "))
 2  qty = 3
 3  total = price * qty
 4  print("Total:", total)
```

| Box | What it does | Line of the program |
|:-:|---|---|
| 2 | Input price | 1: `price = float(input("Price: "))` |
| 3 | qty = 3 total = price × qty | 2: `qty = 3`; 3: `total = price * qty` |
| 4 | Print "Total:", total | 4: `print("Total:", total)` |

*The screen for 499:*

```text
Price: 499
Total: 1497.0
```

**Answer.** The corrected program, as printed in the book.

*Other inputs:* 1299.5 → `Total: 3898.5`.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
