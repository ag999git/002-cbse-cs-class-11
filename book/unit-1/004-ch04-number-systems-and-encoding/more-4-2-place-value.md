# Online for 4.2: number systems and place value

*Chapter 4 · section 4.2. The book explains place value, the roll-over, counting in four systems, MSB and LSB, and the cake trays. This page links the cake trays and the counter to click, and shows why the place values are the powers of the base.*

| Online page | What you will find |
|---|---|
| [Cake trays and the counter](see-it-trays-and-counter.md) | *See it:* fill the cake trays, or add 1 on a counter in binary, octal, decimal or hexadecimal, and watch the places change and roll over |
| [The binary mind-reading cards](challenge-mind-reading-cards.md) | *Challenge:* the binary mind-reading cards |
| [Puzzles with bases](challenge-puzzles-with-bases.md) | *Challenge:* puzzles with bases |

## Why the place values are the powers of the base

**Why is the next place always worth b times the last one?** Because a place rolls over when it has counted b of the place to its right. The units place counts 0 to b − 1; one more makes 1 in the next place, so that place is worth b units. That place in turn counts up to b − 1; one more makes 1 in the place after it, worth b × b = b² units. Each step to the left multiplies by b once more, so the places are worth b⁰ = 1, b¹, b², b³ …

| Base | 1 (b⁰) | × b → b¹ | × b → b² | × b → b³ | × b → b⁴ |
|---|:-:|:-:|:-:|:-:|:-:|
| Binary (2) | 1 | 2 | 4 | 8 | 16 |
| Octal (8) | 1 | 8 | 64 | 512 | 4,096 |
| Decimal (10) | 1 | 10 | 100 | 1,000 | 10,000 |
| Hexadecimal (16) | 1 | 16 | 256 | 4,096 | 65,536 |

*Reading the table:* each row starts at 1 and is multiplied by its base at every step to the left. In every base, "10" is the base itself and "100" is the base squared: (100)₂ = 4, (100)₈ = 64, (100)₁₆ = 256.

**In one line:** in base b, each place rolls over after the digit b − 1, so each place is worth **b times** the place to its right. **Value of a digit = digit × b^position.**
