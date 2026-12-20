# Online for 12.5: operations on strings

*Chapter 12 · section 12.5. Joining (`+`) and repeating (`*`) with every kind of operand, `in` and `not in`, ten more comparisons, the codes behind them, and dictionary order with `lower()`.*

## Practice: Joining and repeating

`+` and `*` with every pair of values. Only two arithmetic signs work on strings: `+` joins two strings, and `*` repeats a string a whole number of times (the number may come first or second). Every other sign, and `*` with two strings or with a float, stops the program with a `TypeError`. A zero or negative count gives the empty string.

| Expression | Python gives |
|---|---|
| `"ab" + "cd"` | `'abcd'` |
| `"ab" + ""` | `'ab'` |
| `"ab" * 3` | `'ababab'` |
| `3 * "ab"` | `'ababab'` |
| `"ab" * 0` | `''` |
| `"ab" * -1` | `''` |
| `"5" + "5"` | `'55'` |
| `5 + 5` | `10` |
| `"ab" * "2"` | error: `TypeError: can't multiply sequence by non-int of type 'str'` |
| `"ab" * 2.0` | error: `TypeError: can't multiply sequence by non-int of type 'float'` |
| `"ab" - "b"` | error: `TypeError: unsupported operand type(s) for -: 'str' and 'str'` |
| `"ab" / 2` | error: `TypeError: unsupported operand type(s) for /: 'str' and 'int'` |
| `"Rs " + 499` | error: `TypeError: can only concatenate str (not "int") to str` |
| `"Rs " + str(499)` | `'Rs 499'` |

**Reading the messages.** *non-int* means "a number that is not a whole number" (or not a number at all); *operand* is a value on either side of the sign.

## Practice: `in` and `not in`

`in` asks whether one string appears inside another, and gives `True` or `False`. Both sides must be strings: a number on the left stops the program.

| Expression | Python gives |
|---|---|
| `"BLU" in code` | `True` |
| `"blu" in code` | `False` |
| `"" in code` | `True` |
| `"TSH-" not in code` | `False` |
| `"5" in "12345"` | `True` |
| `5 in "12345"` | error: `TypeError: 'in <string>' requires string as left operand, not int` |
| `str(5) in "12345"` | `True` |

The empty string is inside every string. To look for a number, make it a string first: `str(5) in "12345"`.

## Practice: Ten more comparisons

Strings are compared character by character, from the left, by their codes; the first pair that differs decides. If one string runs out first, the shorter one is smaller.

| Expression | Python gives |
|---|---|
| `"apple" < "banana"` | `True` |
| `"Apple" < "apple"` | `True` |
| `"Zebra" < "apple"` | `True` |
| `"10" < "9"` | `True` |
| `"abc" < "abcd"` | `True` |
| `"shirt" > "shirts"` | `False` |
| `"abc" == "ABC"` | `False` |
| `"abc".lower() == "ABC".lower()` | `True` |
| `" a" < "a"` | `True` |
| `"a" < "B"` | `False` |

## Explained: The codes behind the comparisons

| Characters | Codes |
|---|---|
| The space | 32 |
| `"0"` to `"9"` | 48 to 57 |
| `"A"` to `"Z"` | 65 to 90 |
| `"a"` to `"z"` | 97 to 122 |

So a space comes before every digit, every digit before every capital, and every capital before every small letter.

## Explained: Dictionary order with `lower()`

In a dictionary "aman" comes before "Riya", but Python says the opposite, because the small `a` (97) has a larger code than the capital `R` (82). Compare the small-letter forms instead:

| Expression | Python gives |
|---|---|
| `"aman" < "Riya"` | `False` |
| `"aman".lower() < "Riya".lower()` | `True` |


---

*Every output and every error message on this page was made by running Python 3.12.0.*
