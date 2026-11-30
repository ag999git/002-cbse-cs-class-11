# Online for 7.3: numbers

*Chapter 7 · section 7.3. Everything online for int, float and complex.*

| Online page | What you will find |
|---|---|
| [Why 0.1 + 0.2 is not 0.3](helps-why-0-1-plus-0-2.md) | 0.1 worked out in binary, step by step, and how much the error is |
| [Big ints and big floats](sometimes-asked-big-ints-big-floats.md) | How far an int and a float go, and the float that does overflow |
| [Complex numbers](sometimes-asked-complex-numbers.md) | `.real`, `.imag` and `complex()`, with questions |

## Overflow and *Gangnam Style*

What does overflow mean? In C and Java, an ordinary `int` is kept in a box of a fixed size, 32 bits. The largest whole number 32 bits can hold is 2 147 483 647. Add 1, and the number does not fit: it **overflows**. In Java it rolls over to −2 147 483 648, just as a scooter's km counter rolls over from 99999 to 00000 (the roll-overs of section 4.2). This really happened: in December 2014 the music video *Gangnam Style* passed 2 147 483 647 views, the most YouTube's 32-bit view counter could hold, and YouTube had to move the counter to 64 bits. Python grows an `int` as needed, so **a whole number in Python never overflows**. (A `float` can: the online page shows how.)

## Money is kept in paise

Does this matter for the owner's amounts? It does, because money must be exact to the paisa. ₹10.10 cannot be stored exactly as a float, and a payment or banking app that added thousands of such small errors would soon be a few paise out. So such apps keep money as a whole number of **paise**, an `int`: ₹10.10 is kept as 1010 paise, which is exact, and the rupees and paise are worked out only when the amount is shown on the screen. For learning, the owner's table keeps its amounts as floats; a real billing system would keep them in paise.

## Complex numbers

The third kind of number has no place in the owner's table, and you will rarely need it in Class XI. Still, you should know how to write one and how to recognise its type. A **complex** number has a real part and an imaginary part, written with a `j`: `3 + 4j`. In mathematics the square root of −1 is written *i*; Python uses `j`, the letter electrical engineers use (they keep *i* for electric current).

Why two parts? An `int` or a `float` is a point on a line; a complex number is a point on a plane, with a real part and an imaginary part. So two complex numbers are added part by part, real with real and imaginary with imaginary: `(3 + 4j) + (1 + 2j)` is `(4+6j)`.
