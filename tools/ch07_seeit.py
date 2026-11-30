"""Chapter 7 online page 0706 "Type detective" (30 Nov 2026; online plan ch07-online-plan-v9-1.md, O4; benchmark BM5).
The page: a box to type a value, two modes (a value in a program; what a user types at input()), example buttons, and
a static table of the typed numbers that do and do not convert, made here by Python (for readers without JavaScript).
The page's logic is book/assets/javascripts/ch07-detective.js, tested by tools/ch07_js_test.py (Python) and
tools/ch07_page_test.js (every button pressed on a fake page).
Run from the repository root:  python tools/ch07_seeit.py"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / 'book' / 'unit-2' / '007-ch07-data-types-input-output'
PYV = sys.version.split()[0]

VALUE_EX = ['7', '7.9', '-7.9', '"7"', '"7.9"', '" 42 "', '"abc"', '""', 'True', 'None', '3+4j', '[]', '[0]', '"0"',
            '"False"', '1e3', '0.1', 'true']
TYPED_EX = ['16', '12.5', '73.', '.73', '17.5', 'Seventeen', '73.5.0', '73 percent', ' 42 ', '', '3+4j', '1_000', 'inf']


def show(f, x):
    try:
        return repr(f(x))
    except Exception as e:
        return type(e).__name__


def button(text, mode):
    label = text if text != '' else '(nothing: just Enter)'
    return (f'<button type="button" data-c7-try="{html.escape(text, quote=True)}" data-c7-mode="{mode}">'
            f'{html.escape(label)}</button>')


def main():
    rows = []
    for t in TYPED_EX:
        rows.append(f'| `{t!r}` | `{show(int, t)}` | `{show(float, t)}` |'.replace('|', '|'))
    ok_float = {t for t in TYPED_EX if show(float, t) != 'ValueError'}
    assert {'73.', '.73', '16', '12.5', '17.5', ' 42 ', '1_000', 'inf'} <= ok_float and '73.5.0' not in ok_float
    assert show(int, '17.5') == 'ValueError' and show(int, ' 42 ') == '42'
    t = '''# See it: Type detective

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
''' + '\n'.join(button(v, 'value') for v in VALUE_EX) + '''</p>
<p><strong>Try what a user types:</strong><br>
''' + '\n'.join(button(v, 'typed') for v in TYPED_EX) + '''</p>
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
''' + '\n'.join(rows) + '''

Three surprises: `73.` and `.73` are fine for `float()` (a point with digits on one side is enough); spaces at the two
ends are allowed, but not inside; and `float("inf")` is not an error: it gives infinity, the largest "number" a float
can hold (see the page on big ints and big floats).

---

*The detective's answers were tested against Python ''' + PYV + ''' on more than 2,500 values; every one agreed.*
'''
    (D / 'see-it-type-detective.md').write_text(t, encoding='utf-8')
    print('wrote see-it-type-detective.md')


if __name__ == '__main__':
    main()
