# Online for 12.6: slicing

*Chapter 12 · section 12.6. Slices on three more strings, why `s[:n] + s[n:]` is always `s`, negative steps worked out, and more changed copies.*

## See it: Slice explorer

Try any slice yourself on the [Slice explorer](see-it-slice-explorer.md): choose a string, a start, a stop and a step, and see which characters are taken.

## Practice: Slices on three more strings

Every result below was made by Python.

| For `s = 'ORDER2026'` | Python gives |
|---|---|
| `s[0:5]` | `'ORDER'` |
| `s[5:]` | `'2026'` |
| `s[-4:]` | `'2026'` |
| `s[:-4]` | `'ORDER'` |
| `s[2:7]` | `'DER20'` |
| `s[::2]` | `'ODR06'` |
| `s[1::2]` | `'RE22'` |
| `s[::-1]` | `'6202REDRO'` |

| For `s = 'computer'` | Python gives |
|---|---|
| `s[1:4]` | `'omp'` |
| `s[:3]` | `'com'` |
| `s[3:]` | `'puter'` |
| `s[-3:]` | `'ter'` |
| `s[1:6:2]` | `'opt'` |
| `s[::3]` | `'cpe'` |
| `s[10:]` | `''` |
| `s[-20:3]` | `'com'` |

| For `s = 'Riya Sharma'` | Python gives |
|---|---|
| `s[:4]` | `'Riya'` |
| `s[5:]` | `'Sharma'` |
| `s[4]` | `' '` |
| `s[4:5]` | `' '` |
| `s[-6:-1]` | `'Sharm'` |
| `s[::-1]` | `'amrahS ayiR'` |
| `s[0] + s[5]` | `'RS'` |
| `s[:4] + "!"` | `'Riya!'` |

Look at `s[4]` and `s[4:5]` for `"Riya Sharma"`: both give the space, but `s[4]` is a position (an error if it does not exist) and `s[4:5]` is a slice (the empty string if it does not exist).

## Explained: Why `s[:n] + s[n:]` is always `s`

Cut a string at any place `n`: the part before the cut and the part after it, joined, give the whole string back. This holds for **every** whole number `n`, even a negative one or one past the end, because a slice never gives an error: a cut outside the string is moved to its nearer end.

| `n` | `s[:n]` | `s[n:]` | Joined equals `s`? |
|---|---|---|---|
| -20 | `''` | `'PYTHON'` | `True` |
| -3 | `'PYT'` | `'HON'` | `True` |
| 0 | `''` | `'PYTHON'` | `True` |
| 2 | `'PY'` | `'THON'` | `True` |
| 6 | `'PYTHON'` | `''` | `True` |
| 50 | `'PYTHON'` | `''` | `True` |

(`s = "PYTHON"`; checked by Python for every `n` from −50 to 50.)

## Explained: Negative steps

With a negative step the slice walks **to the left**: it starts at `start`, takes a character, moves `step` places left, and stops **before** reaching `stop`. So `start` must be to the right of `stop`, or the slice is empty. A missing start means "from the last character", a missing stop "up to and including the first".

| Expression | Python gives |
|---|---|
| `s[::-1]` | `'NOHTYP'` |
| `s[5:1:-1]` | `'NOHT'` |
| `s[-1:-4:-1]` | `'NOH'` |
| `s[4::-1]` | `'OHTYP'` |
| `s[:2:-1]` | `'NOH'` |
| `s[1:5:-1]` | `''` |
| `s[::-2]` | `'NHY'` |

`s[5:1:-1]` takes positions 5, 4, 3, 2 (`NOHT`) and stops before 1. `s[1:5:-1]` is empty: walking left from 1, position 5 is never reached.

The figure of section 12.6, larger: three slices with a negative step on `code = "TSH-BLU-M-0499"`, each taken from right to left; the dotted box is the stop, which is not taken.

![A negative step on the positions of code: code[6:3:-1], code[-1:-5:-1] and code[::-1], each taken from right to left, the stop not taken](../../assets/images/ch12/c12-negstep-v5-2.png){ width="760" }

| Expression | Python gives |
|---|---|
| `code[6:3:-1]` | `'ULB'` |
| `code[-1:-5:-1]` | `'9940'` |
| `code[::-1]` | `'9940-M-ULB-HST'` |

## Explained: Changed copies

A slice and `+` make a copy with a part replaced; the old string stays as it was (section 12.3).

| Expression | Python gives |
|---|---|
| `code[:4] + "RED" + code[7:]` | `'TSH-RED-M-0499'` |
| `code[:8] + "L" + code[9:]` | `'TSH-BLU-L-0499'` |
| `code[:-4] + "0599"` | `'TSH-BLU-M-0599'` |
| `"P" + code[1:]` | `'PSH-BLU-M-0499'` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
