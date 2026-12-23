# Online for 11.7: debugging a program

*Chapter 11 · section 11.7. IDLE's debugger step by step; code tracing compared; halving the search on a 29-line program; the troubleshooting guide by symptom; choosing test inputs.*

## Explained: IDLE's debugger, step by step

The program of section 11.4, which joins the test marks instead of adding them:

```text
 1  t1 = input("Test 1: ")
 2  t2 = input("Test 2: ")
 3  t3 = input("Test 3: ")
 4  print("Total:", t1 + t2 + t3)
```

### Step 1: Open the debugger

In the **shell** window choose **Debug → Debugger**. The shell prints `[DEBUG ON]` and the **Debug Control** window opens, with the buttons **Go, Step, Over, Out, Quit** and the boxes **Stack, Source, Locals, Globals**. Tick **Locals** if it is not ticked.

![Open the debugger: IDLE's debugger (a drawing)](../../assets/images/ch11/c11-col-dbg-1.png){ width="600" }

### Step 2: Run the program

In the **editor** window press **F5**. The program does not run at once: it pauses **before line 1**, and Debug Control shows the line it will run next.

![Run the program: IDLE's debugger (a drawing)](../../assets/images/ch11/c11-col-dbg-2.png){ width="600" }

### Step 3: Step through the lines

Press **Over** (or **Step**) to run line 1. The line asks for input, so type `45` in the shell and press Enter. The program pauses again before line 2, and the **Locals** panel now shows `t1` with the value `'45'`. Press Over twice more, typing 38 and 50.

![Step through the lines: IDLE's debugger (a drawing)](../../assets/images/ch11/c11-col-dbg-3.png){ width="600" }

### Step 4: Read the Locals panel

Before line 4, Locals shows `t1 '45'`, `t2 '38'`, `t3 '50'`: the values are in **quotes**, so they are strings. That is the bug: `+` joins strings. (Locals also lists names that Python itself makes, such as `__name__`: ignore them.)

![Read the Locals panel: IDLE's debugger (a drawing)](../../assets/images/ch11/c11-col-dbg-4.png){ width="600" }

### Step 5: Pause at one line: a breakpoint

To skip straight to a line, **right-click** it in the editor and choose **Set Breakpoint**: the line turns yellow. Run with F5 and press **Go**: the program runs until it reaches that line, and pauses there. **Clear Breakpoint** (right-click again) removes it. **Quit** stops the program at any time.

![Pause at one line: a breakpoint: IDLE's debugger (a drawing)](../../assets/images/ch11/c11-col-dbg-5.png){ width="600" }

**Step or Over?** Both run one line. On a line that **calls a function you wrote** (Class XII), **Step** goes into the function and **Over** runs the whole call at once. In Class XI programs use **Over**: it never takes you into Python's own code. **Out** finishes the function you are in.

Turn the debugger off with **Debug → Debugger** again (the shell prints `[DEBUG OFF]`).

## Explained: Code tracing, three ways compared

Following a program line by line, to see what each line does to the variables, is called **code tracing**. There are three ways to do it:

| Way | How | Best for | Its limit |
|---|---|---|---|
| A dry run with a trace table | On paper: one row per step, one column per variable | The exam; short programs; loops (the row where a value first goes wrong) | Slow for long programs; you may copy your own mistake |
| Printing values | `print()` lines at chosen places, with `type()` when the kind of value matters | Any program; finding the half where a value goes wrong | Extra lines to add and then remove |
| A debugger | IDLE: Debug → Debugger, Step/Over, Locals | Watching every variable without changing the code | Not available on paper in the exam |

## Program: Halving the search

This 29-line program works out a bill: 3 phone covers at ₹1200, 10% off, 18% GST, delivery ₹49 below ₹500, ₹100 from the wallet, then a coupon of ₹50 **off**. Its output:

```text
 1  price = 1200.0
 2  qty = 3
 3  subtotal = price * qty
 4  discount_percent = 10
 5  discount = subtotal * discount_percent / 100
 6  after_discount = subtotal - discount
 7  gst_percent = 18
 8  gst = after_discount * gst_percent / 100
 9  with_gst = after_discount + gst
10  delivery = 0
11  if with_gst < 500:
12      delivery = 49
13  bill = with_gst + delivery
14  points = int(bill // 100)
15  wallet = 200
16  use_wallet = min(wallet, 100)
17  to_pay = bill - use_wallet
18  coupon = 50
19  to_pay = to_pay + coupon
20  to_pay = round(to_pay, 2)
21  paid = 4000
22  change = round(paid - to_pay, 2)
23  print("Subtotal:", subtotal)
24  print("After discount:", after_discount)
25  print("GST:", gst)
26  print("Bill:", bill)
27  print("Points:", points)
28  print("To pay:", to_pay)
29  print("Change:", change)
```

```text
Subtotal: 3600.0
After discount: 3240.0
GST: 583.2
Bill: 3823.2
Points: 38
To pay: 3773.2
Change: 226.8
```

Worked out by hand: 3600 less 10% is 3240; with 18% GST, 3823.20; less ₹100 and ₹50, **3673.20**. The program says 3773.2: wrong by ₹100. The work is done in lines 1–22 (the rest only print). Instead of reading all 22, look at one value near the middle, then near the middle of the half that is wrong:

1. **After line 13**, near the middle of 1–22: `bill = 3823.2`. By hand, 3823.20: right. The mistake is in **14–22**.
2. **After line 18**, near the middle of 14–22: `to_pay = 3723.2`. By hand, 3823.20 less ₹100 from the wallet, 3723.20: right. The mistake is in **19–22**.
3. **After line 20**: `to_pay = 3773.2`. By hand, 3723.20 less the ₹50 coupon, 3673.20: wrong. The mistake is in **lines 19–20**.
4. Line 19 reads `to_pay = to_pay + coupon`, but a coupon is taken **off**: correct it to `to_pay = to_pay - coupon`.

Three checks found the line among 22. Each check was made here by running the first lines of the program and printing the value; in your own program, put a `print()` at the line, run, and remove it afterwards.

*After the correction the program prints:*

```text
Subtotal: 3600.0
After discount: 3240.0
GST: 583.2
Bill: 3823.2
Points: 38
To pay: 3673.2
Change: 326.8
```

## Explained: The troubleshooting guide, by symptom

| What you see | The likely cause | What to do |
|---|---|---|
| Nothing runs; a message with `^` | A syntax error | Go to the line named and the line above it; check colons, brackets, quotes, spelling, `==` |
| `IndentationError` or `TabError` | Spaces wrong at the start of a line | Four spaces for each level; no tabs; each line back at a level used above |
| It runs, then stops with a red message | A run-time error | Read the last line (what), then the line number (where); print the values used on that line |
| `NameError` for a name you are sure you made | A misspelt name, a capital letter, or the name used before it was given a value | Compare the spellings letter by letter; check the order of the lines |
| `TypeError: can only concatenate str …` | A number joined to a string with `+` | `str()` round the number, or a comma in `print()` |
| `ValueError: invalid literal for int()` | Letters, a decimal point or nothing typed where a whole number was asked | Type a whole number; use `float()` for decimals |
| It never stops | A loop whose test never becomes false | Ctrl+C; print the loop variable inside the loop; check the update |
| It prints nothing at all | The `print()` is inside an `if` or a loop that never runs | Check the test; move the `print()` to the right level |
| The same line printed many times | The `print()` is inside the loop | Move it after the loop (to the left) |
| Numbers joined, such as `453850` | `input()` not converted | `int()` or `float()` round `input()` |
| One number too few or too many | `range()` stop, or `<` for `<=` | Test with the smallest case by hand |
| A whole number where a decimal was expected | `//` used for `/` | Use `/` |
| A total that is too small | The total set to 0 inside the loop | Set it to 0 once, before the loop |
| `Pass` for 32 or `Fail` for 33 | `>` for `>=` at the edge | Test the edge values |
| The right answer for one test, wrong for others | A wrong formula that passed by luck | Test with several, unequal values |

## Practice: Choosing test inputs for three more programs

**A grade program** (A from 75, B from 40, C below 40; marks 0 to 100):

| Kind | Inputs | Why |
|---|---|---|
| Typical | 90, 60, 20 | One for each grade |
| At the edges | 75, 74, 40, 39, 0, 100 | `>` for `>=` shows only here |
| Wrong | -1, 101, `abc` | Should be refused |

**A leap-year program:**

| Kind | Inputs | Why |
|---|---|---|
| Typical | 2024 (leap), 2023 (not) | The usual cases |
| The special rule | 1900 (not), 2000 (leap) | Divisible by 100 but not 400; divisible by 400 |

**The largest of three numbers:**

| Kind | Inputs | Why |
|---|---|---|
| The largest in each place | 9 2 4, 2 9 4, 2 4 9 | Each branch runs once |
| Equal values | 5 5 5, 9 9 2 | `>` and `>=` differ here |
| Negative numbers | -5 -2 -9 | A program that starts at 0 fails |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
