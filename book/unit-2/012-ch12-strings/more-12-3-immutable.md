# Online for 12.3: a string cannot change

*Chapter 12 · section 12.3. The proof on more strings, the name that moves to a new string, every "change" that is really a new string, and the link to lists, which can change.*

## Practice: The proof on more strings

No character of a string can be replaced, and none can be removed. Each program below stops at its second line:

| Program | What Python says |
|---|---|
| `s = "TSH" ⏎ s[0] = "P"` | `TypeError: 'str' object does not support item assignment` |
| `s = "m" ⏎ s[0] = "M"` | `TypeError: 'str' object does not support item assignment` |
| `s = "SHIRT" ⏎ s[-1] = "S"` | `TypeError: 'str' object does not support item assignment` |
| `s = "SHIRTS" ⏎ del s[5]` | `TypeError: 'str' object doesn't support item deletion` |

`⏎` marks a new line. `del` (delete) is a Python keyword that removes something; it works on a list, not on a string.

## Explained: The name moves; the string stays

When you write `code = "PSH-BLU-M-0499"` after `code = "TSH-BLU-M-0499"`, no string is changed. Python makes the new string and ties the name `code` to it; the old string is still there, unchanged, as long as another name is tied to it:

![The name code moves from the old string to the new one; the name old still shows the old string, unchanged](../../assets/images/ch12/c12-col-name-moves.png){ width="620" }

```text
 1  code = "TSH-BLU-M-0499"
 2  old = code
 3  code = "P" + code[1:]
 4  print(old)
 5  print(code)
```

*The screen:*

```text
TSH-BLU-M-0499
PSH-BLU-M-0499
```

Line 3 builds a **new** string from `"P"` and a slice of the old one, and moves the name `code` to it. `old` still shows the old string: nothing in it changed.

## Explained: Every "change" is a new string

Each expression below gives a **new** string. After all of them, `s` is still `"tsh"`:

| Expression (`s = "tsh"`) | The new string |
|---|---|
| `s.upper()` | `'TSH'` |
| `s.replace("t", "p")` | `'psh'` |
| `s + "-M"` | `'tsh-M'` |
| `s[1:]` | `'sh'` |
| `s * 2` | `'tshtsh'` |
| `s.strip("t")` | `'sh'` |
| `s` afterwards | `'tsh'` |

To keep a new string, tie a name to it: `s = s.upper()`. The name `s` then refers to `"TSH"`; the string `"tsh"` itself was never changed.

## Explained: Lists can change (Chapter 13)

A list, met in Chapter 7, can be changed in place: an item can be replaced.

```text
 1  sizes = ["S", "M", "L"]
 2  sizes[0] = "XS"
 3  print(sizes)
```

*The screen:*

```text
['XS', 'M', 'L']
```

Chapter 13 shows lists in full, and why the difference matters.


---

*Every output and every error message on this page was made by running Python 3.12.0.*
