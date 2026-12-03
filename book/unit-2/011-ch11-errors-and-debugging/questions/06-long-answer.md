# Chapter 11: Errors and Debugging: Long-answer questions (7)

*Chapter 11 · Questions (online). Four or five marks each. The difficulty (E easy, M medium, H hard) and the section of the book are given in brackets. Every output and every error message on this page was made by running Python 3.12.7.*

**Q1.** Explain the three kinds of error, with a short program for each: when it is found, what the screen shows, and who finds it. *(E · 11.1–11.5)*

**Answer.**

*Syntax error*: a line breaks a writing rule. Python finds it before any line runs, so even `"Bill"` is not printed:

```python
print("Bill")
print(450 * 3
```

```text
SyntaxError: '(' was never closed
```

*Run-time error*: a correct line cannot be carried out. The lines before it run, then the program stops:

```python
print("Bill")
qty = 0
print(1350 / qty)
```

```text
Bill
ZeroDivisionError: division by zero
```

*Logical error*: the program ends normally with a wrong answer and no message. Meant: price × quantity = 1350:

```python
price = 450
qty = 3
print("Bill:", price + qty)
```

```text
Bill: 453
```

Python finds the first two kinds and names the line; only the programmer finds the third, by testing.

**Q2.** This program is meant to print the average of n marks. Run it with 2, 40 and 50, correct the first error, and run again until it works. Name the kind of each error. *(M · 11.5)*

```text
 1  n = int(input("How many? "))
 2  total = 0
 3  for i in range(n)
 4      total = total + int(input("Mark: "))
 5  print("Average:", totl / n)
```

**Answer.** Python shows one error at a time:

1. **Run 1:** a syntax error at line 3: `SyntaxError: expected ':'`. Correct `for i in range(n)` to `for i in range(n):`.
2. **Run 2:** a run-time error at line 5: `NameError: name 'totl' is not defined. Did you mean: 'total'?`. Correct `totl / n` to `total / n`.
3. **Run 3:** it works:

```text
How many? 2
Mark: 40
Mark: 50
Average: 45.0
```

Here the third run is right: 45.0 is the average of 40 and 50. Always check the answer by hand: a program that runs can still hold a logical error.

**Q3.** Describe the method of debugging, step by step, using this program, which should print the price of ₹800 after 10% off. *(M · 11.7)*

```python
price = 800
price = price * 10 / 100
print("To pay:", price)
```

```text
To pay: 80.0
```

**Answer.**

1. **Reproduce**: run it again with the same input; it prints 80.0 each time.
2. **Locate**: by hand the answer is 800 − 80 = 720. Print `price` after line 1 (800, right) and after line 2 (80.0, wrong): the mistake is in line 2.
3. **Understand**: line 2 works out the discount, 10% of the price, not the price after it.
4. **Correct**: `price = price - price * 10 / 100`.
5. **Test again**, with more than one price (800 → 720.0; 1000 → 900.0):

```python
price = 800
price = price - price * 10 / 100
print("To pay:", price)
```

```text
To pay: 720.0
```

**Q4.** Explain how to read a traceback, using this program and its message. Where is the mistake? *(M · 11.6)*

```text
 1  marks = [45, 38, 50]
 2  count = 0
 3  total = 0
 4  for m in marks:
 5      total = total + m
 6  print("Average:", total / count)
```

```text
Traceback (most recent call last):
  File "program.py", line 6, in <module>
    print("Average:", total / count)
                      ~~~~~~^~~~~~~
ZeroDivisionError: division by zero
```

**Answer.** Read the **last line** first: `ZeroDivisionError: division by zero`, what went wrong. Then the **line number**: line 6, where Python noticed it. Then ask **why**: `count` is 0 there. Line 6 is correct; the mistake is line 2, which should count the marks (`count = len(marks)`, or `count = count + 1` inside the loop). The line named is where the problem showed itself; look above it, at where its values came from.

**Q5.** Explain how to use IDLE's debugger to watch a program's variables. Name its buttons. *(M · 11.7)*

**Answer.** In IDLE's shell choose **Debug → Debugger**: the Debug Control window opens and the shell shows `[DEBUG ON]`. Tick **Locals**. Run the program (F5): it pauses before the first line. **Step** runs the next line and pauses; **Over** runs it too, without going into a function it calls; **Out** finishes the function you are in; **Go** runs on until a breakpoint or the end; **Quit** stops the run. After each step the Locals pane shows every variable with its value (strings in quotes, so `'45'` is seen to be a string). A **breakpoint** (right-click a line, **Set Breakpoint**) lets Go run straight to that line. Turn the debugger off from the same menu.

**Q6.** A store gives 10% off on bills of ₹1000 or more. Choose test inputs for this program, run them, and find the error. *(H · 11.7)*

```python
bill = float(input("Bill: "))
if bill > 1000:
    bill = bill * 0.9
print("To pay:", bill)
```

**Answer.** Test just below the limit, at it, just above it, and an end value:

| Bill | Should print | Prints | |
|---|---|---|---|
| 999 | `To pay: 999.0` | `To pay: 999.0` | right |
| 1000 | `To pay: 900.0` | `To pay: 1000.0` | **wrong** |
| 1001 | `To pay: 900.9` | `To pay: 900.9` | right |
| 0 | `To pay: 0.0` | `To pay: 0.0` | right |

Only the test **at the limit** finds the logical error: `>` leaves out 1000 itself. Correct it to `if bill >= 1000:`. A test with an easy value such as 5000 would have passed.

**Q7.** Compare syntax, run-time and logical errors under five headings, with an example of each. *(E · 11.5)*

**Answer.**

| Basis of difference | Syntax error | Run-time error | Logical error |
|---|---|---|---|
| When found | Before any line runs | While the program runs | When the answer is checked |
| Found by | Python | Python | The programmer, by testing |
| Message | `SyntaxError`, `IndentationError` | `ZeroDivisionError`, `ValueError`, `TypeError`, `NameError` … | None |
| Lines that run | None | Those before it | All |
| Example | `print("Hi"` | `int("ten")` | `range(1, 10)` for 1 to 10 |

