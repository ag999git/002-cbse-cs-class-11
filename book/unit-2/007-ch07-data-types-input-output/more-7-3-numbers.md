# Online for 7.3: numbers

*Chapter 7 · section 7.3. Three linked pages and two short notes for the section on numbers.*

| Online page | What you will find |
|---|---|
| [Helps you understand: Why 0.1 + 0.2 is not 0.3](helps-why-0-1-plus-0-2.md) | 0.1 worked out in binary, step by step, and how much the error is |
| [Sometimes asked: Big ints and big floats](sometimes-asked-big-ints-big-floats.md) | How far an int and a float go, and the float that does overflow |
| [Sometimes asked: Complex numbers](sometimes-asked-complex-numbers.md) | `.real`, `.imag` and `complex()`, with questions |

## Overflow and *Gangnam Style*

What does overflow mean? In C and Java, an ordinary `int` is kept in a box of a fixed size, 32 bits. The largest whole number 32 bits can hold is 2 147 483 647. Add 1, and the number does not fit: it **overflows**. In Java it rolls over to −2 147 483 648, just as a scooter's km counter rolls over from 99999 to 00000 (the roll-overs of section 4.2). This nearly happened: in 2014 the music video *Gangnam Style* came close to 2 147 483 647 views, the most a 32-bit counter can hold, and YouTube widened its view counter to 64 bits before the video passed that number. Python grows an `int` as needed, so **a whole number in Python never overflows**. (A `float` can: the online page shows how.)

## Money is kept in paise

Does this matter for the owner's amounts? It does, because money must be exact to the paisa. ₹10.10 cannot be stored exactly as a float, and a payment or banking app that added thousands of such small errors would soon be a few paise out. So such apps keep money as a whole number of **paise**, an `int`: ₹10.10 is kept as 1010 paise, which is exact, and the rupees and paise are worked out only when the amount is shown on the screen. For learning, the owner's table keeps its amounts as floats; a real billing system would keep them in paise.
