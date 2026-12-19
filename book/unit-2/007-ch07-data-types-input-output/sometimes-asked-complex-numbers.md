# Sometimes asked: complex numbers

*Chapter 7 · Sometimes asked. Section 7.3 shows how to write a complex number and how to add two. Question papers sometimes go further: the two parts of a complex number, the function complex(), and how Python shows the result.*

## First, what a complex number is

The third kind of number has no place in the owner's table, and you will rarely need it in Class XI. Still, you should know how to write one and how to recognise its type. A **complex** number has a real part and an imaginary part, written with a `j`: `3 + 4j`. In mathematics the square root of −1 is written *i*; Python uses `j`, the letter electrical engineers use (they keep *i* for electric current).

Why two parts? An `int` or a `float` is a point on a line; a complex number is a point on a plane, with a real part and an imaginary part. So two complex numbers are added part by part, real with real and imaginary with imaginary: `(3 + 4j) + (1 + 2j)` is `(4+6j)`.

## The two parts: .real and .imag

A complex number carries its two parts with it. You read them with a **dot** after the number's name, then the name of
the part: `.real` for the real part and `.imag` for the imaginary part. The dot means "the part of this value called …";
you will meet the dot again with strings in Chapter 12.

```pycon
>>> z = 3 + 4j
>>> z.real
3.0
>>> z.imag
4.0
>>> type(z.real)
<class 'float'>
```

Both parts are **floats**, even though you typed 3 and 4: Python keeps each part of a complex number as a float.

## Making a complex number with complex()

Like `int()`, `float()` and `str()` (section 7.9), the type `complex` has a function of the same name. Given one number,
it makes the imaginary part 0; given two, the first is the real part and the second the imaginary part:

```pycon
>>> complex(7)
(7+0j)
>>> complex(3, 2)
(3+2j)
>>> complex("1+2j")
(1+2j)
```

## How Python shows a complex number

Python shows a complex number in **round brackets** when it has a real part, and without them when the real part is 0:

```pycon
>>> 3 + 4j
(3+4j)
>>> 4j
4j
>>> (3 + 4j) * (1 + 2j)
(-5+10j)
```

The last line multiplies, which is **not** done part by part: (3 + 4j)(1 + 2j) = 3 + 6j + 4j + 8j², and j² = −1, so the
answer is 3 − 8 + 10j = −5 + 10j.

## The size of a complex number: abs()

`abs()` gives a number's distance from 0 (section 7.1). For a complex number, that distance is measured on the plane:
for 3 + 4j it is √(3² + 4²) = 5.

```pycon
>>> abs(3 + 4j)
5.0
```

## Questions of the kind papers set

1. **What is the output of `p = 3j`, `q = p + (1 + 1.5j)`, `print(p)`, `print(q)`?**
   Answer: `3j` and `(1+4.5j)`. *Why:* `p` has no real part, so no brackets; `q` has a real part 1.
2. **Write `r = 2.5 + 3.9j`. What do `r.real` and `r.imag` give?** Answer: `2.5` and `3.9`.
3. **Why does Python write `j` and not `i`?** Electrical engineers use *i* for electric current, so they write *j* for
   the square root of −1; Python follows them.

---

*Every output on this page was made by running Python 3.12.0.*
