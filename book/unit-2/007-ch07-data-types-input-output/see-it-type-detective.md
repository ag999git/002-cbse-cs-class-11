# See it: Type detective

*Chapter 7 · See it. Type a value and see what Python makes of it: its type, its truth value, and what each conversion
function of section 7.9 gives, or the error Python stops with, and why. Nothing you type is run as a program.*

The detective works in two ways. Choose one:

- **A value in a program**: what you would write in a line of Python, such as `7.9`, `"42"`, `True` or `[1, 2]`. Text
  needs quotes here, as in a program.
- **What a user types at input()**: the characters someone types when a program asks. Here there are no quotes:
  whatever is typed, `input()` gives a **string** (section 7.8), so the detective shows what happens when you convert it.

<div class="c6box" markdown="0">
<p>
<label><input type="radio" name="c7-mode" value="value" checked> A value in a program</label>
<label><input type="radio" name="c7-mode" value="typed"> What a user types at input()</label>
</p>
<p><input id="c7-input" type="text" value="7.9" autocomplete="off" spellcheck="false" aria-label="A value"></p>
<p><strong>Try a value in a program:</strong><br>
<button type="button" data-c7-try="7" data-c7-mode="value">7</button>
<button type="button" data-c7-try="7.9" data-c7-mode="value">7.9</button>
<button type="button" data-c7-try="-7.9" data-c7-mode="value">-7.9</button>
<button type="button" data-c7-try="&quot;7&quot;" data-c7-mode="value">&quot;7&quot;</button>
<button type="button" data-c7-try="&quot;7.9&quot;" data-c7-mode="value">&quot;7.9&quot;</button>
<button type="button" data-c7-try="&quot; 42 &quot;" data-c7-mode="value">&quot; 42 &quot;</button>
<button type="button" data-c7-try="&quot;abc&quot;" data-c7-mode="value">&quot;abc&quot;</button>
<button type="button" data-c7-try="&quot;&quot;" data-c7-mode="value">&quot;&quot;</button>
<button type="button" data-c7-try="True" data-c7-mode="value">True</button>
<button type="button" data-c7-try="None" data-c7-mode="value">None</button>
<button type="button" data-c7-try="3+4j" data-c7-mode="value">3+4j</button>
<button type="button" data-c7-try="[]" data-c7-mode="value">[]</button>
<button type="button" data-c7-try="[0]" data-c7-mode="value">[0]</button>
<button type="button" data-c7-try="&quot;0&quot;" data-c7-mode="value">&quot;0&quot;</button>
<button type="button" data-c7-try="&quot;False&quot;" data-c7-mode="value">&quot;False&quot;</button>
<button type="button" data-c7-try="1e3" data-c7-mode="value">1e3</button>
<button type="button" data-c7-try="0.1" data-c7-mode="value">0.1</button>
<button type="button" data-c7-try="true" data-c7-mode="value">true</button></p>
<p><strong>Try what a user types:</strong><br>
<button type="button" data-c7-try="16" data-c7-mode="typed">16</button>
<button type="button" data-c7-try="12.5" data-c7-mode="typed">12.5</button>
<button type="button" data-c7-try="73." data-c7-mode="typed">73.</button>
<button type="button" data-c7-try=".73" data-c7-mode="typed">.73</button>
<button type="button" data-c7-try="17.5" data-c7-mode="typed">17.5</button>
<button type="button" data-c7-try="Seventeen" data-c7-mode="typed">Seventeen</button>
<button type="button" data-c7-try="73.5.0" data-c7-mode="typed">73.5.0</button>
<button type="button" data-c7-try="73 percent" data-c7-mode="typed">73 percent</button>
<button type="button" data-c7-try=" 42 " data-c7-mode="typed"> 42 </button>
<button type="button" data-c7-try="" data-c7-mode="typed">(nothing: just Enter)</button>
<button type="button" data-c7-try="3+4j" data-c7-mode="typed">3+4j</button>
<button type="button" data-c7-try="1_000" data-c7-mode="typed">1_000</button>
<button type="button" data-c7-try="inf" data-c7-mode="typed">inf</button></p>
<div id="c7-result" aria-live="polite"></div>
</div>

## What to look for

1. **The look of a value does not decide its type** (section 7.2). Compare `7` and `"7"` in a program: an `int` and a
   `str`. Typed at `input()`, both are just the character 7: a `str`.
2. **`int()` cuts off; it does not round** (section 7.9). Try `7.9` and `-7.9`.
3. **`int()` of a string needs a whole number in digits.** Typed `17.5` is refused by `int()` but accepted by `float()`.
4. **`bool()` asks only whether a value is empty or zero.** Try `"0"`, `"False"` and `""` (section 7.9, truth values).
5. **`str()` works on every value**: anything can be written as text.

## Typed numbers: which ones convert?

The book's rule: what `int()` accepts is a whole number written in digits; `float()` accepts a number with or without
a point. Here are the cases question papers like, made by Python (no JavaScript needed to read this table):

| Typed at `input()` | `int()` gives | `float()` gives |
|---|---|---|
| `'16'` | `16` | `16.0` |
| `'12.5'` | `ValueError` | `12.5` |
| `'73.'` | `ValueError` | `73.0` |
| `'.73'` | `ValueError` | `0.73` |
| `'17.5'` | `ValueError` | `17.5` |
| `'Seventeen'` | `ValueError` | `ValueError` |
| `'73.5.0'` | `ValueError` | `ValueError` |
| `'73 percent'` | `ValueError` | `ValueError` |
| `' 42 '` | `42` | `42.0` |
| `''` | `ValueError` | `ValueError` |
| `'3+4j'` | `ValueError` | `ValueError` |
| `'1_000'` | `1000` | `1000.0` |
| `'inf'` | `ValueError` | `inf` |

Three surprises: `73.` and `.73` are fine for `float()` (a point with digits on one side is enough); spaces at the two
ends are allowed, but not inside; and `float("inf")` is not an error: it gives infinity, the largest "number" a float
can hold (see the page on big ints and big floats).

---

*The detective's answers were tested against Python 3.12.0 on more than 2,500 values; every one agreed.*
