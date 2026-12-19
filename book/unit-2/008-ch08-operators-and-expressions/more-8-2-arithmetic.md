# Online for 8.2: arithmetic operators

*Chapter 8 · section 8.2. Five items for the section on arithmetic operators: the lift in colour, other names, `//` and `%` with floats, a negative divisor, and the bitwise operators.*

*The book's picture for this section, larger:*

![17 // 5 and 17 % 5: 17 shirts packed 5 to a box give 3 full boxes and 2 shirts left over](../../assets/images/ch08/c08-w1-floor-mod-v10-2.png){ width="480" }

## See it: The lift in colour

![The lift with basements: // goes down to the floor at or below the exact answer](../../assets/images/ch08/c08-lift-colour.png){ width="560" }

**Reading the picture.** The exact answer of −7 ÷ 2 is −3.5, between basement 3 and basement 4. `//` always takes the lift **down** to the floor at or below the exact answer, so `-7 // 2` is −4. For 3.5 the floor below is 3, so for positive numbers nothing looks strange.

## Explained: Other names of the operators

Books and papers use more than one name for some operators. All are right.

| Operator | Name in this book | Other names |
|:-:|---|---|
| `+` | addition | (joins two strings: concatenation) |
| `-` | subtraction | (unary minus: negation) |
| `*` | multiplication | (repeats a string: replication) |
| `/` | division | true division |
| `//` | floor division | integer division |
| `%` | modulus | modulo, remainder |
| `**` | exponent | exponentiation, power |

## Explained: `//` and `%` with floats

If either operand is a `float`, `//` and `%` give a `float`. The floor and the remainder work as with whole numbers.

```pycon
>>> 7.0 // 2
3.0
>>> 7.5 % 2
1.5
>>> -7.5 // 2
-4.0
>>> 7.2 % 3
1.2000000000000002
```

The last answer is not exactly 1.2: 7.2 cannot be stored exactly in binary, so a tiny error shows (section 7.3). Round such a result before you show it.

## Explained: A negative divisor

One rule always holds: `a == (a // b) * b + a % b`. `//` goes down; the remainder is what is left, and it **takes the sign of the divisor** `b`.

```pycon
>>> 7 // -2
-4
>>> 7 % -2
-1
>>> -7 // -2
3
>>> -7 % -2
-1
```

For 7 and −2: the exact answer is −3.5, so `7 // -2` goes down to −4; then (−4) × (−2) is 8, and 7 is 1 less than 8, so `7 % -2` is −1. C and Java give 1 here, because they cut towards 0 (section 8.2 of the book).

## Beyond the syllabus: Bitwise operators *(sometimes asked in older papers)*

These operators work on the **bits** of whole numbers, one pair of bits at a time: the gates of Chapter 3 on the binary numbers of Chapter 4. `bin()` shows a number in binary.

| Operator | Name | Each pair of bits gives 1 when | Example | Value |
|:-:|---|---|---|:-:|
| `&` | AND | both bits are 1 | `13 & 12` | 12 |
| `|` | OR | at least one bit is 1 | `13 | 12` | 13 |
| `^` | XOR | the bits differ | `13 ^ 12` | 1 |
| `~` | NOT (complement) | the bit is 0 (all bits turned over) | `~12` | -13 |
| `<<` | shift left | (moves every bit left: × 2 for each place) | `5 << 1` | 10 |
| `>>` | shift right | (moves every bit right: // 2 for each place) | `20 >> 2` | 5 |

**Working `13 & 12` in binary.** 13 is `1101` and 12 is `1100`. Pair by pair: 1 & 1 = 1, 1 & 1 = 1, 0 & 0 = 0, 1 & 0 = 0, so the answer is `1100`, which is 12.

```pycon
>>> bin(13)
'0b1101'
>>> bin(12)
'0b1100'
>>> bin(13 & 12)
'0b1100'
>>> bin(13 ^ 12)
'0b1'
>>> ~8
-9
```

Why is `~8` −9? Python keeps negative numbers in two's complement, and turning over every bit of `x` always gives `-x - 1`. Remember the rule: **`~x` is `-x - 1`**.

**The trap:** `^` is XOR, not power: `2 ^ 3` is 1. Power is `**` (section 8.2 of the book).

---

*Every output on this page was made by running Python 3.12.0.*
