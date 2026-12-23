# Sometimes asked: big ints and big floats

*Chapter 7 · Sometimes asked. The printed chapter says that a Python int never overflows, and that a float can. Here is how far each one goes, what happens at the edge, and how ints and floats compare.*

## An int grows as long as memory lasts

Python keeps a whole number in as many pieces of memory as it needs, so there is no largest `int`. Even 2 to the
power 1000 is given exactly, every digit:

```pycon
>>> len(str(2 ** 1000))
302
>>> 2 ** 100
1267650600228229401496703205376
```

The number 2 ** 1000 has 302 digits; Python prints all of them if you ask. In C and Java an ordinary `int` has 32 bits,
and its largest value is:

```pycon
>>> 2 ** 31 - 1
2147483647
```

One more, and a 32-bit counter rolls over to −2 147 483 648 (section 7.3: YouTube widened its 32-bit view counter before *Gangnam Style* passed that number).

## A float has a largest value

A float is kept in 64 bits: 53 binary digits for the number and 11 for where the point goes (section 7.3). So a
float has a **largest** value, about 1.8 × 10³⁰⁸. Go past it in two different ways, and Python answers in two
different ways:

```pycon
>>> 1e308 * 10
inf
>>> float("inf") > 10 ** 400
True
```

`1e308 * 10` gives `inf`, Python's word for "infinity": the result is too big for a float, so it is marked as
infinite. But `**` with floats refuses instead:

```python
print(2.0 ** 1024)
```

*Output:*

```text
OverflowError: (34, 'Result too large')
```

This is the **overflow** of section 7.3, for a float: `OverflowError`. The `int` 2 ** 1024 is no problem at all, because
an int has no fixed size:

```pycon
>>> len(str(2 ** 1024))
309
```

## Floats and ints compared

| Basis of difference | `int` | `float` |
|---|---|---|
| Holds | Whole numbers only | Numbers with a part after the point |
| Exact? | Always | Usually a very close approximation |
| Largest value | None: limited only by memory | About 1.8 × 10³⁰⁸ (`inf` or `OverflowError` beyond) |
| Smallest step | 1 | Very small: about 5 × 10⁻³²⁴ near 0 |
| Speed | Fast for numbers of everyday size; slower for very long numbers | Fast: the computer's hardware works on floats directly |
| Use it for | Counts, roll numbers, money in paise | Measurements, averages, results of `/` |

**Why not use floats for everything?** Because a float may be a tiny bit wrong (0.1 + 0.2), and an int never is.
**Why not ints for everything?** Because a height of 1.65 m or an average of 41.5 needs a part after the point.

---

*Every output on this page was made by running Python 3.12.0.*
