# Helps you understand: why 0.1 + 0.2 is not 0.3

*Chapter 7 · Helps you understand. The printed chapter (section 7.3) shows that 0.1 + 0.2 gives 0.30000000000000004 and explains why in a few lines. Here is the full working: 0.1 written in binary, the value Python really stores, and what to do about it.*

## Step 1: write 0.1 in binary

In section 4.4 you turned a decimal fraction into binary by **multiplying by 2 again and again**: each time, the whole
part of the answer (0 or 1) is the next binary digit, and you go on with the part after the point. Do it for 0.1. The
fractions are written exactly, as 1/10, 1/5 and so on, so that nothing is rounded:

| Step | Multiply by 2 | Next binary digit | What is left |
|:-:|---|:-:|---|
| 1 | 1/10 × 2 = 1/5 | 0 | 1/5 |
| 2 | 1/5 × 2 = 2/5 | 0 | 2/5 |
| 3 | 2/5 × 2 = 4/5 | 0 | 4/5 |
| 4 | 4/5 × 2 = 8/5 | 1 | 3/5 |
| 5 | 3/5 × 2 = 6/5 | 1 | 1/5 |
| 6 | 1/5 × 2 = 2/5 | 0 | 2/5 |
| 7 | 2/5 × 2 = 4/5 | 0 | 4/5 |
| 8 | 4/5 × 2 = 8/5 | 1 | 3/5 |
| 9 | 3/5 × 2 = 6/5 | 1 | 1/5 |
| 10 | 1/5 × 2 = 2/5 | 0 | 2/5 |

Look at step 4 and step 8: what is left is 3/5 both times, and the steps that follow it are the same both times.
From step 2 on, the four digits **0011** repeat for ever, so 0.1 in binary is 0.0001100110… and never ends.
A computer cannot keep a fraction that never ends, so it must stop somewhere.

## Step 2: where Python stops

A Python float keeps **53 significant binary digits** (about 15 to 17 decimal digits). So Python cuts 0.1 off after 53
binary digits and keeps the nearest value it can. The module `decimal` (Chapter 16 teaches modules) can show that
value exactly; here is what it shows:

```text
0.1000000000000000055511151231257827021181583404541015625
```

So the float you call 0.1 is very slightly **more** than one tenth. The same happens to 0.2. When the two are added,
the two tiny errors add up, and they become just big enough to show in the 17th digit:

```pycon
>>> 0.1 + 0.2
0.30000000000000004
>>> 0.1 + 0.2 == 0.3
False
>>> round(0.1 + 0.2, 2)
0.3
```

## Which fractions end in binary?

A fraction ends in a number system only when its bottom number (in lowest terms) is made of the prime factors of the
base. Binary's base is 2, so only fractions whose bottom number is a power of 2 end. The same rule explains why 1/3
never ends in decimal.

| Fraction | Bottom number | Ends in binary? | Why |
|---|:-:|:-:|---|
| 1/2 | 2 | Yes | 2 is a power of 2 |
| 1/4 | 4 | Yes | 4 = 2 × 2 |
| 1/8 | 8 | Yes | 8 = 2 × 2 × 2 |
| 1/16 | 16 | Yes | A power of 2 |
| 1/3 | 3 | No | 3 is not a factor of 2 |
| 1/5 | 5 | No | 5 is not a factor of 2 |
| 1/10 | 10 | No | 10 = 2 × 5: the 5 spoils it |
| 1/20 | 20 | No | 20 = 2 × 2 × 5 |

So 0.5, 0.25 and 0.125 are stored **exactly**; 0.1, 0.2 and 0.3 are not:

```pycon
>>> 0.5 + 0.25 == 0.75
True
>>> 0.1 + 0.2 == 0.3
False
```

## round(2.675, 2) is 2.67

The same cause explains the printed chapter's surprise. 2.675 has no exact binary form, and the nearest float is a
tiny bit **below** 2.675. Rounding to two places then goes down:

```pycon
>>> round(2.675, 2)
2.67
>>> round(2.625, 2)
2.62
```

2.625 is 2 + 5/8, and 8 is a power of 2, so 2.625 is stored exactly. It is an exact half between 2.62 and 2.63, and
Python rounds an exact half to the **even** neighbour (section 7.1): 2.62.

## What to do about it

1. **Round before you show a float**, as the chapter's programs do: `round(total, 2)`.
2. **Never test two floats for being exactly equal.** Ask whether they are close enough:
   `abs((0.1 + 0.2) - 0.3) < 1e-9` is `True`.
3. **Keep money in whole paise**, an `int`, as payment apps do: ₹10.10 is kept as 1010 paise, which is exact.

```pycon
>>> abs((0.1 + 0.2) - 0.3) < 1e-9
True
>>> 1010 + 2020
3030
```

---

*Every output on this page was made by running Python 3.12.0.*
