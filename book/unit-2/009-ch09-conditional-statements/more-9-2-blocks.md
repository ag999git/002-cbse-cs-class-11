# Online for 9.2: blocks and indentation

*Chapter 9 · section 9.2. Every indentation error run, why Python uses indentation, the Tab key, which lines print, and pass.*

## Explained: Every indentation error, run

The book lists the four indentation errors in a table (numbers 1–4 below); numbers 5–7 are the three header-line errors that papers ask most often. Here each one is run, so you see the exact message Python gives (Python 3.12.0). In every case **nothing runs**: Python checks the whole program before the first line.

| What was written | What Python says | The cure |
|---|---|---|
| 1. A header with nothing indented under it | `IndentationError: expected an indented block after 'if' statement on line 2` | Indent line 3 by four spaces; if the block has nothing to do yet, write `pass`. |
| 2. A line indented with no header above it | `IndentationError: unexpected indent` | Move line 2 back to the left edge. |
| 3. A line going back to a level that was never used | `IndentationError: unindent does not match any outer indentation level` | Line 4 is four spaces in, but the block of line 2 is eight spaces in: line the block up, all at four spaces. |
| 4. Tabs in some lines and spaces in others | `TabError: inconsistent use of tabs and spaces in indentation` | Use four spaces everywhere. (Line 3 starts with a tab, line 4 with eight spaces.) |
| 5. A missing colon | `SyntaxError: expected ':'` | Put the colon at the end of the header. |
| 6. An `else` with a condition | `SyntaxError: expected ':'` | `else` takes no condition: write `else:`. |
| 7. An `elif` after the `else` | `SyntaxError: invalid syntax` | `else` comes last: move the `elif` above it. |

The programs, with **→** standing for the tab in number 4 (a tab cannot be seen):

**1. A header with nothing indented under it.**

```python
bill = 1200
if bill > 999:
print("Free delivery")
```

**2. A line indented with no header above it.**

```python
bill = 1200
    print(bill)
```

**3. A line going back to a level that was never used.**

```python
bill = 1200
if bill > 999:
        print("Free")
    print("delivery")
```

**4. Tabs in some lines and spaces in others.**

```python
bill = 1200
if bill > 999:
→   print("Free")
        print("delivery")
```

**5. A missing colon.**

```python
bill = 1200
if bill > 999
    print("Free delivery")
```

**6. An `else` with a condition.**

```python
n = 7
if n % 2 == 0:
    print("even")
else n % 2 == 1:
    print("odd")
```

**7. An `elif` after the `else`.**

```python
n = 7
if n > 0:
    print("positive")
else:
    print("not positive")
elif n == 0:
    print("zero")
```

## Explained: Why indentation, and not brackets?

In C, C++, Java and JavaScript a block is marked by curly brackets `{ }`, and the spaces are only for people: the compiler ignores them. So a program can **look** as if a line is inside a block when it is not, and readers are misled. Python's designer chose to make the spaces themselves the rule: what you see is what runs. Two results follow. Every Python program is laid out the same way, so it is easy to read; and a wrong indentation is an error, found before the program starts, instead of a silent bug.

## Who indents the block?

You do not count the spaces yourself. In IDLE, when a line ends with a colon and you press Enter, the cursor starts the next line four spaces in. Every line you type after that keeps the same four spaces, so it is inside the block. To end the block, press Backspace once: the cursor goes back to the left edge, and the next line is outside the block and runs whatever the condition was.

![IDLE puts the cursor four spaces in after a line ending with a colon; Backspace ends the block](../../assets/images/ch09/c09-col-idle-indent.png){ width="720" }

*Left: Enter after `if marks >= 33:` and the cursor is already four spaces in. Right: the two indented lines are the block (orange band); `print("Result shown")`, at the left edge, runs for every input.*

## Explained: Editors and the Tab key

IDLE, VS Code, Thonny and Colab all put **four spaces** in when you press Tab, and they indent the next line by themselves after a line ending in a colon. Press Backspace once to go back one level. The danger is text copied from a website, a PDF or a chat: it may bring tab characters or "non-breaking spaces" with it. If a copied program stops with `TabError` or `invalid non-printable character`, delete the spaces at the start of each line and type them again.

## Practice: Which lines print?

Label every line with its **block level**: 0 for the left edge, 1 for four spaces, 2 for eight. A line of level 1 runs only when its header said true; a line of level 2 needs both headers. Predict the output first.

```python
x = 5
print("A")              # block 0: always
if x > 0:
    print("B")          # block 1: when x > 0
    if x > 10:
        print("C")      # block 2: when x > 0 and x > 10
    print("D")          # block 1 again
print("E")              # block 0 again
```

*Output:*

```text
A
B
D
E
```

"C" is missing: line 6 is at level 2, so it needs `x > 0` **and** `x > 10`, and 5 is not above 10. "D" is printed: line 7 is back at level 1, so it belongs to the first `if` only. With `x = 50` all five letters are printed; with `x = -5` only "A" and "E".

**The same program with line 7 moved four spaces to the right.** Only the spaces before line 7 changed (and its comment). Predict the output first.

```python
x = 5
print("A")              # block 0: always
if x > 0:
    print("B")          # block 1: when x > 0
    if x > 10:
        print("C")      # block 2: when x > 0 and x > 10
        print("D")      # block 2 now
print("E")              # block 0 again
```

*Output:*

```text
A
B
E
```

Now "D" is missing too: line 7 is at level 2, inside `if x > 10:`, so it runs only when x is above 10. With `x = 50` it prints A B C D E. The spaces alone decided which lines run.

## Practice: `pass` with a note

While you write a program, you often know a branch is needed before you know what it does. Write `pass` with a comment that says so; the program runs, and the comment reminds you. Many programmers start such a comment with `TODO` ("to do"), and editors can list every `TODO` in a program.

```python
bill = float(input("Bill: "))
if bill > 5000:
    pass  # TODO: a gift voucher for big bills
else:
    print("No gift")
print("Thank you")
```

*Output (typed: 6000):*

```text
Bill: 6000
Thank you
```

For 6000 the `if` block runs: `pass` does nothing, and the program goes on to the last line.

---

*Every output on this page was made by running Python 3.12.0.*
