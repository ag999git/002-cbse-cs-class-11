# Online for 4.3: converting between number systems

*Chapter 4 · section 4.3. The book explains the three methods (divide, place values, grouping), the six roads, and adding two binary numbers. This page links the step-by-step converter, why each method works, double dabble, binary subtraction with more sums, and, beyond the syllabus but in the NCERT textbook, where hexadecimal is used.*

| Online page | What you will find |
|---|---|
| [The step-by-step converter](see-it-converter.md) | *See it:* type a number and its base, choose the new base, and see every step: the division ladder, the place values or the groups; then check by the return road |
| [Why the methods work](helps-why-methods-work.md) | *Helps you understand:* why dividing gives the digits, and why bits can be grouped for octal and hex but not for decimal |
| [Double dabble: a second way from binary to decimal](sometimes-asked-double-dabble.md) | *Sometimes asked:* double dabble, a second way from binary to decimal: double what you have, then add the next bit |
| [Binary arithmetic](sometimes-asked-binary-arithmetic.md) | *Sometimes asked:* more binary sums, subtraction with borrowing, and practice with answers |
| [Where you meet octal and hex](beyond-where-octal-and-hex.md) | *Beyond the syllabus:* where octal and hex are seen: colours, file permissions, memory and network addresses |
| [Questions with answers, by type](questions/index.md) | More conversions to practise, each with its answer |

## Where hexadecimal is used (in the NCERT textbook)

*Beyond the syllabus (in NCERT):* no recent paper has asked it, but it shows why grouping makes hexadecimal handy.

**A memory address.** A computer with 16-bit addresses numbers each memory place with 16 bits, such as 1100000011110001. Grouped in fours, 1100 0000 1111 0001, it becomes **C0F1**: four symbols instead of sixteen, and nothing to calculate.

**A colour code.** A colour on a screen or a web page is made of red, green and blue light, each from 0 (none) to 255 (full): 8 bits each, 24 bits in all. Written in hexadecimal, each part takes exactly two digits, so a colour is six hex digits, written after a # sign.

| Colour | Red, green, blue (decimal) | In binary (8 bits each) | In hex |
|---|:-:|:-:|:-:|
| Black | 0, 0, 0 | 00000000 00000000 00000000 | #000000 |
| White | 255, 255, 255 | 11111111 11111111 11111111 | #FFFFFF |
| Red | 255, 0, 0 | 11111111 00000000 00000000 | #FF0000 |
| Green | 0, 255, 0 | 00000000 11111111 00000000 | #00FF00 |
| Blue | 0, 0, 255 | 00000000 00000000 11111111 | #0000FF |
| Yellow (red + green) | 255, 255, 0 | 11111111 11111111 00000000 | #FFFF00 |
| This book's orange | 197, 90, 17 | 11000101 01011010 00010001 | #C55A11 |

*Reading the table:* each group of 8 bits is two groups of 4, so each becomes exactly two hex digits: 11111111 = FF = 255. 2²⁴ = 16,777,216 colours can be written this way.

**In one line:** to change decimal to base b, **divide by b** and read the remainders **up**; to change base b to decimal, **multiply by the place values and add**; binary to octal or hex, **group 3 or 4 bits** from the point. And 1 + 1 = (10)₂: write 0, carry 1.
