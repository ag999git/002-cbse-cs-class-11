# Online for 8.3: relational operators

*Chapter 8 · section 8.3. Strings compared, more; drills; values of different types; floats.*

## How strings are compared

Python compares two strings character by character, from the left, by the **code** of each character (Chapter 4); the first difference decides. `ord()` gives a character's code (Chapter 12 uses it more).

| Character | `' '` (space) | `0` | `9` | `A` | `Z` | `a` | `z` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Code | 32 | 48 | 57 | 65 | 90 | 97 | 122 |

So: a space comes before every digit and letter; digits come before capitals; capitals come before small letters. And a string that is the start of a longer one is the smaller: `"app" < "apple"`.

```pycon
>>> "Hello" <= "hello"
True
>>> "ABC" < "abc"
True
>>> " apple" < "apple"
True
>>> "app" < "apple"
True
>>> "10" < "9"
True
>>> ord(" ")
32
```

## Twenty drills (decided by Python)

Cover the answer, decide, then check.

| No. | Expression | Value | Why |
|:-:|---|:-:|---|
| 1 | `"cat" < "dog"` | `True` | c (99) comes before d (100) |
| 2 | `"Cat" < "cat"` | `True` | C (67) comes before c (99) |
| 3 | `"cat" < "Dog"` | `False` | c (99) does not come before D (68) |
| 4 | `"zebra" > "Zebra"` | `True` | z (122) is after Z (90) |
| 5 | `"apple" == "apple "` | `False` | the second has a space at the end |
| 6 | `"5" > "45"` | `True` | 5 (53) is after 4 (52) |
| 7 | `"2024" < "2025"` | `True` | the first difference: 4 before 5 |
| 8 | `"Riya" < "Rohit"` | `True` | i (105) before o (111) |
| 9 | `"abc" < "abcd"` | `True` | the start of a longer string is smaller |
| 10 | `"" < "a"` | `True` | the empty string is the smallest |
| 11 | `"A1" < "A2"` | `True` | 1 (49) before 2 (50) |
| 12 | `"a" < "B"` | `False` | a (97) is after B (66) |
| 13 | `"Ram" != "ram"` | `True` | R and r differ |
| 14 | `"9" < "10"` | `False` | 9 (57) is after 1 (49) |
| 15 | `"x" > "X"` | `True` | x (120) is after X (88) |
| 16 | `"Hi!" < "Hi?"` | `True` | ! (33) before ? (63) |
| 17 | `"   " < "a"` | `True` | a space (32) before a (97) |
| 18 | `"Mango" >= "Mango"` | `True` | equal strings: >= is True |
| 19 | `"b" > "abc"` | `True` | b (98) is after a (97); the length does not matter |
| 20 | `"Z" < "a"` | `True` | Z (90) before a (97) |

## Comparing values of different types

Numbers of different types compare by value; a string and a number are never equal, and `<` between them is an error.

```pycon
>>> 3 == 3.0
True
>>> True == 1
True
>>> "3" == 3
False
>>> "3" < 3
TypeError: '<' not supported between instances of 'str' and 'int'
```

## Comparing floats with a tolerance

`0.1 + 0.2 == 0.3` is `False` (section 7.3). Ask instead whether the two values are closer than a small tolerance:

```python
a = 0.1 + 0.2
print(a == 0.3)
print(abs(a - 0.3) < 0.000001)
```

*Output:*

```text
False
True
```

`abs()` is needed so that the test asks how far apart the values are, whichever is larger. (Chapter 16 shows `math.isclose()`, which does the same.)

---

*Every output on this page was made by running Python 3.12.0.*
