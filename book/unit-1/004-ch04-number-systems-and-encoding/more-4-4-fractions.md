# Online for 4.4: numbers with a fractional part

*Chapter 4 · section 4.4. The book explains converting a fraction by place values and by multiplying, when to stop, and grouping away from the point. This page links why multiplying finds the digits, the 1's and 2's complement, signed numbers, and why 0.1 + 0.2 does not give exactly 0.3 in Python.*

| Online page | What you will find |
|---|---|
| [Why the methods work](helps-why-methods-work.md#2-why-does-multiplying-give-the-fraction-digits) | *Helps you understand:* why multiplying by the base finds the digits of a fraction, one place at a time, and which fractions end in binary |
| [1's and 2's complement](sometimes-asked-complements.md) | *Sometimes asked:* the 1's and 2's complement, subtraction by adding, signed numbers in 8 bits |
| [Signed numbers: how a computer stores −5](beyond-signed-numbers.md) | *Beyond the syllabus:* how a computer stores −5 |
| [Why 0.1 + 0.2 is not 0.3 in Python](beyond-floating-point.md) | *Beyond the syllabus:* why 0.1 + 0.2 is not exactly 0.3 in Python: 0.1 never ends in binary |

**When do I stop?** When the fraction becomes 0 (the answer is exact), when a fraction part comes back (the digits repeat for ever), or after the number of places the question asks for.

**In one line:** convert the whole part by **dividing** (Road 1) and the fraction part by **multiplying it by the base again and again**; read the fraction digits **from the top to the bottom**.
