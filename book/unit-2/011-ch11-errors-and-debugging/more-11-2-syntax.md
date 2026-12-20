# Online for 11.2: syntax errors

*Chapter 11 · section 11.2. Every syntax error a Class XI program meets, each with Python's message and the cure; why it is also called a compile-time error; how IDLE warns you before you run.*

## Explained: Why it is also called a compile-time error

Before Python runs a program, it reads the whole file and translates it into simpler instructions for itself (called **bytecode**). This translation is called **compiling**. A line that breaks a writing rule cannot be translated, so the translation stops, and with it the whole program: **no line runs**, not even the first. That is why some books and papers call syntax errors **compile-time errors**: they are found at the time the program is compiled, before it runs. In Python the two names mean the same thing.

The program below has its mistake on line 3, yet lines 1 and 2 print nothing:

```text
 1  print("This line comes first")
 2  print("So does this one")
 3  if 5 > 2
 4      print("Bigger")
```

*What Python shows:*

```text
  File "program.py", line 3
    if 5 > 2
            ^
SyntaxError: expected ':'
```

Compare a **run-time** error: there the lines before the bad line **have** run (section 11.3). Languages such as Java and C find even more mistakes while compiling, such as a misspelt name: see the [Compare page](compare-errors-in-java-and-c.md).

## Practice: 34 syntax errors, with Python's message and the cure

Each line below was given to Python 3.12.0; the middle column is the last line of what it printed. `⏎` marks a new line and `→` a tab.

| What was written | What Python 3.12 says | The cure |
|---|---|---|
| `if marks >= 33 ⏎     print("Pass")` | `SyntaxError: expected ':'` | A colon after every header: `if marks >= 33:` |
| `total = (450 + 1200` | `SyntaxError: '(' was never closed` | Close the bracket: `(450 + 1200)` |
| `print("Hello)` | `SyntaxError: unterminated string literal (detected at line 1)` | Close the quote: `print("Hello")` |
| `print('It's open')` | `SyntaxError: unterminated string literal (detected at line 1)` | Double quotes outside, the apostrophe inside: `"It's open"` |
| `whlie n > 0: ⏎     n = n - 1` | `SyntaxError: invalid syntax` | Spell the keyword: `while` |
| `If n > 0: ⏎     print(n)` | `SyntaxError: invalid syntax` | `if` in small letters |
| `if n = 0: ⏎     print(n)` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` | `==` to compare: `if n == 0:` |
| `for = 5` | `SyntaxError: invalid syntax` | A keyword cannot be a name: `count = 5` |
| `if True: ⏎ print(1)` | `IndentationError: expected an indented block after 'if' statement on line 1` | Indent the block: four spaces before `print(1)` |
| `if True: ⏎ →x = 1 ⏎         y = 2` | `TabError: inconsistent use of tabs and spaces in indentation` | Four spaces everywhere; never a tab in one line and spaces in the next |
| `30 = num` | `SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?` | The name goes on the left: `num = 30` |
| `x = *-1` | `SyntaxError: can't use starred expression here` | To make `x` negative: `x = x * -1` or `x = -x` |
| `print("Sum" x)` | `SyntaxError: invalid syntax. Perhaps you forgot a comma?` | A comma between the values: `print("Sum", x)` |
| `marks = [45, 38 50]` | `SyntaxError: invalid syntax. Perhaps you forgot a comma?` | A comma between the items: `[45, 38, 50]` |
| `print "Hello"` | `SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?` | Brackets round what is printed: `print("Hello")` |
| `if x => 5: ⏎     print(x)` | `SyntaxError: invalid syntax` | `>=` (greater than or equal: the `>` first) |
| `if x === 5: ⏎     print(x)` | `SyntaxError: invalid syntax` | `==`: Python has no `===` |
| `while x > 0 ⏎     x = x - 1` | `SyntaxError: expected ':'` | A colon after the `while` header |
| `for i in range(5) ⏎     print(i)` | `SyntaxError: expected ':'` | A colon after the `for` header |
| `x = 3 ⏎ else: ⏎     print(x)` | `SyntaxError: invalid syntax` | `else` only after an `if` (or a loop) block |
| `elif x > 3: ⏎     print(x)` | `SyntaxError: invalid syntax` | `elif` only after an `if` block |
| `print("a"))` | `SyntaxError: unmatched ')'` | One closing bracket for each opening one |
| `total = 5 +` | `SyntaxError: invalid syntax` | Finish the expression: `total = 5 + 7` |
| `2nd_mark = 40` | `SyntaxError: invalid decimal literal` | A name cannot start with a digit: `mark_2 = 40` |
| `my marks = 40` | `SyntaxError: invalid syntax` | No spaces in a name: `my_marks = 40` |
| `price$ = 40` | `SyntaxError: invalid syntax` | Only letters, digits and `_` in a name: `price = 40` |
| `x = 5 ⏎   y = 6` | `IndentationError: unexpected indent` | A line not inside a block starts at the left edge |
| `if x > 5: ⏎     print(1) ⏎   print(2)` | `IndentationError: unindent does not match any outer indentation level` | Each line back at exactly the level of a block above it (here 0 or 4 spaces) |
| `True = 1` | `SyntaxError: cannot assign to True` | `True` is a keyword: choose another name |
| `x + 1 = y` | `SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?` | The name on the left: `y = x + 1` |
| `print('Hi")` | `SyntaxError: unterminated string literal (detected at line 1)` | The same kind of quote at both ends: `print("Hi")` |
| `break` | `SyntaxError: 'break' outside loop` | `break` only inside a loop |
| `else if x > 5: ⏎     print(x)` | `SyntaxError: invalid syntax` | `elif`, one word, and only after an `if` block |
| `print("Total:" + )` | `SyntaxError: invalid syntax` | Something after `+`, or no `+`: `print("Total:")` |

**Messages differ between versions.** These messages are Python 3.12.0's. Another version of Python may word some of them differently, or put the arrow `^` in another place. The rule of section 11.6 works with every version: read the last line, then look at the line named and the line above it.

## Explained: Where the arrow points

Python puts the arrow `^` where it **noticed** the problem. For a missing colon that is the end of the line; for a bracket that is never closed, it is the bracket itself, even if the line where you meant to close it is further down:

```text
 1  total = (450 + 1200
 2  print(total)
```

```text
  File "program.py", line 1
    total = (450 + 1200
            ^
SyntaxError: '(' was never closed
```

```text
 1  name = "Asha
 2  print(name)
```

```text
  File "program.py", line 1
    name = "Asha
           ^
SyntaxError: unterminated string literal (detected at line 1)
```

```text
 1  marks = [45, 38 50]
```

```text
  File "program.py", line 1
    marks = [45, 38 50]
                 ^^^^^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

## Explained: IDLE warns you before you run

IDLE colours the words of a program as you type: **keywords orange** (`if`, `while`, `for`, `else`), **strings green**, **built-in functions purple** (`print`, `input`, `int`), **comments red**. A misspelt keyword such as `whlie` stays **black**: if a word you meant as a keyword does not turn orange, it is misspelt. A string whose closing quote is missing turns the rest of the line green.

![IDLE: a misspelt keyword stays black; on running, a box names the syntax error and the place is marked in red](../../assets/images/ch11/c11-col-idle-syntax.png){ width="640" }

*Left: `whlie` is black, `while` is orange. Right: after F5, IDLE shows a box with the message and marks the place of the error in red in the editor; press OK and correct it there.*


---

*Every output and every error message on this page was made by running Python 3.12.0.*
