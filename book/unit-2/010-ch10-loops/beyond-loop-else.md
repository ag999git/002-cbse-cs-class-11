# Beyond the syllabus: else on a loop

*Chapter 10 · Beyond syllabus, sections 10.7 and 10.9. A loop can have an else part. It runs when the loop ends normally, and not when it is left by break. Not in the syllabus and not asked in the papers, but some books teach it.*

## What it does

`for` and `while` may end with an `else:` block. It runs **once, after the loop**, if the loop ended because its values ran out (`for`) or its test became false (`while`). If `break` ended the loop, the `else` is skipped. So the `else` means "no `break` happened".

```python
for n in [3, 8, 12]:
    if n > 10:
        print("found", n)
        break
else:
    print("nothing above 10")
```

```text
found 12
```

With `[3, 8, 9]` no `break` happens, so the `else` runs:

```text
nothing above 10
```

## The search with it: prime or not

The `else` of the inner loop replaces a flag such as `prime = True` in prime.py:

```python
n = int(input("Number (2 or more): "))
d = 2
while d * d <= n:
    if n % d == 0:
        print(n, "is composite")
        break
    d = d + 1
else:
    print(n, "is prime")
```

*Runs:* 91 → `91 is composite`; 97 → `97 is prime`; 2 → `2 is prime`; 4 → `4 is composite`.

**A trap of the `else`:** for 1 the loop runs 0 times, no `break` happens, and the `else` says "1 is prime", which is wrong: 1 is neither. That is why the program asks for 2 or more. 1 → `1 is prime`.

## Questions that books ask about it

| Question | Answer (each run) |
|---|---|
| When does the `else` of a loop run? | When the loop ends without `break`. |
| Does it run when the loop runs 0 times? | Yes: else ran |
| Does it run when `break` ends the loop? | No: after |
| `while (6 + 2 > 8): print("Gotcha!")` with `else: print("Going out!")`: the output? | Going out! (the test is false at once) |
| Can `else` follow `if`, `for` and `while`? | Yes, all three; but `elif` follows only `if`. |

**Advice:** many programmers find the loop `else` confusing (it does not mean "if the loop did not run"). A flag variable, as in prime.py, says the same thing more plainly; in exams write the flag version unless the question asks for `else`.

---

*Every output on this page was made by running Python 3.12.7.*
