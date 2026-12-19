# Online for 7.8: input with input()

*Chapter 7 · section 7.8. Two items for the section on `input()`: what `input()` returns for twelve typed answers, and `raw_input()` in old papers.*

## Explained: What `input()` returns

The program below was run twelve times. Each time a different answer was typed and Enter pressed. Whatever was typed, `input()` returned **a string**: exactly the characters typed before Enter (but not the Enter itself).

```python
answer = input("Type something: ")
print(repr(answer), type(answer).__name__, len(answer))
```

`repr()` shows the string with its quotes, so you can see spaces and the empty string.

| Typed | `input()` returned | Its type | Its length |
|---|---|---|:-:|
| 16 | `'16'` | `str` | 2 |
| 16.5 | `'16.5'` | `str` | 4 |
| sixteen | `'sixteen'` | `str` | 7 |
| (one space) | `' '` | `str` | 1 |
| (nothing: Enter at once) | `''` | `str` | 0 |
| (two spaces, 16, two spaces) | `'  16  '` | `str` | 6 |
| -5 | `'-5'` | `str` | 2 |
| 1e3 | `'1e3'` | `str` | 3 |
| True | `'True'` | `str` | 4 |
| None | `'None'` | `str` | 4 |
| 3 + 4j | `'3 + 4j'` | `str` | 6 |
| ₹500 | `'₹500'` | `str` | 4 |

Look at the rows for 16, `True`, `None` and `3 + 4j`: they look like a number, a `bool`, `None` and a complex number, yet every one came back as a `str`. A space is one character; pressing Enter at once gives the **empty string**, of length 0. To get a number, convert the string: `int()` or `float()` (section 7.9).

## Sometimes asked: `raw_input()` in old papers

Python 2 (until 2020) had two functions for input. Its `raw_input()` did what today's `input()` does: it returned what was typed, as a string. Its `input()` was different: it worked out what was typed as Python code, which is why careful programs used `raw_input()`. Python 3 kept the safe one and gave it the short name `input()`. So when an old book or paper writes `raw_input()`, read it as `input()`.

<div class="grid2" markdown>
<div markdown>

**Python 2** (shown, not run: Python 2 is no longer installed anywhere it is supported)

```python
age = raw_input("Enter your age: ")
print "You typed", age
```

</div>
<div markdown>

**Python 3** (run here, the user types 16)

```python
age = input("Enter your age: ")
print("You typed", age)
```

```text
Enter your age: 16
You typed 16
```

</div>
</div>

In Python 3, `raw_input()` does not exist, and `print` needs brackets:

```text
NameError: name 'raw_input' is not defined
```
