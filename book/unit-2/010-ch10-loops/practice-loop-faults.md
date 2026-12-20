# Practice: the commonest loop faults

*Chapter 10 · Practice, sections 10.2–10.8. Six faults that make a loop run for ever, never, once too often or once too few; each with a program, what happens (run) and the cure.*

| Fault | What happens | The cure |
|---|---|---|
| Never stops: the update is missing | Runs for ever; the first lines: 1, 1, 1, 1, 1, 1 … | Add `i = i + 1` inside the body. |
| Never stops: the update goes the wrong way | Runs for ever; the first lines: 5, 6, 7, 8, 9, 10 … | Count down: `i = i - 1`. |
| Never stops: the update is outside the body | Runs for ever; the first lines: 1, 1, 1, 1, 1, 1 … | Indent the update into the body. |
| Never runs: the test is false at the start | Prints nothing | Check the first value against the test. |
| One too few: the stop is left out | Prints 1, 2, 3, 4 | For 1 to 5 write `range(1, 6)`. |
| One too many: `<=` where `<` was meant (three values 0, 1, 2 wanted) | Prints 0, 1, 2, 3 | Three values from 0: the test is `i < 3`. |

"Runs for ever" was checked here with a hidden safety counter that stops it after six iterations (the program as written would never stop; see [the safety limit](more-10-3-counting.md#m-safety)).

**Test every loop with three inputs:** one for which it runs 0 times, one for which it runs once, and a normal one. Most loop faults show up in the first two.

## The programs

### Never stops: the update is missing

```python
i = 1
while i <= 3:
    print(i)
```

What you see in IDLE when you run it, and how to stop it:

![IDLE: the shell fills with 1s; Ctrl+C stops the loop and Python shows KeyboardInterrupt](../../assets/images/ch10/c10-col-ctrl-c.png){ width="720" }

*The message is the one Python 3.12 gave when this program was stopped. The line it names (2 or 3) is the line the loop had reached when you pressed Ctrl+C, so it can differ from run to run.*

Corrected:

```python
i = 1
while i <= 3:
    print(i)
    i = i + 1
```

```text
1
2
3
```

### Never stops: the update goes the wrong way

```python
i = 5
while i > 0:
    print(i)
    i = i + 1
```

Corrected:

```python
i = 5
while i > 0:
    print(i)
    i = i - 1
```

```text
5
4
3
2
1
```

### Never stops: the update is outside the body

```python
i = 1
while i <= 3:
    print(i)
i = i + 1
```

Corrected:

```python
i = 1
while i <= 3:
    print(i)
    i = i + 1
```

```text
1
2
3
```

### Never runs: the test is false at the start

```python
i = 10
while i < 5:
    print(i)
    i = i + 1
```

Corrected:

```python
i = 1
while i < 5:
    print(i)
    i = i + 1
```

```text
1
2
3
4
```

### One too few: the stop is left out

```python
for i in range(1, 5):
    print(i)
```

Corrected:

```python
for i in range(1, 6):
    print(i)
```

```text
1
2
3
4
5
```

### One too many: `<=` where `<` was meant (three values 0, 1, 2 wanted)

```python
i = 0
while i <= 3:
    print(i)
    i = i + 1
```

Corrected:

```python
i = 0
while i < 3:
    print(i)
    i = i + 1
```

```text
0
1
2
```


---

*Every output on this page was made by running Python 3.12.0.*
