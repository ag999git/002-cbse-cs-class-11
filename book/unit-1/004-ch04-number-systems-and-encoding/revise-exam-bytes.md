# Revise: Exam Bytes of Chapter 4

*Chapter 4 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 18 of them: the 7 printed in the book, with their sections, and 11 more that are online only (the book had no room for them on the page).*

## Section 4.1: Base and radix

**Base and radix** mean the same thing: the number of digits a system uses. Decimal is also called **denary**.

## Section 4.2: Bit

**Bit** is short for **b**inary dig**it**: one 0 or one 1. Eight bits make one **byte** (Chapter 1).

## Section 4.3: Six roads, three methods

**Six roads, three methods:** divide (decimal → another base), multiply by place values (another base → decimal), group the bits (binary ↔ octal or hex).

## Section 4.3: Octal ↔ hex goes through binary

8 and 16 are both powers of 2, but neither is a power of the other, so no direct grouping joins them.

## Section 4.5: The largest number with n bits

**The largest number with n bits** is 2ⁿ − 1: eight bits reach (11111111)₂ = 255, seven bits reach 127.

## Section 4.5: In the exam, two workings

**In the exam, two workings:** write the division for the whole part with "read up" beside it, and the multiplication for the fraction with "read down".

## Section 4.5: The point stays put

**The point stays put:** in the answer the point sits between the same two groups as in the binary number; it never moves while you group.

## Online only (not in the printed book)

### Section 4.2: Write the base every time

(101)₂, (101)₈, (101)₁₀ and (101)₁₆ are four different numbers: 5, 65, 101 and 257.

### Section 4.2: Powers of 8 and 16 to know

8² = 64, 8³ = 512, 8⁴ = 4096; 16² = 256, 16³ = 4096. Octal and hex conversions to decimal use only these.

### Section 4.2: Which system can it be

A number with an 8 or a 9 cannot be octal; a number with A to F is hex; a number of only 0s and 1s could be any base, so read the subscript.

### Section 4.3: Zeros still hold places

**Zeros still hold places:** in (1011)₂ the 0 adds nothing, but it keeps the 1 on its left in the eights place.

### Section 4.3: One byte is two hex digits

8 bits make two groups of 4, so (11111111)₂ = (FF)₁₆ and (10100101)₂ = (A5)₁₆.

### Section 4.4: Fraction places in octal and hex

**Fraction places in octal and hex:** after the point, octal places are worth ⅛, 1/64 …, and hex places 1/16, 1/256 ….

### Section 4.4: Fractions to know

(0.1)₂ = 0.5, (0.01)₂ = 0.25, (0.11)₂ = 0.75 and (0.001)₂ = 0.125: each place after the point is half the one before it.

### End of the chapter: The small number after the bracket is the base, not a power

(101)₂ is read "one zero one in base 2" and is 5; it never means 101².

### End of the chapter: ASCII is 7 bits, but a byte is 8

Each ASCII code is stored with a 0 in front: 'A' (65) is 1000001 in 7 bits and 01000001 in its byte.

### Questions: Capitals for hex letters

Python writes hex in small letters: `hex(47)` gives `'0x2f'`. In a written answer use capitals, (2F)₁₆, as the papers and this book do.

### Questions: Count the bits

Each octal digit is 3 bits and each hex digit 4, so a 3-digit octal number fits in 9 bits and a 2-digit hex number in 8. An answer with more bits has a slip.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
