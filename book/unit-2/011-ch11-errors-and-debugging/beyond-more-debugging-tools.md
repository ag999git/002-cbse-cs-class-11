# More debugging tools: VS Code, Colab, assert and pdb

*Chapter 11 · Beyond the syllabus. Debuggers outside IDLE, and two tools that are part of Python itself.*

**This page is not in the Class XI syllabus.** The exam asks about debugging and, at most, the name of Python's debugger. These tools are for students who write longer programs in other editors.

## The VS Code debugger

With the Python extension installed (see [Get started](../../get-started/vs-code.md)):

1. **Set a breakpoint:** click just left of a line number. A **red dot** appears.
2. **Start:** open the **Run and Debug** view (the play button with a small bug, on the left) and choose **Run and Debug**, or press **F5**; choose **Python Debugger: Current File** if asked.
3. The program runs and **pauses at the breakpoint**; that line is marked in yellow.
4. The **Variables** panel on the left shows every variable and its value.
5. The **toolbar** at the top: **Continue** (F5, run to the next breakpoint), **Step Over** (F10, the next line), **Step Into** (F11, into a function), **Step Out**, **Restart**, **Stop**.
6. Input typed by the program is read in the **terminal** panel at the bottom.

![The VS Code debugger (a drawing): a breakpoint, the paused line, the Variables panel and the toolbar](../../assets/images/ch11/c11-col-vscode-debug.png){ width="640" }

## Google Colab

Colab has no step-by-step debugger with buttons. Two ways help:

- **`%debug`**: after a cell stops with an error, run `%debug` in a new cell. It opens Python's own debugger (pdb, below) at the line that failed: type `p name` to see a value, `q` to leave.
- **`breakpoint()`**: put this line where you want to pause; running the cell opens the same debugger there.

The simplest tool in Colab is the one of section 11.7: print the values, with `type()`.

## assert: a check that stops the program when it fails

`assert condition, "message"` does nothing when the condition is true, and stops the program with an `AssertionError` when it is false. Programmers put asserts at places where they **know** what must be true, so that a logical error turns into a message:

```python
total = 0
for m in [45, 38, 50]:
    total = total + m
assert total == 133, "the total is wrong"
print("Total:", total)
```

```text
Total: 133
```

With the bug `total = m` (the total is replaced, not added to):

```text
Traceback (most recent call last):
  File "program.py", line 4, in <module>
    assert total == 133, "the total is wrong"
           ^^^^^^^^^^^^
AssertionError: the total is wrong
```

The logical error is now found at once, at line 4.

## pdb: the debugger that comes with Python

Python has a command-line debugger, **`pdb`** (the Python debugger). Start a program under it with `python -m pdb program.py`. It pauses before the first line and shows `(Pdb)`, waiting for a command:

| Command | What it does |
|---|---|
| `n` (next) | Run the next line, then pause |
| `s` (step) | Like `n`, but go into a function |
| `p name` (print) | Show the value of a name |
| `c` (continue) | Run on to the end or to a breakpoint |
| `b 4` (break) | Set a breakpoint at line 4 |
| `l` (list) | Show the lines around the current one |
| `q` (quit) | Stop |

*A real session* (the commands typed were `n` four times, `p total`, `n`, `n`, `p m, total`, `c`, `q`):

```python
marks = [45, 38, 50]
total = 0
for m in marks:
    total = total + m
print("Total:", total)
```

```text
> program.py(1)<module>()
-> marks = [45, 38, 50]
(Pdb) > program.py(2)<module>()
-> total = 0
(Pdb) > program.py(3)<module>()
-> for m in marks:
(Pdb) > program.py(4)<module>()
-> total = total + m
(Pdb) > program.py(3)<module>()
-> for m in marks:
(Pdb) 45
(Pdb) > program.py(4)<module>()
-> total = total + m
(Pdb) > program.py(3)<module>()
-> for m in marks:
(Pdb) (38, 83)
(Pdb) Total: 133
The program finished and will be restarted
> program.py(1)<module>()
-> marks = [45, 38, 50]
(Pdb)
```

Each `>` line shows the file, the line number in brackets and the line that runs next; `->` shows that line. When the program ends, pdb starts it again from line 1; `q` leaves. IDLE's debugger does the same with buttons.


---

*Every output and every error message on this page was made by running Python 3.12.7.*
