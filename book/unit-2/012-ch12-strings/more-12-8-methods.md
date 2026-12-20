# Online for 12.8: string methods

*Chapter 12 · section 12.8. The nineteen methods of the syllabus on more strings, `start` and `end` together, `rfind()`, two traps, and what each method gives back.*

## See it: Method lab

Choose any string and any method on the [Method lab](see-it-method-lab.md) and see what Python gives.

## Practice: The fourteen methods that need nothing in the brackets

`len()` is a function, written in front; the others are methods, written after a dot. Each cell was made by Python.

| Method | `"riya sharma"` | `"SAVE10"` | `"  Hi 5  "` | `"2026"` | `""` |
|---|---|---|---|---|---|
| `len()` | `11` | `6` | `8` | `4` | `0` |
| `capitalize()` | `'Riya sharma'` | `'Save10'` | `'  hi 5  '` | `'2026'` | `''` |
| `title()` | `'Riya Sharma'` | `'Save10'` | `'  Hi 5  '` | `'2026'` | `''` |
| `lower()` | `'riya sharma'` | `'save10'` | `'  hi 5  '` | `'2026'` | `''` |
| `upper()` | `'RIYA SHARMA'` | `'SAVE10'` | `'  HI 5  '` | `'2026'` | `''` |
| `islower()` | `True` | `False` | `False` | `False` | `False` |
| `isupper()` | `False` | `True` | `False` | `False` | `False` |
| `isalnum()` | `False` | `True` | `False` | `True` | `False` |
| `isalpha()` | `False` | `False` | `False` | `False` | `False` |
| `isdigit()` | `False` | `False` | `False` | `True` | `False` |
| `isspace()` | `False` | `False` | `False` | `False` | `False` |
| `strip()` | `'riya sharma'` | `'SAVE10'` | `'Hi 5'` | `'2026'` | `''` |
| `lstrip()` | `'riya sharma'` | `'SAVE10'` | `'Hi 5  '` | `'2026'` | `''` |
| `rstrip()` | `'riya sharma'` | `'SAVE10'` | `'  Hi 5'` | `'2026'` | `''` |

The last column: every test (`is…()`) gives `False` for the empty string. `"2026".islower()` is `False` too: a string with no letters has no small letters.

## Practice: The five methods that need something in the brackets

| For `s = "banana"` | Python gives |
|---|---|
| `s.count("an")` | `2` |
| `s.find("an")` | `1` |
| `s.index("an")` | `1` |
| `s.startswith("ban")` | `True` |
| `s.endswith("na")` | `True` |
| `s.replace("an", "AN")` | `'bANANa'` |
| `s.count("x")` | `0` |
| `s.find("x")` | `-1` |
| `s.index("x")` | error: `ValueError: substring not found` |
| `s.startswith("")` | `True` |

## Explained: `start` and `end` together

`count()`, `find()` and `index()` may take a `start` and an `end` after the part to look for. They then look only at `s[start:end]`: from `start` up to, **but not including**, `end`, as in a slice. The position that `find()` gives is still counted from the start of the whole string.

For `s = "Hello World! Hello Hello"`:

| Expression | Python gives |
|---|---|
| `s.count("Hello")` | `3` |
| `s.count("Hello", 12, 25)` | `2` |
| `s.count("Hello", 12, 20)` | `1` |
| `s.find("Hello", 1)` | `13` |
| `s.find("Hello", 1, 10)` | `-1` |
| `s[12:20]` | `' Hello H'` |

`s.count("Hello", 12, 20)` is 1: `s[12:20]` holds only one whole `"Hello"`; the second one is cut by the end.

## Explained: `rfind()`, the last match

`rfind()` is `find()` from the right: it gives the position of the **last** match, and −1 when there is none. It takes `start` and `end` the same way. (Not in the syllabus, but one recent paper gave six lines of `find()` and `rfind()` with `start` and `end`.)

For `s = "this is it, is it?"`:

| Expression | Python gives |
|---|---|
| `s.find("is")` | `2` |
| `s.rfind("is")` | `12` |
| `s.find("is", 3)` | `5` |
| `s.rfind("is", 0, 6)` | `2` |
| `s.find("is", 10, 0)` | `-1` |
| `s.rfind("x")` | `-1` |

`s.find("is", 10, 0)` is −1: a search that starts after its end finds nothing.

<div class="syl-box syl-box--sometimes" markdown="1">
<p class="syl-box__label">Sometimes asked</p>

**`strip()` takes a set of characters, not a word.** The characters inside the brackets are a **set**: `strip()` removes any of them, in any order, from the ends, and stops at the first character that is not in the set. So `"He"` and `"eH"` do the same, and `"Hel"` removes both `l`s too:

| Expression | Python gives |
|---|---|
| `"Hello".lstrip("He")` | `'llo'` |
| `"Hello".lstrip("eH")` | `'llo'` |
| `"Hello".lstrip("Hel")` | `'o'` |
| `"**SALE!**".strip("*!")` | `'SALE'` |

**`replace()` with a count.** A third value says how many of the matches, from the left, are replaced:

| Expression | Python gives |
|---|---|
| `"banana".replace("a", "o")` | `'bonono'` |
| `"banana".replace("a", "o", 2)` | `'bonona'` |
| `"banana".replace("a", "o", 0)` | `'banana'` |

</div>

## What each method gives back

The table of section 12.8, larger, with every method run on `" riya "` (a space at each end). The first column gives a **new string**: keep it with a name. The second gives a **number**, a position or a count. The third gives `True` or `False`, so it can stand straight after `if`. † In NCERT, not named in the syllabus.

| Gives | Method | `s = " riya "` | Python gives |
|---|---|---|---|
| A new string | `capitalize()` | `s.capitalize()` | `' riya '` |
| A new string | `title()` | `s.title()` | `' Riya '` |
| A new string | `lower()` | `s.lower()` | `' riya '` |
| A new string | `upper()` | `s.upper()` | `' RIYA '` |
| A new string | `swapcase()` † | `s.swapcase()` | `' RIYA '` |
| A new string | `strip()` | `s.strip()` | `'riya'` |
| A new string | `lstrip()` | `s.lstrip()` | `'riya '` |
| A new string | `rstrip()` | `s.rstrip()` | `' riya'` |
| A new string | `replace()` | `s.replace("a", "A")` | `' riyA '` |
| A number | `count()` | `s.count("a")` | `1` |
| A number | `find()` | `s.find("y")` | `3` |
| A number | `rfind()` | `s.rfind("a")` | `4` |
| A number | `index()` | `s.index("a")` | `4` |
| `True` or `False` | `startswith()` | `s.startswith("ri")` | `False` |
| `True` or `False` | `endswith()` | `s.endswith("a")` | `False` |
| `True` or `False` | `isdigit()` | `s.isdigit()` | `False` |
| `True` or `False` | `isalpha()` | `s.isalpha()` | `False` |
| `True` or `False` | `isalnum()` | `s.isalnum()` | `False` |
| `True` or `False` | `islower()` | `s.islower()` | `True` |
| `True` or `False` | `isupper()` | `s.isupper()` | `False` |
| `True` or `False` | `isspace()` | `s.isspace()` | `False` |
| `True` or `False` | `istitle()` † | `s.istitle()` | `False` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
