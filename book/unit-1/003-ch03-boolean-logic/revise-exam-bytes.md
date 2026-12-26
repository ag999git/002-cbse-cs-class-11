# Revise: Exam Bytes of Chapter 3

*Chapter 3 · Revise. The book prints short exam tips in boxes marked **Exam Byte**: where marks are won or lost. Here are all 17 of them: the 7 printed in the book, with their sections, and 10 more that are online only (the book had no room for them on the page).*

## Section 3.2: The three basic gates

**The three basic gates** are **NOT, AND and OR**. Every other gate (NAND, NOR, XOR, XNOR) can be built from them.

## Section 3.2: A bubble means NOT

**A bubble means NOT** wherever it appears: at the tip of the NOT gate, and at the output of NAND, NOR and XNOR.

## Section 3.4: OR in a sentence

"You may pay by card **or** by UPI": either one is enough, and having both is fine too.

## Section 3.4: Truth table, the exam definition

**Truth table, the exam definition:** a table that shows the output of a circuit (or of an expression) for every possible combination of its inputs.

## Section 3.4: NOT in a sentence

"The light is NOT on" is true exactly when "the light is on" is false. That is all a NOT gate does.

## Section 3.4: AND in a sentence

"I go out if it is sunny **and** my homework is done": both must be true, or I stay in.

## Section 3.4: NAND and NOR, one line each

NAND is 0 only when all inputs are 1; NOR is 1 only when all inputs are 0. In every other row each gives the other value.

## Online only (not in the printed book)

### Section 3.1: Gate or circuit

A **gate** is one tiny circuit with one fixed rule (NOT, AND, OR …). A **logic circuit** is several gates joined, the output of one feeding the next (section 3.8).

### Section 3.1: Rows at a glance

1 input → 2 rows, 2 → 4, 3 → 8, 4 → 16, 5 → 32. In a 1-mark answer write the power as well: 2³ = 8.

### Section 3.1: 1 and 0 go by many names

**1 and 0 go by many names:** true and false, on and off, high and low, yes and no. In a truth table they all mean the same two values.

### Section 3.1: Read an expression aloud

Y = A · B is "Y is A AND B"; Y = A + B is "Y is A OR B"; Y = A' is "Y is NOT A".

### Section 3.4: XNOR

**XNOR** is XOR followed by NOT: 1 when the two inputs are the same. Its outputs for 00, 01, 10, 11 are 1, 0, 0, 1.

### Section 3.4: Counting gates

**Counting gates:** one gate for every NOT, AND and OR in the expression. Y = A'·B' + C has two NOT, one AND and one OR: four gates.

### Section 3.5: The order inside an expression

**The order inside an expression:** brackets first, then NOT, then AND, then OR (B-N-A-O). So A + B·C means A + (B·C).

### Section 3.5: Columns earn marks

**Columns earn marks:** give every step its own column; the examiner gives the method marks for the columns even if one cell goes wrong.

### Section 3.5: Check one row

**Check one row:** after a truth table, test one row in your head, such as every input 1, against the expression. A wrong cell shows at once.

### Section 3.8: "Unless" means AND NOT

"The alarm rings when the door opens, unless the key is turned" gives Y = D·K'. And "but not both" turns an OR into an XOR.

Each Exam Byte is also a card on the [flashcards page](flashcards.md).
