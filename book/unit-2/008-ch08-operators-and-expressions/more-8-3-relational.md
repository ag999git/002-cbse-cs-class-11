# Online for 8.3: relational operators

*Chapter 8 · section 8.3. Four items for the section on relational operators: how strings are compared, twenty drills, values of different types, and floats with a tolerance.*

## Explained: How strings are compared

Python compares two strings character by character, from the left, by the **code** of each character (Chapter 4); the first difference decides. `ord()` gives a character's code (Chapter 12 uses it more).

| Character | `' '` (space) | `0` | `9` | `A` | `Z` | `a` | `z` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Code | 32 | 48 | 57 | 65 | 90 | 97 | 122 |

So: a space comes before every digit and letter; digits come before capitals; capitals come before small letters. And a string that is the start of a longer one is the smaller: `"app" < "apple"`.

**Every code from the space to `z`.** Read down each pair of columns. The smaller code comes first in a comparison, so `"#" < "A"` and `"Z" < "_" < "a"`.

| Char | Code | Char | Code | Char | Code |
|:-:|:-:|:-:|:-:|:-:|:-:|
| (space) | 32 | `?` | 63 | `^` | 94 |
| `!` | 33 | `@` | 64 | `_` | 95 |
| `"` | 34 | `A` | 65 | `` ` `` | 96 |
| `#` | 35 | `B` | 66 | `a` | 97 |
| `$` | 36 | `C` | 67 | `b` | 98 |
| `%` | 37 | `D` | 68 | `c` | 99 |
| `&` | 38 | `E` | 69 | `d` | 100 |
| `'` | 39 | `F` | 70 | `e` | 101 |
| `(` | 40 | `G` | 71 | `f` | 102 |
| `)` | 41 | `H` | 72 | `g` | 103 |
| `*` | 42 | `I` | 73 | `h` | 104 |
| `+` | 43 | `J` | 74 | `i` | 105 |
| `,` | 44 | `K` | 75 | `j` | 106 |
| `-` | 45 | `L` | 76 | `k` | 107 |
| `.` | 46 | `M` | 77 | `l` | 108 |
| `/` | 47 | `N` | 78 | `m` | 109 |
| `0` | 48 | `O` | 79 | `n` | 110 |
| `1` | 49 | `P` | 80 | `o` | 111 |
| `2` | 50 | `Q` | 81 | `p` | 112 |
| `3` | 51 | `R` | 82 | `q` | 113 |
| `4` | 52 | `S` | 83 | `r` | 114 |
| `5` | 53 | `T` | 84 | `s` | 115 |
| `6` | 54 | `U` | 85 | `t` | 116 |
| `7` | 55 | `V` | 86 | `u` | 117 |
| `8` | 56 | `W` | 87 | `v` | 118 |
| `9` | 57 | `X` | 88 | `w` | 119 |
| `:` | 58 | `Y` | 89 | `x` | 120 |
| `;` | 59 | `Z` | 90 | `y` | 121 |
| `<` | 60 | `[` | 91 | `z` | 122 |
| `=` | 61 | `\` | 92 |  |  |
| `>` | 62 | `]` | 93 |  |  |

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

## Practice: Twenty drills (decided by Python)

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

## Explained: Values of different types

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

## Explained: Comparing floats with a tolerance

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
